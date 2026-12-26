# ============================================================================
#  FluffVN 共享框架 · 文本逐字 / 打字音 / 语音抑制 / 命名输入口径（单一实现）
#  ----------------------------------------------------------------------------
#  真源提升自 VN8 / VN9 / VN10 工程内已验证的周期回调打字音骨架；补入：
#   · 语音占用（在播或挂起）期间绝对抑制 tick，语音结束自动恢复；
#   · 标点 / 空白 / 引号 / 括号不发声；
#   · 单帧补发上限 + 最小间隔防抖，连点不堆叠、不留残响；
#   · 对白样式按 cps 逐字显现，当前行可被单击 / 回车 / 空格一键出完。
#  七部只在 work/00_work_config.rpy 绑定差异（tick 素材列表 / 音量），
#  本文件不写任何作品文案、配色、字号；不改剧情文本、不动 CG 与章节结构。
#
#  作品侧配置键（均可留缺省；缺省回退工程内既有 audio/ui/type_*.wav）：
#   · WORK_TYPE_TICKS        : list[str] 本部 tick 素材路径列表
#   · WORK_TYPE_TICK_VOLUME  : float      tick 相对音量 0.05–1.0，默认 0.22
#   · WORK_TYPE_SOUND_ENABLED: bool       作品级缺省总开关（默认 False）
#  兼容旧键：WORK_TYPE_SOUND(str) / WORK_TYPE_SOUND_VOLUME(float)
# ============================================================================

init offset = 2

default fv_type_active = False
default fv_type_text = ""
default fv_type_index = 0
default fv_type_start = 0.0
default fv_type_cps = 0
default fv_type_done = False
default fv_type_last_tick = 0.0
default fv_type_log = []

