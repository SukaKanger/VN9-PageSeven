# VN9_遗嘱第七页 · 配音最小播放层（2026-12-07）
# ----------------------------------------------------------------------------
# 口径（硬性，接入正式配音前不得突破）：
#   1. 总开关 FV_VOICE_ENABLED 默认 False：游戏内语音默认关闭，玩家显式开启后才出声；
#   2. 不改剧情正文、不改台词文本、不动 story_wire_20261202.rpy 任何字符；
#   3. 检索键 = 章节(chNN) + 行号(源文件行号)，不依赖台词文本做键；
#   4. 缺件静默跳过：文件不存在不报错、不抛异常、不卡流程，不写占位假路径；
#   5. 音频约定路径：audio/voice/<角色tag>/<chapter>_<line_no>.ogg；
#   6. 本文件只做本机内部链路验证；Breeze 自托管输出仅限 research / non-commercial，
#      未经书面授权不得拷入发行包（见 qa_reports/voice_20261207/VOICE_INTEGRATION_SPEC.md）。
#
# 既有占位规范（保留备查）：
#   - 未配音角色一律不加 voice 行，保持静默；
#   - 批量接入前先跑 lint，确认 0 fatal 再提交。

define FV_VOICE_ENABLED = False
define FV_VOICE_ROOT = "audio/voice/"
# 探针临时根目录（仅实机验证用，留空时走游戏内 audio/voice/ 约定路径；不打包）。
define FV_VOICE_DEBUG_ROOT = ""

# 本机外部只读试听挂载（2026-12-07，仅限 research / non-commercial 本机试听）：
#   - 不拷音频进工程、不进分发包；searchpath 保持不变，外部目录不参与打包扫描；
#   - 根目录来自环境变量 FV_VOICE_MOUNT_ROOT；未设时回读本层同目录标志文件
#     .fv_voice_mount（首行绝对路径）。两者皆空 / 目录不存在 → 挂载为空，
#     静默跳过，不注册任何外部读取钩子，不影响正常游玩；
#   - 合成前缀 extvoice/ 只在运行期存在，磁盘工程内不存在同名文件。
define FV_VOICE_MOUNT_PREFIX = "extvoice/"

