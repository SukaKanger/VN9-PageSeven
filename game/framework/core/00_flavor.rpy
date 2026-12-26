# ============================================================================
#  FluffVN shared UI · 作品配置桥（单一主题入口）
#  ----------------------------------------------------------------------------
#  七部共用同一套界面实现；每部只在自己的
#      game/framework/work/00_work_config.rpy
#  里覆盖下列 WORK_* 项。本文件在运行时惰性读取 store 上的 WORK_* 定义，
#  缺省回退 VN3《光蚀之处》口径。
#
#  允许各部覆盖的项（差异只允许配色 / 背景 / 作品标识 / 计数）：
#    WORK_CHAPTER_TOTAL   章节总数（int，默认 28）
#    WORK_CG_TOTAL        CG 总数（int，默认 24）
#    WORK_ENDING_TOTAL    结局总数（int，默认 7）
#    WORK_DEFAULT_PLAYER  主角默认名（str，默认 林默）
#    WORK_NAME_PREFIX     姓氏锁；空串 "" 表示自由命名（str，默认 林）
#    WORK_PROTAG_TAG      主角立绘 tag（str，默认 linmo）
#    WORK_NAME_TO_TAG     显示名 → 立绘 tag 映射（dict，默认 {}）
#    WORK_BUST_CROP      tag → 头肩裁切框 (x, y, w, h)（dict，默认 {}）
#    WORK_BG_DAY          白天底图（str）
#    WORK_BG_NIGHT        夜晚底图（str）
#    WORK_BG_MENU_DAY     主菜单白天底图（str）
#    WORK_BG_MENU_NIGHT   主菜单夜晚底图（str）
#    WORK_BG_LOADING      加载屏底图（str）
#    WORK_TYPE_SOUND_ENABLED  逐字打字音总开关（bool，默认 False；仅留位，不实现播放）
#
#  冻结边界：版式 / 点位 / 字号 / 字距 / 圆角 / 间距 / 按钮形态 / 动效参数
#  一律不在本层，不随作品配置改动。
# ============================================================================

init -100 python:

    _FV_DEFAULTS = {
        "chapter_total":  ("int", 28),
        "cg_total":      ("int", 24),
        "ending_total":  ("int", 7),
        "default_player": ("str", "林默"),
        "name_prefix":    ("str", "林"),
        "protag_tag":     ("str", "linmo"),
        "name_to_tag":    ("dict", {}),
        "bust_crop":      ("dict", {}),
        "bg_day":         ("str", "images/bg/day_classroom.png"),
        "bg_night":       ("str", "images/bg/night_classroom.png"),
        "bg_menu_day":    ("str", "images/bg/day_classroom_096.png"),
        "bg_menu_night":  ("str", "images/bg/night_classroom_096.png"),
        "bg_loading":     ("str", "images/bg/night_classroom_096.png"),
        "type_sound_enabled": ("bool", False),
    }

    _FV_WORK_KEY = {
        "chapter_total":  "WORK_CHAPTER_TOTAL",
        "cg_total":       "WORK_CG_TOTAL",
        "ending_total":   "WORK_ENDING_TOTAL",
        "default_player": "WORK_DEFAULT_PLAYER",
        "name_prefix":    "WORK_NAME_PREFIX",
        "protag_tag":     "WORK_PROTAG_TAG",
        "name_to_tag":    "WORK_NAME_TO_TAG",
        "bust_crop":      "WORK_BUST_CROP",
        "bg_day":         "WORK_BG_DAY",
        "bg_night":       "WORK_BG_NIGHT",
        "bg_menu_day":    "WORK_BG_MENU_DAY",
        "bg_menu_night":  "WORK_BG_MENU_NIGHT",
        "bg_loading":     "WORK_BG_LOADING",
        "type_sound_enabled": "WORK_TYPE_SOUND_ENABLED",
    }

    def fv_get(key):
        """惰性读取作品配置；缺省 / 类型不符时回退母版默认值。"""
        if key not in _FV_DEFAULTS:
            return None
        kind, default = _FV_DEFAULTS[key]
        work_name = _FV_WORK_KEY[key]
        v = getattr(store, work_name, None)
        try:
            if kind == "int":
                return int(v) if v is not None else default
            if kind == "str":
                return v if isinstance(v, str) and v else default
            if kind == "dict":
                return v if isinstance(v, dict) else default
            if kind == "bool":
                return bool(v) if v is not None else default
        except Exception:
            return default
        return default
