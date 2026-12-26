# GENERATED FROM engine_ui
# source: engine_ui/templates/options.rpy
# engine_rev: 61f0efffba  materialized: 2026-11-29T07:56:11Z
# 禁止在本工程本地编辑样式 / 点位；改动请回引擎单一真源。

## This file contains options that can be changed to customize your
## game.
##
## 本模板由引擎 engine_ui 产出，禁止在各部工程本地手改样式 / 点位。
## 作品名 / 构建标识 / 存档目录来自 framework/work/00_work_config.rpy。


## Basics ######################################################################

## A human-readable name of the game. This is used to set the default
## window title, and shows up in the interface and error reports.
## 取值来源：WORK_TITLE_ZH（作品配置）。

## Determines if the title given above is shown on the main menu
## screen. Set this to False to hide the title.

define gui.show_name = True


## Text that is placed on the game's about screen.
## 取值来源：WORK_TITLE_ZH / WORK_TITLE_EN（作品配置）。


## A short name for the game used for executables and directories in the
## built distribution. This must be ASCII-only, and must not contain
## spaces, colons, or semicolons.
## 取值来源：WORK_BUILD_NAME（作品配置）。


## Sounds and music ############################################################

define config.has_sound = True
define config.has_music = True
define config.has_voice = True


## Uncomment the following line to set an audio file that will be played
## while the player is at the main menu. This file will continue playing
## into the game, until it is stopped or another file is played.

define config.main_menu_music = "audio/bgm/bgm_title.mp3"


## Transitions #################################################################

define config.enter_transition = dissolve
define config.exit_transition = dissolve
define config.intra_transition = dissolve
define config.after_load_transition = None
define config.end_game_transition = None


## Window management ###########################################################

define config.window = "auto"
define config.window_show_transition = Dissolve(.2)
define config.window_hide_transition = Dissolve(.2)


init python:
    # 作品标识类配置集中在本块赋值（晚于 work 配置加载）；其余选项不在此改动。
    config.name = WORK_TITLE_EN
    gui.about = WORK_TITLE_ZH + " / " + WORK_TITLE_EN
    build.name = WORK_BUILD_NAME
    config.save_directory = "FluffVN_" + WORK_ID

    # 选项（menu）出现时保留当前说话人的对白窗：默认 window_auto_hide 名单含 "menu"，
    # 会在选项弹出前自动藏窗；这里把 menu 移出自动隐藏名单，who/what 最后一句仍可见。
    if "menu" in config.window_auto_hide:
        config.window_auto_hide.remove("menu")


## Preference defaults #########################################################

default preferences.text_cps = 28
default preferences.afm_time = 15


## Save directory ##############################################################
## 存档目录：FluffVN_<WORK_ID>；各作品存档互不串档。


## 默认显示模式 ################################################################
## 设计画布 1920×1080；默认窗口化，不要全屏。
## 渲染器把整张 1920 画布等比缩到窗口，玩家可在设置里切全屏。

default preferences.fullscreen = False


## Icon ########################################################################

define config.window_icon = "gui/window_icon.png"


## Build configuration #########################################################

