# ============================================================
#  CG 全屏查看器（P0）。右上四钮：动态 / 静态 / 隐藏GUI / 返回；默认静态。
#  动态资源缺失置灰不报错；16:9 裁切+焦点，20:9 contain 全画幅。
#  焦点表 WORK_CG_FOCUS：left/center/right = 源图左裁 0/240/480 px。
# ============================================================

init offset = 2

init python:

    def fv_cg_static_path(cid):
        return "images/cg/%s.webp" % cid

    def fv_cg_motion_path(cid):
        for ext in ("webm", "mp4"):
            p = "images/cg_motion/%s.%s" % (cid, ext)
            try:
                if renpy.loadable(p):
                    return p
            except Exception:
                pass
        return "images/cg_motion/%s.webm" % cid
    def fv_cg_has_motion(cid):
        for ext in ("webm", "mp4"):
            try:
                if renpy.loadable("images/cg_motion/%s.%s" % (cid, ext)):
                    return True
            except Exception:
                pass
        return False
    def fv_cg_focus_x(cid):
        table = getattr(store, "WORK_CG_FOCUS", {}) or {}
        entry = table.get(cid, ("center", ""))
        f = entry[0] if isinstance(entry, (tuple, list)) else entry
        if f == "left":
            return 0
        if f == "right":
            return 480
        if f == "center":
            return 240
        try:
            return min(480, max(0, int(f)))
        except Exception:
            return 240

    def fv_cg_focus_reason(cid):
        table = getattr(store, "WORK_CG_FOCUS", {}) or {}
        entry = table.get(cid, ("center", ""))
        return entry[1] if isinstance(entry, (tuple, list)) and len(entry) > 1 else ""


screen fv_cg_viewer(cg, v_gui=True, v_mode="static"):

    default v_mode = "static"
    # v_gui 是入参（只读初值）；可切换的 GUI 态必须落到 default 变量上，
    # 否则 SetScreenVariable 改写入参不被优化后的屏幕识别，隐藏/恢复 GUI 不生效。
    default _v_gui = v_gui

    $ has_motion = fv_cg_has_motion(cg)
    $ tier = fw_canvas_tier()
    $ fx = fv_cg_focus_x(cg)

    add Solid("#000000")

    if v_mode == "motion" and has_motion:
        add cg + "_motion":
            xysize (FV_VIEW_W, FV_VIEW_H)
            fit "contain"
            xalign 0.5
            yalign 0.5
    elif tier == "16:9":
        add Transform(fv_cg_static_path(cg),
                      crop=(fx, 0, 1920, 1080),
                      xysize=(FV_VIEW_W, FV_VIEW_H),
                      xalign=0.5, yalign=0.5)
    elif tier == "20:9":
        add Transform(fv_cg_static_path(cg),
                      xysize=(FV_VIEW_W, FV_VIEW_H),
                      fit="contain",
                      xalign=0.5, yalign=0.5)
    else:
        add Transform(fv_cg_static_path(cg),
                      xysize=(FV_VIEW_W, FV_VIEW_H),
                      fit="cover",
                      xalign=0.5, yalign=0.5)

    if _v_gui:

        # 右上按钮行：定高、定宽，与 VN10 干净版同型；动态缺资源置灰并提示待补。
        $ _labels = [
            "动态" if has_motion else "动态（待补）",
            "静态", "隐藏GUI", "返回",
        ]
        $ _widths = [176, 104, 172, 104]
        $ _actions = [
            SetScreenVariable("v_mode", "motion") if has_motion else Notify("动态 CG 待补"),
            SetScreenVariable("v_mode", "static"),
            SetScreenVariable("_v_gui", False),
            Hide("fv_cg_viewer"),
        ]
        $ _sens = [has_motion, True, True, True]
        $ _by = int(fw_margin_y())

        hbox:
            xalign 1.0
            xoffset -int(fw_margin_x())
            ypos _by
            spacing 12

            for _i in range(len(_widths)):
                textbutton _labels[_i]:
                    style "vn3_btn"
                    text_style "vn3_btn_text"
                    background Solid("#8A6A3A")
                    hover_background Solid("#A8824A")
                    insensitive_background Solid("#4A3F34")
                    xsize _widths[_i]
                    ysize 56
                    sensitive _sens[_i]
                    action _actions[_i]
                    text_xalign 0.5
                    text_yalign 0.5

    else:

        button:
            xfill True
            yfill True
            background None
            action SetScreenVariable("_v_gui", True)

    key "K_ESCAPE" action Hide("fv_cg_viewer")
    key "mouseup_3" action Hide("fv_cg_viewer")
