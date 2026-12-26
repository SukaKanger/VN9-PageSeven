# ============================================================================
#  VN9 主题皮肤覆盖（作品级，晚于引擎模块加载）
#  把模块绑定的主题别名 / 通用样式重指向 vn9 部件；不改版式、点位、字号。
#  直接贴图路径的旧件已由 install_skin_vn9.py 落盘替换。
#  配色口径（vn9 tokens + 部件实测）：
#    浅纸表面（dialogue/choice/panel/save_slot/tab/confirm/chapter）→ 深墨字；
#    深底表面（button_primary/gallery_card/nameplate）→ 浅奶油字。
# ============================================================================

init offset = 3

# ---------- 作品层本地语义令牌（保留既有观感色值，不进共享核心令牌层） ----------
define FV_PAPER_INK_STRONG = "#3E2A1F"  # 纸面表面悬停/选中墨色
define FV_HUD_INK          = "#5A3A28"  # 工具栏常态墨色

# ---------- 面板 / 卡片别名 ----------
image vn3_slice_section = Frame("images/ui/vn9/gallery_card.png", 20, 20, 20, 20)
image vn3_slice_paper = Frame("images/ui/vn9/panel_row.png", 16, 16, 16, 16)
image vn3_card_dark = Frame("images/ui/vn9/gallery_card.png", 18, 18, 18, 18)
image vn3_card_dark_hover = Frame("images/ui/vn9/gallery_card.png", 18, 18, 18, 18)
image vn3_card_dark_select = Frame("images/ui/vn9/gallery_card.png", 18, 18, 18, 18)

# ---------- 通用主按钮（深棕底 → 浅奶油字） ----------
style button:
    background Frame("images/ui/vn9/button_primary.png", 14, 14, 14, 14)
    hover_background Frame("images/ui/vn9/button_primary_hover.png", 14, 14, 14, 14)
    selected_background Frame("images/ui/vn9/button_primary_pressed.png", 14, 14, 14, 14)
    insensitive_background Frame("images/ui/vn9/button_primary_disabled.png", 14, 14, 14, 14)

# ---------- 选项按钮（浅纸底 → 深墨字） ----------
style choice_button:
    background Frame("images/ui/vn9/choice.png", 16, 16, 16, 16)
    hover_background Frame("images/ui/vn9/choice_hover.png", 16, 16, 16, 16)

style vn3_choice_btn:
    background Frame("images/ui/vn9/choice.png", 16, 16, 16, 16)
    hover_background Frame("images/ui/vn9/choice_hover.png", 16, 16, 16, 16)
    selected_background Frame("images/ui/vn9/choice_selected.png", 16, 16, 16, 16)
    insensitive_background Frame("images/ui/vn9/choice_disabled.png", 16, 16, 16, 16)

style vn3_choice_btn_text:
    color VN3_PAPER_INK
    hover_color FV_PAPER_INK_STRONG
    selected_color FV_PAPER_INK_STRONG

# ---------- 主操作按钮（深棕底 → 浅奶油字；选项屏 / 确认 / 设置复用） ----------
style vn3_btn:
    background Frame("images/ui/vn9/button_primary.png", 14, 14, 14, 14)
    hover_background Frame("images/ui/vn9/button_primary_hover.png", 14, 14, 14, 14)
    selected_background Frame("images/ui/vn9/button_primary_pressed.png", 14, 14, 14, 14)
    insensitive_background Frame("images/ui/vn9/button_primary_disabled.png", 14, 14, 14, 14)

style button_text:
    color VN3_INK
    hover_color VN3_PAPER_HI
    selected_color VN3_PAPER_HI

style vn3_btn_text:
    color VN3_INK
    hover_color VN3_PAPER_HI
    selected_color VN3_PAPER_HI

# 工具栏文字压在浅纸对白框上 → 深棕墨字
style vn3_hud_tool_text:
    color FV_HUD_INK
    hover_color FV_PAPER_INK_STRONG
    selected_color FV_PAPER_INK_STRONG

# ---------- 主菜单条目：幽灵描边（深底主菜单 → 浅字，沿用引擎默认） ----------
style vn3_menu_button:
    background None
    hover_background Frame("images/ui/vn9/button_ghost_outline_hover.png", 12, 12, 12, 12)
    selected_background Frame("images/ui/vn9/button_ghost_outline_normal.png", 12, 12, 12, 12)
    insensitive_background None

# ---------- 游戏内导航条：行板 / 选中签（浅纸 → 深墨字） ----------
style vn3_nav_button:
    background Frame("images/ui/vn9/panel_row.png", 14, 14, 14, 14)
    hover_background Frame("images/ui/vn9/tab_active.png", 12, 12, 12, 12)
    selected_background Frame("images/ui/vn9/tab_active.png", 12, 12, 12, 12)
    insensitive_background None

style vn3_nav_button_text:
    color VN3_PAPER_INK
    hover_color FV_PAPER_INK_STRONG
    selected_color FV_PAPER_INK_STRONG

# ---------- 滑条 ----------
style vn3_bar:
    left_bar Frame("images/ui/vn9/ui_aux/bar_fill.png", 6, 0)
    right_bar Frame("images/ui/vn9/ui_aux/bar_track.png", 6, 0)
    thumb Transform("images/ui/vn9/ui_aux/slider_thumb.png", zoom=0.55)

# ---------- 滚动条 ----------
style game_menu_vscrollbar:
    thumb Frame("images/ui/vn9/ui_aux/scroll_thumb.png", 4, 4)

style vscrollbar:
    thumb Frame("images/ui/vn9/ui_aux/scroll_thumb.png", 4, 4)
