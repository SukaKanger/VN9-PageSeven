# ============================================================
#  FluffVN shared UI · 位图步进控件（设置页音量 / 文字速度 / 自动前进复用）
#  ------------------------------------------------------------
#  · 四态位图：idle / hover / pressed / insensitive，minus / plus 两套符号；
#  · 值仍由 Ren'Py 原生 Preference(...) 产出的条形值对象持有（MixerValue /
#    FieldValue），本模块只换外壳：不新增 persistent 键、不改偏好字段语义，
#    语音 / 音效 / 自动前进的实际行为与原 bar 完全一致；
#  · 位图母版在 assets/ui/controls/（2x 母版 + 最近邻缩出的 1x 交付图），
#    集成期拷入各作品 game/images/ui/controls/；作品换色由生成器重跑注入。
# ============================================================

init offset = 2


# ---------- 位图映射（运行期从 game/images/ui/controls/ 加载） ----------

image fv_ctrl_minus_idle        = "images/ui/controls/minus_idle.png"
image fv_ctrl_minus_hover       = "images/ui/controls/minus_hover.png"
image fv_ctrl_minus_pressed     = "images/ui/controls/minus_pressed.png"
image fv_ctrl_minus_insensitive = "images/ui/controls/minus_insensitive.png"

image fv_ctrl_plus_idle         = "images/ui/controls/plus_idle.png"
image fv_ctrl_plus_hover        = "images/ui/controls/plus_hover.png"
image fv_ctrl_plus_pressed      = "images/ui/controls/plus_pressed.png"
image fv_ctrl_plus_insensitive  = "images/ui/controls/plus_insensitive.png"


init python:

    import renpy.display.behavior as _fv_behavior

    class FvStepAction(Action):
        """在位图步进按钮与条形值之间搭桥。

        只读取 value.get_adjustment()，按 adjustment.step 增减并夹紧到
        [0, range]，再走 adjustment.changed(new) 回写——与拖原 bar 是同一条
        取值通道。不直接触碰 preferences / persistent 字段。
        """

        def __init__(self, value, direction, step=None):
            self.value = value
            self.direction = 1 if direction >= 0 else -1
            self.step = step

        def _adj(self):
            return self.value.get_adjustment()

        def get_sensitive(self):
            try:
                adj = self._adj()
                if self.direction > 0:
                    return adj.value < adj.range
                return adj.value > 0
            except Exception:
                return False

        def __call__(self):
            adj = self._adj()
            step = self.step if self.step is not None else adj.step
            if step is None:
                step = (adj.range or 1.0) / 10.0
            new = adj.value + self.direction * step
            new = max(0.0, min(adj.range, new))
            # 走 Adjustment.change 官方回写通道：夹紧、刷新绑定显示物、
            # 再由值对象的 changed 回调落回 preferences / persistent。
            adj.change(new)

    # ---------- 读数格式化（只展示，不回写） ----------

    def fv_fmt_volume(v):
        try:
            return "%d%%" % round(100.0 * float(v.get_volume()))
        except Exception:
            return ""

    def fv_fmt_cps(v):
        try:
            cps = v.get_value()
        except Exception:
            cps = preferences.text_cps
        if not cps:
            return "瞬显"
        return "%d 字/秒" % int(cps)

    def fv_fmt_afm(v):
        try:
            t = v.get_value()
        except Exception:
            t = preferences.afm_time
        if not t:
            return "关"
        return "%.1f 秒" % float(t)

    def fv_make_stepper_button(prefix, direction, value):
        """构造四态位图按钮。

        screen 语言 imagebutton 只登记 idle / hover / insensitive 关键字，
        按下（激活）态位图没有对应关键字，因此在这里直接出 ImageButton，
        把 activate_image 一并绑齐；动作仍走 FvStepAction，取值通道不变。
        """
        return _fv_behavior.ImageButton(
            prefix + "_idle",
            prefix + "_hover",
            insensitive_image=prefix + "_insensitive",
            activate_image=prefix + "_pressed",
            clicked=FvStepAction(value, direction),
            style="fv_ctrl_button",
        )


# ---------- 通用步进行：标签 + 减号位图 + 读数 + 加号位图 ----------
#  触控目标 64×64（≥常规触控尺寸）；imagebutton 默认进键盘焦点链，
#  Tab / 方向键可达；行内排布，不遮挡其它设置项。

screen fv_bitmap_stepper(label, value, fmt=None, label_w=210, readout_w=132):

    $ _fv_ro = fmt(value) if fmt is not None else ""

    hbox:
        spacing 14
        yalign 0.5

        if label:
            text label:
                style "vn3_paper_text"
                size 21
                xsize label_w
                yalign 0.5

        add fv_make_stepper_button("fv_ctrl_minus", -1, value)

        text _fv_ro:
            style "vn3_paper_text"
            size 20
            xsize readout_w
            xalign 0.5
            yalign 0.5

        add fv_make_stepper_button("fv_ctrl_plus", 1, value)
