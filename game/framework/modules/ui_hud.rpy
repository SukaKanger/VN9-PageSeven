# GENERATED FROM engine_ui
# source: engine_ui/framework/modules/ui_hud.rpy
# engine_rev: 61f0efffba  materialized: 2026-11-29T07:56:11Z
# 禁止在本工程本地编辑样式 / 点位；改动请回引擎单一真源。

# ============================================================
#  VN3 • 对话 HUD 与系统浮层
#  ------------------------------------------------------------
#  对齐 VN2 ui2/10_hud.rpy：自家工具栏承担导航，quick_menu 置空，
#  不再出现 Ren'Py 原生英文皮肤。确认框 / 跳过指示 / 通知全中文。
# ============================================================

init offset = 1

init python:

    # 系统确认框文案映射：把 Ren'Py 内部英文消息翻成中文
    VN3_CONFIRM_MAP = {
        "Yes": "确定",
        "No": "取消",
        "Save?": "保存？",
        "Load?": "读取？",
        "Quit?": "退出游戏？",
        "main_menu?": "回到主菜单？",
        # Ren'Py layout 内置长句（00layout.rpy layout.MAIN_MENU / QUIT 等）
        "Are you sure you want to return to the main menu?\nThis will lose unsaved progress.":
            "确定要回到主菜单吗？未保存的进度将会丢失。",
        "Are you sure you want to quit?":
            "确定要退出游戏吗？未保存的进度将会丢失。",
        "Loading will lose unsaved progress.\nAre you sure you want to do this?":
            "读取存档将丢失未保存的进度，确定继续吗？",
        "Are you sure you want to delete this save?":
            "确定要删除这个存档吗？",
        "Are you sure you want to overwrite your save?":
            "确定要覆盖这个存档吗？",
        "Are you sure you want to continue where you left off?":
            "确定要从上次离开处继续吗？",
        "Are you sure you want to end the replay?":
            "确定要结束本次回放吗？",
        "Are you sure you want to begin skipping?":
            "确定要开始快进吗？",
        "Are you sure you want to skip to the next choice?":
            "确定要快进到下一个选项吗？",
        "Are you sure you want to skip unseen dialogue to the next choice?":
            "确定要连未读文本一起快进到下一个选项吗？",
        "Are you sure?": "确定要继续吗？",
    }

    VN3_NOTIFY_MAP = {
        "Quick saved": "已快速存档",
        "Quick loaded": "已快速读取",
    }

    # 显示名 → 立绘 tag 兜底映射（作品配置 WORK_NAME_TO_TAG）。
    VN3_NAME_TO_TAG = fv_get("name_to_tag") or {}

    # 胸像裁切表（1024×1024 全身立绘上的正方形头肩区域，源像素 crop=(x, y, w, h)）。
    # 沿用 1.28.15 的原始裁切位置：y=0、320 方窗；只缩显示尺寸，不再改裁切框。
    VN3_BUST_CROP = {
        "linmo":     (381, 0, 320, 320),
        "ziyu":      (493, 0, 320, 320),
        "chenlang":  (367, 0, 320, 320),
        "fangyuan":  (364, 0, 320, 320),
        "linyuan":   (352, 0, 320, 320),
        "principal": (364, 0, 320, 320),
        "songci":    (347, 0, 320, 320),
        "zheng":     (344, 0, 320, 320),
    }

    def vn3_bust_crop(tag):
        """按 tag 取头肩正方形裁切框；manifest 为第一来源，作品配置 WORK_BUST_CROP
        与旧模板字典仅作冲突审计/兜底，再缺回退通用方窗。"""
        _m = fv_bust_crop(tag)
        if _m:
            return tuple(_m)
        _bust_cfg = fv_get("bust_crop") or {}
        if tag in _bust_cfg:
            return _bust_cfg[tag]
        return VN3_BUST_CROP.get(tag, (212, 0, 600, 600))

    def vn3_avatar_path(tag, expr):
        """按 tag+expr 找立绘；缺差分图回退 neutral；再缺返回 None（占位）。"""
        if not tag:
            return None
        expr = expr or "neutral"
        candidates = [
            "images/chr/%s/%s_%s.png" % (tag, tag, expr),
            "images/chr/%s/%s_neutral.png" % (tag, tag),
        ]
        for p in candidates:
            if renpy.loadable(p):
                return p
        return None

    def vn3_resolve_avatar(who):
        """头像与舞台同源：优先说话人名字映射，回退舞台 speaker；返回图片路径或 None。
        旁白 / 无说话人（who 为 None）一律返回 None，走统一占位空槽。"""
        if who is None:
            return None
        tag = VN3_NAME_TO_TAG.get(who)
        if not tag:
            tag = store.vn3_speaker
        if not tag:
            return None
        expr = store.vn3_stage_expr.get(tag, "neutral")
        return vn3_avatar_path(tag, expr)

    def vn3_confirm_text(msg):
        if msg in VN3_CONFIRM_MAP:
            return VN3_CONFIRM_MAP[msg]
        # 兜底：任何未命中的英文一律给通用中文句，不许英文原样漏出；
        # 已经是中文（无拉丁字母）的消息原样返回。
        if msg and any((c.isascii() and c.isalpha()) for c in str(msg)):
            return "操作需要确认：确定后将执行该操作，未保存的进度可能丢失。"
        return msg

    def vn3_notify_text(msg):
        if msg in VN3_NOTIFY_MAP:
            return VN3_NOTIFY_MAP[msg]
        if msg and any((c.isascii() and c.isalpha()) for c in str(msg)):
            return "提示：界面消息。"
        return msg

    # 回主菜单确认框的文案常量（与 layout.MAIN_MENU 同源），用于区分按钮文案
    VN3_MAINMENU_CONFIRM = "Are you sure you want to return to the main menu?\nThis will lose unsaved progress."

    def vn3_is_mainmenu_confirm(msg):
        return msg == VN3_MAINMENU_CONFIRM


