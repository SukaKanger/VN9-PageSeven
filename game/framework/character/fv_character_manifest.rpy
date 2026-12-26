# ============================================================================
#  FluffVN character manifest - single source of truth (engine layer)
#  ----------------------------------------------------------------------------
#  Keyed by character_id. Owns:
#    * sprite normalization (source resolution, target height, height cm)
#    * alpha transparent-edge bbox (source px + normalized)
#    * independent bust anchor + bust crop (no full-body proportional scale)
#    * height, seating capacity and slot definitions
#
#  The work config and performance modules read from here. Legacy scattered
#  WORK_* / VN3_* tables are compared against the manifest at init; any
#  disagreement is recorded as an explicit conflict instead of being silently
#  resolved in favour of one site.
#
#  Manifest file: <project>/game/character_manifest.json
#  Schema: fv-character-manifest/1 (see tools/framework/character/).
# ============================================================================

init -90 python:
    import json as _fv_json
    import os as _fv_os

    FV_MANIFEST_VERSION = "fv-character-manifest/1"
    FV_SEATING_CAPACITY = 4
    FV_SLOT_FRACTIONS = {
        1: [0.5],
        2: [1.0 / 3.0, 2.0 / 3.0],
        3: [0.25, 0.5, 0.75],
        4: [0.125, 0.375, 0.625, 0.875],
    }

    store._fv_manifest = None
    store._fv_manifest_conflicts = []
    store._fv_manifest_loaded = False


init -80 python:
    def _fv_load_manifest():
        """Load game/character_manifest.json. Returns dict or None.

        config.gamedir 在不同启动入口（工程根 / game 子目录）下口径不一，
        这里把 gamedir、basedir、gamedir 父目录都纳入候选根，避免 init 时序
        下相对路径落空导致 manifest 记成 None。
        """
        roots = []
        for _r in (getattr(config, "gamedir", None), getattr(config, "basedir", None)):
            if _r and _r not in roots:
                roots.append(_r)
        _parent = _fv_os.path.dirname(getattr(config, "gamedir", "") or "")
        if _parent and _parent not in roots:
            roots.append(_parent)
        candidates = []
        for root in roots:
            for sub in ("game", ""):
                p = _fv_os.path.join(root, sub, "character_manifest.json") if sub else _fv_os.path.join(root, "character_manifest.json")
                if p not in candidates:
                    candidates.append(p)
        store._fv_manifest_debug = [(p, bool(_fv_os.path.isfile(p))) for p in candidates]
        store._fv_manifest_errors = []
        for path in candidates:
            try:
                if _fv_os.path.isfile(path):
                    with open(path, "r", encoding="utf-8") as f:
                        data = _fv_json.load(f)
                    if data and "characters" in data:
                        return data
                    store._fv_manifest_errors.append((path, "not dict/characters",
                                                       repr(list(data.keys()) if hasattr(data, "keys") else type(data))))
            except Exception as _e:
                store._fv_manifest_errors.append((path, repr(_e), ""))
                continue
        store._fv_manifest_last_error = "all candidates missing"
        return None

    store._fv_manifest = _fv_load_manifest()
    store._fv_manifest_loaded = store._fv_manifest is not None

    if not store._fv_manifest_loaded:
        store._fv_manifest_conflicts.append({
            "char_id": "*", "field": "manifest", "kind": "manifest_missing",
            "detail": "no game/character_manifest.json; falling back to legacy WORK_* tables",
        })


