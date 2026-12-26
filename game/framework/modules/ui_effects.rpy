# ============================================================================
#  FluffVN 演出层 · 强调弹动变换（perf_20261209，VN4–VN10 复用）
#  ----------------------------------------------------------------------------
#  一次性「一击回弹」：位移 + 轻微缩放，快速回位，不卡住中间帧。
#   · fv_shock_bounce   震惊 / 惊吓专用：上跳 10px + 放大 1.06，0.23s 内回位。
#   · fv_emphasis_bounce 其它强调情绪复用：前冲 6px + 放大 1.04，0.20s 内回位。
#  约束：只动 yoffset / zoom，不动 xysize / xalign，不挤布局；与 ui_motion.rpy
#  的入场 / hover 档位同一缓动口径。减少动画开关打开时，调用方回落恒等变换。
#  本文件为 VN9 补齐（同代 VN8/VN10 复用同一套口径）；不碰 voice / 音频通道。
# ============================================================================

init offset = 1

init python:

    def fv_effect_reduce():
        """读取全局减少动画开关；与 ui_motion.rpy 同一来源，缺省视为不关。"""
        rf = getattr(store, "fv_reduce", None)
        if callable(rf):
            return bool(rf())
        try:
            return bool(persistent.reduce_motion)
        except Exception:
            return False

    # 同代 vn3_ 前缀别名，供本部舞台 / 剧本调用。
    def vn3_effect_reduce():
        return fv_effect_reduce()


# 震惊弹动：先一顿上跳并微放大，再快速落回原位（一次性，不 repeat）。
transform fv_shock_bounce:
    on show:
        parallel:
            easeout 0.07 yoffset -10
            easein 0.16 yoffset 0
        parallel:
            easeout 0.07 zoom 1.06
            easein 0.16 zoom 1.0

# 通用强调弹动：前冲 + 微放大，回弹更快，供剧本其它重情绪复用。
transform fv_emphasis_bounce:
    on show:
        parallel:
            easeout 0.06 yoffset -6
            easein 0.14 yoffset 0
        parallel:
            easeout 0.06 zoom 1.04
            easein 0.14 zoom 1.0

transform vn3_shock_bounce:
    on show:
        parallel:
            easeout 0.07 yoffset -10
            easein 0.16 yoffset 0
        parallel:
            easeout 0.07 zoom 1.06
            easein 0.16 zoom 1.0

transform vn3_emphasis_bounce:
    on show:
        parallel:
            easeout 0.06 yoffset -6
            easein 0.14 yoffset 0
        parallel:
            easeout 0.06 zoom 1.04
            easein 0.14 zoom 1.0
