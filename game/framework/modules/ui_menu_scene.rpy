# ============================================================
#  FluffVN shared UI · 主菜单场景层（布局锚点 / 背景分层 / 共享按钮）
#  ------------------------------------------------------------
#  本模块只承载可复用的场景骨架，作品侧差异全部走 WORK_* 钩子与令牌：
#    · 布局锚点：按当前虚拟画布（1920×1080 / 2400×1080）实算，不写死像素；
#    · 背景：分层渐变可复用；同时兼容“单一整张主菜单图”老用法；
#    · 按钮：对齐母版“纯文字 + 极淡悬停层”，作品侧只改配色（令牌）。
#
#  净室口径：布局思路取自母版主菜单“左列导航垂直居中 + 右下落款”的锚点关系，
#  数值为本层按安全区重算，不搬母版数值表。
# ============================================================

init offset = 1

init python:

    # ---------- 布局锚点实算 ----------

    def fv_menu_layout():
        """按当前画布实算主菜单各区块锚点（px，整数）。"""
        W = int(FV_VIEW_W)
        H = int(FV_VIEW_H)
        margin = int(FV_SAFE_MARGIN)
        safe_w = int(FV_SAFE_W)

        # 左列：导航列贴安全区左缘内移一个设计偏移；列顶锚定母版设计值
        # （母版 vbox 顶边 470px，两档分辨率实机首行顶边均为 484px，不走垂直居中）。
        col_x = margin + 40
        col_w = 286
        btn_h = 66
        btn_gap = 6
        col_rows = 6
        group_h = col_rows * btn_h + (col_rows - 1) * btn_gap
        col_y = 470

        quiet_y = H - 58 - 44

        card_w = 330
        card_x = W - margin - card_w - 84
        card_y = 132

        # Logo 安全带：宽度目标占屏 40%（38%–42% 带内），高度上限约 36% 画高，
        # 顶部留白按母版 2400 设计值 96px 等比缩放。
        logo_top = round(96 * W / 2400.0)
        logo_center_x = margin + safe_w * 0.5
        logo_max_h = round(H * 0.36)
        logo_max_w = safe_w - col_w - 100
        logo_target_ratio = 0.40

        text_right = margin + 58
        text_bottom = 58

        return {
            "view_w": W,
            "view_h": H,
            "margin": margin,
            "safe_w": safe_w,
            "col_x": col_x,
            "col_y": col_y,
            "col_w": col_w,
            "btn_h": btn_h,
            "btn_gap": btn_gap,
            "quiet_y": quiet_y,
            "card_x": card_x,
            "card_y": card_y,
            "card_w": card_w,
            "logo_top": logo_top,
            "logo_center_x": logo_center_x,
            "logo_max_h": logo_max_h,
            "logo_max_w": logo_max_w,
            "logo_target_ratio": logo_target_ratio,
            "text_right": text_right,
            "text_bottom": text_bottom,
        }


    # ---------- 背景：单图 / 分层渐变 分流 ----------

    def _fv_hex_rgba(c):
        c = str(c).lstrip("#")
        if len(c) == 6:
            c += "FF"
        return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4, 6))

    def _fv_rgba_hex(t):
        return "#%02X%02X%02X%02X" % tuple(
            max(0, min(255, round(v))) for v in t)

    def _fv_rgba(color, alpha):
        """把令牌色 + 0~1 透明度烘焙成 8 位 hex（Solid 不收位置参数 alpha）。"""
        c = _fv_hex_rgba(color)
        return _fv_rgba_hex((c[0], c[1], c[2], round(alpha * 255)))

    # 共享按钮悬停 / 选中极淡玻璃层（常态与禁用无底块，对齐母版纯文字观感）。
    FV_BTN_HOVER    = _fv_rgba(VN3_PANEL_HI, 0.16)
    FV_BTN_SELECTED = _fv_rgba(VN3_PANEL_HI, 0.22)

    def fv_menu_bg_target(day=False):
        """决定主菜单背景走哪条路。

        返回 (mode, target)：
          mode ∈ "image" / "gradient"；target 为图路径或标签（image 路用）。
        钩子：
          WORK_MENU_BG_MODE = "auto"（默认）/ "image" / "gradient"
          WORK_BG_MENU_DAY / WORK_BG_MENU_NIGHT（既有作品配置）
        """
        mode = getattr(store, "WORK_MENU_BG_MODE", "auto") or "auto"
        target = fv_get("bg_menu_day" if day else "bg_menu_night")

        if mode == "gradient":
            return ("gradient", target)
        if mode == "image":
            return ("image", target)

        # auto：标签形式（"bg xxx"）视为已入库图；直线路径做 loadable 探测，
        # 探测不到就回退渐变，缺图不崩。
        if isinstance(target, str) and target:
            if target.startswith("bg ") or renpy.loadable(target):
                return ("image", target)
        return ("gradient", target)

    def fv_menu_gradient_bands(day=False):
        """分层渐变带：自上而下 48 条水平带，颜色线性插值，带间 1px 重叠盖发丝缝。

        钩子（可选）：
          WORK_MENU_GRADIENT_TOP / WORK_MENU_GRADIENT_BOTTOM  顶 / 底色
          WORK_MENU_GRADIENT_GLOW                              顶部辉光色
        缺省从令牌层取 PANEL / PANEL_HI / GOLD_DIM，作品只换色不换结构。
        """
        top_c = getattr(store, "WORK_MENU_GRADIENT_TOP", None) or VN3_PANEL
        bot_c = getattr(store, "WORK_MENU_GRADIENT_BOTTOM", None) or VN3_PANEL_HI
        top = _fv_hex_rgba(top_c)
        bot = _fv_hex_rgba(bot_c)
        bands = 48
        H = int(FV_VIEW_H)
        bh = H // bands
        out = []
        for i in range(bands):
            t = i / float(bands - 1) if bands > 1 else 0.0
            rgba = tuple(top[j] + (bot[j] - top[j]) * t for j in range(4))
            y0 = i * bh
            y1 = H if i == bands - 1 else (i + 1) * bh + 1
            out.append((y0, y1, _fv_rgba_hex(rgba)))
        return out

    def fv_menu_glow_strips():
        """顶部辉光：48 条等高水平带，alpha 由 0.12 线性收到 0；
        细分到每级透明度差 <1/255，边界不露台阶硬线。"""
        glow_c = getattr(store, "WORK_MENU_GRADIENT_GLOW", None) or VN3_GOLD_DIM
        gc = _fv_hex_rgba(glow_c)
        H = int(FV_VIEW_H)
        strips = 48
        glow_h = int(H * 0.55)
        out = []
        for i in range(strips):
            t = i / float(strips - 1) if strips > 1 else 0.0
            alpha = 0.12 * (1.0 - t)
            y0 = i * glow_h // strips
            y1 = glow_h if i == strips - 1 else (i + 1) * glow_h // strips
            out.append((y0, y1, _fv_rgba_hex((gc[0], gc[1], gc[2], round(alpha * 255)))))
        return out