init -70 python:
    def _fv_ensure():
        """惰性兜底：init 阶段若 manifest 未落上，首次读取时再试一次加载。"""
        if store._fv_manifest is None:
            store._fv_manifest = _fv_load_manifest()
            store._fv_manifest_loaded = store._fv_manifest is not None
        return store._fv_manifest

    def fv_chr_ids():
        m = _fv_ensure()
        chars = m.get("characters") if m else None
        if chars and hasattr(chars, "keys"):
            return list(chars.keys())
        return []

    def fv_chr_get(char_id):
        m = _fv_ensure()
        if not m:
            return None
        chars = m.get("characters")
        if chars and hasattr(chars, "__contains__") and char_id in chars:
            return chars[char_id]
        return None

    def fv_chr_bbox(char_id, expr=None):
        """Alpha bbox in source px: (x, y, w, h). Per-expr row preferred,
        union bbox fallback. None when the character is unknown."""
        e = fv_chr_get(char_id)
        if not e:
            return None
        b = e.get("bbox") or {}
        if expr:
            per = b.get("per_expr") or {}
            row = per.get(expr) or {}
            if row.get("source_px"):
                return tuple(row["source_px"])
        if b.get("source_px"):
            return tuple(b["source_px"])
        return None

    def fv_chr_height_cm(char_id):
        e = fv_chr_get(char_id)
        if e and "height_cm" in e:
            return float(e["height_cm"])
        return 185.0

    def fv_chr_target_h(char_id):
        """Normalized visible height in px for this character on stage."""
        m = store._fv_manifest or {}
        spr = m.get("sprite") or {}
        base = float(spr.get("target_height_px", 768))
        ref = float(spr.get("ref_cm", 185))
        return base * fv_chr_height_cm(char_id) / ref

    def fv_chr_bust(char_id, expr=None):
        """Independent bust anchor + crop. Returns dict with anchor_norm,
        crop_source_px, crop_norm, fit, side_px; None when unknown."""
        e = fv_chr_get(char_id)
        if not e:
            return None
        return e.get("bust")

    def fv_manifest_conflicts():
        return list(store._fv_manifest_conflicts)

    def fv_manifest_loaded():
        return bool(store._fv_manifest_loaded)


# ---------------------------------------------------------------------------
# Conflict audit: legacy scattered tables vs manifest.
# Registered at init; the performance layer may surface these in QA builds.
# ---------------------------------------------------------------------------

init -60 python:
    def _fv_audit_conflicts():
        conflicts = []
        m = store._fv_manifest
        if not m:
            return conflicts
        chars = m.get("characters") or {}

        legacy_norm = getattr(store, "WORK_SPRITE_NORM", None)
        legacy_bust = getattr(store, "WORK_BUST_CROP", None)
        legacy_h = getattr(store, "WORK_SPRITE_HEIGHT_CM", None)

        def _as_dict(v):
            return v if isinstance(v, dict) else {}

        legacy_tags = set()
        for tbl in (_as_dict(legacy_norm), _as_dict(legacy_bust), _as_dict(legacy_h)):
            legacy_tags |= set(tbl.keys())
        manifest_tags = set(chars.keys())

        for t in sorted(legacy_tags - manifest_tags):
            conflicts.append({"char_id": t, "field": "membership",
                              "kind": "legacy_only",
                              "detail": "legacy table defines tag absent from manifest"})
        for t in sorted(manifest_tags - legacy_tags):
            conflicts.append({"char_id": t, "field": "membership",
                              "kind": "manifest_only",
                              "detail": "sprite present, no legacy table entry"})

        tol = 0.03
        for tag, entry in chars.items():
            leg = _as_dict(legacy_norm).get(tag)
            if leg and len(leg) >= 4:
                bx, by, bw, bh = leg[0], leg[1], leg[2], leg[3]
                src = 1024 if max(bw, bh) <= 1024 else 2048
                leg_norm = [bx / src, by / src, bw / src, bh / src]
                man_norm = (entry.get("bbox") or {}).get("norm")
                if man_norm:
                    delta = max(abs(a - b) for a, b in zip(leg_norm, man_norm))
                    if delta > tol:
                        conflicts.append({"char_id": tag, "field": "bbox",
                                          "kind": "mismatch", "delta": round(delta, 4)})
        return conflicts

    store._fv_manifest_conflicts.extend(_fv_audit_conflicts())
