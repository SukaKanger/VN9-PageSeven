# GENERATED FROM engine_ui
# source: engine_ui/framework/modules/ui_shell.rpy
# engine_rev: 61f0efffba  materialized: 2026-11-29T07:56:11Z
# 禁止在本工程本地编辑样式 / 点位；改动请回引擎单一真源。

# ============================================================
#  VN3 • 菜单外壳（覆盖 screens.rpy 的 game_menu）
#  ------------------------------------------------------------
#  底图沿用 081 暖褐夜教室 + 081 硬切角橙框，
#  左侧导航中文，返回键上提并挂 back 声；进菜单翻页声 page.wav。
#  构成对齐 VN2 ui2/05_menu_shell.rpy。
# ============================================================

init offset = 1

init python:
    # ---- 菜单组居中（2026-12-18）：导航列 + 内容列作为整体在画布水平居中 ----
    FV_MENU_NAV_W = 320
    FV_MENU_CONTENT_W = 1534   # 24 左边距 + 1500 视口 + 10 右边距（1920 设计带）

    def fv_menu_group_w():
        if fw_is_portrait():
            return int(FV_SAFE_W)
        return int(min(FV_SAFE_W, FV_MENU_NAV_W + FV_MENU_CONTENT_W))

    def fv_menu_x0():
        # 返回 int：Ren'Py 的 xpos 收到 float 会按比例解释，必须给像素整数
        return int(round((FV_VIEW_W - fv_menu_group_w()) / 2.0))

    def vn3_reset_nav_hover():
        # 跨屏跳转后旧焦点会残留在新导航的某一行上；Button.focus() 会把
        # 焦点行挂成 hover 底块/金字，看起来像第二条高亮。进外壳屏时
        # 直接清空存储焦点并 unfocus 旧控件，导航只留当前页 selected。
        import renpy.display.focus as _rf
        try:
            cur = _rf.get_focused()
            if cur is not None:
                try:
                    cur.unfocus(default=True)
                except Exception:
                    pass
            _rf.set_focused(None, None, None)
        except Exception:
            pass

        try:
            import renpy.game as _g
            _g.context().scene_lists.focused = None
        except Exception:
            pass

        # 测试框架会用自己缓存的鼠标坐标覆盖真实指针位置；
        # 不清掉的话，旧点击坐标会在新导航上重新命中一行并挂上悬停。
        try:
            import renpy.test.testmouse as _tm
            _tm.mouse_pos = None
        except Exception:
            pass

        import renpy.exports as _rex
        sd = _rex.get_screen("game_menu")
        if sd is None:
            return

        def _walk(d):
            if d is None:
                return
            if hasattr(d, "is_hovered"):
                d.is_hovered = False
            for c in [getattr(d, "child", None)] + list(getattr(d, "children", []) or []):
                if c is not None:
                    _walk(c)

        _walk(getattr(sd, "child", sd))

style game_menu_outer_frame:
    background None
    yfill True

style game_menu_navigation_frame:
    background None
    xsize 320
    yfill True

style game_menu_viewport:
    xsize 1500

style game_menu_content_frame:
    left_margin 24
    right_margin 10
    top_margin 6
    yfill True

style game_menu_label_text is gui_label_text:
    color "#C9A46C"
    size 34
    kerning 1.5
    outlines []

style return_button_text is navigation_button_text:
    color "#F4ECDC"
    hover_color "#E0B876"
    selected_color "#E0B876"
    size 26
    xalign 0.5

style return_button:
    background Frame("images/ui/skin096/panel_glass.png", 14, 14, 14, 14)
    hover_background Frame("images/ui/skin096/panel_glass.png", 14, 14, 14, 14)
    selected_background Frame("images/ui/skin096/panel_glass.png", 14, 14, 14, 14)
    xsize 200
    ysize 64
    xpadding 14
    ypadding 8
    yoffset -96
    activate_sound "audio/ui/back.wav"
    hover_sound "audio/ui/hover.wav"

# 竖屏顶栏导航：窄条芯片按钮，宽度随文字，横向自动换行，不再占左侧整栏。
style vn3_nav_button_p is vn3_nav_button:
    xsize 120
    ysize 44
    left_padding 16
    right_padding 16
    top_padding 0
    bottom_padding 0

style vn3_nav_button_p_text is vn3_nav_button_text:
    size 18
    xalign 0.5
    kerning 1.0


