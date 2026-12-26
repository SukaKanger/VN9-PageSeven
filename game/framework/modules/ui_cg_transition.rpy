# ============================================================
# FluffVN 共享 UI 层 · CG / 场景转场（VN4–VN10 复用，数据驱动）
#
# 统一口径：CG 出场与场景切换一律 屏幕渐黑 -> 极短黑场保持 -> 渐亮；
#           禁止硬切整图（不允许上一帧背景、下一帧满屏 CG）。
#
# 数据来源：各部 game/framework/work/07_work_cg_effects.rpy 内 FV_CG_EFFECTS 表；
#           档位时长在本模块 FV_CG_FX_TIERS 给默认，逐张可在表内覆盖。
#           Gen2 换素材后按同一张表替换，不改调用点、不把效果硬编码进 show 处。
#
# 可开关附加项（表内布尔 / 秒数；减动效偏好或关闭转场时一律跳过）：
#   aperture 光圈开合 / mask 遮罩 / shake 震屏 / wait 纯享等待。
#   睁眼类效果只走屏幕遮罩 / 光圈开合，不依赖闭眼差分帧。
#
# 边界：本模块只服务正文 / 演示分支的切入；画廊与全屏查看器（fv_cg_viewer）
#       翻页不经过本模块，保持原逻辑。震屏 / 纯享等待复用共享库既有实现，
#       本文件不重复造、不改动它们。
# ============================================================

init offset = 3

default fv_cg_fx_active = False

# 黑场兜底图（Solid 只给颜色；尺寸由层级铺满）。
image fx_black = Solid("#000000")

init python:

    # ---------- 档位默认时长（秒）：普通对白插入 / 章节转折 / 结局 CG ----------
    FV_CG_FX_TIERS = {
        "dialog":  {"fade_out": 0.25, "hold": 0.12, "fade_in": 0.30},
        "turn":    {"fade_out": 0.40, "hold": 0.22, "fade_in": 0.45},
        "ending":  {"fade_out": 0.60, "hold": 0.35, "fade_in": 0.60},
    }

    FV_CG_FX_DEFAULTS = {
        "effect": "fade_black", "tier": "dialog",
        "aperture": False, "mask": False, "shake": False, "wait": 0.0,
    }

    def _fv_cg_fx_row(cid):
        """读逐张效果行；缺表 / 缺字段回退档位默认，保证不抛错中断剧情。"""
        table = getattr(store, "FV_CG_EFFECTS", {}) or {}
        row = dict(FV_CG_FX_DEFAULTS)
        if isinstance(table, dict) and cid in table:
            row.update(table[cid] or {})
        tier = row.get("tier") if row.get("tier") in FV_CG_FX_TIERS else "dialog"
        times = dict(FV_CG_FX_TIERS[tier])
        for k in ("fade_out", "hold", "fade_in"):
            if k in row:
                try:
                    times[k] = float(row[k])
                except Exception:
                    pass
        row["tier"] = tier
        row["times"] = times
        return row

    def _fv_cg_motion_off():
        """减动效偏好开启，或用户关闭转场动画时返回 True。"""
        try:
            if callable(getattr(store, "fv_reduce", None)) and store.fv_reduce():
                return True
        except Exception:
            pass
        try:
            if preferences.transitions is False:
                return True
        except Exception:
            pass
        return False

    def _fv_cg_fit_at(row, motion_off):
        """CG 入画变换：默认铺满；push 档挂慢推缩放（命名 ATL，不与 xysize 同给 zoom）。"""
        if row["effect"] == "push" and not motion_off:
            return store.fv_cg_fx_push
        return Transform(xysize=(FV_VIEW_W, FV_VIEW_H), fit="cover",
                         xalign=0.5, yalign=0.5)

    def fv_cg_enter(cid, layer="master", zorder=100, at_list=None):
        """正文 / 演示分支 CG 统一切入：渐黑 -> 黑场保持 -> 渐亮。

        cid: cgNN（与 ui_cg.rpy 注册的 image 名一致）。
        返回该行效果数据（QA / 调试可读）。画廊查看器不调用本函数。
        """
        row = _fv_cg_fx_row(cid)
        t = row["times"]
        motion_off = _fv_cg_motion_off()
        if motion_off:
            t = {"fade_out": 0.08, "hold": 0.05, "fade_in": 0.12}

        extra = list(at_list) if at_list else []
        extra.append(_fv_cg_fit_at(row, motion_off))

        # 1) 旧画面渐黑（黑场图压入 master，Fade 到纯黑）。
        renpy.show("fx_black", layer=layer, zorder=90, at_list=[
            Transform(xysize=(FV_VIEW_W, FV_VIEW_H), xalign=0.5, yalign=0.5)])
        renpy.with_statement(Fade(t["fade_out"], 0.0, 0.0, color="#000000"))

        # 2) 极短全黑保持。
        renpy.pause(t["hold"], hard=False)

        # 3) CG 挂到黑场之下，撤黑场渐亮。
        renpy.show(cid, layer=layer, zorder=zorder, at_list=extra)
        renpy.hide("fx_black", layer=layer)
        renpy.with_statement(Fade(0.0, 0.0, t["fade_in"], color="#000000"))

        # 4) 附加可开关项（减动效下跳过）。
        if not motion_off:
            if row.get("aperture"):
                renpy.show_screen("fv_cg_fx_aperture")
            if row.get("mask"):
                renpy.show_screen("fv_cg_fx_mask")
            if row.get("shake"):
                try:
                    if hasattr(store, "fv_shake"):
                        store.fv_shake("soft" if row["tier"] == "turn" else "base")
                except Exception:
                    pass
            if float(row.get("wait", 0.0)) > 0.0:
                renpy.pause(float(row["wait"]), hard=False)

        store.fv_cg_fx_active = True
        return row

    def fv_cg_hide(cid, layer="master"):
        """CG 退场：摘附加遮罩 / 光圈，渐黑后由调用方切回场景。"""
        try:
            renpy.hide_screen("fv_cg_fx_aperture")
            renpy.hide_screen("fv_cg_fx_mask")
        except Exception:
            pass
        renpy.hide(cid, layer=layer)
        renpy.with_statement(Fade(0.25, 0.10, 0.25, color="#000000"))
        store.fv_cg_fx_active = False

    def fv_scene_enter(bg=None, at_list=None, tier="dialog", layer="master"):
        """背景 / 场景切换同口径黑场：渐黑 -> 保持 -> 渐亮。默认 dialog 档。"""
        if tier not in FV_CG_FX_TIERS:
            tier = "dialog"
        t = dict(FV_CG_FX_TIERS[tier])
        motion_off = _fv_cg_motion_off()
        if motion_off:
            t = {"fade_out": 0.08, "hold": 0.05, "fade_in": 0.12}

        renpy.scene(layer=layer)
        renpy.show("fx_black", layer=layer, zorder=90, at_list=[
            Transform(xysize=(FV_VIEW_W, FV_VIEW_H), xalign=0.5, yalign=0.5)])
        renpy.with_statement(Fade(t["fade_out"], 0.0, 0.0, color="#000000"))
        renpy.pause(t["hold"], hard=False)
        if bg:
            renpy.show(bg, layer=layer, at_list=at_list or [])
        renpy.hide("fx_black", layer=layer)
        renpy.with_statement(Fade(0.0, 0.0, t["fade_in"], color="#000000"))


