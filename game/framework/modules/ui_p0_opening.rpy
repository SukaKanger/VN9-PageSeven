# ============================================================================
#  FluffVN 共享 · P0 开局三门槛（VN4–VN10 同一实现，差异走 WORK_* 配置）
#  ----------------------------------------------------------------------------
#  口径（最新冻结）：免责 / 取名 / 确认 / 询问 / 开局设置一律做成「覆盖在当前
#  画面上的模态层」——半透明遮罩 + 沿用当前背景，不切独立场景 / 独立屏；关闭
#  或返回后主菜单与游戏状态原样保留。结构 / 层级 / 遮罩 / 按钮排布 / 键盘点击
#  交互复制母版 VN3 弹窗，配色与控件全部用本部令牌；七部之间只换令牌与文案，
#  不自创样式，也不把 VN3 皮肤整体套到新作。
#
#  门槛顺序（七部一致）：
#    1) 免责声明 → 同意：首次启动必过；不同意回主菜单，不进入取名 / 设置。
#    2) 取名：复用工程内现有取名屏（fv_name_entry / vn3_name_entry）。
#    3) 开局设置（弹窗三项）：默认 CG（动态/静态，必选无默认）、角色配音
#       （开/关，默认开）、画面比例（20:9 / 16:9，按设备预选、可改）。
#
#  边界：本文件不改剧情、不改结局路由、不动 CG 内容与张数、不动主菜单视觉 /
#  Logo / 立绘 / CG 查看器 / 画廊 / 对话框 / 头像组件；按钮与面板纯代码绘制，
#  不新生成美术。
# ============================================================================

init offset = 1

# ---------- 开局设置持久偏好（跨部一致口径；比例档位复用既有 fv_aspect_tier） ----------

default persistent.fv_cg_mode = None      # None 未选 / "dynamic" 动态 / "static" 静态
default persistent.fv_voice_on = False   # 角色配音默认关（2026-12-07 政策口径：未显式开启不出声）
# fv_aspect_tier 由自适应层既有持久键管理（"16:9" / "20:9"），此处不重复声明。


init python:

    # ---------- 差异绑定（作品配置覆盖；缺省回退母版口径） ----------

    def fv_p0_name_screen():
        """现有取名屏名；回灌通用组件到位后改 WORK_NAME_SCREEN 即可切换。"""
        return getattr(store, "WORK_NAME_SCREEN", "fv_name_entry") or "fv_name_entry"

    def fv_p0_start_label():
        """开局设置弹窗底部主按钮文案（每部气质定制，七部不重复）。"""
        return getattr(store, "WORK_START_BUTTON", "开始旅程") or "开始旅程"

    def fv_p0_disc_screen():
        """既有免责全文阅览屏名（两套命名兼容）。"""
        if renpy.has_screen("fv_disclaimer_view"):
            return "fv_disclaimer_view"
        if renpy.has_screen("vn3_disclaimer_view"):
            return "vn3_disclaimer_view"
        return ""

    def fv_p0_disc(const):
        """免责常量两套前缀兼容：FV_DISCLAIMER_* / VN3_DISCLAIMER_*。"""
        return getattr(store, "FV_" + const, getattr(store, "VN3_" + const, None))

    # ---------- 默认 CG：动态资源可用性探测（缺资源自动回退静态，绝不卡开局） ----------

    def fv_p0_motion_scan():
        """遍历 CG 槽位探测约定动态资源；返回 {total, available, all_ok}。

        约定路径：images/cg_motion/<cg_id>.webm（备选 .mp4）。探测不到即视为
        缺动态资源；播放层缺资源时回退静态图，本函数只负责在选项上标注
        「部分资源待补」，不阻断开局。
        """
        ids = list(getattr(store, "FV_CG_IDS", []) or [])
        avail = 0
        for cid in ids:
            hit = False
            for ext in ("webm", "mp4"):
                if renpy.loadable("images/cg_motion/%s.%s" % (cid, ext)):
                    hit = True
                    break
            if hit:
                avail += 1
        total = len(ids)
        return {"total": total, "available": avail,
                "all_ok": total > 0 and avail >= total}

    # ---------- 画面比例：按当前设备自动预选（玩家可改；既有持久键优先） ----------

    def fv_p0_default_aspect():
        cur = getattr(persistent, "fv_aspect_tier", None)
        if cur in ("16:9", "20:9"):
            return cur
        try:
            pw, ph = fw_physical_size()
            if pw > 0 and ph > 0 and (float(pw) / float(ph)) >= 1.9:
                return "20:9"
        except Exception:
            pass
        return "16:9"

    # ---------- 开局设置落盘与应用 ----------

    def fv_p0_commit_setup(cg_mode, voice_on, aspect):
        persistent.fv_cg_mode = cg_mode if cg_mode in ("dynamic", "static") else None
        persistent.fv_voice_on = bool(voice_on)
        if aspect in ("16:9", "20:9"):
            persistent.fv_aspect_tier = aspect
        fv_p0_apply_setup()

    def fv_p0_apply_setup():
        """配音开关落到 voice 通道音量；无配音资源时原生通道安全跳过，不报错。"""
        try:
            from renpy.audio import music as _m
            if persistent.fv_voice_on:
                vol = getattr(preferences, "voice_volume", 1.0)
                _m.set_volume(vol if vol is not None else 1.0, channel="voice")
            else:
                _m.set_volume(0.0, channel="voice")
        except Exception:
            pass

    def fv_p0_mark_consent():
        """免责同意落盘；不勾选「不再弹出」之外的附加项，口径与既有 notice 一致。"""
        persistent.notice_ack = True


