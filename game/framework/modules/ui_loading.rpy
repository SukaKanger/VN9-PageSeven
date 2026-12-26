# ============================================================
#  FluffVN 引擎 · 启动序列与加载屏（真读条版 · VN8/9/10 去动画变体）
#  ------------------------------------------------------------
#  与 fv 版一致的真任务计数读条；本部缺 fv_breathe / fv_static_drift，
#  按决策去掉这两处动画（标题呼吸 fv_title_breathe 本部存在，保留）。
# ============================================================

init offset = 1


# ---------- S1：制作方白卡 ----------

screen prod_card():
    add Solid("#FFFFFF")
    add "branding/suka_products.png" xalign 0.5 yalign 0.5


# ---------- S2：FluffVN 引擎白卡 ----------

screen fv_splash():
    add Solid("#FFFFFF")

    vbox:
        xalign 0.5
        yalign 0.5
        spacing 4

        add "branding/fluffvn_logo.png" xalign 0.5 zoom 0.46

        text "深度定制视觉小说引擎":
            size 20
            color "#3A362E"
            kerning 3
            xalign 0.5
            yoffset -74

        text "游戏由 FluffVN 深度定制引擎开发":
            size 15
            color "#8A8478"
            kerning 2
            xalign 0.5
            yoffset -76


# ---------- S3：作品加载屏（真任务进度） ----------

default fv_load_total = 1
default fv_load_done = 0
default fv_load_stage = ""
default fv_load_errors = []
default fv_load_details = []
default fv_load_elapsed_ms = 0.0
default fv_load_slot_count = 0

screen fv_loading():

    $ _prog = (fv_load_done / float(fv_load_total)) if fv_load_total > 0 else 0.0
    $ _pct = "%d%%" % int(_prog * 100.0)

    add Transform(fv_get("bg_loading"), xysize=(FV_VIEW_W, FV_VIEW_H), fit="cover")
    add Solid("#07090ADD")
    if renpy.loadable("images/ui/vignette.png"):
        add Transform("images/ui/vignette.png", xysize=(FV_VIEW_W, FV_VIEW_H), fit="fill") alpha 0.5

    # 顶部本部令牌色细辉光（本部无漂移变换，静态显示，不带动画）。
    add Solid(FV_GOLD_DIM, xysize=(FV_VIEW_W, 2), alpha=0.35)

    vbox:
        xalign 0.5
        yalign 0.5
        spacing 20

        text WORK_TITLE_ZH:
            size 42
            color FV_GOLD_SOFT
            kerning 5
            xalign 0.5
            at fv_title_breathe

        add Transform("images/ui/hairline.png", xysize=(300, 1)) alpha 0.6 xalign 0.5

        fixed:
            xalign 0.5
            xysize (560, 14)
            add Solid(FV_PANEL, xysize=(560, 14), alpha=0.6)
            add Solid(FV_GOLD, xysize=(max(1, int(560 * _prog)), 14))

        hbox:
            xalign 0.5
            spacing 16
            text "[_pct]":
                size 18
                color FV_GOLD
                xalign 0.5
            text "[fv_load_stage]":
                size 16
                color FV_DIM
                xalign 0.5

    text "[config.version]":
        size 14
        color FV_FAINT
        xalign 1.0
        yalign 1.0
        xoffset -58
        yoffset -26


# 旧屏名兼容：VN8/VN9/VN10 启动序列曾引用 vn3_loading，统一别名到本部加载屏。
screen vn3_loading():
    use fv_loading()


# ---------- 真读条预加载任务构建与执行 ----------