init python:

    ## The following functions take file patterns. File patterns are case-
    ## insensitive, and matched against the path relative to the base
    ## directory, with and without a leading /. If multiple patterns match,
    ## the first is used.

    build.classify('**~', None)
    build.classify('**.bak', None)
    build.classify('**.bak*', None)
    build.classify('**/.**', None)
    build.classify('**/#**', None)
    build.classify('**/thumbs.db', None)
    ## [出包排除·20261215] harness 抓图 / 探针 / 备份 / 存档 / 日志一律不入包（七部同一口径）。
    ##   Ren'Py distribute 的 classify 是「先匹配先生效」，故本块落在 build 配置最前。
    build.classify('qa_*/', None)
    build.classify('qa_*', None)
    build.classify('zz_*/', None)
    build.classify('zz_*', None)
    build.classify('**/qa_*/', None)
    build.classify('**/qa_*', None)
    build.classify('**/zz_*/', None)
    build.classify('**/zz_*', None)
    build.classify('**_backup_*/', None)
    build.classify('**_backup_*', None)
    build.classify('**/saves/', None)
    build.classify('**/log.txt', None)
    build.classify('**/traceback.txt', None)
    build.classify('**/errors.txt', None)
    build.classify('**.bak*', None)
    ## [补缺·20261216] 内部台账 / 草稿 / 表格 / 审查报告 / 项目元数据 —— 七部统一口径（G-S01/S02/S07/S08；game 内 .rpy 无运行时引用）
    build.classify('**/_drafts/', None)
    build.classify('**/_drafts/**', None)
    build.classify('**/status/', None)
    build.classify('**/status/**', None)
    build.classify('**/*.csv', None)
    build.classify('**/deai_*', None)
    build.classify('**/*审查报告*', None)
    build.classify('**/fluffvn.project.json', None)
    build.classify('**/fluffvn.project.json*', None)

    ## 入包合规文件
    build.classify('README.md', 'all')
    build.classify('LICENSE', 'all')
    build.classify('LICENSE-ASSETS.txt', 'all')
    build.classify('THIRD_PARTY_NOTICES.md', 'all')

    ## 内部开发 / 备份 / 台账目录不随 QA 包外流。
    build.classify('design/**', None)
    build.classify('docs/**', None)
    build.classify('qa/**', None)
    build.classify('tools/**', None)
    build.classify('build/**', None)
    build.classify('release/**', None)
    build.classify('assets/**', None)
    build.classify('drafts/**', None)
    build.classify('snapshots/**', None)
    build.classify('ui/**', None)
    build.classify('_backup_*/**', None)
    build.classify('_broken_*/**', None)

    ## 内部去 AI 台账 / 审查报告 / 框架索引不随 QA 包外流（带 **/ 前缀，根目录与子目录均拦截）。
    build.classify('**.csv', None)
    build.classify('**/*审查报告*.md', None)
    build.classify('**/deai_*', None)
    build.classify('**/framework/_index.md', None)

    ## 发布阻断：工程根目录测试存档残留不入包。
    build.classify('saves/**', None)
    build.classify('project.fluff.json*', None)
    build.classify('**.log', None)
    build.classify('game/cache/**', None)
    build.classify('game/errors.txt', None)
    build.classify('game/log.txt', None)
    build.classify('game/traceback.txt', None)
    build.classify('game/**.txt', 'all')
    build.classify('**.txt', None)

    ## 动态 CG：运行时只认 VP9/WebM；mp4 原档留工程不入包，webm 入包。
    build.classify('game/images/cg/*.mp4', None)
    build.classify('game/images/cg_motion/**.mp4', 'all')
    build.classify('game/images/cg_motion/**.webm', 'all')
    build.classify('game/images/cg/**', 'all')
    build.classify('game/images/cg_cover/**', 'all')

    ## 脚本归入 scripts.rpa；素材（图 / 音 / 语音）仍散放。
    build.classify('game/qa/**', None)
    build.classify('game/qa_*', None)
    build.classify('game/zz_*', None)

    ## 测试/探针脚本不入包（qa_* / zz_*）
    build.classify('game/qa_*.rpy', None)
    build.classify('game/qa_*.rpyc', None)
    build.classify('game/zz_*.rpy', None)
    build.classify('game/zz_*.rpyc', None)

    build.archive('scripts', 'all')
    build.classify('game/**.rpy', 'scripts')
    build.classify('game/**.rpyc', 'scripts')
    build.classify('game/**.rpym', 'scripts')
    build.classify('game/**.rpymc', 'scripts')

    build.documentation('*.html')
    build.documentation('*.txt')


## ---------------------------------------------------------------------------
## 版本号：1.28.2-5-beta
##   本轮口径：1.28.2-5-beta —— 大版本 1 / 已完成章节 28 / 补丁 2 / 阶段 5-beta（2026-12-19）；本轮内容：存档崩溃修复 / 跨作品残留清理 / UI·画廊·webm 修复收口
##   单一真值：WORK_VERSION_*（framework/work/00_work_config.rpy）。
##   GLM-5.3 评审迭代：本文件不再写死版本字面量 —— init 950 用 WORK_VERSION_* 重拼
##   外部号 / 构建号并同源重算发行名；目标版本号只在出包门禁脚本里出现一次
##   （r9 pack/scripts/common.ps1 的 EXPECT_VERSION）。
init 950 python:
    config.version = "%d.%d.%d-%s" % (
        int(WORK_VERSION_MAJOR), int(WORK_VERSION_CHAPTERS),
        int(WORK_VERSION_PATCH), str(WORK_VERSION_STAGE))
    build.version = "%d.%d.%d" % (
        int(WORK_VERSION_MAJOR), int(WORK_VERSION_CHAPTERS), int(WORK_VERSION_PATCH))
    _fv_rel_base = "%s-%s-%s-%s" % (
        FV_ENGINE_NAME, WORK_ID.upper(), WORK_BUILD_NAME, config.version)
    build.directory_name = _fv_rel_base
    build.name = _fv_rel_base + "-win"
    build.executable_name = _fv_rel_base + "-win"

init 960 python:
    # 自检（GLM-5.3 评审迭代）：期望串由 WORK_VERSION_* 重拼，不写字面量；
    # framework 拼装值 / init 950 定版值 / 此处重拼值 三者任一漂移即当场抛错。
    _fv_expect_ext = "%d.%d.%d-%s" % (
        int(WORK_VERSION_MAJOR), int(WORK_VERSION_CHAPTERS),
        int(WORK_VERSION_PATCH), str(WORK_VERSION_STAGE))
    _fv_expect_num = "%d.%d.%d" % (
        int(WORK_VERSION_MAJOR), int(WORK_VERSION_CHAPTERS), int(WORK_VERSION_PATCH))
    if config.version != _fv_expect_ext or build.version != _fv_expect_num:
        raise Exception(
            "版本号不一致：config.version=" + str(config.version)
            + " / build.version=" + str(build.version)
            + "（期望 " + _fv_expect_ext + " / " + _fv_expect_num + "）")