# ---------- 弹窗通用自绘样式（纯代码；配色取本部令牌，七部同一套皮肤） ----------

style fv_p0_panel is frame:
    background Frame("images/ui/vn9/panel.png", 20, 20, 20, 20)
    padding (0, 0)

style fv_p0_btn is vn3_btn:
    insensitive_background Solid(VN3_PANEL)

style fv_p0_btn_text is vn3_btn_text:
    color VN3_INK
    insensitive_color VN3_FAINT

style fv_p0_quick is vn3_quick_button

style fv_p0_quick_text is vn3_quick_button_text


# ============================================================================
#  门槛 1 · 免责声明同意弹窗（模态层，盖在当前画面上；Esc / 右键不可跳过）
# ============================================================================

screen fv_consent_gate():
    modal True
    zorder 110

    # 半透明暗罩：沿用当前背景（主菜单就盖主菜单，对白中就盖当前场景），不切场景。
    # 2026-12-18：首启时主菜单尚未建立，本屏自带主菜单同款背景栈（fv_menu_backdrop），
    # 再叠原有暗化遮罩，不再挂在纯黑空场景上；文案与交互未改。
    use fv_menu_backdrop(fv_is_day() and fv_day_bg_ok())

    add Solid("#0E0A08CC")

    frame:
        style "fv_p0_panel"
        xalign 0.5
        yalign 0.5
        xsize 1000
        padding (40, 30, 40, 26)

        vbox:
            spacing 12

            text "PLAYER NOTICE / FIRST LAUNCH" size 12 color "#6B4A22" kerning 5
            text fv_p0_disc("DISCLAIMER_TITLE") size 32 color VN3_PAPER_INK kerning 4 font gui.bold_text_font
            add Solid("#6B4A22") xsize 96 ysize 2
            null height 6

            viewport:
                ysize 440
                scrollbars "vertical"
                mousewheel True
                draggable True

                vbox:
                    spacing 12
                    xsize 920

                    for dsum in (fv_p0_disc("DISCLAIMER_SUMMARY") or []):
                        text "· [dsum]" size 18 color VN3_PAPER_INK line_spacing 9 font gui.text_font

                    null height 8
                    textbutton "阅读《使用条款与免责声明》全文":
                        style "fv_p0_quick"
                        text_style "fv_p0_quick_text"
                        action Show(fv_p0_disc_screen())
                        text_size 17
                        text_color "#6B4A22"
                        text_hover_color "#8C6A3C"

            null height 16
            add Solid("#5A3E2E") xsize 920 ysize 1
            null height 18

            hbox:
                xalign 1.0
                yalign 0.5
                spacing 14

                textbutton "我不同意，回主菜单":
                    style "fv_p0_quick"
                    text_style "fv_p0_quick_text"
                    action MainMenu()
                    text_size 19
                    text_color "#C0605A"

                textbutton "我已知晓，继续":
                    style "fv_p0_btn"
                    text_style "fv_p0_btn_text"
                    action [Function(fv_p0_mark_consent), Return()]
                    text_size 21

    # 模态须知：Esc / 右键不关闭，只能走同意或不同意。
    key "game_menu" action NullAction()
    key "K_ESCAPE" action NullAction()


