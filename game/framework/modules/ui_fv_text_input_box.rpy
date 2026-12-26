# ============================================================================
#  FluffVN 共享框架 · 通用文本输入框组件 fv_text_input_box
#  ----------------------------------------------------------------------------
#  角色命名 / 存档命名 / 搜索类输入统一复用，不另起密码框 / 掩码写法：
#   · 明文上屏：不设置 mask（mask 是唯一密码掩码入口，禁止打开）；
#   · 不禁 IME：桌面走系统输入法候选窗与上屏，移动端弹普通文本键盘；
#   · 单行、允许粘贴、方向键移光标、光标闪烁；
#   · 长度截断在输入层，字符白名单与空白兜底留在提交侧（state 层校验函数）。
#
#  取值通道适配本部工程既有 store 变量（VariableInputValue）：提交动作与
#  持久化键（persistent.vn9_pending_given / vn9_last_given）语义保持不变。
# ============================================================================

init offset = 2


# var: 本部 store 变量名（字符串）；length: 最大字符数；size: 字号。
screen fv_text_input_box(var, length=4, size=34, prefix="", suffix=""):

    input:
        value VariableInputValue(var)
        length length
        copypaste True
        arrowkeys True
        multiline False
        caret_blink True
        prefix prefix
        suffix suffix
        style "fv_input"
        color VN3_PAPER_HI
        size size
        xalign 0.0
        yalign 0.5
