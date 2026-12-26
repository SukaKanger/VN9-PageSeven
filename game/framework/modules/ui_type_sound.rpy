# ============================================================================
#  FluffVN 共享 UI 层 · 逐字打字音引擎（VN4–VN10 复用）
#  ----------------------------------------------------------------------------
#  职责：
#   · 按逐字节奏在专用音效通道上打 tick；标点 / 空白 / 引号 / 括号不发声；
#   · 音量跟随 sfx 混音器（设置页音效滑杆），受总开关控制；
#   · voice 通道在播或挂起时绝对抑制 tick，语音结束后自动恢复；
#   · 跳过 / 快进 / 非交互行 / 瞬间出完（cps=0）不发声；
#   · 单帧补发上限 + 最小间隔兜底，快速连点不堆叠、不留残响。
#
#  作品侧只改配置键，不读本文件：
#   · WORK_TYPE_SOUND_ENABLED : bool  作品级缺省总开关（默认 False）
#   · WORK_TYPE_SOUND         : str   自定义 tick 音频路径（可加载则覆盖默认）
#   · WORK_TYPE_SOUND_VOLUME  : float 0.05–1.0，tick 相对音量，默认 0.5
#
#  本文件为净室独立实现，未抄录任何第三方工程代码。
# ============================================================================

init offset = 2

