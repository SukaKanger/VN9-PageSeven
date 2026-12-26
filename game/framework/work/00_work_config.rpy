# ============================================================================
#  遗嘱第七页 · 作品配置（本工程唯一允许手写的文件）
#  禁止在此改样式 / 点位 / 字号 / 圆角 / 间距；只允许下列参数。
#  口径基准：VN4《洛瑟兰王庭》已验收样板；身高 185cm ↔ 基准可见高 832px。
# ============================================================================

define WORK_ID = "vn9"
define WORK_SLUG = "seventh_clause"
define WORK_TITLE_ZH = "遗嘱第七页"
define WORK_TITLE_EN = "PageSeven"
define WORK_BUILD_NAME = "PageSeven"
define WORK_PACKAGE = "com.sukakanger.seventh_clause"
define WORK_PUBLISHER = "SukaKanger Produced。"

# ---- 版本常量（本作版本单一真值；外部号/内部号/构建号/发行名由框架拼装，界面不得手写版本串）----
# 外部 = <MAJOR>.<CHAPTERS>.<PATCH>-<STAGE>；内部 = <YEAR><PATCH 四位>；构建 = <MAJOR>.<CHAPTERS>.<PATCH>。
define WORK_VERSION_MAJOR = 1
define WORK_VERSION_YEAR = 2026
define WORK_VERSION_CHAPTERS = 28
define WORK_VERSION_PATCH = 2
define WORK_VERSION_STAGE = "5-beta"

# ---- P0 开局三门槛差异绑定 ----
# 现有取名屏名（回灌通用取名组件到位后切换为新组件屏名）。
define WORK_NAME_SCREEN = "vn3_name_entry"
# 开局设置页底部主按钮文案（按本部遗嘱契约气质定制，七部不重复）。
define WORK_START_BUTTON = "翻页，立下契约"

# ---- 主菜单 Logo（字形 alpha 包围盒居中；顶边安全距 / 限高走本层配置）----
define WORK_LOGO_MASK = "images/branding/logo_hq_vn9.png"
define WORK_LOGO_SRC = "images/branding/logo_hq_vn9.png"
define WORK_LOGO_W = 762
define WORK_LOGO_H = 270
define WORK_LOGO_BBOX = (0, 0, 1280, 658)
define WORK_LOGO_CENTER_X = 0.5
define WORK_LOGO_TOP_MARGIN = 56
define WORK_LOGO_MAX_H = 200

# ---- 主题令牌（唯一主题入口；界面模块只引用 FV_* 令牌名，不写死色值）----
define WORK_PALETTE = {
        "FV_GOLD": "#c9b89a",
        "FV_GOLD_SOFT": "#D5C8B0",
        "FV_GOLD_DIM": "#8D816C",
        "FV_INK": "#e9dfcc",
        "FV_DIM": "#a79780",
        "FV_FAINT": "#6D6253",
        "FV_PANEL": "#241e19",
        "FV_PANEL_HI": "#2d251f",
        "FV_PAPER": "#d9cbb3",
        "FV_PAPER_HI": "#DED1BC",
        "FV_PAPER_INK": "#2c241c",
}

# ---- 背景钩子 ----
define WORK_BG_DAY = "images/bg/VN9-001.jpg"
define WORK_BG_NIGHT = "images/bg/VN9-001.jpg"
define WORK_BG_MENU_NIGHT = "images/bg/VN9-001.jpg"
define WORK_BG_LOADING = "images/bg/VN9-002.jpg"
# 本地外壳兼容键名（沿用工程内既有读取点）
define WORK_MENU_BG_FILE = "images/bg/VN9-001.jpg"
define WORK_LOADING_BG_FILE = "images/bg/VN9-002.jpg"
define WORK_DAY_BG_FILE = "images/bg/VN9-001.jpg"
# 主菜单背景分流：gradient = 共享层分层渐变（顶/底色取本部令牌）；image = 整张主菜单图。
define WORK_MENU_BG_MODE = "auto"

# ---- 主角 / 称呼 ----
define WORK_PROTAG_TAG = "baijingming"
define WORK_NAME_TO_TAG = {
        "白金明": "baijingming",
        "傅敬堂": "fujingtang",
        "皇甫承宇": "huangfuchengyu",
        "金诚": "jincheng",
        "祝明礼": "zhumingli",
        "骆鸣": "luoming",
        "裴砺": "peili",
        "晏文昭": "yanwenzhao",
}
define WORK_BUST_CROP = {
    "baijingming": (474, 36, 620, 620),
    "fujingtang": (497, 58, 380, 380),
    "huangfuchengyu": (556, 58, 380, 380),
    "jincheng": (343, 49, 474, 474),
    "zhumingli": (675, 58, 380, 380),
    "luoming": (454, 52, 441, 441),
    "peili": (653, 58, 380, 380),
    "yanwenzhao": (302, 42, 568, 568),
}
define WORK_DEFAULT_PLAYER = "白金明"
define WORK_NAME_PREFIX = ""
define WORK_PLAYER_SURNAME = "白"
define WORK_PLAYER_ALIASES = {"honorific": ['白大人'], "diminutive": ['小白'], "title": ['访客']}
define WORK_TYPE_SOUND_ENABLED = False
# 逐字打字音绑定（素材全部取自本部既有 audio/ui，不新生成）；留空列表 = 静音。
define WORK_TYPE_TICKS = ["audio/ui/type_3.wav"]
define WORK_TYPE_TICK_VOLUME = 0.22