init python:

    import re as _fv_ti_re
    import time as _fv_ti_time
    from renpy.audio import music as _fv_ti_music
    from renpy.audio import sound as _fv_ti_sound

    FV_TYPE_CHANNEL = "fv_type"
    FV_TYPE_MIXER = "sfx"
    FV_TYPE_FALLBACK_TICKS = [
        "audio/ui/type_1.wav",
        "audio/ui/type_2.wav",
        "audio/ui/type_3.wav",
    ]
    FV_TYPE_VOLUME_DEFAULT = 0.22
    FV_TYPE_VOLUME_MIN = 0.05
    FV_TYPE_VOLUME_MAX = 1.0
    FV_TYPE_TICK_CAP_PER_FRAME = 2
    FV_TYPE_MIN_INTERVAL = 0.012

    # 不发声字符：空白、标点、引号、括号、省略号 / 破折号。
    _FV_TI_SKIP = set(
        " \t\r\n　，。！？、；：…—–·「」『』“”‘’（）《》〈〉"
        ". ,!?;:\"'()[]{}~-…·"
    )

    def _fv_ti_log(event, detail=""):
        try:
            store.fv_type_log.append({
                "t": round(_fv_ti_time.monotonic(), 3),
                "event": event,
                "detail": str(detail),
            })
            del store.fv_type_log[:-60]
        except Exception:
            pass

    def fv_type_sound_on():
        """总开关：作品未启用，或 persistent 关闭 → 一律不响。"""
        if not bool(getattr(store, "WORK_TYPE_SOUND_ENABLED", False)):
            return False
        return bool(getattr(persistent, "fv_type_sound_enabled", False))

    def _fv_ti_ticks():
        ticks = getattr(store, "WORK_TYPE_TICKS", None)
        if isinstance(ticks, str):
            ticks = [ticks]
        if not isinstance(ticks, (list, tuple)):
            legacy = getattr(store, "WORK_TYPE_SOUND", None)
            ticks = [legacy] if isinstance(legacy, str) and legacy else FV_TYPE_FALLBACK_TICKS
        out = [t for t in ticks if isinstance(t, str) and renpy.loadable(t)]
        return out or [t for t in FV_TYPE_FALLBACK_TICKS if renpy.loadable(t)]

    def _fv_ti_volume():
        v = getattr(store, "WORK_TYPE_TICK_VOLUME", None)
        if v is None:
            v = getattr(store, "WORK_TYPE_SOUND_VOLUME", FV_TYPE_VOLUME_DEFAULT)
        try:
            v = float(v)
        except Exception:
            v = FV_TYPE_VOLUME_DEFAULT
        return max(FV_TYPE_VOLUME_MIN, min(FV_TYPE_VOLUME_MAX, v))

    def fv_voice_busy():
        """voice 通道在播或被暂停挂起都视为占用；语音期间绝对不打 tick。"""
        try:
            if _fv_ti_music.get_playing(channel="voice") is not None:
                return True
            if _fv_ti_music.get_pause(channel="voice"):
                return True
        except Exception:
            return False
        return False

    def _fv_ti_sounding(ch):
        if ch in _FV_TI_SKIP or ch.isspace():
            return False
        return True

    def _fv_ti_strip_tags(s):
        """剥掉 {...} 文本标签，按可见字符计数。"""
        return _fv_ti_re.sub(r"\{[^}]*\}", "", s or "")

    def _fv_ti_play_tick(char, pos):
        ticks = _fv_ti_ticks()
        if not ticks:
            return False
        path = renpy.random.choice(ticks)
        try:
            _fv_ti_sound.play(
                path,
                channel=FV_TYPE_CHANNEL,
                relative_volume=_fv_ti_volume(),
                tight=True,
            )
            _fv_ti_log("tick", "pos=%d char=%r file=%s" % (pos, char, path))
            return True
        except Exception as e:
            _fv_ti_log("tick_error", repr(e))
            return False

    def _fv_ti_gate_open():
        if not fv_type_sound_on():
            return False
        if fv_voice_busy():
            return False
        if renpy.config.skipping:
            return False
        return True

    def fv_type_off(reason="finish"):
        store.fv_type_active = False
        store.fv_type_done = True
        try:
            _fv_ti_sound.stop(channel=FV_TYPE_CHANNEL, fadeout=0.02)
        except Exception:
            pass
        _fv_ti_log("off", reason)

    def _fv_ti_begin(what, who, interact):
        text = _fv_ti_strip_tags(what)
        cps = preferences.text_cps or 0
        if not interact or not text or cps <= 0:
            fv_type_off("begin_skip")
            return
        store.fv_type_active = True
        store.fv_type_text = text
        store.fv_type_index = 0
        store.fv_type_cps = cps
        store.fv_type_start = _fv_ti_time.monotonic()
        store.fv_type_done = False
        store.fv_type_last_tick = 0.0
        _fv_ti_log("begin", "cps=%d len=%d who=%r" % (cps, len(text), who))

    def _fv_ti_periodic():
        if not store.fv_type_active or store.fv_type_done:
            return
        if not _fv_ti_gate_open():
            fv_type_off("gate_closed")
            return
        cps = preferences.text_cps or 0
        if cps <= 0:
            return
        store.fv_type_cps = cps
        text = store.fv_type_text
        elapsed = _fv_ti_time.monotonic() - store.fv_type_start
        revealed = int(elapsed * cps)
        if revealed <= store.fv_type_index:
            return
        now = _fv_ti_time.monotonic()
        played = 0
        i = store.fv_type_index
        while i < revealed and i < len(text) and played < FV_TYPE_TICK_CAP_PER_FRAME:
            ch = text[i]
            if _fv_ti_sounding(ch):
                if now - store.fv_type_last_tick >= FV_TYPE_MIN_INTERVAL:
                    _fv_ti_play_tick(ch, i)
                    store.fv_type_last_tick = now
                    played += 1
            i += 1
        store.fv_type_index = i
        if store.fv_type_index >= len(text):
            store.fv_type_done = True

    def fv_type_sound_cb(event, interact=True, **kwargs):
        try:
            if event == "begin":
                _fv_ti_begin(kwargs.get("what"), kwargs.get("who"), interact)
            elif event == "slow_done":
                fv_type_off("slow_done")
            elif event == "end":
                fv_type_off("end")
            # show / show_done：节奏由 periodic 驱动，这里不发声、不重置。
        except Exception as e:
            fv_type_off("cb_error:" + repr(e))

    # 专用通道挂 sfx 混音器：音量随设置页音效滑杆，不另立混音器。
    try:
        if not _fv_ti_music.channel_defined(FV_TYPE_CHANNEL):
            _fv_ti_music.register_channel(
                FV_TYPE_CHANNEL, FV_TYPE_MIXER, False, tight=True,
            )
    except Exception:
        pass

    if fv_type_sound_cb not in config.all_character_callbacks:
        config.all_character_callbacks.append(fv_type_sound_cb)
    if _fv_ti_periodic not in config.periodic_callbacks:
        config.periodic_callbacks.append(_fv_ti_periodic)
    if fv_type_off not in config.fast_skipping_callbacks:
        config.fast_skipping_callbacks.append(fv_type_off)

    # 逐字样式：文本按 cps 逐字显现；当前行可被单击 / 回车 / 空格一键出完。
    try:
        style.say_dialogue.slow_cps = True
        style.say_dialogue.slow_abortable = True
        style.say_label.slow_abortable = True
    except Exception:
        pass

    # 命名输入口径（校验规则仍由各部 state 层保留；此处只放共享常量）。
    FV_NAME_MAXLEN = 4

    def fv_type_binding():
        return {
            "work": getattr(store, "WORK_ID", ""),
            "ticks": _fv_ti_ticks(),
            "volume": _fv_ti_volume(),
            "master_on": fv_type_sound_on(),
            "voice_busy": fv_voice_busy(),
            "cps": preferences.text_cps or 0,
        }
