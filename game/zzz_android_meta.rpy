# -*- coding: utf-8 -*-
# ============================================================================
#  zzz_android_meta.rpy — 显示名收口（最后加载，init 999）
#  2026-12-18 安卓图标 / 包名批次新增。
#  · 只覆盖 config.name（窗口标题、关于页抬头、载入页同源显示）；
#  · 不改 WORK_TITLE_* 等常量，也不改 build.name —— build.name 在 init 950 用于
#    拼 win/linux/Setup 发行文件名，改中文会连带改发行包名（本轮不动桌面产物）；
#  · 桌面图标名与「最近任务」标题读的是 android.json 的 name/icon_name
#    （= activity label），由出包脚本写入，与本文件保持一致。
# ============================================================================

init 999 python:
    config.name = "遗嘱第七页 · The Seventh Clause"
