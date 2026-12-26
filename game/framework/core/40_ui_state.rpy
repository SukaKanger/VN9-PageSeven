# ============================================================================
#  核心状态层（VN4 样板机制；本地 vn3_* 函数/变量名作兼容别名保留）。
#  持久化键带本部前缀 vn9_，各部互不串档。
# ============================================================================

define vn3_linmo = Character("[vn3_player]", what_color="#dde7ee")

init -6 python:

    FV_TEXT_SCALES = [("小", 26), ("标准", 30), ("大", 34)]

init python:

    import datetime
    import re

    # ---- 作品计数（work 配置 init -50 赋值；缺省回退母版口径）----
    FV_CHAPTER_TOTAL = fv_get("chapter_total")
    FV_CG_TOTAL      = fv_get("cg_total")
    FV_ENDING_TOTAL  = fv_get("ending_total")
    FV_CG_IDS        = ["cg%02d" % i for i in range(1, FV_CG_TOTAL + 1)]
    # 本地兼容别名（旧模块 / 剧本引用）
    VN3_CHAPTER_TOTAL = FV_CHAPTER_TOTAL
    VN3_CG_TOTAL      = FV_CG_TOTAL
    VN3_ENDING_TOTAL  = FV_ENDING_TOTAL
    VN3_CG_IDS        = FV_CG_IDS
    VN3_TEXT_SCALES   = FV_TEXT_SCALES

# ---------- 跨章状态（default，存档兼容） ----------

default vn3_chapter_id    = "ch01"
default vn3_chapter_no    = 0
default vn3_chapter_title = ""
default vn3_player        = fv_get("default_player")
default vn3_name_input    = ""
default vn3_notice_shown  = False

# ---------- 界面偏好（落 persistent；键名带本部前缀） ----------

default persistent.vn9_ambience   = "auto"
default persistent.vn9_chapters   = set()
default persistent.vn9_cg          = set()
default persistent.vn9_endings     = set()
default persistent.vn9_text_scale = 1
default persistent.notice_ack     = False
default persistent.notice_hide    = False
default persistent.notice_menu_closed = False
default persistent.vn9_pending_given = ""
default persistent.vn9_last_given = ""
default persistent.reduce_motion  = False
default persistent.fv_type_sound_enabled = False