# ---------- 共享按钮样式（常态无底块；配色只走令牌） ----------

# 主菜单主入口：对齐母版纯文字；仅悬停 / 选中挂极淡玻璃层，不做实心贴纸块。
style fv_menu_button is button:
    background None
    hover_background Solid(FV_BTN_HOVER)
    selected_background Solid(FV_BTN_SELECTED)
    insensitive_background None
    xsize 286
    ysize 66
    left_padding 8
    right_padding 4
    xpadding 0
    ypadding 0

style fv_menu_button_text is button_text:
    font gui.text_font
    size 41
    kerning -1.5
    bold False
    color VN3_PAPER_HI
    hover_color VN3_PAPER_HI
    selected_color VN3_PAPER_HI
    insensitive_color VN3_FAINT
    outlines [(1, "#0B0806CC", 0, 1)]
    text_align 0.0
    xalign 0.0
    yalign 0.5
    yoffset -3

# 次要入口（关于 / 退出 / 外链）：不挂底板，只靠文字变色。
style fv_menu_quiet_button is button:
    background None
    hover_background None
    selected_background None
    insensitive_background None
    xpadding 2
    ypadding 2

style fv_menu_quiet_button_text is button_text:
    font gui.text_font
    size 22
    kerning 1.6
    color VN3_DIM
    hover_color VN3_GOLD_SOFT
    selected_color VN3_GOLD
    insensitive_color VN3_FAINT