init python:

    import os as _fv_v_os
    import re as _fv_v_re
    from renpy.audio import sound as _fv_v_sound

    # 运行期内存状态：不入库、不进存档、不参与回滚。
    store._fv_v_last = None
    store._fv_v_last_chapter = ""

    # tag → 外部定稿角色名（本部尚未选角：空表；回退用 tag 作目录名，
    # 待 _lines/<VN>/cast.csv 落表后回填 tag→定稿名映射）。
    _FV_VOICE_NAME_MAP = {}

    def _fv_v_mount_root():
        """解析本机挂载根；为空或不存在返回 ""，调用方静默跳过。"""
        try:
            root = _fv_v_os.environ.get("FV_VOICE_MOUNT_ROOT", "").strip()
            if not root:
                flag = _fv_v_os.path.join(
                    renpy.config.gamedir, "framework", "work", ".fv_voice_mount")
                if _fv_v_os.path.isfile(flag):
                    with open(flag, "r", encoding="utf-8-sig") as f:
                        root = f.readline().strip()
            if root and _fv_v_os.path.isdir(root):
                return root
        except Exception:
            pass
        return ""

    def _fv_v_mount_abs(name):
        """合成前缀名 → 外部绝对路径；非挂载前缀或越界返回 None。
        loader 可能前置 audio/ 等目录段，按段定位 extvoice 之后的相对路径。"""
        if not _fv_v_mount_root or not isinstance(name, str):
            return None
        parts = name.replace("\\", "/").lstrip("/").split("/")
        if "extvoice" not in parts:
            return None
        i = parts.index("extvoice")
        tail = parts[i + 1:]
        if ".." in tail:
            return None
        if not tail:
            return None
        return _fv_v_os.path.join(_fv_v_mount_root, *tail)

    _fv_v_mount_root = _fv_v_mount_root()
    store._fv_v_mount_root = _fv_v_mount_root

    def _fv_v_open_callback(name):
        """只读钩子：仅当挂载开启且前缀匹配时打开外部文件；其余交回原链路。"""
        if not _fv_v_mount_root:
            return None
        abs_fn = _fv_v_mount_abs(name)
        if abs_fn is None:
            return None
        try:
            if _fv_v_os.path.isfile(abs_fn):
                # 复用引擎 RWopsIO 打开器，与既有 filesystem 回退链路同型，
                # 避免裸 python 文件对象被音频后端提前关闭。
                return renpy.loader.open_file(abs_fn, "rb")
        except Exception:
            return None
        return None

    def _fv_v_loadable_callback(name):
        if not _fv_v_mount_root:
            return False
        abs_fn = _fv_v_mount_abs(name)
        return bool(abs_fn and _fv_v_os.path.isfile(abs_fn))

    # 注册只读钩子；不向 config.searchpath 追加任何外部目录（打包扫描只走 searchpath）。
    _fv_v_old_open_cb = renpy.config.file_open_callback
    def _fv_v_open_chain(name):
        rv = _fv_v_open_callback(name)
        if rv is not None:
            return rv
        if _fv_v_old_open_cb is not None:
            try:
                return _fv_v_old_open_cb(name)
            except Exception:
                return None
        return None
    renpy.config.file_open_callback = _fv_v_open_chain
    renpy.config.loadable_callback = _fv_v_loadable_callback

    # 记录当前语句源行号（供章节+行号检索）；仅内存，不写存档。
    config.line_log = True

    def _fv_v_tag(who):
        """说话人 tag：优先取 say 语句原始 token（_last_say_who），回落回调 who。"""
        tag = getattr(store, "_last_say_who", None)
        if not isinstance(tag, str) or not tag:
            tag = who
        if not isinstance(tag, str):
            tag = getattr(tag, "name", None)
        return tag or ""

    def _fv_v_chapter():
        """从当前 label 解析 chNN；解析不到返回空串。"""
        try:
            label = renpy.game.context().current or ""
            m = _fv_v_re.search(r"ch(\d{1,2})", label)
            if m:
                return "ch%02d" % int(m.group(1))
        except Exception:
            pass
        return ""

    def _fv_v_line_no():
        """取最近一条 Say 语句的源文件行号；取不到返回空串。"""
        try:
            for entry in reversed(renpy.get_line_log()):
                node = getattr(entry, "node", None)
                if node is not None and type(node).__name__ == "Say":
                    return str(entry.line)
        except Exception:
            pass
        return ""

    def _fv_v_candidates(tag, chapter, line_no):
        cands = []
        if tag and chapter and line_no:
            cands.append("%s%s/%s_%s.ogg" % (FV_VOICE_ROOT, tag, chapter, line_no))
        debug = FV_VOICE_DEBUG_ROOT
        if debug and chapter and line_no:
            cands.append(debug.rstrip("/\\") + "/%s_%s.ogg" % (chapter, line_no))
        # 本机外部挂载候选：<挂载根>/<定稿名>/<chNN>/<行号>.ogg（只读，不拷入工程）。
        if _fv_v_mount_root and tag and chapter and line_no:
            name = _FV_VOICE_NAME_MAP.get(tag, tag)
            if name:
                cands.append("%s%s/%s/%s.ogg" % (
                    FV_VOICE_MOUNT_PREFIX, name, chapter, line_no))
        return cands

    def _fv_v_resolve_external(tag, chapter, line_no):
        """探针/调试用：返回外部挂载绝对路径命中项；未命中返回 ""。"""
        try:
            if not _fv_v_mount_root or not tag or not chapter or not line_no:
                return ""
            name = _FV_VOICE_NAME_MAP.get(tag, tag)
            if not name:
                return ""
            abs_fn = _fv_v_os.path.join(
                _fv_v_mount_root, name, chapter, line_no + ".ogg")
            return abs_fn if _fv_v_os.path.isfile(abs_fn) else ""
        except Exception:
            return ""

    def _fv_v_resolve(tag, chapter, line_no):
        """按约定路径逐个探测可加载性；全部缺失返回 None（静默跳过）。"""
        for cand in _fv_v_candidates(tag, chapter, line_no):
            try:
                if renpy.loadable(cand):
                    return cand
            except Exception:
                continue
        return None

    def fv_voice_stop(reason="manual"):
        """停 voice 通道并清内存记录；任何异常都吞掉，不影响剧情。"""
        try:
            _fv_v_sound.stop(channel="voice")
        except Exception:
            pass
        store._fv_v_last = None
        # 复用逐字音引擎的配音占用信号位（ui_type_sound 链），解除 busy 抑制。
        try:
            store._fv_ts_line_voiced = False
        except Exception:
            pass

    def _fv_v_begin(who, interact):
        if not FV_VOICE_ENABLED:
            return
        if not interact:
            return
        if renpy.config.skipping:
            fv_voice_stop("skip")
            return
        if getattr(persistent, "fv_voice_on", False) is False:
            fv_voice_stop("pref_off")
            return
        # 先切断上一句残留，再解析本句，避免跨句串音。
        fv_voice_stop("line_advance")
        tag = _fv_v_tag(who)
        chapter = _fv_v_chapter()
        line_no = _fv_v_line_no()
        path = _fv_v_resolve(tag, chapter, line_no)
        if not path:
            return  # 缺件：静默跳过，不报错、不卡流程
        try:
            # 走原生 voice 入口：复用引擎的通道跟踪、按 tag 音量/静音、
            # AFM 等待与历史记录；本层只负责检索文件与停音钩子。
            store.voice(path, tag=tag)
            store._fv_v_last = path
            # 标记本句带配音：逐字音引擎据此抑制同句 tick（既有检测链）。
            store._fv_ts_line_voiced = True
        except Exception:
            store._fv_v_last = None

    def fv_voice_cb(event, interact=True, **kwargs):
        # 角色回调入口：begin 时检索并播放；end/slow_done 不主动切断，
        # 交由下一句 begin 的 line_advance 或停音钩子收口。
        try:
            if event == "begin":
                _fv_v_begin(kwargs.get("who"), interact)
        except Exception:
            store._fv_v_last = None

    def _fv_v_scene_cb(layer):
        # 切场景（scene）：停当前句语音。
        fv_voice_stop("scene")

    def _fv_v_label_cb(label, abnormal=False):
        # 切章：章节号变化时停语音；同章分支不重复停。
        ch = ""
        m = _fv_v_re.search(r"ch(\d{1,2})", label or "")
        if m:
            ch = "ch%02d" % int(m.group(1))
        if ch and ch != store._fv_v_last_chapter:
            fv_voice_stop("chapter")
            store._fv_v_last_chapter = ch

    def _fv_v_load_cb():
        # 读档：清掉档前残留语音，不把上一段声音带回新上下文。
        fv_voice_stop("load")

    def _fv_v_skip_cb():
        # 快进 / 跳过：停语音。
        fv_voice_stop("fast_skip")

    # 探针/调试用只读暴露：不参与存档、不影响剧情。
    store._fv_v_resolve = _fv_v_resolve
    store._fv_v_resolve_external = _fv_v_resolve_external

    if fv_voice_cb not in config.all_character_callbacks:
        config.all_character_callbacks.append(fv_voice_cb)
    if _fv_v_scene_cb not in config.scene_callbacks:
        config.scene_callbacks.append(_fv_v_scene_cb)
    if _fv_v_label_cb not in config.label_callbacks:
        config.label_callbacks.append(_fv_v_label_cb)
    if _fv_v_load_cb not in config.after_load_callbacks:
        config.after_load_callbacks.append(_fv_v_load_cb)
    if _fv_v_skip_cb not in config.fast_skipping_callbacks:
        config.fast_skipping_callbacks.append(_fv_v_skip_cb)
