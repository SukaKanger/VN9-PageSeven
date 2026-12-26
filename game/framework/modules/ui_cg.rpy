# GENERATED FROM engine_ui
# source: engine_ui/framework/modules/ui_cg.rpy
# engine_rev: 61f0efffba  materialized: 2026-11-29T07:56:11Z
# 禁止在本工程本地编辑样式 / 点位；改动请回引擎单一真源。

# ============================================================
#  VN3《光蚀之处》• CG 层（24 段动态 CG，手维护侧车）
#  ------------------------------------------------------------
#  - 源：2400×1080 / 20:9 / 60fps / 9.900s 无缝循环 / 无音。
#  - 正文仍 `show cgNN at cg_push_* zorder 100 with dissolve`；
#    尺寸在 show 时由 cg_* transform 按 FV_VIEW_W/H 现算，
#    16:9 桌面自动裁两侧 240px，20:9 手机正好铺满。
#  - 画廊封面走独立目录 images/cg_cover/cgNN.jpg（缩略用，不加载视频）。
# ============================================================

init offset = 1

# ---------- 24 段动态 CG ----------
image cg01 = "images/cg/cg01.webp"
image cg02 = "images/cg/cg02.webp"
image cg03 = "images/cg/cg03.webp"
image cg04 = "images/cg/cg04.webp"
image cg05 = "images/cg/cg05.webp"
image cg06 = "images/cg/cg06.webp"
image cg07 = "images/cg/cg07.webp"
image cg08 = "images/cg/cg08.webp"
image cg09 = "images/cg/cg09.webp"
image cg10 = "images/cg/cg10.webp"
image cg11 = "images/cg/cg11.webp"
image cg12 = "images/cg/cg12.webp"
image cg13 = "images/cg/cg13.webp"
image cg14 = "images/cg/cg14.webp"
image cg15 = "images/cg/cg15.webp"
image cg16 = "images/cg/cg16.webp"
image cg17 = "images/cg/cg17.webp"
image cg18 = "images/cg/cg18.webp"
image cg19 = "images/cg/cg19.webp"
image cg20 = "images/cg/cg20.webp"
image cg21 = "images/cg/cg21.webp"
image cg22 = "images/cg/cg22.webp"
image cg23 = "images/cg/cg23.webp"
image cg24 = "images/cg/cg24.webp"

# ---------- 运镜 transform（尺寸在 show 时按真实画布现算） ----------
# 慢推：1.03 → 1.06，群像/低幅度场景用。
transform cg_push_slow:
    xysize (FV_VIEW_W, FV_VIEW_H)
    fit "cover"
    xalign 0.5
    yalign 0.5
    zoom 1.03
    easeout 5.0 zoom 1.06

# 深推：1.06 → 1.10，聚焦道具/面部用。
transform cg_push_deep:
    xysize (FV_VIEW_W, FV_VIEW_H)
    fit "cover"
    xalign 0.5
    yalign 0.5
    zoom 1.06
    easeout 5.0 zoom 1.10

# 横向慢移：底缩放 1.06，左右 36px。
transform cg_pan_h:
    xysize (FV_VIEW_W, FV_VIEW_H)
    fit "cover"
    xalign 0.5
    yalign 0.5
    zoom 1.06
    easeout 6.0 xoffset 36.0

transform cg_pan_h_l:
    xysize (FV_VIEW_W, FV_VIEW_H)
    fit "cover"
    xalign 0.5
    yalign 0.5
    zoom 1.06
    easeout 6.0 xoffset -36.0

# 斜向慢移：底缩放 1.06，横 30px / 纵 24px。
transform cg_pan_diag:
    xysize (FV_VIEW_W, FV_VIEW_H)
    fit "cover"
    xalign 0.5
    yalign 0.5
    zoom 1.06
    easeout 6.0 xoffset 30.0
    easeout 6.0 yoffset -24.0

transform cg_pan_diag_l:
    xysize (FV_VIEW_W, FV_VIEW_H)
    fit "cover"
    xalign 0.5
    yalign 0.5
    zoom 1.06
    easeout 6.0 xoffset -30.0
    easeout 6.0 yoffset 24.0

# 25-28 槽位（占位）
image cg25 = "images/cg/cg25.webp"
image cg26 = "images/cg/cg26.webp"
image cg27 = "images/cg/cg27.webp"
image cg28 = "images/cg/cg28.webp"
