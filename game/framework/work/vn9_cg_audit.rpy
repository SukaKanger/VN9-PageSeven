# ============================================================================
#  VN9 CG 对齐审计表（工作层，本工程手写；不进入共享引擎真源）。
#  口径：以 r2/A 定稿手稿 ch01..28 为落点基线；图面事实逐张看图记录。
#  status:  ok=可挂 / tweak=需微调后挂（单章 ≤5%，不动走向·关系·伏笔·路由）
#           / blocked=设定冲突（物种·固定兵器·身份状态·在场名录·证据链·阶段次序）
#  missing: 母版高清/动态源缺失（源目录无对应静态 PNG 或动态 MP4）。
#  锁定分类：missing→缺资源；blocked→锁定·设定冲突；tweak→锁定·待修；ok→未解锁。
#   blocked / tweak / missing 一律不进全屏查看器；正文零出场，仅在本注册表留痕。
# ============================================================================

init 10 python:

    WORK_CG_AUDIT = {
        "cg01": {
            "chapter": "ch01", "slot": "ch01_02",
            "anchor": "灵堂里的白幡已经摘下，只剩长案上一只铜锁木盒。",
            "present": "金狮（束腰，腰佩双刀）、赤狐西装持遗嘱纸；雨夜窗内台灯木桌。",
            "status": "blocked", "missing": False,
            "conflict": "固定兵器：狮腰佩双刀无出处，手稿晏文昭固定道具为短杖，佩兵者应为虎裴砺；道具为散遗嘱纸，锚点证据是铜锁木盒/卷宗夹。",
            "exit": "dissolve 入场 0.6s，锚点句读完后 dissolve 0.4s 退场回立绘场景，不叠字幕条。",
        },
        "cg02": {
            "chapter": "ch01", "slot": "ch01_01",
            "anchor": "长案上，卷宗夹合着，第七页的折痕从夹缝里露出一线。",
            "present": "金狮翻纸、黑猫提灯凑近；雨天窗内，桌上一堆遗嘱纸水渍。",
            "status": "blocked", "missing": False,
            "conflict": "身份状态：翻纸记账主体应为犬祝明礼，图中翻纸者为狮；在场名录缺虎裴砺、犬祝明礼。",
            "exit": "dissolve 入场 0.6s，锚点句读完后 dissolve 0.4s 退场回立绘场景，不叠字幕条。",
        },
        "cg03": {
            "chapter": "ch02", "slot": "ch02_01",
            "anchor": "皇甫承宇把笔录吹干，合上，按角对齐，塞进卷宗夹最里层。",
            "present": "金狮揭绒布、黑猫点数七枚铜钥匙；白天大厅木桌。",
            "status": "blocked", "missing": False,
            "conflict": "证据链：七把铜钥匙在本章无对应道具，锚点证据为笔录/卷宗夹/人数清点。",
            "exit": "dissolve 入场 0.6s，锚点句读完后 dissolve 0.4s 退场回立绘场景，不叠字幕条。",
        },
        "cg04": {
            "chapter": "ch03", "slot": "ch03_01",
            "anchor": "晏文昭把皮筒塞进内袋，隔着衣料按了一下，封口压实。",
            "present": "廊下长桌：金狮拄杖、斑点豹斟茶、橙黑虎扶椅；黄昏烛台五碗。",
            "status": "blocked", "missing": False,
            "conflict": "阶段次序：本章为启程排队，无水席家宴；宴席/斟酒/扶椅道具在本章无出处。",
            "exit": "dissolve 入场 0.6s，锚点句读完后 dissolve 0.4s 退场回立绘场景，不叠字幕条。",
        },
        "cg05": {
            "chapter": "ch04", "slot": "ch04_01",
            "anchor": "暮色压到柜台前，油灯刚点起一盏。",
            "present": "赤狐西装摊卷宗、金狮拄杖立窗前；白天窗光，卷宗堆到窗沿。",
            "status": "tweak", "missing": False,
            "conflict": "名录与卷宗/短杖道具吻合；背景由律所书房白天改为旅店暮色柜台，属 ≤5% 场景重绘，不改走向。",
            "exit": "dissolve 入场 0.6s，锚点句读完后 dissolve 0.4s 退场回立绘场景，不叠字幕条。",
        },
        "cg06": {
            "chapter": "ch05", "slot": "ch05_01",
            "anchor": "天没亮透，晏文昭把皮筒从内袋取出，又贴回原处。",
            "present": "黑猫掀白布盖家具、金狮揉眼；日光照尘空屋，家具罩布与落地钟。",
            "status": "blocked", "missing": True,
            "conflict": "证据链：旧宅家具清点与本章辎重启程不符；锚点在场虎裴砺、狼骆鸣未出；母版静态/动态源缺失。",
            "exit": "dissolve 入场 0.6s，锚点句读完后 dissolve 0.4s 退场回立绘场景，不叠字幕条。",
        },
        "cg07": {
            "chapter": "ch06", "slot": "ch06_01",
            "anchor": "火塘的柴烧到半截，傅敬堂又添了一根，码齐了边角。",
            "present": "金狮推棺盖、棕熊提灯携医生皮箱；昏暗殓房，棺内一层灰尘。",
            "status": "blocked", "missing": False,
            "conflict": "证据链：空棺殓房与本章守夜营地不符；锚点在场猫傅敬堂、虎裴砺、狼骆鸣未出。",
            "exit": "dissolve 入场 0.6s，锚点句读完后 dissolve 0.4s 退场回立绘场景，不叠字幕条。",
        },
        "cg08": {
            "chapter": "ch07", "slot": "ch07_01",
            "anchor": "船离岸，缆绳在手里一寸一寸放。",
            "present": "金狮持纸贴玻璃灯罩、橙黑虎凑近看；夜户外棚屋临水。",
            "status": "tweak", "missing": False,
            "conflict": "名录（狮/虎）与第七页纸道具吻合；背景由临水棚屋改为夜渡船舱，光线对齐船板，属 ≤5% 场景重绘。",
            "exit": "dissolve 入场 0.6s，锚点句读完后 dissolve 0.4s 退场回立绘场景，不叠字幕条。",
        },
        "cg09": {
            "chapter": "ch08", "slot": "ch08_01",
            "anchor": "船行到中段，水从船帮两侧翻上来，裴砺换了站位，把脊背转向东北面。",
            "present": "虎盘腿摊名单、灰狼持笔悬在名单上；夜篝火户外。",
            "status": "blocked", "missing": False,
            "conflict": "证据链：名单/笔与本章行船防风段落不符；篝火户外场景替代渡船中段。",
            "exit": "dissolve 入场 0.6s，锚点句读完后 dissolve 0.4s 退场回立绘场景，不叠字幕条。",
        },
        "cg10": {
            "chapter": "ch09", "slot": "ch09_01",
            "anchor": "骆鸣停在坡顶，鼻尖朝风动了两下。",
            "present": "斑点豹蹲身插钥匙开铁柜、金狮拄杖立柜旁；雪夜帐篷外煤油灯。",
            "status": "blocked", "missing": True,
            "conflict": "证据链：钥匙/铁柜与本章盐滩辨风不符；锚点在场狼骆鸣未出；母版静态/动态源缺失。",
            "exit": "dissolve 入场 0.6s，锚点句读完后 dissolve 0.4s 退场回立绘场景，不叠字幕条。",
        },
        "cg11": {
            "chapter": "ch10", "slot": "ch10_01",
            "anchor": "盐壳在日头下泛白，裂缝里结着细盐霜。",
            "present": "斑点豹取信封、金狮白袍、浅棕犬递手套；日间冰雪棚屋铁柜煤油灯。",
            "status": "blocked", "missing": False,
            "conflict": "证据链：保险柜/信封/手套与本章盐滩行路不符；冰雪棚屋场景替代盐壳车辙。",
            "exit": "dissolve 入场 0.6s，锚点句读完后 dissolve 0.4s 退场回立绘场景，不叠字幕条。",
        },
        "cg12": {
            "chapter": "ch11", "slot": "ch11_01",
            "anchor": "盐滩把落日折上来，地面亮得人睁不开眼。",
            "present": "棕熊白褂俯身床边铺纸携皮箱、金狮坐木凳；日间木屋病房窗光。",
            "status": "blocked", "missing": True,
            "conflict": "场景/证据：病房问诊与本章盐滩落日辨风不符；锚点在场狼骆鸣未出；母版静态/动态源缺失。",
            "exit": "dissolve 入场 0.6s，锚点句读完后 dissolve 0.4s 退场回立绘场景，不叠字幕条。",
        },
        "cg13": {
            "chapter": "ch12", "slot": "ch12_01",
            "anchor": "盐场外围只剩一条车辙印通到驮棚。",
            "present": "黑猫坐翻厚日记册、金狮俯身压册页；夜棚屋炉火。",
            "status": "blocked", "missing": True,
            "conflict": "证据链：管家日记册与本章驮棚段落不符；锚点在场狼骆鸣未出；母版静态/动态源缺失。",
            "exit": "dissolve 入场 0.6s，锚点句读完后 dissolve 0.4s 退场回立绘场景，不叠字幕条。",
        },
        "cg14": {
            "chapter": "ch13", "slot": "ch13_01",
            "anchor": "天将黑时队伍在一处背坡停下。",
            "present": "虎赤背递火、金狮点烛、黑猫拉窗板；夜室内七支烛。",
            "status": "blocked", "missing": False,
            "conflict": "场景/证据：断电室内点烛与本章背坡营地望哨所不符；锚点在场狼骆鸣未出。",
            "exit": "dissolve 入场 0.6s，锚点句读完后 dissolve 0.4s 退场回立绘场景，不叠字幕条。",
        },
        "cg15": {
            "chapter": "ch14", "slot": "ch14_01",
            "anchor": "驿站的候房里只剩一面墙还立着，砖面斑驳，灰浆成片剥落。",
            "present": "赤狐西装推文件过桌、虎按纸不签；夜室内案桌煤油灯对坐。",
            "status": "blocked", "missing": False,
            "conflict": "证据链：签约谈判与本章驿站残墙探看段落不符；锚点在场猫傅敬堂未出。",
            "exit": "dissolve 入场 0.6s，锚点句读完后 dissolve 0.4s 退场回立绘场景，不叠字幕条。",
        },
        "cg16": {
            "chapter": "ch15", "slot": "ch15_01",
            "anchor": "屋门推开，灰从门轴上落下来一线。",
            "present": "灰狼指撕口、金狮捏缺角旧照片；白天室内窗边炭火盆。",
            "status": "blocked", "missing": False,
            "conflict": "证据链：缺角旧照片与本章空屋陈设清点（灶/铺/陶罐）不符。",
            "exit": "dissolve 入场 0.6s，锚点句读完后 dissolve 0.4s 退场回立绘场景，不叠字幕条。",
        },
        "cg17": {
            "chapter": "ch16", "slot": "ch16_01",
            "anchor": "火塘里的火压得低，傅敬堂蹲在塘边，把柴一根根码齐。",
            "present": "赤狐西装俯身按副本、斑点豹礼服举副本念；夜火盆前案桌两份副本。",
            "status": "blocked", "missing": True,
            "conflict": "证据链：遗嘱副本对照与本章守夜码柴段落不符；锚点在场猫傅敬堂未出；母版静态/动态源缺失。",
            "exit": "dissolve 入场 0.6s，锚点句读完后 dissolve 0.4s 退场回立绘场景，不叠字幕条。",
        },
        "cg18": {
            "chapter": "ch17", "slot": "ch17_01",
            "anchor": "那张旧纸条在卷宗夹最后一页里，折痕朝下。",
            "present": "金狮摊七页、浅棕犬翻面；白天户外营地桌煤油灯，背景隧道口。",
            "status": "tweak", "missing": False,
            "conflict": "名录（狮/犬）与七页纸道具吻合；背景去掉隧道口对齐营地日间，属 ≤5% 场景重绘。",
            "exit": "dissolve 入场 0.6s，锚点句读完后 dissolve 0.4s 退场回立绘场景，不叠字幕条。",
        },
        "cg19": {
            "chapter": "ch18", "slot": "ch18_01",
            "anchor": "洞口在坡下，风从里往外吹，带着水汽。",
            "present": "灰狼白背心走前、金狮灰袍拄杖随后；白天雨后林间雾径。",
            "status": "tweak", "missing": True,
            "conflict": "名录（狼/狮）吻合；背景由林间小径改为坡下洞口，补辨风/皮哨动作，属 ≤5% 场景重绘；母版静态/动态源缺失。",
            "exit": "dissolve 入场 0.6s，锚点句读完后 dissolve 0.4s 退场回立绘场景，不叠字幕条。",
        },
        "cg20": {
            "chapter": "ch19", "slot": "ch19_01",
            "anchor": "他退到第三步，洞顶塌下来第一段。",
            "present": "赤狐持证词念、虎蹲踞蹭花墨迹、斑点豹低头；夜废弃隧道石堆煤油灯。",
            "status": "blocked", "missing": False,
            "conflict": "证据链：伪证/蹭墨迹与本章塌方救人段落不符；锚点在场狼骆鸣、猫傅敬堂未出。",
            "exit": "dissolve 入场 0.6s，锚点句读完后 dissolve 0.4s 退场回立绘场景，不叠字幕条。",
        },
        "cg21": {
            "chapter": "ch20", "slot": "ch20_01",
            "anchor": "洞口的天色灰下来，水线外的石壁只剩一道轮廓。",
            "present": "黑猫递笔、金狮指名单末行；白天户外岩石洞口新墨。",
            "status": "blocked", "missing": False,
            "conflict": "证据链：第七人名单/递笔与本章洞内伤后段落不符；锚点在场犬祝明礼未出。",
            "exit": "dissolve 入场 0.6s，锚点句读完后 dissolve 0.4s 退场回立绘场景，不叠字幕条。",
        },
        "cg22": {
            "chapter": "ch21", "slot": "ch21_01",
            "anchor": "背风坡上垒了一圈石，火塘压在石圈下风。",
            "present": "斑点豹举木槌、虎举木牌；雪天户外营地帐篷木桌文件。",
            "status": "blocked", "missing": False,
            "conflict": "证据链：拍卖槌/举牌与本章伤情复查石圈营地不符；雪地帐篷场景替代石圈火塘。",
            "exit": "dissolve 入场 0.6s，锚点句读完后 dissolve 0.4s 退场回立绘场景，不叠字幕条。",
        },
        "cg23": {
            "chapter": "ch22", "slot": "ch22_01",
            "anchor": "雪压住旧路，队伍在午后第两次歇脚前重新列队。",
            "present": "金狮蹲摆五枚钥匙、棕熊递第七枚钥匙；雪地墓碑前阴天。",
            "status": "blocked", "missing": False,
            "conflict": "证据链：墓碑/钥匙与本章雪道列队不符；锚点在场狼骆鸣未出。",
            "exit": "dissolve 入场 0.6s，锚点句读完后 dissolve 0.4s 退场回立绘场景，不叠字幕条。",
        },
        "cg24": {
            "chapter": "ch23", "slot": "ch23_01",
            "anchor": "营地静下来，只剩柴芯偶尔的一声脆响。",
            "present": "灰狼按门边开关、虎落门闩；夜走廊纵深，门外雪夜。",
            "status": "blocked", "missing": False,
            "conflict": "证据链：反锁门闩与本章营地守夜段落不符；走廊场景替代营地火塘；锚点在场猫傅敬堂、狮晏文昭未出。",
            "exit": "dissolve 入场 0.6s，锚点句读完后 dissolve 0.4s 退场回立绘场景，不叠字幕条。",
        },
        "cg25": {
            "chapter": "ch24", "slot": "ch24_01",
            "anchor": "垭口前的坡道上碎石多，队伍在两块大石之间停下。",
            "present": "赤狐西装伸手接纸、金狮白衫递真页卷轴，腰挂双灯筒卷；雪崖山口风雪。",
            "status": "tweak", "missing": True,
            "conflict": "名录（狐/狮）与真页卷轴核心道具吻合；背景雪崖改为垭口坡道大石，去除腰挂双灯筒配饰，属 ≤5% 场景重绘；母版静态/动态源缺失。",
            "exit": "dissolve 入场 0.6s，锚点句读完后 dissolve 0.4s 退场回立绘场景，不叠字幕条。",
        },
        "cg26": {
            "chapter": "ch25", "slot": "ch25_01",
            "anchor": "夜里过半，屋里只剩柴芯的响。",
            "present": "四人围木桌分清单：虎、灰狼、金狮、斑点豹；白天林间空地落叶。",
            "status": "blocked", "missing": False,
            "conflict": "证据链：分产清单与本章夜宿守夜段落不符；林间白天场景替代棚屋夜；全员章仅出四人。",
            "exit": "dissolve 入场 0.6s，锚点句读完后 dissolve 0.4s 退场回立绘场景，不叠字幕条。",
        },
        "cg27": {
            "chapter": "ch26", "slot": "ch26_01",
            "anchor": "黄昏的光从朽门板缝里漏进来，落在积灰的地面上。",
            "present": "黑猫俯身手背压纸面、赤狐西装执笔；傍晚门廊案桌烛台砚台。",
            "status": "tweak", "missing": False,
            "conflict": "名录（猫/狐）与执笔道具吻合；背景门廊改为棚屋朽门板缝，案桌陈设减配，属 ≤5% 场景重绘。",
            "exit": "dissolve 入场 0.6s，锚点句读完后 dissolve 0.4s 退场回立绘场景，不叠字幕条。",
        },
        "cg28": {
            "chapter": "ch28", "slot": "ch28_01",
            "anchor": "火烧到第三根柴，晏文昭把皮筒第七页取出来，走到火塘边。",
            "present": "八人横排：斑点豹抱臂、灰狼、金狮西装、虎捧纸、浅棕犬、赤狐提灯扶椅、棕熊看表、黑猫门口抱纸；白天旧屋空厅阳光。",
            "status": "blocked", "missing": False,
            "conflict": "身份状态：捧纸宣读末行者应为狮晏文昭，图中捧纸者为虎裴砺；场景白天空厅替代夜火塘。八物种名录虽齐，身份错位仍阻断。",
            "exit": "dissolve 入场 0.6s，锚点句读完后 dissolve 0.4s 退场回立绘场景，不叠字幕条。",
        },
    }

    def vn9_cg_audit(cid):
        return WORK_CG_AUDIT.get(cid, {})

    def vn9_cg_status(cid):
        return vn9_cg_audit(cid).get("status", "ok")

    def vn9_cg_missing(cid):
        return bool(vn9_cg_audit(cid).get("missing", False))

    def vn9_cg_lock_label(cid):
        a = vn9_cg_audit(cid)
        if a.get("missing"):
            return "缺资源"
        st = a.get("status", "ok")
        if st == "blocked":
            return "锁定·设定冲突"
        if st == "tweak":
            return "锁定·待修"
        return "未解锁"

    def vn9_cg_openable(cid):
        """仅可挂且已进入剧情解锁集的 CG 允许进查看器；其余一律锁定。"""
        if vn9_cg_status(cid) != "ok":
            return False
        bag = getattr(persistent, "vn9_cg", None) or set()
        return cid in bag