# ---- 发行外链（占位聚合兜底；建独立页后只改本层）----
define WORK_ITCH_URL = "https://vlink.cc/sukakanger"
define WORK_URL_VLINK = "https://vlink.cc/sukakanger"
define WORK_URL_BILI = "https://space.bilibili.com/"
define WORK_URL_AFDIAN = "https://afdian.com/a/sukakanger"
define WORK_URL_GITHUB = "https://github.com/SukaKanger"
define WORK_URL_DOUYIN = "https://www.douyin.com/"
define WORK_URL_YUEDONG = ""

# ---- 章节 / CG / 结局计数（init -50 赋值，晚于 work 配置加载）----
init -50 python:
    store.WORK_CHAPTER_TOTAL = 28
    store.WORK_CG_TOTAL = 31
    store.WORK_ENDING_TOTAL = 7

# ---- 舞台归一化与身高分档（离线实测包围盒；框架层不内置角色表）----
init python:

    # 基准：185cm ↔ WORK_SPRITE_H；各角色可见高 = 768 × cm / 185（旧 832 留档）。
    WORK_SPRITE_H = 768  # 旧值 832（832 口径留档，20261201 切 768 着色像素基准）
    WORK_SPRITE_REF_CM = 185
    WORK_SPRITE_GAP_PX = 28

    WORK_SPRITE_NORM = {
        "yanwenzhao": (276, 92, 986, 1428),
        "peili": (69, 92, 1400, 1429),
        "luoming": (447, 91, 643, 1429),
        "zhumingli": (341, 92, 855, 1428),
        "huangfuchengyu": (563, 91, 414, 1430),
        "fujingtang": (448, 92, 640, 1429),
        "baijingming": (397, 93, 742, 1428),
        "jincheng": (345, 92, 846, 1429),
    }

    WORK_SPRITE_HEIGHT_CM = {
        "yanwenzhao": 195,
        "peili": 192,
        "luoming": 188,
        "zhumingli": 175,
        "huangfuchengyu": 182,
        "fujingtang": 170,
        "baijingming": 190,
        "jincheng": 185,
    }

    # CG 逐张焦点表：left/center/right；理由见备注。20:9 全画幅不变形。
    # left=源图左裁 0px，right=右裁 480px，center=中裁 240px；左右焦点理由随表留痕。
    WORK_CG_FOCUS = {
        "cg01": ("center", "双人左右分列全幅对称，中裁保两人同框"),
        "cg02": ("center", "狮猫分列双人居中轴"),
        "cg03": ("center", "七枚钥匙排中桌，双人居中"),
        "cg04": ("center", "三人长桌横贯，平衡构图"),
        "cg05": ("left", "摊卷宗的狐在左半画面，右半窗光为辅，左裁保卷宗主体"),
        "cg06": ("center", "罩布家具双人居中轴"),
        "cg07": ("center", "棺前双人居中"),
        "cg08": ("center", "灯罩纸双人对坐居中"),
        "cg09": ("center", "名单篝火双人居中"),
        "cg10": ("center", "铁柜双人平衡构图"),
        "cg11": ("left", "三人聚左半铁柜旁，右半冰棚为留白，左裁保三人同框"),
        "cg12": ("center", "床边双人对称"),
        "cg13": ("left", "翻册黑猫在左前主体，狮右后俯身为辅，左裁保册页与猫"),
        "cg14": ("center", "烛桌三人居中"),
        "cg15": ("center", "案桌双人对坐居中"),
        "cg16": ("center", "缺角照片双人居中"),
        "cg17": ("center", "副本案桌双人居中"),
        "cg18": ("center", "七页桌案双人居中"),
        "cg19": ("left", "引路狼在前左半，狮拄杖后随右半为辅，左裁保前驱狼"),
        "cg20": ("center", "三人环灯居中"),
        "cg21": ("center", "纸面双人操作居中"),
        "cg22": ("center", "举臂双人居中"),
        "cg23": ("center", "墓碑前双人对称"),
        "cg24": ("right", "落闩虎在右侧门扉动作，左段走廊为纵深背景，右裁保门扉动作"),
        "cg25": ("center", "雪崖双人对称"),
        "cg26": ("center", "桌案群像居中"),
        "cg27": ("center", "门廊双人居中"),
        "cg28": ("center", "厅堂八人群像居中"),
    }

define WORK_BG_MENU_DAY = "images/bg/VN9-109.jpg"
