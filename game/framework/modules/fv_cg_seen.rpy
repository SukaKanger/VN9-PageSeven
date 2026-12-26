# ============================================================
#  CG「实见即点亮」统一层 · D 集收口（2026-12-07）
#  ------------------------------------------------------------
#  口径：
#    · CG 在正片/结局里真正 show 出来时，才写入 persistent.fv_cg_seen；
#    · 画廊判定 = 该作品原有白名单（旧集合/闸门） OR 实见集合；
#    · 显式登记为 blocked / tweak / missing 的槽位，即使被 show 也不点亮。
#  边界：
#    · 不改任何剧本行的台词、分支、结局路由；本文件只提供函数与一个交互回调。
#    · 查看器与画廊自身不触发点亮（浏览不等于在正片里看过）。
# ============================================================

default persistent.fv_cg_seen = set()

init 1 python:

    _FV_CG_REGISTRY_NAMES = (
        "WORK_CG_AUDIT",       # VN9
        "VN8_CG_LEDGER",       # VN8
        "WORK_CG_REGISTRY",    # VN7
        "WORK_CG_JUDGMENT",    # VN6
    )

    def fv_cg_seen_bag():
        bag = getattr(persistent, "fv_cg_seen", None)
        if not isinstance(bag, set):
            bag = set()
            persistent.fv_cg_seen = bag
        return bag

    def fv_cg_seen(cid):
        """该 CG 是否在正片/结局里实际出过画。"""
        return cid in fv_cg_seen_bag()

    def fv_cg_seen_entry(cid):
        """取该槽位在作品自带注册表里的条目（没有注册表就是 None）。"""
        for nm in _FV_CG_REGISTRY_NAMES:
            d = getattr(store, nm, None)
            if isinstance(d, dict) and cid in d and isinstance(d[cid], dict):
                return d[cid]
        return None

    def fv_cg_seen_blocked(cid):
        """只认显式登记为 blocked / tweak / missing 的槽位；未登记不放拦。"""
        e = fv_cg_seen_entry(cid)
        if not isinstance(e, dict):
            return False
        st = e.get("status") or e.get("verdict")
        if st in ("blocked", "tweak"):
            return True
        if e.get("missing"):
            return True
        return False

    def fv_cg_mark_seen(cid):
        if not cid or fv_cg_seen_blocked(cid):
            return False
        try:
            n = int(cid[2:])
        except Exception:
            return False
        if n < 1 or n > FV_CG_TOTAL:
            return False
        bag = fv_cg_seen_bag()
        if cid in bag:
            return False
        bag = set(bag)
        bag.add(cid)
        persistent.fv_cg_seen = bag
        return True

    def _fv_cg_seen_scan():
        # 浏览态不算看过：查看器 / 画廊开着时跳过
        try:
            if renpy.get_screen("fv_cg_viewer") or renpy.get_screen("vn3_gallery") or renpy.get_screen("gallery"):
                return
            tags = renpy.get_showing_tags("master")
        except Exception:
            return
        for t in tags:
            if not isinstance(t, str) or not t.startswith("cg"):
                continue
            cid = None
            if t[2:].isdigit():
                cid = t
            elif t.endswith("_motion") and t[2:-7].isdigit():
                cid = "cg" + t[2:-7]
            if cid:
                fv_cg_mark_seen(cid)

    config.interact_callbacks.append(_fv_cg_seen_scan)
