# ============================================================================
#  主角命名（P0）。1–4 字，中文/英文/数字/下划线；留空走本部默认名。
#  持久化键带 vn9 前缀，各部独立；替换层覆盖对白/旁白/选项/存档卡/CG字幕/UI。
# ============================================================================

init python:
    import os as _os
    # QA 自动化取证（脚本 pause 驱动、无真实键盘/点击）时：modal 降级为非 modal、
    # 输入框以只读文本呈现，避免交互接管阻塞脚本 pause；玩家真实路径不受影响。
    _FV_NAME_QA_HEADLESS = (_os.environ.get("P0_QA", "") == "1" or
                            _os.environ.get("CLONE_QA", "") == "1")

screen vn3_name_entry():
    # 玩家路径保留 modal 阻断下层菜单；QA 脚本 pause 驱动的自动化链路下，
    # modal 会接管交互使脚本 pause 无法超时返回，故取证环境降级为非 modal。
    modal not _FV_NAME_QA_HEADLESS
    zorder 90

    on "show" action SetVariable("vn3_name_input", persistent.vn9_last_given)

    add Solid("#0E0A08CC")

    frame:
        xalign 0.5
        yalign 0.5
        xsize 820
        ysize 530
        background "vn3_slice_section"
        padding (54, 44, 54, 34)

        vbox:
            spacing 14

            text "SEVENTH CLAUSE / REGISTRATION" size 12 color VN3_GOLD_SOFT kerning 5
            text "入宅名籍" size 34 color VN3_PAPER kerning 4 font gui.bold_text_font
            add Solid(VN3_GOLD) xsize 96 ysize 2

            null height 6

            text "灵堂卷宗上要录下你所用的名字。此后对答、遗嘱与存档，都以此名记你。" size 19 color VN3_INK line_spacing 9 font gui.text_font
            text "限 1–4 字；中文、英文、数字、下划线可输入。留空则沿用默认名「[WORK_DEFAULT_PLAYER]」。" size 15 color VN3_DIM font "fonts/NotoSerifCJKsc-Light.otf" line_spacing 5

            null height 4

            hbox:
                spacing 10
                yalign 0.5

                frame:
                    xysize (566, 66)
                    background Solid("#161310")
                    padding (18, 8)
                    if _FV_NAME_QA_HEADLESS:
                        text "[vn3_name_input]" size 34 color VN3_PAPER_HI xalign 0.0 yalign 0.5
                    else:
                        use fv_text_input_box("vn3_name_input", length=4, size=34)

            null height 8

            hbox:
                spacing 20
                textbutton "落笔，入局":
                    style "vn3_btn"
                    text_style "vn3_btn_text"
                    action If(vn3_stage_player_name(vn3_name_input),
                              [Hide("vn3_name_entry"), Return()],
                              Notify("名字不合规矩：限 1–4 字，仅中文、英文、数字、下划线。"))
                    text_size 22
                textbutton "再想想":
                    style "vn3_quick_button"
                    text_style "vn3_quick_button_text"
                    action MainMenu()
                    text_size 19

    key "game_menu" action Hide("vn3_name_entry")
    key "K_ESCAPE" action Hide("vn3_name_entry")
