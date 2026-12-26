# GENERATED FROM engine_ui
# source: engine_ui/framework/modules/ui_mainmenu.rpy
# engine_rev: 61f0efffba  materialized: 2026-11-29T07:56:11Z
# 禁止在本工程本地编辑样式 / 点位；改动请回引擎单一真源。

# ============================================================
#  FluffVN 引擎 · 主菜单 + 右下发行区
#  ------------------------------------------------------------
#  母版 ui/vn3_mainmenu.rpy 整屏照搬：沙金夜校底、大字流金 logo、
#  左侧沙金磨砂玻璃菜单条、右侧半透明玻璃进度卡、右下发行区与群号。
#  点位锚点由核心层 fw_menu_anchors() 按横/竖屏实算（竖屏上下堆叠），
#  不再在屏内写死 xpos/ypos；文案 / 外链 / 动效保留本部口径。
#  落款出品方文案走可选配置 WORK_PUBLISHER（缺省保留母版落款）。
#  社交外链与群号属作品发行信息，接入新作时由作品方替换，见 CLONE_SPEC。
# ============================================================

init offset = 1

define VN3_QQ_GROUP_URL = (
    "https://qun.qq.com/universal-share/share?ac=1&authKey=5Q69Rmy6XI3lLsq47j9PWIvTMA%2BHuabx8YWqCGA0bNz6n%2FEvUFEgG7t1SNlyRhUT"
    "&busi_data=eyJncm91cENvZGUiOiIxMTM0MjQwMTIyIiwidG9rZW4iOiJSWlN3VDMvUzhUcW9wV2R5c2tibmpYcFZpR242WlU5NVplN2JERzZQdjd6TkNjTStqWjFEMDNLa0NSOTVKMzVsIiwidWluIjoiMjc5MDYyMzIxMiJ9"
    "&data=gGL0V2YnhmORcwB8pjgnguQnORuaNpEp6Oztip7PG5KluRSHMZiagasbsZRPvs90HGq6QkBTBAyDO76-D8aKwQ"
    "&svctype=4&tempid=h5_group_info")


init python:

    # 落款出品方：作品配置可覆盖；缺省保留母版落款。
    WORK_PUBLISHER = getattr(store, "WORK_PUBLISHER", "SukaKanger Produced。")

    def vn3_play_menu_music():
        """主菜单 BGM 兜底：config.main_menu_music 没接管时强制播 title。"""
        try:
            cur = renpy.audio.music.get_playing("music")
            if not cur or "title" not in str(cur):
                renpy.audio.music.play("audio/bgm/bgm_title.mp3", channel="music",
                                 loop=True, fadein=1.0)
        except Exception:
            pass


screen vn3_menu_row(mtxt, mact, mok=True, delay=0.0, tstyle="vn3_menu_button_text"):
    textbutton mtxt:
        action mact
        sensitive mok
        style "vn3_menu_button"
        text_style tstyle
        at vn3_slide_left(delay), vn3_nudge(12), vn3_press


