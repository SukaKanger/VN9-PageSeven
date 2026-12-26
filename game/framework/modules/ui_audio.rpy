# 本部 BGM 槽（第三方 CC0 1.0 素材，素材自身许可；项目本体为 MIT，台账见 qa 音乐授权台账 csv）
# 2026-12-11 BGM 重做：槽位按 主菜单/日常/悬疑调查/紧张/情感/结局/对峙 重排；
# music 通道统一 relative_volume=0.55（0.5~0.6），fade 分档（常规 1.5 / 冲击 0.6 / 收束 2.0）；voice 通道不动。
init offset = 1

default vn3_bgm_key = None
default vn3_last_bgm_error = None

define audio.bgm_title = "audio/bgm/bgm_title.mp3"
define audio.bgm_day = "audio/bgm/bgm_day.mp3"
define audio.bgm_suspense = "audio/bgm/bgm_suspense.mp3"
define audio.bgm_tension = "audio/bgm/bgm_tension.ogg"
define audio.bgm_emotional = "audio/bgm/bgm_emotional.mp3"
define audio.bgm_ending = "audio/bgm/bgm_ending.mp3"
define audio.bgm_confrontation = "audio/bgm/bgm_confrontation.ogg"

init python:
    VN3_BGM = {
        # —— 新槽位（本部切片，CC0 1.0 免署名可商用）——
        "title": "audio/bgm/bgm_title.mp3",              # 主菜单 · mythica
        "day": "audio/bgm/bgm_day.mp3",                  # 日常/间隙 · song18_0
        "suspense": "audio/bgm/bgm_suspense.mp3",        # 悬疑/调查 · Forest_Ambience
        "tension": "audio/bgm/bgm_tension.ogg",         # 紧张/戒备 · fight
        "emotional": "audio/bgm/bgm_emotional.mp3",     # 情感/沉重 · Underwater
        "ending": "audio/bgm/bgm_ending.mp3",            # 结局收束 · song21_0
        "confrontation": "audio/bgm/bgm_confrontation.ogg",  # 对峙/高潮 · prepare_your_swords
        # —— 旧槽别名（兼容历史调用，指向最近新槽）——
        "investigate": "audio/bgm/bgm_suspense.mp3",
    }

    # fade 分档：常规 1.5 / 冲击 0.6（fadeout 0.8）/ 收束 2.0；music 通道 volume 0.55。
    # 注意：Ren'Py 8.5 music.play 音量参数为 relative_volume，写 volume= 会抛 TypeError 被吞，导致整部静音。
    def vn3_bgm(key, fade=1.5, fadeout=None, volume=0.55):
        path = VN3_BGM.get(key, key)
        if not path or not renpy.loadable(path):
            store.vn3_last_bgm_error = "not loadable: %s" % path
            return False
        store.vn3_bgm_key = key
        store.vn3_last_bgm_error = None
        cur = renpy.audio.music.get_playing(channel="music")
        if cur and str(cur).endswith(os.path.basename(path)):
            return True
        fo = fadeout if fadeout is not None else fade
        renpy.audio.music.play(path, channel="music", loop=True,
                               fadein=fade, fadeout=fo, relative_volume=volume)
        return True

    def vn3_bgm_resume():
        key = getattr(store, "vn3_bgm_key", None)
        return vn3_bgm(key, 0.0) if key else False

    def vn3_bgm_stop(fade=1.5):
        try:
            if renpy.audio.music.get_playing(channel="music"):
                renpy.audio.music.stop(channel="music", fadeout=fade)
            return True
        except Exception:
            return False


label after_load:
    $ vn3_bgm_resume()
    return