screen vn3_nav():

    if fw_is_portrait():

        hbox:
            xpos FV_SAFE_MARGIN
            ypos 104
            xsize FV_SAFE_W
            spacing 10
            box_wrap True

            if main_menu:
                textbutton "开始新游戏" style "vn3_nav_button_p" text_style "vn3_nav_button_p_text" action Start()
                textbutton "读取存档" style "vn3_nav_button_p" text_style "vn3_nav_button_p_text" action ShowMenu("load")
            else:
                textbutton "回想" style "vn3_nav_button_p" text_style "vn3_nav_button_p_text" action ShowMenu("history")
                textbutton "存档" style "vn3_nav_button_p" text_style "vn3_nav_button_p_text" action ShowMenu("save")
                textbutton "读取" style "vn3_nav_button_p" text_style "vn3_nav_button_p_text" action ShowMenu("load")

            textbutton "章节" style "vn3_nav_button_p" text_style "vn3_nav_button_p_text" action ShowMenu("vn3_chapter_select")
            textbutton "画廊" style "vn3_nav_button_p" text_style "vn3_nav_button_p_text" action ShowMenu("gallery")
            textbutton "设置" style "vn3_nav_button_p" text_style "vn3_nav_button_p_text" action ShowMenu("preferences")
            textbutton "帮助" style "vn3_nav_button_p" text_style "vn3_nav_button_p_text" action ShowMenu("help")

            if not main_menu:
                textbutton "主菜单" style "vn3_nav_button_p" text_style "vn3_nav_button_p_text" action MainMenu()

            textbutton "关于" style "vn3_nav_button_p" text_style "vn3_nav_button_p_text" action ShowMenu("about")

            if renpy.variant("pc"):
                textbutton "退出" style "vn3_nav_button_quiet" text_style "vn3_nav_button_p_text" action Quit(confirm=not main_menu)

    else:

        vbox:
            xpos (fv_menu_x0() + 56)
            ypos 236
            spacing 5

            if main_menu:

                textbutton "开始新游戏" style "vn3_nav_button" text_style "vn3_nav_button_text" action Start()
                textbutton "读取存档" style "vn3_nav_button" text_style "vn3_nav_button_text" action ShowMenu("load")

            else:

                textbutton "回想" style "vn3_nav_button" text_style "vn3_nav_button_text" action ShowMenu("history")
                textbutton "存档" style "vn3_nav_button" text_style "vn3_nav_button_text" action ShowMenu("save")
                textbutton "读取" style "vn3_nav_button" text_style "vn3_nav_button_text" action ShowMenu("load")

            textbutton "章节选择" style "vn3_nav_button" text_style "vn3_nav_button_text" action ShowMenu("vn3_chapter_select")
            textbutton "CG 画廊" style "vn3_nav_button" text_style "vn3_nav_button_text" action ShowMenu("gallery")
            textbutton "设置" style "vn3_nav_button" text_style "vn3_nav_button_text" action ShowMenu("preferences")
            textbutton "帮助" style "vn3_nav_button" text_style "vn3_nav_button_text" action ShowMenu("help")

            if not main_menu:
                textbutton "主菜单" style "vn3_nav_button" text_style "vn3_nav_button_text" action MainMenu()

            textbutton "关于" style "vn3_nav_button" text_style "vn3_nav_button_text" action ShowMenu("about")

            if renpy.variant("pc"):
                textbutton "退出" style "vn3_nav_button_quiet" text_style "vn3_nav_button_text" action Quit(confirm=not main_menu)


screen game_menu(title, scroll=None, yinitial=0.0, spacing=0, menu_bg=False):

    style_prefix "game_menu"

    # 进菜单时翻页声，给界面切换一个听觉落点
    on "show" action Play("sound", "audio/ui/page.wav")

    # 跨屏点击后旧焦点/悬停会残留在新导航上；清焦点 + 复位悬停标记，
    # 再把指针挪到右上空白角，导航只留当前页一个选中态。
    on "show" action [Function(vn3_reset_nav_hover), Function(renpy.set_mouse_pos, FV_VIEW_W - 48, 36)]

    if main_menu:
        $ _menu_day = fv_is_day() and fv_day_bg_ok()
        use fv_menu_backdrop(_menu_day)
    else:
        # 从游戏内打开：默认透出当前场景；设置页强制沿用主菜单同款背景栈，
        # 不再是一块纯黑，也不再和主菜单换一套叠层（2026-12-18 修背景跑位）。
        if menu_bg:
            use fv_menu_backdrop(fv_is_day() and fv_day_bg_ok())
            add Solid("#0B080666")
        else:
            add Solid("#0B0806A6")
    add Transform("images/ui/scrim_left.png", xysize=(int(FV_VIEW_W * 0.50), FV_VIEW_H), fit="fill") alpha 0.56
    add Transform("images/ui/scrim_left.png", xysize=(int(FV_VIEW_W * 0.50), FV_VIEW_H), fit="fill", xzoom=-1.0, xalign=1.0) alpha 0.56
    add Transform("images/ui/vignette.png", xysize=(FV_VIEW_W, FV_VIEW_H), fit="fill") alpha 0.32

    $ _p_port = fw_is_portrait()
    $ _p_nav_w = FV_MENU_NAV_W
    $ _p_group_w = fv_menu_group_w()
    $ _p_content_w = (FV_SAFE_W if _p_port else max(280, _p_group_w - _p_nav_w - 34))

    frame:
        style "game_menu_outer_frame"
        xsize _p_group_w
        xalign 0.5

        hbox:
            yfill True

            frame:
                style "game_menu_navigation_frame"
                xsize (0 if _p_port else _p_nav_w)

            frame:
                style "game_menu_content_frame"
                xsize _p_content_w
                ypos (176 if _p_port else 0)

                if scroll == "viewport":

                    viewport:
                        yinitial yinitial
                        scrollbars "vertical"
                        mousewheel True
                        draggable True
                        pagekeys True

                        side_yfill True

                        vbox:
                            spacing spacing

                            transclude

                elif scroll == "vpgrid":

                    vpgrid:
                        cols 1
                        yinitial yinitial

                        scrollbars "vertical"
                        mousewheel True
                        draggable True
                        pagekeys True

                        side_yfill True

                        spacing spacing

                        transclude

                else:

                    transclude

    use vn3_nav

    textbutton "返回":
        style "return_button"
        xpos (fv_menu_x0() + 96)
        action Return()

    # 页标题：纯文字落左上，不套皮肤切片档案卡（撕裂/毛边装饰不压标题区）
    fixed:
        xpos (fv_menu_x0() + 46)
        ypos 28
        text title:
            size 34
            color VN3_GOLD
            kerning 2.0

    if main_menu:
        key "game_menu" action ShowMenu("main_menu")




