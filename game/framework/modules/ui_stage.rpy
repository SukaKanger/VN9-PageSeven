# ---------- 舞台立绘（VN4 样板：768 基准高 + 等比身高分档 + alpha 包围盒归一化 + bottom-center）----------
# 口径：185cm ↔ 768px；各角色可见高 = 768 × cm / 185，每角色一档；不使用固定 zoom；
# 已知角色走 crop + xysize（不再叠加 zoom，避免二次缩放）；未知兜底 zoom=768/1536。
# 三人及以上超宽整组等比轻缩，不单独压扁；相邻轮廓间隙 WORK_SPRITE_GAP_PX。
#
# 本层（vn3_manifest 代际）体型 / 包围盒 / 身高 / 显示名一律从角色 manifest 经
# fv_chr_* 引擎 API 读取；00_work_config.rpy 旧表仅作冲突审计输入。
# perf_20261209 补齐：朝向翻转统一机制、震惊弹动、惊讶瞬态回落（三帧链），
# 并暴露 fv_ 兼容别名供 QA 驱动与剧本复用。

init offset = 2

default vn3_speaker = None
default vn3_stage_slots = {}
default vn3_stage_expr = {}

transform vn3_char_focus:
    alpha 1.0
    matrixcolor SaturationMatrix(1.0) * BrightnessMatrix(0.05)

transform vn3_char_dim:
    alpha 1.0
    matrixcolor SaturationMatrix(0.45) * BrightnessMatrix(-0.20) * TintMatrix("#D9E2EC")

transform vn3_speaker_hop:
    easeout 0.12 yoffset -8
    easein 0.16 yoffset 0