# ---------- 工具栏（底栏左下，图标 + 文字） ----------
# 参考 067 斜角·细线：每个功能都必须是可点的按钮，图标在前、文字在后，
# 不是一排裸文字。图标 32px，文字 24px，命中区由 padding 撑开。

style vn3_hud_tool_button is button:
    background None
    hover_background None
    selected_background None
    insensitive_background None
    padding (10, 7, 10, 7)

style vn3_hud_tool_text is button_text:
    font gui.text_font
    size 24
    kerning 1
    color "#6D4B37"
    hover_color "#3E2A1F"
    selected_color "#3E2A1F"
    insensitive_color "#A99585"

style vn3_067_body is say_dialogue:
    color "#5A3A28"


screen vn3_hud_tool_row():

    $ _hud_skip = bool(config.skipping)
    $ _hud_afm = bool(preferences.afm_enable)

    hbox:
        spacing 16

        button:
            style "vn3_hud_tool_button"
            action ShowMenu("history")
            hbox:
                spacing 9
                add "gui/vn3_067/icons/history.png" xysize (32, 32)
                text "回想" style "vn3_hud_tool_text"

        button:
            style "vn3_hud_tool_button"
            selected _hud_skip
            action Skip()
            hbox:
                spacing 9
                add ("gui/vn3_067/icons/skip_hover.png" if _hud_skip else "gui/vn3_067/icons/skip.png") xysize (32, 32)
                text "跳过" style "vn3_hud_tool_text"

        button:
            style "vn3_hud_tool_button"
            selected _hud_afm
            action Preference("auto-forward", "toggle")
            hbox:
                spacing 9
                add ("gui/vn3_067/icons/auto_hover.png" if _hud_afm else "gui/vn3_067/icons/auto.png") xysize (32, 32)
                text "自动" style "vn3_hud_tool_text"

        button:
            style "vn3_hud_tool_button"
            action Rollback()
            hbox:
                spacing 9
                add "gui/vn3_067/icons/back.png" xysize (32, 32)
                text "回退" style "vn3_hud_tool_text"

        button:
            style "vn3_hud_tool_button"
            action ShowMenu("save")
            hbox:
                spacing 9
                add "gui/vn3_067/icons/save.png" xysize (32, 32)
                text "存档" style "vn3_hud_tool_text"

        button:
            style "vn3_hud_tool_button"
            action ShowMenu("preferences")
            hbox:
                spacing 9
                add "gui/vn3_067/icons/config.png" xysize (32, 32)
                text "设置" style "vn3_hud_tool_text"