# ============================================================================
#  门槛 3 · 开局设置弹窗（模态层；三项同一视图；CG 必选，未选时开始按钮禁用）
# ============================================================================

screen fv_setup_screen():
    modal True
    zorder 105

    default cg_mode = persistent.fv_cg_mode if persistent.fv_cg_mode in ("dynamic", "static") else None
    default voice_on = bool(persistent.fv_voice_on)
    default aspect = fv_p0_default_aspect()

    $ motion = fv_p0_motion_scan()
    $ _can_start = cg_mode is not None

    # 半透明暗罩：沿用当前背景，不切独立场景。
    add Solid("#0E0A08CC")

    frame:
        style "fv_p0_panel"
        xalign 0.5
        yalign 0.5
        xsize 780
        padding (40, 30, 40, 26)

        vbox:
            spacing 16

            text "OPENING SETUP" size 12 color "#6B4A22" kerning 5
            text "开局设置" size 32 color VN3_PAPER_INK kerning 4 font gui.bold_text_font
            add Solid("#6B4A22") xsize 96 ysize 2
            null height 4

            # ---- 默认 CG 表现（必选；动态资源不全时标注待补，可回退静态）----
            vbox:
                spacing 8
                text "默认 CG" size 21 color VN3_PAPER_INK font gui.bold_text_font
                hbox:
                    spacing 12
                    textbutton ("动态 CG" if motion["all_ok"] else "动态 CG（部分资源待补）"):
                        style "fv_p0_btn"
                        text_style "fv_p0_btn_text"
                        selected (cg_mode == "dynamic")
                        action SetScreenVariable("cg_mode", "dynamic")
                        text_size 19
                    textbutton "静态 CG":
                        style "fv_p0_btn"
                        text_style "fv_p0_btn_text"
                        selected (cg_mode == "static")
                        action SetScreenVariable("cg_mode", "static")
                        text_size 19
                text "动态资源缺失的 CG 将自动回退静态，不影响进入游戏。" size 15 color "#382A1C" font "fonts/NotoSerifCJKsc-Light.otf" line_spacing 5

            # ---- 角色配音（默认开；无配音资源时安全跳过，不打断）----
            vbox:
                spacing 8
                text "角色配音" size 21 color VN3_PAPER_INK font gui.bold_text_font
                hbox:
                    spacing 12
                    textbutton "开":
                        style "fv_p0_btn"
                        text_style "fv_p0_btn_text"
                        selected voice_on
                        action SetScreenVariable("voice_on", True)
                        text_size 19
                    textbutton "关":
                        style "fv_p0_btn"
                        text_style "fv_p0_btn_text"
                        selected (not voice_on)
                        action SetScreenVariable("voice_on", False)
                        text_size 19
                text "没有配音资源的对白将静默跳过，不报错、不弹窗打断。" size 15 color "#382A1C" font "fonts/NotoSerifCJKsc-Light.otf" line_spacing 5

            # ---- 画面比例（按设备预选，可改；局内可随时切换并当场生效）----
            vbox:
                spacing 8
                text "画面比例" size 21 color VN3_PAPER_INK font gui.bold_text_font
                hbox:
                    spacing 12
                    textbutton "20:9 手机全屏":
                        style "fv_p0_btn"
                        text_style "fv_p0_btn_text"
                        selected (aspect == "20:9")
                        action SetScreenVariable("aspect", "20:9")
                        text_size 19
                    textbutton "16:9 电脑全屏":
                        style "fv_p0_btn"
                        text_style "fv_p0_btn_text"
                        selected (aspect == "16:9")
                        action SetScreenVariable("aspect", "16:9")
                        text_size 19
                text "比例可在局内随时切换、当场生效；本次选择也会保留到下次启动。" size 15 color "#382A1C" font "fonts/NotoSerifCJKsc-Light.otf" line_spacing 5

            null height 10

            hbox:
                xalign 1.0
                yalign 0.5
                spacing 14

                textbutton fv_p0_start_label():
                    style "fv_p0_btn"
                    text_style "fv_p0_btn_text"
                    sensitive _can_start
                    action [Function(fv_p0_commit_setup, cg_mode, voice_on, aspect), Return()]
                    text_size 22

    key "game_menu" action NullAction()
    key "K_ESCAPE" action NullAction()