init python:

    # ---------- 主角命名 ----------

    def fv_valid_player_name(name):
        """留空合法（走默认名）；非空须 1–4 字且仅中文/英文/数字/下划线。"""
        name = (name or "").strip()
        if not name:
            return True
        if len(name) > 4:
            return False
        return bool(re.match(r"^[0-9A-Za-z_\u4e00-\u9fff]+$", name))

    def fv_stage_player_name(given):
        given = (given or "").strip()
        if not fv_valid_player_name(given):
            return False
        persistent.vn9_pending_given = given
        return True

    def _fv_player_surname(player):
        if not player:
            return ""
        if all(ord(c) < 128 for c in player):
            return player
        return player[0]

    def fv_build_name_pairs():
        """默认称呼 → 玩家称呼 替换对（长串优先）。四类：全名 / 姓+大人 / 小+姓 / 职称。"""
        default = fv_get("default_player")
        player = store.vn3_player
        surname_def = getattr(store, "WORK_PLAYER_SURNAME", "") or ""
        aliases = getattr(store, "WORK_PLAYER_ALIASES", {}) or {}
        pairs = []
        if default and player and default != player:
            pairs.append((default, player))
        ps = _fv_player_surname(player)
        if surname_def and ps and surname_def != ps:
            for _form in aliases.get("honorific", []):
                pairs.append((_form, ps + "大人"))
            for _form in aliases.get("diminutive", []):
                pairs.append((_form, "小" + ps))
        # 职称别名：默认职称 → 玩家职称占位（沿用配置职称词表，留待剧情线定稿）
        for _form in aliases.get("title", []):
            pairs.append((_form, _form))
        pairs.sort(key=lambda p: len(p[0]), reverse=True)
        return pairs

    def fv_text_filter(text):
        """统一文本替换层：对白 / 旁白 / 选项 / 回想 / 存档卡 / CG 字幕 / UI 走过这里。"""
        if not text:
            return text
        pairs = getattr(store, "_fv_name_pairs", None) or []
        for old, new in pairs:
            if old and old in text:
                text = text.replace(old, new)
        return text

    def fv_apply_player_name():
        pending = getattr(persistent, "vn9_pending_given", None)
        default = fv_get("default_player")
        if pending and fv_valid_player_name(pending):
            store.vn3_player = pending
            persistent.vn9_last_given = pending
        else:
            store.vn3_player = default
            persistent.vn9_last_given = ""
        persistent.vn9_pending_given = None
        store._fv_name_pairs = fv_build_name_pairs()
        config.say_menu_text_filter = fv_text_filter

    # 本地兼容别名
    def vn3_stage_player_name(given):
        return fv_stage_player_name(given)
    def vn3_apply_player_name():
        fv_apply_player_name()
    def vn3_text_filter(text):
        return fv_text_filter(text)

    # ---------- 进度统计 ----------

    def fv_progress():
        valid_ch = {"ch%02d" % i for i in range(1, FV_CHAPTER_TOTAL + 1)}
        ch = len((persistent.vn9_chapters or set()) & valid_ch)
        cg = len((persistent.vn9_cg or set()) & set(FV_CG_IDS))
        end = len(persistent.vn9_endings or set())
        return (min(ch, FV_CHAPTER_TOTAL),
                min(cg, FV_CG_TOTAL),
                min(end, FV_ENDING_TOTAL))

    def fv_unlock_chapter(ch_id):
        bag = getattr(persistent, "vn9_chapters", None)
        if not isinstance(bag, set):
            bag = set()
        bag.add(ch_id)
        persistent.vn9_chapters = bag
        store.vn3_chapter_id = ch_id
        digits = re.sub(r"\D", "", str(ch_id))
        store.vn3_chapter_no = int(digits) if digits else 0
        store.vn3_chapter_title = ""

    def fv_unlock_ending(end_id):
        bag = getattr(persistent, "vn9_endings", None)
        if not isinstance(bag, set):
            bag = set()
        bag.add(end_id)
        persistent.vn9_endings = bag

    def fv_unlock_cg(cid):
        bag = getattr(persistent, "vn9_cg", None)
        if not isinstance(bag, set):
            bag = set()
        bag.add(cid)
        persistent.vn9_cg = bag

    def vn3_unlock_chapter(ch_id):
        fv_unlock_chapter(ch_id)
    def vn3_progress():
        return fv_progress()
    def vn3_unlock_ending(end_id):
        fv_unlock_ending(end_id)

    # ---------- 主菜单氛围 ----------

    def _fv_ambience_mode():
        mode = getattr(persistent, "vn9_ambience", "auto")
        if mode not in ("auto", "day", "night"):
            mode = "auto"
        return mode

    def fv_is_day():
        mode = _fv_ambience_mode()
        if mode == "day":
            return True
        if mode == "night":
            return False
        return 6 <= datetime.datetime.now().hour < 18

    def fv_day_bg_ok():
        return renpy.loadable(fv_get("bg_day"))

    def fv_cycle_ambience():
        cur = _fv_ambience_mode()
        persistent.vn9_ambience = {"auto": "day", "day": "night", "night": "auto"}[cur]
        renpy.restart_interaction()

    def fv_ambience_label():
        return {"auto": "跟随时间", "day": "白天", "night": "夜晚"}[_fv_ambience_mode()]

    def vn3_is_day():
        return fv_is_day()
    def vn3_day_bg_ok():
        return fv_day_bg_ok()
    def vn3_cycle_ambience():
        fv_cycle_ambience()
    def vn3_ambience_label():
        return fv_ambience_label()

    # ---------- 字号 ----------

    def fv_dialogue_size():
        idx = getattr(persistent, "vn9_text_scale", None)
        if not isinstance(idx, int):
            idx = 1
        if idx < 0 or idx >= len(FV_TEXT_SCALES):
            idx = 1
        return FV_TEXT_SCALES[idx][1]

    def fv_name_size():
        return fv_dialogue_size()

    def fv_set_text_scale(index):
        persistent.vn9_text_scale = max(0, min(len(FV_TEXT_SCALES) - 1, int(index)))
        renpy.restart_interaction()

    def vn3_dialogue_size():
        return fv_dialogue_size()
    def vn3_name_size():
        return fv_name_size()
    def vn3_set_text_scale(index):
        fv_set_text_scale(index)

    # ---------- 减少动画 ----------

    def fv_toggle_reduce_motion():
        persistent.reduce_motion = not bool(persistent.reduce_motion)

    def fv_reduce():
        return bool(persistent.reduce_motion)

    def vn3_toggle_reduce_motion():
        fv_toggle_reduce_motion()
    def vn3_reduce():
        return fv_reduce()

    def fv_toggle_type_sound():
        persistent.fv_type_sound_enabled = not bool(getattr(persistent, "fv_type_sound_enabled", False))
        renpy.restart_interaction()

    # ---------- 错峰工具 ----------

    def fv_stagger(i, step=0.04, cap=0.40):
        return min(cap, max(0, i) * step)

    def vn3_stagger(i, step=0.04, cap=0.40):
        return fv_stagger(i, step, cap)

    # ---------- 存档配置 ----------

    config.autosave_slots = 5
    config.has_autosave = True
    config.autosave_on_choice = True
    config.autosave_on_quit = False

    def fv_save_json(d):
        d["vn9_chapter_no"] = int(getattr(store, "vn3_chapter_no", 0) or 0)
        d["vn9_chapter"] = getattr(store, "vn3_chapter_title", "") or ""
        d["vn9_player"] = getattr(store, "vn3_player", fv_get("default_player")) or fv_get("default_player")
        # 旧键名回填，兼容既有存档卡读取点
        d["vn3_chapter_no"] = d["vn9_chapter_no"]
        d["vn3_chapter"] = d["vn9_chapter"]
        d["vn3_player"] = d["vn9_player"]

    if fv_save_json not in config.save_json_callbacks:
        config.save_json_callbacks.append(fv_save_json)