init python:

    import re as _fv_ts_re
    import time as _fv_ts_time

    # 别名导入，避免裸包导入覆盖 store.renpy 代理（口径同 ui_audio.rpy）。
    from renpy.audio import music as _fv_ts_music
    from renpy.audio import sound as _fv_ts_sound
    from renpy.audio import audio as _fv_ts_audio

    # ---- 引擎常量 ----
    FV_TYPE_CHANNEL = "fv_type"
    FV_TYPE_MIXER = "sfx"
    FV_TYPE_DEFAULT_FILE = "audio/ui/type_3.wav"
    FV_TYPE_VOLUME_DEFAULT = 0.5
    FV_TYPE_VOLUME_MIN = 0.05
    FV_TYPE_VOLUME_MAX = 1.0
    FV_TYPE_TICK_CAP_PER_FRAME = 2   # 单帧最多补发 tick，防高 cps / 连点连炸
    FV_TYPE_MIN_INTERVAL = 0.012      # 两次 tick 最小间隔（秒），兜底防抖

    # 不发声字符：空白、标点、引号、括号、省略号 / 破折号。
    _FV_TYPE_SKIP = set(
        " \t\r\n　，。！？、；：…—–·「」『』“”‘’（）《》〈〉"
        ". ,!?;:\"'()[]{}~-…·"
    )

    # ---- 运行期状态（仅内存，不入库、不进存档） ----
    store._fv_ts_active = False
    store._fv_ts_text = ""
    store._fv_ts_index = 0
    store._fv_ts_start = 0.0
    store._fv_ts_cps = 0
    store._fv_ts_done = False
    store._fv_ts_last_tick = 0.0
    store._fv_ts_line_voiced = False
    store._fv_ts_debug = []

    def _fv_ts_log(event, detail):
        try:
            store._fv_ts_debug.append((_fv_ts_time.monotonic(), event, detail))
            if len(store._fv_ts_debug) > 400:
                store._fv_ts_debug = store._fv_ts_debug[-400:]
        except Exception:
            pass

    def fv_ts_mark_line_voiced(value):
        """标记当前行是否带配音（voice 通道将播放该句）。

        通道占用判定为主口径；本标记作为同句配音的补充信号，避免空声卡 / 解码
        时序差导致漏抑制。由 begin 回调按 voice 参数置位，end 收尾清除。
        """
        store._fv_ts_line_voiced = bool(value)

    def fv_type_sound_on():
        """总开关：作品未启用，或 persistent 关闭 → 一律不响。"""
        if not bool(getattr(store, "WORK_TYPE_SOUND_ENABLED", False)):
            return False
        return bool(getattr(persistent, "fv_type_sound_enabled", False))

    def _fv_ts_work_file():
        path = getattr(store, "WORK_TYPE_SOUND", None)
        if isinstance(path, str) and path and renpy.loadable(path):
            return path
        return FV_TYPE_DEFAULT_FILE

    def _fv_ts_volume():
        v = getattr(store, "WORK_TYPE_SOUND_VOLUME", None)
        try:
            v = float(v)
        except Exception:
            v = FV_TYPE_VOLUME_DEFAULT
        return max(FV_TYPE_VOLUME_MIN, min(FV_TYPE_VOLUME_MAX, v))

    def _fv_ts_voice_state():
        """返回 voice 通道占用快照：暂停 / 在播 / 排队 / 循环 / 解码名。"""
        snap = {"pause": False, "playing": False, "queue": 0, "loop": 0, "name": None, "err": None}
        try:
            snap["pause"] = bool(_fv_ts_music.get_pause(channel="voice"))
        except Exception as e:
            snap["err"] = repr(e)
        try:
            c = _fv_ts_audio.get_channel("voice")
            snap["playing"] = bool(getattr(c, "playing", False))
            snap["queue"] = len(getattr(c, "queue", []) or [])
            snap["loop"] = len(getattr(c, "loop", []) or [])
        except Exception as e:
            snap["err"] = repr(e)
        try:
            snap["name"] = _fv_ts_music.get_playing(channel="voice")
        except Exception:
            pass
        return snap

    def _fv_ts_voice_busy():
        """voice 通道在播、排队中、被暂停挂起都视为占用；语音期间绝对不打 tick。

        直接读通道队列 / 循环 / 暂停标志：解码名（get_playing）在无音频设备的
        空声卡环境会恒为 None，仅靠它会漏判；队列在 enqueue 后即非空，多条口径合并。
        """
        s = _fv_ts_voice_state()
        return bool(s["pause"] or s["playing"] or s["queue"] or s["loop"] or s["name"])

    def _fv_ts_sounding(ch):
        if ch in _FV_TYPE_SKIP:
            return False
        if ch.isspace():
            return False
        return True

    def _fv_ts_strip_tags(s):
        """剥掉 {...} 文本标签，按可见字符计数。"""
        return _fv_ts_re.sub(r"\{[^}]*\}", "", s or "")

    def _fv_ts_play_tick(char, pos):
        try:
            _fv_ts_sound.play(
                _fv_ts_work_file(),
                channel=FV_TYPE_CHANNEL,
                relative_volume=_fv_ts_volume(),
                tight=True,
            )
            _fv_ts_log("tick", "pos=%d char=%r" % (pos, char))
        except Exception as e:
            _fv_ts_log("tick_error", repr(e))

    def _fv_ts_gate_open():
        if not fv_type_sound_on():
            return False
        _vs = _fv_ts_voice_state()
        if store._fv_ts_line_voiced or _vs["pause"] or _vs["playing"] or _vs["queue"] or _vs["loop"] or _vs["name"]:
            _fv_ts_log("suppressed", "voice busy %r" % (_vs,))
            return False
        if renpy.config.skipping:
            return False
        return True

    def fv_ts_begin(what, who=None):
        text = _fv_ts_strip_tags(what)
        cps = preferences.text_cps or 0
        if not text or cps <= 0:
            store._fv_ts_active = False
            store._fv_ts_text = ""
            store._fv_ts_done = True
            _fv_ts_log("begin_skip", "len=%d cps=%d" % (len(text), cps))
            return
        store._fv_ts_active = True
        store._fv_ts_text = text
        store._fv_ts_index = 0
        store._fv_ts_cps = cps
        store._fv_ts_start = _fv_ts_time.monotonic()
        store._fv_ts_done = False
        store._fv_ts_last_tick = 0.0
        _fv_ts_log("begin", "cps=%d len=%d who=%r" % (cps, len(text), who))

    def fv_ts_finish(completed=False):
        store._fv_ts_active = False
        store._fv_ts_done = True
        try:
            _fv_ts_sound.stop(channel=FV_TYPE_CHANNEL, fadeout=0.02)
        except Exception:
            pass
        _fv_ts_log("finish", "completed=%s" % completed)

    def fv_type_off(reason="finish"):
        """对外兼容：停掉当前行 tick 并复位状态（旧名 fv_type_off / vn3_type_off）。"""
        store._fv_ts_active = False
        store._fv_ts_done = True
        try:
            _fv_ts_sound.stop(channel=FV_TYPE_CHANNEL, fadeout=0.02)
        except Exception:
            pass
        _fv_ts_log("off", str(reason))

    def fv_ts_periodic():
        if not store._fv_ts_active or store._fv_ts_done:
            return
        if not _fv_ts_gate_open():
            return

        # 滑杆改值后这里实时重读 cps：当前行立即按新节奏走，不要求重启。
        cps = preferences.text_cps or 0
        if cps <= 0:
            return
        store._fv_ts_cps = cps

        text = store._fv_ts_text
        elapsed = _fv_ts_time.monotonic() - store._fv_ts_start
        revealed = int(elapsed * cps)
        if revealed <= store._fv_ts_index:
            return

        now = _fv_ts_time.monotonic()
        played = 0
        i = store._fv_ts_index
        while i < revealed and i < len(text) and played < FV_TYPE_TICK_CAP_PER_FRAME:
            ch = text[i]
            if _fv_ts_sounding(ch):
                if now - store._fv_ts_last_tick >= FV_TYPE_MIN_INTERVAL:
                    _fv_ts_play_tick(ch, i)
                    store._fv_ts_last_tick = now
                    played += 1
            i += 1
        store._fv_ts_index = i

        if store._fv_ts_index >= len(text):
            store._fv_ts_done = True

    def fv_type_sound_cb(event, interact=True, **kwargs):
        try:
            if event == "begin":
                if not interact:
                    store._fv_ts_active = False
                    store._fv_ts_done = True
                    return
                fv_ts_mark_line_voiced(bool(kwargs.get("voice")))
                fv_ts_begin(kwargs.get("what"), kwargs.get("who"))
            elif event == "slow_done":
                fv_ts_finish(completed=True)
            elif event == "end":
                fv_ts_finish(completed=False)
                store._fv_ts_line_voiced = False
            # show / show_done：节奏由 periodic 驱动，这里不发声、不重置。
        except Exception as e:
            store._fv_ts_active = False
            store._fv_ts_done = True
            _fv_ts_log("cb_error", repr(e))

    # 专用通道挂 sfx 混音器：音量随设置页「音效 / 环境音」滑杆，不另立混音器。
    try:
        if not _fv_ts_music.channel_defined(FV_TYPE_CHANNEL):
            _fv_ts_music.register_channel(
                FV_TYPE_CHANNEL, FV_TYPE_MIXER, False, tight=True,
            )
    except Exception:
        pass

    if fv_type_sound_cb not in config.all_character_callbacks:
        config.all_character_callbacks.append(fv_type_sound_cb)

    if fv_ts_periodic not in config.periodic_callbacks:
        config.periodic_callbacks.append(fv_ts_periodic)

    if fv_type_off not in config.fast_skipping_callbacks:
        config.fast_skipping_callbacks.append(fv_type_off)