# ============================================================================
#  三门槛编排 label：免责 → 取名 → 设置 → 落库名字与设置。
#  由 label start 在进入正文前 call；继续 / 读档不走本流程。
# ============================================================================

label fv_p0_opening:

    # 门槛 1：免责同意（首次必过；已同意过的新游戏不再强制）。
    if not persistent.notice_ack:
        call screen fv_consent_gate

    # 门槛 2：取名（现有取名屏；回灌通用组件到位后切换 WORK_NAME_SCREEN）。
    $ _p0_name_screen = fv_p0_name_screen()
    call screen expression _p0_name_screen

    # 门槛 3：开局设置。
    call screen fv_setup_screen

    # 落库玩家名（留空走本部默认名）并应用开局设置。
    $ fv_apply_player_name()
    $ fv_p0_apply_setup()

    return


# ============================================================================
#  屏幕：first_run_notice（「重新阅读玩家须知」· 设置页复阅入口）
#  ----------------------------------------------------------------------------
#  2026-12-18 r9 / GLM-5.3 评审迭代：设置页「重新阅读玩家须知」按钮的
#  action Show("first_run_notice", mode="review") 此前没有对应 screen（点了没反应）。
#  这里补上只读复阅屏：与首启须知 fv_consent_gate 同文案
#  （fv_p0_disc("DISCLAIMER_TITLE") / fv_p0_disc("DISCLAIMER_SUMMARY")），
#  但只读、可关（关闭按钮 / Esc / 右键），不写同意标记、不拦主菜单。
#  mode 参数：设置页入口以 Show("first_run_notice", mode="review") 调用；当前只有
#  「只读复阅」一种形态 —— 参数是预留位，暂无其它取值分支（GLM-5.3 第 2 轮终审：注明，别装样子）。
# ============================================================================

screen first_run_notice(mode="review"):
    modal True
    zorder 120

    add Solid("#0E0A08CC")

    frame:
        style "fv_p0_panel"
        xalign 0.5
        yalign 0.5
        xsize 1000
        padding (40, 30, 40, 26)

        vbox:
            spacing 12

            text "PLAYER NOTICE / REVIEW" size 12 color "#6B4A22" kerning 5
            text fv_p0_disc("DISCLAIMER_TITLE") size 32 color VN3_PAPER_INK kerning 4 font gui.bold_text_font
            add Solid("#6B4A22") xsize 96 ysize 2
            null height 6

            viewport:
                ysize 400
                scrollbars "vertical"
                mousewheel True
                draggable True

                vbox:
                    spacing 12
                    xsize 920

                    for dsum in (fv_p0_disc("DISCLAIMER_SUMMARY") or []):
                        text "· [dsum]" size 18 color VN3_PAPER_INK line_spacing 9 font gui.text_font

                    null height 8
                    textbutton "阅读《使用条款与免责声明》全文":
                        style "fv_p0_quick"
                        text_style "fv_p0_quick_text"
                        action Show(fv_p0_disc_screen())
                        text_size 17
                        text_color "#6B4A22"
                        text_hover_color "#8C6A3C"

            null height 16
            add Solid("#5A3E2E") xsize 920 ysize 1
            null height 18

            hbox:
                xalign 1.0
                yalign 0.5

                textbutton "关闭":
                    style "fv_p0_btn"
                    text_style "fv_p0_btn_text"
                    action Hide("first_run_notice")
                    text_size 21

    key "game_menu" action Hide("first_run_notice")
    key "K_ESCAPE" action Hide("first_run_notice")
