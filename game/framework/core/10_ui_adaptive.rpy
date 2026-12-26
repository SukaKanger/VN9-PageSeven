# ============================================================
#  FluffVN 契约版 · 连续比例自适应画布 + 焦点裁切（Adapter Layer）
#  ------------------------------------------------------------
#  旧实现按固定宽高比档位（16:9 / 20:9 / 21:9）枚举硬切，换机型就出黑边或
#  切脸。本层改为连续比例自适应：以 1920×1080（横屏安全核心）/ 1080×1620
#  （竖屏 2:3 安全核心）为双参考锚点，读真实屏幕可用尺寸推导有效画布 /
#  安全区 / cover 取景窗口，不再预设任何固定比例档位。
#
#  连续画布规则（纯函数，中间值连续无跳变）：
#   · 横屏（ratio ≥ FW_PORTRAIT_RATIO）：cover 铺满，以 max(宽适配, 高适配)
#     放大画布，短边方向溢出交焦点裁切（fw_cover_crop / focus_x）；
#   · 竖屏（ratio < FW_PORTRAIT_RATIO）：contain 纳入 1080×1620 竖屏参考框，
#     真竖屏重排（UI 按竖屏坐标排布），不把 1920×1080 画布等比缩小塞进去；
#   · 超过 22:9：有效画布夹到 22:9 上限，多余部分留边，不无限拉伸；
#   · 尺寸非正或除零风险一律回落安全核心。
#
#  cover + 焦点裁切：
#   · 背景 / CG 统一走 fw_cover_crop()，围绕 focus_x 左右移动取景窗口；
#   · 默认焦点 0.5；偏侧素材由作品元数据表 WORK_CG_FOCUS 覆盖（0.0–1.0），
#     表内缺项自动回落 0.5；焦点靠近边缘时窗口夹在图内，不露图外空白。
#
#  触控命中区：母版层统一抬到 44dp 等效（FW_TOUCH_MIN），不在逐个按钮上打补丁。
#
#  度量为纯函数：输入物理尺寸，输出全部派生量；缓存于 renpy.session（不进存档、
#  不持久化），仅在物理尺寸 / 开关签名变化时重算；运行期回调不回写 config。
# ============================================================

init offset = -3

# ---- 对外 store 层默认值（可被 persistent 覆盖；不进入存档状态机）----
define fluffvn_wide_aspect_enabled = True
define fluffvn_wide_aspect_strategy = "fill"


