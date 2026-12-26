# GENERATED FROM engine_ui
# source: engine_ui/framework/core/50_ui_version.rpy
# engine_rev: 61f0efffba  materialized: 2026-11-29T07:56:11Z
# 禁止在本工程本地编辑样式 / 点位；改动请回引擎单一真源。

# ============================================================
#  FluffVN 引擎 · 版本号单一真值
#  ------------------------------------------------------------
#  版本档位优先读作品配置 WORK_VERSION_*（work/00_work_config.rpy），
#  未配置时回退下列母版缺省；外部号 / 内部号 / 构建号 / 发行名
#  一律由本文件拼装，界面文案不得手写版本串。
#  注意：作品 define 为 init 0 优先级，取值与拼装放在 init 10，
#  晚于全部作品配置加载，避免读到母版缺省兜底值。
#
#  出包命名（SDK distribute 实测规则）：
#  - zip 外层名 / 内层顶层目录 = build.directory_name + "-" + 包变体(win)；
#  - exe / py 基名 = build.executable_name。
#  故 directory_name 取词干（不含 -win），由 win 变体补后缀；
#  executable_name 取完整发行名（含 -win），保证内外同名同源。
# ============================================================

init -6 python:

    # 引擎标识（FluffVN = 内部项目编号 ProjV1，沿用母版双版本号规则）
    FV_ENGINE_NAME    = "FluffVN"
    FV_ENGINE_VERSION = "1.2.0-beta"
    FV_ENGINE_INTERNAL = "20260014"
    FV_ENGINE_TAGLINE = "深度定制视觉小说引擎"

    # 母版缺省档位（作品未覆盖时兜底）
    _DEF_MAJOR    = 0
    _DEF_YEAR     = 2026
    _DEF_CHAPTERS = 1
    _DEF_PATCH    = 0
    _DEF_STAGE    = "alpha"


init 10 python:

    def _work_version(name, default):
        return getattr(store, name, default)

    WORK_VERSION_MAJOR    = _work_version("WORK_VERSION_MAJOR", _DEF_MAJOR)
    WORK_VERSION_YEAR     = _work_version("WORK_VERSION_YEAR", _DEF_YEAR)
    WORK_VERSION_CHAPTERS = _work_version("WORK_VERSION_CHAPTERS", _DEF_CHAPTERS)
    WORK_VERSION_PATCH    = _work_version("WORK_VERSION_PATCH", _DEF_PATCH)
    WORK_VERSION_STAGE    = _work_version("WORK_VERSION_STAGE", _DEF_STAGE)

    # ---- 三套版本号（拼合，不要手改）----
    # 内部版本：大版本 + YYYY + 补丁号四位；外部版本：大版本.章节.补丁-阶段；构建版本：纯数字点分。
    # 内部版本：大版本(1位) + 年份(4位) + 补丁号(4位)，如 1.28.1 -> "120260001"
    # 2026-12-18（r9 / GLM-5.3 评审迭代）：旧公式 %04d%04d 不含大版本，版本线升到 1.x 后
    # 内部号会比 0.x 末版还小（回退）；含大版本后保持单调递增。
    WORK_VERSION_INTERNAL = ("%d%04d%04d" % (WORK_VERSION_MAJOR, WORK_VERSION_YEAR, WORK_VERSION_PATCH))
    config.version = "%d.%d.%d-%s" % (
        WORK_VERSION_MAJOR,
        WORK_VERSION_CHAPTERS,
        WORK_VERSION_PATCH,
        WORK_VERSION_STAGE,
    )

    # 构建用纯数字点分版本（Android versionName 必须数字点分，不带阶段后缀）
    build.version = "%d.%d.%d" % (
        WORK_VERSION_MAJOR,
        WORK_VERSION_CHAPTERS,
        WORK_VERSION_PATCH,
    )

    # 发行标识：ASCII 作品标识来自作品配置；未配置时回退 WORK_ID。
    _work_name = getattr(store, "WORK_BUILD_NAME", None) or getattr(store, "WORK_ID", "FluffVN")
    _work_id = getattr(store, "WORK_ID", "vn9")

    # 词干与完整发行名（版本段由上方常量拼出，不手写版本串）：
    #   词干 FluffVN-<WORK_ID 大写>-<WORK_BUILD_NAME>-<外部版本>
    #   完整发行名 = 词干 + "-win"
    WORK_RELEASE_STEM = "FluffVN-%s-%s-%s" % (
        _work_id.upper(), _work_name, config.version)
    store.WORK_RELEASE_NAME = WORK_RELEASE_STEM + "-win"

    # directory_name 取词干（win 变体再补 -win）；executable_name 取完整发行名。
    build.directory_name = WORK_RELEASE_STEM
    build.executable_name = store.WORK_RELEASE_NAME