# ---------- push 档慢推缩放（命名 ATL；zoom 不与 xysize 同给，避免二次缩放） ----------

transform fv_cg_fx_push:
    zoom 1.02
    easeout 1.4 zoom 1.05


# ---------- 附加屏：光圈开合（中心开门式黑场淡出，近似） / 边缘遮罩 ----------

screen fv_cg_fx_aperture():
    zorder 111
    add Solid("#000000") at fv_cg_fx_aperture_open

transform fv_cg_fx_aperture_open:
    alpha 1.0
    easeout 0.45 alpha 0.0

screen fv_cg_fx_mask():
    zorder 109
    if renpy.loadable("images/ui/vignette.png"):
        add "images/ui/vignette.png" xysize (FV_VIEW_W, FV_VIEW_H) alpha 0.35


# ---------- 取证标签（仅 QA 环境 FV_CG_QA=1 由 qa_director 调用；正文不进） ----------

label fv_cg_fx_qa:

    python:
        import os, json
        qa_dir = os.environ.get("CLONE_QA_DIR", "qa_cg_fx")
        try:
            os.makedirs(qa_dir, exist_ok=True)
        except Exception:
            pass
        qa_ids = ["cg01", "cg08", "cg28"]
        timing = {}
        renpy.scene()
        renpy.pause(0.3, hard=False)

        for cid in qa_ids:
            row = _fv_cg_fx_row(cid)
            t = row["times"]

            # 帧 1：渐黑前（当前画面）。
            renpy.exports.screenshot(os.path.join(qa_dir, "%s_%s_before.png" % (WORK_ID, cid)))

            # 渐黑 -> 黑场保持。
            renpy.show("fx_black", layer="master", zorder=90, at_list=[
                Transform(xysize=(FV_VIEW_W, FV_VIEW_H), xalign=0.5, yalign=0.5)])
            renpy.with_statement(Fade(t["fade_out"], 0.0, 0.0, color="#000000"))
            renpy.pause(t["hold"], hard=False)

            # 帧 2：全黑。
            renpy.exports.screenshot(os.path.join(qa_dir, "%s_%s_black.png" % (WORK_ID, cid)))

            # 挂 CG，撤黑场渐亮。
            renpy.show(cid, layer="master", zorder=100, at_list=[_fv_cg_fit_at(row, False)])
            renpy.hide("fx_black", layer="master")
            renpy.with_statement(Fade(0.0, 0.0, t["fade_in"], color="#000000"))
            renpy.pause(0.4, hard=False)

            # 帧 3：渐亮后。
            renpy.exports.screenshot(os.path.join(qa_dir, "%s_%s_after.png" % (WORK_ID, cid)))

            timing[cid] = {
                "effect": row["effect"], "tier": row["tier"],
                "fade_out": t["fade_out"], "hold": t["hold"], "fade_in": t["fade_in"],
                "aperture": bool(row["aperture"]), "mask": bool(row["mask"]),
                "shake": bool(row["shake"]), "wait": float(row["wait"]),
            }

            renpy.hide(cid, layer="master")
            renpy.scene()
            renpy.pause(0.2, hard=False)

        with open(os.path.join(qa_dir, "cg_fx_timing.json"), "w", encoding="utf-8") as f:
            json.dump({"work": WORK_ID, "rows": timing}, f, ensure_ascii=False, indent=1)

    $ renpy.quit()
