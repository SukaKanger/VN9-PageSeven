# GENERATED FROM engine_ui
# source: engine_ui/framework/modules/ui_preferences.rpy
# engine_rev: 61f0efffba  materialized: 2026-11-29T07:56:11Z
# 禁止在本工程本地编辑样式 / 点位；改动请回引擎单一真源。

# ============================================================
#  VN3 • 设置面板（对齐 VN2 ui2/40_preferences.rpy 版式）
#  ------------------------------------------------------------
#  两列自然堆叠 + 通栏底栏收口；所有项即时写入 persistent / preferences。
#  字号三档落 persistent.vn9_text_scale，对白与人名实时读，不写死 init。
#  竖屏分支：单列纵向堆叠，分区宽 = safe_w；横屏保持双列原样。
# ============================================================

init offset = 1

define VN3_SET_COL_W = 700


screen vn3_section(title, delay=0.0, w=None, side="fade", h=None):
    frame:
        background "vn3_set_frame"
        xsize (w if w else VN3_SET_COL_W)
        if h:
            ysize h
        padding (24, 8, 24, 4)
        if side == "left":
            at vn3_slide_left(delay)
        elif side == "right":
            at vn3_slide_right(delay)
        else:
            at vn3_fade(delay)

        vbox:
            spacing 3
            text title:
                style "vn3_text"
                font "fonts/NotoSerifCJKsc-Regular.otf"
                size 24
                color "#6B4A22"
                kerning 2.0
                yoffset 2

            add "vn3_set_divider":
                xysize (((w - 68) if w else 632), 2)

            transclude


screen vn3_pref_left(sec_w):
    $ _ts = persistent.vn9_text_scale
    $ _cur = VN3_TEXT_SCALES[_ts][1]

    vbox:
        spacing 4
        use vn3_section("显示", 0.00, w=sec_w, side="fade"):
            vbox:
                spacing 3
                text "窗口模式":
                    style "vn3_paper_small"

                hbox:
                    spacing 6
                    textbutton "窗口":
                        style "vn3_set_btn"
                        text_style "vn3_set_btn_text"
                        action Preference("display", "window")

                    textbutton "全屏":
                        style "vn3_set_btn"
                        text_style "vn3_set_btn_text"
                        action Preference("display", "fullscreen")

                hbox:
                    spacing 8
                    yalign 0.5
                    text "画面比例":
                        style "vn3_paper_text"
                        size 20
                        yalign 0.5
                    hbox:
                        spacing 6
                        textbutton "16:9 电脑全屏":
                            style "vn3_set_btn"
                            text_style "vn3_set_btn_text"
                            selected (fw_aspect_tier() == "16:9")
                            action Function(fw_apply_aspect, "16:9")
                        textbutton "20:9 手机全屏":
                            style "vn3_set_btn"
                            text_style "vn3_set_btn_text"
                            selected (fw_aspect_tier() == "20:9")
                            action Function(fw_apply_aspect, "20:9")

                text "（F11 / Alt+Enter 也能切换全屏）":
                    style "vn3_paper_small"
                    color "#5E4C37"

        use vn3_section("文字", 0.06, w=sec_w, side="fade"):
            vbox:
                spacing 2
                text "文字速度":
                    style "vn3_paper_text"
                    size 21

                use fv_bitmap_stepper("", Preference("text speed"), fmt=fv_fmt_cps)

                $ cps_on = (preferences.text_cps or 0) > 0

                textbutton ("逐字显示：开（打字音会响）" if cps_on else "逐字显示：关（文字瞬间出现）"):
                    style "vn3_set_btn"
                    text_style "vn3_set_btn_text"
                    action Preference("text speed", 0 if cps_on else 28)

                text "关掉后文字瞬间出完，也不会播打字音":
                    style "vn3_paper_small"
                    color "#5E4C37"

                null height 2
                # 逐字打字音总开关：默认关闭；音量跟随音效通道，语音占用时自动抑制。
                textbutton ("逐字打字音：开" if persistent.fv_type_sound_enabled else "逐字打字音：关"):
                    style "vn3_set_btn"
                    text_style "vn3_set_btn_text"
                    action Function(fv_toggle_type_sound)

                null height 2
                text "自动播放等待":
                    style "vn3_paper_text"
                    size 21

                use fv_bitmap_stepper("", Preference("auto-forward time"), fmt=fv_fmt_afm)

                null height 3
                text "字号　当前 [_cur] px":
                    style "vn3_paper_text"
                    size 21

                hbox:
                    spacing 6
                    for i, item in enumerate(VN3_TEXT_SCALES):
                        textbutton item[0]:
                            style "vn3_set_btn"
                            text_style "vn3_set_btn_text"
                            selected (_ts == i)
                            action Function(vn3_set_text_scale, i)

        use vn3_section("背景与其他", 0.12, w=sec_w, side="fade"):
            vbox:
                spacing 3
                hbox:
                    spacing 8
                    text "主菜单背景":
                        style "vn3_paper_text"
                        size 20
                        yalign 0.5
                    textbutton "[vn3_ambience_label()]":
                        style "vn3_set_btn"
                        text_style "vn3_set_btn_text"
                        action Function(vn3_cycle_ambience)

                text "跟随时间：06:00–18:00 白天，其余夜晚":
                    style "vn3_paper_small"
                    color "#5E4C37"

                textbutton "减少动画（晕动症友好）":
                    style "vn3_set_btn"
                    text_style "vn3_set_btn_text"
                    selected persistent.reduce_motion
                    action Function(vn3_toggle_reduce_motion)

                text "开启后转场降到 0.12s 纯淡入，光影接近静止":
                    style "vn3_paper_small"
                    color "#5E4C37"

                hbox:
                    spacing 8
                    yalign 0.5

                    textbutton "跳过转场动画":
                        style "vn3_set_btn"
                        text_style "vn3_set_btn_text"
                        action InvertSelected(Preference("transitions", "toggle"))

                    textbutton "重新阅读玩家须知":
                        style "vn3_set_btn"
                        text_style "vn3_set_btn_text"
                        action Show("first_run_notice", mode="review")

                textbutton "阅读免责声明全文":
                    style "vn3_set_btn"
                    text_style "vn3_set_btn_text"
                    action Function(renpy.show_screen, "vn3_disclaimer_view")


