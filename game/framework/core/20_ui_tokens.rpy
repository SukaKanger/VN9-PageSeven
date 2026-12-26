# ============================================================
#  主题令牌层（唯一主题入口）。母版默认 FV_*；本地兼容别名 VN3_* 双挂。
#  WORK_PALETTE 用 FV_* 键覆盖；界面模块旧引用 VN3_* 自动取同值。
# ============================================================

init -100 python:

    FV_PALETTE_DEFAULT = {
        "FV_GOLD":      "#C49654",
        "FV_GOLD_SOFT": "#E0B876",
        "FV_GOLD_DIM":  "#8C6A3C",
        "FV_INK":       "#F4ECDC",
        "FV_DIM":       "#D0C0A6",
        "FV_FAINT":     "#9C8A70",
        "FV_PANEL":     "#1A1610",
        "FV_PANEL_HI":  "#282218",
        "FV_PAPER":     "#F4ECDC",
        "FV_PAPER_HI":  "#FCF6EA",
        "FV_PAPER_INK": "#2C241A",
    }
    _ALIAS = {k: "VN3_" + k[3:] for k in FV_PALETTE_DEFAULT}

    for _k, _v in FV_PALETTE_DEFAULT.items():
        globals()[_k] = _v
        globals()[_ALIAS[_k]] = _v


init python:

    import store as _store
    _wp = getattr(_store, "WORK_PALETTE", None)
    if isinstance(_wp, dict):
        for _k in FV_PALETTE_DEFAULT:
            if _k in _wp and isinstance(_wp[_k], str):
                setattr(_store, _k, _wp[_k])
                setattr(_store, _ALIAS[_k], _wp[_k])