init python:

    # === manifest wiring (single source of truth) ===
    VN3_SPRITE_NORM = {}
    VN3_SPRITE_HEIGHT_CM = {}
    for _fv_t in fv_chr_ids():
        _fv_bb = fv_chr_bbox(_fv_t)
        if _fv_bb:
            VN3_SPRITE_NORM[_fv_t] = tuple(_fv_bb)
        VN3_SPRITE_HEIGHT_CM[_fv_t] = fv_chr_height_cm(_fv_t)
    _fv_man_chars = (store._fv_manifest or {}).get("characters", {})
    VN3_NAME_TO_TAG = {str(e.get("display_name")): k
                        for k, e in _fv_man_chars.items() if e.get("display_name")}
    if not VN3_NAME_TO_TAG:
        VN3_NAME_TO_TAG = fv_get("name_to_tag") or {}

    VN3_PROTAG_TAGS = {"baijingming"}
    VN3_OTHER_ORDER = ["yanwenzhao", "peili", "luoming", "zhumingli", "huangfuchengyu", "fujingtang", "baijingming", "jincheng"]
    VN3_DEFAULT_EXPR = {t: "neutral" for t in VN3_SPRITE_NORM}

    VN3_SPRITE_SRC = 1536
    VN3_SLOT_Z = {"left": 0, "center": 1, "right": 2}

    # ---- 六规范表情键 + 瞬态回落口径（perf_20261209）----
    FV_EXPR_KEYS = ["neutral", "angry", "confident", "sad", "surprised", "serious"]
    FV_TRANSIENT_EXPRS = frozenset(["surprised"])
    FV_REST_EXPR = "neutral"
    _FV_EXPR_SYN = {
        "happy": "neutral", "smile": "neutral", "shy": "neutral", "calm": "serious",
        "shock": "surprised", "scared": "surprised", "fear": "surprised",
        "neutral": "neutral", "angry": "angry", "confident": "confident",
        "sad": "sad", "serious": "serious", "surprised": "surprised",
    }

    def vn3_char_cm(tag):
        ref = float(getattr(store, "WORK_SPRITE_REF_CM", 185) or 185)
        return float(VN3_SPRITE_HEIGHT_CM.get(tag, ref))

    def vn3_target_h(tag):
        # 基准高 / 参照身高读 manifest 的 sprite 块；不再读 WORK_SPRITE_H / REF_CM。
        return fv_chr_target_h(tag)

    def vn3_normalize_tag(tag):
        if tag in VN3_SPRITE_NORM:
            return tag
        if tag and tag.startswith("vn3_") and tag[4:] in VN3_SPRITE_NORM:
            return tag[4:]
        for t in VN3_SPRITE_NORM:
            if tag and tag.startswith(t):
                return t
        return None

    def vn3_alias_tags(tag):
        n = vn3_normalize_tag(tag)
        if not n:
            return [tag]
        fam = [n]
        pre = "vn3_" + n
        if pre != n:
            fam.append(pre)
        return fam

    def vn3_master_entries():
        try:
            sl = renpy.game.context().scene_lists
            return list(sl.layers.get("master", []))
        except Exception:
            return []

    def vn3_hide_family(tag):
        fam = set(vn3_alias_tags(tag))
        for t in fam:
            renpy.hide(t)
        for e in vn3_master_entries():
            if getattr(e, "tag", None) in fam:
                renpy.hide(e.tag)

    def _vn3_order():
        # 主角 + 其余顺次，去重保序。主角若同时列在 OTHER_ORDER 里，
        # 旧写法直接拼接会出现重复条目，布局多占一席、整组偏向一侧，
        # 极端组合下最外侧立绘会贴到画布边缘。
        order = []
        for _t in list(VN3_PROTAG_TAGS) + [t for t in VN3_OTHER_ORDER if t in VN3_SPRITE_NORM]:
            if _t not in order:
                order.append(_t)
        return order

    def vn3_relayout():
        slots = store.vn3_stage_slots
        count = len(slots)
        if count <= 1:
            for t in slots:
                slots[t]["slot"] = "center"
            return
        order = _vn3_order()
        assign = ["center", "right"] if count == 2 else ["left", "center", "right"]
        for t, role in zip(order, assign):
            if t in slots:
                slots[t]["slot"] = role

    def _vn3_natural_size(tag):
        th = vn3_target_h(tag)
        norm = VN3_SPRITE_NORM.get(tag)
        if norm:
            bx, by, bw, bh = norm
            zoom = th / float(bh)
            return (bw * zoom, bh * zoom)
        zoom = th / float(VN3_SPRITE_SRC)
        return (VN3_SPRITE_SRC * zoom, VN3_SPRITE_SRC * zoom)

    def _vn3_compute_layout():
        slots = store.vn3_stage_slots
        order = _vn3_order()
        present = [t for t in order if t in slots]
        vw = float(renpy.config.screen_width)
        margin = float(fw_margin_x())
        avail = vw - 2.0 * margin
        _fv_canvas = (store._fv_manifest or {}).get("canvas", {})
        gap = float(_fv_canvas.get("gap_px", getattr(store, "WORK_SPRITE_GAP_PX", 28) or 28) or 28)
        sizes = {t: _vn3_natural_size(t) for t in present}
        nat_w = sum(w for w, _ in sizes.values())
        n = len(present)
        group_avail = avail - gap * max(0, n - 1)
        scale = 1.0
        if nat_w > 0 and group_avail < nat_w:
            scale = group_avail / nat_w
        store._vn3_group_scale = scale
        layout = {}
        if n == 0:
            store._vn3_stage_layout = layout
            return
        scaled_w = {t: sizes[t][0] * scale for t in present}
        total_w = sum(scaled_w.values()) + gap * (n - 1)
        cursor = (vw - total_w) / 2.0
        for t in present:
            w = scaled_w[t]
            layout[t] = cursor + w / 2.0
            cursor += w + gap
        store._vn3_stage_layout = layout

    def _vn3_compute_facing():
        """按席位横向位置自动判定朝向，写入每个 slot 的 flip。
        规则（auto，默认）：
          · 单人独白：保持源图基线朝向，不翻转；
          · 双人对峙：最左面向右（翻转），最右面向左（不翻）；
          · 三人及以上：最左面向右（翻转），最右面向左（不翻），居中角色向前（不翻）。
        显式 vn3_face(tag, "left"/"right") 覆盖自动结果。"""
        slots = store.vn3_stage_slots
        layout = getattr(store, "_vn3_stage_layout", {}) or {}
        present = sorted(slots.keys(), key=lambda t: layout.get(t, 0))
        for t in slots:
            slots[t]["flip"] = False
        if len(present) >= 2:
            slots[present[0]]["flip"] = True
            slots[present[-1]]["flip"] = False
        for t in slots:
            face = slots[t].get("face", "auto")
            if face == "left":
                slots[t]["flip"] = False
            elif face == "right":
                slots[t]["flip"] = True

    def _vn3_at(tag, focus):
        slots = store.vn3_stage_slots
        scale = getattr(store, "_vn3_group_scale", 1.0) or 1.0
        th = vn3_target_h(tag) * scale
        layout = getattr(store, "_vn3_stage_layout", {}) or {}
        sh = int(renpy.config.screen_height)
        xc = int(round(layout.get(tag, renpy.config.screen_width / 2.0)))
        norm = VN3_SPRITE_NORM.get(tag)

        # QA / 弹动叠加量：_vn3_qa_zoom 额外缩放，_vn3_qa_yoff 额外纵向位移（px）。
        # 烘焙进既有裁切 / 定位链，复用其中心 / 底锚点；不另挂独立 Transform，避免锚点
        # 回落默认 (0,0) 导致离屏布局错位。
        extra_zoom = float(getattr(store, "_vn3_qa_zoom", 1.0) or 1.0)
        extra_yoff = float(getattr(store, "_vn3_qa_yoff", 0.0) or 0.0)

        if norm:
            bx, by, bw, bh = norm
            zoom = th / float(bh)
            dw = int(round(bw * zoom * extra_zoom))
            dh = int(round(bh * zoom * extra_zoom))
            crop_t = Transform(crop=(bx, by, bw, bh), xysize=(dw, dh))
        else:
            crop_t = Transform(zoom=th / float(VN3_SPRITE_SRC) * extra_zoom)
        pos_t = Transform(xpos=xc, ypos=int(sh), xanchor=0.5, yanchor=1.0,
                          yoffset=-26 + extra_yoff)
        color_t = vn3_char_focus if focus else vn3_char_dim
        # 朝向翻转：flip=True 时水平镜像（源图基线朝左，翻后朝右）。
        # 锚点固定水平中心，避免 xzoom=-1 绕左边缘镜像把立绘甩出场外。
        flip_t = Transform(xzoom=-1.0 if slots[tag].get("flip", False) else 1.0, xanchor=0.5)

        # 震惊弹动：surprised 表情挂一次性一击回弹变换；可复用到其它强调情绪。
        _reduce = fv_effect_reduce()
        _static = getattr(store, "_vn3_qa_static", False)
        eff_t = None if (_reduce or _static) else (vn3_shock_bounce if slots[tag].get("expr") == "surprised" else None)
        at = [crop_t, pos_t, flip_t, color_t]
        if eff_t is not None:
            at.insert(2, eff_t)
        return at

    def _vn3_image_name(tag):
        expr = store.vn3_stage_slots.get(tag, {}).get("expr") or VN3_DEFAULT_EXPR.get(tag, "neutral")
        return "%s %s" % (tag, expr)

    def _vn3_rebuild(focus_tag=None):
        slots = store.vn3_stage_slots
        _vn3_compute_facing()
        if focus_tag is None and len(slots) == 1:
            focus_tag = next(iter(slots))
        for t in list(slots.keys()):
            z = VN3_SLOT_Z.get(slots[t].get("slot", "center"), 1)
            renpy.show(_vn3_image_name(t), at_list=_vn3_at(t, t == focus_tag), zorder=z)

    def vn3_show(tag, expr="neutral", slot=None):
        tag = vn3_normalize_tag(tag)
        if not tag:
            return
        expr = vn3_expr_normalize(expr)
        store.vn3_stage_slots.setdefault(tag, {"expr": expr, "slot": "center", "face": "auto", "flip": False})
        store.vn3_stage_slots[tag]["expr"] = expr
        store.vn3_stage_expr[tag] = expr
        vn3_relayout()
        _vn3_compute_layout()
        _vn3_rebuild(tag)

    def vn3_hide(tag):
        tag = vn3_normalize_tag(tag)
        if not tag:
            return
        store.vn3_stage_slots.pop(tag, None)
        store.vn3_stage_expr.pop(tag, None)
        vn3_hide_family(tag)
        vn3_relayout()
        _vn3_compute_layout()
        _vn3_rebuild(store.vn3_speaker)

    def vn3_stage_reset():
        for tag in list(store.vn3_stage_slots.keys()):
            vn3_hide_family(tag)
        store.vn3_stage_slots = {}
        # 表情字典为对话框头像卡元数据：清台只撤舞台立绘，保留最近表情（D23）。
        store.vn3_speaker = None
        store._vn3_stage_layout = {}
        store._vn3_group_scale = 1.0

    def vn3_set_expr(tag, expr):
        tag = vn3_normalize_tag(tag)
        if tag in store.vn3_stage_slots:
            expr = vn3_expr_normalize(expr)
            store.vn3_stage_slots[tag]["expr"] = expr
            store.vn3_stage_expr[tag] = expr
            _vn3_compute_layout()
            _vn3_rebuild(store.vn3_speaker)

    def vn3_stage_tags():
        return list(store.vn3_stage_slots.keys())

    def vn3_focus(tag, expr=None):
        tag = vn3_normalize_tag(tag)
        if not tag or tag not in store.vn3_stage_slots:
            return
        store.vn3_speaker = tag
        if expr:
            expr = vn3_expr_normalize(expr)
            store.vn3_stage_slots[tag]["expr"] = expr
            store.vn3_stage_expr[tag] = expr
        _vn3_compute_layout()
        _vn3_rebuild(tag)

    # ---- 朝向显式覆盖接口（perf_20261209）----
    def vn3_face(tag, direction="auto"):
        """显式朝向接口：direction ∈ auto / left / right。"""
        tag = vn3_normalize_tag(tag)
        if not tag or tag not in store.vn3_stage_slots:
            return
        if direction not in ("auto", "left", "right"):
            direction = "auto"
        store.vn3_stage_slots[tag]["face"] = direction
        _vn3_compute_facing()
        _vn3_rebuild(store.vn3_speaker)

    def vn3_look_left(tag):
        vn3_face(tag, "left")

    def vn3_look_right(tag):
        vn3_face(tag, "right")

    def vn3_face_reset(tag):
        vn3_face(tag, "auto")

    # ---- 瞬态表情回落（perf_20261209）----
    def vn3_revert_transient():
        """把台上仍处于瞬态表情（默认仅 surprised）的角色回落为基准表情。
        新一句台词开场时由 say 回调统一调用，避免震惊脸卡到下一镜。"""
        slots = store.vn3_stage_slots
        changed = False
        for t, s in slots.items():
            if s.get("expr") in FV_TRANSIENT_EXPRS:
                s["expr"] = FV_REST_EXPR
                store.vn3_stage_expr[t] = FV_REST_EXPR
                changed = True
        if changed:
            _vn3_compute_layout()
            _vn3_compute_facing()
            _vn3_rebuild(store.vn3_speaker)

    def vn3_bounce(tag, kind="shock"):
        """显式触发一次强调弹动（kind: shock 震惊 / emphasis 其它强调情绪）。
        不改变表情，只在既有变换链上追加一次性一击回弹变换并重挂；供剧本 / QA 复用。
        减少动画开关或 QA 静态取证模式下回落恒等，不挂弹动。"""
        tag = vn3_normalize_tag(tag)
        if not tag or tag not in store.vn3_stage_slots:
            return
        reduce = fv_effect_reduce()
        static = getattr(store, "_vn3_qa_static", False)
        z = VN3_SLOT_Z.get(store.vn3_stage_slots[tag].get("slot", "center"), 1)
        at = _vn3_at(tag, tag == store.vn3_speaker)
        if not (reduce or static):
            eff = vn3_emphasis_bounce if kind == "emphasis" else vn3_shock_bounce
            at = at + [eff]
        renpy.show(_vn3_image_name(tag), at_list=at, zorder=z)

    def vn3_stage_metrics():
        """QA 口径：在场角色实测可见高 px、席位中心 x、左右轮廓与相邻间隙。"""
        slots = store.vn3_stage_slots
        order = _vn3_order()
        present = [t for t in order if t in slots]
        layout = getattr(store, "_vn3_stage_layout", {}) or {}
        scale = getattr(store, "_vn3_group_scale", 1.0) or 1.0
        _fv_canvas = (store._fv_manifest or {}).get("canvas", {})
        gap = float(_fv_canvas.get("gap_px", getattr(store, "WORK_SPRITE_GAP_PX", 28) or 28) or 28)
        out = {}
        prev_right = None
        for t in present:
            th = vn3_target_h(t) * scale
            norm = VN3_SPRITE_NORM.get(t)
            if norm:
                bx, by, bw, bh = norm
                zoom = th / float(bh)
                w = bw * zoom
            else:
                zoom = th / float(VN3_SPRITE_SRC)
                w = th
            xc = layout.get(t, renpy.config.screen_width / 2.0)
            left = xc - w / 2.0
            right = xc + w / 2.0
            gap_px = None if prev_right is None else round(left - prev_right, 1)
            out[t] = {
                "visible_h": round(th, 1),
                "zoom": round(zoom, 4),
                "center_x": round(xc, 1),
                "left": round(left, 1),
                "right": round(right, 1),
                "gap_px": gap_px,
                "group_scale": round(scale, 4),
            }
            prev_right = right
        return out

    def _vn3_scene_cast_reset(layer):
        if layer in (None, "master"):
            vn3_stage_reset()

    if _vn3_scene_cast_reset not in config.scene_callbacks:
        config.scene_callbacks.append(_vn3_scene_cast_reset)

    def vn3_say_face_callback(event, interact=True, **kwargs):
        if event != "show":
            return
        who = kwargs.get("who")
        if not who:
            return
        tag = VN3_NAME_TO_TAG.get(who) or vn3_normalize_tag(who)
        if not tag:
            return
        # 新一句台词开场：先把上一句残留的瞬态表情（震惊等）回落基准表情。
        vn3_revert_transient()
        store.vn3_speaker = tag
        store.vn3_stage_slots.setdefault(tag, {"expr": "neutral", "slot": "center", "face": "auto", "flip": False})
        if store.vn3_stage_slots[tag].get("expr") is None:
            store.vn3_stage_slots[tag]["expr"] = "neutral"
        store.vn3_stage_expr[tag] = store.vn3_stage_slots[tag]["expr"]
        vn3_relayout()
        _vn3_compute_layout()
        _vn3_rebuild(tag)

    def vn3_voice_guard_callback(event, interact=True, **kwargs):
        if event != "show":
            return
        who = kwargs.get("who")
        if who is None:
            try:
                pf = renpy.audio.music.get_playing(channel="voice")
                if pf is not None:
                    renpy.audio.music.stop("voice")
            except Exception:
                pass

    if vn3_say_face_callback not in config.all_character_callbacks:
        config.all_character_callbacks.append(vn3_say_face_callback)
    if vn3_voice_guard_callback not in config.all_character_callbacks:
        config.all_character_callbacks.append(vn3_voice_guard_callback)

    def vn3_set_speaker(char_id):
        store.vn3_speaker = vn3_normalize_tag(char_id)
        renpy.restart_interaction()

    # ============ fv_ 兼容别名（QA 驱动 / 跨代剧本复用，落到 vn3_ 实现）============
    def fv_expr_normalize(expr):
        return vn3_expr_normalize(expr)

    def fv_normalize_tag(tag):
        return vn3_normalize_tag(tag)

    def fv_resolve_speaker(who):
        if not who:
            return None
        return VN3_NAME_TO_TAG.get(who) or vn3_normalize_tag(who)

    def fv_relayout():
        vn3_relayout()

    def fv_sprite_target_h(tag):
        return vn3_target_h(tag)

    def fv_stage_order():
        return _vn3_order()

    def fv_stage_slots_ref():
        return store.vn3_stage_slots

    def fv_show(tag, expr="neutral", focus="center"):
        vn3_show(tag, expr, focus)

    def fv_set_expr(tag, expr):
        vn3_set_expr(tag, expr)

    def fv_clear_stage():
        vn3_stage_reset()

    def fv_stage_reset():
        vn3_stage_reset()

    def fv_focus(tag, expr="neutral"):
        vn3_focus(tag, expr)

    def fv_stage_metrics():
        return vn3_stage_metrics()

    def fv_revert_transient():
        vn3_revert_transient()

    def fv_bounce(tag, kind="shock"):
        vn3_bounce(tag, kind)

    def fv_face(tag, direction="auto"):
        vn3_face(tag, direction)

    def fv_look_left(tag):
        vn3_look_left(tag)

    def fv_look_right(tag):
        vn3_look_right(tag)

    def vn3_expr_normalize(expr):
        if not expr:
            return FV_REST_EXPR
        expr = str(expr).strip().lower()
        return _FV_EXPR_SYN.get(expr, FV_REST_EXPR)