# ---------- 共享行组件 ----------

screen fv_menu_row(mtxt, mact, mok=True, delay=0.0):
    textbutton mtxt:
        action mact
        sensitive mok
        style "fv_menu_button"
        text_style "fv_menu_button_text"
        at vn3_slide_left(delay), vn3_nudge(12), vn3_press


# ---------- 背景分层屏（主菜单 use 本屏） ----------

screen fv_menu_background(day=False):

    $ _bg_mode, _bg_target = fv_menu_bg_target(day)

    if _bg_mode == "image":
        # 老用法：单一整张主菜单图，cover 铺满 + 统一压暗层。
        add Transform(_bg_target, xysize=(FV_VIEW_W, FV_VIEW_H), fit="cover",
                      xalign=0.5, yalign=0.5)
        add Solid("#00000040", xysize=(FV_VIEW_W, FV_VIEW_H))
        if renpy.loadable("images/ui/vignette.png"):
            add Transform("images/ui/vignette.png", xysize=(FV_VIEW_W, FV_VIEW_H),
                          fit="fill") alpha 0.30
    else:
        # 分层渐变：48 条水平带 + 渐隐顶部辉光；不依赖任何作品图片。
        for _y0, _y1, _c in fv_menu_gradient_bands(day):
            add Solid(_c, xysize=(FV_VIEW_W, _y1 - _y0)) ypos _y0
        for _y0, _y1, _c in fv_menu_glow_strips():
            add Solid(_c, xysize=(FV_VIEW_W, _y1 - _y0)) ypos _y0
        if renpy.loadable("images/ui/vignette.png"):
            add Transform("images/ui/vignette.png", xysize=(FV_VIEW_W, FV_VIEW_H),
                          fit="fill") alpha 0.35


# ---------- 主菜单整幅背景栈（主菜单 / 菜单外壳 / 首启须知共用同一套，2026-12-18） ----------
screen fv_menu_backdrop(day=False):
        use fv_menu_background(day)

        if day:
            add Transform("images/ui/vignette.png", xysize=(FV_VIEW_W, FV_VIEW_H), fit="fill") alpha 0.30
            add Solid("#2B1B1233", xysize=(FV_VIEW_W, FV_VIEW_H))

            add Transform("images/ui/scrim_left.png", xysize=(int(FV_VIEW_W * 0.52), FV_VIEW_H), fit="fill") alpha 0.62
            add Transform("images/ui/scrim_left.png", xysize=(int(FV_VIEW_W * 0.52), FV_VIEW_H), fit="fill", xzoom=-1.0, xalign=1.0) alpha 0.62
        else:
            if persistent.reduce_motion:
                add Transform("images/ui/light_warm.png", alpha=0.46, blend="add") xpos 0.075 ypos 0.665 zoom 0.34 at vn3_static_lamp
            else:
                add Transform("images/ui/light_warm.png", alpha=0.46, blend="add") xpos 0.075 ypos 0.665 zoom 0.34 at vn3_lamp_flicker
            add Transform("images/ui/vignette.png", xysize=(FV_VIEW_W, FV_VIEW_H), fit="fill")
            if not persistent.reduce_motion:
                add Solid("#000000") at vn3_blackout

            add Transform("images/ui/scrim_left.png", xysize=(int(FV_VIEW_W * 0.44), FV_VIEW_H), fit="fill") alpha 0.50
            add Transform("images/ui/scrim_left.png", xysize=(int(FV_VIEW_W * 0.44), FV_VIEW_H), fit="fill", xzoom=-1.0, xalign=1.0) alpha 0.50

        # 底色冷暖呼吸：每隔一段时间缓慢升温再退回，不闪不跳。
        if not persistent.reduce_motion:
            add Solid("#C08A4A") at vn3_bg_tone_cycle
