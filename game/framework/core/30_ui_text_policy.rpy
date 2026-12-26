# ============================================================================
#  FluffVN 共享框架 · 文字逐字显示策略（VN4–VN10 复用）
#  ----------------------------------------------------------------------------
#  默认 28 字/秒；旧 persistent 里可能残留 text_cps=0（测试留下的瞬显），
#  script.rpy 启动处会兜底回 28。逐字中止、打字音、语音抑制见
#  modules/ui_fv_textinput.rpy，本文件不再挂 sound 通道循环回调。
# ============================================================================

init python:

    FV_TEXT_CPS_DEFAULT = 28
    FV_TEXT_CPS_MIN = 5
    FV_TEXT_CPS_MAX = 80

    config.default_text_cps = FV_TEXT_CPS_DEFAULT

    def fv_text_cps_clamp(value):
        """把外部传入的 cps 夹到合法区间；0 保留为「瞬间出完」。"""
        try:
            v = int(value)
        except Exception:
            return FV_TEXT_CPS_DEFAULT
        if v <= 0:
            return 0
        return max(FV_TEXT_CPS_MIN, min(FV_TEXT_CPS_MAX, v))

    def fv_text_cps_current():
        """当前生效 cps；0 = 瞬间出完。缺省回落到 FV_TEXT_CPS_DEFAULT。"""
        v = getattr(preferences, "text_cps", None)
        if v is None:
            return FV_TEXT_CPS_DEFAULT
        try:
            return int(v)
        except Exception:
            return FV_TEXT_CPS_DEFAULT