# ---------- 对白窗（v4 · 240 头像卡垂直居中 + 卡底文字层名牌 + 粗边液态玻璃） ----------
# 正文框 1680×270；右侧头像卡 242×242（xpos 1424, ypos 14，上/下/右三边距 14）；
# 头像内容 232×232；名字直接压在卡底文字层，无独立气泡框。
# 玻璃底 / 描边 / 占位块全部为离线烘焙静态贴图，运行时只做铺放，不做实时模糊。

screen say(who, what):

    style_prefix "say"

    $ _laneB_avatar = vn3_resolve_avatar(who)
    $ _laneB_tag = VN3_NAME_TO_TAG.get(who) or store.vn3_speaker
    $ who = vn3_text_filter(who)
    $ what = vn3_text_filter(what)

    $ _laneB_body_size = max(28, min(30, vn3_dialogue_size()))
    $ _laneB_has_who = who is not None
    $ _laneB_is_protagonist = _laneB_has_who and (_laneB_tag == fv_get("protag_tag"))
    $ _laneB_has_portrait = bool(_laneB_avatar)
    # 所有说话人统一走卡位：有立绘用胸像，缺图才回退档案占位。
    $ _laneB_show_card = _laneB_has_who
    $ _laneB_body_w = 1320 if _laneB_show_card else 1560
    # 竖屏自适应分支：窗口/正文按 safe_w 收窄，侧卡改顶部名字条；横屏分支尺寸坐标原样不动。
    $ _pp_m = fw_metrics()
    $ _pp = bool(_pp_m["portrait"])
    $ _pp_win_w = int(_pp_m["safe_w"] - 8) if _pp else 1680
    $ _pp_win_h = 300 if _pp else 270
    $ _pp_body_w = (_pp_win_w - 112) if _pp else _laneB_body_w
    $ _pp_body_y = (64 if _pp else (26 if _laneB_show_card else 38))
    $ _pp_tool_y = (236 if _pp else 212)
    $ _laneB_portrait = None
    if _laneB_has_portrait:
        # 先按头肩方窗裁出胸像，再 cover 缩放到 232×232，卡内上/下/右留白同为 5px。
        $ _laneB_portrait = Transform(
            _laneB_avatar,
            crop=vn3_bust_crop(_laneB_tag),
            xysize=(232, 232),
            fit="cover",
        )

    window:
        id "window"
        xalign 0.5
        yalign 1.0
        yoffset -18
        xsize _pp_win_w
        ysize _pp_win_h
        background Transform(Frame("gui/vn3_067/textbox_glass.png", 24, 24), alpha=0.88)
        padding (0, 0, 0, 0)

        fixed:

            if _laneB_show_card and not _pp:

                # 右侧头像卡 242×242（旧 270 缩 10%，上/下/右三边距 14）。
                # 胸像仍 232×232，卡内上/下/右留白同为 5px；左侧不参与对齐。
                fixed:
                    xpos 1424
                    ypos 14
                    xysize (242, 242)

                    add "gui/vn3_067/portrait_card_270.png" xysize (242, 242)

                    if _laneB_has_portrait:
                        add AlphaMask(_laneB_portrait, "gui/vn3_067/portrait_mask_232.png") xpos 5 ypos 5 xysize (232, 232)
                    else:
                        add "gui/vn3_067/portrait_placeholder_232.png" xpos 5 ypos 5 xysize (232, 232)

                    add "gui/vn3_067/portrait_overlay_270.png" xysize (242, 242)

                    # 名字压在卡底文字层，不挂独立气泡。
                    fixed:
                        xpos 7
                        ypos 179
                        xsize 228
                        ysize 49

                        text who id "who":
                            size 42
                            color "#5B3A28"
                            outlines [(3, "#F1E4CEE6", 0, 0), (1, "#5B3A28", 1, 1)]
                            xalign 0.5
                            yalign 0.5
                            text_align 0.5

            elif _pp and _laneB_has_who:

                # 竖屏：侧卡收起，名字条置于框内顶部左端，正文在其下铺开。
                fixed:
                    xpos 56
                    ypos 16
                    xsize (_pp_win_w - 112)
                    ysize 40

                    text who id "who":
                        size 34
                        color "#5B3A28"
                        outlines [(3, "#F1E4CEE6", 0, 0), (1, "#5B3A28", 1, 1)]
                        xalign 0.0
                        yalign 0.5
                        text_align 0.0

            # 正文：有头像时宽 1320 避让右卡；旁白回到 1560 铺开；竖屏随窗收窄。
            text what id "what":
                style "vn3_067_body"
                size _laneB_body_size
                color "#5A3A28"
                xpos 56
                ypos _pp_body_y
                xsize _pp_body_w
                line_spacing 8
                text_align 0.0

            # 工具栏：正文框左下，紧贴下缘，不压正文；竖屏随窗内宽。
            fixed:
                xpos 44
                ypos _pp_tool_y
                use vn3_hud_tool_row()