screen vn3_pref_right(sec_w):
    vbox:
        spacing 4
        use vn3_section("音量", 0.03, w=sec_w, side="fade"):
            vbox:
                spacing 2
                text "音乐":
                    style "vn3_paper_text"
                    size 21
                use fv_bitmap_stepper("", Preference("music volume"), fmt=fv_fmt_volume)

                null height 2
                text "音效 / 环境音":
                    style "vn3_paper_text"
                    size 21
                use fv_bitmap_stepper("", Preference("sound volume"), fmt=fv_fmt_volume)

                null height 2
                text "语音":
                    style "vn3_paper_text"
                    size 21
                use fv_bitmap_stepper("", Preference("voice volume"), fmt=fv_fmt_volume)

                textbutton ("语音朗读（本机 Breeze）：开" if persistent.fv_tts_on else "语音朗读（本机 Breeze）：关"):
                    style "vn3_set_btn"
                    text_style "vn3_set_btn_text"
                    selected persistent.fv_tts_on
                    action Function(tts_toggle)
                
                text "本机回环推理，默认关闭；未启动服务或合成失败时只显示文字":
                    style "vn3_paper_small"
                    color "#5E4C37"
                
                null height 2
                textbutton "角色说话时自动压低音乐":
                    style "vn3_set_btn"
                    text_style "vn3_set_btn_text"
                    selected preferences.emphasize_audio
                    action Preference("emphasize audio", "toggle")

                text ("开：音乐自动退到约 18%" if preferences.emphasize_audio else "关：音乐保持当前音量"):
                    style "vn3_paper_small"
                    color "#5E4C37"

                null height 4
                textbutton "全部静音":
                    style "vn3_set_btn"
                    text_style "vn3_set_btn_text"
                    action Preference("all mute", "toggle")

        use vn3_section("快进", 0.09, w=sec_w, side="fade"):
            vbox:
                spacing 2
                textbutton "跳过未读文本":
                    style "vn3_set_btn"
                    text_style "vn3_set_btn_text"
                    action Preference("skip", "toggle")

                text ("开：连没读过的也跳过" if preferences.skip_unseen else "关：只跳已读（推荐）"):
                    style "vn3_paper_small"
                    color "#5E4C37"

                null height 2
                textbutton "选项之后继续跳过":
                    style "vn3_set_btn"
                    text_style "vn3_set_btn_text"
                    action Preference("after choices", "toggle")

                text "（选项本身一定会打断跳过）":
                    style "vn3_paper_small"
                    color "#5E4C37"

        use vn3_section("界面反馈", 0.12, w=sec_w, side="fade"):
            vbox:
                spacing 2
                text "点击 / 悬停：轻量界面音":
                    style "vn3_paper_small"
                text "返回 / 翻页 / 存档 / 确认：独立音色":
                    style "vn3_paper_small"
                text "菜单行 hover：深色玻璃条压亮并右推 12px":
                    style "vn3_paper_small"

                null height 4
                text "存档与版本":
                    style "vn3_paper_text"
                    size 21
                text "章节 [VN3_CHAPTER_TOTAL] / CG [VN3_CG_TOTAL] 张 / 结局 [VN3_ENDING_TOTAL] 个　｜　自动 5 槽 / 手动 9×6":
                    style "vn3_paper_small"


screen preferences():

    tag menu

    $ ts = persistent.vn9_text_scale
    $ cur_size = VN3_TEXT_SCALES[ts][1]
    $ ch_n, cg_n, end_n = vn3_progress()

    # 竖屏单列堆叠、分区宽回安全宽（不再扣 320 导航栏，竖屏导航帧宽 0）；横屏双列、分区宽 700 原样。
    $ _pp = fw_is_portrait()
    $ _pp_w = FV_SAFE_W if _pp else max(1200, min(1470, fv_menu_group_w() - FV_MENU_NAV_W - 34 - 20))
    $ _sec_w = FV_SAFE_W if _pp else int(min(VN3_SET_COL_W, (_pp_w - 30) // 2))

    use game_menu(_("设置"), scroll="viewport", menu_bg=True):

        vbox:
            spacing 8
            xsize _pp_w
            xalign 0.5

            if _pp:
                vbox:
                    spacing 8
                    use vn3_pref_left(_sec_w)
                    use vn3_pref_right(_sec_w)
            else:
                hbox:
                    spacing 30
                    xalign 0.5
                    use vn3_pref_left(_sec_w)
                    use vn3_pref_right(_sec_w)
