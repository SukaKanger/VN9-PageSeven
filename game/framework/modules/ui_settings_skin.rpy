# GENERATED FROM engine_ui
# source: engine_ui/framework/modules/ui_settings_skin.rpy
# engine_rev: 61f0efffba  materialized: 2026-11-29T07:56:11Z
# 禁止在本工程本地编辑样式 / 点位；改动请回引擎单一真源。

# ============================================================
#  VN3 • 设置页主题「096 双切·沙金」磨砂玻璃
#  ------------------------------------------------------------
#  设置页与菜单外壳共用；沙金描边奶油玻璃卡 + 磨砂玻璃按钮。
#  素材来源：RenPyUI_V3_200_20261122/096_双切_沙金 + skin096 玻璃件。
# ============================================================

init offset = 1

image vn3_set_frame = Frame("images/ui/skin096/card_glass.png", 16, 16, 16, 16)
image vn3_set_divider = Frame("gui/decor/divider_h.png", 40, 0, 40, 0)

style vn3_paper_text is vn3_text:
    font "fonts/NotoSerifCJKsc-Regular.otf"
    size 20
    color "#1E1710"

style vn3_paper_small is vn3_text:
    font "fonts/NotoSerifCJKsc-Regular.otf"
    size 16
    color "#382A1C"

style vn3_set_btn is vn3_btn:
    background None
    hover_background Frame("images/ui/skin096/btn_glass_hover.png", 12, 12, 12, 12)
    selected_background None
    insensitive_background None
    xpadding 14
    ypadding 3
style vn3_set_btn_text is vn3_btn_text:
    size 19
    kerning 1.0
    color "#1E1710"
    hover_color "#1E1710"
    selected_color VN3_GOLD_DIM
    insensitive_color "#7A6A56"
    text_align 0.0
    xalign 0.0

style vn3_set_bar is vn3_bar:
    ysize 16
    left_bar Frame("gui/slider/hover_bar.png", 6, 0)
    right_bar Frame("gui/slider/idle_bar.png", 6, 0)
    thumb Transform("gui/slider/idle_thumb.png", zoom=0.55)
    hover_thumb Transform("gui/slider/hover_thumb.png", zoom=0.55)
    thumb_offset 7


# ---------- 共享文本输入框（角色命名 / 存档命名 / 搜索类复用） ----------
# 明文上屏、不禁 IME；白名单 / 长度兜底留在提交侧（见 state 层校验函数）。
style fv_input is input:
    xpadding 14
    ypadding 10

style fv_input_text is input_text:
    font "fonts/NotoSerifCJKsc-Regular.otf"
    color VN3_PAPER_HI
    size 34


# ---------- 位图步进按钮（四态位图控件专用） ----------
# 触控目标 64×64；声音走样式，按钮本体只挂四态位图与动作。
style fv_ctrl_button is image_button:
    xysize (64, 64)
    hover_sound "audio/ui/hover.wav"
    activate_sound "audio/ui/click.wav"


# 菜单左上角的档案头：深褐切角卡，橙色页眉
screen vn3_archive_header(title):
    frame:
        background "vn3_set_frame"
        xpos 44
        ypos 24
        xsize 378
        ysize 96
        padding (26, 12, 22, 12)
        hbox:
            spacing 16
            xfill True
            vbox:
                spacing 2
                text "SEVENTH CLAUSE ARCHIVE":
                    size 10
                    color VN3_GOLD_SOFT
                    kerning 3.2
                text title:
                    size 34
                    color VN3_PAPER
                    kerning 2.0
            text "03":
                size 28
                color VN3_GOLD
                kerning 2.0
                yalign 0.5
                xalign 1.0
