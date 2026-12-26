# GENERATED FROM engine_ui
# source: engine_ui/framework/modules/ui_choice.rpy
# engine_rev: 61f0efffba  materialized: 2026-11-29T07:56:11Z
# 禁止在本工程本地编辑样式 / 点位；改动请回引擎单一真源。

# ---------- 选项屏（v2 · 实测文本高度动态排布） ----------
# 排布口径（虚拟画布高 1080，宽 1920–2520）：
#   1. 先按按钮内容宽度实测每条文案换行后的渲染高度，再给按钮分配显式 ysize，
#      不再用固定 vbox spacing + 固定 ypos 假设单行高度；
#   2. 最大宽度 720（窄于「屏宽 - 两侧 64 边距」），文案在内容宽内逐字换行，
#      多行展开不截断、不省略；纵向最小间距 14；
#   3. 选项块落在对白框上方安全带：顶 110，底 = 对白框顶边 - 26；
#      一屏放不下时进纵向 viewport 滚动（拖拽 / 滚轮均可），不做分页——
#      并列选项必须同屏对比，分页会切断决策上下文；滚动保留全部选项可比性；
#   4. zorder 10：高于对白窗 / 工具栏（默认 1），低于 confirm(110) / notify(120)；
#      立绘 zorder 0、CG 100 属图像层，屏幕层恒在其上，选项不被立绘压住。

init python:

    def vn3_choice_layout(items):
        """实测每条选项文案在限定宽度内换行后的渲染高度，返回布局表。

        口径与下方样式一致：字号 26、行间距 6、按钮 xpadding 24 / ypadding 10；
        内容宽 = 按钮宽 - 2*xpadding。返回总高、是否超屏、按钮几何与安全带范围。
        """
        sw = config.screen_width
        sh = config.screen_height

        margin_x = 64
        max_w = min(720, sw - 2 * margin_x)
        text_size = 26
        line_spacing = 6
        xpad = 24
        ypad = 10
        gap = 14
        content_w = max_w - 2 * xpad

        rows = []
        total_h = 0
        for caption, action, kw in items:
            t = Text(
                caption,
                size=text_size,
                line_spacing=line_spacing,
                kerning=1.0,
                font=gui.text_font,
            )
            _tw, th = t.size(content_w, 4096)
            # 底板 Frame 14px 切片余量 + 4px 安全间隙，避免实测行高超出固定 ysize 侵入下行。
            btn_h = th + 2 * ypad + 4
            rows.append({
                "caption": caption,
                "action": action,
                "kw": kw,
                "btn_h": btn_h,
                "content_w": content_w,
            })
            total_h += btn_h

        # 对白窗：yalign 1.0、yoffset -18、ysize 270，顶边 = sh - 18 - 270。
        band_top = 110
        band_bottom = sh - 18 - 270 - 26
        band_h = max(120, band_bottom - band_top)
        need_h = total_h + gap * max(0, len(rows) - 1)
        return {
            "rows": rows,
            "max_w": max_w,
            "content_w": content_w,
            "band_top": band_top,
            "band_h": band_h,
            "gap": gap,
            "overflow": need_h > band_h,
            "total_h": total_h,
            "need_h": need_h,
        }


style vn3_choice_btn is button:
    background Frame("gui/button/idle_background.png", 14, 14, 14, 14)
    hover_background Frame("gui/button/hover_background.png", 14, 14, 14, 14)
    selected_background Frame("gui/button/pressed_background.png", 14, 14, 14, 14)
    insensitive_background Frame("gui/button/pressed_background.png", 14, 14, 14, 14)
    xpadding 24
    ypadding 10

style vn3_choice_btn_text is button_text:
    font gui.text_font
    size 26
    kerning 1.0
    line_spacing 6
    textalign 0.5
    xalign 0.5
    color VN3_PAPER_INK
    hover_color VN3_PAPER_HI
    selected_color VN3_PAPER_HI
    insensitive_color "#8D7A68"


screen choice(items):
    zorder 10

    $ _cl = vn3_choice_layout(items)
    $ store._cl_rows_log = (getattr(store, "_cl_rows_log", None) or []) + [[(r["caption"], r["btn_h"]) for r in _cl["rows"]]]
    $ store._cl_debug = {"max_w": _cl["max_w"], "content_w": _cl["content_w"], "band_top": _cl["band_top"], "band_h": _cl["band_h"], "gap": _cl["gap"], "overflow": _cl["overflow"], "total_h": _cl["total_h"], "need_h": _cl["need_h"], "rows": [{"caption": r["caption"], "btn_h": r["btn_h"]} for r in _cl["rows"]]}
    vbox:
        spacing _cl["gap"]
        xalign 0.5
        ypos 540

        for i, row in enumerate(_cl["rows"]):
            textbutton row["caption"]:
                action row["action"]
                style "vn3_btn"
                text_style "vn3_btn_text"
                xsize 640
                text_size 26
                text_xalign 0.5
                at vn3_row_in(vn3_stagger(i)), vn3_nudge(12)





