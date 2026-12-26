# ============================================================================
#  本机 Breeze TTS 接入配置
#  ----------------------------------------------------------------------------
#  · 默认关闭；仅在设置内手动开启（persistent.fv_tts_on）。
#  · 推理仅走本机回环 127.0.0.1:7861，禁止任何云端 TTS；服务由外部常驻进程提供。
#  · 服务不可用 / 超时 / 合成失败：一律静默回退「只显示文字」，不弹窗、不刷屏重试。
#  · 模型在服务端一次性加载并常驻；游戏侧逐句调用，不在客户端起进程、不重复加载模型。
#  · 快进 / 跳过 / 切句 / 关闭开关时立即停掉当前语音。
#
#  服务端：L:\AI\FurryVN\_tools\tts_local_server\（audiocpp_server + GGUF q8_0）
#  启动：python L:\AI\FurryVN\_tools\tts_local_server\server_launcher.py
# ============================================================================

init offset = 10

init python:

    import os as _tts_os
    import re as _tts_re
    import json as _tts_json
    import time as _tts_time
    import threading as _tts_threading
    import urllib.request as _tts_urlopen
    import urllib.error as _tts_urlerr

    # ---- 本机回环服务参数（不写死外网地址） ----
    TTS_HOST = "127.0.0.1"
    TTS_PORT = 7861
    TTS_MODEL = "breeze"
    TTS_TIMEOUT = 12.0          # 单句请求超时（秒），超时即静默回退
    TTS_HEALTH_TIMEOUT = 2.0
    TTS_HEALTH_CACHE_S = 5.0
    TTS_CHANNEL = "voice"
    TTS_KEEP_FILES = 12

    TTS_INSTRUCT_DEFAULT = "一位沉稳的年轻男性，中文朗读，语气放松自然，像当场说话，不抬嗓。"

    # 运行期状态（不入库、不进存档）
    store._tts_enabled = False
    store._tts_token = 0
    store._tts_cache_dir = _tts_os.path.join(renpy.config.gamedir, "cache", "tts")
    store._tts_health_ok = None
    store._tts_health_at = 0.0

    # ---- 开关 / 探测 ----

    def tts_on():
        """设置页开关：默认关，只有手动打开才生效。"""
        return bool(getattr(persistent, "fv_tts_on", False))

    def tts_toggle():
        """设置页开关动作：当场生效；关掉立即停掉当前语音。"""
        persistent.fv_tts_on = not bool(getattr(persistent, "fv_tts_on", False))
        if not persistent.fv_tts_on:
            tts_stop()
        renpy.restart_interaction()

    def tts_available():
        """探测本机服务是否在线（结果短缓存，避免设置页每帧发请求）。"""
        if not tts_on():
            return False
        now = _tts_time.monotonic()
        if store._tts_health_ok is not None and (now - store._tts_health_at) < TTS_HEALTH_CACHE_S:
            return store._tts_health_ok
        ok = False
        try:
            req = _tts_urlopen.Request("http://%s:%d/health" % (TTS_HOST, TTS_PORT), method="GET")
            with _tts_urlopen.urlopen(req, timeout=TTS_HEALTH_TIMEOUT) as r:
                ok = (r.status == 200)
        except Exception:
            ok = False
        store._tts_health_ok = ok
        store._tts_health_at = now
        return ok

    # ---- 文本清洗 ----

    def _tts_strip_tags(s):
        if s is None:
            return ""
        s = _tts_re.sub(r"\{[^}]*\}", "", str(s))
        s = s.replace('\\"', '"').replace("\\'", "'")
        return _tts_re.sub(r"\s+", " ", s).strip()

    def _tts_instruct_for(who):
        return TTS_INSTRUCT_DEFAULT

    # ---- 落盘缓存 ----

    def _tts_ensure_cache_dir():
        try:
            _tts_os.makedirs(store._tts_cache_dir, exist_ok=True)
        except Exception:
            pass

    def _tts_rotate_cache():
        try:
            files = [_tts_os.path.join(store._tts_cache_dir, f)
                     for f in _tts_os.listdir(store._tts_cache_dir)
                     if f.startswith("tts_") and f.endswith(".wav")]
            files.sort(key=_tts_os.path.getmtime, reverse=True)
            for old in files[TTS_KEEP_FILES:]:
                try:
                    _tts_os.remove(old)
                except Exception:
                    pass
        except Exception:
            pass

    # ---- 播放（主线程） ----

    def _tts_play_main(token, rel_name):
        try:
            if not tts_on():
                return
            if token != store._tts_token:
                return
            if not renpy.loadable(rel_name):
                return
            renpy.sound.play(rel_name, channel=TTS_CHANNEL, tight=True)
        except Exception:
            pass

    # ---- 合成（后台线程，不阻塞主线程） ----

    def _tts_worker(token, who, text):
        body = None
        try:
            payload = {
                "model": TTS_MODEL,
                "input": text,
                "response_format": "wav",
                "options": {
                    "instruct": _tts_instruct_for(who),
                    "seed": abs(hash(text)) % (2 ** 31),
                },
            }
            data = _tts_json.dumps(payload).encode("utf-8")
            req = _tts_urlopen.Request(
                "http://%s:%d/v1/audio/speech" % (TTS_HOST, TTS_PORT),
                data=data,
                headers={"Content-Type": "application/json"},
                method="POST",
            )
            with _tts_urlopen.urlopen(req, timeout=TTS_TIMEOUT) as r:
                body = r.read()
            if not body or body[:4] != b"RIFF":
                body = None
        except Exception:
            body = None

        if body is None:
            return  # 静默回退：只显示文字
        try:
            _tts_ensure_cache_dir()
            idx = token
            rel_name = "cache/tts/tts_%04d.wav" % idx
            abs_name = _tts_os.path.join(store._tts_cache_dir, "tts_%04d.wav" % idx)
            with open(abs_name, "wb") as f:
                f.write(body)
            _tts_rotate_cache()
            if token != store._tts_token:
                return
            renpy.invoke_in_main_thread(_tts_play_main, token, rel_name)
        except Exception:
            pass

    def tts_speak(who, text):
        """对外入口：发起一句合成。后台线程请求，主线程播放；任何失败静默回退。"""
        if not tts_on():
            return False
        clean = _tts_strip_tags(text)
        if not clean:
            return False
        if not tts_available():
            return False
        tts_stop()
        store._tts_token += 1
        token = store._tts_token
        try:
            t = _tts_threading.Thread(target=_tts_worker, args=(token, who, clean), daemon=True)
            t.start()
        except Exception:
            return False
        return True

    def tts_stop():
        """停掉当前语音（切句 / 跳过 / 关闭开关时调用）。"""
        try:
            renpy.sound.stop(channel=TTS_CHANNEL, fadeout=0.02)
        except Exception:
            pass

    def tts_shutdown():
        """退出时清理；模型由服务端进程持有，客户端不负责释放。"""
        tts_stop()

    # ---- 对白回调挂载 ----

    def tts_char_cb(event, interact=True, **kwargs):
        try:
            if event == "begin":
                if not interact:
                    return
                if not tts_on():
                    return
                if renpy.config.skipping:
                    return
                who = kwargs.get("who")
                what = kwargs.get("what")
                tts_speak(who, what)
            elif event in ("end", "slow_done"):
                # 不在此打断当前语音；下一句 begin 会先停旧的。
                pass
        except Exception:
            pass

    if tts_char_cb not in config.all_character_callbacks:
        config.all_character_callbacks.append(tts_char_cb)

    def _tts_stop_hook():
        try:
            tts_stop()
        except Exception:
            pass

    if _tts_stop_hook not in config.fast_skipping_callbacks:
        config.fast_skipping_callbacks.append(_tts_stop_hook)
    if _tts_stop_hook not in config.nointeract_callbacks:
        config.nointeract_callbacks.append(_tts_stop_hook)

    def tts_on_quit():
        tts_shutdown()

    config.quit_callbacks.append(tts_on_quit)