init python:

    def _fv_load_file(label, path, out):
        if path and renpy.loadable(path):
            out.append({"label": label, "kind": "file", "target": path})

    def fv_build_preload_tasks():
        tasks = []

        def _img(label, target):
            if target:
                tasks.append({"label": label, "kind": "image", "target": target})

        _img("加载背景", fv_get("bg_loading"))
        _img("主菜单背景·夜", fv_get("bg_menu_night"))
        _img("主菜单背景·昼", fv_get("bg_menu_day"))
        _fv_mask = getattr(store, "WORK_LOGO_MASK", None)
        _fv_src = getattr(store, "WORK_LOGO_SRC", None)
        _fv_load_file("Logo 字形遮罩", _fv_mask, tasks)
        _fv_load_file("Logo 彩色层", _fv_src, tasks)
        for _u in ("images/ui/vignette.png", "images/ui/hairline.png",
                   "images/ui/scrim_left.png", "images/ui/light_warm.png"):
            _fv_load_file("界面素材 " + _u.split("/")[-1], _u, tasks)

        _mm = getattr(config, "main_menu_music", None)
        _fv_load_file("主菜单音乐", _mm, tasks)
        for _s in ("hover.wav", "click.wav", "back.wav"):
            _fv_load_file("界面音效 " + _s, "audio/ui/" + _s, tasks)

        for _fn in (getattr(gui, "text_font", None), getattr(gui, "name_text_font", None)):
            if _fn:
                _fv_load_file("字体 " + _fn.split("/")[-1], _fn, tasks)

        tasks.append({"label": "存档槽扫描", "kind": "slots"})
        tasks.append({"label": "作品计数登记", "kind": "registry"})

        return tasks


label fv_preload_run:

    python:
        import time as _time
        import os as _os
        import json as _json

        fv_load_tasks = fv_build_preload_tasks()
        fv_load_total = len(fv_load_tasks)
        fv_load_done = 0
        fv_load_stage = "准备资源"
        fv_load_errors = []
        fv_load_details = []
        fv_load_slot_count = 0
        _t0 = _time.monotonic()

        _qa = _os.environ.get("FV_LOAD_QA", "") == "1"
        _qa_dir = _os.environ.get("CLONE_QA_DIR", "qa_capture")
        if _qa:
            try:
                _os.makedirs(_qa_dir, exist_ok=True)
            except Exception:
                pass

    show screen fv_loading
    $ renpy.pause(0.15, hard=True)

    if _qa:
        $ renpy.exports.screenshot(_os.path.join(_qa_dir, "load_01_start.png"))

    python:
        _mid = max(1, fv_load_total // 2)
        _shot_mid = True

        for _i, _t in enumerate(fv_load_tasks):
            fv_load_stage = _t["label"]
            _ts = _time.monotonic()
            _ok = True
            try:
                if _t["kind"] == "image":
                    renpy.start_predict(_t["target"])
                elif _t["kind"] == "file":
                    if not renpy.loadable(_t["target"]):
                        raise Exception("not loadable: " + str(_t["target"]))
                    renpy.start_predict(_t["target"])
                elif _t["kind"] == "slots":
                    fv_load_slot_count = len(renpy.list_slots())
                elif _t["kind"] == "registry":
                    store.fv_registry = {
                        "chapters": fv_get("chapter_total"),
                        "cg": fv_get("cg_total"),
                        "endings": fv_get("ending_total"),
                    }
            except Exception as _e:
                _ok = False
                fv_load_errors.append({"task": _t["label"], "error": repr(_e)})

            fv_load_done = _i + 1
            fv_load_details.append({
                "label": _t["label"],
                "ok": _ok,
                "ms": round((_time.monotonic() - _ts) * 1000.0, 1),
            })
            renpy.restart_interaction()
            renpy.pause(0.03)

            if _qa and _shot_mid and fv_load_done >= _mid:
                renpy.exports.screenshot(_os.path.join(_qa_dir, "load_02_mid.png"))
                _shot_mid = False

        fv_load_elapsed_ms = round((_time.monotonic() - _t0) * 1000.0, 1)

        if _qa:
            renpy.exports.screenshot(_os.path.join(_qa_dir, "load_03_end.png"))
            _metrics = {
                "view": [FV_VIEW_W, FV_VIEW_H],
                "tier": fw_canvas_tier(),
                "total": fv_load_total,
                "done": fv_load_done,
                "elapsed_ms": fv_load_elapsed_ms,
                "slot_count": fv_load_slot_count,
                "errors": fv_load_errors,
                "details": fv_load_details,
            }
            with open(_os.path.join(_qa_dir, "load_metrics.json"), "w", encoding="utf-8") as _f:
                _json.dump(_metrics, _f, ensure_ascii=False, indent=2)

        # 模块别名不进存档根：预加载结束后从 store 清除，避免开发者模式 pickle 模块对象。
        del _time, _os, _json

    hide screen fv_loading
    return
