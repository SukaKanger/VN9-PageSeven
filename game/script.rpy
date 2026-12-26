# GENERATED FROM engine_ui
# source: engine_ui/templates/script.rpy
# engine_rev: 61f0efffba  materialized: 2026-11-29T07:56:11Z
# 禁止在本工程本地编辑样式 / 点位；改动请回引擎单一真源。

# ============================================================
#  FluffVN 引擎 · 极简演示入口（非剧情正文）
#  ------------------------------------------------------------
#  · 仅用于引擎 / 皮肤自检：一段对白 + 一处选项；
#  · 剧情正文由各作品工程在接入期替换本文件；
# ============================================================

init python:
    import os
    config.keymap["self_voicing"] = []



default persistent.vn9_window_migrated_v4 = False


label before_main_menu:
    return


label splashscreen:

    $ preferences.self_voicing = False
    if not persistent.vn9_window_migrated_v4:
        $ preferences.fullscreen = False
        $ preferences.maximized = False
        $ persistent.vn9_window_migrated_v4 = True

    if not preferences.text_cps or preferences.text_cps > 80:
        $ preferences.text_cps = 28

    # S1 制作方白卡 → S2 引擎白卡 → S3 加载屏（时长沿用母版启动序列口径）
    show screen prod_card
    with None
    $ renpy.pause(0.5, hard=True)
    hide screen prod_card

    show screen fv_splash
    with Dissolve(0.6)
    $ renpy.pause(0.5, hard=True)
    hide screen fv_splash

    call fv_preload_run


    return




# ---------- 常规演示入口（作品接入后替换为正文） ----------

label start:

    # P0 三门槛：免责同意 → 取名 → 开局设置（共享组件 ui_p0_opening.rpy）。
    call fv_p0_opening

    $ vn3_stage_reset()
    $ vn3_unlock_chapter("ch01")

    # 正文入口：进入第一章。原黑场占位入口完整保留于 vn9_legacy_start（未删除，备查）。
    jump vn9_ch01


label vn9_legacy_start:

    # P0 三门槛：免责同意 → 取名 → 开局设置（共享组件 ui_p0_opening.rpy）。
    call fv_p0_opening

    scene black with Fade(0.4, 0.0, 0.4)
    "（占位）正文由各作品工程在接入期替换本入口。"