init -3 python:

    # ============ 基准锚点与比例常量（不是像素结果，不枚举档位）============

    FW_BASE_W = 1920.0
    FW_BASE_H = 1080.0
    FW_BASE_RATIO = FW_BASE_W / FW_BASE_H          # 16:9 安全核心

    # 竖屏参考锚点：6:9 = 1080×1620（2:3）竖屏视口。
    FW_PORTRAIT_W = 1080.0
    FW_PORTRAIT_H = 1620.0
    FW_PORTRAIT_RATIO_REF = FW_PORTRAIT_W / FW_PORTRAIT_H

    # ---- P1 画布方向：init 期一次定，运行期不改，切向必须重启进程 ----
    # 优先级：env FV_ORIENTATION=landscape|portrait（QA/打包覆盖）
    #         > persistent.fv_orientation（玩家常设）> 默认 landscape。
    # 依据（Ren'Py 8.5.3 启动顺序，main.py）：persistent.init()/update() 在
    # initcode 执行之前完成，并已绑定到 store.persistent，故 init python 可读 persistent。
    # 默认恒 landscape：不会因某台机器上次选过竖屏就被锁死成竖屏。
    import os as _fw_os
    def _fw_resolve_orientation():
        env = _fw_os.environ.get("FV_ORIENTATION", "").strip().lower()
        if env in ("portrait", "landscape"):
            return env
        if _fw_os.environ.get("FW_PORTRAIT", "") == "1":
            return "portrait"  # 旧 QA 别名，兼容既有取证脚本
        try:
            stored = getattr(persistent, "fv_orientation", None)
        except Exception:
            stored = None
        if stored in ("portrait", "landscape"):
            return stored
        return "landscape"

    FW_ORIENTATION = _fw_resolve_orientation()
    FW_PORTRAIT_FORCE = (FW_ORIENTATION == "portrait")
    _fvp = _fw_os.environ.get("FW_PORTRAIT_VIEW", "1080x1620").strip().lower()
    if "x" in _fvp:
        _fvpw, _fvph = _fvp.split("x", 1)
        try:
            FW_PORTRAIT_VIEW_W = float(_fvpw)
            FW_PORTRAIT_VIEW_H = float(_fvph)
        except Exception:
            FW_PORTRAIT_VIEW_W, FW_PORTRAIT_VIEW_H = FW_PORTRAIT_W, FW_PORTRAIT_H
    else:
        FW_PORTRAIT_VIEW_W, FW_PORTRAIT_VIEW_H = FW_PORTRAIT_W, FW_PORTRAIT_H

    FW_MAX_RATIO = 22.0 / 9.0                        # 超宽硬上限，超出部分留边

    # 最小边距占有效画布宽 / 高的比例（比例常量，非 px）。
    FW_MIN_MARGIN_X_RATIO = 0.035
    FW_MIN_MARGIN_Y_RATIO = 0.035

    # 立绘可见高度占虚拟高度的比例（比例常量）。
    FW_SPRITE_HEIGHT_RATIO = 0.80

    # 16:9 基准下左右槽位相对中心的半幅（比例常量）。
    FW_BASE_SLOT_SPREAD = 0.34

    # ---- UI 锚点 / 尺寸比例常量（相对固定虚拟画布，非写死 px；七部统一口径）----
    # 旧写死值：nav_w 286 / card_w 300 / promo_w 570（基准宽 1920），btn_h 66 /
    # btn_gap 6（基准高 1080）。下面把它们拆成比例系数，锚点 = 系数 × 画布尺寸。
    FW_NAV_W_RATIO = 286.0 / FW_BASE_W          # 0.1490
    FW_CARD_W_RATIO = 300.0 / FW_BASE_W         # 0.15625
    FW_PROMO_W_RATIO = 570.0 / FW_BASE_W        # 0.2969
    FW_BTN_H_RATIO = 66.0 / FW_BASE_H          # 0.0611
    FW_BTN_GAP_RATIO = 6.0 / FW_BASE_H
    FW_CARD_H_RATIO = 240.0 / FW_BASE_H
    FW_PROMO_H_RATIO = 250.0 / FW_BASE_H
    FW_MENU_COL_ROWS = 6

    # 启动窗兜底校正阈值：物理宽 / 高 / 比例越界即拉回合理 16:9，且不回写画布。
    FW_START_MIN_W = 1280.0
    FW_START_MIN_H = 720.0
    FW_START_RATIO_LO = 0.9
    FW_START_RATIO_HI = 2.5
    FW_START_FILL = 0.80

    # 竖屏判定阈值：物理宽高比低于该值，按竖屏降级规则处理。
    FW_PORTRAIT_RATIO = 0.9

    # 宽 / 窄判定容差。
    FW_WIDE_EPS = 0.001

    # crop_safe：中央安全窗口相对安全矩形的保留系数（<1 向中央收敛）。
    FW_CROP_SAFE_KEEP = 0.86

    # 边带渐变底色（全不透明；RGB 元组，不走裸 #rrggbb）。
    # 边缘对齐面板深色 #181A20，与画布外清屏底色同口径。
    FW_BAND_RGB = (24, 26, 32)
    FW_BAND_CENTER_RGB = (48, 54, 35)
    FW_BAND_ALPHA = 255

    # 44dp 等效命中区（虚拟单位）。
    # 换算链：真机 2388×1080 @480dpi → dp 高 = 1080/(480/160) = 360dp；
    # 44dp = 132 物理 px；虚拟画布以 1080 为高，等价命中区 ≥ 132 个虚拟单位，
    # 宽同理 ≥ 132。此即“44dp 等效”的判据。
    FW_TOUCH_MIN = 132.0

    # 极端窄比例下文字缩放下限：字号不低于基准的该系数。
    FW_TEXT_MIN_SCALE = 0.72

    # ---- LOGO 统一放大规则（宽占比优先，参考 VN3《光蚀之处》实测占比）----
    # VN3 离线实测：mask 762×270，alpha bbox 760×266；1920×1080 基准下
    # zoom 1.417 → 显示 1077×377，即 宽/屏宽 ≈ 0.561、高/屏高 ≈ 0.349、
    # 顶边距 ≈ 96/1080 ≈ 0.089。七部统一按下列比例参数化放大，不再缩在角落。
    # 横屏宽占比优先：目标 0.58、下限 0.56、宽上限 0.60；高度上限放宽到 0.52
    # 兜底（h_ratio ≤ 0.52），按 aspect 等比换算，只等比缩放不拉伸。窄字形
    # 在超宽档若被 0.52 高上限钳住仍达不到 0.56，取允许范围内最大值，差距记入开放项。
    FW_LOGO_W_TARGET = 0.55         # 横屏：LOGO 宽 / 屏宽 目标
    FW_LOGO_W_FLOOR = 0.53          # 横屏：LOGO 宽 / 屏宽 下限
    FW_LOGO_H_MAX = 0.52            # 横屏：LOGO 高 / 屏高 上限
    FW_LOGO_H_RATIO = 0.35          # 兼容旧键：横屏高偏好（被 H_MAX 兜底）
    FW_LOGO_W_MAX = 0.57            # 横屏：LOGO 宽硬上限（宽占比 ∈ [0.56, 0.60]）
    FW_LOGO_PORTRAIT_W_RATIO = 0.86 # 竖屏：LOGO 宽 / 屏宽 目标
    FW_LOGO_PORTRAIT_H_MAX = 0.38   # 竖屏：LOGO 高 / 屏高 上限
    FW_LOGO_TOP_RATIO = 72.0 / FW_BASE_H
    FW_LOGO_PORTRAIT_TOP_RATIO = 0.06

    FW_PERSIST_ENABLED = "fluffvn_wide_aspect_enabled"
    FW_PERSIST_STRATEGY = "fluffvn_wide_aspect_strategy"


    # ============ 纯几何函数（无 renpy 依赖，可离线自测）============

    def fw_clamp(v, lo, hi):
        return max(lo, min(hi, v))

    def fw_view_size_for(pw, ph):
        """按物理窗尺寸给出引擎虚拟画布。
        16:9 及更窄 -> 恒 1920×1080（旧行为不变）；超宽（>16:9，如 20:9）->
        高度恒 1080、宽度按物理窗同比例扩宽（偶数，夹在 22:9 上限），
        让 20:9 画面真正铺满两侧，不再由清屏底色 #181A20 填边。"""
        if FW_PORTRAIT_FORCE:
            return int(FW_PORTRAIT_VIEW_W), int(FW_PORTRAIT_VIEW_H)
        if pw is None or ph is None or pw <= 0 or ph <= 0:
            return int(FW_BASE_W), int(FW_BASE_H)
        r = float(pw) / float(ph)
        if r > FW_BASE_RATIO * (1.0 + FW_WIDE_EPS):
            r = min(r, FW_MAX_RATIO)
            vw = int(round(FW_BASE_H * r / 2.0) * 2)
            vw = max(int(FW_BASE_W), vw)
            return vw, int(FW_BASE_H)
        return int(FW_BASE_W), int(FW_BASE_H)


    def fw_geometry(pw, ph):
        """
        v1 连续自适应几何（纯函数）。
        语义：cw/ch = 引擎虚拟画布尺寸（固定设计基准），与 config.screen_width/
        height 恒等，运行期绝不改写 config；cover_k/contain_k 只供背景图裁切与
        留边度量，不再把 cover 扩张值当坐标系。
        输入物理客户区 pw/ph；输出固定画布、安全矩形、contain 留边、分支标志。
        """
        # 除零 / 负尺寸护栏：取不到真实尺寸时回落安全核心。
        if FW_PORTRAIT_FORCE:
            # P1 门禁：物理度量与参考框都钉到竖屏 1080×1620，横屏分支不参与。
            pw, ph = FW_PORTRAIT_VIEW_W, FW_PORTRAIT_VIEW_H
        elif pw is None or ph is None or pw <= 0 or ph <= 0:
            pw, ph = FW_BASE_W, FW_BASE_H
        pw = float(pw)
        ph = float(ph)

        ratio_p = pw / ph if ph > 0 else FW_BASE_RATIO
        if ratio_p <= 0:
            ratio_p = FW_BASE_RATIO

        # 横屏基准 1920×1080；超宽（>16:9，如 20:9）时虚拟画布按物理窗同比例
        # 扩宽（高度恒 1080，偶数宽，夹 22:9），画面铺满两侧不再露清屏底色带。
        # P1 门禁下虚拟画布直接取竖屏参考框 1080×1620。
        if FW_PORTRAIT_FORCE:
            portrait = True
            ref_w, ref_h = FW_PORTRAIT_VIEW_W, FW_PORTRAIT_VIEW_H
        else:
            portrait = ratio_p < FW_PORTRAIT_RATIO
            if portrait:
                ref_w, ref_h = FW_BASE_W, FW_BASE_H
            else:
                ref_w, ref_h = fw_view_size_for(pw, ph)
        cw, ch = ref_w, ref_h

        # contain：整幅虚拟画布等比塞进物理窗（零失真零裁切）。
        contain_k = min(pw / ref_w, ph / ref_h)
        # cover：仅背景图裁切用，整幅放大到盖满物理窗（会裁边）。
        cover_k = max(pw / ref_w, ph / ref_h)

        # contain 留边（物理客户区 px）：虚拟画布等比缩放后两侧 / 上下的余量。
        band_l = max(0.0, (pw - ref_w * contain_k) / 2.0)
        band_r = band_l
        band_t = max(0.0, (ph - ref_h * contain_k) / 2.0)
        band_b = band_t

        capped = ratio_p > FW_MAX_RATIO + FW_WIDE_EPS
        wide = ratio_p > FW_BASE_RATIO * (1.0 + FW_WIDE_EPS)
        narrow = ratio_p < FW_BASE_RATIO * (1.0 - FW_WIDE_EPS)
        if portrait:
            mode = "portrait"
        elif wide:
            mode = "wide_fill"
        elif narrow:
            mode = "narrow"
        else:
            mode = "base"

        # v1 contain 不裁切：可见矩形即整幅虚拟画布。
        vis_x0, vis_y0, vis_x1, vis_y1 = 0.0, 0.0, cw, ch

        # 安全边：比例 × 固定画布，左右 / 上下对称。
        margin_x = cw * FW_MIN_MARGIN_X_RATIO
        margin_y = ch * FW_MIN_MARGIN_Y_RATIO
        safe_x = margin_x
        safe_y = margin_y
        safe_w = cw - 2.0 * margin_x
        safe_h = ch - 2.0 * margin_y

        eff_ratio = ratio_p
        width_factor = eff_ratio / FW_BASE_RATIO

        # 窄屏文字缩放：安全宽明显不足基准宽时按比例降字号，夹在下限与 1.0 之间。
        text_scale = 1.0
        if safe_w < FW_BASE_W * 0.85:
            text_scale = fw_clamp(safe_w / FW_BASE_W, FW_TEXT_MIN_SCALE, 1.0)
        if FW_PORTRAIT_FORCE:
            # P1 真竖排：画布已是 1080×1620，不再按 1920 横屏基准压字号。
            text_scale = 1.0
        elif portrait:
            text_scale = min(text_scale, 0.92)

        return {
            "cw": cw, "ch": ch, "eff_ratio": eff_ratio,
            "ratio_p": ratio_p, "ratio_base": FW_BASE_RATIO,
            "ref_w": ref_w, "ref_h": ref_h,
            "win_w": pw, "win_h": ph,
            "cover_k": cover_k, "contain_k": contain_k,
            "wide": wide, "narrow": narrow, "portrait": portrait,
            "width_factor": width_factor, "capped": capped,
            "margin_x": margin_x, "margin_y": margin_y,
            "safe_x": safe_x, "safe_y": safe_y,
            "safe_w": safe_w, "safe_h": safe_h,
            "band_l": band_l, "band_r": band_r,
            "band_t": band_t, "band_b": band_b,
            "vis_x0": vis_x0, "vis_y0": vis_y0, "vis_x1": vis_x1, "vis_y1": vis_y1,
            "text_scale": text_scale, "mode": mode,
        }

    def fw_cover_crop(src_w, src_h, focus_x=0.5, slot_ratio=None, focus_y=0.5):
        """
        cover 填充 + 焦点取景窗口（纯函数）。
        返回相对源图的 crop 分数元组 (fx, fy, kx, ky)，配 crop_relative=True 使用。
        · 源图更宽：左右取景，窗口围绕 focus_x 左右移动；
        · 源图更窄：上下取景，窗口围绕 focus_y 上下移动（不再只居中露底）；
        · 焦点靠近边缘时窗口夹在图像边界内，不露图外空白。
        """
        if src_w is None or src_h is None or src_w <= 0 or src_h <= 0:
            return (0.0, 0.0, 1.0, 1.0)
        if slot_ratio is None or slot_ratio <= 0:
            slot_ratio = FW_BASE_RATIO

        src_ratio = float(src_w) / float(src_h)
        fx01 = fw_clamp(float(focus_x), 0.0, 1.0)
        fy01 = fw_clamp(float(focus_y), 0.0, 1.0)

        if src_ratio > slot_ratio + 1e-6:
            # 源图偏宽：横向溢出，按焦点左右取景；纵向铺满。
            kx = slot_ratio / src_ratio
            ky = 1.0
            max_fx = 1.0 - kx
            fx = fw_clamp(fx01 * max_fx, 0.0, max_fx)
            fy = 0.0
        elif src_ratio < slot_ratio - 1e-6:
            # 源图偏窄：纵向溢出，按 focus_y 上下取景；横向铺满。
            kx = 1.0
            ky = src_ratio / slot_ratio
            fx = 0.0
            max_fy = 1.0 - ky
            fy = fw_clamp(fy01 * max_fy, 0.0, max_fy)
        else:
            kx = ky = 1.0
            fx = fy = 0.0
        return (fx, fy, kx, ky)

    def fw_focus_x(cid, table=None):
        """
        读取某图的焦点 x（0.0–1.0）。表内缺项 / 非法值回落 0.5。
        兼容旧表条目：left/center/right → 0.0/0.5/1.0；旧 0–480 像素值按 480 归一。
        新表条目可为数值 focus_x，或 (focus_x, 理由) 二元组。
        """
        if table is None:
            table = getattr(store, "WORK_CG_FOCUS", {}) or {}
        entry = table.get(cid)
        if entry is None:
            return 0.5
        if isinstance(entry, (tuple, list)):
            entry = entry[0] if entry else None
        if isinstance(entry, str):
            s = entry.strip().lower()
            if s == "left":
                return 0.0
            if s == "center":
                return 0.5
            if s == "right":
                return 1.0
            try:
                entry = float(s)
            except Exception:
                return 0.5
        try:
            v = float(entry)
        except Exception:
            return 0.5
        if v <= 1.0:
            return fw_clamp(v, 0.0, 1.0)
        # 旧像素口径（0–480）归一到 0–1。
        return fw_clamp(v / 480.0, 0.0, 1.0)


    # ============ 开关 / 策略解析（init 期不读物理尺寸）============

    def _fw_persistent(name, default):
        val = getattr(persistent, name, None)
        return default if val is None else val

    def fw_enabled():
        return bool(_fw_persistent(FW_PERSIST_ENABLED, fluffvn_wide_aspect_enabled))

    def fw_strategy():
        s = _fw_persistent(FW_PERSIST_STRATEGY, fluffvn_wide_aspect_strategy)
        return s if s in ("prefer_letterbox", "fill", "crop_safe") else "fill"


    # ============ init 期绑定安全核心画布（只读派生，不晚回写）============

    if FW_PORTRAIT_FORCE:
        FV_VIEW_W, FV_VIEW_H = int(FW_PORTRAIT_VIEW_W), int(FW_PORTRAIT_VIEW_H)
    else:
        FV_VIEW_W, FV_VIEW_H = int(FW_BASE_W), int(FW_BASE_H)
    FV_VIEW_RATIO = FV_VIEW_W / FV_VIEW_H
    # 旧屏（shell / menu_scene）运行期读取的安全区全局量；init 给基准默认值，
    # 度量重算后由 _fw_refresh_globals() 同步，不回写 config。
    FV_SAFE_MARGIN = FW_BASE_W * FW_MIN_MARGIN_X_RATIO
    FV_SAFE_W = int(FV_VIEW_W - 2.0 * FV_SAFE_MARGIN)

    def fw_canvas():
        """init 期 gui.init 用的安全核心画布 (1920, 1080)；运行期度量走 fw_metrics。"""
        return (FV_VIEW_W, FV_VIEW_H)

    def fw_ref_size():
        """当前模式的参考设计框（横屏 1920×1080 / 竖屏 1080×1620）。"""
        m = fw_metrics()
        return (m["ref_w"], m["ref_h"])

    def fw_canvas_tier():
        """旧档位接口兼容入口：不再返回档位名，返回当前连续模式描述。"""
        return fw_metrics()["mode"]

    def fw_margin_x():
        return fw_metrics()["margin_x"]

    def fw_margin_y():
        return fw_metrics()["margin_y"]

    def fw_safe_rect():
        m = fw_metrics()
        return (m["safe_x"], m["safe_y"], m["safe_w"], m["safe_h"])

    def fw_slot(side):
        m = fw_metrics()
        if side == "center":
            return 0.5
        offset = m["spread"] if "spread" in m else FW_BASE_SLOT_SPREAD
        return 0.5 - offset if side == "left" else 0.5 + offset

    def fw_sprite_height():
        return fw_metrics()["ch"] * FW_SPRITE_HEIGHT_RATIO

    def fw_sprite_zoom():
        return FW_SPRITE_HEIGHT_RATIO

    def fw_slot_at(side):
        m = fw_metrics()
        xc = fw_slot(side)
        zoom_t = Transform(zoom=fw_sprite_zoom())
        pos_t = Transform(
            xpos=int(round(xc * m["cw"])),
            ypos=int(round(m["ch"])),
            xanchor=0.5,
            yanchor=1.0,
        )
        return [zoom_t, pos_t]

    def fw_show_sprite(tag, side):
        renpy.hide(tag)
        renpy.show(tag, at_list=fw_slot_at(side))

    def fw_dialogue_width():
        m = fw_metrics()
        # 竖屏对白条放宽到安全宽；横屏保留 0.66 设计带。
        ratio = 0.90 if m["portrait"] else 0.66
        return m["safe_w"] * ratio

    def fw_dialogue_height():
        return fw_metrics()["ch"] * 0.20

    def fw_dialogue_top():
        m = fw_metrics()
        return m["ch"] - m["margin_y"] - fw_dialogue_height()

    def fw_button_spacing():
        return fw_metrics()["cw"] * 0.0125

    def fw_is_portrait():
        return fw_metrics()["portrait"]

    def fw_mode():
        return fw_metrics()["mode"]

    def fw_text_scale():
        """窄屏文字缩放系数（1.0 或 FW_TEXT_MIN_SCALE..1.0 之间）。"""
        return fw_metrics()["text_scale"]

    # ---------- 主菜单 / 选项统一锚点（竖屏重排与横屏不回归的单一真值）----------

    def fw_menu_anchors():
        """
        主菜单各区块锚点（固定虚拟画布坐标，整数）。
        v1：所有宽度 / 高度由比例常量 × 1920×1080 画布推得，不再写死 px；
        导航列在每一档都完整落在安全区内（首要验收项）。竖屏在 N1 降级为横屏
        画布 contain，故锚点沿用横屏排布；真竖屏 1080×1620 堆叠待竖屏测试机
        到位后再开（见 fix_report_vn8.md）。
        """
        m = fw_metrics()
        cw, ch = m["cw"], m["ch"]
        mx, my = m["margin_x"], m["margin_y"]

        btn_h = ch * FW_BTN_H_RATIO
        btn_gap = ch * FW_BTN_GAP_RATIO
        col_rows = FW_MENU_COL_ROWS
        group_h = col_rows * btn_h + (col_rows - 1) * btn_gap
        card_h = ch * FW_CARD_H_RATIO
        promo_h = ch * FW_PROMO_H_RATIO

        # 横屏固定画布点位（比例 ↔ 旧 px：40/1920、24/1920、560/1080、58/1080）。
        nav_w = cw * FW_NAV_W_RATIO
        nav_x = mx + cw * (40.0 / FW_BASE_W)

        card_w = cw * FW_CARD_W_RATIO
        card_x = cw - mx - card_w - cw * (24.0 / FW_BASE_W)

        quiet_w = cw * (320.0 / FW_BASE_W)
        quiet_x = cw * (140.0 / FW_BASE_W)
        quiet_y = ch - my - ch * (58.0 / FW_BASE_H) - btn_h
        nav_bottom = quiet_y - 34.0
        nav_y = nav_bottom - group_h

        promo_w = cw * FW_PROMO_W_RATIO
        promo_x = cw - mx - promo_w
        promo_bottom = ch - my - ch * (58.0 / FW_BASE_H)
        promo_top = promo_bottom - promo_h
        # 进度卡落右上带：顶边距安全上沿 74px，与左下菜单错位不叠压。
        card_y = my + 74.0

        logo_top = ch * FW_LOGO_TOP_RATIO
        logo_center_x = mx + m["safe_w"] * 0.5

        # 竖屏（P1 真竖排 / 门禁）：上下堆叠、水平居中，全部落在安全区内。
        # 导航 6 行、按钮高度按竖屏压小；进度卡 / 关于退出 / 外链依次纵向让位。
        if m["portrait"]:
            p_btn_h = 58.0
            p_btn_gap = 10.0
            p_rows = 6
            p_group_h = p_rows * p_btn_h + (p_rows - 1) * p_btn_gap
            nav_w = m["safe_w"] * 0.84
            nav_x = mx + (m["safe_w"] - nav_w) / 2.0
            logo_band_bottom = my + ch * 0.27
            nav_y = logo_band_bottom + 24.0

            card_w = nav_w
            card_x = nav_x
            card_h = 220.0
            card_y = nav_y + p_group_h + 28.0

            quiet_w = nav_w
            quiet_x = nav_x
            quiet_y = card_y + card_h + 24.0

            promo_w = m["safe_w"]
            promo_x = mx
            promo_bottom = ch - my
            promo_h = 300.0
            promo_top = promo_bottom - promo_h

            btn_h, btn_gap = p_btn_h, p_btn_gap
            group_h = p_group_h
            logo_top = my + ch * FW_LOGO_PORTRAIT_TOP_RATIO
            logo_center_x = cw * 0.5

        nav_rect = (nav_x, nav_y, nav_x + nav_w, nav_y + group_h)
        card_rect = (card_x, card_y, card_x + card_w, card_y + card_h)
        quiet_rect = (quiet_x, quiet_y, quiet_x + quiet_w, quiet_y + btn_h)
        promo_rect = (promo_x, promo_top, promo_x + promo_w, promo_bottom)

        return {
            "view_w": cw, "view_h": ch,
            "margin": mx, "safe_w": m["safe_w"],
            "nav_x": int(round(nav_x)), "nav_y": int(round(nav_y)),
            "nav_w": int(round(nav_w)), "btn_h": int(round(btn_h)),
            "btn_gap": int(round(btn_gap)),
            "card_x": int(round(card_x)), "card_y": int(round(card_y)),
            "card_w": int(round(card_w)), "card_h": int(round(card_h)),
            "quiet_x": int(round(quiet_x)), "quiet_y": int(round(quiet_y)),
            "logo_top": int(round(logo_top)),
            "logo_center_x": logo_center_x,
            "portrait": m["portrait"],
            "nav_rect": [round(v, 1) for v in nav_rect],
            "card_rect": [round(v, 1) for v in card_rect],
            "quiet_rect": [round(v, 1) for v in quiet_rect],
            "promo_rect": [round(v, 1) for v in promo_rect],
        }

    def fw_choice_band():
        """选项安全带：顶 / 底 / 最大按钮宽（当前画布坐标）。"""
        m = fw_metrics()
        band_top = m["margin_y"] + (40.0 if m["portrait"] else 110.0)
        band_bottom = fw_dialogue_top() - 26.0
        band_h = max(120.0, band_bottom - band_top)
        max_w = min(720.0, m["safe_w"] - 2.0 * m["margin_x"])
        if m["portrait"]:
            max_w = m["safe_w"]
        return {
            "band_top": band_top, "band_bottom": band_bottom,
            "band_h": band_h, "max_w": max_w,
            "gap": 14.0, "portrait": m["portrait"],
        }

    def fw_logo_target():
        """
        LOGO 目标占比（相对当前画布宽 / 高）。横屏以宽目标为主、高上限兜底，
        对标 VN3 实测宽 0.561；竖屏放宽到安全宽。具体等比尺寸由
        ui_logo.fv_logo_layout() 按 bbox 换算，不拉伸。
        """
        m = fw_metrics()
        if m["portrait"]:
            return {
                "w_ratio": FW_LOGO_PORTRAIT_W_RATIO,
                "h_max": FW_LOGO_PORTRAIT_H_MAX,
                "top_ratio": FW_LOGO_PORTRAIT_TOP_RATIO,
            }
        return {
            "w_target": FW_LOGO_W_TARGET,
            "w_floor": FW_LOGO_W_FLOOR,
            "h_max": FW_LOGO_H_MAX,
            "w_max": FW_LOGO_W_MAX,
            "h_ratio": FW_LOGO_H_RATIO,
            "top_ratio": FW_LOGO_TOP_RATIO,
        }


    # ============ 尺寸 / 比例度量（缓存于 session，无副作用）============

    def fw_physical_size():
        """
        真实物理窗口尺寸。init 阶段 draw 尚未构造，可能返回 0；
        此时回落虚拟分辨率，绝不在 init 把 0 当成真实窗口。
        QA 门禁（PERF_QA=1 + FW_QA_VIEW=WxH）下，几何按强制目标视口计算，
        避免无头/桌面环境把窗口压窄后布局回退到近似尺寸；玩家路径不触发。
        P1 门禁（FW_PORTRAIT_FORCE）：度量直接取竖屏参考框，与 init 画布一致。
        """
        if FW_PORTRAIT_FORCE:
            return int(FW_PORTRAIT_VIEW_W), int(FW_PORTRAIT_VIEW_H)
        try:
            import os as _os
            if _os.environ.get("PERF_QA", "") == "1":
                _v = _os.environ.get("FW_QA_VIEW", "").strip()
                if _v and "x" in _v.lower():
                    _vw, _vh = _v.lower().split("x")
                    return int(_vw), int(_vh)
        except Exception:
            pass
        try:
            ps = renpy.get_physical_size()
            if ps and ps[0] > 0 and ps[1] > 0:
                return int(ps[0]), int(ps[1])
        except Exception:
            pass
        return int(FW_BASE_W), int(FW_BASE_H)

    # ---------- 画面比例档位（16:9 / 20:9）：持久键 + 运行期物理窗吸附 ----------

    def fw_aspect_tier():
        t = getattr(persistent, "fv_aspect_tier", None)
        return t if t in ("16:9", "20:9") else "16:9"

    def fw_aspect_physical(tier=None):
        """按所选比例吸附物理窗尺寸：保持当前面积，再夹到可用屏幕。绝不回写 config 画布。"""
        tier = tier or fw_aspect_tier()
        pw, ph = fw_physical_size()
        if pw <= 0 or ph <= 0:
            pw, ph = FW_BASE_W, FW_BASE_H
        ratio = 20.0 / 9.0 if tier == "20:9" else 16.0 / 9.0
        aw, ah = _fw_screen_available()
        area = pw * ph
        tw = (area * ratio) ** 0.5
        th = tw / ratio
        if tw > aw:
            tw = aw
            th = tw / ratio
        if th > ah:
            th = ah
            tw = th * ratio
        return int(round(tw)), int(round(th))

    def fw_apply_aspect(tier):
        """局内切换画面比例：落持久键并当场 resize 物理窗（退出全屏）。"""
        if tier not in ("16:9", "20:9"):
            tier = "16:9"
        persistent.fv_aspect_tier = tier
        tw, th = fw_aspect_physical(tier)
        try:
            renpy.set_physical_size((tw, th))
        except Exception:
            pass
        try:
            fw_wide_sync()
        except Exception:
            pass

    def fw_measure():
        g = fw_geometry(*fw_physical_size())
        # 槽位半幅：基准半幅按宽出系数外扩，受安全矩形左右边距钳制。
        spread = FW_BASE_SLOT_SPREAD
        if g["wide"]:
            spread = FW_BASE_SLOT_SPREAD * (1.0 + (g["width_factor"] - 1.0) * 0.5)
        max_spread = max(0.0, (g["safe_w"] / 2.0) / g["cw"] - FW_MIN_MARGIN_X_RATIO)
        spread = min(spread, max_spread)
        g["spread"] = spread
        g["enabled"] = fw_enabled()
        g["strategy"] = fw_strategy()
        return g

    def _fw_cache():
        return renpy.session.setdefault("_fluffvn_wide_aspect", {})

    def _fw_refresh_globals(m):
        """把最新度量同步到旧屏仍读取的安全区全局量。"""
        global FV_SAFE_MARGIN, FV_SAFE_W, FV_VIEW_W, FV_VIEW_H, FV_VIEW_RATIO
        FV_SAFE_MARGIN = m["margin_x"]
        FV_SAFE_W = int(m["safe_w"])
        FV_VIEW_W = int(round(m["cw"]))
        FV_VIEW_H = int(round(m["ch"]))
        FV_VIEW_RATIO = m["ratio_p"]

    def fw_metrics(force=False):
        cache = _fw_cache()
        pw, ph = fw_physical_size()
        sig = (pw, ph, fw_enabled(), fw_strategy())
        if force or cache.get("phys") != sig:
            cache["phys"] = sig
            cache["metrics"] = fw_measure()
        m = cache["metrics"]
        _fw_refresh_globals(m)
        return m

    def fw_wide_sync(at_start=False):
        """运行期把引擎虚拟画布与物理窗比例对齐（20:9 贴合修复）。
        · 超宽窗（>16:9）-> config.screen_width/height 扩宽到 fw_view_size_for()
          （如 2160×1080），set_mode() 按新虚拟尺寸重建渲染器，画面铺满；
        · 回到 16:9 或不宽于 16:9 -> 收回 1920×1080；
        · 画布已一致 / 竖屏门禁 -> 零动作，返回 False。
        返回 True 表示已重建渲染器。"""
        if FW_PORTRAIT_FORCE:
            fw_metrics(force=False)
            return False
        pw, ph = fw_physical_size()
        vw, vh = fw_view_size_for(pw, ph)
        if int(config.screen_width) == int(vw) and int(config.screen_height) == int(vh):
            fw_metrics(force=False)
            return False
        config.screen_width = int(vw)
        config.screen_height = int(vh)
        m = fw_metrics(force=True)
        _fw_refresh_globals(m)
        try:
            renpy.display.interface.set_mode()
        except Exception:
            pass
        if not at_start:
            try:
                renpy.restart_interaction()
            except Exception:
                pass
        return True


    # ============ 背景裁切 / 铺满（对话背景与 CG 查看器共用同一套）============

    def fw_bg_crop_rect(focus_x=0.5, src_w=None, src_h=None):
        """背景 / CG 的 cover 取景窗口（相对分数）。对话背景与查看器共用本函数。"""
        m = fw_metrics()
        return fw_cover_crop(src_w or FW_BASE_W, src_h or FW_BASE_H,
                             focus_x, m["eff_ratio"])

    def fw_bg_fit():
        return "cover"

    def _fw_png_rgba(width, height, rows):
        import zlib as _z
        import struct as _s
        raw = bytearray()
        for row in rows:
            raw.append(0)
            raw += row

        def _chunk(tag, payload):
            body = tag + payload
            return (_s.pack(">I", len(payload)) + body +
                    _s.pack(">I", _z.crc32(body) & 0xffffffff))

        ihdr = _s.pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0)
        return (b"\x89PNG\r\n\x1a\n" + _chunk(b"IHDR", ihdr) +
                _chunk(b"IDAT", _z.compress(bytes(raw), 9)) + _chunk(b"IEND", b""))

    def _fw_band_png_bytes(width, height):
        w, h = max(2, int(width)), max(2, int(height))
        er, eg, eb = FW_BAND_RGB
        cr, cg, cb = FW_BAND_CENTER_RGB
        rows = []
        half = (h - 1) / 2.0
        for y in range(h):
            edge = min(y, h - 1 - y) / half
            t = edge ** 1.6
            r = int(round(er + (cr - er) * t))
            g = int(round(eg + (cg - eg) * t))
            b = int(round(eb + (cb - eb) * t))
            row = bytearray(w * 4)
            for x in range(w):
                o = x * 4
                row[o] = r
                row[o + 1] = g
                row[o + 2] = b
                row[o + 3] = FW_BAND_ALPHA
            rows.append(bytes(row))
        return _fw_png_rgba(w, h, rows)

    def fw_band_displayable():
        cache = _fw_cache()
        m = fw_metrics()
        vw = int(round(m["cw"]))
        vh = int(round(m["ch"]))
        key = ("band_png", vw, vh)
        png = cache.get(key)
        if png is None:
            png = _fw_band_png_bytes(vw, vh)
            cache[key] = png
        from renpy.display.im import Data
        band = Data(png, "fw_band.png")
        return Transform(band, xalign=0.5, yalign=0.5)

    def fw_bg_at_list(focus_x=0.5):
        """当前背景 Transform 列表：统一 cover + 焦点取景；不再按档位分支。"""
        m = fw_metrics()
        vw = int(round(m["cw"]))
        vh = int(round(m["ch"]))
        crop = fw_bg_crop_rect(focus_x)
        return [Transform(xysize=(vw, vh), xalign=0.5, yalign=0.5,
                          fit="cover", crop=crop, crop_relative=True)]

    def fw_bg_what(image_name):
        m = fw_metrics()
        if m["strategy"] != "prefer_letterbox":
            return None
        from renpy.display.layout import Fixed
        vw = int(round(m["cw"]))
        vh = int(round(m["ch"]))
        box = Fixed(xysize=(vw, vh))
        box.add(fw_band_displayable())
        box.add(Transform(renpy.easy.displayable(image_name),
                          xsize=vw, xysize=(vw, vh), xalign=0.5, yalign=0.5, fit="contain"))
        return box


    # ============ 场景背景：渲染时按实时画布重算（不在 init 期烘焙尺寸）============

    from renpy.display.displayable import Displayable as _FvDisplayable

    class FvLiveBackground(_FvDisplayable):
        """场景背景显示able：图片定义层只持有路径，每次 render 读 fw_metrics()
        取当前有效画布构造 cover Transform，尺寸随视图 / 横竖屏自适应；
        避免 init 期把 xysize 冻在 1920×1080，导致竖屏上下露透明底。
        """

        def __init__(self, path, focus_x=0.5, **properties):
            super().__init__(**properties)
            self.fv_path = path
            self.fv_focus_x = focus_x
            self._fv_key = None
            self._fv_trans = None
            self._fv_child = None

        def _fv_build(self, vw, vh):
            crop = fw_bg_crop_rect(self.fv_focus_x)
            self._fv_child = renpy.easy.displayable(self.fv_path)
            self._fv_trans = Transform(
                self._fv_child,
                xysize=(vw, vh),
                xalign=0.5, yalign=0.5,
                fit="cover", crop=crop, crop_relative=True,
            )

        def render(self, width, height, st, at):
            m = fw_metrics()
            vw = int(round(m["cw"]))
            vh = int(round(m["ch"]))
            key = (vw, vh, self.fv_path)
            if self._fv_key != key:
                self._fv_build(vw, vh)
                self._fv_key = key
            return self._fv_trans.render(vw, vh, st, at)

        def event(self, ev, x, y, st):
            if self._fv_trans is not None:
                return self._fv_trans.event(ev, x, y, st)
            return None

        def visit(self):
            return [self._fv_child] if self._fv_child is not None else []

    def fw_bg_live(path, focus_x=0.5):
        """场景背景工厂：返回随实时画布 cover 铺满的背景显示able。"""
        return FvLiveBackground(path, focus_x=focus_x)


    # ============ 引擎钩子（真实时机，无轮询、不改 config）============

    def _fw_screen_available():
        """主显示器可用物理尺寸（pygame 探测；失败回落 1920×1080）。"""
        try:
            import pygame as _pygame
            modes = _pygame.display.list_modes()
            if modes and isinstance(modes, list) and modes[0]:
                return float(modes[0][0]), float(modes[0][1])
        except Exception:
            pass
        return FW_BASE_W, FW_BASE_H

    def _fw_sane_window():
        """启动窗兜底校正尺寸：可用区 80%、16:9，夹在阈值与屏幕上限之间。"""
        aw, ah = _fw_screen_available()
        tw = aw * FW_START_FILL
        th = tw / FW_BASE_RATIO
        if th > ah * FW_START_FILL:
            th = ah * FW_START_FILL
            tw = th * FW_BASE_RATIO
        tw = fw_clamp(tw, FW_START_MIN_W, aw)
        th = fw_clamp(th, FW_START_MIN_H, ah)
        return int(round(tw)), int(round(th))

    def _fw_on_display_start():
        m = fw_metrics(force=True)
        pw, ph = m["win_w"], m["win_h"]
        ratio = m["ratio_p"]
        bad = (pw < FW_START_MIN_W or ph < FW_START_MIN_H or
               ratio < FW_START_RATIO_LO or ratio > FW_START_RATIO_HI)
        if bad:
            # 坏启动窗（persistent 记住的小窗 / 极端比例）拉回合理 16:9。
            # set_physical_size 会覆写 preferences.physical_size 并持久化，
            # 打断「坏跑→persistent 污染→下次仍小窗」的自锁；但绝不回写画布。
            sw, sh = _fw_sane_window()
            try:
                renpy.set_physical_size((sw, sh))
            except Exception:
                pass
        # 消费持久化画面比例档位：把物理窗吸附到所选比例。
        tier = getattr(persistent, "fv_aspect_tier", None)
        if tier in ("16:9", "20:9"):
            tw, th = fw_aspect_physical(tier)
            try:
                renpy.set_physical_size((tw, th))
            except Exception:
                pass
        # 按物理窗比例对齐虚拟画布：超宽（20:9）扩宽到同比例铺满，16:9 保持 1920。
        try:
            fw_wide_sync(at_start=True)
        except Exception:
            pass

    def _fw_on_interact():
        fw_metrics(force=False)

    def _fw_on_scene(layer):
        fw_metrics(force=False)

    def _fw_on_redraw():
        cache = _fw_cache()
        pw, ph = fw_physical_size()
        # 窗口比例变了（玩家拖拽 / 全屏切换 / 设置内改比例）：重建画布到新比例。
        if not FW_PORTRAIT_FORCE:
            vw, vh = fw_view_size_for(pw, ph)
            if int(config.screen_width) != int(vw) or int(config.screen_height) != int(vh):
                try:
                    fw_wide_sync()
                except Exception:
                    pass
                return True
        if cache.get("phys") != (pw, ph):
            fw_metrics(force=True)
            return True
        return False

    config.display_start_callbacks.append(_fw_on_display_start)
    config.interact_callbacks.append(_fw_on_interact)
    config.scene_callbacks.append(_fw_on_scene)
    config.needs_redraw_callbacks.append(_fw_on_redraw)