# ---------- quick_menu 置空：导航由自家工具栏承担 ----------

screen quick_menu():
    pass

screen quick_menu() variant "touch":
    pass


# ---------- 系统确认框（中文） ----------

screen confirm(message, yes_action, no_action):
    modal True
    zorder 110

    # [D12] 与取名 / 询问弹窗同一套模态遮罩：半透明暗层压在当前画面上，背景不切场景。
    add Solid("#0E0A08CC")

    frame:
        xalign 0.5
        yalign 0.5
        xsize 640
        background "vn3_slice_section"
        padding (30, 26, 30, 24)

        vbox:
            spacing 22

            text vn3_confirm_text(message):
                size 22
                color VN3_INK
                xalign 0.5

            hbox:
                spacing 20
                xalign 0.5

                $ _no_label = "返回" if vn3_is_mainmenu_confirm(message) else "取消"

                textbutton "确定":
                    style "vn3_btn"
                    text_style "vn3_btn_text"
                    background None
                    hover_background None
                    text_color VN3_PAPER
                    text_hover_color VN3_GOLD_SOFT
                    sensitive True
                    action [Play("sound", "audio/ui/confirm.wav"), yes_action]

                textbutton _no_label:
                    style "vn3_btn"
                    text_style "vn3_btn_text"
                    background None
                    hover_background None
                    text_color VN3_PAPER
                    text_hover_color VN3_GOLD_SOFT
                    action no_action

    key "K_RETURN" action yes_action


# ---------- 跳过指示（中文） ----------

screen skip_indicator():
    fixed:
        add Solid("#0E1418E6") xalign 0.5 xoffset -160 ypos 36 ysize 48 xsize 320
        text "跳过中…":
            xalign 0.5
            ypos 36
            yoffset 12
            size 20
            color VN3_GOLD


# ---------- 通知浮层（英文消息映射为中文） ----------

screen notify(message):
    if message:
        zorder 120

        frame:
            xalign 0.5
            ypos 96
            background "vn3_slice_section"
            padding (22, 12, 22, 12)

            text vn3_notify_text(message):
                size 19
                color VN3_GOLD_SOFT

        # 通知条自动隐藏：3 秒后收起，避免与标题 / 分页条叠住不走
        timer 3.0 action Hide("notify")