screen main_menu():
    tag menu

    on "show" action Function(vn3_play_menu_music)

    $ day = vn3_is_day() and vn3_day_bg_ok()
    $ m_sub = "#F3ECE0" if day else "#DCCDBC"
    $ m_gold = VN3_GOLD
    $ m_faint = "#A8886F" if day else "#9E8571"
    $ _ma = fw_menu_anchors()
    $ _pp2 = fw_is_portrait()

    # 三场景空镜轮播（10 秒一换，溶解过渡）；减少动画时退回静态夜校。
    # 背景：分层渐变 / 单图由 fv_menu_background 分流（见 ui_menu_scene.rpy）；
    # 作品侧 WORK_MENU_BG_MODE 决定走渐变还是整张主菜单图。
    use fv_menu_backdrop(day)

    # —— 主标：按字形 alpha 包围盒去透明边后居中；顶边安全边距 / 限高走作品配置 ——
    $ _lg = fv_logo_layout()
    add Transform(WORK_LOGO_SRC, crop=_lg["crop"], zoom=_lg["zoom"]):
        xalign _lg["center_x"]
        ypos _lg["top"]
        at vn3_title_breathe

    # —— 菜单列：锚点由 fw_menu_anchors() 实算（横屏左列 / 竖屏居中堆叠）——
    vbox:
        xpos _ma["nav_x"]
        ypos _ma["nav_y"]
        spacing 6
        xsize _ma["nav_w"]

        use vn3_menu_row("开始新游戏", Start(), True, 0.04)
        use vn3_menu_row("继续游戏", Continue(), renpy.newest_slot() is not None, 0.07)
        use vn3_menu_row("读取存档", ShowMenu("load"), True, 0.10)
        use vn3_menu_row("章节选择", ShowMenu("vn3_chapter_select"), True, 0.13)
        use vn3_menu_row("CG 画廊", ShowMenu("gallery"), True, 0.16)
        use vn3_menu_row("设置", ShowMenu("preferences"), True, 0.19)

        # [D18] 角色档案入口：当前版本隐藏，代码保留待重做（未删除工程文件）。
        # 一键恢复：取消下一行注释即可把入口挂回主菜单；对应 characters 屏待重做后再接通。
        # use vn3_menu_row("角色档案", ShowMenu("characters"), True, 0.22)

    # 左下：关于 / 退出（锚点随横屏 / 竖屏实算）
    hbox:
        xpos _ma["quiet_x"]
        ypos _ma["quiet_y"]
        spacing 44

        textbutton "关于":
            style "vn3_quick_button"
            text_style "vn3_quick_button_text"
            text_size 22
            action ShowMenu("about")

        textbutton "退出":
            style "vn3_quick_button"
            text_style "vn3_quick_button_text"
            text_size 22
            action Quit(confirm=True)

    # 右侧：雾线式透明进度，无卡片、无边框，仅标题与细分隔线
    $ ch_n, cg_n, end_n = vn3_progress()

    vbox:
        xpos _ma["card_x"]
        ypos _ma["card_y"]
        xsize _ma["card_w"]
        spacing 16

        text "进　度":
            size 17
            color VN3_GOLD
            kerning 8
            outlines [(1, "#0B0806B3", 0, 1)]

        add Solid("#C9A46C") xysize (_ma["card_w"], 1) alpha 0.72

        fixed:
            xsize _ma["card_w"]
            ysize 40
            text "正文章节":
                size 17
                color "#F0E6D6"
                font gui.text_font
                yalign 0.5
                outlines [(1, "#0B0806B3", 0, 1)]
            hbox:
                xalign 1.0
                yalign 0.5
                spacing 5
                text "[ch_n]":
                    size 29
                    color VN3_GOLD_SOFT
                    font gui.bold_text_font
                    outlines [(1, "#0B0806B3", 0, 1)]
                text "/ [VN3_CHAPTER_TOTAL]":
                    size 13
                    color "#B7A184"
                    yalign 0.5
                    yoffset 9

        add Solid("#C9A46C") xysize (_ma["card_w"], 1) alpha 0.45

        fixed:
            xsize _ma["card_w"]
            ysize 40
            text "CG":
                size 17
                color "#F0E6D6"
                font gui.text_font
                yalign 0.5
                outlines [(1, "#0B0806B3", 0, 1)]
            hbox:
                xalign 1.0
                yalign 0.5
                spacing 5
                text "[cg_n]":
                    size 29
                    color VN3_GOLD_SOFT
                    font gui.bold_text_font
                    outlines [(1, "#0B0806B3", 0, 1)]
                text "/ [VN3_CG_TOTAL]":
                    size 13
                    color "#B7A184"
                    yalign 0.5
                    yoffset 9

        add Solid("#C9A46C") xysize (_ma["card_w"], 1) alpha 0.45

        fixed:
            xsize _ma["card_w"]
            ysize 40
            text "结局":
                size 17
                color "#F0E6D6"
                font gui.text_font
                yalign 0.5
                outlines [(1, "#0B0806B3", 0, 1)]
            hbox:
                xalign 1.0
                yalign 0.5
                spacing 5
                text "[end_n]":
                    size 29
                    color VN3_GOLD_SOFT
                    font gui.bold_text_font
                    outlines [(1, "#0B0806B3", 0, 1)]
                text "/ [VN3_ENDING_TOTAL]":
                    size 13
                    color "#B7A184"
                    yalign 0.5
                    yoffset 9

    use promo_tab

    text "[WORK_PUBLISHER]":
        size 20
        color "#E0D0B8"
        kerning 1
        xalign (1.0 if not _pp2 else 0.5)
        yalign 1.0
        xoffset (-58 if not _pp2 else 0)
        yoffset (-58 if not _pp2 else -40)

    text "[config.version]":
        size 14
        color "#D8C8AE"
        xalign (1.0 if not _pp2 else 0.5)
        yalign 1.0
        xoffset (-58 if not _pp2 else 0)
        yoffset (-26 if not _pp2 else -16)