# ============ 母版层触控命中区：44dp 等效，一次性抬到基类 ============
# 不在逐个按钮上打补丁：基类 button / image_button 的命中最小尺寸统一取
# FW_TOUCH_MIN（132 虚拟单位 = 44dp 等效，换算链见 FW_TOUCH_MIN 注释）。
# 走 Ren'Py 布局实际读取的 xminimum / yminimum 属性（最小尺寸为下限，
# 布局时 max(xminimum, width) 兜底，固定尺寸按钮同样被下限托住）。
init 1 python:

    try:
        style.button.xminimum = FW_TOUCH_MIN
        style.button.yminimum = FW_TOUCH_MIN
        style.image_button.xminimum = FW_TOUCH_MIN
        style.image_button.yminimum = FW_TOUCH_MIN
    except Exception:
        pass

    # init 基线声明：横屏锚定 1920×1080；超宽（20:9）由 fw_wide_sync() 在显示
    # 启动 / 比例切换 / 窗口尺寸变化时按物理窗同比例扩宽（高度恒 1080），16:9 保持
    # 1920×1080；P1 门禁（FW_PORTRAIT=1）在此一次定 1080×1620，切向靠重启生效。
    if FW_PORTRAIT_FORCE:
        config.screen_width = int(FW_PORTRAIT_VIEW_W)
        config.screen_height = int(FW_PORTRAIT_VIEW_H)
    else:
        config.screen_width = FV_VIEW_W
        config.screen_height = FV_VIEW_H

    # 画布外清屏底色对齐作品面板深色（FV_PANEL #181A20）：极端比例下
    # 残留边不再露出引擎默认纯黑，与画面底色同口径。
    config.gl_clear_color = "#181A20"


## 背景铺满：等比放大覆盖有效画布；溢出按焦点 cover 裁切。
transform fv_bg(fit_w=None, fit_h=None):
    xysize ((fit_w or FV_VIEW_W), (fit_h or FV_VIEW_H))
    fit "cover"


## 安全区：内容按当前画布安全矩形居中；左右边距对称。
transform fv_safe:
    xalign 0.5
    xsize FW_BASE_W
    ysize FV_VIEW_H


## 右锚点元素（xalign 1.0）：整体左移半幅安全区余量，贴回安全区右缘，与左侧余量对称。
transform fv_right:
    xoffset 0