# ---------- 右下发行区：外链按钮（仅链接，不涉及发布动作） ----------

screen vn3_bob_text(s, size=20, color=VN3_GOLD, step=0.10, total=2.0):
    hbox:
        spacing 0
        for i, ch in enumerate(s):
            text ch:
                size size
                color color
                kerning 1.0
                at vn3_char_hop(i * step, total)


screen promo_tab():
    zorder 5

    $ p_day = vn3_is_day() and vn3_day_bg_ok()
    $ p_gold = VN3_GOLD
    $ p_dim = "#C9B6A3" if p_day else "#B39A85"
    $ p_itch = WORK_ITCH_URL or WORK_URL_VLINK
    $ p_vlink = WORK_URL_VLINK
    $ p_yuedong = WORK_URL_YUEDONG or ""
    $ _pp = fw_is_portrait()

    vbox:
        xsize (570 if not _pp else int(fw_metrics()["safe_w"]))
        xalign (1.0 if not _pp else 0.5)
        xoffset (-12 if not _pp else 0)
        yalign 1.0
        yoffset (-112 if not _pp else -70)
        spacing 10

        hbox:
            spacing 34
            xalign 0.5

            button:
                background None
                hover_background None
                padding (0, 0)
                action Function(renpy.open_url, p_itch)
                use vn3_bob_text("下载最新版", 26, p_gold, 0.09, 1.9)

            button:
                background None
                hover_background None
                padding (0, 0)
                action Function(renpy.open_url, p_vlink)
                use vn3_bob_text("赞助我们", 26, p_gold, 0.09, 1.9)

        vbox:
            spacing 8
            xalign 0.5

            hbox:
                spacing 24
                xalign 0.5
                textbutton "itch.io 发行页":
                    style "vn3_quick_button"
                    text_style "vn3_quick_button_text"
                    text_size 18
                    text_color p_dim
                    action Function(renpy.open_url, p_itch)
                textbutton "VLink 聚合":
                    style "vn3_quick_button"
                    text_style "vn3_quick_button_text"
                    text_size 18
                    text_color p_dim
                    action Function(renpy.open_url, p_vlink)

            hbox:
                spacing 20
                xalign 0.5
                textbutton "B站":
                    style "vn3_quick_button"
                    text_style "vn3_quick_button_text"
                    text_size 18
                    text_color p_dim
                    action Function(renpy.open_url, WORK_URL_BILI)
                textbutton "爱发电":
                    style "vn3_quick_button"
                    text_style "vn3_quick_button_text"
                    text_size 18
                    text_color p_dim
                    action Function(renpy.open_url, WORK_URL_AFDIAN)
                textbutton "GitHub":
                    style "vn3_quick_button"
                    text_style "vn3_quick_button_text"
                    text_size 18
                    text_color p_dim
                    action Function(renpy.open_url, WORK_URL_GITHUB)
                textbutton "抖音":
                    style "vn3_quick_button"
                    text_style "vn3_quick_button_text"
                    text_size 18
                    text_color p_dim
                    action Function(renpy.open_url, WORK_URL_DOUYIN)

            hbox:
                xalign 0.5
                textbutton "悦动字体":
                    style "vn3_quick_button"
                    text_style "vn3_quick_button_text"
                    text_size 18
                    text_color p_dim
                    action (Function(renpy.open_url, p_yuedong) if p_yuedong else Function(renpy.notify, "悦动字体链接待补"))

            hbox:
                xalign 0.5
                textbutton "玩家交流群　QQ 1134240122（点击加入）":
                    style "vn3_quick_button"
                    text_style "vn3_quick_button_text"
                    text_size 17
                    text_color p_gold
                    action Function(renpy.open_url, VN3_QQ_GROUP_URL)
