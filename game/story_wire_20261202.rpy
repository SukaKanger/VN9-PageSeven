# ============================================================
#  VN9《遗嘱第七页》28 章接线 · 独立文件（2026-12-02）
#  ------------------------------------------------------------
#  · 单出口接线：不覆盖任何既有章节脚本/登记表/立绘标签/GPU/配置。
#  · 命名：章节 label vn9_ch01 … vn9_ch28；收尾 label vn9_end。
#  · 章链：vn9_ch01 → … → vn9_ch28 → vn9_end（闭合，单链顺序推进）。
#  · 分支：源稿已有 menu 的章节落真 menu；选项落点写 flag_ 前缀变量。
#  · CG 按图面核对三档落注释：相符照挂 / 可文字圆 / 不符待换背景；CG22 已按现图面改戏救活。
#  · 禁止事项：不改 CG、不改角色登记表、不动 E 盘副本；既有脚本零改动。
#  · 取证：WIRE_QA=1 时逐屏截图到 CLONE_QA_DIR，跑到 Ch02 结束自动退出。
# ============================================================

# ---- 变量清单（统一 flag_ 前缀；计数器为整型，余为布尔） ----
#   flag_两线并存 : bool
#   flag_伤情排序 : bool
#   flag_带伤下山 : bool
#   flag_折价追问 : bool
#   flag_留待对质 : bool
#   flag_药箱减格 : bool
#   flag_试探老仆 : bool
#   flag_辎重防水 : bool
#   flag_分卷另证 : bool  # 第三结局 e3 分叉旗标（20261203 补）

init offset = 10

init python:
    import os
    WIRE_QA = os.environ.get("WIRE_QA", "") == "1"
    WIRE_DIR = os.environ.get("CLONE_QA_DIR", "qa_wire")

    def _wire_shot(name):
        if not WIRE_QA:
            return
        try:
            os.makedirs(WIRE_DIR, exist_ok=True)
            renpy.screenshot(os.path.join(WIRE_DIR, name))
        except Exception:
            data = renpy.screenshot_to_bytes((FV_VIEW_W, FV_VIEW_H))
            if data:
                with open(os.path.join(WIRE_DIR, name), "wb") as f:
                    f.write(data)

default wire_auto = False
default flag_两线并存 = False
default flag_伤情排序 = False
default flag_带伤下山 = False
default flag_折价追问 = False
default flag_留待对质 = False
default flag_药箱减格 = False
default flag_试探老仆 = False
default flag_辎重防水 = False
default flag_口述记档 = False
default flag_分卷另证 = False

# ---- 调试入口（warp 定位本标签；正式入口由工程层主菜单另接） ----
label vn9_wire_probe:
    $ vn3_stage_reset()
    $ renpy.config.skipping = None
    $ preferences.skip_unseen = False
    $ renpy.config.modal_blocks_pause = False
    $ wire_auto = True
    jump vn9_ch01

# ---------- Ch01 ----------
label vn9_ch01:
    $ vn3_bgm("suspense")
    scene bg vn9_men_ting_yu_hui_ke_shi  # asset-inject:bg
    # CG: CG01（相符 · 照挂）
    # CG: CG02（相符 · 照挂）
    "门厅里的封条还没揭，长案上一只铜锁木盒。"
    call vn9_cg_mount_cg01  # CG 挂载: cg01
    "晏文昭站在案前，短杖搁在案角，先看盒锁，再看盒角。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "按文书看，当众开盒，见证人在侧，记账的录页。"
    $ vn3_focus("yanwenzhao", "angry")  # asset-inject:focus
    yanwenzhao "开吧。"
    "皇甫承宇摘了手套，把卷宗夹放在案右，纸角对齐。"
    "祝明礼把账册贴在胸前，铅笔先在指间转了一圈。"
    $ vn3_focus("zhumingli", "angry")  # asset-inject:focus
    zhumingli "各位，第一页起我逐条记，记完一条念一条。"
    "晏文昭伸手开锁，铜钥匙随托付文书一并封来，齿口有一点锈。"
    "盒盖掀开，七页纸叠在一起，最上面一页的纸角有一道折痕。"
    "晏文昭翻起纸角看过，把整叠纸转向皇甫承宇，递到他眼前。"
    $ vn3_focus("huangfuchengyu", "angry")  # asset-inject:focus
    huangfuchengyu "晏领队，你念，我听口径。"
    "晏文昭拿起第一页，声音平，一句一句过。"
    $ vn3_focus("yanwenzhao", "sad")  # asset-inject:focus
    yanwenzhao "城中布行两间，酬份归位次二。城南铺面一处，酬份归位次三。"
    $ vn3_focus("zhumingli", "sad")  # asset-inject:focus
    zhumingli "记了。城南铺面那处，账上去年还有抵租未清。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "欠项随铺面走，不改分配。"
    "晏文昭翻过第二页，念完搁回案左，页边跟盒沿对齐才松手。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "田庄三处，位次一两处，位次四一处。佃户照旧约，不减租。"
    "裴砺立在门边，脊背挡住穿堂的风，手按在短棍上没动。"
    "第三页念到一半，廊下有人碰了下灯盏，声音压低。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "旧铺面内柜半股，归傅敬堂，三十年工钱折抵，另付现银一百两。"
    "傅敬堂在末座的矮凳上，左爪攥着铜烟杆，没点火，低声应了一下。"
    $ vn3_focus("fujingtang", "angry")  # asset-inject:focus
    fujingtang "老爷……记着。"
    "第四页、第五页记的都是产业，铺面、田庄、地窖挨着排下来。"
    "祝明礼念一条记一条，铅笔沙沙响，账册边角画了个小位置记号。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "第五页末行有涂改，原字被划去，旁注小字。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "划痕上有押印，按文书看，以旁注为准，录双行。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "录双行。"
    "金诚靠在柜边，账串在腕上转了半圈，付钱的手习惯让他先数了一遍页数。"
    $ vn3_focus("jincheng", "angry")  # asset-inject:focus
    jincheng "七页，六页产业，我数过了。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "你数得对。"
    "第六页念完，是西山一处空窖，无价，注明不入股，不折现。"
    "晏文昭念完这句，停了一下，才把第六页搁回叠上。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "六页都记了，一条不落。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "念完就封，见证人画押，封皮由记账的署时。"
    "晏文昭把七页纸叠齐，双手放回盒内，盖上盒盖。"
    "铜锁扣上，钥匙交回皇甫承宇，印泥盒打开，按了三方押。"
    "祝明礼吹干封皮上的墨，把时辰写上封条。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "封讫。今夜藏于账房铁柜，明日辰时开箱前再启一次。"
    "晏文昭退开半步，短杖拿回手里，目光还停在封条上。"
    "第七页没有在盒里，皮筒贴在他内袋，贴身时能隔着布摸到那道硬边。"
    $ vn3_focus("peili", "angry")  # asset-inject:focus
    peili "晏领队，厅外还有七个人等着问话。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "让他们问。"
    "裴砺卸下背上的包，厚帆布卷靠墙根搁好，人那份压在最底下，免得挨潮。"
    "晏文昭翻过纸盒看了看底，确认结实，才把盒子推到皇甫承宇手边。"
    "烛芯在长案上爆了一下，祝明礼提笔把账册边角的位置记号又描了一遍。"
    "皇甫承宇摘了手套，把卷宗夹按角对齐，凑近烛光。"
    "祝明礼搬了条凳过去，本子贴在胸口，先称了一句各位。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "皇甫先生念到哪一页，我就记到哪一页。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "从前页起。"
    "前六页一页一页翻过，都是田庄、货栈、铺面的条款，落款处押着老主家的印。"
    "皇甫承宇念一句，停半息，等祝明礼的笔追上来。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "第三页，东货栈六成，交割以到达为凭。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "记下了，印文我描了轮廓。"
    "裴砺靠在门边，短棍横在膝上，眼睛盯着门缝外的院子。"
    "金诚坐在背风的墙角，钱袋贴身，指头把账串拨过去一颗。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "银钱今天走了三笔，各位心里有个数就行。"
    "傅敬堂坐在火塘边，把柴一根一根码齐，铜烟杆横在膝头，不点火。"
    "骆鸣推门进来，顺风位站了一下，鼻尖动了两下才开口。"
    $ vn3_focus("luoming", "angry")  # asset-inject:focus
    luoming "院里没人，风向朝北，我守后墙。"
    "他又退出去，皮哨揣回怀里。"
    "皇甫承宇翻到第七页之前，先看了一眼纸角的折痕。"
    "折痕比前六页深，纸色也旧一层。"
    "他翻开，看了很久，没有念。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "这一页没有条款。"
    "他侧过纸面，让烛光照到每一处。"
    "纸面上整页空白，只在纸角压着一圈浅淡的水印压痕，没有落一字。"
    call vn9_cg_mount_cg02  # CG 挂载: cg02
    "他在纸角那圈压痕上停了停，没念出声。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "压痕不在条款里，先原样封存。"
    "祝明礼的笔停在账册上，没有落下去。"
    "他凑近纸面，看了一遍，又看了一遍折痕。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "这页与前六页，口径对不上。"
    "这一页跟前六页不一样，纸面空白，只剩纸角压痕。"
    "火塘里一根柴断了，傅敬堂把断柴挪到边上，没有抬头。"
    $ vn3_focus("fujingtang", "sad")  # asset-inject:focus
    fujingtang "老爷当年……"
    "傅敬堂停在那里，喉咙里应了一声，后半句咽了回去。"
    "金诚把账串拨回去一颗，指腹在串绳上压住。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "没有条款的纸，不能算抵股。"
    "皇甫承宇把纸面转向他，手没松开。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "它不在产业卷宗里，我按空白页压痕记。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "空白页没有价。"
    "这句没人接。"
    "裴砺在门边换了一下站姿，脊背往门缝那边挪了半步。"
    $ vn3_focus("peili", "sad")  # asset-inject:focus
    peili "看完压痕，我记位置。"
    "皇甫承宇没描压痕，把纸折回原样，合进卷宗夹。"
    "晏文昭从门口那侧进来，站到长案边上，目光落在卷宗夹的夹缝上。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "第七页在我这里。"
    "他从内袋把皮筒取出来，放在案上，手按住筒口。"
    "火塘边的傅敬堂抬起头，左爪把旧皮囊往身侧拢了拢。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "晏领队，这份纸，三十年前我也……"
    "半句又停住，铜烟杆在膝头转了半圈。"
    "晏文昭等他说完，见他不再开口，才把视线收回皮筒。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "压痕照查，纸的事到了再议。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "账册上这一页，我先空着记号。"
    "烛芯又爆了一下，祝明礼把那处空行描了个方框。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "空白页压痕这一处，按见证附记留档。"
    "他说完，屋里没人应声。"
    "裴砺把短棍在膝上横正；金诚低头把账串收进袖口。"
    "晏文昭把皮筒收回内袋，贴身按牢。"
    "傅敬堂起身，把码齐的柴又往火塘边推了半寸。"
    "长案上，卷宗夹合着，第七页的折痕从夹缝里露出一线。"
    "祝明礼在那行空方框旁边，添了小字，附句，待到再议。"
    "火塘的火压低了，傅敬堂坐回去，铜烟杆还在膝头。"
    "裴砺看向门外，院子里的风声过了一阵，又停了。"
    "祝明礼吹干墨迹，把账册合上，压进文书夹底下。"
    "晏文昭从内袋取出皮筒，解了绳结，把第七页摊上长案。"
    "他把这页抚平，推到案子中间。"
    "祝明礼擦过手，把账册挪到左手边，凑近那页。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "我看一炷香，看完报数。"
    "他把纸页举到火塘的光下，笔搁在墨迹未干的方框旁。"
    "正面一片空白，只有纸角那圈水印压痕，字迹是从纸背顶出来的。"
    "他翻过纸背，又翻回正面，来回两遍。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "正面只这些，压痕看不出走向。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "翻回去。"
    "祝明礼把纸翻到背面，白纸上一片空白。"
    "他翻到纸背，顺着摸过去。"
    "摸到中段，手指停住，那里有细密凹痕。"
    "他凑得更近，鼻尖几乎贴上纸面。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "背面写过字，顶出来的。"
    "皇甫承宇摘下手套，走过来，指尖点在案沿。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "先记凹痕的位置，再议内容。"
    "祝明礼应了一声，把纸平放，铅笔在指间倒了个头。"
    "他用笔尖顺着凹痕的走向虚描，不落墨在纸上。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "两行，起头在纸背右上，往左下斜。"
    "第二行短，末尾有一处叠笔，笔画压得深。"
    "他把凹痕的方位、行数、深浅逐条报出，报数先于看法。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "长行约十四字，短行约五字，叠笔在末一字。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "记下来，原纸不动。"
    "祝明礼翻开账册找到夹页，先用铅笔打格。"
    "他照着抄，长行画一条线，短行画第二条。"
    "叠笔处，他画了一个实心点，在旁边添了小字。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "正面纸角在此行起头正对处，两面对得上。"
    "裴砺凑过来看了一眼，手背撑在案沿，没碰纸。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "拓得出来吗。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "纸太脆，拓一遍，凹痕会塌。"
    "裴砺直起身，退回门边，短棍又横回膝上。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "凹痕是原件形状，抄本是转述。"
    "祝明礼点头，在抄记末尾另起一行，写明据纸背凹痕转录。"
    "他吹干墨，合上账册，夹页边角折出一道窄边。"
    "晏文昭伸手，把第七页原纸接过去，对着火光又看了一眼正面。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "压痕走向，等查到再说。"
    "他把纸卷回皮筒，绳结绕紧。"
    "皮筒贴回内袋，他贴身按牢。"
    "祝明礼把文书夹重新压在账册底下，手在夹页窄边上停了停。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "位置记号我画在边角了，回头要翻，先翻边角。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "是，先记账，后翻页。"
    "火塘的火又矮了一截，傅敬堂把一根柴送进火心。"
    "祝明礼用袖口擦了铅笔头，三枝笔按长短排回耳后。"
    "账册边角那道窄边翘着，他按平了才罢手。"
    "晏文昭站在案尾，目光落在账册合缝上，没有再开口。"
    "裴砺在门边打了个哈欠，用手背压下去。"
    "院里的风又起了，门闩在槽里响了一声。"
    "祝明礼把账册和文书夹一起收进怀里，本子贴着胸口。"
    "案面上留着一点铅灰，几道铅笔划过的浅痕。"
    "他又扫一眼那页边角，记号压在窄边里，看不见。"
    "他把怀口按紧，退后半步，给晏文昭让出案前的地方。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "账册我收好了，边角那页随时能翻。"
    "晏文昭点头，转身走向里间的门，短杖点了一下门槛。"
    "火塘里一根柴塌下去，火星跳起又落。"
    "祝明礼抹平案上那点铅灰，掌心蹭过案面，蹭了两下。"
    "夹页贴着他心口收在怀里。"
    "里间的门在晏文昭身后合上，案上的油灯芯挑亮了一截。"
    "皇甫承宇把卷宗夹平放在案面右角，摘了手套翻开第一页。"
    "七页文书按顺序排开，页角对齐，他从第一页的签名看起。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "第一页，晏文昭，按文书看，签押齐整。"
    "他翻第二页，指尖在骑缝处停了停，纸边压痕对得上前页。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "第二页，祝明礼，骑缝一半在左，一半在本页，无缺。"
    "傅敬堂立在末位，背靠着墙根，铜烟杆横在掌心，没有点火。"
    "皇甫承宇念到第三页的产业，西厢货栈，再折向北面的旧窖。"
    "傅敬堂听见黑水窖三个字，左爪在烟杆上蜷起，指节压出一道白。"
    "他应了一声，声音很低，尾音落在墙根，没有人接。"
    "皇甫承宇翻页的手没有停，第四页、第五页，一页页对过签押与压痕。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "第六页，裴砺，骑缝无缺，按文书看，前六页可装订。"
    "他把前六页叠齐，四角对好，暂时搁在夹板右侧。"
    "晏文昭从内袋取出皮筒，拔开筒口，把第七页抽出来平铺在案上。"
    "他把第七页的骑缝对齐前六页末页的边。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "顺序我再数一遍。"
    "他从第一页起，一页一页用指背点过去，点到第七页停下。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "七页，全在。"
    "他把第七页举到灯下照了照，旧折压得很深。"
    "第七页仍卷起收回皮筒，皮筒贴回内袋，他按了按袋口。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "压痕照这一页查，偏处到时再定。"
    "傅敬堂听着，左爪又蜷了一下，烟杆在掌心转了半圈。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "老爷当年，也是从西厢走的。"
    "他停在半句上，没有往下说，只把烟杆换到右手。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "傅老，西厢那处若暗，我让裴砺先探。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "……是。"
    "火塘里的柴又塌了一根，傅敬堂弯腰，把倒的柴一根根码齐。"
    "金诚站在门边，背靠着门框，钱袋从怀里掏出来搁在掌上。"
    "账串挂在腕上，他一枚一枚拨过去，又倒回数了一遍。"
    "钱袋口翻开来，里面露出半张旧账的纸角，他抽出那张对折的旧账。"
    "旧账上的字迹淡了，三笔银钱的数目旁各压着一道指甲划的痕。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "付过的三笔，都在。"
    "他把旧账折回原折线，塞回钱袋，袋口用绳缠了两圈。"
    "钱袋贴身收回怀里，腕上的账串又拨了一下，停在末珠上。"
    $ vn3_focus("jincheng", "serious")  # asset-inject:focus
    jincheng "先生的笔录若能装订，我这边的账也一并落名。"
    "皇甫承宇翻开卷宗夹的空页，硬笔蘸墨，先吹了吹笔尖。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "装订前须七页齐、见证齐。见证格式我后日备好。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "落名那日，我在场。"
    "晏文昭立在案前，短杖横握，目光落在那叠齐的前六页上。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "七页齐了，就等明礼的账册合上。"
    "傅敬堂码完最后一根柴，直起身，左爪垂在身侧，指节慢慢松开。"
    "门边灯影里，金诚的账串垂着不动，末珠贴在腕骨上。"
    "案上油灯结了个灯花，皇甫承宇用笔杆拨掉，火光又稳了一截。"
    "账房里只剩一盏油灯，窗纸外风声压着檐角过。"
    "账册摊在案角，祝明礼把本子贴着胸口那侧压平。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "先报数。银钱余项，我念一笔，金爷对一笔。"
    "金诚把账串从腕上褪下来，搁在案沿，先数了一遍串珠。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "念。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "抵股划销两笔，补给压价一笔，搬箱雇工一笔。"
    "金诚指甲压着串珠逐颗拨过去，拨到末尾停住。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "四笔对。搬箱那笔，工价高了两成。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "高燥处只有一户肯出工。这个价，我记的是实付。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "实付就实付。账要留痕。"
    "祝明礼擦了擦指尖，换左手执笔，把四笔抄进边角。"
    "皇甫承宇翻到卷宗夹的夹页，纸角对齐案沿。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "账册合上之前，抵股草约须与账对平。"
    "金诚把草约抽出来，摊开，划销线上一道指甲压过的旧痕。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "划销两笔，都在。先生要验哪一笔。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "第三段补录那笔。日期对上即可。"
    "祝明礼凑近，念了草约上的日期，又翻账册同页。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "同日。平了。"
    "皇甫承宇戴上手套，硬笔落字，写完吹干墨，才把纸推回案心。"
    "晏文昭立在门侧，短杖换到左手，右手掀开衣襟按了按内袋。"
    "皮筒贴在里侧，隔着布能摸到筒口的硬边。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "对完账，说压痕。"
    "金诚抬眼，账串收回腕上。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "压痕牵涉到我的钱。我听。"
    "晏文昭取出皮筒，抽出那页折过角的纸，摊在灯下。"
    "他先看纸角的折痕，第七道的折角比其余几道深。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "正位压在纸角，偏处压痕朝里间。皮筒背面还有一行，明礼念过一遍。"
    "祝明礼把读图凑到灯前，指腹顺着折痕抚了一遍。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "背面那行墨淡，先生定性过，算附注，不算改压痕。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "附注不影响正位成立。但偏处若查，须另落一笔。"
    "金诚拨了一颗串珠。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "另落一笔，钱谁出。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "查到里间再定。我不预付没查的房。"
    "金诚盯着他，半晌，把账串往下压了半寸。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "记一笔：夹道待议。"
    "门帘掀起一角，裴砺卸下背上的包，先把包里的人扶稳，才直腰。"
    "骆鸣跟在后面进来，顺风那侧的肩先缩了一下，鼻尖动了动。"
    $ vn3_focus("luoming", "sad")  # asset-inject:focus
    luoming "外面风向转了，明早查里间，得赶在起风前到廊口。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "风多大。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "现在小。后半夜起，方位北，我估两炷香内到廊口。"
    "裴砺把包袱靠墙放好，勒肩的旧痕在灯下泛白。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "晏领队，定不走正位。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "不走。七页齐了，人得齐着到。"
    "白金明提着药箱进来，先蹲下开箱，点数纱布卷，再抬头。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "明礼右手，换药了，受限三成。夹板再带两日。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "账我左手写得慢些，今晚能合上。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "慢不碍事。别撑。"
    "傅敬堂在火塘边，把散柴一根根码齐，铜烟杆横在膝上，没点火。"
    "晏文昭把方位纸折回原折痕，收回皮筒，筒口朝里放进内袋。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "傅老，三十年前西厢那处，封了几处。"
    "傅敬堂的左爪停在柴堆上，慢慢收拢。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "两处。封了的两处，绕墙根能过。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "墙根多宽。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "……一步半。背风，尘薄。"
    "裴砺看了晏文昭一眼，没接话，把短棍换到顺手那侧。"
    "骆鸣掏出辨味小本，记了一行风向，本子合上塞回怀里。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "一步半，我打头。皮哨两声是平安，跟上别停。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "绳。"
    "骆鸣把麻绳卷解下来，抛过去，裴砺单手接住，掂了掂分量。"
    "火塘里新添的柴接上火星，傅敬堂又把最上一根柴往左挪了半指。"
    "晏文昭的短杖拄在案边，杖头离案腿一寸，没碰。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "后半夜起，骆鸣打头，裴砺押尾。傅老认方位，走第三位。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "收到。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "收到。"
    "金诚收拢草约，折痕对齐，指腹压过那道划销线。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "银钱明早结清今夜的。工头那头，加的价我认。"
    "祝明礼补完账册边角的位置记号，铅笔搁回笔槽，三枝数了一遍。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "账册明早合上。合上之后，七页就齐了。"
    "皇甫承宇把卷宗夹的角对齐，扣上皮带扣，夹子立着靠在案腿旁。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "我后日把见证格式备好。装订那日，一个都不能少。"
    "晏文昭掀衣襟按了一下内袋，皮筒还在，筒口的硬边隔着布硌着掌心。"
    "火塘的柴烧到中段，傅敬堂把铜烟杆收进旧皮囊，皮囊口没有系绳。"
    "骆鸣走到门边，推开一条缝，穿堂风灌进来，灯焰偏了一下又直。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "风起了。比估的早。"
    "裴砺把麻绳卷挂上肩，背带勒进旧痕里，换了左肩。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "晏领队，提前查。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "提前查。叫醒的按逆序来，明礼最后。"
    "骆鸣先出屋，裴砺拎起箱笼压在队尾，门帘落下，风声又被隔在外面。"
    jump vn9_ch02

label vn9_ch01_a:
    jump vn9_ch02

label vn9_ch01_b:
    jump vn9_ch02

label vn9_ch01_c:
    jump vn9_ch02

# ---------- Ch02 ----------
label vn9_ch02:
    $ vn3_bgm("emotional", fade=0.6)
    scene bg vn9_lv_suo_jiu_dang_ku  # asset-inject:bg
    # CG: CG03（相符 · 照挂）
    "皇甫承宇把笔录吹干，合上，按角对齐，塞进卷宗夹最里层。"
    call vn9_cg_mount_cg03  # CG 挂载: cg03
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "按文书看，进库房前验一遍人数。"
    "祝明礼贴着墙数，指头在本子上点了一下。"
    if WIRE_QA:
        $ renpy.pause(1.0, hard=True)
        $ _wire_shot("ch02_head.png")
    $ vn3_focus("zhumingli", "angry")  # asset-inject:focus
    zhumingli "各位，八人，齐全。"
    "晏文昭把皮筒贴进内袋，隔衣按了一下。"
    $ vn3_focus("yanwenzhao", "angry")  # asset-inject:focus
    yanwenzhao "走。"
    "库房区的门都上着锁，风从夹道灌进来，把封条吹得贴门。"
    "骆鸣先入夹道，顺风站到廊下高处，鼻尖动了两下。"
    $ vn3_focus("luoming", "angry")  # asset-inject:focus
    luoming "里间，六十步，无人。"
    "裴砺卸下背上的包，先扶傅敬堂过门槛，再把包甩回肩上。"
    $ vn3_focus("peili", "angry")  # asset-inject:focus
    peili "队形。傅老中间。"
    "傅敬堂左手攥着旧皮囊，步子轻，落在线的左侧。"
    "金诚把钱袋往怀里压了压，跟在傅老身后半步。"
    $ vn3_focus("jincheng", "angry")  # asset-inject:focus
    jincheng "宅内脚钱付过了。库房再有一笔，我看着。"
    "祝明礼走在金诚旁边，本子贴着胸口，边角上画了个记号。"
    $ vn3_focus("zhumingli", "sad")  # asset-inject:focus
    zhumingli "文书夹在我这里。内院查验，我递。"
    "白医生背药箱，膝先顶了顶箱盖，确认扣死。"
    $ vn3_focus("baijingming", "angry")  # asset-inject:focus
    baijingming "箱内点过数。夜里值守，谁头晕先说，不硬扛。"
    "皇甫承宇走在队中，尾尖压住包带，卷宗夹抱在臂弯里。"
    "晏文昭压在队尾，短杖点地，一步一步隔出距离。"
    "夹道尽头是一排库房，砖地上有旧拖痕，痕里积着昨夜的灰。"
    "骆鸣蹲下，指背贴了贴拖痕里的灰。"
    $ vn3_focus("luoming", "sad")  # asset-inject:focus
    luoming "东，二十步，廊下有库房门。门前的地是实的。"
    $ vn3_focus("peili", "sad")  # asset-inject:focus
    peili "暗处的地方，我先试。"
    "裴砺从腰后摸出短棍，掂了掂。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "裴砺，廊下那一段，我带麻绳。"
    "骆鸣拍拍腰间的绳卷，麻绳结扣朝外。"
    "金诚把账串从腕上撸下来，数了一遍，又撸回去。"
    $ vn3_focus("jincheng", "sad")  # asset-inject:focus
    jincheng "过廊不花钱。过院有脚钱。两笔分开记。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "金爷，两笔我都先记空格，回头填实数。"
    "晏文昭停在头一间库房门前，短杖点了点门牌。"
    $ vn3_focus("yanwenzhao", "sad")  # asset-inject:focus
    yanwenzhao "过了这道门，宅外的话就不作数了。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "此处起，行迹以账册与笔录为准。"
    "祝明礼翻开账册，铅笔在门牌那一页落下当日的位置记号。"
    "傅敬堂走到库房门旁，左爪贴上去，顺着门缝摸了一圈。"
    $ vn3_focus("fujingtang", "angry")  # asset-inject:focus
    fujingtang "三十年前，这扇门在廊右边。"
    "他停了半句，低头看自己的爪。"
    "裴砺把傅老的皮囊接过来，换到自己右肩，背带勒痕压在旧印上。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "傅老，廊上风大，走里侧。"
    "傅敬堂应了一声，抬脚跟上。"
    "廊尽头有一处空库房，隔墙塌了半边，炭盆的黑痕还在。"
    "骆鸣站上高凳，耳朵贴住领口，听了一阵。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "西面，四十步，无味。风从东北来。"
    "他在辨味小本上写下风向，笔停了停，又补一个记号。"
    "裴砺卸包，把包放在背风的墙根下，人先靠着坐下。"
    "晏文昭把皮筒从内袋取出来，放在膝上，看了一眼，又放回去。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "歇一刻。夜里不歇。"
    "金诚找到墙角最挡风的位置，钱袋贴身，坐下来。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "干粮各吃各的。水，后半夜见着缸再省。"
    "祝明礼数了数干粮，在本子上记下份数。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "八份，半块起。明晚补。"
    "白医生把药箱放在腿边，掀开箱盖，先点数。"
    $ vn3_focus("baijingming", "sad")  # asset-inject:focus
    baijingming "夹板一份，纱布两卷，抗感染药剩两份。今晚不省，明天再说。"
    "傅敬堂蹲到炭盆边，把散落的柴一根根码齐，没有点火。"
    "铜烟杆在他指间转了半圈，没放进嘴里。"
    $ vn3_focus("fujingtang", "sad")  # asset-inject:focus
    fujingtang "这里以前有碗。灶台左边。"
    "他停了半句，往灶台那边看了一眼，没走过去。"
    "皇甫承宇倚着墙翻卷宗夹，先吹干上一页的墨。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "今夜起每到一处库房，我补一行笔录。晏领队，届时请您过目。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "好。"
    "晏文昭站起身，短杖在炭盆黑痕上划了一道。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "一刻到了。骆鸣，头前。"
    "骆鸣从高凳下来，绳卷在腰上颠了一下。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "东北，廊下尽头。我先走两百步，哨两声。"
    "他两指含住皮哨，先试了一个气音。"
    "裴砺把包甩上肩，短棍换到左手，右手空出来扶人。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "起。傅老第一，明礼跟着。"
    "祝明礼把本子塞回怀里，铅笔咬在指间别了别。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "文书在我怀口。过廊之前不再开本。"
    "队尾的晏文昭回头看了一眼库房门的方向，看不见了，才迈步。"
    "皮筒在内袋里贴着胸口，随脚步一颠一颠。"
    "傅敬堂走在最前靠里的一侧，左爪攥着旧皮囊，脚步偏左半掌。"
    "金诚把账串从腕上捋下来，一枚一枚捻到头，又捻回去。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "八双脚，一夜站累一层。这钱得花在刀刃上。"
    "傅敬堂在廊下蹲下，左爪探进暗处，摸了摸地面。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "地潮，踩里侧。三十年前这里塌过一只箱笼。"
    "骆鸣两声哨从廊上传下来，尾音压得很短。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "过。"
    "裴砺先探步，试了三块地砖，回身伸手。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "傅老，抓腕。"
    "傅敬堂踩着他点过的地砖过去，落脚偏左，潮气沾到裤脚。"
    "祝明礼抱着账册过廊，怀口用带子扎紧了。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "我的文书夹潮不得，先过去了再核对。"
    "金诚最后一个过，出廊先甩了甩脚，再低头看鞋帮。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "这双靴子记我账上，回来按趟次折价。"
    "皇甫承宇站在一块干砖上，卷宗夹捧在胸口，尾尖压住包带。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "过廊这一步，须有人见证时辰。"
    "他摘下手套，翻开夹页，硬笔在纸角落了一行小字。"
    $ vn3_focus("huangfuchengyu", "angry")  # asset-inject:focus
    huangfuchengyu "申时二刻，宅院外廊。到了内院，这一笔才算数。"
    "晏文昭从队尾上来，鞋底在砖上磕了磕灰。"
    "祝明礼在布上摊开文书夹，凑到最近，指头点着一行。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "四张文书，同房同目的，门验的时候得一口同声。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "同声可以，脚钱也算四份的。"
    "白金明在队中把药箱换到左手，掌垫按了按箱盖。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "过了廊，夜里潮气重。纱布得挪到箱盖上层。"
    "他开箱先点数，药瓶从大到小排了一遍，绷带咬着一头卷紧。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "箱不离我，人离箱三步以内。"
    "裴砺回头扫了一眼队形，短棍往腰后一插。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "骆鸣前，傅老，明礼三，药箱居中，金爷跟药箱，皇甫先生再后，我收尾，晏领队压后。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "廊上风口，裴砺把背挡住。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "知道。"
    "傅敬堂摸了摸墙边的界牌残座，砖缝里抠出一点碎屑，捻了捻。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "三十年前，这桩子还立着。再往北，就不认得了。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "傅老只需认到认得的那一段。之后的，按文书看，交给图。"
    "祝明礼把文书夹收回怀口，带子又扎了一道。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "钱和文书都在我身上。夜里值守，守在我外侧。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "钱的事，账串不离腕。"
    "金诚把腕上的串又绕了一圈，钱袋按进贴身衣襟。"
    "晏文昭走到傅敬堂身侧半步的位置，没再往前。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "傅老，偏左就偏左，我跟在你影子右边。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "……哎。"
    "风从廊上下来，裴砺往风口挪了两步，脊背横过来。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "起。"
    "队伍重新排开，骆鸣先走两百步，哨音在风里断了两次，又续上。"
    "队伍停在库房区的门牌旁，骆鸣从廊上退回来，鼻尖朝北抽了两下。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "里间三十步无烟，风向偏东。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "先报数。"
    "金诚解开腕上的账串，木牌一枚一枚捋到掌心。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "垫付银钱，人头八份，草料两份，共七十贯整。"
    "他把串子举到齐眉，让每个人都能看清牌数。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "宅内支取，一笔一牌，封册对总账。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "七十贯背在你身上。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "在我身上，也在账上。"
    "祝明礼数钱前先在裤腿上擦了指，接过来又数了一遍，八十一枚木牌，不少。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "七十贯对上了。我按日记账，每晚报余数。"
    "金诚把账串重新绕回手腕，绕了两圈，扣死。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "垫付数目需有凭据。记账的留底，出资人留牌，两讫。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "先生，我留纸底，金爷留串，各执一半。"
    "皇甫承宇翻开卷宗夹，纸角对齐，落一行字，吹干墨才合上。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "房号。"
    "晏文昭从内袋取出皮筒，抽出文书，翻到折痕最重的那一角。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "七间，一间一号房。明礼抄进账册。"
    "祝明礼凑到最近，铅笔先在账册边角画了个位置记号。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "我抄正文，夹页收藏本。原页还归晏领队。"
    "晏文昭把纸页一张张递过去，每递一张，报一句房号。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "西厢。回映架。泉记外柜。"
    "祝明礼笔下不停，抄完一页，夹进账册后缝，再接下一页。"
    "第七页抄完，他把夹页压平，账册合上，贴回胸前。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "七页齐了。原页请晏领队收好。"
    "晏文昭把纸卷回皮筒，塞进内袋，手掌在外衣上按了一下。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "抄本与原本核对无误，落一笔。"
    "他又翻开夹页补一行，吹干，合上。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "行李。几担。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "我报担数。药箱一担，归白医生。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "药箱连夹板，一担，我自己背。开箱点数，不假手。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "文书匣一担，归先生。粮袋两担，架抬。炊具杂项一担，架抬。"
    "皇甫承宇把卷宗匣的锁扣按了一下，尾尖压住提带。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "文书匣不离身，架不抬。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "那架抬改为粮两担、杂一担。各人随身包袱自负。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "我和傅老的双份。"
    "裴砺把厚帆布背带勒上肩，先拎过傅敬堂那只旧皮囊，放自己包顶。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "裴砺，皮囊轻。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "轻也给我。"
    "傅敬堂低头应了一声，左爪把铜烟杆往腰带里塞紧了些。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "小本和哨在身上，麻绳卷挂包侧，不算担。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "钱袋和账串在我身上，不入担。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "账册、文书夹、铅笔三枝，随身。合计行李十一担，两架抬三担，八担人分。"
    "晏文昭点了一遍人头，指头在短杖上敲了四下。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "十一担，对。"
    "裴砺逐包过手，掂一遍，把最沉的两袋调到架一侧，肩绳绕短。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "起。前队骆鸣，中队架，后队我。"
    "队伍挪动，门牌留在身后，骆鸣的哨音先起，两声，断了，又续上。"
    "祝明礼走在架侧，走几步摸一次怀口，账册的硬角硌着掌心。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "第一笔，进宅，垫付七十贯在册。"
    "金诚跟在架后，腕上的串随步子响，他伸手按住，不响了。"
    "骆鸣在廊口停下，鼻尖朝风方向动了动，抬手压了压。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "西北风，过道窄，二十步内有烟。"
    "裴砺上前半步，短棍横在腰侧，先看廊，再看架的绳结。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "几处烟。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "一处，散的，不像灶。"
    "晏文昭走到队尾位置，皮筒贴着内袋，走了几步用手按一次。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "绕。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "绕多久。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "半日。"
    "队伍折向廊下，碎石垫脚，箱笼底打了两次滑，裴砺伸手按住抬架。"
    "金诚取下腕上账串塞进怀里，钱袋绳在指上绕了一圈。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "绕廊半天，草料多耗一份。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "记上。"
    "祝明礼贴着架走，本子翻开，铅笔头在纸上蹭出短线。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "草料折价四百文，先记在垫付栏。"
    "傅敬堂走在白金明前头，左爪搭在旧皮囊上，步子拣着砖缝落。"
    "他停在一只半人高的柜前，爪心贴上去，摸了一遍缝。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "三十年前，这块砖，在廊的右手边。"
    "白金明放缓步子，药箱换到另一肩。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "傅老，歇一口。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "不歇，过了这段，前面有缸。"
    "傅敬堂收回爪，皮囊往左挪了挪，继续走。"
    "廊道尽处有水声，骆鸣先到缸边，蹲下，把耳朵朝里间方向偏了偏。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "水只半缸，底是砖，能提。"
    "裴砺捡起一块瓦片扔进缸里，潮气矮，听了一声闷响。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "架抬减半，两趟过。"
    "卸架，人先过，裴砺在外间站位，短棍点地探平，一步一步挪。"
    "祝明礼把账册举过头顶，文书夹咬在牙间，过到廊那头才取下来。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "账册湿了角，回头晾。"
    "皇甫承宇最后过，卷宗夹顶在肩上，裤脚挽到膝，落地声压得很轻。"
    "到廊那头他放下夹子，抽出笔录，吹了吹没沾上的潮气。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "过廊点当记坐标，晏领队，此处房名有无。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "无。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "那么记砖数，记潮位，记风向，我落笔。"
    "晏文昭点头，从内袋取出皮筒，抽出第七页，翻到背面看了看折痕，又卷回去。"
    "傅敬堂站在缸边没动，望着里间，铜烟杆握在手里，没点火。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "里间三道，原来有门。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "现在呢。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "门，没看，不敢说。"
    "裴砺重新捆架，背带在肩上勒出一道红痕，他换了换肩，绳子收紧。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "起。天黑前找背风处值守。"
    "队伍再动，骆鸣哨音两声，短，脆，廊后一块黑石记入了他的小本。"
    "金诚走在架后，指头把怀里的钱袋按了按，绳子又缠了一圈。"
    "暮色下来时，廊上有了背风的角落，裴砺先探，短棍敲了两处地皮。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "此地，炭盆靠里，箱笼搁外口。"
    "傅敬堂蹲进角落，把捡来的柴一根一根码齐，火折子擦了三下才着。"
    "白金明开药箱，先点数，纱布两卷，药瓶七个，按大小排回原位。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "今日无人挂彩，箱里的数没动。"
    "祝明礼凑着火光对本子，把过廊的坐标念给皇甫承宇。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "砖数十一，潮位及踝，风向西北。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "与我录的一致，落印吧。"
    "印泥盒打开，皇甫承宇的硬笔悬了一下，先吹干再落字。"
    "晏文昭坐在火光外圈，皮筒取出来，横在膝上，看了一会儿，又放回内袋。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "明礼，明日的口粮，按八人份算还是多留一份。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "账上按八份，金爷那份也在。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "我出钱，我的份留着，不必省。"
    "骆鸣从高处下来，皮哨塞回怀里，在火边摊开小本记风向。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "夜里风转北，后半夜会更冷，箱笼得加毡。"
    "裴砺解下自己的毡，盖到箱笼上，背带勒痕处蹭到毡边，他咧了一下嘴，没出声。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "后半夜我守前班。"
    "傅敬堂把火塘的柴又码齐一遍，左爪在火边烤了烤，蜷着，没伸直。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "过廊那段，潮气跟三十年前不一样了。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "哪里不一样。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "潮，变淡了。"
    "晏文昭没接话，往火里添了一根柴。"
    "火光矮下去半寸，又稳住，骆鸣的哨音在换岗前响了两声，很短。"
    "祝明礼把账册立在火边，湿角朝外，翻到垫付那一页压了块镇纸。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "草料四百文，在页脚，明日再核一遍。"
    "金诚把账串取出来，就着火光数了一遍串上的结，数目对上，收回去。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "结数不错。"
    "皇甫承宇把笔录按角对齐，收进卷宗夹，尾尖压住包带，靠着石壁闭了眼。"
    "裴砺起身上哨，短棍换到右手，走过骆鸣身边时拍了拍他的肩。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "后半夜风向变了叫我。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "嗯。"
    "傅敬堂从旧皮囊里摸出那张文书残片，就火光看了一眼，又攥回左爪。"
    "晏文昭看了他一眼，没说话，把半块干粮掰了一半递过去。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "多谢晏领队。"
    "傅敬堂接了，慢嚼，铜烟杆横在膝上。"
    "火塘里一根柴烧断了，塌下去，火星溅起又落。"
    "白金明把药箱扣好，膝离开箱盖，靠墙一侧坐下，闭眼。"
    "骆鸣上了高处，耳朵贴住领口，风声里只留着箱笼偶尔碰一下的响。"
    "晏文昭最后一个合眼，皮筒的位置他伸手确认了一次，才靠上背囊。"
    "火光压成一小圈，角落里只剩呼吸声和火塘偶尔的一声轻爆。"
    "祝明礼睡前把铅笔三枝数了一遍，都别回耳后，账册的硬角贴着胸口。"
    "火塘的火在下半夜塌成一堆红炭。"
    "晏文昭醒来时天没亮透，东边窗纸一线灰白。"
    "他先伸手进内袋，皮筒还在，筒身的凉透过布料贴着指节。"
    "他坐起身扫了一圈，八个人都在。"
    "白金明已经蹲在架旁，手背贴箱笼的凉，停了三息才收回。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "箱笼没事，昨夜受潮的机会不大。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "走之前我再点一回药箱。"
    "金诚蹲在背风的墙根后面，钱袋解开，铜钱码在膝上数了两遍，一枚不少。"
    "他把钱串收紧，账串在腕上拨过一格，没说话。"
    "祝明礼坐在原地翻账册，铅笔头在纸角点了个记号，又抬头看窗纸。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "过这段窗纸后夹道该分岔，我先报，昨夜定的偏处还剩十一间。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "文书夹在我这里，到门洞再拆封。"
    "皇甫承宇正把卷宗夹的四个角挨个对齐，尾尖压住包带。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "过了门洞才算进入可主张的那一段。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "到门洞后我要做一次笔录，诸位留一步。"
    "傅敬堂把火塘的炭用脚拨散，柴头一根根捡起，码进墙缝里压好。"
    "他压完最后一根，直身时左手抖了一下，残片的旧皮囊口被那爪带开一条缝。"
    "他停住，用右手把囊口的绳重新缠了两圈，缠得很慢。"
    "骆鸣从高处下来，鼻尖先动了两下，才开口。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "下风没动静，风向转了，偏北。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "上廊走东夹道，避开风口，约二十步。"
    "他在辨味小本上划了一道，把小本塞回贴胸的口袋。"
    "裴砺蹲下解自己的背带，把架抬的货先扶稳，人才卸包。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "人先动身，货我来。"
    "他把厚帆布背带勒上肩，勒痕在旧衣下压出一道印。"
    "晏文昭从内袋取出皮筒，抽纸，先看纸角的折痕，再展开到第七页。"
    "他的指腹在第七页停了一停，沿折痕压平，卷回，贴回内袋。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "走。东廊。"
    "队尾是他的位置，他等前面七个人都过第一道门框，才抬脚。"
    "东廊的地砖返了潮，祝明礼脚下打了个滑，一只手撑住墙面。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "踩我的印。"
    "裴砺回头，放慢半步，把大步拆成短步，印子一个一个踩出来。"
    "祝明礼照着他的印走，账册换到左臂夹紧，右手空出来扶墙。"
    "傅敬堂走在中段，摸到一处夹墙就停一下，指头顺着凹凸的砖缝摸过去。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "这里……三十年前有人凿过一级。"
    "他没说完，只应了一声自己，继续走。"
    "骆鸣在廊顶停住，耳朵贴住领口，随后两声短哨。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "平安。门洞在下廊，约三十步。"
    "下廊的砖比石头软，箱笼的底磕下去半寸，裴砺牵着肩绳走在架头前。"
    "白金明盯着裴砺的肩看了几步。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "裴砺，昨夜到今早，你右肩没换过力。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "到了门洞停一停，我给你看背带那道痕。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "走完这段再说。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "段和段之间没有分别，痕不会等你走完。"
    "裴砺没接话，肩绳在掌心换了一道，掌垫压得更实。"
    "金诚从队中段赶上来，走在晏文昭斜前两步的位置。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "晏领队，过门洞之后，补给要补两天的量。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "价我压过了，一个铜子都不多。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "按位次走。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "按路走也要吃饭。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "到了门洞再说。"
    "金诚把账串拨了一格，退回自己原来的位置，没再开口。"
    "二十步走完，廊脚摊开一片旧地砖，两条夹道在墙尾分开，一明一暗。"
    "祝明礼凑到最近的缸边，把文书夹拆封，纸摊在膝上对夹道比了比。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "走明的那条。账册和文书都对着，墙色也和记号一致。"
    "皇甫承宇摘了手套，翻开卷宗夹的印泥盒，摆正。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "笔录现在做。过门洞，时辰、方位、墙色，我落三行。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "落字前各人看一遍口径，看完就签，不补话。"
    "他吹干墨，把笔录递出去，从裴砺开始，一人看完按一个指印。"
    "晏文昭最后一个按，指印落在纸角内侧，按得很平。"
    "皮筒没有出袋，他只隔着布料按了一下它的位置。"
    "白金明趁这个空把裴砺的背带卸下半边，翻起衣袖看那道勒痕。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "红肿，没破皮。药减一格，今天就够。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "背包换左肩，下午起。"
    "裴砺把背带勒回去，换肩的动作用了两个呼吸，货没离地。"
    "骆鸣沿暗夹道走了几步又折回来，鼻尖对着墙面停了停。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "暗夹道那头有烧过东西的味，两三天前的。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "不在我们这条线上。"
    "晏文昭听完，看了一眼明廊的走向，抬脚。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "不碰。走明的。"
    "傅敬堂在廊头捡起一块碎砖掂了掂，又放回原处。"
    "他跟着队尾的晏文昭进夹道，潮气没过脚踝，凉得他左爪蜷了一下。"
    "祝明礼在账册边角补了一个记号，铅笔别回耳后。"
    "八个人一架，沿着明廊往里走，潮气盖住了脚步。"
    "走出两百步，骆鸣回头望了一眼暗夹道那头，没吹哨。"
    "明廊在正午前拐过第一道弯，弯口的砖上刻着半截旧记号。"
    "傅敬堂停住，抬左爪，指头顺着刻痕描了一遍。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "这个记号，我认得。"
    "他收回爪，跟上队伍，没再回头看那块石头。"
    "晏文昭走在队尾，每过一道弯就伸手确认一次内袋的位置。"
    "正午的日头压下来，窗光的反光晃在他金色的毛上。"
    "他放稳步子，踩着前七个人的印子跟在后头。"
    "明廊继续往北，队伍的影子贴着墙线，拉长，又缩短。"
    "金诚在队中晃了晃水囊，听见半囊水响，把钱袋往贴身又按了按。"
    if WIRE_QA:
        $ renpy.pause(0.8, hard=True)
        $ _wire_shot("ch02_tail.png")
        $ renpy.quit()
    jump vn9_ch03

label vn9_ch02_a:
    jump vn9_ch03

label vn9_ch02_b:
    jump vn9_ch03

label vn9_ch02_c:
    jump vn9_ch03

# ---------- Ch03 ----------
label vn9_ch03:
    $ vn3_bgm("day")
    scene bg vn9_pian_ting  # asset-inject:bg
    # CG: CG04（图面与环境有差，靠正文圆）
    "晏文昭把皮筒塞进内袋，隔着衣料按实，封口压实。"
    "他走到饭厅门口，站定，回头看了一眼长桌。"
    "桌上碗筷摆成一列，灶膛封着，门环挂回原位。"
    call vn9_cg_mount_cg04  # CG 挂载: cg04
    $ vn3_focus("yanwenzhao", "angry")  # asset-inject:focus
    yanwenzhao "入座。"
    "骆鸣先到长桌一侧站定，鼻尖动了动，抬手指向菜盆。"
    $ vn3_focus("luoming", "angry")  # asset-inject:focus
    luoming "饭里无生味，先动筷。"
    "他解下皮哨，衔在嘴里试了一口，哨声没出，他收回去挂回脖子上。"
    "裴砺背最重的粮袋，帆布背带勒过肩，他拽了两下试松紧。"
    $ vn3_focus("peili", "angry")  # asset-inject:focus
    peili "外侧我来，谁离席我留意。"
    "他把短棍别进腰后，绑腿一圈一圈压平，靴跟在门槛上磕了磕。"
    "祝明礼把文书夹塞进账册的夹层，本子贴在胸前，绳子绕两圈打结。"
    $ vn3_focus("zhumingli", "angry")  # asset-inject:focus
    zhumingli "各位，账册与分例都在我这里，分饭我出头。"
    "他拿铅笔头在账册边角画了个记号，位置对着心口。"
    "皇甫承宇开卷宗夹，四角对齐，压条压上，再合拢。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "按文书看，进宅第一顿饭的位次与分例，笔录先落墨，顺序不变。"
    "他摘下手套塞进夹内袋，尾尖从包带里抽出来，贴回身侧。"
    "白金明蹲下开药箱，纱布卷三卷，药瓶七只，点数两遍，合盖落锁。"
    $ vn3_focus("baijingming", "angry")  # asset-inject:focus
    baijingming "药箱在桌边，取用先叫我。"
    "他把箱子提上左肩，右掌在箱底托了一下，掂过分量。"
    "金诚把账串绕腕两圈，钱袋解下来贴身收好，外衣系带压住。"
    $ vn3_focus("jincheng", "angry")  # asset-inject:focus
    jincheng "粮米两千二百六十文，袋里一千八，余数在明礼身上，我对串。"
    "他抬腕把账串贴着耳朵晃了一下，珠子声齐。"
    "傅敬堂背旧皮囊，左爪攥着铜烟杆，烟锅朝天，不装火。"
    "他进门前伸手摸了一下门框砖缝，指尖停了停，收回来。"
    $ vn3_focus("fujingtang", "angry")  # asset-inject:focus
    fujingtang "三十年前开饭，也是这个时辰。"
    "晏文昭站到桌首，短杖点了点地面。"
    $ vn3_focus("yanwenzhao", "sad")  # asset-inject:focus
    yanwenzhao "位次定死。骆鸣先坐一侧。明礼在我前，先生在我侧。白医生居中。金诚跟白医生。裴砺压外侧。"
    $ vn3_focus("peili", "sad")  # asset-inject:focus
    peili "收到。"
    $ vn3_focus("luoming", "sad")  # asset-inject:focus
    luoming "我闻菜味，先坐。"
    "骆鸣拉开长桌一侧的凳子，贴着墙根坐下。"
    "饭厅里长桌横摆，八副碗筷，主位空着，没人肯坐。"
    "晏文昭数到主位前，骆鸣停在席口，抬手向下压了压。"
    "他跟到席口，骆鸣指向主位。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "主位空着，不动，不像留给我们的。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "绕开主位。"
    "皇甫承宇翻开卷宗夹，抽出一页，就着窗沿的天光看纸角。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "位次不越主位，时限足余两时辰。"
    "祝明礼凑到最近，手指点在分例册上一处折痕。"
    $ vn3_focus("zhumingli", "sad")  # asset-inject:focus
    zhumingli "长桌靠墙这一列，宽够双人。"
    "晏文昭抬杖指向靠墙一列，众人转头，裴砺落在最外侧，回头望了一眼主位。"
    "靠墙一列窄，两边墙根有水渍。"
    "裴砺挪到外侧，用自己的背挡住穿堂风。"
    "祝明礼走得快，本子贴胸口，手指勾住绳子结。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "靠墙是缸台，再往里二十步是库房前街。"
    $ vn3_focus("jincheng", "sad")  # asset-inject:focus
    jincheng "份例要不要先拨，钱在我袋里。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "分例齐备，不必另拨，验讫即分。"
    "金诚抬腕，指甲把账串上空着的一格压了压，没出声。"
    "傅敬堂坐在白金明身侧，左爪的烟杆换了右手。"
    "路过缸台，他停了半步，看了一眼缸沿的旧记号，又坐。"
    $ vn3_focus("fujingtang", "sad")  # asset-inject:focus
    fujingtang "缸还是这口缸。"
    "没人接话，众人依次落座。"
    "骆鸣在二十步外的转角等，皮哨衔在嘴里，见人齐了才取下来。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "长桌那头有队，排了七八个碗，都在分。"
    "墙上的旧挂轴在风里摆，分饭的勺声一下一下传过来。"
    "祝明礼解绳子，账册取出来，分例册抽到最上层，铅笔咬在齿间。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "我出头分饭，皇甫先生跟在第二步。"
    "裴砺把背带勒紧一格，坐到外侧，短棍从腰后换到手里。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "分饭快些，别让人挑眼。"
    "众人在长桌前排开，晏文昭站在祝明礼身后半步，皮筒贴内袋，他隔着衣料又按了一下。"
    "勺声一下一下，数到第四下，轮到他们这一列了。"
    "祝明礼上前半步，分例册翻开，双手递过去。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "各位的份例都在，劳驾过目。"
    "管饭的仆役只在一旁分碟盛饭，一碟一碟数，指尖在碟沿压出一道浅痕。"
    "晏文昭站在后面，目光落在祝明礼翻页的手上，皮筒隔着衣料又被按了一下。"
    "八个人，分坐哪一席。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "靠墙，清点旧宅，册子上写明白了。"
    "仆役抬眼扫过队列，在傅敬堂的脸上停了一停。"
    "老的席，那边没热菜。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "份例够了，劳驾。"
    "勺落下来，一下，两下，祝明礼拢好分例册，朝仆役低了低头。"
    "皇甫承宇站在第二步，卷宗夹按角对齐抱在胸前，尾尖压住包带。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "开席即算开箱。"
    "金诚跟在队中，钱袋贴身，分饭时手上没停。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "开席了，银钱往后二十步二十步花。"
    "众人过了长桌，坐到靠墙一列，裴砺才把短棍收回腰后。"
    "粮袋抬上长桌，祝明礼按分例册一碟一碟对点，铅笔在册子边角记数目。"
    "骆鸣上了靠墙的高凳，站住，鼻尖动了两下，凑近粮袋口闻。"
    "皮哨响了两声，短，干净。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "粮味对得上，无潮气。"
    "晏文昭坐在外侧，回头望了一眼，主位已经缩成一道空席。"
    "墙边侧门窄，灰从两边压过来，粮袋拖痕只有浅浅一道。"
    "晏文昭停下，皮筒从内袋取出来，抽纸，先看纸角折痕。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "侧门这一列。"
    "祝明礼凑到最近，账册翻开，铅笔点在纸上。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "按分例走，碗印一路有；按侧门走，此后无记认。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "席位须可指认。"
    "晏文昭把纸转过来，折痕那一角对着傅敬堂。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "傅老，坐过一遍。"
    "傅敬堂背微驼，左爪旧蜷，接过纸，只看了一眼。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "坐过一遍。"
    "他把纸还回去，铜烟杆从旧皮囊抽出，没点火，只在指间转了半圈。"
    "裴砺站在侧门边，耳朵朝那边竖着。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "灰压了半边，有人动，不多。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "粮味干的，两旬往内。"
    "金诚停在三步外，账串从腕上取下来，捏着数了数。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "挪侧门，多一份脚力钱。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "记上。"
    "金诚的指甲在账串上压过一格，钱袋收回贴身处。"
    "晏文昭收纸入筒，皮筒贴回内袋，按了一下。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "挪侧门。"
    "祝明礼在账册边角画了一个记号，铅笔停了停，又补了一笔。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "侧门入点，记下了。"
    "白金明把药箱换到左肩，点了一遍箱扣，跟上队列。"
    "皇甫承宇翻开卷宗夹，夹页里抽出一张空白，摘了手套压平。"
    $ vn3_focus("huangfuchengyu", "angry")  # asset-inject:focus
    huangfuchengyu "入席、时辰、菜色，我先录一段。"
    "硬笔落纸，晏文昭在旁边报了时辰，没有多的话。"
    "傅敬堂坐在一侧后，左爪在桌腿砖缝上摸了一下。"
    "晏文昭从队尾看见，慢下半步，与他并了半肩。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "傅老，这一席，和主位岔开之后，往哪边偏。"
    "傅敬堂的爪在砖缝上停住，收回，扶了扶旧皮囊的带子。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "偏北。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "北边有什么。"
    "傅敬堂走了两步，才开口，声音压得很低。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "一片塌墙，塌了三十年，该还是塌的。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "该。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "……该。"
    "他不再说，铜烟杆别回皮囊，左爪攥着什么，皮囊带子遮住了。"
    "晏文昭落后半步，看他的背，背微驼，没有回头。"
    "骆鸣从凳上下来，插到长桌前面，耳尖朝北立着。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "北面无烟火味。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "走。"
    "众人上了侧门一列，灰在脚边倒伏又弹起来，粮袋拖痕时断时续。"
    "祝明礼走在中间，每过一段，在本子边角补一个记号。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "岔开之后，我这边记认比主位密一倍。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "记。"
    "宅内这一席到此散了；离宅上路，傍晚在亭背风处歇脚，各人另起随身干粮。"
    "日头往西压下来，影子拉长，侧门顺着廊拐了一道弯。"
    "拐过弯，桌又直了，直指向北偏西的窗。"
    "晏文昭坐在外侧，掏出半块干粮，掰了一小口。"
    "他回头看了一眼主位，过道的方向已经看不见碗印了。"
    "他把剩下的半块干粮收回怀里，手指在皮筒外面停了一停。"
    "傅敬堂的背影在前面的灰里晃，步子轻，一步都没慢。"
    "偏门口立着一座半旧的木亭，亭柱上的漆剥成片，柱脚被多年风雨泡出灰白的木茬。"
    "过道从亭前分开，一条往北宽而平，一条偏西，钻进齐膝的荒草里。"
    "祝明礼把文书从夹子里抽出来，双手展开，凑到眼前。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "第七页的线到这里折了，往西这条，画得很细。"
    "晏文昭走到亭边，先看纸角，折痕压得深，边线上还有一处指甲划过的印。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "念方位。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "偏西，随后渐折向北，中途标了一处水。"
    "裴砺把背上的包卸下来，靠在亭柱上，自己站到风口那一面。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "歇一刻。"
    "金诚走到背风的桌角，把腕上的账串理了理，数了一遍，又数了一遍。"
    "骆鸣没有进亭，径直往西边那条道走，风从北面来，他绕到道侧的高处站定。"
    "鼻尖动了几下，耳朵转了半圈。"
    "他顺着偏门走出十几步，蹲下去，爪垫按在拖痕的浅痕上，低头闻草叶的断口。"
    "又走回来，沿门洞两侧各嗅了一遍，在亭前停下。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "往西这条，近期无人走。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "拖痕浅，草没压死，味道只剩日头晒的。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "北面过道，午前有队伍，往东去。"
    "皇甫承宇翻开卷宗夹，取出一页，按角对齐放在廊凳上。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "方位自此偏离过道，需要记下改道之由与时刻。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "晏领队，请确认。"
    "晏文昭看完傅敬堂一眼，傅敬堂正蹲在亭柱边，指头摸着柱脚的砖缝，一段一段摸过去。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "确认。走西边。"
    "白医生把药箱放在廊凳另一头，掀开箱盖先点数，纱布两卷，药瓶按大小排了一遍，再合上。"
    $ vn3_focus("baijingming", "sad")  # asset-inject:focus
    baijingming "水只剩两日，明礼说中途标了水，到那里再补。"
    "祝明礼把文书平铺在廊凳上，铅笔在指间转了半圈，先在过道上画了门洞的横线。"
    "又在西边那道细线上补了一道，压两下，点了个三角。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "门洞记号，我画在文书和账册边角各一处。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "回程若找不到这条道，先找这座亭。"
    "他数了三枝铅笔，两枝完整的，一枝短了半截，逐枝放回夹内。"
    "骆鸣掏出辨味小本，记下风向，抬头扫了一眼枯树梢。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "风向北偏东，走西边，气味会往我们身后送。"
    "皮哨在他指间捏着，他吹了两声，短，平。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "平安。走。"
    "裴砺重新捆包，厚帆布背带勒上左肩，勒痕那处垫了一层布。"
    "晏文昭把皮筒从内袋里取出来，抽出第七页，看了一眼西边那道细线，再卷回去，贴回内袋。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "队形照旧，明礼居中，我压尾。"
    "傅敬堂直起身，把铜烟杆在掌心翻了个面，没有点火，往西边那条道先迈了一步。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "这条道，草长得齐膝，三十年前也是这样。"
    "话说半截，他停在那里，等后头的人跟上。"
    "金诚把桌角背风的位置让出来，钱袋往怀里按了按，跟上去。"
    "祝明礼收好文书，本子贴回胸前，走在中间。"
    "骆鸣放低身子，先探出去二十步，沿廊缘一路嗅。"
    "晏文昭走在队尾，回头望了一眼北面的过道，过道空着，拖痕一直伸向天边。"
    "他转回来，踏上偏西那条道，草在脚边倒伏又弹起来。"
    "拖痕的浅痕在前面延伸，时断时续，指的不是过道，是第七页上那道细线。"
    "长桌西首，日头压在左肩，影子拖在外侧。"
    "骆鸣在前二十步处停住，鼻尖朝廊下动了动。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "廊下有菜味，西南，三百步。"
    "裴砺快走两步到晏文昭侧前，把背带往肩上提了提。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "开席前歇一阵。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "歇。"
    "众人收拢，傅敬堂在长桌旁的凳上坐定。"
    "他用左爪摸了摸地砖，又摸砖缝，摸完才坐下。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "这凳子，三十年前在这儿坐过。"
    "金诚绕到凳角背风一侧，解开账串数了一遍，又数了一遍。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "菜凉，分两份耗脚力，粮得多分半份。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "先看深浅。"
    "裴砺走到廊下，捡起一颗瓦片扔进缸口。"
    "瓦片落下，潮气不高，回声闷。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "够分，能过。"
    "骆鸣把耳朵贴向领口，又抬起来。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "廊那头风里没生人气，东北两百步有旧灰的味道。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "记下。"
    "骆鸣掏出小本，记了风向，把本子收回怀里。"
    "祝明礼挨着傅敬堂坐下，本子摊在膝上，铅笔在纸角点了个记号。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "按册子上的细线，过席后该沿南廊走，不走沟底。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "位次以原册为准，改位次需晏领队定。"
    "皇甫承宇翻开卷宗夹，夹页对齐，摘了手套才碰纸。"
    "晏文昭从内袋取出皮筒，抽出具结，翻到第七页。"
    "他先看纸角的折痕，再顺着那道细线看下去。"
    "细线在过席点后折向南廊，与祝明礼册子上的一致。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "走南廊。"
    "他卷回具结，插进皮筒，皮筒收回内袋。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "开席前把袖口扎紧，湿布贴皮坐到夜里要起疮。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "按部位说，手肘和腕部先上油布，过后再换干纱布。"
    "白医生开箱点数，油布卷抽出一截，咬断，递给裴砺。"
    "裴砺蹲下，把自己袖口卷起半截，缠上油布，重新扎紧。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "我先分，明礼第二，晏领队第四。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "我压外侧。"
    "傅敬堂起身，把碗碟从坐处一根根收开，不留痕。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "这处暗，暗时宽，退时窄，眼下是退。"
    "他没有接下去，只把铜烟杆别回腰间。"
    "队首上席，菜味近了，墙色发白，长桌下的地砖清晰可见。"
    "裴砺把抹布一角系在桌边，牵着先探步。"
    "菜气围着他转，潮气推着他偏了半步，他站稳，回身打了个手势。"
    "祝明礼抓桌边跟上，本子举过头顶，潮气打湿了他的袖口。"
    "皇甫承宇把卷宗夹抱在怀里过席，尾尖绷直，落点每一步都踩裴砺的脚印。"
    "金诚最后押着钱袋，开席前把钱袋又按进怀里一次。"
    "晏文昭站在席口，看抹布的松紧，等前头的人都上了桌那头。"
    "他踏进暗处，凉意在膝弯，脚底的地砖滑。"
    "他扶桌，一步一顿，走到桌中时抹布绷了一下，桌那头裴砺把抹布收短。"
    "他入座，袖口的潮气顺着油布边缘滴落。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "手伸开，晾着。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "入座后换干纱布，先看手腕有没有磨破。"
    "晏文昭在长凳上坐下，解开袖口，手腕的皮没破。"
    "白医生蹲下，纱布缠上，缠完用膝压住箱盖，把箱子扣好。"
    "骆鸣已经在高处，朝东北方向嗅了一阵，回头。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "旧灰在两百步，风从那边来，痕还留着形。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "去看灰。"
    "众人重新排开，傅敬堂的步子比先前快了半分。"
    "晏文昭压在外侧，左手贴了贴内袋，皮筒还在。"
    "旧灰的轮廓从墙角露出来，三块围砖，中间凹下去一块黑。"
    "傅敬堂先到，蹲下，左爪伸进灰堆，摸出一个空碗的碎沿。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "这只碗，当年也在这桌上盛过饭。"
    "他把碎沿攥进左爪，没有再说话。"
    "祝明礼翻开本子，在灶的位置上记了一个记号。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "这里离册子上的第三席还差半日工夫。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "第三席需留人证与地点记号，此处可先立一笔。"
    "皇甫承宇铺开纸，硬笔蘸墨，落字前吹了吹墨迹。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "立。"
    "金诚在背风的凳角后面坐下，账串绕回手腕，看着皇甫承宇写字。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "每立一笔，纸和墨都算纸笔钱，回头一并入账。"
    "皇甫承宇没有抬头，笔迹一行一行压着写下去。"
    "裴砺站在席口，望着廊外的院，院在地砖那头沉着。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "南廊那边偏，天黑前过不去，就在席边守一夜。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "歇这里。"
    "骆鸣绕着灶走了一圈，在东侧停住，鼻尖朝地面的旧灰动了动。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "灰底下有脚印，旧的，往南廊去，单人独行。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "单人。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "单印，压得不深，载过物。"
    "晏文昭走到脚印旁，蹲下，顺着印子的方向看向南廊。"
    "南廊上地砖间那条道，被日头照得发白。"
    "他起身，拍了拍膝上的灰。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "堆砖记号，傅老的碗沿留在他手里。"
    "裴砺搬了三块砖，垒在席边，垒完用手压了压顶上那块。"
    "傅敬堂把碎沿用旧皮囊的布角包好，放进皮囊最里面。"
    "桌角的位置上，祝明礼把干粮一袋一袋码齐，码成一个待分的堆。"
    "暮色从檐角压下来，风里水汽淡了，换成干粮气和旧灰的味道。"
    "晏文昭解下半块干粮，掰开，把大的一半递给祝明礼。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "谢谢各位，我记账上记一口。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "吃。"
    "祝明礼接过，先擦了指，才把干粮收进怀里。"
    "金诚在背风处坐下，把账串从腕上褪下来，一粒一粒拨过。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "过席两天，口粮折半，水还够一夜。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "省着走，够了。"
    "裴砺把粮袋卸下，先扶傅敬堂在凳上坐下，再放袋。"
    "傅敬堂坐定，铜烟杆横在膝上，不点火，左爪搭在烟杆中段。"
    "骆鸣站在廊口高处，鼻尖朝南动了两下，耳朵转向。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "南边三十步，脚印往侧门去了，没回头。"
    "骆鸣摸出辨味小本划了一笔，暮色里又把耳朵贴向领口。"
    "皇甫承宇在炭盆另一侧把卷宗夹摆开，四角对齐，摘了手套。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "今夜值守位须记方位与时刻。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "明日过侧门，见证段我起草，诸位照口径说。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "草约我带着，账要能对上。"
    "白医生开药箱，先点数，纱布卷三，药瓶按大小排了一遍，才合上。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "今日无人新伤。明礼左手那道，饭后换一次布。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "劳烦白医生，账我坐着也记。"
    "祝明礼把账册贴在胸前，铅笔咬了咬头，凑到火光最近处落笔。"
    "晏文昭从内袋取出皮筒，抽第七页，先看纸角的折痕。"
    "折痕对着火光，他用指腹压平，又折回原位，塞回筒里。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "明早卯时起身，骆鸣先探库房，裴砺压后。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "后头我盯着。"
    "裴砺坐到穿堂风那一面，脊背挺直，正好把风挡在长桌外。"
    "傅敬堂摸了摸身下的石头，又摸旁边一块，左爪在地砖上停了停。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "三十年前，席也摆在这一侧。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "老爷那时候……"
    "话停在半截，他把铜烟杆往左挪了半寸，低头看火。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "傅老，明日那间房，你走在中间。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "哎。"
    "炭盆里的炭塌了一块，祝明礼伸手把它推回盆心。"
    "金诚数完两遍钱袋，贴身收好，账串重新挂上腕。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "先生，明日过了侧门，盘缠按人头再发一回。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "发的时候我录一笔，两人见证。"
    "夜色落定，廊下侧门只剩一道灰白的线。"
    "骆鸣吹了两声皮哨，短促，从高处传回来。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "四周无事。"
    "皮筒放回内袋，晏文昭用手按了一下，坐在桌边最外侧。"
    "他把短杖横在腿上，目光落在傅敬堂的左爪上。"
    "傅敬堂从皮囊里摸出半块残片，攥了攥，又放回去。"
    "裴砺解开旧绑腿看了看，没换，重新裹紧，勒痕压在踝骨上。"
    "祝明礼合上账册，边角折了个记号，本子收回怀里贴好。"
    "火矮下去，白医生用石头压了压余烬，留了一线红。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "守夜两人一轮，前半夜裴砺，后半夜我。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "行。"
    "众人陆续收好干粮袋，包里布料响了一阵，夹杂一声低咳，随后静下来。"
    "晏文昭没起身，靠着墙根坐直，手搭在皮筒那一侧的内袋上。"
    "廊顶风换了方向，骆鸣耳朵在暗里一转，又贴回领口。"
    jump vn9_ch04

label vn9_ch03_a:
    jump vn9_ch04

label vn9_ch03_b:
    jump vn9_ch04

label vn9_ch03_c:
    jump vn9_ch04

# ---------- Ch04 ----------
label vn9_ch04:
    $ vn3_bgm("suspense")
    scene bg vn9_zhen_yin_hang_gui_tai  # asset-inject:bg
    # CG: CG05（相符 · 照挂）
    "暮色压到账台前，油灯刚点起一盏。"
    "晏文昭站在队尾，皮筒贴在内袋，隔着布料能摸到筒口的硬边。"
    "祝明礼把文书夹解下来，擦过指头，翻开第一页。"
    $ vn3_focus("zhumingli", "angry")  # asset-inject:focus
    zhumingli "各位，验文书了，一共七页。"
    "书办从账台后出来，耳尖竖着，接过夹子先掂了掂分量。"
    "他一页一页翻，指腹在每页印上按一下。"
    "翻到第六页，他停了停，把纸凑到灯下。"
    "第七页上，落印的位置是空的。"
    "书办用指甲刮了刮那块空白，又把纸翻过来对着灯照。"
    "指甲底下那片，纸色发白。"
    "祝明礼凑近看，铅笔从夹侧取了一枝捏在手里。"
    $ vn3_focus("zhumingli", "sad")  # asset-inject:focus
    zhumingli "第七页，确实没有印，其余六页齐全。"
    "没印，入不了账。"
    "书办把夹子推回账台，人却没让开路。"
    "官印才作数。你们要找主事补印，补了再入账。"
    "裴砺卸下背带，把粮袋先放到墙角，人站到祝明礼侧后。"
    $ vn3_focus("peili", "angry")  # asset-inject:focus
    peili "账房天黑就封柜。等明天？"
    "封柜是规矩，与我没干系。"
    "皇甫承宇摘了手套，翻开卷宗夹，把纸页按角对齐。"
    call vn9_cg_mount_cg05  # CG 挂载: cg05
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "按文书看，文书六页有印，第七页为誊清页。"
    "誊清页也要印。你说了不算。"
    "皇甫承宇的尾尖压住包带，翻到夹页，念了半行字。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "誊清页随正页生效。"
    "那是你们那边的文书。"
    "金诚把账串从腕上撸下来，数了两遍，又撸回去。"
    $ vn3_focus("jincheng", "angry")  # asset-inject:focus
    jincheng "补印一次，几钱？"
    "几钱也不行，官印是官的，我没处给你盖。"
    "傅敬堂立在队末，左爪攥着旧皮囊的带子，铜烟杆别在腰后。"
    "他往柜台看了一眼，没开口，只把烟杆往下按了按。"
    "骆鸣没上前，站在窗下逆风那一侧，鼻尖朝对街那头动了动。"
    $ vn3_focus("luoming", "angry")  # asset-inject:focus
    luoming "对街没人。窗影里侧有两个。"
    "祝明礼把七页文书再数一遍，铅笔在边角画了个记号。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "七页无印，入账不行，报数先报这一项。"
    "就报这一项。"
    "晏文昭听书办把话收了尾，才往前半步，站到账台跟前。"
    "灯油晃了一下，他的影子把柜面占去大半。"
    $ vn3_focus("yanwenzhao", "angry")  # asset-inject:focus
    yanwenzhao "主事在哪。"
    "账房往东，隔壁，里间有主事。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "几点闭。"
    "回的是酉时三刻。"
    "晏文昭抬眼看窗棂外的天色，日头已经压到墙头下面。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "裴砺，骆鸣，随我去里间。"
    $ vn3_focus("peili", "sad")  # asset-inject:focus
    peili "走。"
    "裴砺把粮袋重新捆上背带，换了个肩，勒痕从左边挪到右边。"
    "骆鸣把皮哨咬在口边，先出了账台，耳尖贴着风向。"
    "金诚把钱袋贴身按了按，隔着衣料捏了捏。"
    $ vn3_focus("jincheng", "sad")  # asset-inject:focus
    jincheng "印钱，我出，入账。"
    "祝明礼在本子边角添了一笔，把铅笔别回夹侧。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "其余人留守账房，柜内等。"
    "书办把文书夹压在手底下，没收，也没还。"
    "夹子留下，人去补印。"
    "祝明礼看了晏文昭一眼，手按在夹子上没松。"
    "晏文昭从内袋把皮筒取出来，又放回去，隔着布按了一下。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "夹子跟我走，人齐了才好补。"
    "没印那页抽出来也行。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "不抽。"
    "书办看他半晌，把手挪开一半，又按回去。"
    "那你们酉时三刻前回来，我等到三刻。"
    "傅敬堂凑近柜边，低声应了一句。"
    $ vn3_focus("fujingtang", "angry")  # asset-inject:focus
    fujingtang "劳您等，我守灯。"
    "他把油灯的芯挑高一线，火苗稳住了。"
    "白医生把药箱搁在柜内墙根，膝压着箱盖点了一遍数。"
    $ vn3_focus("baijingming", "angry")  # asset-inject:focus
    baijingming "纱布两卷，药瓶齐，留守不出事。"
    "晏文昭转身，皮筒在内袋贴着前襟，短杖点在门槛上。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "里间，去。"
    "裴砺掀开里间门帘，骆鸣的影子先没进暮色里。"
    "后屋一盏油灯，桌上摊着卷宗夹和那页无印的纸。"
    "皇甫承宇摘了手套，先看纸角折痕，再把纸按角对齐。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "这页我定为遗嘱执行文书。"
    "晏文昭站在桌对面，皮筒从内袋取出，搁在桌沿没打开。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "念口径。"
    $ vn3_focus("huangfuchengyu", "angry")  # asset-inject:focus
    huangfuchengyu "执行文书依立嘱人手令而来，性质随主件，主件有印，此页承其效力。"
    "祝明礼把账册贴在胸前，凑到纸边，铅笔悬着没落。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "先生，各记账一条，我要抄进册簿。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "记账的，先抄定性，再抄方位与期限。"
    "皇甫承宇的尾尖压住包带，硬笔在夹页上落了第一行。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "第一条，方位按手令所载偏处行进， 偏处 不认。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "偏处三个节点，我昨日抄过，今日对齐。"
    "他换了左手执笔，一行一行誊，笔尖在纸角顿了一下。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "第二条，期限照文书酉时三刻，过刻者视同未至。"
    "金诚靠在门框边，账串在腕上转了半圈，停在指间。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "过刻不认，那银钱照付几成，先生给个数。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "金爷，文书只认到达，钱账不在我口径里。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "行，我记我自己的账。"
    "他把账串压回腕上，没再开口。"
    "傅敬堂坐在灯边的矮凳上，把纸页一叠一叠码齐，码到第七叠停了手。"
    $ vn3_focus("fujingtang", "sad")  # asset-inject:focus
    fujingtang "先生，这页无印，外头的人认么。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "傅老，认不认在外，定性在我，我落笔即生效。"
    "傅敬堂应了一声，把第七叠纸码进卷宗，没再问下半句。"
    "裴砺卸了背上的粮袋，先扶人坐下，再把袋立到墙角。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "晏领队，外头那关怎么过。"
    $ vn3_focus("yanwenzhao", "serious")  # asset-inject:focus
    yanwenzhao "凭他的笔录。"
    "皇甫承宇翻开夹页第二格，把无印纸角对齐夹脊。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "第三条，本页随主件装订，不得单拆，拆页即失效。"
    "他吹了吹墨，墨迹在灯下泛干，他把笔搁在夹上。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "先生，咱们行里的规矩，过柜要验印，无印之页柜上不收。"
    "屋里的灯芯爆了一下，火星落在砖地上，灭了。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "程序认印，文书认源，两者相冲时，以有印主件所出为准。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "柜上那位不一定会听这套。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "听不听在柜上，录不录在我，我录了，柜上拒收即是柜上的责任。"
    "晏文昭伸手，把皮筒推到卷宗夹旁边，两样东西角对角。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "写上，凭此页放行，责任归定性人。"
    "皇甫承宇看了他一眼，翻到夹页新格，落笔。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "第四条，凭执行文书放行，若柜上照收，争议止于定性人。"
    "白医生从墙根把药箱提过来半步，膝压住箱盖，又点了一遍数。"
    $ vn3_focus("baijingming", "sad")  # asset-inject:focus
    baijingming "写吧，写完我这箱跟着页走，药不落地。"
    "皇甫承宇吹干墨，把四条笔录折进夹页，纸角压在铜扣下。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "定性已录，方位三条，期限酉时三刻，责任归我。"
    "晏文昭把皮筒收回内袋，短杖点了一下桌腿。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "走了。"
    "祝明礼把账册边角折了个记号，塞回文书夹里。"
    "裴砺先把傅敬堂的旧皮囊递过去，再背自己的粮袋。"
    "灯芯又矮下去一线，傅敬堂伸手挑了挑，没挑高。"
    "账房堂内一盏油灯，柜架那头纸页摞得齐整。"
    "晏文昭把七页文书在柜面上排开，先看纸角折痕。"
    "前六页纸色发白，第七页压着一层黄。"
    "他两指把第七页掀起一角，又对着灯照。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "这页旧一档。"
    "皇甫承宇戴上手套，凑过来按住纸边。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "前六页墨色一档，第七页深一档。"
    "晏文昭把第七页翻过来，折痕竖着走，前六页的折痕都是横的。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "折法也不同。"
    "祝明礼把文书夹摊开，铅笔抵着账册边。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "前六页一个抄手，第七页换过人。"
    "晏文昭点头，把第七页抽出来，单独压在自己手边。"
    "祝明礼抽出文书，铺平，又从夹里取出印泥盒。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "骑缝处还没补盖，我这就补。"
    "他擦了擦指腹，把印泥匀开，副本压在原件第七页边沿上。"
    "印落下去，半个在文书，半个在文书。"
    "他又在剩下六页的接缝处挨个补了一道，指腹挨着数过。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "七处骑缝，都齐了。"
    "裴砺站在书办身侧，手臂垂着，没接话。"
    "书办把空了的茶碗往里收了半寸，肩往柜边靠了靠。"
    "裴砺挪了半步，还是站在书办和柜中间。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "少废话，照单说。"
    "书办咽了一声，把柜架侧门的闩指了指。"
    "骆鸣已经走过去了，鼻尖先动，再开口。"
    $ vn3_focus("luoming", "sad")  # asset-inject:focus
    luoming "侧门闩旧，柜架东头松了一格。"
    "他蹲下去，指节敲了敲柜架木料，又起身绕到侧门边。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "外面无生人气，风从北来。"
    "他掏出辨味小本，就着灯写了两行，收进怀里。"
    "骆鸣在后门边站定，耳朵朝外，不再说话。"
    "金诚把账串从腕上捋下来，数了两遍珠子。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "誊一卷，书办什么价。"
    "书办报了个数，金诚捏着钱袋又数一遍。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "八份卷，两个柜格，纸墨另算。"
    "他从钱袋里点出铜钱，一枚一枚码在柜面上。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "先付一卷，多退少补。"
    "书办伸手来接，金诚把最后一枚压在他掌心里。"
    "皇甫承宇翻开卷宗夹，把补过骑缝的文书按角对齐。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "文书七处骑缝俱在，纸料差异已录，放行无碍。"
    "晏文昭把前六页收回原夹，第七页折好，贴着皮筒放进内袋。"
    "傅敬堂背起旧皮囊，铜烟杆别回腰侧，偏左半寸。"
    "白金明提起药箱，先掂了掂，再换到右手。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "箱子齐，走。"
    "裴砺卸了粮袋先递傅敬堂的旧皮囊，再背自己的，背带勒上左肩。"
    "骆鸣推开柜架侧门，先探头，再侧身让路。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "里间道直，走。"
    "金诚最后扫了一眼柜面的铜钱，把账串挂回腕上。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "记一夜。"
    "晏文昭压在队尾，短杖点了一下门槛，跨出去。"
    "侧门外夜风从北面来，柜架那头纸页又响了一声。"
    "门在他们身后合上，闩落回槽里。"
    "账房的道比柜架里那条直，地砖干，风贴着耳廓过。"
    "骆鸣走在最前，鼻尖朝风动了两下，回手打了个手势。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "前段无生人味，两百步。"
    "晏文昭应了一声，短杖点地，压着队尾跟上。"
    "皇甫承宇走在中段，一只手按着卷宗夹，夹子的角对齐了才迈步。"
    "祝明礼凑上来，账册贴在胸前；铅笔夹在指间没动。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "先生，那段定性，要现在落字吗。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "落字越晚，越像被人劝过。"
    "皇甫承宇停在一盏熄了的油灯下面，把卷宗夹架在臂上。"
    "他摘了手套，翻到夹页第三段，纸角有一道旧折痕，他先抚平了。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "本行规矩里，定性以到达为准，不以身份为准。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "这一份，我要把身份也写进去。"
    "祝明礼的笔尖停在纸面上方，没落。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "这一条不合规矩，入了卷就收不回来。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "我知道。"
    "裴砺背着粮袋转回来，站到灯另一侧，用脊背挡住风口。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "风大，你写。"
    "皇甫承宇点了灯罩里那截残蜡，火苗压得很低。"
    "他蘸墨，先吹了一口气，才落第一行字。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "定性笔录第三段补记。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "晏领队一人，其余七人各按其职。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "本段定性不合本行现行规矩，由执笔律师一人署名。"
    "金诚从队尾走上来，账串在腕上停住，没出声。"
    "白金明把药箱放下，用膝盖压住箱盖，站到了灯的北面。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "写你的后果也要写吗。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "只写定性。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "回程之后，执业上的后果，我自己担。"
    "傅敬堂没靠过来，站在三步外，左爪插在旧皮囊的口子里。"
    "铜烟杆在腰侧，偏左半寸，随着他的呼吸晃。"
    "灯罩里的蜡又矮了一截，墨迹在纸上洇开一个小点，皇甫承宇吹干它。"
    "他接着写，笔速不快，每一笔都送到底。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "此卷若有争议，凭此段追责于署名人。"
    "写完，他把笔搁在夹页上，先看了一遍纸角，再看了一遍落款处。"
    "印泥盒打开，他把拇指按进印泥，按在落款下方。"
    "指印很重，盒沿留下一圈红。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "先生，这段我记进账册边角了，位置记号照旧。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "记账的，记一行就够。"
    "金诚把账串捻过一粒珠子，停在那粒上。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "这笔不算钱，算名分。"
    "皇甫承宇合上卷宗夹，四个角对齐，收回臂弯。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "金爷，名分这笔，你收不走。"
    "金诚没接话，把珠子捻回去，转身归队。"
    "晏文昭走过来，站到灯下，看了一眼那张纸。"
    "他没伸手，只把皮筒从内袋里取出来，又放了回去。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "写完了。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "写完了。"
    "晏文昭点头，短杖在地砖上点了一下。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "吹灯，走。"
    "皇甫承宇吹熄残蜡，戴回手套，夹子贴着肋收好。"
    "祝明礼把铅笔收进夹层，账册重新贴回胸前。"
    "骆鸣在前头打了两声短哨。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "北面还是净的，走。"
    "队伍重新排开，裴砺回队首右侧，白金明提起药箱换回左手。"
    "傅敬堂走在中段，步子轻，左爪始终没从皮囊口子抽出来。"
    "灯罩里那截残蜡留在原地，蜡油凝在铁托上。"
    "夜风从北面过来，把灯罩碰了一下，又静了。"
    "夜色压下来，众人进了里间，脚下是地砖。"
    "晏文昭走在队尾，短杖点地，一步一下，节奏不乱。"
    "骆鸣在前面三十步外，顺风停下，鼻尖动了两下。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "西面有纸响，直线，约两百步。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "绕。"
    "众人贴着柜架拐向东，祝明礼低头在小本上补了一笔记号。"
    "金诚跟在中段，账串在腕上转了半圈，又停住。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "绕架多走二十步，明礼记上。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "记了，各位。"
    "裴砺在柜架顶停下，抬手，众人跟着停。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "柜格松，一个一个取。"
    "他先上去取了一趟，回来示意，然后站在柜格边上扶人。"
    "白金明提着药箱过去，落脚很沉，柜格晃了一下，裴砺一把按住箱底。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "箱子先稳。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "稳了，走。"
    "傅敬堂最后过，左爪抓着裴砺递来的小臂，爪垫收得很轻。"
    "过了柜格，是夹道，地砖铺底，风贴着夹道往北灌。"
    "裴砺把厚背带勒紧一格，脊背横在风口。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "歇一刻，背风。"
    "众人靠到夹道东壁，皇甫承宇把卷宗夹抱在怀里，尾尖压住包带。"
    "晏文昭从内袋取出皮筒，看了一眼，又放回去，掌心在衣襟上按平。"
    "傅敬堂在案角空地上把几卷旧卷一根根码齐，没有拆封。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "这一格，从前是存卷的地方。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "纸声没变。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "……嗯。"
    "傅敬堂停在半句上，爪子把一卷歪的旧卷拨正。"
    "祝明礼擦了手指，点卷数，把最后半册理齐递向队尾。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "卷宗还剩六册，今夜两册。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "省着取，能对到末页。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "省的话，是五册半。"
    "金诚算了半息，指甲在账串上压了一下。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "行，按五册半记。"
    "晏文昭接了那半册卷宗，翻一页，慢慢看。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "明礼，文书夹给我看。"
    "祝明礼从怀侧抽出夹子，双手递过去，纸角朝外。"
    "晏文昭翻纸，先看纸角折痕，指腹压过那道旧折。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "末页前这段，柜上不能停。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "我背人。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "不走的话，不背。"
    "裴砺没接话，把短棍在掌心换了个方向。"
    "骆鸣从高处下来，皮哨收进领口，小本摊在膝上记风向。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "西北风转了，后半夜走夹道，味是散的。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "好。"
    "白金明开药箱，先点数，纱布两卷，药瓶从大到小排了一遍。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "抗感染那份还剩两份，今晚不消耗。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "不看药，看页。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "傅老的左爪，天冷会僵，受限项是抓握。"
    "傅敬堂低声应了一下，把铜烟杆从腰侧换到右边。"
    "皇甫承宇戴手套翻夹页，翻到一页，又按原角对齐合上。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "末页前的卷次不必留痕，过了再录。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "过了再录。"
    "一刻到，裴砺起身，队形重新排开，他退到队尾左侧，替晏文昭挡风口。"
    "晏文昭往柜上看了一眼，短杖在地砖上点了两下。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "骆鸣前，裴砺断后，走夹道。"
    "队伍起身，影子在东壁上挨个移动，傅敬堂走在中段偏左半步。"
    "纸渣掉在砖缝里，祝明礼弯腰捡起来，捏了捏，收进夹层。"
    "纸声在左边越来越近，又慢慢远了。"
    "骆鸣的哨声隔一阵响两声，短，稳。"
    "晏文昭数着哨声走，短杖点地，一步一下。"
    "夹道尽头出现一只空柜格，黑墙面映着一线残星。"
    "裴砺弯腰捡了颗纸团，扔进空格，听了一下响。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "空，能取。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "对面没有味。"
    "晏文昭停在柜边，短杖点了点墙面。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "先取的站柜那头，一个一个来。"
    "裴砺卷起袖口，第一个探步，灰到膝，他站定在柜那头的凳上。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "过来。"
    "账册抱在怀里，祝明礼双手扶柜线，一步一步挪过去。"
    "金诚把钱袋从腰后转到胸前，跟着探步。"
    "皇甫承宇把卷宗夹抱在胸前，手套摘下来搁在柜上，纸声在他手边响。"
    "白金明提着药箱，走的是裴砺指的那条线，箱子没有沾灰。"
    "傅敬堂最后一个，左爪扶着骆鸣递来的柜格边。"
    "半程他停了一下，灰推着他的袖口。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "三十年前，这里没空格。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "傅老，看手边。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "……哎。"
    "他低下头，两步到了柜边，左爪还扶着柜格边。"
    "晏文昭收手，把柜格边扶稳，递回骆鸣。"
    "队尾的祝明礼掸了掸袖口，纸渣落在砖地上。"
    "骆鸣上了高凳，站了半息，鼻尖朝北。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "北面，二十步，有墙。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "柜墙。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "是。"
    "晏文昭取出皮筒，抽出一角纸，借着星光对了对方向，又卷回去。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "按纸上偏半线，贴东柜根取。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "偏处多费脚力。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "费。"
    "金诚指甲在账串上压了一道，没再开口。"
    "众人重新排开，脚步声压低，一前一后上了凳。"
    "黑墙面还在身后映着那一线残星。"
    "祝明礼在小本上落了一笔，本子贴回胸前。"
    "柜顶的风紧了，裴砺把背带换到左肩，勒痕那侧朝里。"
    "骆鸣的哨声又响了两声，比之前短。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "墙根，二十步半。"
    "晏文昭把短杖收短一节，走了上去。"
    jump vn9_ch05

label vn9_ch04_a:
    jump vn9_ch05

label vn9_ch04_b:
    jump vn9_ch05

label vn9_ch04_c:
    jump vn9_ch05

# ---------- Ch05 ----------
label vn9_ch05:
    $ vn3_bgm("tension", fade=0.6)
    scene bg vn9_dong_ku_ci_cang_ku_fang  # asset-inject:bg
    # CG: CG06（相符 · 照挂）
    "天没亮透，晏文昭把皮筒从内袋取出，又贴回原处。"
    "裴砺把两担行李并排码进门槛里侧，帆布背带摊在地上。"
    "骆鸣先到库房门口，站到北墙根，鼻尖朝风里动了动。"
    $ vn3_focus("luoming", "angry")  # asset-inject:focus
    luoming "东北风，两分。"
    $ vn3_focus("luoming", "sad")  # asset-inject:focus
    luoming "库里没生火味，只有灰。"
    "他说完把辨味小本掏出来，铅笔在角上划了一道。"
    "然后站上墙边高凳，往库房深处又闻了一阵。"
    "皮哨响了两声，短而齐。"
    $ vn3_focus("peili", "angry")  # asset-inject:focus
    peili "平安。"
    "晏文昭站在门边，看着地上那两担行李。"
    $ vn3_focus("yanwenzhao", "angry")  # asset-inject:focus
    yanwenzhao "分开点，先试重的。"
    "裴砺应了一声，蹲下去把左担先捆紧。"
    "他扣上厚帆布带，屈膝，一气把箱笼抬上桌。"
    "站直之后他走了半圈，脚步压得很平。"
    $ vn3_focus("peili", "sad")  # asset-inject:focus
    peili "左边沉，压手。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "右担要往里挪一掌。"
    "他搬下来，把右箱的捆绳重新过了一遍，往内收了一掌宽。"
    "再上桌，走了个来回，肩胛处帆布陷进去一道。"
    $ vn3_focus("zhumingli", "angry")  # asset-inject:focus
    zhumingli "各位，我记个担次。"
    "祝明礼擦了手指，铅笔在本子上写了两个数。"
    $ vn3_focus("zhumingli", "sad")  # asset-inject:focus
    zhumingli "前箱四十一斤，后箱三十八。"
    $ vn3_focus("jincheng", "angry")  # asset-inject:focus
    jincheng "账上的不是这个数。"
    "金诚把账串从腕上褪下来，捏着绳结数了一遍。"
    $ vn3_focus("jincheng", "sad")  # asset-inject:focus
    jincheng "装的时候是四十五。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "藏品昨夜点过，我扣过了。"
    "金诚捏着绳结，没再开口，把账串挂了回去。"
    "裴砺第三次上桌，这回走满了库房一圈半。"
    "卸下来的时候，他把背带先解松，再放担子。"
    "左肩的衣料上压出两道红痕，一深一浅。"
    "他用手背按了按深的那道，没吭声。"
    $ vn3_focus("baijingming", "angry")  # asset-inject:focus
    baijingming "裴砺，肩给我看。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "没破皮。"
    $ vn3_focus("baijingming", "sad")  # asset-inject:focus
    baijingming "破了我再记一格，先让我看。"
    "裴砺把领口拉开一截，白医生凑近看了两息。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "压红，没破。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "后半程换右肩，别等疼了再换。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "知道。"
    "白医生合上药箱，箱子扣按原位压好。"
    "晏文昭走到那两担行李前，短杖点了点右担。"
    $ vn3_focus("yanwenzhao", "sad")  # asset-inject:focus
    yanwenzhao "老傅那份轻的，压在上面。"
    $ vn3_focus("fujingtang", "angry")  # asset-inject:focus
    fujingtang "我那点东西，不碍。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "压上面。"
    "傅敬堂应了一声，把自己那只旧皮囊搁上右箱顶。"
    "裴砺重新捆绳，绕了三道，收紧。"
    "他弯腰再上肩，这次没出声，只调了一下带扣。"
    "骆鸣从墙边跳回来，皮哨收进腰侧。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "北边柜干。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "东边有拖痕，新，一夜里。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "几驾？"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "一箱，重载。"
    "裴砺把两道肩痕又按了一遍，低头看捆好的担子。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "点前再试一回。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "试完就开点。"
    "祝明礼把本子合上，贴回胸前，铅笔别进夹层。"
    "库里只剩捆绳勒紧的一声短响。"
    "祝明礼把账册摊在桌上，文书夹压在右页。"
    "他数第一遍，铅笔尖在夹页间一格一格点过去。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "文书七张，各位。"
    "他翻开夹页背面，数第二遍。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "还是七张，两张对原件用，五张入库用。"
    "铅笔在页角画了个小小的记号，他把夹页压回账册。"
    "账册边角他又补了一个位置记号，笔尖很轻。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "钱数对了吗。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "钱数昨夜对过，各位，文书今日再核一遍。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "核完收好。"
    "金诚把账串从腕上摘下，摊在桌沿，指腹一颗珠子一颗珠子过。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "清点头一段，我逐件估价。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "问一笔记一笔，各位。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "我自己的串，我自己记。"
    "金诚数到末一颗，停住，把串重新挂回腕上。"
    "晏文昭立在门边，短杖拄地，皮筒贴在内袋。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "队型定了。"
    "他抬杖点了一下门槛。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "骆鸣先查，裴砺次之，傅老随中。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "白医生和皇甫先生随后，祝明礼跟着金诚。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "我压尾。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "担子给我。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "开箱先走平地，正好试手。"
    "他提起捆好的箱笼，走了两步，停，换了手。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "左肩。"
    "傅敬堂把旧皮囊的带子理顺，让囊身偏左挂在背上。"
    $ vn3_focus("fujingtang", "sad")  # asset-inject:focus
    fujingtang "我走中间偏左。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "不碍后头的人。"
    "皇甫承宇把卷宗夹按角对齐，塞进背囊，尾尖压住包带收好。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "按文书看，文书与账册须由记账的随身带。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "在身上，各位。"
    "白金明把药箱摆正，开盖点了一遍药瓶，按大小排回去。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "箱子我自己背。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "库里不用人搭手。"
    "骆鸣在门口试了风向，鼻尖动了两下。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "风从北来，顺。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "我能拉出二十步。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "拉二十步，回哨两声。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "两声，好。"
    "库门推开，院里的光斜进来，落在桌角那串账珠上。"
    "金诚用手掌把珠子拢齐，先靠到柜边。"
    "祝明礼把账册贴回胸前，文书夹挪进最里层，铅笔三枝各归各位。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "文书七张，人八个，数目我先记在这儿。"
    "晏文昭最后出门，回手带上门闩。"
    "众人在库房散开成一条线，脚音一层压着一层。"
    "头一段平地，裴砺的箱笼在左手上没有再换。"
    "骆鸣走出二十步，皮哨响了两声。"
    "金诚在柜边跟册目对了话，问了藏品价。"
    "他指腹在账串上拨了一颗珠子。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "册页，一束十二文。"
    "再走二十步，他又停在箱堆前问了一句。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "箱，一只四十。"
    "账串珠子又拨过一颗。"
    "祝明礼跟在他侧后，本子贴在胸前没打开。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "金爷记串，我记账册，晚上对一遍。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "对。"
    "晏文昭在队尾把皮筒从内袋取出，看了一眼，又放回去。"
    "平地走到头，前头的编号牌歪着，骆鸣在牌边停步等众人。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "入库四间，柜还干。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "肩上没毛病。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "歇一刻，再点。"
    "傅敬堂找了条凳坐下，铜烟杆横在膝上，没点火。"
    "皇甫承宇把卷宗夹摊在桌面上，摘了手套才碰纸。"
    "他抽出第四段的笔录，吹了吹墨迹，把纸角折痕捋平。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "四页对得上，页码要重排。"
    "他把页角一一对齐，指腹压过去，不留一点出边。"
    "尾尖压住包带，身子不动，只动左爪。"
    "白金明把药箱搁在另一张桌上，膝头抵住箱盖，先点数。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "纱布三卷，夹板一副，瓶罐七件。"
    "他把瓶罐按大小排开，最大那只靠里，最小的排在箱沿。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "排好一遍，明礼对账时报数用得上。"
    "祝明礼在本子边角记下一个位置记号，没抬头。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "药箱数先记七件，晚上对平。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "对。"
    "白金明合上箱盖，手掌在盖上停了一息才收。"
    "傅敬堂走到厢屋，沿墙一步一步看过去。"
    "他停在一件歪斜家具前，摸了摸柜面，又抬头看座钟。"
    call vn9_cg_mount_cg06  # CG 挂载: cg06
    "左爪旧蜷，摸柜时先用右爪，再换左爪贴上去。"
    "他没报话，只看，看完往回走，步子放得很轻。"
    "铜烟杆从旧皮囊里露出半截，他伸手按回去。"
    "晏文昭站在队尾的位置，短杖点着门槛前的地面。"
    "前头的人收拾行装，他不动，只听动静。"
    "裴砺把祝明礼的包先接过去，再卸自己的。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "屋里有风，从北窗漏。"
    "裴砺挪了半步，把祝明礼让到背风那边，自己的脊背对着窗口。"
    "晏文昭等所有人说完，才开口。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "明日场次照旧，我压尾。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "晏领队，四页笔录今晚装订，还是明早。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "今晚。"
    "金诚在墙角找了背风处坐下，账串挂在腕上，指甲压过一道划销线。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "寄存钱，一件三十，两遍数完。"
    "祝明礼擦了指，把三十记进账册。"
    "骆鸣在门外站了一阵，鼻子动了动，进来把皮哨收好。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "风从北来，无异味。"
    "晏文昭把皮筒从内袋取出，放在桌角，看了一眼第七页，又放回内袋。"
    "傅敬堂在炭盆边蹲下，把纸页一叠一叠码齐。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "页码齐了，夜风压得住。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "傅老，北窗我去钉。"
    "裴砺拿短棍抵住窗缝，用手掌压了压，不晃了。"
    "晏文昭看了一眼窗，又看回桌角。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "行了，都歇。"
    "白金明把药箱推到墙根，瓶罐在箱里没出一声响。"
    "皇甫承宇把四页笔录叠好，硬笔在页脚落了页码，吹干墨。"
    "炭盆里的炭烧出细响，傅敬堂坐在盆边，没添第二块。"
    "夜深了些，炭盆的火矮下去半截。"
    "骆鸣推门进来，带进一线冷风，把桌角的账册吹得动了一角。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "北夹道无灯，无人走动。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "南头有两只箱笼，搁在架上，架边有人影。"
    "晏文昭点头，骆鸣把皮哨收进领口，在门边的凳子上坐了。"
    "账册摊在桌上，祝明礼擦了指尖，铅笔在页角点了三个记号。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "今日册页、箱笼、纸墨，共一百四十文。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "文书夹我看过了，四张都在。"
    "金诚坐在背风的墙角，钱袋贴身，账串在腕上数了两遍。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "一百四十文，记我账上。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "明日开箱，搬运钱另算，我不垫人情。"
    "祝明礼应了一声，铅笔在本子边角添了一笔。"
    "皇甫承宇翻开卷宗夹，摘了手套，把四页笔录按角对齐。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "明日对清单，见证格式还差一段。"
    $ vn3_focus("huangfuchengyu", "angry")  # asset-inject:focus
    huangfuchengyu "到时由晏领队开口，记账的补录。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "行。"
    "晏文昭起身，走到炭盆边，把皮筒从内袋取出，托在掌上。"
    "傅敬堂抬起头，左爪里攥着那片残片，没说话。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "老爷当年，也是这样的夜里清点。"
    "晏文昭把皮筒放回内袋，蹲下，替炭盆添了一块炭。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "傅老，睡吧。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "我坐一会儿。"
    "白金明从墙根提起药箱，打开，先点数。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "纱布剩两卷，抗感染的药还剩三份。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "裴砺的肩，睡前再换一次。"
    "裴砺从北窗边走过来，卸下背带，坐在条凳上。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "换吧。"
    "白金明膝压住箱盖，咬开绷带一头，一圈一圈绕上。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "右肩少提重物，明日搬箱换左手。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "嗯。"
    "绷带打结，白金明把用过的纱布卷起，收进箱角。"
    "骆鸣在门边把辨味小本翻开，铅笔记了一行风向，合上。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "裴砺，夜里我守上半夜。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "下半夜我接。"
    "晏文昭走回桌边，翻皮筒，抽出第七页，先看纸角的折痕。"
    "折痕旧了，压得深。"
    "他把纸铺平，指腹从上到下压了一遍，又折回原痕。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "明日开北库，午前对清单。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "清单对不上，开偏架。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "偏架要多半天，搬运钱加两成。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "记你的账。"
    "金诚用指甲在草约上压了一道，没再开口。"
    "皇甫承宇的尾尖压住包带，翻到卷宗夹的夹页。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "偏架若开，清点的证明要另起一段。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "两处清单的编号，缺一不可。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "先到第一处再说。"
    "傅敬堂把铜烟杆在掌上转了半圈，没点火。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "三十年前，第一间库房的墙，砖缝里有暗记。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "我摸过。"
    "晏文昭抬眼看向他。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "记号还在吗。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "……要是没人动，就在。"
    "炭盆的炭烧塌了一截，火星跳了一下。"
    "祝明礼合上账册，贴在胸前，往里屋去了。"
    "骆鸣起身，把门闩搭上，留了一条缝听风。"
    "裴砺靠着北窗坐下，短棍横在膝上，闭了眼。"
    "晏文昭把第七页收回皮筒，皮筒贴进内袋，手掌按了一下。"
    "他在桌边坐下，把半块干粮掰开，一半放在傅敬堂手边。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "晏领队，你吃。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "吃。"
    "傅敬堂把干粮收进旧皮囊，没咬。"
    "白金明扣好药箱的锁扣，靠着墙，呼吸放慢了。"
    "炭盆里只剩一点红，傅敬堂把最后一块炭又码齐了一寸。"
    "晏文昭吹熄桌上的油灯，屋里只剩火光。"
    "他的手停在内袋外侧，按着皮筒的轮廓，没有再动。"
    "门缝里透进来的风，吹得桌角的文书夹响了一声。"
    "后半夜，炭盆的红一点一点缩下去。"
    "晏文昭靠着桌腿坐，头没有靠墙。"
    "骆鸣先醒了，耳朵立起来，鼻尖朝门缝的方向动了两下。"
    "他起身，走到窗边，把窗板抬开一条缝。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "风变了，转南。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "报距离。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "库房外三十步，无人走动。"
    "骆鸣在小本上记了一笔，把窗板放回原位。"
    "裴砺睁开眼，短棍已经握在手里。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "换我守。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "再等一炷香。"
    "裴砺把短棍放回膝上，没再说话。"
    "祝明礼醒了，先把账册从怀里拿出来，贴着胸口按了按。"
    "他借着火光翻到边角有记号的那页，铅笔在指间转了半圈。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "昨夜的寄存钱我记了两文茶水，得核一下。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "核。"
    "祝明礼把账册凑到火光最近处，左手把那行字描了一遍。"
    "金诚坐在墙角，腕上的账串没摘，人靠着墙睡得浅。"
    "晏文昭走过去，脚步很轻，在他斜前方站定。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "金诚。"
    "金诚的手先按住钱袋，然后才睁眼。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "到了。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "到了。天亮前结银钱。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "多少。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "按明礼的账。"
    "金诚把账串捋顺，数了两遍，收回腕上。"
    "傅敬堂没睡，一直在炭盆边，左爪搭在旧皮囊上。"
    "铜烟杆横在他膝头，没有点火。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "晏领队。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "说。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "三十年前，我也是这时候醒的。"
    "他停在那里，左爪把皮囊的带子绕了一圈，又松开。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "饭后走。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "哎。"
    "白金明坐起来，把药箱搬到膝前，开锁扣，先点数。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "纱布剩四卷，抗感染的药还够两份。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "记下。"
    "祝明礼把这一行也写进账册边角，铅笔轻得几乎不出声。"
    "皇甫承宇没躺，靠椅坐着，卷宗夹抱在怀里。"
    "他翻开夹页，摘了手套，就着火光把昨天的一页吹了吹。"
    "墨早干了，他还是吹了一下，才把纸角对齐。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "今日过验之后，第三段笔录可以补齐。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "过了验再补。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "可以。"
    "晏文昭从内袋取出皮筒，抽出第七页，又看了一眼纸角的折痕。"
    "折痕比昨天深了些。"
    "他把纸卷回皮筒，塞回内袋，手掌在袋外按了按。"
    "裴砺站起来，走到门边，把门闩摸了一遍，没动它。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "外头有人声。"
    "骆鸣的耳朵朝那边偏过去。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "杂役，往北去，不进院。"
    "人声远了，院里又静下来。"
    "晏文昭把桌上的半块干粮收好，起身。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "烧水。走前吃热。"
    "傅敬堂应了一声，把炭一块一块夹出来，往盆里送。"
    "祝明礼把文书夹从桌上拿起来，先擦了指，才去数里面的文书。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "八份都在。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "给皇甫一份。"
    "祝明礼把一份递过去，皇甫承宇接了，按角对齐，收进卷宗夹。"
    "水开了，白金明把自己的水囊灌满，排在最外。"
    "裴砺搬完最后一只，把箱扣按紧，回身把箱带往右肩挪了一寸。"
    "勒痕在左肩，旧绑腿的布从包带上露出一截。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "晏领队，开箱往哪一架。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "北库。清点先过后院。"
    "骆鸣把辨味小本合上，皮哨从领口拿出来，挂回腰上。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "我先查。南架探一圈再回北库。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "两声哨。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "两声。"
    "门闩抽开，门缝里灌进来一股冷风。"
    "骆鸣侧身出去，门又合上，风断了。"
    "屋里只剩炭火声，和水囊灌水时的一声轻响。"
    "骆鸣查完后第七次换岗，裴砺把箱笼逐个摆上各人桌前。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "银钱还有四百二十文，明早开箱先补两卷册。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "册价我看过，北库外架子比柜面贵三文。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "去架上取。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "架位在南头，绕半排柜。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "三文乘二十斤，六十文。"
    "祝明礼翻开账册边角，铅笔在页脚添了一行。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "开箱之后的清点须逐日有记。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "清点簿我来立式，记账的每日誊一遍。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "好，我抄。"
    "皇甫承宇从卷宗夹里抽出空页，用硬笔画了三道竖线。"
    "晏文昭取出皮筒，抽第七页，摊在桌上。"
    "纸角折痕朝左，他用短杖压平。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "老爷当年点的是库房一线。"
    "傅敬堂坐在灶边，铜烟杆横在膝上，没接话。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "库房起风。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "起风也点库房。"
    "傅敬堂应了声，烟杆往左挪了半寸。"
    "白金明蹲在药箱前，把药瓶按大小重排了一遍。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "抗感染的药还剩一格，开箱前省着用。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "夜里冷，今晚都睡屋里。"
    "裴砺卸下背带，厚帆布上勒痕压进左肩皮毛。"
    "他换了右肩，把包重新扣紧。"
    "门响了两声，骆鸣侧身进来，带进一股后院风。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "南架无人守，北库一个册目。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "前头无人走过。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "走。"
    "晏文昭把第七页卷回皮筒，贴进内袋，按了一下。"
    "裴砺起身开箱，八人鱼贯而入，门在队尾身后合上。"
    "祝明礼在架下翻开清点簿，就着灯笼写下头一行。"
    "开箱，过后院，风向北偏东。"
    "裴砺走在最前，晏文昭压在队尾，短杖点地。"
    "三十箱后歇手，皮筒取出又放回。"
    "骆鸣两声哨，众人起身再点。"
    "黄昏时库房在望，八人进到背风处落坐。"
    "祝明礼把清点簿贴着胸口翻开，铅笔写完一行，合上。"
    "簿上写着，第二日，点六十箱，歇库房。"
    if wire_auto:
        jump vn9_ch05_a
    jump vn9_ch06

label vn9_ch05_a:
    jump vn9_ch06

label vn9_ch05_b:
    jump vn9_ch06

label vn9_ch05_c:
    jump vn9_ch06

# ---------- Ch06 ----------
label vn9_ch06:
    $ vn3_bgm("emotional")
    scene bg vn9_lian_fang  # asset-inject:bg
    # CG: CG07（相符 · 照挂）
    "炭盆的炭烧到半截，棺盖虚搁在棺沿上，傅敬堂又添了一块炭，码齐了边角。"
    "晏文昭在棺边靠墙的毡垫上坐下，皮筒从内袋取出，看了一眼，又放回去。"
    $ vn3_focus("yanwenzhao", "angry")  # asset-inject:focus
    yanwenzhao "前半夜裴砺，骆鸣。"
    $ vn3_focus("yanwenzhao", "sad")  # asset-inject:focus
    yanwenzhao "后半夜白医生，金诚。"
    $ vn3_focus("peili", "angry")  # asset-inject:focus
    peili "我守棺室门口。"
    $ vn3_focus("luoming", "angry")  # asset-inject:focus
    luoming "我站棺台侧。"
    "骆鸣顺着自己的话抬头看棺室梁顶，鼻尖动了两下。"
    $ vn3_focus("luoming", "sad")  # asset-inject:focus
    luoming "棺室里从西北风口来，无异味。"
    "祝明礼解开怀口，把文书夹抽出来，又合上。"
    "他把文书夹平放进枕头底下，手掌压了一下，确认位置。"
    "账册没进箱匣，他解开外衣第二颗扣，把册子塞进贴胸那一层。"
    $ vn3_focus("zhumingli", "angry")  # asset-inject:focus
    zhumingli "各位，钱和文书都在我身上。"
    $ vn3_focus("zhumingli", "sad")  # asset-inject:focus
    zhumingli "睡下也带在身上，不脱。"
    $ vn3_focus("jincheng", "angry")  # asset-inject:focus
    jincheng "压我这边近一点。"
    $ vn3_focus("jincheng", "sad")  # asset-inject:focus
    jincheng "丢了算我垫。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "不劳金爷。"
    "金诚没接话，指甲在账串上压过一道划销线。"
    "裴砺卸下随身物件，先把骆鸣的毡垫挪到棺室背阴的位置。"
    $ vn3_focus("peili", "sad")  # asset-inject:focus
    peili "你先睡一觉。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "子时换你。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "我睡不沉，裴砺先睡。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "我说先睡就先睡。"
    "骆鸣应了一声，皮哨从腰上解下，攥在手里。"
    "他把辨味小本翻开，就着火光记了一行风向，合上塞进怀里。"
    "麻绳卷绕在腕上两圈，他靠着棺角坐定，耳朵立着。"
    "白金明把药箱放在自己毡垫旁边，开了箱。"
    "药瓶从大到小点了一遍数，又按原样排回去。"
    "纱布卷压在箱盖内侧，他把箱盖虚掩，没上扣。"
    $ vn3_focus("baijingming", "angry")  # asset-inject:focus
    baijingming "后半夜叫金爷守，我起得来。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "你那箱搁我脚边。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "夜里响一声，我先听见。"
    $ vn3_focus("baijingming", "sad")  # asset-inject:focus
    baijingming "箱子压脚，你别踢翻。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "我这双脚，值钱。"
    "白金明没接这句，把正骨夹板横着垫在箱底下。"
    "皇甫承宇把卷宗夹按角对齐，放在棺边，尾尖压住包带。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "按文书看，今夜无变更。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "嗯。"
    "傅敬堂把铜烟杆横在膝上，没点火，烟锅朝左偏着。"
    $ vn3_focus("fujingtang", "angry")  # asset-inject:focus
    fujingtang "老爷从前在这棺室守棺，也是这么分两班。"
    "他只说了这半句，低着头去码最后两块炭。"
    "晏文昭靠坐下来，把短杖横在身侧，杖头朝炭盆。"
    "皮筒第三次从内袋取出，他捏了捏筒身，放回，扣上内袋。"
    "祝明礼在棺室另一侧坐下，右手按着胸口那一层，换了个靠法。"
    "金诚把坐处挪到祝明礼外侧半步的位置，钱袋压在腕下。"
    "裴砺拿短棍在棺室外围走了一圈，拨开一根斜出的朽木片。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "骆鸣，睡。"
    "骆鸣把耳朵贴住领口，眼皮垂下，哨子还攥着。"
    "炭盆的炭响了一声，火星跳起又落下。"
    "白金明躺下前把药箱的搭扣摸了一遍。"
    "棺室梁顶没动静，只有风把檐压低的声。"
    "裴砺在棺室门口坐定，短棍横在膝上，背挡住风口。"
    "祝明礼胸口的账册随呼吸起伏，一夜没移位。"
    "天亮前炭盆只剩一层灰白的炭皮。"
    "晏文昭睁眼时先看梁顶，檐角没有倒向一边。"
    "他坐起来，第七页皮筒从内袋捏出来，指腹沿筒身压过折痕，再放回去。"
    "傅敬堂在炭盆最外侧，码了一排新炭，一块一块对齐。"
    "他左爪搭在膝上，铜烟杆横在柴堆旁，烟锅是空的。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "傅老，早。"
    $ vn3_focus("fujingtang", "sad")  # asset-inject:focus
    fujingtang "晏领队，早，夜里冷，柴我添过三回。"
    "晏文昭嗯了一声，蹲下看炭皮。"
    "傅敬堂把烟杆往左挪了半掌，又挪回来。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "三十年前，也在这棺室守过一宿。"
    "他停在这里，伸手把最边上那块炭码正。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "哪道门廊？"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "南侧廊，老爷从前走的，就是南侧廊。"
    "晏文昭没再问，站起来把口粮掰成两半，递过去一半。"
    "傅敬堂用右爪接，左爪垂着。"
    "皇甫承宇在天光透进来的角度坐着，卷宗夹摊在膝上，摘了手套翻纸。"
    "他把昨夜的笔录页吹了吹，墨干了，对齐夹角，塞进内袋。"
    "祝明礼凑过去看了一眼。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "先生，昨夜那段记了几行？"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "五行，守夜、查哨、无异常，按文书看，五行够了。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "各位的文书夹我也对过一遍，八张，都在。"
    "皇甫承宇点头，尾尖压住包带，没再开口。"
    "白金明把药箱搬到裴砺旁边，膝压住箱盖，开了搭扣。"
    "药瓶按大小排在棺台边地砖上，他数了一遍，拿起第二只。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "裴砺，背带勒肩那两道，昨夜发红了。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "换过肩，左侧背了一夜。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "我看见了，还是上药油，一天两次，今天少背三成重量。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "口令归我管，重量也归我管。"
    "白金明把药油倒在掌心，手掌握住那两道痕，慢慢推。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "上完药油再管，受限项记在箱单上，明礼报账时有数。"
    "裴砺没接话，脊背挺直，尾巴压住脚边的绑腿卷。"
    "白金明推完三下，取纱布盖住，撕头撕齐，包了两圈。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "药油还剩七份，够撑过今夜验棺。"
    "金诚蹲在棺室背阴角，钱袋从贴身处解下来，解开绳口。"
    "他把铜钱按串码在膝上，指头一枚一枚过。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "银钱支出三笔，今晚还能省一笔炭钱，炭是库上领的。"
    "他把账串挂回腕上，钱数了两遍，袋口收紧，塞回贴身。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "药油算谁的？"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "金爷，药油走公共账，我记在这页，白医生的箱单上有底。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "好，两本对得上就行。"
    "骆鸣从棺台高坎下来，皮哨收进领口。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "北面无烟，东面棺边干尘里有脚印，旧三天的，往侧廊方向去了。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "记下来。"
    "骆鸣掏出辨味小本，写了风向，收起。"
    "晏文昭起身，短杖拄了一下地。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "半个时辰后开验，裴砺盯棺，明礼对文书。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "明白了。"
    "祝明礼把文书夹贴回胸口，用左手把右手腕搓了两下。"
    "傅敬堂把码齐的炭留了一半在原地，拿起铜烟杆，还是没点火。"
    "炭皮上最后一点火星暗下去，白灰盖住了它。"
    "炭盆压了灰，只剩一线红。"
    "晏文昭睁开眼，先看天色，星子在东边。"
    "他坐起来，短杖横在膝上，手背贴了一下皮筒的位置。"
    "皮筒在内袋，还在。"
    "他把皮筒取出来，抽出第七页，走到棺台边。"
    "他蹲下，用短杖拨开棺边干尘，凑了两口气。"
    "火星重新亮起来，照出纸面。"
    "正面是空白，纸角压着一枚水印，折痕从棺室延到后院，过三道门。"
    "他先看纸角折痕，折痕对齐了，没被人展开过。"
    "他把纸翻过来，纸背对着火光。"
    "凹痕在，一道一道，斜着压过纸背。"
    "火光斜照，凹痕里没有墨色，还是白纸。"
    "他把纸又翻回正面，对着炭火光再看一遍水印。"
    "第三道门之后，水印压痕断了一截。"
    "他把纸凑近，眯眼，那一截痕是磨淡的，不是没有。"
    "他把第七页收回皮筒，皮筒贴回内袋，按了一下。"
    "傅敬堂在棺室另一侧，左爪搭在膝上。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "晏领队，睡不成了？"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "睡够了。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "老爷当年也是这样，睡前不翻纸，醒来看。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "傅老。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "嗯，我不说了。"
    "傅敬堂把铜烟杆换到右手，左手又蜷回去。"
    "晏文昭起身，走到棺前，伸手碰了碰棺盖，盖没钉死，只虚搁在棺沿上。"
    "裴砺在门口那侧，脊背朝着北面，绑腿上沾了霜。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "晏领队，你该再睡半个时辰。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "骆鸣去多久了。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "一炷香。棺室侧廊探一圈。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "让他走完，别催。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "明白。"
    "裴砺把短棍换手，霜从袖口抖下去。"
    "祝明礼没歇，靠在箱堆上，账册摊在膝头。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "我把明日要对的库房先对了一遍。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "第几道门。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "第三道。文书上写的是左行，纸上那截痕淡了，我两下都对过。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "到了再说。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "是，我把两处记号都抄在册子边角了。"
    "祝明礼用左手在边角添了一笔，把册子贴回胸口。"
    "白医生的药箱摆在棺台中间，箱盖压着夹板。"
    "皇甫承宇睡得浅，听见动静就坐起来，卷宗夹抱在怀里。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "现在还是夜里，不算离场时段。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "没开始验。"
    $ vn3_focus("huangfuchengyu", "angry")  # asset-inject:focus
    huangfuchengyu "好，我继续闭眼，有记录需要随时叫醒我。"
    "皇甫承宇把卷宗夹的角对齐，重新躺下，尾巴压住包带。"
    "金诚在棺室最背阴的角落，钱袋贴身，账串绕在腕上，睡着了。"
    "晏文昭回到炭盆边，把半块口粮掰下来一小角，慢慢嚼。"
    "皮筒又从内袋取出，放在膝上，没开。"
    "他歇脚的样子总是这样，取出来，再放回去。"
    "侧廊传来两声皮哨。"
    "骆鸣从黑处上来，耳朵贴过领口又立起来，鼻尖先动。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "侧廊无足迹。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "一圈都没有？"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "西到墙根，东到地砖，无足迹，无人味。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "风呢。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "气从北来，我站在棺台高坎，闻不到活的。"
    "骆鸣掏出辨味小本，写了方位和风向，收起。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "干净得不正常。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "我只报看到的。"
    "晏文昭把皮筒按回内袋，站起来，短杖点了一下地。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "叫醒各人，开验提前。"
    "裴砺走向各人，用最短的口令一个个叫醒。"
    "炭盆边的傅敬堂已经起身，把留的那半堆炭用脚拢了拢。"
    "灰又盖住了火星，第七页还在皮筒里。"
    "祝明礼把账册从怀里抽出来，就着晨光擦了指尖再数钱袋。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "铜钱八百四十文，文书在夹里，齐全。"
    "金诚蹲在棺室背阴角，把腕上的账串捋了一遍，指甲在划销线上又压了一道。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "昨夜用了半筐炭，算炭钱一卜，记上。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "记上了，炭钱一卜，付给管炭人，有据。"
    "皇甫承宇绕到棺前，抬手掀了掀虚搁的棺盖。棺里只铺一层干灰，尸首不在宅中；他摘了手套翻开卷宗夹，纸角对齐才落眼。"
    call vn9_cg_mount_cg07  # CG 挂载: cg07
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "今日应核到库房门册，文书上缺一段封条印，过了库房补。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "补。"
    "晏文昭站在棺尾的位置，短杖拄地，看各人归置自己的东西。"
    "傅敬堂把炭盆的灰压实，铜烟杆别回腰后，不点火。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "老爷当年在这儿守棺，也是天没亮起身。"
    "他停了半句，弯腰把一小块没烧透的炭捡起来，放进了旧皮囊。"
    "裴砺把厚帆布肩带上肩，先替傅敬堂把旧皮囊挂好，再收自己的东西。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "傅老，验棺时跟紧我的肩后。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "哎，跟得上。"
    "白金明蹲在药箱前，膝压住箱盖，把药瓶按大小排了一遍再点数。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "纱布两卷，夹板一副，抗感染的药还剩一份。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "晏文昭，昨夜你那只手，伸出来我看一眼。"
    "晏文昭把左手伸过去，掌背一道浅口子，结了薄痂。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "结痂了，不缠，三日别浸水。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "记下了。"
    "骆鸣从高坎下来，皮哨在指间转了一圈，没有吹响。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "北面棺边三十步，有道旧压痕，压得深，往西偏。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "不跟压痕，按原定次序验。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "好，我先沿棺台探一圈。"
    "骆鸣把麻绳卷收紧了些，挂回腰后，耳朵朝北动了动。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "按原定次序验，要多耗半个时辰，工酬照旧算还是另记。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "照旧。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "那我没话，记一笔原线不改。"
    "金诚从钱袋里数出两枚铜板，数了两遍，塞给祝明礼。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "早上买过一碗热水，补上。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "收到，热水两文，账面平了。"
    "祝明礼用铅笔在账册边角画了个位置记号，把本子贴回胸前。"
    "晏文昭从内袋取出皮筒，捏了捏第七页的厚度，又放回去。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "裴砺，队列怎么排。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "骆鸣先探，我第二，傅老跟我走，你压棺尾。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "就这个。"
    "卷宗夹合上，皇甫承宇尾尖压住包带，抬眼看了看天色。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "天亮后两个时辰内核到库房，封条印还赶得上补。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "那就验。"
    "裴砺喊了两声短口令，各人按位次站定。"
    "傅敬堂回头看了一眼压实的炭盆，脚步跟上了裴砺身后。"
    "骆鸣先绕到棺侧，一圈之内没有回头。"
    "晏文昭最后一个收步，短杖在棺边干尘边点了一下，杖尖挑起一点尘又落下。"
    "第七页贴着内袋，随他的步子一下一下硌着肋骨。"
    "棺室里只剩压实的炭灰，和一圈踩实的地砖。"
    "绕到棺侧二十步，骆鸣停在高坎上，鼻尖朝侧廊动了动。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "裴砺，后头有人。"
    "裴砺把随身物件放到晏文昭脚边，转身迎着侧廊走了十几步。"
    "来人是傅敬堂，左爪攥着一样东西，步子偏左，压得很慢。"
    "晏文昭按住杖头，站在原地等。"
    "傅敬堂走近，摊开左爪，掌心里是一截干尘里拾到的旧皮绳头。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "落在棺边干尘里，我没捡齐。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "谁的东西。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "老爷的。三十年前就是这个扣法。"
    "傅敬堂把绳头递过来，晏文昭接了，翻过来又翻回去，纸角的折痕还在。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "留着。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "是。"
    "骆鸣从高坎下来，耳朵仍朝着侧廊，鼻尖没收回。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "晏领队，潮味里有别的味，不是我们八个的。"
    "晏文昭把皮绳头贴着第七页放进内袋，皮筒随之往外挪了半寸，他又按回去。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "几个人。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "一个，往东廊。半日前过。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "廊道上。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "侧廊上。"
    "皇甫承宇翻开卷宗夹的夹页，指腹压住一行字，没抬头。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "封条只验印，不验先后。他先进来不影响我们。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "先生，那要看他带没带钱票。"
    "金诚腕上的账串往里收了收，钱袋压在腰带底下。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "核库房的例酬我这里备着两份，一份我们的，一份机动。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "机动那份记我账上。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "是，金爷。"
    "白金明蹲下身开药箱，先点数，纱布卷、药瓶、夹板，一样一样过手。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "傅老，昨夜你的手，我看一眼。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "不碍事。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "伸出来。"
    "傅敬堂把左爪伸过去，蜷着的指头在白金明掌垫里压了压，没缩。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "骨节没新伤，旧蜷照旧。抓东西不许用死力。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "我记下了，白医生。"
    "白金明合上药箱，箱盖落扣的声音压低。"
    "裴砺重新背上包，背带换到左肩，右肩的勒痕露在领口外。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "晏领队，还验棺侧。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "走。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "那人半日前头。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "让他先到。"
    "骆鸣的尾巴扫了一下裤腿，没说话。"
    "皇甫承宇的尾尖从包带上松开，夹页翻回原处。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "晏领队，先进来的人若动过封条，印补出来反而说不清。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "说不清就当面说。"
    "金诚数了两遍钱袋里露头的一串，指甲把串绳压了个结。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "当面说也是钱的事。我跟着。"
    "晏文昭抬眼看了看东边的天，云压得低，还没透光。"
    "他把半块口粮从随身侧袋摸出来，掰了一半递给祝明礼。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "验棺时垫一口。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "谢谢晏领队。"
    "祝明礼把口粮收进文书夹旁边的口袋，本子贴回胸前。"
    "傅敬堂蹲回压实的炭灰边，把散落的几块炭一块块码齐，码完站起身，没再回头。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "验吧，晏领队。这廊道我认得砖缝。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "你带傅老走中间。裴砺，压棺尾。"
    "各人重新站定，骆鸣先探，棺侧抬手打了两声哨。"
    "皮哨两声，报平安。"
    "晏文昭迈过那道高坎，杖尖点在地砖上的旧刻痕上，停了一息。"
    "刻痕是半个扣结的形状，和内袋里那截绳头对得上。"
    "他用拇指把刻痕里的浮尘抹净，收杖，跟上了前头裴砺身后。"
    "棺室最后望过去，只剩一圈踩实的地砖，和码齐的那一小堆炭。"
    "风从东边过来，把灰面吹开一道细口子。"
    "第七页在肋骨上硌了一下，又一下，各人转向棺室廊道的方向。"
    "地砖上落了一层薄霜，脚印一深一浅，朝东廊去了。"
    "日头落到檐外，廊道在暮色里只剩一条灰线。"
    "裴砺把肩带卸下来，先扶傅敬堂在炭盆边坐下，才去收自己的东西。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "傅老，里侧，背阴。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "哎。"
    "傅敬堂把炭一块块码齐，炭盆里先垫了细炭，再压粗炭。"
    "火起来之后，白金明把药箱放在膝前，开箱先点数。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "纱布两卷，夹板一副，抗感染的药剩一格。"
    "祝明礼把账册贴在胸前，铅笔在指间转了半圈，没落笔。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "今日银钱和昨夜守棺的酬份我都记平了。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "银钱记我的账串上，别混。"
    "金诚坐在背阴的墙根，钱袋贴身收着，腕上的账串拨了一颗珠。"
    "骆鸣站在棺台高坎，顺风，鼻尖朝东动了两下。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "东面无味，北面有烛烟，远。"
    "晏文昭把皮筒从内袋取出，翻到第七页，看了纸角的折痕，又放回去。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "白医生，守夜怎么排。"
    "药箱盖扣上，白金明膝从箱盖上移开，才开口。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "八个人，两段，前半夜后半夜各四人。傅老年纪大，排前半夜炭盆边。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "明礼前半夜，我后半夜带裴砺。伤患那两位，夜里不排。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "我守得动，炭盆边正好。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "我前夜没问题，账册放怀里睡也睡得住。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "我后半夜，听安排。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "我报后半夜，裴砺一起，省得哨声叫人。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "剩下我和皇甫先生凑一段。钱袋我抱着睡，不算守夜。"
    "皇甫承宇把卷宗夹角对齐，尾尖压住包带，翻开夹页。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "两段四人，人手对得上。剩下一人补空。"
    "八道目光落到棺尾，晏文昭用杖尖把炭盆边一块石拨正。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "空那段，我补。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "你前半夜守了棺，后半夜连上熬不住。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "我补。"
    "白金明报完受限项，没再争，把两卷纱布按大小排回箱里。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "那后半夜五人轮。药箱和纸册都离炭盆三步，火星子飘过来烧不着。"
    "祝明礼把账册挪开三步，伸手又量了一遍。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "三步，量过了。"
    "傅敬堂往炭盆添了一块炭，铜烟杆横在膝上，不点火。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "三十年前也是这么排的。"
    "没人接话，炭盆里爆了一声。"
    "裴砺解开旧绑腿重新缠紧，起身绕棺室走一圈，落脚处都踩实了。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "前半夜的，炭别压太死，留口。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "记下了。"
    if wire_auto:
        jump vn9_ch07
    jump vn9_ch07

# ---------- Ch07 ----------
label vn9_ch07:
    $ vn3_bgm("suspense")
    scene bg vn9_zhang_ting  # asset-inject:bg
    # CG: CG08（图面与环境有差，靠正文圆）
    "黄昏的窗纸泛灰，正厅长案上摊着遗嘱第七页。"
    "晏文昭站在队尾，皮筒贴着内袋。"
    "骆鸣从侧廊进来，鼻尖还在动。"
    $ vn3_focus("luoming", "angry")  # asset-inject:focus
    luoming "回来了。"
    "他停下，耳朵转向墙面。"
    $ vn3_focus("luoming", "sad")  # asset-inject:focus
    luoming "靠墙那排旧案卷，往里数第四份封皮就脆了。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "柜面无旧匣，两侧都没看到系绳的栓。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "案那头夹层高，灰厚，人上去要搭手。"
    "晏文昭听完，没有立刻开口。"
    $ vn3_focus("yanwenzhao", "angry")  # asset-inject:focus
    yanwenzhao "案卷有几份是全的。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "前六份整，后头全脆了。"
    $ vn3_focus("yanwenzhao", "sad")  # asset-inject:focus
    yanwenzhao "多长。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "约莫十二页，到折角。"
    "裴砺走到长案头，用短棍敲了敲第一份案卷。"
    $ vn3_focus("peili", "angry")  # asset-inject:focus
    peili "声音是实的。"
    "他伸手按上去，案卷没散。"
    $ vn3_focus("peili", "sad")  # asset-inject:focus
    peili "我在案头守着，卷宗从我这里递。"
    "骆鸣解下麻绳卷，掂了掂。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "绳够长，捆卷就行。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "案头没栓，得另想。"
    "祝明礼掏出本子，凑到长案头看。"
    $ vn3_focus("zhumingli", "angry")  # asset-inject:focus
    zhumingli "各位，折角那段我先记下来。"
    $ vn3_focus("zhumingli", "sad")  # asset-inject:focus
    zhumingli "脆了六份，宽度约一掌半。"
    "铅笔在纸上停了停，他又补了一个位置记号。"
    "皇甫承宇翻开卷宗夹，尾尖压住包带。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "按文书看，这页在文书上，验法没限定。"
    $ vn3_focus("huangfuchengyu", "angry")  # asset-inject:focus
    huangfuchengyu "对灯或贴案，录上都算过。"
    "金诚捏着腕上的账串。"
    $ vn3_focus("jincheng", "angry")  # asset-inject:focus
    jincheng "受潮，鞋袜和口粮都得换防潮的价。"
    $ vn3_focus("jincheng", "sad")  # asset-inject:focus
    jincheng "对灯，绳子也算一笔。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "哪样便宜走哪样。"
    "傅敬堂拄着铜烟杆走到案边，左爪搭在案沿上。"
    $ vn3_focus("fujingtang", "angry")  # asset-inject:focus
    fujingtang "三十年前，这里压过这页纸。"
    $ vn3_focus("fujingtang", "sad")  # asset-inject:focus
    fujingtang "印就在……"
    "他停了半句，盯着墙面。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "在夹层里，看不见了。"
    "白医生蹲下来，试了试纸背的潮凉。"
    $ vn3_focus("baijingming", "angry")  # asset-inject:focus
    baijingming "纸凉，贴案半个时辰内可读。"
    $ vn3_focus("baijingming", "sad")  # asset-inject:focus
    baijingming "验完后生炭，一人一刻钟。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "药箱我先护，不能受潮。"
    "晏文昭走到长案头，弯腰按了按第五份案卷。"
    "纸页在指下陷了一点，又弹起来。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "前六份整的翻阅，后头不碰。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "裴砺守到案尾，回头接人。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "夹层那头高，明礼先记，绳子捆上头。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "瓦片先探灰。"
    "裴砺捡了块瓦片扔进炭盆，炭灰溅起，声音闷。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "厚处到指。"
    "骆鸣把辨味小本翻开，记了一行风向。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "风从西北窗来，厅内没异味。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "我带绳到案尾探卷。"
    "他把麻绳一头递给裴砺。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "验纸前我把账册包进油布。"
    "本子贴回胸前，他用左手按了按封皮。"
    "皇甫承宇把文书按角对齐，收进夹层。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "验纸实录，我到了夹层那头再落字。"
    "金诚数了数钱袋，贴身收紧。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "油布给我也包一份，契约不能潮。"
    "傅敬堂把烟杆换到右手，左爪摸了摸案沿的木纹。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "晏领队，先让我探第一块。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "我轻，散了也浅。"
    "晏文昭把头偏到一旁。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "裴砺先。"
    "裴砺把厚帆布肩带勒紧，走到第一份案卷前。"
    "案卷压出一声轻响，稳住了。"
    "骆鸣跟上去，耳朵贴住领口，一步步往前。"
    "灰从案缝里往上扬，落了傅敬堂的袖口。"
    "傅敬堂退后一步，把烟杆立在身侧。"
    "祝明礼蹲在案边，铅笔在本子上又画了一个记号。"
    "案卷尽头没入灰色的墙影，绳头在裴砺手里晃了一下。"
    "晏文昭站在案边，把皮筒从内袋取出，又放回。"
    "天暗下来，墙面最后一点光沉了。"
    "裴砺在案尾站定，回头。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "卷齐了，一份一份验。"
    "傅敬堂走到案边，左爪搭在旧木栓上摸了一圈。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "这栓是旧栓。"
    "他把烟杆立在栓顶，又收回来。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "三十年前，这里压过这页纸。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "两头压角，一天六回。"
    "墙影从栓根绕过去，卷出一道细纹。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "偏厢也封了，栓也拆了。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "只剩这两根，塞在灰里。"
    "晏文昭站到栓边，看那两根旧木。"
    "旧木黑着，顶端劈裂，案线以上积了一层薄灰。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "拆了多少年。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "老爷在的时候还在。"
    "傅敬堂停在这里，左爪把残片攥进掌心。"
    "裴砺已经收了物件，放人先放物，帆布包堆在祝明礼脚边。"
    "他沿案边往里间走，每步都用短棍点一下地面。"
    "祝明礼抱着本子跟了两步，停下。"
    "裴砺在一片旧砖地前蹲下，捡起一块瓦片扔进炭盆。"
    "炭灰很轻，瓦片沉了，没看到翻滚。"
    "他往前再走十步，又扔一块。"
    "瓦片入灰，被炭灰带出一截才沉。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "这里薄些，也脆。"
    "他脱了一只手套，探爪进灰里。"
    "爪子进去到腕，停了一息，抽出来。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "灰凉，灰层不止看着这个数。"
    "他抓起案边拳头大的旧木，踩上去试。"
    "旧木在脚底滚了半寸，他换脚，退回案边。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "瓦片不稳。"
    "沿这排再往前，案卷越来越稀，灰底露出来。"
    "他踏下去，靴底陷进半寸灰。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "灰。"
    "他退开，拍掉靴帮上的灰，回到里间。"
    "晏文昭站在旧栓边，没动位置。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "外间呢。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "外间宽，散卷，对不上。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "里间有一道窄缝，灰厚。"
    "傅敬堂低声接了一句。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "窄缝那处，从前也不能翻。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "夹层里有散卷。"
    "裴砺回头看他一眼。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "傅老走过？"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "三十年前，走的是夹层。"
    "傅敬堂停了半句，爪心把残片又收紧一点。"
    "墙面把最后一点天色压成灰的。"
    "祝明礼把本子翻开，凑到眼前看。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "按图上记号，此处标了夹层。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "但图是旧图，我先把这处圈出来。"
    "他用铅笔在边角画了个圈，笔尖停了一下。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "画了，作数。"
    "骆鸣从侧廊进来，鼻子朝案面动了两下。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "纸霉重，外间风顺，没有别的缝。"
    "他说完就站到高案，耳朵贴住领口。"
    "晏文昭把皮筒从内袋取出来，抽到第七页。"
    "纸角折痕朝下，他翻了一下，又合上。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "过不去，就列法子。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "一个一个排。"
    "裴砺把短棍靠在案边。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "一，找旧档。"
    "傅敬堂没应，头摇了一下。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "翻尽了，四壁没有偏厢。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "造不起。"
    "晏文昭短杖在地上一点，应了。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "二。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "二，里间窄缝，对灯取字。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "灰厚，卷要一份一份翻，绳要两道。"
    "骆鸣从腰后解下麻绳卷，掂了掂。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "绳够。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "三，外间贴墙，旧木不稳，灰底，不行。"
    "他数完三条，停了口。"
    "祝明礼在本子上记下三条，铅笔在第三条边又补了一笔。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "第三条我划掉，各位没意见吧。"
    "没人应声，他划了线。"
    "晏文昭把皮筒卷好，放回内袋。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "先查夹层。"
    "傅敬堂走到栓边，把烟杆横在两根旧栓中间比了一下。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "从前压角，就压在这里。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "压痕要到墙面一臂高。"
    "裴砺走过去，抬手在栓顶比了一下高度。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "比这个高，压痕对不上。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "贴栓腰，痕要斜。"
    "傅敬堂停住，看着墙面。"
    "墙影黑下去，栓只剩两个头。"
    "祝明礼在案边擦了擦指头，又翻了一页账册。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "查夹层，来回要多走二十步，我得记一笔工酬。"
    "金诚在背阴角坐下，把账串从腕上捋下来数了一遍。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "多耗二十步，算工酬。"
    "没人接他的话，他把账串挂回腕上。"
    "晏文昭朝夹层方向看了一眼，又看回案面。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "明天一早去。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "夜里不翻夹层。"
    "裴砺把短棍从案边拎起来，拎回厅内。"
    "傅敬堂还站在栓边，左爪垂着，残片没有放回皮囊。"
    "墙影最后压下来一道，落过他的袖口。"
    "他退了半步，退到干处，烟杆横抱在怀里。"
    "骆鸣的皮哨没有响，风把窗纸吹出细纹。"
    "祝明礼合上本子，把铅笔插回三枝的位置。"
    "裴砺把帆布包一个个提回众人脚边，脊背转向窗面。"
    "晏文昭最后看了一眼那两根栓。"
    "栓头在灰影里立着，绳头搭在近处那根上，落了灰。"
    "他把衣领拢了一下，转身朝厅内的高案走。"
    "傅敬堂跟在他身后半步，爪心的残片攥了一路。"
    "歇处设在离案三十步的高案边，背阴的一面靠墙。"
    "白金明把药箱搁在一条长凳上，掀开箱盖。"
    "他逐件点数：纱布两卷、药瓶五只、夹板一副。"
    "点完，他把五只药瓶按大小重新排进格子里。"
    "他从包底抽出那卷防潮布，抖开，铺在案上。"
    "药箱放进布中央，四角依次折上去。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "绳子给我。"
    "祝明礼从账册夹里抽出一截细麻绳递过去。"
    "白金明把绳绕箱体两道，收在提梁下打了个结。"
    "他提起来晃了一下，箱内没有响动。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "潮气不进。"
    "他把裹好的箱子靠在夹墙根，提梁朝外。"
    "祝明礼在本子上翻开新的一页，铅笔先在指间转了半圈。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "我把白日探的痕记下。"
    "他压低本子，就着最后的天光写。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "近栓三步，压痕及腰。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "五步以外，没过胸口。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "压痕走向，自西案斜向东，靠东一侧深。"
    "他把位置记号补在账册边角，折了一个小角。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "案中一块暗记，露头半掌，白日看见的。"
    "铅笔在同一行末点了一个点，又描了一遍。"
    "金诚蹲在炭盆边，账串从腕上褪下来，一粒一粒捻过。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "工酬怎么算。"
    "队里没人立刻接话。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "偏厢雇工，去夹层那头，来回，什么价。"
    "骆鸣从高案下来，鼻尖朝偏厢那头动了动。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "外间两间偏厢，空的。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "人空了有几天，炭是冷的。"
    "金诚起身，朝偏厢走了十几步，站在厢屋门前。"
    "门虚掩着，推开，里面只有一张长凳，凳面上有灰。"
    "他退出来，把门掩回原样。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "没人。"
    "他回到炭盆边，朝傅敬堂那边偏了偏头。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "傅老，三十年前这厅内几册档。"
    "傅敬堂坐在长凳上，烟杆横在膝上。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "三条。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "一册正本，两册……"
    "他停了半句，左爪在烟杆上摩了一下。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "两条怎么了。"
    "傅敬堂没有接下去，只应了一声。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "行，这条账先空着。"
    "他用指甲在账串上划了一道压痕。"
    "皇甫承宇在炭火光够得着的地方展开卷宗夹，文书四角对齐。"
    "他摘了手套翻纸，翻到附录那一页。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "今夜补一段。"
    "硬笔蘸墨，他先在纸边试了一小画。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "谷雨后第三日，宅院内正厅案前。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "案头现存旧栓两根，绳一条，无匣。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "靠墙偏厢两间，均无人居住，无旧仆应雇。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "同行八人，皆可为此作证。"
    "他落完字，举起来吹干，墨色在纸上沉住。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "记账的，报个时辰。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "戌时末。"
    "皇甫承宇把戌时末缀在段末，署名空着。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "附录留见证位，到夹层那头再署。"
    "他把纸页压平，卷宗夹合上，包带被尾尖压住。"
    "晏文昭在炭盆另一侧坐下，皮筒从内袋取出来。"
    "他抽到第七页，把纸贴到灯罩旁，纸背浮出一道旧字迹影，纸角有一道旧折痕，指腹压过。"
    call vn9_cg_mount_cg08  # CG 挂载: cg08
    "看了一会儿，他把纸卷回去，皮筒放回内袋。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "明礼。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "在。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "压痕的页，单独折角。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "折好了。"
    "晏文昭点了一下头，把半块口粮掰开一半，另一半收好。"
    "裴砺把最后一只帆布包码到炭盆背阴那面，脊背坐下，挡在风口。"
    "金诚把钱袋贴身塞好，账串重新挂回腕上。"
    "祝明礼数钱，先擦了指，数完两遍，报了一个数。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "夹层这一笔，先记零。"
    "皇甫承宇在夹页边把零字补录了一行。"
    "炭盆的炭烧短了一截，傅敬堂把两块新炭一块块码上去。"
    "两间空偏厢在外间黑着，没有灯。"
    "防潮布裹着的药箱靠在夹墙根，绳结朝外。"
    "账册边角的折痕上，铅笔点描过的那个点还在。"
    "卷宗夹附录那一页，见证位空着，纸角对齐。"
    "金诚捻过账串最后一粒，停在那道指甲压痕上。"
    "炭盆的火压低了，傅敬堂用灰盖了半边。"
    "晏文昭把皮筒从内袋取出来，放在膝上，又放回去。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "骆鸣，里间再看一趟。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "西面，二十步，无人。"
    "骆鸣说完，鼻尖又动了一下，耳朵转向夹层那头。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "案卷在夹层那头，绳索没解。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "明早怎么过。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "绳在，卷在。我摸过栓，栓没朽。"
    "裴砺往炭盆挪了半步，把挡风的背再压低一点。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "夹层工酬谁出。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "工酬按人头，我来付。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "付之前数两遍。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "是，我数两遍。"
    "祝明礼把文书夹翻开，凑到炭火光最近处看了一行，合上。"
    "皇甫承宇摘了手套，翻到卷宗附录那页。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "对灯之后，见证位要补两个人名。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "对灯再补。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "晏领队，格式我先备好，落字只差墨。"
    "皇甫承宇把空白的见证页单独抽出来，压在夹子最上面。"
    "白金明解开药箱外的防潮布，先点数。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "纱布两卷，夹板一副，抗感染的药还剩一格。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "一格够谁用。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "一个伤口，一次换药，受限。"
    "白金明把药瓶按大小重新排了一遍，箱盖合上，膝没离开。"
    "傅敬堂在炭盆边坐下，铜烟杆横在膝上，没点火。"
    "他左爪伸进旧皮囊，摸到那片残片，攥住，没拿出来。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "傅老，三十年前这厅内，档是什么样。"
    "傅敬堂没立刻开口。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "封皮比现在厚。"
    "他应完这一句，把烟杆往左挪了挪，没再开口。"
    "裴砺没追问，把绑腿解开一角，重新缠紧。"
    "晏文昭起身，走到夹墙那面，看那两间黑着的偏厢。"
    "门板虚掩，他推开一条缝，里面一股湿木味。"
    "他退出来，把门缝合回原位。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "金诚，明日工酬之外，加一夜厢钱。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "厢是空的，钱付给谁。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "付给栓。"
    "金诚捻了一下账串，没接话，只把指甲在串绳上压了一道。"
    "骆鸣从高案下来，顺风位绕回炭盆。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "风要转北，后半夜更冷。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "轮值守，我头一班。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "我第二班，皮哨两声是平安。"
    "骆鸣把皮哨从领口摸出来，又塞回去。"
    "祝明礼在账册边角的折痕处添了一笔，凑近看了位置记号，没描错。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "今日账面收平，只剩工酬待付。"
    "裴砺往炭盆里看了一眼，把一块歪掉的炭扶正。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "晏领队，睡吧，我在。"
    "晏文昭取出皮筒，看了一眼纸角折痕，放回去。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "明早先试栓。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "我先试，扔瓦片探栓。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "好。"
    "晏文昭靠着夹墙坐下，短杖横在腿上。"
    "傅敬堂把最后一块炭码齐，退后半步看了看。"
    "炭盆的火又矮了一截，灰盖住了大半。"
    "药箱的绳结朝外，防潮布的边角垂在夹墙根。"
    "金诚背靠背阴处坐下，钱袋贴身，账串收回袖里。"
    "皇甫承宇把夹页按角对齐，压进卷宗夹最底层。"
    "夹层那头黑着，绳索的栓在案边看不清了。"
    "裴砺把帆布包挪到晏文昭身侧，自己坐回风口。"
    "傅敬堂左爪里的残片没松开，烟杆偏在左边。"
    "祝明礼把铅笔收进袖袋，本子贴回胸前。"
    "骆鸣上了高案，耳朵贴住领口，不再动了。"
    "炭盆最后一点红火被灰埋住。"
    "夜里的风声比白天重，一阵一阵落在长案底下的地砖上。"
    "晏文昭把短杖靠到夹墙上，手在内袋口按了一下。"
    "皮筒还在，第七页的边角隔着布能摸出一点硬。"
    "裴砺在风口坐了一阵，起身绕到炭盆另一侧。"
    "他把短棍横在膝上，两只手掌摊开对着余温。"
    "傅敬堂的耳朵动了动，头没抬。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "裴砺，风从窗面上来的，坐这边缓些。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "行。"
    "裴砺挪过去，把旧绑腿解下来重缠了一圈。"
    "绑腿的结打在左踝外侧，勒出的一道印子还没退。"
    "祝明礼凑近炭盆剩下的灰，铅笔在账册边角画了个小记号。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "工酬三十文，厢夜钱另算，我先记在明日的账上。"
    "他数钱的时候先在袖口擦了指，铜钱两枚两枚分开摆。"
    "金诚的耳朵从背阴处转过来，账串没出袖。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "记我的名下，回来一起清。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "是，记金爷名下。"
    "皇甫承宇翻开卷宗夹的夹页，摘了手套才碰纸。"
    "笔尖蘸墨，落字前先吹了一下。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "今夜滞留偏厢，需记时辰与缘由。"
    "他写完抬头，看了一眼案边的旧栓。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "晏领队，起风封夹层这一节，由谁作证为妥。"
    "晏文昭把手从内袋收回来，目光落在旧栓的方向。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "守厢的。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "守厢的入了笔录，格式要另备一段。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "备。"
    "皇甫承宇把那段纸单独抽出，压在夹页最上层。"
    "白金明解开药箱，先点数，纱布卷三卷，药瓶按大小排过一遍。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "明礼，手伸出来。"
    "祝明礼把右手摊开，指尖还留着缠过布的印子。"
    "白金明咬开纱布一头，绕两圈，压住指根。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "换过药，受限是握笔，明日再用左手。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "是，我今夜就不碰笔了。"
    "他把铅笔从袖袋里退出来半截，又推回去。"
    "高案的旧凳上，骆鸣的鼻尖动了两下，皮哨没响。"
    "他顺着砖缝下来，走到案边，站定闻了闻风向。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "东南风，厅内没有生人气味。"
    "他从怀里摸出辨味小本，就着炭盆边记了一行风向。"
    "傅敬堂跟着挪到炭盆边，左爪的残片换到了右爪。"
    "他伸手摸了摸灰堆，又缩回来。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "这盆的炭，三十年前也是这么灭的。"
    "晏文昭的耳朵朝这边转了一下，没有接话。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "傅老，守厢的什么时候换班。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "鸡叫头一遍，他去栓边看绳。"
    "裴砺把短棍立在脚边，重新坐回风口，脊背朝外。"
    "帆布背带勒肩的地方磨得发亮，他换了边背包。"
    "金诚数了两遍钱袋，重新贴身收好。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "明日的工酬我预着了，值守要现钱还是记账。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "守厢的说只收现钱，文书另验。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "那就现钱，我出，记回头账。"
    "祝明礼在本子上补了一笔，重新贴回胸前。"
    "晏文昭起身，走到案边两步远的地方站住。"
    "绳索的栓塞在灰影里，绳子绷着，一动不动。"
    "他把短杖点了点地，又收回手。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "裴砺，鸡叫前叫我。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "好。"
    "他回到夹墙下，把皮筒从内袋取出来，横在腿上，看了一眼纸角折痕，又放回去。"
    "傅敬堂把最后一块炭推到灰堆边上，没点。"
    "铜烟杆偏在左膝上，烟锅是空的。"
    "骆鸣回到高案，耳朵贴住领口。"
    "风声一下一下，数得清。"
    "祝明礼把文书夹压进账册底下，闭眼靠住夹墙。"
    "皇甫承宇的笔录摊在膝上晾墨，尾尖压住包带。"
    "炭盆的灰又塌下去一层，盖住了最后一抹热。"
    "后半夜起了风，炭盆彻底冷了。"
    "晏文昭靠着夹墙，呼吸放得慢，没睡实。"
    "风声改了调子，一阵一阵变密。"
    "他睁开眼，先看窗面，再看栓上的绳索。"
    "绳头晃了，幅度不大。"
    "他站起来，走到案边，短杖伸出去探了探灰。"
    "灰是软的，杖头进去半尺。"
    "裴砺的声音从夹墙那头过来，压得很低。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "压痕深了。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "多少。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "半个手掌。天亮前还能深。"
    "晏文昭收杖，退回两步。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "叫醒其余人。"
    "裴砺没多问，起身挨个拍了拍肩膀。"
    "骆鸣最先醒，哨子已经咬在嘴边，没吹。"
    "他站上高案，鼻尖朝窗面动了三下。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "夹层没潮味。深的是灰层。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "夹层这头呢。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "绳还吃得住。架面晃。"
    "祝明礼已经把账册从文书夹底下抽出来，凑到火折子的光前。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "连夜翻还是等天亮，工酬不一样。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "夜查加多少。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "守厢人开口要三成。"
    "金诚把账串从腕上捋下来，指腹一颗一颗压过。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "三成买什么。买签不买命。"
    "白金明把药箱扣好，掌根压了压箱盖。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "夜里翻夹层，伤员坐不稳。绳子晃，站不住人。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "我背得动。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "你背得动，绑腿那处不答应。"
    "裴砺低头看了一眼自己的脚踝，没接话。"
    "傅敬堂最后一个站起来，左爪攥着旧皮囊的带子。"
    "他没说话，先走到栓边，蹲下去摸绳索的落灰处。"
    "摸了一下，又摸砖缝里的灰。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "三十年前也这么深过。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "傅老。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "……等了一个时辰。"
    "他说到这儿就停了，手还搭在绳上。"
    "皇甫承宇收起晾干的笔录，按角对齐，夹回卷宗。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "守厢人若肯搭手，夜查可行。不肯搭，责任没人担。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "问过了。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "口径是什么。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "搭手加一成，他收。"
    "金诚的指腹在账串上停住。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "加起来就是四成。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "四成。"
    "他不再补话，转身往偏厢那边走。"
    "祝明礼把铅笔咬掉笔帽，先在本子上记探步位，再记钱数。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "我先记两笔，回来一并平。"
    "晏文昭推开厢门，说了三句，回来的时候手里多了一张押签。"
    "他把押单递给皇甫承宇。"
    "皇甫承宇摘了手套，就着火折子的光翻夹页，看了两遍。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "画押是真的。工归他，押金留厅内。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "押金我出，记我账上。"
    "晏文昭点头，转头看向队列。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "白医生在中间。骆鸣先验。裴砺压尾。"
    "骆鸣把麻绳卷抖开，一头拴住案沿的环，一头绕在自己腕上绕了两圈。"
    "祝明礼把账册塞进怀里贴住，文书夹压在最上面。"
    "架面随着灰一颠一颠，木板缝里落下来一线灰。"
    "傅敬堂最后一个入席，入席前在栓边站了一息，把铜烟杆偏到左边挂好。"
    "人离案，绳索在手里一寸一寸放。"
    "灰影贴着案沿走，看不见底。"
    "晏文昭坐在案首，皮筒从内袋取出，横在膝上，手按着不放。"
    "夹层那头的火光一点一点近了。"
    "骆鸣的耳朵贴住领口，鼻尖朝外间方向。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "外间二十步，墙面宽。没东西。"
    "祝明礼低声报了一句压痕深浅，又记了一笔。"
    "案底擦过一处旧木，晃了一下，又稳住。"
    "裴砺的手掌按住案沿，没松。"
    "火光到了案首正前方，栓在灰里立着。"
    "案底触到灰，停住。"
    "晏文昭先把皮筒收回内袋，站起来，离了案。"
    "靴底沾起干尘半寸，他站稳，转身伸手。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "白医生，先下。"
    "白金明拎着药箱踩过来，落地，膝弯压了压，站住。"
    "其余人一个一个离案。"
    "裴砺最后跳下来，肩上背带勒出的印子顺着衣领露出一截。"
    "晏文昭回头看了一眼旧处。"
    "夹层那头的火光还亮着，押签的钱已经付讫。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "工酬四成，押金一笔，都记了。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "记了就行。往哪走。"
    "骆鸣站上案头高处，鼻尖动了三下，报了方位。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "东北，二十步，有厢。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "走。"
    "队列动起来，晏文昭压在队尾。"
    "他走了几步，停了一下，把皮筒又从内袋里摸出来，隔着布按了按，再放回去。"
    "地上留下一行脚印，很快被落灰盖住了最前面几个。"
    "祝明礼边走边在账册边角画了一个记号，画的是案，加一横。"
    "傅敬堂走在队中，左爪始终攥着旧皮囊的带子，步子比谁都轻。"
    "骆鸣吹了两声哨，短，平。"
    "风声落在队伍后面，一阵一阵，越来越远。"
    "厢是木板隔的，顶上压着半张旧毡。"
    "守厢老仆从厢里出来，手里拎着一根火签。"
    "偏厢早封了，你们来看什么。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "看夹。"
    "晏文昭往前站了两步，占了厢前那块空地。"
    "守厢老仆的耳朵塌了塌，把棍子靠回厢柱上。"
    "三十年没开箱了，老爷子那辈还有一只旧木匣。"
    "傅敬堂从队中走出来，左爪搭在厢柱上，先摸了摸砖缝。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "三十年前有匣。"
    "守厢老仆凑近看了看他，看了两眼才认出来。"
    "你是傅家那个小跟班？"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "是。"
    "守厢老仆不再问了，转身回厢里坐下。"
    "晏文昭沿案头往外间走，裴砺跟在他右手边。"
    "旧档只剩栓子，封皮朽断，断口压在灰里发黑。"
    "裴砺捡了块瓦片扔进炭盆，瓦片飘出去半尺就沉了。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "灰厚，不能翻。"
    "骆鸣站上高处的旧栓，鼻尖动了几下，然后低头看了看外间。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "外间三百步，墙面窄些，但灰潮一样。"
    "祝明礼把账册贴在胸前，凑到旧档断口最近的地方看。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "旧栓是柏木的，两根还在灰里立着。"
    "皇甫承宇站在干处，摘了手套，翻开卷宗夹。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "此地需录现状。"
    "白金明把药箱放上一块干砖，掀开盖点了一遍数。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "箱身受潮，纱布还能用，先垫高。"
    "金诚找了背阴的厢角站着，把钱袋按在身侧，数了一遍账串。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "夹层工省了，雇工钱省不了。"
    "晏文昭走到旧栓前，伸手推了推靠外的那根。"
    "栓子晃了晃，没有倒。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "两根栓，能用。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "怎么用。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "绑绳，走栓。"
    "骆鸣从腰后抽下麻绳卷，掂了掂分量。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "绳只有一卷，夹层太宽。"
    "晏文昭回头，看了一眼傅敬堂。"
    "傅敬堂站在厢柱边，左爪攥着皮囊带子，没有说话。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "栓，当年也这么两根。"
    "他的话停在那里，后半截没有出来。"
    "祝明礼翻开账册，用铅笔在边角画了一道，又画了一道。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "先记下来。"
    "皇甫承宇翻到夹页，把硬笔蘸了墨，吹了吹笔尖。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "录在见证附录之前，需晏领队定个次序。"
    "皮筒取出搁在膝上，晏文昭没有开。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "先定事，再定路。"
    "风声从案头那边传过来，一下一下。"
    "守厢老仆在厢里添了块炭，火星溅出来，又灭了。"
    if wire_auto:
        jump vn9_ch07_a
    else:
        menu:
            "先捆紧药箱账册防潮，再议对灯":
                $ flag_辎重防水 = True
                jump vn9_ch07_b
    jump vn9_ch08

label vn9_ch07_a:
    "贴墙先探可验的痕处，把夹层方位一寸寸定死，记号留在墙缝里。"
    "骆鸣贴着壁根走了一趟，鼻尖顺着砖缝扫，耳朵留意夹层动静。"
    "裴砺守在道口，短棍横在身前，听着上头廊下的脚步。"
    "皇甫承宇把探到的痕位逐条录进见证附录，纸角对齐。"
    "方位先落定，后头取页才不至于在夹层里摸黑。"
    jump vn9_ch08

label vn9_ch07_b:
    "药箱账册先捆紧防潮，纸角裹进油布，行李压在背风一侧。"
    "祝明礼把路条夹外头又缠一层布，边角掖进包带底下。"
    "白金明蹲在箱边，把药瓶逐只塞进棉套，瓶底朝里排齐。"
    "骆鸣绕着行李嗅了一圈，潮气没渗进纸册缝。"
    "纸册药份一路都护住了。"
    jump vn9_ch08

label vn9_ch07_c:
    jump vn9_ch08

# ---------- Ch08 ----------
label vn9_ch08:
    $ vn3_bgm("day")
    scene bg vn9_shu_fang_wai_jian  # asset-inject:bg
    # CG: CG09（图面与环境有差，靠正文圆）
    "耳房翻册声比来时密，册绳上结的潮气一阵阵往案面翻。"
    "晏文昭站在地砖上，先把皮筒从袖口移进内袋，按了第七页的位置。"
    if flag_辎重防水:
        "前夜捆紧的油布裹着纸册，一路没受潮；开箱时纸角齐整，没有脆折。"
    else:
        "纸册只按寻常包裹带着，夹层潮气侵了边角；祝明礼当场把发脆的纸角补记一笔。"
    "裴砺把厚帆布背带在肩上绕了两圈，短棍插在腰后。"
    $ vn3_focus("peili", "angry")  # asset-inject:focus
    peili "先核人，再核册。"
    $ vn3_focus("zhumingli", "angry")  # asset-inject:focus
    zhumingli "各位，我把账册和文书夹捆在一起了。"
    "祝明礼把卷宗夹塞进裴砺背带侧面的布套，本子贴在自己胸前。"
    "骆鸣蹲在案侧，把册绳一头拴在耳房旧栓上，拉了两下，绳身绷直。"
    $ vn3_focus("luoming", "angry")  # asset-inject:focus
    luoming "尘层过腰，中间册厚，贴绳外间一侧。"
    "裴砺捡了一块瓦片进炭盆，炭灰起来就被风斜了。"
    $ vn3_focus("peili", "sad")  # asset-inject:focus
    peili "上来。"
    "祝明礼扶着裴砺的手臂上前一步，双臂拢住卷宗夹，册子横在两人中间。"
    "裴砺一手扶册绳，一手托住祝明礼的肘弯，探步先迈左脚。"
    "尘到腰时他把身子压低，背脊朝里间侧过去，挡住挤力。"
    "晏文昭在地砖上看着两人核到案心，裴砺换了一口气，继续挪步。"
    "案那头的木栓被拽得晃了一下，骆鸣在外间候着第二趟的绳头。"
    "裴砺把祝明礼让到案那头的干砖，先让人，再解布套，卷宗夹递到祝明礼手里。"
    $ vn3_focus("zhumingli", "sad")  # asset-inject:focus
    zhumingli "册子没潮。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "回来。"
    "裴砺从案那头折返，肩带勒肩的旧痕在衣上透出来，他换了个肩膀搭。"
    "这趟上前的是白医生的药箱，箱盖被裴砺用带子压住，账册单独塞进布套。"
    $ vn3_focus("baijingming", "angry")  # asset-inject:focus
    baijingming "箱里六瓶，核册后我先点数。"
    "裴砺抱上药箱探步，这次扶绳的手换成右手，左手护着箱底。"
    "尘推上来，他停了半步，把重心往外间挪了半尺，再走。"
    "药箱上案，白金明当即开箱，先点数，瓶子按大小排回原位。"
    $ vn3_focus("baijingming", "sad")  # asset-inject:focus
    baijingming "六瓶都在，纱布卷潮了一角。"
    "骆鸣的笔停在名册第七个名字上，皮哨咬在嘴边，跟着第二趟探步。"
    call vn9_cg_mount_cg09  # CG 挂载: cg09
    "他不抱册子，只牵着绳走，耳朵贴住领口，脚探一步走一步。"
    "到案心时他停住，鼻尖动了两下，才继续挪步上案。"
    $ vn3_focus("luoming", "sad")  # asset-inject:focus
    luoming "灰凉，中间那段脚底打滑，后头的人站我站过的地方。"
    "金诚在地砖上把钱袋从腰间转到胸口贴身收好，账串挽在左腕上。"
    $ vn3_focus("jincheng", "angry")  # asset-inject:focus
    jincheng "这趟耳房收的钱，记我账上。"
    "没人接话，金诚自己抓住里间的绳，一只脚先探进尘里。"
    "灰凉，他吸了口气，手上的账串往腕里又绕了一圈，一步一步往案心挪。"
    "到中间他脚下一滑，抓绳的手指扣紧，掌垫勒出白印。"
    "骆鸣在案那头伸手，金诚抓着那只手借了半分力，自己扶绳上了案。"
    $ vn3_focus("jincheng", "sad")  # asset-inject:focus
    jincheng "绳要收好，回头还得用。"
    "裴砺最后一个折回来，站在地砖上理了理旧绑腿，尘顺着腿缝往下落。"
    "晏文昭走到墙线边，摸了摸内袋，皮筒还在第七页的位置。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "傅老下一趟，你的物件我背。"
    "傅敬堂没在耳房，地砖上只放着他的旧皮囊和铜烟杆。"
    "晏文昭把皮囊拾起来递给裴砺，烟杆自己收进袖侧。"
    $ vn3_focus("yanwenzhao", "angry")  # asset-inject:focus
    yanwenzhao "他在偏厢，先核物件。"
    "裴砺把背带又换了个肩膀，勒痕压在旧痕旁边。"
    "晏文昭从内袋取出皮筒，看了一眼，又放回去。"
    "骆鸣把麻绳从旧栓上解下，卷成一卷，皮哨两声。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "案那头干净，没有新味。"
    "金诚蹲在干砖上，把账串从头捋到尾，指甲划过今日的绳上开销。"
    "风声在身后继续响，地砖上只剩下一摊摊落下来的尘印。"
    "裴砺把旧绑腿拆下来，换上新布，一圈一圈裹到膝盖。"
    "晏文昭转身朝偏厢的方向看了一眼，又转回来。"
    $ vn3_focus("yanwenzhao", "sad")  # asset-inject:focus
    yanwenzhao "物件核完，天黑前收绳。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "听你的。"
    "裴砺抱起白医生的药箱朝案边走，祝明礼抱着账册跟在第二步。"
    "金诚把账串收进钱袋，钱袋贴身压回胸口，最后一个跟上。"
    "地砖上的风声没停，麻绳卷在骆鸣手里挂稳了。"
    "晏文昭压在队尾，短杖点了一下干砖，跟着走。"
    "耳房外的案口只剩两根系栓的旧木橛，系册的绳子空垂在墙面上。"
    "骆鸣站在高处顺风的位置，鼻尖动了两下，耳朵贴向外间。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "外间两百步，没有匣痕，匣被人取走了。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "按文书看，耳房在契上写明有册可核。"
    $ vn3_focus("huangfuchengyu", "angry")  # asset-inject:focus
    huangfuchengyu "这条我得补录进卷宗。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "取匣的钱白花了，这笔我记在耳房头上。"
    "裴砺走到案边，捡起一块瓦片扔进炭盆，听了听炭声。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "灰到腰。中央有潮气，人过得去，药箱过不去。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "药箱不能潮，里面两份抗感染的药见了潮就废。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "傅老左爪旧蜷，不能自己上高案。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "那我扶。一趟一个，先送药箱，再送人。"
    "骆鸣把麻绳卷解开，一头拴在里间的木橛上，另一头缠在自己手腕上。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "绳我来牵，位置我报，你们只管踩我报的落脚点。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "我把人数记一下，八人一册，来回共九核。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "每核一趟我在本子上画一道。"
    "祝明礼把八人位次册摊在案上，第七行被人刮过，纸毛起了一道；晏文昭把皮筒从内袋里取出来，翻到第七页，看了一眼纸角的折痕，又放回去。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "我最后一个核，先看前几趟稳不稳。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "裴砺，你的左腿省着用，最后一趟换我扶。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "最后一趟还是我。你的腿不能探步。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "到了案那头再说。"
    "裴砺把厚帆布肩带上肩，药箱抱在胸前，先上了案。"
    "炭声在他腰际散开，骆鸣的绳子绷成一条直线。"
    "第一趟核了，第二趟核了，祝明礼在干砖上画满了三道铅笔痕。"
    "第四趟是傅敬堂，裴砺把他扶到身侧，傅敬堂的铜烟杆横咬在嘴里，左爪攥着他的袖口。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "傅老，抓稳，中间两个大步。"
    "傅敬堂低低应了一声，尘层没过裴砺的胸口，又退下去。"
    "到第五趟，天已经压暗，地砖只剩轮廓。"
    "祝明礼画下第五道，抬头数了数案那头的人影。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "还剩我、金爷、裴砺、晏领队，四趟。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "先送我，钱袋不能潮。"
    "第六趟核了，第七趟是祝明礼，他本子贴在怀里，铅笔咬在嘴里。"
    "案那头只剩下晏文昭一个人，裴砺折身回来，墙线从他胸口往下退。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "换我。你的左腿今天探步七趟了。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "晏领队，最后一趟，我扶你。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "我重复一遍，换我。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "我重复一遍，我背你。"
    "两个人在地砖上站了对着一口气，裴砺先转身蹲下去，肩带拖在尘里。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "上来。天黑了。"
    "晏文昭看了一眼墙面，把短杖横咬进嘴里，扶上裴砺的臂。"
    "裴砺起身，尘到腰，第一段走得很稳，骆鸣的绳子在他手边抖。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "中点偏右，下一步踩大石，再偏左。"
    "裴砺踏向那块大石，地砖下有一道棱，左小腿撞了上去。"
    "炭灰炸开，他晃了半步，膝盖一沉，两个人往外间偏出去半尺。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "绳！攥绳！"
    "骆鸣的麻绳绷直，裴砺的右手扣死绳子，硬把两个人拖回线内。"
    "晏文昭的短杖点进尘里，撑住了第三步。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "踩稳，走你的步子，不要快。"
    "裴砺没有回话，左腿每一步都先探后落，剩下的十几步走了平时两倍的时间。"
    "上案的时候他先让人，再松肩带，左腿一软，单膝砸在干砖上。"
    "白医生的药箱已经在案那头了，他从金诚手里接过纱布卷，走到裴砺身边蹲下。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "裴砺，左小腿下段，让左腿伸直。"
    "绑腿布一圈圈解开，布底渗出的尘混着血，把旧布浸透了。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "棱口一道，两寸，不深。旧伤的位置肿了，按下去他手会缩。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "处置，清创，压纱布。受限项，今夜负重只许右肩，左腿不背人。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "纱布压上就行，明早能走。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "能走，我不说不疼。"
    "晏文昭蹲下去，把那截浸透的旧绑腿布从尘里捞起来，拧了一把，尘落回地砖。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "布收着，别扔。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "旧布留着做什么。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "你说留就留，我说留就留。"
    "裴砺没再开口，白医生把绷带咬住一头，一圈一圈裹到膝盖。"
    "祝明礼在账册边角画下第八道铅笔痕，又补了一行小字。"
    "骆鸣收绳，一圈一圈缠回麻绳卷，绳子末端落着尘。"
    "裴砺扶着白医生的肩站起来，左腿虚点着地，试着走了两步。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "能走。背包换右肩。"
    "他把帆布背带从左肩卸下来，勒上右肩，背带勒肩的旧痕还留在左边。"
    "晏文昭从内袋取出皮筒，又放回去，短杖点了一下干砖。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "进耳房，生炭，白医生今晚看一次腿。"
    "裴砺跟在队里，右肩背包，左腿每一步都先探后落。"
    "地砖上留着一摊摊尘印，那截旧绑腿布拧过一遍，搭在骆鸣收好的麻绳卷上。"
    "祝明礼擦了擦手指，把铅笔收回袖里，账册贴回胸前，最后一个跟上。"
    "过地砖到案那头，队伍在一间背阴的厢屋前停住。"
    "骆鸣捡了炭块，金诚数了两遍钱袋又系回腰上。"
    "炭盆就地摆开，傅敬堂把炭一块块码齐，火起了。"
    "干衣一件件搭上凳背，热气贴着炭盆往上走。"
    "白金明蹲在裴砺左腿旁，先开药箱点数，再让裴砺坐平。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "裤腿卷上去，别动。"
    "他的手掌按在膝下三寸，一寸一寸往下压。"
    "裴砺的尾巴扫过地面，又停住。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "骨头没断。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "那就好。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "筋络伤了，踝上关节也损了些。"
    "他咬开绷带一头，缠上，缠到第三圈时膝压住箱盖。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "日后跑腿、负重，这条腿受限。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "受限多少，你说个数。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "重担上不了肩，平地可行，高案要人搭手。"
    "裴砺低头看了一圈绷带，没再问。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "换肩背了，记下就行。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "今晚少受寒，明早再查一次。"
    "祝明礼右手僵着，左手从炭盆边凳上拿起一件烘干的衣。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "裴砺，干衣。"
    "他左手递过去，右手垂在身侧，五指没张开。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "你那手也看看。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "白医生说先烘，僵得还不算重。"
    "他把第二件衣也递过去，本子贴着胸口，没打开。"
    "皇甫承宇把卷宗夹搁在膝上，纸角对齐，没有翻页。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "伤情宜记一笔。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "我记，左手写得慢，先生等等。"
    "他抽出铅笔，本子摊在膝上，一笔一笔落字。"
    "金诚挪到背阴处坐下，账串挂在腕上。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "药又减一份，这份算谁的。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "算队里的，记我箱上。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "行，账上走一笔。"
    "他指甲在契约上压了一道，没抬头。"
    "骆鸣把旧绑腿布从麻绳卷上取下，搭到炭盆边最热的凳背上。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "裴砺，布干了给你裹上。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "先裹腿，布留着。"
    "炭盆里一块炭烧断了，傅敬堂伸手又码上一块。"
    "晏文昭起身，沿厢屋往回走，站到耳房的地砖上。"
    "傅敬堂拄着铜烟杆跟出来，停在晏文昭身后两步。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "晏领队，望什么。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "傅老在案边，等最后一个。"
    "傅敬堂低了一声，没接话，左爪垂在身侧。"
    "案那头尘雾散开，耳房的栓子还立着，绳子空垂。"
    $ vn3_focus("fujingtang", "angry")  # asset-inject:focus
    fujingtang "老爷当年核这册，也是傍晚。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "嗯。"
    $ vn3_focus("fujingtang", "sad")  # asset-inject:focus
    fujingtang "绳子那时候粗些。"
    "晏文昭没回头，短杖在地砖上点了两下。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "都过来了，一个不缺。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "我在这儿再站站。"
    "晏文昭把皮筒从内袋取出，贴着掌心放了一会儿，又放回去。"
    "厢屋前火光一跳一跳，衣裳的影子在凳背上晃。"
    "祝明礼左手举着本子凑到火边，吹了吹墨迹，铅笔收回袖里。"
    "裴砺靠着长凳，左腿伸直，右肩背包没卸。"
    "傅敬堂仍在案边，铜烟杆拄地，望着耳房那头。"
    "炭盆边添了最后一筐炭，骆鸣把麻绳卷挂上窗钩晾着。"
    "炭盆里的炭烧过半，白金明把药箱搁在长凳上，膝压住箱盖。"
    "他先点数纱布卷，再取夹板，一件一件排在火光照得到的地方。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "裴砺，左腿，解开绑腿。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "嗯。"
    "裴砺撑着长凳坐直，右肩上的背包先卸下来，放在人够得着的位置。"
    "旧绑腿一圈一圈解开，布底下小腿肿得发亮。"
    "白金明两指按下去，停了一息，再按另一处。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "这里，疼不疼。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "疼。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "这里。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "不疼。"
    "白金明报完部位，报处置，声音一直是平的。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "旧伤裂了，骨缝没对回去。今晚正骨，夹板固定。往后这条腿，长路走不了快，负重减半。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "能走。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "能走，受限，不复原。"
    "裴砺没接话，把绑腿布卷起来，塞进包侧。"
    "祝明礼左手执笔，把受限两个字记进本子，笔尖顿了一下。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "这条要入册吗。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "入。"
    "晏文昭走过来，在炭盆另一侧站定，占住了上风口。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "白医生，多久能拔夹板。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "四十天打底，走动要看他自己。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "好。"
    "晏文昭说完就退回原位，皮筒在内袋里，没动。"
    "白金明咬开绷带一头，手劲稳，夹板贴着腿骨放下去，一圈一圈缠。"
    "裴砺咬着牙没出声，掌垫抠进凳缝里，抠出几道白印。"
    "缠到最后一圈，白金明拿膝压住箱盖，腾出手打结。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "今晚别动，明早试三步。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "行。"
    "骆鸣从高案下来，鼻尖动了动，在炭边站定。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "裴砺，往后背带换个肩，别压右。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "知道。"
    "骆鸣没再展开，转身去收晾着的麻绳。"
    "金诚坐在背阴处，把账串从腕上撸下来，指头一颗一颗捻过。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "夹板、纱布、药，记谁的账。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "记公账，我来对。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "对完报我一声。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "好。"
    "金诚把账串挂回腕上，钱袋贴身收好，没再多问。"
    "皇甫承宇在火光边缘翻开卷宗夹，文书按角对齐。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "护卫减员属行程变项，需一笔补录。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "写。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "口令我念一遍，护卫裴砺，左腿旧伤，永久受限。晏领队认不认。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "认。"
    "皇甫承宇落笔，写完把纸举到火边吹干墨，再夹回卷宗。"
    "裴砺听着，脊背仍挡在风口，没抬眼。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "晏领队。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "说。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "背包我还能背，换肩，减半。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "减半。打的时候，你站我前面，不用动腿。"
    "炭盆里一块炭烧断，塌下去，火星溅在砖地上灭了。"
    "傅敬堂这才从案边走过来，铜烟杆拄地，步子放轻，在炭盆边坐下。"
    "他把炭一块块码齐，码完看了裴砺的腿一眼，没开口。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "傅老，我这腿，三十年前您守过那个岗，也够用。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "够用。"
    "傅敬堂应了一声，后半句停在嘴边，拿起铜烟杆，没点火。"
    "白金明收药瓶，按大小排回箱里，纱布卷数目点完才合盖。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "裴砺，夜里腿抬高，垫这个包。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "包里是口粮。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "口粮也行。"
    "裴砺把背包挪到腿下，右肩背带勒出的印子在火光里发红。"
    "晏文昭蹲下来，把半块口粮掰开，一半递到裴砺手里。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "吃。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "你呢。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "有。"
    "裴砺接了，没再问。"
    "祝明礼在本子边角画了个记号，标下耳房的位置，然后合上本子，贴回胸前。"
    "骆鸣吹了两声皮哨，短，隔着墙面没回音，他把哨子收进怀里。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "平安。"
    "炭盆的炭又矮了一截，傅敬堂把最后两块炭码上去，码得齐。"
    "裴砺靠着长凳，左腿架在背包上，夹板在火光里泛着白。"
    "白金明在本子上写下最后一行，明早试三步，然后合上药箱，掌垫压着箱扣扣好。"
    "炭盆只剩一层红炭，夜风贴着墙面过来，皇甫承宇把卷宗夹挪到背阴那侧。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "明日核册到案那头，笔录须在封册前落完。"
    "祝明礼翻开本子，铅笔凑到纸面。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "我把工酬先记上，工酬按人头算，八人加册档。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "册算半份工，我压过价。"
    "金诚摘下账串，就着炭火数了一遍，指甲挨个拨过珠面。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "两遍都平，明早付。"
    "晏文昭坐在炭盆另一侧，皮筒从内袋取出来，搁在膝上，没有打开。"
    "傅敬堂在炭边坐下，左爪摊开，掌心里那角旧纸片被火光照得发黄。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "三十年前，耳房在外间二十步。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "现在在这里。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "是，老爷立的栓还在，我方才摸过。"
    "皇甫承宇翻开夹页，抽出一张，用指腹压平纸角。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "耳房易位不算违约，文书只认到册，不认旧栓。"
    "傅敬堂没接话，把纸角收回左爪，攥住了。"
    "骆鸣站起来，走到案边几步远，鼻尖朝外间动了动。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "匣在外间，隔着墙，约四间。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "明早几时取。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "看风，顺风半个时辰。"
    "裴砺把左腿从背包上放下来，试了试，没起身，重新架回去。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "白医生，明早三步之前，绑腿再紧一遍。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "可以，绑腿松紧我夜里起来查一次，你只管走满三步。"
    "白金明说完，把药箱往身边挪了半尺，掌垫搭在箱盖上。"
    "晏文昭把皮筒翻了个面，看背面，又翻回正面，收回内袋。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "核完往西，偏处走傅老说的旧档。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "偏处多两日，到期限前尚有余量。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "余量是钱，两日口粮我记补给。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "补给账我在册上留了空行，到了再填实数。"
    "金诚把账串挂回腕上，换了背阴那侧坐，钱袋按了按，贴身收好。"
    "火塘的炭塌了一下，傅敬堂用铜烟杆拨了拨，没点火，烟杆头对着炭堆。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "值守姓齐，那时节。"
    "他停住，烟杆头转了半圈。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "人应当不在了。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "匣还在就行。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "是。"
    "骆鸣回到火边坐下，辨味小本翻开，就着火光记了风向，合上。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "后半夜风转向，东南。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "那匣取得快。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "嗯。"
    "祝明礼数了一遍怀里的文书夹，擦了指头，把铅笔归回三枝，插好。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "文书八张，齐全，耳房查验时我递。"
    "晏文昭点头，短杖横在膝上，手搭在杖头。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "裴砺守前半夜，骆鸣后半夜，守厢人歇。"
    "裴砺扶着长凳起身，把背包挪到炭边，坐上去，短棍横在腿前。"
    "炭火又矮了一线，傅敬堂把烟杆收进怀里，靠住长凳，尾巴绕到腿边。"
    "白金明吹熄了灯芯，药箱锁扣咔的一声。"
    "晏文昭最后看了一眼墙面，黑得看不见案那头。"
    "他把短杖收好，靠火躺下，内袋那一侧朝上。"
    "裴砺往炭盆添了半块炭，火头压低，宅院内耳房的风声一下一下，敲到后半夜。"
    "后半夜风声没变过，炭火烧成一层红皮。"
    "晏文昭睁眼时，裴砺坐在原位，短棍搭在膝上，耳朵朝墙面偏着。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "换。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "没动静。"
    "裴砺起身让座，短棍别回腰后，背包挪到晏文昭够得着的地方。"
    "两人在炭盆侧错身换位，兵器各归各手，不经第三人交接。"
    "骆鸣已经在炭边坐直，鼻尖朝窗面动了两下。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "顺风，南偏东，无生人气。"
    "晏文昭把短杖横在腿上，坐进裴砺让出的位置。"
    "他从内袋取出皮筒，捏了捏，又放回去，贴身那一侧压平。"
    "墙面黑着，案那头只有一点守厢灯的光。"
    "傅敬堂睡得浅，晏文昭一动，他的耳朵先抬起来。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "晏领队，后半夜冷。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "不冷。"
    "傅敬堂应了一声，尾巴重新绕住腿，没再动。"
    "骆鸣站到耳房高案上，背阴，耳朵贴住领口。"
    "晏文昭数着风声，一下，一下，数到第三十下，天边灰了一线。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "裴砺，东边灰了，册页在动。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "叫醒他们。"
    "骆鸣两声皮哨，短而平。"
    "火边的人依次坐起，白金明先开药箱，点了一遍数，再合上。"
    "金诚蹲在火边，钱袋从怀里摸出来，数了两遍，贴身收回去。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "工酬我付，头一个上案的是我。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "人先走，钱后付。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "记下，一笔。"
    "金诚把账串在腕上转了半圈，不再开口。"
    "祝明礼把文书夹从怀里取出，贴在胸前，指头在夹面上按了一遍。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "文书我按上案顺序排好，查验时一张一张递。"
    "皇甫承宇翻开卷宗夹，摘了手套，指腹把纸角对齐。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "耳房查验须落墨签押，印泥我带在身上。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "落押在案首，不出耳房。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "可以，案首见。"
    "天灰得快了，墙面浮出案那头的影子，翻册的纸声一下一下近了。"
    "裴砺勒上厚帆布背带，试了试，换到另一肩。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "都起来，列队。"
    "守厢仆从厢里出来，往炭盆里看了一眼，把余烬踩平。"
    "晏文昭起身，把皮筒从内袋取出，捏在左手里，又贴回内袋。"
    "傅敬堂蹲下去，把炭盆边的炭一块块码回原处，码完才起身。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "我三十年前，就是在这张长凳边上等册。"
    "他没说下去，铜烟杆从怀里摸出来，攥在左爪。"
    "白金明背起药箱，膝头压了压箱盖，锁扣咔的一声。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "上案后伤病员靠案尾，我坐他们旁边。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "裴砺排案首，骆鸣案尾，其余居中。"
    "纸声停了，册页合上，绳索收上来。"
    "晏文昭接住绳索，在木栓上绕了两圈，收紧。"
    "金诚已经站到最前面，钱袋拿在手里，掌心朝上给值守看了一眼。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "八个人，一册档，先对册。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "不议，按耳房牌价。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "贵了一成，记我账上，回头找守册的补。"
    "值守把案沿让出半步，裴砺先踏上去，踩了两脚，回身站定。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "板稳，上来。"
    "祝明礼排在中间，本子贴着胸，一笔一笔数人上案。"
    "皇甫承宇上了案，站在案首一侧，卷宗夹抱在身前，尾尖压住包带。"
    "傅敬堂最后上案，左爪扶了一下案沿边缘，脚步很轻。"
    "骆鸣站到案尾，鼻尖朝墙面动了两下，报了一声。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "灰厚，东北向，离案三丈。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "收绳。"
    "晏文昭站在裴砺身侧，短杖拄在案沿上，手搭在杖头。"
    "册合上，纸声从册底一阵阵顶上来。"
    "他回头看了一眼，耳房的凳脚缩成一条黑线。"
    "他按了按内袋，皮筒还在肋骨那侧。"
    "案首翻页，天亮出第一层灰色，傅敬堂攥着烟杆，站到了案尾最边上。"
    jump vn9_ch09

label vn9_ch08_a:
    jump vn9_ch09

label vn9_ch08_b:
    jump vn9_ch09

label vn9_ch08_c:
    jump vn9_ch09

# ---------- Ch09 ----------
label vn9_ch09:
    $ vn3_bgm("suspense")
    scene bg vn9_hou_yuan  # asset-inject:bg
    # CG: CG10（20261202 正文已按现图回写贴合；图未动，未硬挂）
    "后院霜夜，露天铁柜蹲在石基上，地面积着薄霜，灯影把柜缝照出一道深影。"
    call vn9_cg_mount_cg10  # CG 挂载: cg10
    "骆鸣停在库房门口，鼻尖朝风动了两下。"
    $ vn3_focus("luoming", "angry")  # asset-inject:focus
    luoming "风里带旧纸味。"
    "他退半步，让开柜道，示意后面的人跟上。"
    "晏文昭压在队尾走上来，短杖点地，杖尖在霜地上一点，霜粒贴着石基散开。"
    $ vn3_focus("yanwenzhao", "angry")  # asset-inject:focus
    yanwenzhao "旧库房。"
    $ vn3_focus("luoming", "sad")  # asset-inject:focus
    luoming "里间三格，没有活人味。"
    "晏文昭把手按在胸前皮筒上，隔着衣料压了一下。"
    $ vn3_focus("yanwenzhao", "sad")  # asset-inject:focus
    yanwenzhao "走。"
    "裴砺走到门口，把背带往上提了提，脊背转向柜道站定。"
    $ vn3_focus("peili", "angry")  # asset-inject:focus
    peili "队尾收拢，别碰封条，碰裂了费手续。"
    "祝明礼贴着裴砺身侧走过，账册抱在胸前，本子边角已经磨出毛边。"
    $ vn3_focus("zhumingli", "angry")  # asset-inject:focus
    zhumingli "各位，这排柜的图上没标户头，我先记一笔未对册。"
    "他抽出铅笔，在本子上划了一道，指头冻得发僵，划了两回才划直。"
    "金诚蹲到铁柜前，爪指拨转柜锁，账串绕在腕上；晏文昭持杖立在旁侧盯住柜口。"
    $ vn3_focus("jincheng", "angry")  # asset-inject:focus
    jincheng "柜账拖一日，歇就慢，慢就是钱。"
    $ vn3_focus("peili", "sad")  # asset-inject:focus
    peili "少说话，省口气。"
    "金诚没接话，把串子掖回袖口，加快两步走到队中。"
    "皇甫承宇走在中段，一手按卷宗夹，尾尖压住包带，柜脚砖缝的潮气让他放慢了步子。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "按文书看，封条以西的格位不计户。"
    "他说完翻了一下夹页，又合上，没有看任何人。"
    "白金明背着药箱走在后面，箱带勒着肩，走十步抬手松一下。"
    $ vn3_focus("baijingming", "angry")  # asset-inject:focus
    baijingming "库房潮，旧纸容易脆，都把物件贴身收好。"
    "傅敬堂走在白金明前头，步子轻，左爪蜷着，铜烟杆别在腰后。"
    "他在一处柜脚停了停，弯腰用右爪摸了摸地砖缝的走向。"
    $ vn3_focus("fujingtang", "angry")  # asset-inject:focus
    fujingtang "旧柜从这边挪过去。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "挪多少。"
    $ vn3_focus("fujingtang", "sad")  # asset-inject:focus
    fujingtang "挪过去就是里间，里间那边，我记不清了。"
    "他后半句停在穿堂风里，直起身继续走。"
    "晏文昭看了他两秒，没追问，短杖点地跟上去。"
    "一行人贴着柜格往前，柜面在掌下蹭出细纹，纹里透出深色的潮。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "风变向了。"
    "骆鸣站上一处柜墩，耳朵贴着领口，鼻尖又动了几下。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "里间偏北，三格，无烟，无人味，无牲口味。"
    "他从怀里摸出辨味小本，就着风写了一行，风向用一根短线标在页脚。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "无人就贴柜外站成一排。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "先核完三格。"
    "骆鸣把小本塞回怀里，从柜墩下来，落到队前二十步的位置。"
    "晏文昭歇脚时停了一次，把皮筒从内袋取出来，掌心压着没开，又放回去。"
    "库房地砖在窗光下泛着灰，四下没有一件新物，只有几卷旧账贴着柜脚放。"
    "金诚弯腰掂了两卷旧账，掂了掂重量。"
    $ vn3_focus("jincheng", "sad")  # asset-inject:focus
    jincheng "纸芯是潮的，翻不透，夜里得省着点。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "省着也是翻。"
    "金诚把账卷起来挂在自己包上，没再开口。"
    "祝明礼掏出文书夹，对着窗光翻了一页，纸角被风掀得直抖，他用拇指压住。"
    $ vn3_focus("zhumingli", "sad")  # asset-inject:focus
    zhumingli "文书上的旧主户头关防印是三十年前的旧式，开柜时得先说明来历。"
    $ vn3_focus("huangfuchengyu", "angry")  # asset-inject:focus
    huangfuchengyu "口径我来念，你只递文书。"
    "祝明礼应了一声，把夹子贴回胸前。"
    "傅敬堂走在柜格间，右爪往左边虚扶了一下，只扶到空气。"
    "他收回爪子，从旧皮囊外摸了摸，摸到那个硬角，按住，手没进去。"
    "一行人继续往前，风里的旧纸味越刮越密，落在唇上能尝出灰味。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "三格内还是无人。"
    "晏文昭点头，短杖往前一指。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "按骆鸣报的线走。"
    "队形收拢成一条，脚步碾过地砖，声音一路往前铺过去。"
    "傅敬堂走在队尾，回头看了一眼来路，来路上只有他们自己踩出的浮尘印。"
    "他转过身，加快半步跟上，铜烟杆在腰后晃了一下。"
    "风停了一阵，又起来，方向没变，还是从柜缝里来。"
    "骆鸣回头看了一眼晏文昭，抬爪竖了两根手指，又指了指前方。"
    "晏文昭看见，抬手应了，短杖照旧一下一下点着地。"
    "日头偏西，地砖泛白，风从柜面上刮过去，带起细碎的尘末。"
    "队伍在一处柜前稍宽的地方停下，裴砺先把包卸下，靠在晏文昭脚边。"
    "晏文昭站着没坐，短杖点在柜脚上，点了两下，柜没动。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "歇一刻。"
    "祝明礼把账册从怀里抽出来，贴在胸前，先走到箱包边。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "对册之前，我先把数报一遍。"
    "他从箱包里解下三只账匣，又从裴砺的包里取出两只，一字排开在柜面上。"
    "金诚蹲在账匣旁边，腕上的账串撸下来，压在膝上。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "五只匣，昨夜在厢上誊清的，一路没开过封。"
    "祝明礼点头，拔开第一只匣口，凑近闻了一下，眉收紧。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "这匣的纸味不对，各位闻一下。"
    "他把匣口递过去，晏文昭先接，凑近，停了两息，递给傅敬堂。"
    "傅敬堂闻了，左爪托住匣底，低声。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "潮的。三十年前开这柜，封泥也这样。"
    "白金明走过来，也闻，报得平。"
    $ vn3_focus("baijingming", "sad")  # asset-inject:focus
    baijingming "轻度潮，能留，留久了会霉得更快。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "每人每日核在一匣四分之一，往后这排柜都照此。"
    "金诚把账串翻过一页，抬头。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "厢上的户头我盘过了，出到这里，余量撑不住散支。往后支取按定额走，一两都不多支。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "祝记账的，把五只匣按人头记死。"
    "祝明礼擦了擦指尖，翻开账册，铅笔在页角先画了一个位置记号。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "八人，五匣，按白医生的数核。我把每日份写进册子，领一次记一次。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "晏先生和裴砺的份，算入背箱的两个人，各减半勺。"
    "裴砺站在柜道那侧，帆布背带在肩上压出印子，闻言应了一声。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "该的。"
    "皇甫承宇坐在柜脚上，卷宗夹摊在膝头，尾尖压住夹页边。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "匣件的领取要留痕。祝记账的每笔让领匣人按个爪印，后面若有争议，有据可查。"
    "祝明礼看了一眼晏文昭，晏文昭点头。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "照办。"
    "骆鸣从高处的柜墩上下来，鼻尖动了动，蹲在队伍边上。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "里间三格，柜底那格封条更潮。低处的柜脚有软灰，一开就陷。"
    "傅敬堂拄着铜烟杆站起来，抬起左爪，朝里间一道起伏的柜缝指了指。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "沿那道缝走。上格柜实，压得住手。底格走不得。"
    "晏文昭顺着那道缝看了一阵，短杖在柜面上敲了一下，收势。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "按格缝走。骆鸣在前，报方位。"
    "金诚把五只账匣提起来掂了一遍，递回给祝明礼。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "匣你收着。领匣按名，账按次，两本对得上，我就不插手。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "还有，出了这排柜，支取能压到几成，到了下一处柜坊再谈。"
    "祝明礼把账匣挨个收进箱包，账册翻回那一页，页角折了一道痕。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "领匣从今日暮时起算。第一轮，请按名来。"
    "白金明第一个上前，报了名字，接了半匣不到的份，在册子上按了爪印。"
    "第二个是傅敬堂，他接匣的时候左爪抖了一下，匣口差点偏出去，又稳住。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "劳烦记账的。"
    "骆鸣接完没有立刻翻，匣口举到鼻前闻了一下，才看了两页，把匣口拧紧。"
    "轮到晏文昭，他接过来，翻了两页，看完把匣递回，没看册子，直接往队头走。"
    "祝明礼在自己名字后画了第八个记号，把账册合上，贴回胸口。"
    "金诚最后一个领，接匣时数了两遍自己那份的分量，抬眼看了一下晏文昭的背影。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "晏领队那两页，回头记我账上。"
    "祝明礼没抬头，铅笔在册边又添了一行小字。"
    "裴砺把箱包重新上肩，换了右肩，旧背带挪过去，勒痕换了个位置。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "走了。格缝在前头。"
    "队伍重新成一条，脚步踏上格缝，柜面硬实，声音比来时脆。"
    "走过二十步，骆鸣停在柜墩高处，耳朵贴向领口，又直起来。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "里间三格，无新动痕，无灯烟味。"
    "晏文昭抬手，队伍跟着停了半刻，再走。"
    "傅敬堂走在队尾，回头看了一眼格缝下的底格，底格的封条上有一道暗色潮痕，没人碰过。"
    "他把烟杆换到左边腰后，跟上了。"
    "祝明礼摸了摸怀里的册子，册角那个折痕硌着掌心，他把手收回来，加快半步。"
    "日头斜到格缝右侧，柜面上映出一片淡黄。"
    "白金明走在中段，药箱换到左手，右手捏着半截纱布头。"
    "他把队伍叫停，先走到晏文昭跟前。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "张嘴，看一眼。"
    "晏文昭张嘴，白金明捏住他下唇翻开，又抓起他手腕翻指甲。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "唇纹发白，指甲根发青。缺半日的歇。"
    "晏文昭收回手，点了下头。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "记下。下一个。"
    "白金明走到骆鸣面前，骆鸣自己先张了嘴，鼻尖还在动。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "嘴唇裂口两条，指甲压下去回血慢。缺一日。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "我还能站高位。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "能站，活减半份。"
    "祝明礼凑上来，白金明翻他指甲时他左手还护着册子。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "唇干，指甲尚可。半日。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "我先记下数。"
    "他单手翻册，铅笔抵在纸上，右手腕僵着，字写得歪。"
    "白金明又看金诚和皇甫承宇，各报一句，两人各自点头。"
    "走到裴砺跟前，裴砺直接伸出左手，右手按着换肩的背带。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "你唇裂最深，指甲青到根。缺一日还多。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "到了下一处再说。"
    "傅敬堂排在最后，白金明翻他的指甲，翻得很慢。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "傅老，你乏累最重。走慢步，跟着中段。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "是，听白医生的。"
    "白金明收纱布头，把药箱换回右肩。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "报数：一人缺一日以上，三人半日，余下尚可。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "活按此分。走。"
    "晏文昭从内袋取出皮筒，抽第七页，纸角折痕对齐筒口。"
    "他把纸举到齐眼，另一手指向格缝尽头的分岔。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "第七页，格缝过银柜，柜门走左。"
    "祝明礼凑到纸边，册子贴在胸前，对照自己抄的线。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "抄录一致，柜门后沿柜里侧走三十步。"
    "晏文昭把纸折回原痕，收进皮筒，皮筒贴回内袋，手在袋外按了一下。"
    "裴砺在前面卸下肩上箱包，蹲身解开捆绳。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "伤腿，我走慢步。这箱分出去。"
    "他把一只箱包挪到队中，抬头看骆鸣。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "骆鸣，这箱你背。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "我高位望风，背着箱下不来。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "那就明礼。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "我左手执笔，负重走不匀。"
    "金诚解下腕上账串，往掌心一收。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "加一箱，加一份酬份，我来背。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "背就背，别算出声。"
    "金诚把箱包上肩，勒紧，账串挂回腕上。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "两遍数过了，走。"
    "裴砺把余下箱担重新上肩，绑腿下沿压了压，起步。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "慢步，跟紧中段。傅老走我后头。"
    "队伍再成一条，脚步压过地砖，影子拉长在格缝右侧。"
    "晏文昭压在队尾，每过一个柜墩，指腹在短杖头捻一下。"
    "地砖在午后的窗光下泛白，砖缝里挤出细尘粒。"
    "骆鸣在前面高处停下，鼻尖朝风动了两下。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "里间三十步，有银柜。封泥是旧的。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "绕不绕。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "风向正对，先不过。贴东柜走。"
    "金诚凑近柜锁看了一眼，锁芯停在半程，开到一半又被人拧了回去。"
    "裴砺抬手，队伍收拢，脚步落在硬砖上，声音发闷。"
    "金诚跟在中段，肩上箱包压得背带陷进毛里。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "这箱比早上的沉，骆鸣，过去还有几道窄格。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "两道，过完就软灰。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "软灰费鞋，记账上。"
    "祝明礼左手把本子翻开，铅笔头抵着纸，走了几步没落字。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "左手写字歪，边角记号我回头补。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "补录注明时辰即可。"
    "皇甫承宇尾尖压住包带，卷宗夹贴胸端平。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "银柜若有人动过，到达的见证格式要提前备。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "先看，不开柜。"
    "队伍贴着东柜走了二十步，柜脚下面开始发潮，鞋底沾了灰泥。"
    "裴砺蹲下，捡一块碎砖扔进前方软灰处，灰陷了半边。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "踩实的，跟我脚印。傅老，脚抬高点。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "哎，我看着呢。"
    "傅敬堂左爪拄铜烟杆，一步一步踩进裴砺的脚印里。"
    "走完第一段软灰，裴砺在一只隆起的账箱后面停住。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "歇脚，一刻。背风，别散开。"
    "八个人挤在账箱东侧，风从柜上掠过去，压低了毛梢。"
    "白金明把药箱放下，膝压住箱盖，点了一遍瓶数。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "明礼，左手僵得厉害吗，活动一下给我看。"
    "祝明礼张开左手，五指蜷了两次，第二慢了半拍。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "没破皮，就是不听使唤。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "涂抹一次，绑上，今晚复看。受限项写上执笔。"
    "白金明从纱布卷咬下一头，绕过手腕，收口压平。"
    "金诚在营地木案一侧坐下，解开钱袋口数了一遍，又系上；案上一只木槌，一只木墩。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "过了软灰，酬份该结到下一处了。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "到柜再算。"
    call vn9_cg_mount_cg22  # CG 挂载: cg22《雪营对案》
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "行，柜前结，我等。"
    "晏文昭站着没坐，短杖头拄在地砖上，杖尖周围压出一圈白粉。"
    "他从内袋取出皮筒，捏了捏，又放回去，掌心在内袋外按了一下。"
    "傅敬堂坐在裴砺脚边，左爪伸进旧皮囊，摸出那片文书残片。"
    "残片边角缺了一块，他没看，攥回爪心，塞回囊底。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "三十年前，这柜是有封签的。"
    "没人接话，裴砺往柜的方向看了一眼。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "现在没封签，怎么讲。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "管柜的旧仆，走了，或是。"
    "后半句没落下来，他把皮囊口绳系紧。"
    "一刻将尽，骆鸣从高处滑下来，耳朵先立起。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "柜那边有动静，一仆一杂役，生人味。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "几步远。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "三十步，柜口，不动。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "队形不变，我前头，晏领队压尾。"
    "众人起身拍掉身上的尘粉，重新成一条线。"
    "地砖在日头偏西时拉长影子，队伍朝柜口压过去，没人说话。"
    "裴砺走在最前，脚掌先落外沿，再压内侧。"
    "地砖硬实，踩上去脆响，碎尘往上翻。"
    "队伍隔开六步，裴砺的尾巴扫过地面，压低。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "口令照旧，我抬手就停。"
    "骆鸣贴在裴砺左后，鼻尖朝柜口方向动了三回。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "杂役在理货，旧箱在柜柱边上，人蹲着。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "蹲着还是坐着。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "蹲，背对柜口。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "手上有东西没有。"
    "骆鸣停了两息，耳朵转向柜口。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "看不见，腥味重，是旧箱的味道。"
    "裴砺抬手，队伍停在最后一片地砖上。"
    "晏文昭走到队尾前端，短杖拄地，目光落在柜口。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "傅老，三十年前这柜，几根柱。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "四根，东边那根，断过。"
    "晏文昭顺着他的话看过去，东数第二根柱上有一道旧补痕。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "是这柜。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "谁去搭话。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "我。裴砺跟我走，其余的压在柜边。"
    "骆鸣退回高位，耳朵贴住领口，皮哨咬在嘴里没响。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "生人不一定做生意，先报价还是先报人。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "先报人。"
    "晏文昭和裴砺并肩过最后二十步，地砖碎裂声压在脚底下。"
    "柜口堆着半人高的货袋，麻绳勒出深深的印。"
    "一仆矮壮的杂役蹲在柱边，掌垫压在膝上，背对着来人。"
    "旧箱摞在西北角，柜脚空了半边，杂役耳朵一直朝这边转。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "杂役。"
    "杂役的耳朵先竖起来，转身很慢，半边脸上有旧疤。"
    "他站起来，肩宽压住柜柱，手在围裙上擦了两下。"
    "守柜的，不卖柜，不租格。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "借一步说话，不开柜。"
    "人没挪步，就在这儿说。"
    "裴砺停在晏文昭左侧两步，手垂在短棍近处。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "前后柜，几日无人来。"
    "四日，来的都没停，往里间去了。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "往里间，几个人。"
    "一仆两杂役，杂役换过班，五个人口，我没数尾。"
    "晏文昭看了一眼柜脚，柜沿有半圈新蹭的封泥渣。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "他们在你这儿添过封。"
    "添了，付的是新泥，一小把。"
    "杂役从围裙兜里掏出一撮泥粒，摊在掌垫上。"
    "泥色发青，不是本地封的。"
    "祝明礼在柜边探头，账册贴在胸前，铅笔夹在指间。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "青泥西边两个旧格口才出，方位能对上。"
    "皇甫承宇翻开卷宗夹，摘下手套，指腹压住纸面。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "此段无补给格，添封不在原文书内。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "记一笔，西行一仆两杂役，五人，青泥付账。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "记账的来。"
    "他凑近两步，铅笔在账册边角划下方位记号。"
    "晏文昭回头再看杂役，杂役的手一直没离围裙。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "柜里，有他们的东西落下没有。"
    "杂役顿了一下，下巴朝柜里一点。"
    "柱根底下，一只破封套，我说不要，他们没回头。"
    "裴砺上前半步，弯腰从柱根底下把封套拎出来。"
    "套底裂口用麻绳缝过，绳结打得急，抽得很紧。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "缝口是急活，走前缝的。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "给金诚看看缝线，给他算个价。"
    "金诚接过去，指甲抵着缝线压了一道，又翻过套底。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "粗麻双股，值不了几钱，算半把青泥。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "傅老，封套递过去。"
    "傅敬堂用左爪接住套口，凑到鼻子底下，停了很久。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "泥味，底下还压着别的味。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "什么味。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "旧麻绳沤过的味，西边旧格的路，搬箱走。"
    "骆鸣从高处滑下来，接过封套闻了一圈，在小本上记风向。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "麻味是真的，西偏北，旧格方向。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "杂役，他们走多久了。"
    "今日头晌，天没热就走了。"
    "晏文昭转头看西边日头的位置，影子已经斜过柜口第一根柱。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "头晌走，脚程快，两个时辰。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "追得上，今晚赶一段就能望到他们留下的尘痕。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "不追夜巡，柜里歇，明早走。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "歇柜要钱，价钱先讲。"
    "柜上不往外租。"
    "晏文昭把短杖换到左手，往柜柱边挪了一步，占住背风口。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "我们不开柜，柜外廊下歇，借一盏灯。"
    "杂役看了看他，又看了看裴砺的肩背，围裙上的手松开了。"
    "灯在案上，自取，钱不收。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "不收钱，记一份人情在账上，回头折泥。"
    "怎么记，随他。"
    "祝明礼掏铅笔，账册翻到边角那页，先擦了擦指尖。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "灯计口份，一人一盏底，记到明早。"
    "白金明蹲下开药箱，先点数纱布卷，药瓶按大小排好。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "开柜前各报受限项，裴砺的肩，老规矩。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "换过肩了，能背。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "明早再查一次，报数不报感觉。"
    "金诚找了个背风的柜角，钱袋贴身收好，账串绕腕两圈。"
    "傅敬堂蹲在柜外第二根柱边，手先摸砖缝，再摸柱根。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "这根，也是新换过的。"
    "晏文昭站在他身后两步，看他把左爪从砖缝里收回来。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "新换的柱，几年了。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "潮气咬木头，三年一换，换得勤。"
    "库房外天色压下来，风从格缝那头刮过来，地砖在脚底下响。"
    "祝明礼把账册贴在胸前，翻到柜账那一页，凑到风背处才落笔。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "开柜前核一遍匣。"
    "他擦了擦指尖，铅笔在纸角点了个记号。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "出发时账匣八只，定额一人一日一匣。"
    "账面上没人接价。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "八只，八个人，一天。"
    "金诚把账串拨过一格，腕上又绕紧半圈。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "过了明日在后院柜格补，价钱我认。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "补格的支取先记一笔，账上留白。"
    "骆鸣站在柜顶风口的高处，鼻尖朝格缝那边动了动。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "风从西北来，旧纸味重，顺格缝走能省力。"
    "他低头在小本上记了风向，笔画短。"
    "裴砺把背带又勒紧一格，肩上压痕隔着布看得出走向。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "箱担重了，分不出人手，我背。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "背可以，先让我看一遍肩，报数不报感觉。"
    "白金明开箱，先点数，纱布卷两卷，药瓶按大小排好。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "肩上没破皮，换肩频率一日两次，撑得住。"
    "皇甫承宇翻开卷宗夹，文书按角对齐，尾尖压住包带。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "柜账要留底，一人一匣是定额，多取要记经手。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "记在我名下，经手人祝明礼。"
    "祝明礼用左手执笔，把这一行写稳，纸角又点了一个折痕记号。"
    "傅敬堂从柜外走回来，左爪攥着旧皮囊的带子，步子轻。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "三十年前也是八只匣，走格缝。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "走格缝。"
    "晏文昭只应了这三个字，短杖点在地砖上，站住队尾的位置。"
    "他把皮筒从内袋取出来，翻到第七页，先看纸角折痕，再放回去。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "按定额分，谁也不多拿。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "我那份匀半匣给骆鸣，他腿上有伤。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "裴砺，不用。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "半匣。"
    "骆鸣耳朵贴了贴领口，没再开口。"
    "白金明没急着合箱，膝压住箱盖，抬手示意众人站拢。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "开柜前查一遍乏累征象，各人伸舌，报气色。"
    "皇甫承宇先翻开夹页，找到一页，摘了手套。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "医者处置在前，记录在后，这一条我补录。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "补录可以，先查人。"
    "白金明挨个看过去，裴砺舌面干，骆鸣气色深，傅敬堂正常。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "裴砺半匣分出后，自己那份每两刻歇一息，不许硬撑。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "记下了。"
    "白金明合箱，药瓶在箱里按大小排齐，没有响声。"
    "祝明礼把这半匣也落进账里，先报数。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "裴砺酬份减半匣，转骆鸣名下，各位没有异议的话就这样记。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "记。钱上没有异议。"
    "金诚付钱般把账串又拨了一格，指甲在串珠上压了压。"
    "晏文昭回头看了一眼银柜，柜中那只信封的位置空着，柱根的砖缝被傅敬堂摸过的地方还留着指印。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "晏领队，走之前我再看一眼柜里那只旧匣。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "看一眼，就走。"
    "傅敬堂进了柜，一会儿出来，左爪空着，没拿东西。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "还在。"
    "他只应了这两个字，把旧皮囊的带子往左肩上挪了半寸。"
    "风从格缝那头又刮过来，地砖响成一片。"
    "骆鸣把皮哨叼在嘴里试了试，两声短的，收进领口。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "哨子在，顺风我能听见后面。"
    "晏文昭把短杖换到左手，抬手指了指格缝高处。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "按定额走，沿格缝。"
    "裴砺 极短地 口令般地应了一声，把最重的一箱换到新肩上。"
    "队列动了，晏文昭压在队尾，看每只账匣都在背上晃。"
    "祝明礼走在倒数第二位，账册贴着胸口，铅笔咬在指间。"
    "他在账册边角又记个位置记号，念了一遍。"
    "没人应声，队伍往格缝上去。"
    if wire_auto:
        jump vn9_ch09_a
    jump vn9_ch10

label vn9_ch09_a:
    jump vn9_ch10

label vn9_ch09_b:
    jump vn9_ch10

label vn9_ch09_c:
    jump vn9_ch10

# ---------- Ch10 ----------
label vn9_ch10:
    $ vn3_bgm("day")
    scene bg vn9_hua_lang  # asset-inject:bg
    # CG: CG11（20261202 正文已按现图回写贴合；图未动，未硬挂）
    "日间荒棚敞廊，日光从棚檐斜落，木柱旧漆起皮，廊下一方旧柜。"
    call vn9_cg_mount_cg11  # CG 挂载: cg11
    "队伍沿封件痕迹走，骆鸣在最前，晏文昭压在队尾。"
    "骆鸣停步，鼻尖朝门厅内动了动。"
    $ vn3_focus("luoming", "angry")  # asset-inject:focus
    luoming "信封，里间柜上，第三格。"
    $ vn3_hide("luoming")
    "金诚摘下腰间钱袋晃了晃，袋底只剩一点响。"
    $ vn3_focus("jincheng", "angry")  # asset-inject:focus
    jincheng "都省着点，到柜前再分。"
    $ vn3_hide("jincheng")
    "裴砺走在骆鸣侧后，替他把穿堂的尘挡了一路。"
    "敞廊三面通风，檐下吊着一盏旧灯，柜上封套按排码齐。"
    "柜中那只信封不在原位，只余一圈压痕；金诚伸手入柜取信，晏文昭立在旁侧，祝明礼递上一双旧手套。"
    "封件一封两文，人拆一文，存档三文。"
    "祝明礼快步上前，本子贴在胸前，先把队伍人数报了。"
    $ vn3_focus("zhumingli", "serious")  # asset-inject:focus
    zhumingli "各位，八人两箱，按人拆算，一封约够一人半日核验。"
    $ vn3_hide("zhumingli")
    "箱不卖，封件是我从旧主柜里取来的，路上霉了两件封皮。"
    "金诚解下钱袋，先数一遍，再数一遍。"
    $ vn3_focus("jincheng", "sad")  # asset-inject:focus
    jincheng "八人一箱，人拆，三日量，十六封，你算多少。"
    "三十二文，箱那份另算，我不卖。"
    "金诚把铜钱在掌心摊开，钱面被尘风蚀得发暗。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "二十文，尾数抹了，我们帮你把封绳紧一道。"
    "三十二，一文不少，柜就这一只。"
    "金诚收钱入袋，腕上账串拨了一格，不再开口。"
    $ vn3_hide("jincheng")
    "晏文昭从队尾走近，短杖在地砖上点了两下。"
    $ vn3_focus("yanwenzhao", "angry")  # asset-inject:focus
    yanwenzhao "封件先给我看。"
    $ vn3_hide("yanwenzhao")
    "裴砺把三只封套卸下，套身瘪着，扎口一挤就贴在一起。"
    $ vn3_focus("baijingming", "angry")  # asset-inject:focus
    baijingming "按各人状态分，乏累不行，先给傅老和记账的。"
    $ vn3_hide("baijingming")
    "祝明礼翻开账册，铅笔在页边记了一笔，位置记号画在角上。"
    $ vn3_focus("zhumingli", "angry")  # asset-inject:focus
    zhumingli "现有钱款合计二十六文，差六文，箱份不含。"
    $ vn3_hide("zhumingli")
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "记账，六文挂我账上，回宅院一并结。"
    $ vn3_hide("jincheng")
    "皇甫承宇翻开卷宗夹，戴上手套，指腹压住夹页。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "按文书看，口头议定也要落一笔，我来录。"
    $ vn3_hide("huangpuchengyu")
    "录不录随意，凭据到位我才开柜。"
    "老仆起身，掌垫在案沿上一按，封签吃进手里。"
    "金诚把二十六文数出，摊在封套面上，让老仆自己点。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "先取十二封，余下明日再付，你少跑一趟。"
    $ vn3_hide("jincheng")
    "我只认现钱，十二封十二封地取。"
    "金诚抬手示意停，回头看向晏文昭。"
    $ vn3_focus("yanwenzhao", "sad")  # asset-inject:focus
    yanwenzhao "十二封先取。"
    $ vn3_hide("yanwenzhao")
    "裴砺把空套排在案沿，骆鸣接住提签，一格一格往下放。"
    $ vn3_focus("luoming", "sad")  # asset-inject:focus
    luoming "封泥有土腥，能拆，浅层。"
    $ vn3_hide("luoming")
    "封泥在柜里撞了一下，泥碰壁，老仆的手没松签。"
    "祝明礼趴在账册上记账，一封一笔，笔尖用左手压稳。"
    "裴砺背对着风站定，把取满的头两只套先提到白金明脚边。"
    $ vn3_focus("peili", "angry")  # asset-inject:focus
    peili "傅老先拆，半封，剩下的压后。"
    $ vn3_hide("peili")
    "傅敬堂双手接套，左爪旧蜷，套身偏左歪着。"
    $ vn3_focus("fujingtang", "angry")  # asset-inject:focus
    fujingtang "多谢，我少拆些，省给箱。"
    $ vn3_hide("fujingtang")
    "晏文昭站在案沿三步外，皮筒从内袋取出一半，又按了回去。"
    "第七页的折痕隔着一层布硌在他指下。"
    "柜格上的封蜡压印还在，纹路与第七页水印同款；戴手套的才许碰封，拆封须晏领队与金诚同在场。"
    "皇甫承宇在卷宗夹上落字，写完一笔，吹了吹墨。"
    $ vn3_focus("huangfuchengyu", "angry")  # asset-inject:focus
    huangfuchengyu "十二封，二十六文，记账的金诚，见证我。"
    $ vn3_hide("huangpuchengyu")
    "十二只套逐一取满，扎口勒紧，裴砺按套重分上肩。柜中那只信封不在原位，只余一圈压痕。"
    "老仆把封套面上的铜钱拢进手心，指缝里漏下一枚，滚进砖缝。"
    "二十五文，差的在我账里，明日补。"
    "金诚蹲身，指甲从砖缝里抠出那枚铜钱，擦了擦，递过去。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "点两遍再收，我这儿不欠账。"
    $ vn3_hide("jincheng")
    "老仆捏过铜钱，对着日头看了一眼，收进腰包。"
    "祝明礼在账册边角画下门厅的位置记号，铅笔在指间转了半圈。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "余封按一日半算，明日必须再遇封件。"
    "晏文昭抬杖指向北面的痕迹，痕迹在地砖上断断续续。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "歇一刻，取件期间不动。"
    $ vn3_hide("yanwenzhao")
    "骆鸣登上廊下台阶，顺风站定，辨味小本摊在膝上。"
    "白金明开药箱，先点数纱布与药瓶，再把封套按人分序。"
    $ vn3_focus("baijingming", "sad")  # asset-inject:focus
    baijingming "每人半封起，骆鸣、明礼、傅老多一成。"
    $ vn3_hide("baijingming")
    "金诚把空了的钱袋贴身收好，账串又拨回一格。"
    "封签垂回柜里，末梢的泥屑坠在地砖上，洇出一小圈深色。"
    "金诚解开腕上的账串，又从怀里摸出抵股草约。"
    "草约折过三折，边角磨出了毛边。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "现金不够了，剩下的封件，只能拿股份抵。"
    "他展开草约，指甲先压了压自己名下那一行。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "划两笔，换这一担封。"
    $ vn3_hide("jincheng")
    "祝明礼把账册贴在胸前，翻开新的一页。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "金爷这两笔，记在哪一栏。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "记夹道耗封，别记现金。"
    "祝明礼擦了擦指尖，铅笔在册页上落字。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "股份两笔，抵充夹道耗封，草约划销两笔，入夹。"
    "金诚用指甲在草约上划出两道线，一道一道压到底。"
    "划完他把草约递过去，账串拨回一格。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "划销的副本需留一页。"
    "皇甫承宇戴上手套，翻开卷宗夹。"
    "他照着草约抄出一页，两角对齐，吹干墨。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "副本我留，正本随夹走。"
    "金诚收回正本，贴身放好。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "先生留好了，出了门厅再对一遍。"
    $ vn3_hide("huangpuchengyu")
    $ vn3_hide("zhumingli")
    "案边坐着一个守柜老仆，腿上缠着旧布。"
    "你们要拆深处，穿门厅有条近线。"
    "老仆抬爪往里间一点。"
    "顺案后走，见第三根廊柱就左拐，能省半天。"
    "深处没别的封件，出了这条线，柜就这一只。"
    "骆鸣从台阶上下来，辨味小本合上。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "里间三格，廊柱左拐。"
    $ vn3_hide("luoming")
    "晏文昭听完，短杖在地上顿了一下。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "照这条线走。"
    $ vn3_hide("yanwenzhao")
    "裴砺把封套一只只递上肩，背带勒进旧痕。"
    $ vn3_focus("peili", "sad")  # asset-inject:focus
    peili "封件取齐了，走之前点一遍。"
    $ vn3_hide("peili")
    "祝明礼把草约副本收进文书夹，夹角对齐。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "账上现金见底，余封全记股份抵充。"
    "他停了一下，铅笔停在本子边上。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "往后每担封，都从名下股份里扣。"
    $ vn3_hide("zhumingli")
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "扣，按柜里的价扣。"
    "他把账串又拨了一格，钱袋按在胸口。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "我出的钱换的股，股再换封。"
    "他没往下说，低头数了一遍账串。"
    $ vn3_hide("jincheng")
    "白金明提着药箱走到案边，蹲在老仆腿旁。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "伤口在左小腿，结痂但欠包扎。"
    "他开箱点数，取出一小包药粉。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "药粉撒创面，再用净水冲，疼一阵。"
    "老仆咬牙应了，白金明膝压住箱盖，撒药冲净，缠上新纱布。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "三日不沾潮气，行动不受限。"
    $ vn3_hide("baijingming")
    $ vn3_hide("baijingming")
    "封签再次垂回柜里，地砖上那圈深色已经干了。"
    "祝明礼在账册边角落下一个位置记号，合上本子。"
    "金诚站在背风处，账串绕回腕上，拨到最后一格。"
    "门厅地砖被风掀开一角，露出底下发灰的旧层。"
    "金诚蹲下去，指甲抠出一小块，在指间捻碎。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "湿气上来了，这批封压不了三天。"
    "他把碎泥粒丢回坑里，站起身拍掉掌心的白灰。"
    "祝明礼翻开账册，铅笔停在第十页。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "金爷，银钱的账，今日对完吧。"
    "金诚解开腕上的账串，一格一格拨到中间。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "对，念数。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "各位先看这里，出封柜两笔，抵股各一份。"
    "铅笔在纸上划了两道线，他数了一遍，又擦手再数一遍。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "两份抵股，共折银钱八百文，昨日已议定。"
    "金诚从怀里取出抵股草约，铺在膝上压平。"
    "他用指甲在两行字上各划一道销线，压得很深。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "划了，纸你收。"
    "祝明礼接过草约，对着封柜上方的光看了一遍折痕。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "金爷，划销之后，这两笔归队上公账。"
    "金诚把账串拨回一格，又拨回去。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "我知道，剩下的我算债。"
    "晏文昭从队尾走过来，皮筒收在内袋，手按了一下。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "念完没有。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "念完了，两笔销清，账面平。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "平了就走。"
    "金诚抬手拦了一下，又收回。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "晏领队，债不是股份，我不跟股说话。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "债你收利，路照走。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "利我记账上，不催你。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "好。"
    "晏文昭转身回队尾，脚印踩碎了半片地砖。"
    $ vn3_hide("yanwenzhao")
    "祝明礼把草约夹进文书夹，账册合上时边角对齐。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "金爷，销线我描了铅笔，日后好认。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "描吧，我的名字压在底下就行。"
    "祝明礼把账册贴回胸前，退开两步。"
    $ vn3_hide("zhumingli")
    "裴砺从封柜那头过来，背带勒着左肩，包上沾了白灰。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "箱套好了，走过道还是绕廊。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "绕廊，湿气重，柜底沾潮要生锈。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "行。"
    "裴砺转身，走了两步又停。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "金爷，你那账串少了两格珠。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "我摘的，抵股那两笔，珠子归队里。"
    "裴砺没接话，走向杂物柜那头。"
    $ vn3_hide("peili")
    "骆鸣从高处下来，鼻尖朝封柜方向动了两下。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "西边风里有纸腥味，二十步。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "箱走东廊，我出加钱，老仆听我的。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "我报方位，不报决定。"
    "骆鸣把辨味小本掏出来记了一笔，收回怀里。"
    $ vn3_hide("luoming")
    "皇甫承宇翻开卷宗夹，戴上手套，取出笔录页。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "抵股划销需出资人亲押。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "押了，指甲划的销线，你验。"
    "皇甫承宇把草约对着光，指腹沿销线走了一遍。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "销线两道，压痕连贯，可作凭据。"
    "他吹干墨迹，在页脚添了一行小字，按角对齐收好。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "金诚名下股份自此为零，债权一项存续。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "念给谁听，都这么念。"
    $ vn3_hide("huangpuchengyu")
    "箱担抬上东廊，地砖在箱底压出连声的响。"
    "金诚最后一个上箱，钱袋贴身按了按。"
    "账串绕回腕上，末尾空出两格，他数了一遍，又数了一遍。"
    "队伍沿门厅北缘走了一程，痕迹压出的碎尘在暮色里发白。"
    "晏文昭走在队尾，短杖点在地面上，一步一步数着步子。"
    "他从内袋取出皮筒，翻开第七页，先看纸角的折痕。"
    "折痕仍在原处，他把纸页对着西边残照看了片刻。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "偏北二十步。"
    "他把纸卷回筒内，皮筒贴回内袋，掌心在衣襟上按了一下。"
    "裴砺从箱架上跳下来，落在地砖上，靴底碾出一片白屑。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "前面地薄，绕东走。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "多远。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "二十步。"
    "晏文昭点头，短杖朝东一点，队伍偏了方向。"
    "骆鸣站上柜顶，鼻尖朝风口，耳尖先转了半圈。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "西北二里，有灯火气。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "灯烟还是封烟。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "灯烟。"
    "骆鸣吹了两声皮哨，短哨音贴着地面滚过去。"
    "祝明礼从账册里抬头，把本子往胸前贴紧了些。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "偏东二十步，多耗半个时辰，天黑前到不了柜房。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "走。"
    "金诚从箱尾赶上几步，账串在腕上响了一声。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "绕路算一份酬份，我记上。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "记。"
    "金诚停住，指甲在账串空格里压了一道。"
    $ vn3_hide("jincheng")
    "傅敬堂从箱帮上探身，左爪搭在箱沿，爪尖朝西北的方向偏了偏。"
    $ vn3_focus("fujingtang", "sad")  # asset-inject:focus
    fujingtang "那处……我走过。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "傅老。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "地实。能走。"
    "他说完便缩回箱里，铜烟杆磕了一下箱板。"
    $ vn3_hide("fujingtang")
    "晏文昭回头望了一眼西北，灯火气在残照里淡成一线。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "不绕。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "傅老说能走。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "走原地。"
    "裴砺没再说话，把背带往肩上提了一格，走到头箱前面。"
    "箱担压上薄地，地面裂开细纹，一声一声往北传。"
    "骆鸣从柜顶下来，耳朵贴住领口，跟在头箱侧后。"
    "走了约二十步，薄地裂到最宽处，头箱底角卡住半寸。"
    "裴砺把肩垫进箱尾，脊背抵住箱板，两臂抱住箱轴。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "抬。"
    "晏文昭把短杖插进箱边缝，金诚从另一侧顶住箱帮。"
    "箱轴吱了一声，三人的靴底在地砖上蹬出白坑。"
    "箱担爬出裂缝，箱身一晃，重新碾实了前面的地面。"
    "裴砺直起身，把背带换到另一边肩膀，掌垫拍了拍肩头的勒痕。"
    $ vn3_hide("peili")
    "白金明打开药箱，先点数纱布，又按大小排了一遍药瓶。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "裴砺，肩膀。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "皮肉事。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "受压处，先看。"
    "裴砺坐下，褪下半边衣襟，肩头一道红痕从锁骨延到肩胛。"
    "白金明按了按边缘，又按了按中间，膝头压住箱盖。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "没伤骨。今晚不背包，明早换肩。"
    $ vn3_hide("baijingming")
    "祝明礼擦了擦指尖，翻开账册，铅笔在页边记了一笔。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "歇脚掌灯，灯油还剩三盏，够今夜和明早。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "掌灯。"
    "傅敬堂先下了箱，在背风处把灯一盏一盏码齐，案边摆半圈砖压帘。"
    "灯亮起来，地砖上映出八个人影，长短不齐。"
    "晏文昭坐在灯下风处，从内袋取出皮筒，摊开第七页看了一眼。"
    "他看的是纸角折痕，看了两息，又把纸卷回去。"
    "皮筒放回内袋，他伸手把袍角压在膝下。"
    "灯里的烛烧到半截，傅敬堂又续了一根，码齐了烛头。"
    "铜烟杆横在他膝上，烟锅朝着东边。"
    "队伍歇在门厅北缘，箱担的影子慢慢压过了灯光。"
    "灯在案上响起来，白金明把药箱垫在锅边，先点了一遍瓶数。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "明礼，今晚一人一贴驱寒的，明早各带一贴，箱子里的还够九日。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "我记下了，九日的量，账上记今夜一笔。"
    "祝明礼擦了指尖，铅笔在账册页边画了个位置记号，把本子贴回胸前。"
    "金诚坐在箱轮背风的一面，钱袋从怀里挪到膝上，又贴身收了回去。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "明早过门厅北口，老仆要加两成酬份，我记在串上了。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "到北口再议。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "行，到北口再议。"
    "他把账串往腕上一绕，指甲在最后一格上压了压。"
    "骆鸣从廊上下来，耳尖上沾了尘霜，皮哨在指间转了两圈，没吹响。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "北口风向没变，距此约六里，地上无新足迹。"
    "他蹲到灯边，翻开辨味小本，往当页补了一行风向。"
    "裴砺从箱架上卸下第三盏灯，先探头看了一眼箱里的人，才把灯码上去。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "灯亮了，傅老。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "我来。"
    "傅敬堂用袍袖垫着手提壶，往每只碗里倒，倒到第八只，壶里剩了半底。"
    "他把壶放低，对着晏文昭的方向偏了偏。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "晏领队，壶里还有。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "倒给箱里的。"
    "傅敬堂应了一声，端着半壶水绕到箱边，低声说了句什么，又端回来半壶。"
    "皇甫承宇把卷宗夹搁在膝上，夹页翻开，纸角对齐了才落笔。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "晏领队，按文书看，明日入北口后需补一段抵达时辰的笔录，请到时留一刻钟。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "留一刻钟。"
    "皇甫承宇吹干墨迹，合上夹页，尾尖把包带压回原位。"
    "祝明礼凑近灯光读图，铅笔尖在北口一处顿住。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "北口内道分两股，图上东股有旧记号，西股没有。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "东股。"
    "傅敬堂说完这句，就没再开口，铜烟杆换到了左爪。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "傅老走过东股。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "三十年前，走过。"
    "灯里一根烛烧断了，倒进砖圈里，骆鸣伸手把它扶正。"
    "白金明拆开纱布卷，咬住一头，给裴砺掌根的旧裂口换了一贴。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "裴砺，掌根裂口结了，三日不沾潮气，负重换左手。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "换肩就行。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "换肩可以，背带勒痕我今天看了，明日起垫一层布。"
    "裴砺把新绑腿的末端塞好，拿短棍把箱架下的一块地砖撬平。"
    "金诚数了数腕上的账串，两遍，抬头朝灯这边。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "垫布的钱，记公账还是记我账上。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "公账里原本就有垫补一项，够用。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "那就记公账。"
    "壶里的热水又添了半盏，灯压低了些。"
    "晏文昭把半块饼掰开，一半递给箱边的人，一半放回怀里。"
    "他起身绕灯走了半圈，看了北口的方向，天边只剩一线暗红。"
    "骆鸣立在高处站了一阵，鼻尖朝北动了动。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "起风了，北风，明日顺风进北口。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "两更换哨，裴砺头班。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "是。"
    "晏文昭回到灯下风处，从内袋取出皮筒，摊到第七页，翻过背面，又翻回来。"
    "纸角折痕比昨日深了一道。"
    "他把皮筒卷好，贴内袋放回，袍角重新压在膝下。"
    "傅敬堂码好最后一盏灯，烛头朝北，灯台一线排齐。"
    "铜烟杆横回膝上，烟锅朝着东边。"
    "祝明礼在账册边角画下今夜位置记号，合上本子贴回胸前。"
    "灯里的烛烧到半截，地砖上八个人的影子，压着箱担的影子，一起沉下去。"
    jump vn9_ch11

label vn9_ch10_a:
    jump vn9_ch11

label vn9_ch10_b:
    jump vn9_ch11

label vn9_ch10_c:
    jump vn9_ch11

# ---------- Ch11 ----------
label vn9_ch11:
    $ vn3_bgm("emotional", fade=0.6)
    scene bg vn9_lian_fang_wai_lang  # asset-inject:bg
    # CG: CG12（相符 · 照挂）
    "偏院把窗光折上来，地面亮得人睁不开眼。"
    call vn9_cg_mount_cg12  # CG 挂载: cg12
    "骆鸣先停步，鼻尖朝风里动了动。"
    "他踩上一块隆起的门槛，耳朵贴住领口压了一下。"
    $ vn3_focus("luoming", "angry")  # asset-inject:focus
    luoming "西北有廊，四间，再往里墙面发白。"
    $ vn3_focus("yanwenzhao", "angry")  # asset-inject:focus
    yanwenzhao "走西北。"
    "队尾的裴砺落在最后，左腿绑腿外又缠了一圈布。"
    "祝明礼想替他把药箱挪过去，被他抬手按住。"
    $ vn3_focus("peili", "angry")  # asset-inject:focus
    peili "你背图，我背包。"
    "帆布背带换到右肩，勒痕在旧衣肩头压出一道红。"
    $ vn3_focus("peili", "sad")  # asset-inject:focus
    peili "步子跟上晏领队，别回头看。"
    "晏文昭压住队尾，皮筒从内袋贴身位置被走动磨得发烫。"
    "他腾出一只手按了按袖口，确认皮筒没挪位。"
    "地砖碎在脚下，声音脆，每一步都比堂屋多耗半口气。"
    "骆鸣每走一段就回头，皮哨含在嘴边不吹。"
    $ vn3_focus("luoming", "sad")  # asset-inject:focus
    luoming "风向没变，后面没人。"
    "哨子贴回胸前，他继续朝高处走。"
    "白金明走在中段，药箱挂在左肩，右手扶着傅敬堂的手肘。"
    $ vn3_focus("fujingtang", "angry")  # asset-inject:focus
    fujingtang "白医生，我走得动。"
    $ vn3_focus("baijingming", "angry")  # asset-inject:focus
    baijingming "走慢些，廊地滑，摔了麻烦。"
    "傅敬堂没再应声，铜烟杆别回腰后，左爪攥紧旧皮囊。"
    "祝明礼边走边在账册边角画了个记号，本子贴回胸口。"
    $ vn3_focus("zhumingli", "angry")  # asset-inject:focus
    zhumingli "各位，按脚程，入夜前到不了那间发白的厢屋。"
    $ vn3_focus("jincheng", "angry")  # asset-inject:focus
    jincheng "那就多烧半顿灯油，钱从我账上走。"
    "金诚把腕上账串捋了一遍，钱袋往怀里塞紧半寸。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "按文书看，夜行这段不算在约定趟次内，先记下即可。"
    $ vn3_focus("zhumingli", "sad")  # asset-inject:focus
    zhumingli "我记了。"
    "皇甫承宇的尾巴压住包带，卷宗夹没打开。"
    "晏文昭停在一块平整地砖前，抬手示意歇脚。"
    "八个人散开半圈，各自找背风的位置坐下。"
    "裴砺最后一个坐下，坐下前先把祝明礼的药罐解下来放在他手边。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "喝半口，够了。"
    "他换肩的背带解下来，肩头压痕泛白。"
    "骆鸣不坐，站上小块高柜墩，风从背面来，耳朵立着。"
    "两短一声的哨音送出去，过了三息，远处回来一样的两短。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "前面病房人应了，还是那个方向。"
    $ vn3_focus("yanwenzhao", "sad")  # asset-inject:focus
    yanwenzhao "离病房多远。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "五里，墙面发白就是病房前的偏院。"
    "晏文昭点头，坐下，从内袋取出皮筒翻了一眼纸角折痕。"
    "他没展开，折痕朝里，皮筒收回内袋贴身。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "歇一炷香，走。"
    "裴砺没歇，借着这点功夫把旧绑腿的布重新缠紧。"
    "布头掖进靴口，他试着落了一步，腿没晃，才去背药箱。"
    "金诚数了两遍钱袋，绳子绕腕，找了块地砖坐下。"
    "傅敬堂把廊下的枯枝码成一小堆，码齐，手又偏左。"
    $ vn3_focus("fujingtang", "sad")  # asset-inject:focus
    fujingtang "这段廊，老爷当年是在天黑前过去的。"
    "没人接话，白金明打开药箱点了点纱布卷的数。"
    "骆鸣吹了声短哨收人，八个人重新排成一线。"
    "晏文昭起身走在队尾，脚下地砖又被踩碎一串。"
    "裴砺把最重的药箱从他肩上换到自己背上，步距拉长，落在队尾第二。"
    "骆鸣在前，皮哨含着，两短一声，隔一段报一次方向。"
    "日头压到偏院正中，地砖反上来的光刺得人眯眼。"
    "骆鸣停在一片旧痕前，鼻尖朝下动了动。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "拖痕，两道，旧痕，东南，约五百步后并线。"
    "晏文昭走到痕边，蹲下，指腹抹去浮尘，露出压实的硬底。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "多少年。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "雨泡过，风盖过，我辨不准年头。"
    "傅敬堂没看痕，只把铜烟杆在掌心转了半圈。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "两条箱。"
    "晏文昭看了他一眼，傅敬堂低头去掸靴面的尘末。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "走痕迹，省力气。"
    "队伍沿着痕印走，步距被日晒拖得越来越短。"
    "金诚的账串在腕上晃，他抬手按住，又数了一遍珠子。"
    $ vn3_focus("jincheng", "sad")  # asset-inject:focus
    jincheng "药还剩三罐半，照这个速度，过偏院前得再分一轮。"
    "白金明走在中段，先听见祝明礼的喘声变了调。"
    $ vn3_focus("baijingming", "sad")  # asset-inject:focus
    baijingming "明礼，停两步。"
    "祝明礼站住，右手垂着，指节发僵，账册贴在胸前没松。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "我没事，就是眼前有点花。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "乏累的花，不是眼病。"
    "白金明按住他的肩让他坐下，膝压住箱盖，开箱先点纱布卷的数。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "药罐给我，仰头，含着咽，别急。"
    "祝明礼把药罐递过去，左手扶着箱沿，指头在箱边记了个划痕。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "药片含在腮里，走一段含一片，吐了也行。"
    "他从药箱外袋摸出纸包，掰出几片粗药，先给祝明礼掌心倒了一撮。"
    "然后挨着队伍走过去，每人掌心放一撮，动作稳，一撮不多不少。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "含着，别嚼，省口水。"
    "裴砺接过药，看了一眼掌心，直接倒进嘴里。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "裴砺不挑。"
    "晏文昭把祝明礼的药罐接过来，拧开，又拧上，挂回他腰侧。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "账上记透支，回头从我份例里扣。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "是，我记，透支药三分之一罐。"
    "他换左手抽铅笔，本子摊在膝上，笔画比平时慢，但一笔没抖。"
    "皇甫承宇在另一侧的地砖上摊开卷宗夹，夹面沾了尘雾，他用袖口擦了两道。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "抵股草约的副本须由出资人收执一份。"
    "金诚把草约从贴身处抽出来，皇甫承宇戴上手套翻页。"
    $ vn3_focus("huangfuchengyu", "angry")  # asset-inject:focus
    huangfuchengyu "副本入夹，夹层防潮，偏院走完之前不许再开。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "划销线我再压一遍指甲，免得回头扯皮。"
    "他指甲顺着两道划销线各压了一遍，纸角压平，递回去。"
    "皇甫承宇把纸按角对齐，插进夹层，扣上夹扣，尾尖压住包带。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "正本仍由记账的收，副本在夹，两处对得上。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "先生，我账上那两笔也划了，位置记号在册页边角。"
    "白金明合上药箱，把外箱的扣带松了半格，又压回轻位。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "外箱压轻，重的东西上肩，箱子不能颠。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "箱子给我。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "你背药，裴砺，箱子换傅老旁边的人提。"
    "骆鸣回头接了药箱，掂了掂，往左侧肩上换了换带子。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "不重，走。"
    "队伍再起，痕印在前方偏了半分，骆鸣报了个方位，队伍跟着偏。"
    "金诚落后了半步，裴砺放慢，与他并肩走了十几步又提回原速。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "我这双腿是出钱不是出力的，慢就慢。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "慢可以，掉队不行。"
    "日头偏西了一点，偏院的影子和人的影子叠在一起，看不清谁是谁。"
    "祝明礼的腮帮鼓着一片药，含了一阵，走到骆鸣身侧低声问。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "这痕，真对得上吗。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "方向对，宽窄对，别的我说不了。"
    "傅敬堂在后面听见，脚步没变，只应了一声。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "……对得上。"
    "晏文昭在队尾听见这半句，没有回头，脚下照旧踩着痕心。"
    "皮筒从内袋取出来，翻到第七页，又贴回内袋。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "到并线的地方再停一次。"
    "骆鸣吹了两短哨，前头地砖泛白处，两道旧痕开始收拢。"
    "傅敬堂把烟杆收回旧皮囊，手偏左，囊口系了两次才系上。"
    "祝明礼在本子边角落了个记号，铅笔衔在指间，跟上了队伍。"
    "白金明回头看了一眼药箱，扣带在轻位上，没动。"
    "两道旧痕在地砖上收拢并成一道，痕心压出的碎尘还硬着。"
    "晏文昭停在并口，短杖点在痕心左侧，杖尖不动。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "并成一道了。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "先看痕，再看人。"
    "傅敬堂走上来，蹲下，左爪撑着地砖，右爪顺着痕沟摸过去。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "这痕宽。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "三寸半，压得深。"
    "他摸到痕壁一道斜茬，爪尖停在那儿，没接着摸。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "……走这段时，箱不轻。"
    "晏文昭看他停住的位置，没有问，只把短杖收回来。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "箱有几辆。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "一辆。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "这一辆就够了。"
    "傅敬堂直起身，左手把烟杆换到右边，囊口又系了一遍。"
    "骆鸣站到上风口，鼻尖动了动，耳朵贴住领口。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "风从西来，痕里没新味。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "尘面三天没人踩过。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "那就照痕走。"
    "金诚把账串从腕上撸下来，捻着珠子一颗颗过，嘴里压着数。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "箱脚份例，一百四十。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "尘面引路，三十。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "过了这段，余四百二十六。"
    "他数完两遍，珠子归位，账串重新挂上腕，钱袋往怀里又按了按。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "过这段再停，不再多停。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "依你。"
    "祝明礼凑到晏文昭手边，本子翻开到边角有记号的一页。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "位置我记了，并线往西偏半刻。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "铅笔记在边上，回去能对。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "记下就行。"
    "裴砺卸下背上的包，先扶白金明的药箱落地，再放自己的。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "歇一炷香。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "风大，背靠背坐。"
    "他把脊背转向西风，肩膀压住风口，帆布背带在肩上勒出一道痕。"
    "皇甫承宇戴上手套，卷宗夹翻开夹页，纸角对齐才落笔。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "并线此处应录一次。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "位置、痕向、在场者。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "录。"
    "皇甫承宇落字，吹干墨，尾尖把包带压住，没让它翻起来。"
    "白金明开药箱点数，纱布卷剩三，正骨夹板一副，按大小归位。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "都齐，没动用。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "歇脚时不查伤，省药。"
    "晏文昭挨个看过去。"
    "傅敬堂蹲在痕边，左爪摊开，掌心里是那截断掉的痕茬地砖，攥着没丢。"
    "骆鸣的辨味小本摊在膝上，风向那栏记了三个字，收了。"
    "祝明礼把文书夹贴在胸前，铅笔三枝，短了一截的那枝换到了左手边。"
    "金诚的嘴还在动，指头在账串上比划，数的是过下一段的份例价。"
    "皇甫承宇合上夹页，纸角对得齐，尾尖离了包带。"
    "白金明点完数，膝从箱盖上挪开，扣带扣到轻位。"
    "裴砺背对着风，回头看了一眼队里，又把脸转回去。"
    "晏文昭把皮筒从内袋取出来，翻到第七页，指腹在纸角折痕上压了一下，又贴回内袋。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "没人要说的，就起来。"
    "没人接话，只有傅敬堂把那截地砖放进了旧皮囊，囊口系上，偏左系了两次才系正。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "走。"
    "裴砺起包，队伍照痕心往前，没人踩出痕外。"
    "金诚走在队中，指头又拨过一颗账串，珠子归回旧位。"
    jump vn9_ch12

# ---------- Ch12 ----------
label vn9_ch12:
    $ vn3_bgm("day")
    scene bg vn9_zhu_ti_lou_ti_jian  # asset-inject:bg
    # CG: CG13（相符 · 照挂）
    "阁楼外只剩一道旧梯印通到旧账阁。"
    "阁楼板顶压着旧瓦，风从窗缝那面钻进来。"
    "骆鸣先到，站在梯侧的高柜墩上。"
    $ vn3_focus("luoming", "angry")  # asset-inject:focus
    luoming "阁里有人，一个，守阁的。"
    $ vn3_focus("luoming", "sad")  # asset-inject:focus
    luoming "阁里旧册够摊八个，靠北那半是潮的。"
    "取阅可以，登记一人二十文。"
    $ vn3_focus("jincheng", "angry")  # asset-inject:focus
    jincheng "二十文翻潮册？十八文，干册那半。"
    "干册那半要再加，三十文。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "你这阁连个挡风的墙都没有。"
    "北墙后头能避风，那是白送的。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "登记二十文，潮的那半我们不要。"
    "那你们去前头院子，还有半天路。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "走半天，还是付登记。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "付。但二十文里含册页，明早给箱笼添一把纸料。"
    "纸料另外算，十文。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "八文。"
    "……行，就这么定。"
    "金诚把账串从腕上褪下来，指甲拨了两粒珠。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "登记二十文，纸料八文，记上。"
    $ vn3_focus("zhumingli", "angry")  # asset-inject:focus
    zhumingli "各位，我记下了，册页共二十八文。"
    "祝明礼先擦了指头，再翻开账册。"
    "他把铅笔按在第七页夹道账那一栏上。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "夹道那段，脚钱、过所钱、搬运钱，共四两七钱三分。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "抵股账上，金爷划销两笔，合计四两七钱三分。"
    "他把两页并在一起，笔尖从这行划到那行。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "两笔对平，不差分毫。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "平了就平了，划一道线。"
    "祝明礼用尺比着，在两行之间压了一道细线。"
    "笔尖移到股份一栏，停住。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "金爷，这一栏，写多少股？"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "先空着。"
    $ vn3_focus("zhumingli", "serious")  # asset-inject:focus
    zhumingli "空着不合规例，先生那边要落笔录的。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "按文书看，股份栏可以留白，注明待定即可。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "留白本身要入笔录，不能不记。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "那就注明待定，钱是我出的，股数到结账再定。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "好，我写：金诚名下，股数待定。"
    "铅笔写下六个字，他又在栏外补了一个位置记号。"
    $ vn3_focus("peili", "angry")  # asset-inject:focus
    peili "晏领队，册分好了，北半干的，八个位。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "先卸包，裴砺的包放最里，风口那侧拿箱子挡。"
    $ vn3_focus("peili", "sad")  # asset-inject:focus
    peili "行。"
    "裴砺卸下背带，先把白金明的药箱扶到里侧。"
    "他自己的包最后放下，肩上勒痕压出一道红。"
    $ vn3_focus("baijingming", "angry")  # asset-inject:focus
    baijingming "金爷那侧册薄，我这边匀一半过去。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "不用匀，我这儿坐褥厚。"
    $ vn3_focus("baijingming", "sad")  # asset-inject:focus
    baijingming "阁楼夜里回潮，厚坐褥也顶不住腿寒。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "……那就匀吧，算你个人情，不记账。"
    "傅敬堂蹲在灯台边，把纸册一册册码齐。"
    $ vn3_focus("fujingtang", "angry")  # asset-inject:focus
    fujingtang "这台的砖缝是通的，光能借上墙气。"
    $ vn3_focus("fujingtang", "sad")  # asset-inject:focus
    fujingtang "三十年前这儿不是阁，是堆账的房舍。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "傅老，先掌灯，天黑前看册子。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "好，我这就点灯。"
    "他划着火折子，火苗贴着码好的烛爬上来。"
    "晏文昭把第七页皮筒从内袋取出，看了一眼方位折痕，又放回去。"
    "祝明礼把账册贴回收进怀里，铅笔插回夹层。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "金爷，今日支出：册页二十八文，补给折价照上午议定的记。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "记，我的那份从抵股里扣。"
    "金诚把账串重新挂回腕上，钱袋贴身按了按。"
    "灯台的光落在北墙，八个蒲团一个挨一个排开了。"
    "守阁老仆锁上阁门那侧的册格，回了自己的角落。"
    "灯台的烛又添了一根，光落在八个蒲团中间。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "金爷，我想问一句。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "问。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "脚钱是你一个人凑的，还是垫的？"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "垫的。"
    "金诚把腕上账串摘下来，在掌心摊开。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "垫的就有还的时候。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "垫给谁？"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "垫给这条路。"
    "骆鸣的耳尖压下去一点，没再问，把辨味小本收回怀里。"
    "白金明在灯边打开药箱，先点数，纱布卷只剩半卷，湿的那卷摊在箱盖上。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "湿纱布不能留过夜。"
    "他把湿纱布抽出来，卷紧，塞进灯台边缘烘着，又从箱底翻出干的一卷。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "明礼，记一笔，纱布耗半卷。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "记了。"
    "祝明礼左手执笔，账册边角落了一个位置记号。"
    "阁外，傅敬堂站在门侧，面朝窗下旧院方向，铜烟杆攥在右爪，没点火。"
    "灯光只照到他半个背，尾巴垂着，一动不动。"
    "晏文昭从蒲团边起身，走到门口，看了他一眼，没出声，退回来。"
    "皇甫承宇在灯台另一侧翻开卷宗夹，夹页里压着两段笔录，纸角对齐。"
    $ vn3_focus("huangfuchengyu", "angry")  # asset-inject:focus
    huangfuchengyu "第三段，现在补。"
    "他戴上手套翻纸，硬笔蘸墨，落字前先吹干。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "今日行程、阁内方位、伤情处置，三项落进去。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "先生，伤情照白医生报的写？"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "照处置写，不照感觉写。"
    "裴砺靠墙的蒲团上，旧绑腿拆开，小腿一道口子结了痂。"
    "白金明收了纱布卷，绕过去，膝压住箱盖，重新点了一遍药瓶。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "裴砺，腿，换布，明日少走半程。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "走得动。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "走得动也换。"
    "白金明咬开绷带一头，一圈一圈裹上去，新旧布交接处压平。"
    "裴砺没再说话，把厚帆布背带从右肩换到左肩。"
    "皇甫承宇吹干最后一行墨，把纸放回夹页。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "晏领队，第三段补完，你过目。"
    $ vn3_focus("yanwenzhao", "confident")  # asset-inject:focus
    yanwenzhao "看过，没错。"
    "晏文昭听完整个过程，从头到尾没插话，这时候才开口。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "裴砺，里侧那个蒲团让给你，腿放平。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "我坐外侧就行。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "里侧。"
    "裴砺把背带卸下来，挪到里侧蒲团上，腿伸直，靠了墙。"
    "金诚在背风处坐下来，把草约抽出来，指甲顺着划销线又压了一遍。"
    $ vn3_focus("jincheng", "serious")  # asset-inject:focus
    jincheng "先生，压补给价那笔，草约上改过了，笔录里要不要提？"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "改动落了指甲印，算数。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "算数就行。"
    "金诚把草约折起，贴着钱袋收进怀里。"
    "祝明礼翻到账册新页，先称各位。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "今晚压价那笔和让步换位那笔，我要当面摊开记。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "摊。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "补给压价，金爷让了四十文，折进抵股。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "换位，阁钱免了半宿，抵明日册页。"
    "金诚数了两遍账串，抬眼。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "记上，两笔都记我名下。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "还有一笔。"
    "祝明礼铅笔停了停。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "金爷从出资人记成了债主，身份这一栏，我改了。"
    "灯台的烛响了一声，火星落进灰里。"
    "金诚把账串从腕上取下，又挂回去。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "改得对。"
    "阁外，傅敬堂还站在原地，面朝旧院，灯光从他背上退开了一寸。"
    "晏文昭把蒲团往里侧铺匀了些，替裴砺把腿下的褥压实。"
    "祝明礼把夜灯往桌角挪了半寸，光压住账册折角。"
    "三本册子并排摊开，左边夹道账，中间抵股账，右边补给账。"
    "他先用袖口擦了指腹，才去翻页。"
    "纸角有先前折出的痕，他对着痕翻到股份那页。"
    "金诚蹲在桌对面，账串挂在腕上，珠子一颗颗拨到底。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "夹道账先对。"
    "他用铅笔点着夹道账的一行。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "脚钱三笔，前两笔落了，第三笔在这里，空着。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "空着的是垫的，记我垫付。"
    "金诚说完，指甲在账串上压了一下。"
    "祝明礼在空处落笔，笔尖停了一下，把数写完。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "垫付三笔，金爷名下，共这个数。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "对。"
    "金诚把账串凑近灯，又数了一遍。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "补给账，册页那行，压过的价也并进来了。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "并进来了，抵股账里同一行我画了钩。"
    "祝明礼把抵股账推过去半掌。"
    "金诚没接，先看股份栏。"
    "股份栏留着一处空，墨迹只写了半个字。"
    "金诚的指尖停在那半个字上，停了三息。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "这里。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "是，这里。"
    "祝明礼的手离开纸面，压在自己膝上。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "这个空，是留给出资人的，还是留给债主的。"
    $ vn3_focus("zhumingli", "serious")  # asset-inject:focus
    zhumingli "按文书看，两样不能同栏。"
    "灯芯响了一声，火苗矮下去一截。"
    "祝明礼拨了拨灯芯，火又立起来。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "金爷原来的股份划销了两笔，这一栏我留到现在，没敢填。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "没敢。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "不敢，这一栏填下去，银钱就定死了。"
    "金诚把指尖从纸上收回来，指腹蹭了蹭裤腿。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "定死了好，定死了不扯皮。"
    "他又把指尖放回那半个字上。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "写债主。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "写了债主，股份栏就断在这里，后面的抵付要另起一页。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "另起就另起。"
    "金诚把腕上的账串解下来，搁在灯旁。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "我出一页纸钱。"
    "祝明礼看了他一眼，低头翻出一张新纸，裁齐了边。"
    "新纸压在三本册子最右边，他用铅笔在页角记了个位置记号。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "另起一页，抬头我写抵付账。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "写。"
    "金诚张口报了个数。"
    "祝明礼擦了指，落笔，先写数目，再写名目。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "抵付账第一笔，金诚，册页抵付并垫付脚钱，合计如此。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "合计里把阁钱那半宿也算进去。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "阁钱是免的，没有支出。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "免的也是钱，记进抵付，我认。"
    "祝明礼的铅笔停了停。"
    "他在合计后面添了一行小字，把免掉的半宿折成数目附在旁边。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "附注记免收，不入合计。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "行。"
    "金诚把账串重新挂回腕上，珠子归位。"
    "夜灯的油面晃了一下，影子在三本册子上挪了挪。"
    "祝明礼把三本册子按夹道、抵股、抵付的次序叠好。"
    "他抽出铅笔，数了数，三枝都在。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "金爷，这三笔对平了，我念最后一遍。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "念。"
    "祝明礼念数，一笔一笔，声音压得低。"
    "金诚听一笔，拨一颗珠子。"
    "念到最后一笔，金诚的珠子拨完了，手停在账串末端。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "平了。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "平了。"
    "金诚把账串收进钱袋旁边，钱袋贴身按了按。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "这一页收好，到了地头我要用的。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "我贴着文书夹收。"
    "祝明礼把新起的那页折好，塞进文书夹最里层。"
    "他吹了灯，屋里只剩灯台的光。"
    "金诚在黑里又数了一遍账串，珠子一颗没少。"
    "灯台的光缩成一小圈，阁楼外的风从板缝里进来。"
    "晏文昭把皮筒从内袋取出来，又按了回去。"
    "傅敬堂蹲在灯台边，把烛一根根码齐。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "窗下这边过去，砖缝里都是尘霜。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "嗯。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "三十年前，老爷在这片墙根歇过脚。"
    "傅敬堂说到这里就停了，左爪在旧皮囊上按住不放。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "骆鸣回来没有。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "哨声没响。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "我出去看一眼。"
    "裴砺把帆布背带往肩上提了提，出了阁门。"
    "骆鸣从廊上下来，顺风那一侧的耳朵贴着领口。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "西边二百步，有旧箱笼的味，不新。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "几个人。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "三个，走过去半个时辰了。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "文书夹我核对过，阁里的戳是全的。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "阁里的过所要在明日午前盖，隔夜不作数。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "那我明早第一个去。"
    "皇甫承宇翻开卷宗夹，把一页纸的角对齐。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "盖戳时要念一遍底册的数目。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "数目我背下了。"
    "门板响了一下，裴砺回来，肩上落了一层尘粉。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "外头没动静，杂物阁那边灯灭了。"
    $ vn3_focus("yanwenzhao", "surprised")  # asset-inject:focus
    yanwenzhao "守阁人睡了就别惊动。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "我把包挪到背风那一头。"
    "裴砺把三个包摞在风口，自己坐在包和灯台之间。"
    "白金明把药箱打开，先点了一遍药瓶。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "感染药用剩一份，明礼，记上。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "记了，减一格。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "傅老的手今夜要再换一次布。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "不急，等册码完。"
    "傅敬堂把最后一根烛放进灯台，烛头朝左。"
    "白金明膝头压住箱盖，取出纱布卷。"
    "晏文昭走到灯台边，看傅敬堂左爪里那半片纸角。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "傅老。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "晏领队。"
    "傅敬堂从旧皮囊里取出一本皮面开裂的手账，册中缺了一页，撕口发新；缺的那一页，记的是三十年前的托付。"
    call vn9_cg_mount_cg13  # CG 挂载: cg13
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "那残片，明早过所盖完再收。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "我攥着，不碍事。"
    "金诚靠在墙根，账串从腕上褪下来一圈。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "明早过所的押金，我先数出来。"
    "金诚数了两遍钱袋里的钱，数完贴身收好。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "晏领队，到了地头，这笔账我不能少一粒珠。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "少不了。"
    "晏文昭把皮筒再次取出来，放到膝上，没有翻开。"
    "骆鸣在门边坐下，皮哨挂在指头上。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "后半夜我守，裴砺你睡前半夜。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "我睡不着，你先睡。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "那我守上半夜，换你的时候哨两声。"
    "灯台里一根烛塌下去，火星跳了一下。"
    "傅敬堂伸手把烛拨正，烛头还是朝左。"
    "晏文昭把皮筒收回内袋，掌心在衣襟上按了一下。"
    "后半夜的风从阁楼的缝隙里钻进来，灯台的火苗矮了半截。"
    "裴砺起来的时候没出声，先把自己的包挪到骆鸣身侧挡风。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "去睡。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "风向变了，从西北转过来。"
    "骆鸣的鼻尖朝门口动了两下，耳朵压低。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "没有生人味，旧院那边有灯油味。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "报过了就睡。"
    "骆鸣把辨味小本收进怀里，退到蒲团边躺下，皮哨塞进领口。"
    "裴砺在门边坐下，短棍横在膝上。"
    "晏文昭没睡，靠着墙，短杖立在腿边。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "天亮前再走一段。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "走夜巡还是等天亮。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "等天亮。"
    "裴砺应了一声，往灯台里添了一根烛。"
    "灯光把他的影子投在旧箱上，箱影随着火苗晃。"
    "祝明礼醒了一半，撑着坐起来，先摸的是账册。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "阁里的文书我再看一遍。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "天亮再看。"
    "祝明礼把文书夹按回胸口，又躺下去，耳朵还在动。"
    "傅敬堂没睡，坐在灯台另一侧，铜烟杆横在膝上。"
    "他伸手把烛码齐，烛头还是朝左。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "傅老，垫块毡子再坐。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "不碍事。"
    "裴砺把自己的毡子扔过去，傅敬堂接住，铺开一半，另一半垫在左爪下。"
    "皇甫承宇在灯光能照到的角落里，卷宗夹摊在膝上。"
    "他翻到夹页，用尾尖压住包带，戴上手套看纸。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "到了阁里，见证格式还差一处要补。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "补什么。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "到达时辰，要落字，还要一枚在场人的指印。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "我按。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "主家按印，见证人另签。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "谁签。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "在场三人以内，白医生或者傅老都行。"
    "傅敬堂在灯台边应了一声，没有抬头。"
    "皇甫承宇把那一页折出角，收进夹子。"
    "白金明靠在药箱边，睁着眼，药箱盖上有他膝头的灰印。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "明礼的左手，天亮我再看一次。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "白医生，我睡下了。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "睡下了就好。"
    "白金明把药箱盖掀开一条缝，点了点数，又合上。"
    "金诚在背风处坐着，账串绕在腕上，指头一颗颗拨过去。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "过了阁楼，下一处阁位要另算钱。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "算。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "十一天的银钱，我已经记到第九天。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "记。"
    "金诚拨完最后一颗，把账串贴身收好。"
    "灯台的火稳下来了，裴砺盯着门缝外的旧院。"
    "旧院在星光下泛一层灰白，墙根那头看不见人。"
    "裴砺扔了一颗瓦片在门边，听响，没动静。"
    "他换了个坐姿，短棍挪到右手边。"
    "晏文昭从内袋取出皮筒，翻到第七页，纸角有一道旧折痕。"
    "他用指腹顺着折痕压了一下，看纸上的偏处，又收回去。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "过了阁楼偏东，不走过道。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "偏东多远。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "半天脚力。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "过道有卡子。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "所以不走。"
    "裴砺点头，把这句话当作收了。"
    "骆鸣在蒲团里翻了个身，耳朵贴着领口。"
    "祝明礼的呼吸匀了，账册还在胸口压着。"
    "傅敬堂把铜烟杆转了半圈，烟锅朝上，没点火。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "三十年前，这个时辰已经上路了。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "那时阁里的人多。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "多，案口有七八个。"
    "他停在这半句上，指头摸了摸左爪里攥着的残片一角。"
    "裴砺没再问，往灯台里看火。"
    "皮筒收回内袋，晏文昭掌心按了一下。"
    "门缝外的天色还黑着，旧院那头的墙根只露一个尖。"
    "裴砺拿起瓦片又扔了一次，还是没动静。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "后半夜清。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "清就走。"
    "裴砺把绑腿解下来，布角发硬，换下来叠好。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "腿上这条得换，旧布不能再用。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "让我看看。"
    "白金明开箱先点数，纱布卷抽出一段，咬断一头。"
    "裴砺把裤腿卷到膝下，伤口结了痂，边上还有一圈红。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "红圈没扩，擦净，换布，今日少走为好。"
    "金诚蹲在背风处，账串从腕上取下，摊在膝头。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "少走半日，阁位就得另算，一夜的坐位钱挂谁名下。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "挂我名下。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "行，记上了。"
    "他指甲在串绳上压过一道，又数了一遍钱袋。"
    "祝明礼翻开账册，右手仍僵，换了左手执笔。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "先把补给账对一遍，再定走不走。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "账目对平，行程变更要另立一笔。"
    "皇甫承宇戴上手套翻卷宗夹，纸角对齐，吹了吹上一页的墨。"
    "骆鸣站在高处，鼻尖朝风向动了动。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "东北十里有阁，顺风，人味淡。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "淡才好压价。"
    "晏文昭把皮筒从内袋取出，翻到第七页，纸角折痕压平。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "走哪条，账先立清。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "脚钱是我垫的，名字不在账上。"
    "金诚把草约抽出来，抵股那一栏空着，他用指节敲了敲。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "册页、灯油、纸料，今日的价我来谈。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "腿伤的那位坐位让出来，坐位折价也算清。"
    "傅敬堂把烛一根根码齐，退后半步，坐在灯台边。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "阁里的烛，点起来快，省着些。"
    "白金明给裴砺换完布，绷带收尾压平，药瓶按大小放回箱内。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "腿上受限一格，坐位让出，今夜半坐。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "不用让。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "让。"
    "裴砺没再说话，把旧绑腿折起来塞进包底。"
    "祝明礼擦了指头，铅笔在本子上落数。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "蒲团八个，灯油八份，纸料续两叠，逐项报给金爷过目。"
    "金诚接过账册，一行一行看，指腹停在草约的划销线上。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "八个坐位的钱压下去，换到阁里坐，全队多走半日。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "十里阁，半日够。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "走。"
    "皮筒放回内袋，晏文昭掌心按了一下。"
    "皇甫承宇在夹页上补一行小字，笔迹末尾吹干，卷宗按角对齐。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "行程变更这笔，我这边记见证。"
    "骆鸣收了皮哨，麻绳卷背回肩上，先一步下了梯。"
    "天色发白，旧院墙根尖上挂了一层霜。"
    "祝明礼合上账册，边角的记号折了一道，贴回胸口。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "半日工时折入价，金爷点头就生效。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "点了。"
    "他指甲把那道折价压进串绳，贴身收好钱袋。"
    "裴砺背起最重的包，转身挡在风口。"
    "队伍依次起身，晏文昭压在队尾，短杖点着地砖跟上。"
    if wire_auto:
        jump vn9_ch12_a
    jump vn9_ch13

label vn9_ch12_a:
    jump vn9_ch13

label vn9_ch12_b:
    jump vn9_ch13

label vn9_ch12_c:
    jump vn9_ch13

# ---------- Ch13 ----------
label vn9_ch13:
    $ vn3_bgm("tension", fade=0.6)
    scene bg vn9_pei_shan_jian_zou_lang  # asset-inject:bg
    # CG: CG14（相符 · 照挂）
    "天将黑时，廊下的灯忽然一齐灭了，队伍在旧宅廊下停住；总闸就在廊下，闸柄落到底。"
    $ vn3_focus("luoming", "angry")  # asset-inject:focus
    luoming "东侧地库后头有一处壁龛夹层。"
    $ vn3_focus("luoming", "sad")  # asset-inject:focus
    luoming "墙皮剥落，离此约三百步。"
    $ vn3_focus("yanwenzhao", "angry")  # asset-inject:focus
    yanwenzhao "谁在里头，看得出来吗。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "隔道墙看不实。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "烛灰的味道飘过来，是旧的。"
    $ vn3_focus("yanwenzhao", "sad")  # asset-inject:focus
    yanwenzhao "你去摸一圈。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "裴砺随后，别进夹层。"
    $ vn3_focus("peili", "angry")  # asset-inject:focus
    peili "收到。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "两声哨是平安，一声折返。"
    "骆鸣把皮哨从领口取出来叼住，顺风往廊下去了。"
    "裴砺卸下背带，靠在一块石墩上，短棍横在膝前。"
    "晏文昭把皮筒从内袋取出，摊开看第七页。"
    $ vn3_focus("zhumingli", "angry")  # asset-inject:focus
    zhumingli "各位，按图上看，过了夹层就该下地库。"
    $ vn3_focus("zhumingli", "sad")  # asset-inject:focus
    zhumingli "夹层在文书夹里记过，是三年前封的档。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "按文书看，封档不等于无主。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "若有人占住，我们要留一份笔录。"
    $ vn3_focus("jincheng", "angry")  # asset-inject:focus
    jincheng "占住的要谈价。"
    $ vn3_focus("jincheng", "sad")  # asset-inject:focus
    jincheng "过闸钱我出，别的钱不认。"
    "晏文昭把纸角折痕对齐，卷回皮筒，塞进内袋。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "等骆鸣回来再定。"
    "傅敬堂蹲在烛台边，把烛一支支码齐，没有点火。"
    $ vn3_focus("fujingtang", "angry")  # asset-inject:focus
    fujingtang "三十年前那档，天黑前换一班人。"
    $ vn3_focus("fujingtang", "sad")  # asset-inject:focus
    fujingtang "要是旧灰，就该是没人守了。"
    $ vn3_focus("peili", "sad")  # asset-inject:focus
    peili "没人守也要摸一遍。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "是，裴砺说得是。"
    "白金明打开药箱，先点数，纱布卷还剩四卷。"
    $ vn3_focus("baijingming", "angry")  # asset-inject:focus
    baijingming "过夹层前各人喝口水，夜里地库凉。"
    "晏文昭拿出半块干粮，掰了一角递给祝明礼。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "多谢晏领队。"
    "廊上没有哨声，也没有别的声音。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "他走得不快。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "在辨味。"
    "晏文昭站到高处，顺风站了一会。"
    "风里只有旧纸和烛灰的味道。"
    "廊顶传来两声哨，短，干脆。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "平安。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "带包，跟上。"
    "裴砺把背带换到右肩，起身。"
    "骆鸣从廊上下来，鼻尖还朝着夹层方向。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "夹层内无人迹。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "门是虚掩的，门轴锈死了一半。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "烛灰在灯盏里，是旧的，上头一层浮土。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "水缸见底，缸底有裂。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "墙上呢。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "墙皮剥落，露出来的夯土没新印。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "风向西南，我记了。"
    "骆鸣翻开辨味小本，往上面添了一行，收好。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "那我在账册上记一笔，酉时末，夹层无人。"
    $ vn3_focus("huangfuchengyu", "angry")  # asset-inject:focus
    huangfuchengyu "记账的，落位置。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "落了，边角做了记号。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "走。裴砺压后。"
    "队伍起包，骆鸣先走，晏文昭走在队尾。"
    "夹层那头，壁龛的墙皮在暮色里一块块往下掉着皮。"
    "晏文昭回头看了一眼，抬手把皮筒的位置按了按。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "晏领队，那灯盏的灰我去看过一眼。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "码法跟当年一样。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "一样怎么讲。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "烛头都朝里。"
    "晏文昭没有接话，脚下踩实一块地砖，跟上队伍。"
    "祝明礼在账册边角又描了一遍那个记号。"
    "队伍到廊下一处背风的角落，裴砺卸包先扶祝明礼坐下。"
    "晏文昭把皮筒从内袋取出，搁在膝上，没打开。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "风向顺，掌灯。"
    "骆鸣没下高位，鼻尖朝廊上那头动了动。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "廊上有人走过，旧的，两天上下。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "一只还是一伙。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "一只，脚轻。"
    "金诚把账串往腕上绕紧一圈，找了块石墩坐下，背对风。"
    "傅敬堂没坐，站在烛台那块凹地边上，左爪蜷起，指腹贴着砖缝来回摸。"
    "摸完一道缝，又换下一道。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "从这儿到夹层，账上记的是半日。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "傅老您上次走，也是半日么。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "……差不多。"
    "傅敬堂的视线没离开砖缝，铜烟杆挂在腰上，没取。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "灯谁点。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "我来。"
    "裴砺搬石墩拢盏，火石打了两下，七支烛同时亮起来。"
    call vn9_cg_mount_cg14  # CG 挂载: cg14
    "白金明蹲到灯边，开药箱，先点纱布卷的数目。"
    $ vn3_focus("baijingming", "sad")  # asset-inject:focus
    baijingming "纱布剩四卷，今晚不用动。"
    "祝明礼凑到火光里读图，铅笔在纸角点了一下。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "过夹层有两条下法，图上标的是东边那条。"
    "火光晃了一下，照见傅敬堂的耳朵朝东偏了偏，又摆回来。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "傅老。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "在。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "东边那条，能走。"
    "傅敬堂的左爪从砖缝上收回来，垂在身侧。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "东边那条，走得。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "路我走过一遍，脚印我不敢全认。"
    "晏文昭看了他一眼，把皮筒往内袋放回去，按了按。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "不全认也行。走到哪算哪。"
    "傅敬堂应了一声，转身去码烛，一支支，烛头朝里。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "明日过夹层，需留抵步的实证。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "墙、灯、文书，任一样落在纸上。"
    "金诚拨了一下账串。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "落纸可以，别耽搁脚力。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "半日足够。"
    "骆鸣从高位下来，到火边，掏出辨味小本，记了一笔风向。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "夜里风转北，火压低些。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "知道了。"
    "裴砺往灯盏里压了两块石片，火矮下去半截。"
    "骆鸣收本子的时候，鼻子又朝廊上那头动了一下，没出声，把耳朵贴到了领口。"
    "晏文昭看见这个动作，没问。"
    "他起身走到傅敬堂旁边，看他码烛。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "当年在这儿，也这么码。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "老爷定的法子，走到哪，烛头都朝里。"
    "傅敬堂的手停在一支烛上，半晌，把那支烛调转了头，又转回来。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "……当年到夹层，是傍晚。"
    "后半句咽了回去。"
    "晏文昭没催，退回火边坐下，取出半块干粮。"
    "祝明礼借火光对了两页账，铅笔换到左手，边角又描了一遍那个记号。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "明早我记抵步，从夹层东墙起笔。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "可以，我在旁见证。"
    "裴砺把最后一块石片压好，坐到风口那面，脊背朝外。"
    "火光缩成一团，照见傅敬堂立在夹层方向那头，左爪又蜷起来。"
    "夜里换岗，骆鸣拍了两声皮哨，回了一声风没变。"
    "傅敬堂那夜睡得偏左，铜烟杆横在枕边，没点火。"
    "晏文昭睡前把皮筒取出来，看了一眼纸角折痕，放回内袋。"
    "灯盏里最后一截烛烧到头，烛灰塌下去，烛头朝里。"
    "天亮前风换了向，烛台里的余烬压在灰下，只剩一点红。"
    "晏文昭先起身，毯子折成方块，压进背囊最底层。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "抵步记录须与方位逐段对应。"
    "他翻开卷宗夹，纸页按角对齐，硬笔在第三段下画了道线。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "第三段之后，是夹层。"
    "祝明礼听见这句，把账册从胸口掏出来，凑到火前。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "方位图在册后第七页，我现在翻。"
    "他数页数，指甲先停在那道折痕上，再整页翻开。"
    "第七页的方位用铅笔分段，每段末尾标着一个趟次数。"
    "夹层那一段只画了一个叉，旁边没有字。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "先生，这段只标了一个叉，是原本就有的。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "叉记的什么，前后页没有补注？"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "没有。抄的时候我就是照原样描的。"
    "皇甫承宇把夹页翻过去又翻回来，尾尖压住包带。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "那叉的位置，我记下了。抵步证明若缺此段，夹层即唯一节点。"
    "裴砺已经把背带勒上肩，旧伤那侧换到了新带。"
    "他往廊口走了两步，脚下的碎石滑了一滑，手掌撑在地砖上站稳。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "廊上结了层薄壳，先走的人踩实，后头跟着。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "到夹层要多久，路上这一顿省不省？"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "按第七页的趟次，晌午前后能到墙下。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "晌午前后。到了能借坐吗？"
    "他拨了一下腕上的账串，又停住手。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "坐一夜省一日坐位钱，这是笔账。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "墙要是塌了，坐位钱省不下来。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "塌了也省。空阁不收钱。"
    "白金明背着药箱过来，站到裴砺刚撑过的那块梯边。"
    "他抬眼看墙的方向，风把他的毛压向一边。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "风从夹层那头过来，带着一股陈年的灰味。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "里头若有人或牲口，味道不会这么干净。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "干净是好事还是坏事？"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "我只报味道，借不借坐另说。"
    "晏文昭取出皮筒，看了一眼纸角折痕。"
    "他没打开，又放回去，掌根把袋口压平。"
    "傅敬堂在几步外立着，左爪攥着皮囊的带子。"
    "晏文昭看他，看了有一会儿，没开口。"
    "傅敬堂也看他，铜烟杆挂在腰上，垂在旧伤那一侧。"
    "两个人都没提夹层那段路上有什么。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "晏领队，风小了，可以动了。"
    "晏文昭点了一下头，走到队尾站定。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "我记一笔，卯时起身，向夹层。"
    "铅笔在左手，字比平常歪，落完了他自己看了一遍。"
    "裴砺在前面踩出第一行脚印，碎石壳裂开一线。"
    "金诚最后摸了一下钱袋，跟上。"
    "队伍沿地库巷道走出一段，风从左肩后面过来。"
    "晏文昭压在队尾，第七页皮筒贴在内袋，走路时用手背压了一下。"
    "骆鸣在前面高处站定，鼻尖动了动，回头。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "西北三十步，有烟，细的。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "夹层的。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "近了看。"
    "裴砺把短棍换到右手，脚步没停。"
    "傅敬堂走在队伍中段，步子轻，左爪一直偏在旧伤那侧。"
    "祝明礼在傅敬堂前头半步，本子贴着胸前，边走边核对文书夹。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "按图，过这道搁板还有一处暂歇处。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "暂歇处之后就是夹层地界。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "对，我记下了。"
    "金诚把账串往腕上缠了一圈，落后祝明礼两步。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "暂歇处待多久，先说个数。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "一炷香。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "行，一炷香，我记。"
    "搁板上风硬，裴砺侧过半个身子，让脊背挡了一段。"
    "走到搁板顶，骆鸣蹲下去，指腹按在尘壳上。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "有旧脚印，五日往上，没盖住。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "几人。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "两人，往夹层方向。"
    "骆鸣摸出辨味小本，记了一行风向，收回怀里。"
    "下搁板到暂歇处，一处塌了半边的壁龛。"
    "裴砺先绕壁龛走一圈，短棍敲了两根梁。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "能用，靠里避风。"
    "金诚走到背风处，把钱袋解下来贴身放好，又看了一眼龛口。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "一炷香。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "嗯。"
    "晏文昭靠龛壁坐下，把皮筒从内袋取出，横在膝上，又放回去。"
    "白金明卸下药箱，先开箱点数，纱布一卷没少，药瓶按大小排齐。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "明礼，右手还僵。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "左手能写，笔迹歪，不影响记数。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "过了夹层再换一次药。"
    "祝明礼应了一声，铅笔在左手，账册翻到边角记号那页。"
    "傅敬堂在壁龛灯盏边蹲下，把烛一根根码齐，没点。"
    "铜烟杆横在膝上，他没拿起来。"
    "晏文昭看他码烛，看了片刻。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "傅老，这个壁龛，走过。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "走过。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "那年在哪歇的。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "就在这儿，老爷坐的位置，是我右手边。"
    "傅敬堂说到这儿停了，左爪在膝上收了收。"
    "晏文昭没追问，从怀里摸出半块干粮，掰了一角。"
    "金诚数了两遍钱袋，抬头。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "灯油不够，前面夹层补，钱我出。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "我记一笔，夹层补油，金爷出。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "补油的花销走公账，不另立条目。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "行，走公账。"
    "皇甫承宇翻开卷宗夹，取硬笔，写了一行，吹干墨，按角对齐放回去。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "到夹层之后，先录一份行程笔录。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "到了再录。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "越早录，越省口舌。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "先赶工。"
    "皇甫承宇收了笔，尾尖压住包带，没再开口。"
    "裴砺从龛口回来，把短棍插回腰后。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "搁板那边没人跟。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "几时动。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "现在就动，香烧完前能出这段巷道。"
    "晏文昭起身，手背又压了一下内袋，走到龛口。"
    "傅敬堂把码好的烛留在灯盏边，起身跟上，左爪攥着皮囊带子。"
    "祝明礼合上账册，先称各位。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "我记一笔，暂歇处一炷香毕，续行，向夹层。"
    "铅笔落完，他用左手把纸角抚平。"
    "骆鸣先出去，顺风站上高处。"
    "两声皮哨，短而齐。"
    "裴砺回头点了一下人数，八个，一个不少。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "走。"
    "队伍从塌了半边的壁龛前鱼贯出去，晏文昭照旧压在队尾。"
    "壁龛的灯盏里，码齐的烛一根没动。"
    "巷道尘壳在脚下一线一线裂开。"
    "天黑透前，巷道收窄，风从右侧压下来。"
    "骆鸣在前面停下，抬手指了指右前方一处背风梯阶。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "梯阶下，避风，五十步。"
    "裴砺先过去，卸包，把晏文昭的包放在靠里的位置。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "晏领队，里头。"
    "晏文昭走到梯阶下，手背压了一下内袋，才坐下。"
    "金诚绕到梯阶另一侧，找背风处，把账串从腕上取下来数了一遍。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "明礼，今日银钱花销，报个数。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "金爷，我先对一遍账，一刻钟后报。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "行，我等着数。"
    "祝明礼擦了指头，翻开账册，铅笔换到左手。"
    "白金明把药箱放在平石上，膝压住箱盖，点数纱布卷。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "纱布余两卷，夹板一副，抗感染的药还有一份。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "省着用。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "省着用，够到终点。"
    "傅敬堂蹲在灯盏边，把烛一根根码齐，左爪搭在皮囊上。"
    "晏文昭从内袋取出皮筒，放在膝上，又放回去。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "晏领队，暂歇这一段，我补一句笔录。"
    "他戴上手套翻开卷宗夹，先把纸角对齐。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "今夜位置须落在纸面上，明日才好衔接。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "落。"
    "皇甫承宇落笔，写完吹干墨，把纸压进夹页。"
    "骆鸣从高处下来，鼻尖先动了一下。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "北面无烟火味，夹层方向，静。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "多远。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "五里上下，顺风能闻见人，再远我不报。"
    "裴砺点头，把短棍插在砖缝里，坐到晏文昭外侧，脊背挡住风口。"
    "祝明礼凑到火光最近处读图，指尖点到夹层的记号。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "图上夹层旁有一道叉线，我记不清来处，明早到近前再对。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "对。"
    "祝明礼在账册边角画了个小记号，合上，贴回胸前。"
    "灯盏里的烛烧到一半，傅敬堂又添了一根，码正。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "老爷从前过这儿，也是在这样的梯阶下歇。"
    "他说到这儿就停了，低头拨了拨火。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "傅老，后半截呢。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "记不全了，歇吧。"
    "他把铜烟杆握在手里，没有点火。"
    "金诚数完账串，把钱袋贴身收好，靠上夹墙。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "明礼，一刻钟到了。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "金爷，两笔，布鞋一双八十文，过闸的开道钱两百文，与草约对得上。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "对得上就行。"
    "他用指甲在草约上压了一道线，收回腕上。"
    "白金明挨个看了一遍手上的旧伤，到裴砺肩前停下。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "裴砺，背带勒的这道，明日换肩背。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "换。"
    "白金明收回手，把药瓶按大小排回箱里。"
    "晏文昭把半块干粮掰开，分了一半给傅敬堂。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "吃。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "多谢晏领队。"
    "两人就着火光吃完，傅敬堂把碎屑拢进掌心，抖在砖缝外。"
    "骆鸣靠着梯阶闭眼，耳朵却还立着，鼻尖偶尔动一下。"
    "祝明礼打了个呵欠，用左手把账册的纸角抚平。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "我守前半夜，裴砺守后半夜，行吗。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "行，一炷香换一回。"
    "火矮下去，傅敬堂把最后两根烛码在灯盏边，没有添。"
    "晏文昭坐着没动，手背压在内袋上。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "晏领队，今夜笔录我落在第七页了。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "落吧。"
    "晏文昭翻开皮筒，抽出纸页，先看纸角的折痕。"
    "第七页的折痕是新的，他顺着痕把纸压平，看了一遍，放回筒里。"
    "皮筒贴回内袋，手背又压了一下。"
    "骆鸣忽然睁眼，耳朵转向北面。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "有人，北面五里，脚步，两个人。"
    "裴砺抓起短棍站起来。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "往这边来。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "不，绕着走，不冲我们。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "看着。"
    "骆鸣重新上了高处，皮哨留在手里，没有吹。"
    "灯盏边没人说话，烛烧出一声轻响。"
    "祝明礼把铅笔攥在左手，账册贴在胸前。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "两个人的事，不值一趟路钱。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "少说话。"
    "金诚把话咽回去，账串在腕上转了半圈。"
    "一刻香过去，骆鸣从高处下来。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "走远了，东南，不出声了。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "接着守。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "守。"
    "晏文昭靠上梯阶，短杖横在膝上。"
    "傅敬堂把皮囊垫在脑后，左爪攥着什么，隔着皮囊看不真切。"
    "灯盏里的烛塌下去一截，火星跳了两下。"
    "祝明礼盯着火，数着换哨的香。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "一炷香毕。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "换我。"
    "两人换位，祝明礼挪到裴砺刚才的位置，脊背对住风口。"
    "晏文昭没有合眼，手背一直压在内袋上。"
    "北面的风换了个向，骆鸣的鼻尖又动了一下。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "明礼，记一笔，风向转北偏东。"
    "祝明礼翻开辨味小本递过去，骆鸣报了方位，他抄在角上。"
    "后半夜剩下的烛还剩四根，傅敬堂睡前又数了一遍。"
    "天亮前风停了，灯盏只剩一层红灰。"
    "晏文昭坐直，把皮筒从内袋取出来，又放回去。"
    "傅敬堂已经醒了，左爪摊开，掌心里压着那片文书残片。"
    "残片边缘磨得发白，折痕压着折痕。"
    "他把手收拢，塞回皮囊。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "傅老，起身。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "醒着。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "墙。"
    "傅敬堂应了一声，起身，步子偏左，绕过灯盏。"
    "裴砺收了短棍，跟上。"
    "骆鸣先一步上了坎，站在高处，鼻尖朝着北偏东。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "三百步，下风口，无烟。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "无火，人也在。"
    "众人往梯下走，潮气沾了衣袖。"
    "夹层就在廊下，半人高的壁龛塌了一段缺口。"
    "傅敬堂在缺口前停下，先看，再伸手摸砖缝。"
    "指尖顺着缝走，走到底，缩回来。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "三十年前这个缺口就开了。"
    "晏文昭立在缺口外，没有进去。"
    "皇甫承宇摘了手套，翻开卷宗夹。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "此处若在原方位节点上，需记方位与现状。"
    "祝明礼掏出账册，铅笔先在指上擦了一下。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "我先记方位，北偏东三百步，缺口一处。"
    "骆鸣绕着墙走了半圈，在墙根蹲下，看地上的印子。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "印子两层，旧层风化，新层到昨夜为止。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "新的呢。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "兽蹄，两足，不辨。"
    "裴砺蹲下去，拿短棍拨开浮土。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "脚印我不敢全认。"
    "他说完就停了，继续摸砖缝。"
    "金诚站在背风处，账串绕在腕上，数了两遍珠子。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "探一趟的工钱照旧，进夹层另算。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "傅老先进。"
    "傅敬堂进了缺口，走三步，停一步，左爪一直贴着墙。"
    "夹层内空着，一圈塌龛，灯盏里是湿灰，灰面上没有浮尘翻动的痕；搁板上的浮尘有一道被人抹过的新痕，东西被翻动过。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "无烟火。"
    "晏文昭这才跨进缺口。"
    "白金明把药箱放在龛外的石上，先点数药瓶，再抬头看。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "若要留人守这里，夜里受风，我的药撑不住两份。"
    "晏文昭走到墙内侧，短杖点了一下墙面。"
    "墙皮剥落处露出一道刻痕，三横一竖，半截。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "刻痕。"
    "傅敬堂凑近，看了很久，没有伸手。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "老爷那时候，也刻过。"
    "他停在半句上，退开半步。"
    "皇甫承宇翻到夹页蘸好硬笔，墨悬着没落。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "落笔之前，诸位需定先记哪一条。"
    if wire_auto:
        jump vn9_ch13_a
    jump vn9_ch14

label vn9_ch13_a:
    jump vn9_ch14

# ---------- Ch14 ----------
label vn9_ch14:
    $ vn3_bgm("confrontation", fade=0.6)
    scene bg vn9_men_ting_yu_hui_ke_shi  # asset-inject:bg
    # CG: CG15（相符 · 照挂）
    "门厅的条案上只剩两份文件还摊着，纸面发旧，边角磨出毛。"
    "中间人从门外递进来两份文件，一份是队中草约，一份是外场买家的条件书；两份在案上对推，其中一份要当场画押弃权。"
    call vn9_cg_mount_cg15  # CG 挂载: cg15
    "案面积着经年的尘，原先搁笔砚的位置只剩一圈印。"
    "傅敬堂走进来，先在门口站了片刻，再一寸一寸往里挪。"
    "他抬左爪，先摸了纸缝。"
    "裴砺卸下背上的包，放在门边干燥的地方，人站到风口那侧。"
    "骆鸣没有进门，他在外头绕了半圈，从窗洞探头。"
    "鼻尖动了动，他缩回去，站在檐下。"
    $ vn3_focus("luoming", "angry")  # asset-inject:focus
    luoming "里头没人待过，纸味重，风从南墙裂缝走。"
    "晏文昭点头，走到案前，抬头看了一遍，又低头。"
    "皇甫承宇摘下手套，指腹擦过纸面的字口。"
    "祝明礼翻开账册，把本子贴在胸口，凑近了看。"
    "纸面从腰的高度起，密密排着条目，深的深，浅的浅。"
    "条目长短不一，有的只写名目，有的把条款写全，末尾再缀一行小字。"
    "小字多是后补的注，笔画比条目浅一层。"
    "金诚站在门口，没进来，账串绕在腕上，用指甲拨了一粒。"
    $ vn3_focus("jincheng", "angry")  # asset-inject:focus
    jincheng "站半刻，看一眼就走，这天黑得快。"
    "屋里没人接他的话。"
    "傅敬堂沿着案面，从最左一行看起。"
    "他走得慢，爪尖在字口上方虚悬，不落下去。"
    "晏文昭退开半步，让他一个人对着那两份文件。"
    "白金明把药箱放在案边旧印上，箱盖朝上摆正。"
    $ vn3_focus("baijingming", "angry")  # asset-inject:focus
    baijingming "不急着走，这屋里不冷。"
    "傅敬堂一行一行看过去，到第二排中段，停住了。"
    "那一处条目比周围的深，四字，笔画边缘齐整。"
    "第四字的捺笔收尾上挑，挑出一个尖。"
    "他把脸凑近，鼻尖离纸不到一掌。"
    "然后他从怀里摸出旧皮囊，取出那片文书残片。"
    "残片边缘发脆，一角在多年前被攥碎过，茬口发白。"
    "他把残片翻到背面，凑到条款旁边。"
    "残片背面有一道压痕，捺笔的尾端同样上挑。"
    "他看了很久，左爪把残片攥进掌心。"
    $ vn3_focus("fujingtang", "angry")  # asset-inject:focus
    fujingtang "晏领队。"
    "晏文昭走近，站到他侧后。"
    $ vn3_focus("yanwenzhao", "angry")  # asset-inject:focus
    yanwenzhao "哪一处。"
    "傅敬堂抬爪，指了第二排中段那四字。"
    $ vn3_focus("fujingtang", "sad")  # asset-inject:focus
    fujingtang "这名字，我认得。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "刻的人手重，收笔挑尖，三十年没改。"
    "皇甫承宇上前，摘了手套的右手悬在字口上方。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "按文书看，这道挑尖与残片压痕同出一手。"
    "祝明礼凑得最近，铅笔在本子上比了一下字距。"
    $ vn3_focus("zhumingli", "angry")  # asset-inject:focus
    zhumingli "各位，条目内有旧痕，不是近日新写。"
    "晏文昭把内袋里的皮筒隔着衣料按了一下，没取出。"
    $ vn3_focus("yanwenzhao", "sad")  # asset-inject:focus
    yanwenzhao "名字念什么。"
    "傅敬堂停了半晌，只应了一声。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "老爷的名字，四字都全。"
    "他把残片重新塞回旧皮囊，皮囊系绳系了两道。"
    "铜烟杆从腰间解下来，横在掌上，没点火。"
    "骆鸣在檐下吹了两短声哨，报外头无事。"
    "裴砺看了一眼天色，把门边的包重新背回肩上。"
    $ vn3_focus("peili", "angry")  # asset-inject:focus
    peili "晏领队，看完就走，前面还有路。"
    "晏文昭没有立刻应，他盯着那四字看。"
    "看完，他从怀里取出皮筒，抽第七页，只看纸背。"
    "纸背的压痕与纸上挑尖对上，他把纸卷回，皮筒入内袋。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "照原刻记下，明礼。"
    "祝明礼应声，铅笔在账册边角落下一个位置记号。"
    "傅敬堂最后又摸了一次纸缝，爪尖停在名字下方。"
    "他退开一步，转身朝门口走，步子照旧偏左。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "老爷走的时候，也在这案前站过。"
    "金诚在门口拨停账串，侧身让开半个门框。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "天黑前过口子，一刻的工夫，够用了。"
    "晏文昭把皮筒贴内袋压实，看了一眼那两份文件。"
    "他抬指，指背在纸上那四字旁碰了一下。"
    "然后转身，压在队尾，跟着众人出了门。"
    "傅敬堂走在最后，出门前回头看了一眼。"
    "残片在旧皮囊里，攥过的那一角又碎了一线。"
    "门厅檐下摆了一张旧条案，祝明礼把账册摊开在案上。"
    "他把三枝铅笔按长短排好，抽出中间那枝。"
    $ vn3_focus("zhumingli", "sad")  # asset-inject:focus
    zhumingli "方才文件上的条目，我照原样记一笔。"
    "皇甫承宇解开卷宗夹，把硬笔在印泥盒边搁正。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "条款名目与对应位置，需逐条落墨。"
    "傅敬堂站在条案下首，旧皮囊挂在左腕，爪背朝着案面。"
    "骆鸣的鼻尖先动了一下，凑近账册那行字。"
    $ vn3_focus("luoming", "sad")  # asset-inject:focus
    luoming "这字迹，我在一处旧物上见过相似的。"
    "祝明礼抬眼看他。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "哪一处，骆鸣。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "三十年前的文书，背面有刻痕，笔锋是一个走法。"
    "傅敬堂的左爪伸进旧皮囊，把那残片攥住。"
    "攥过的一角又碎下一线，落在靴边的浮土里。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "……文书早烂了。"
    "骆鸣没有接话，把辨味小本翻开，压在桌角。"
    "晏文昭压在队尾，站在檐影里，短杖头点了一下地面。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "旧事在哪一段，照实说。"
    "傅敬堂低头，爪尖把皮囊口捻了捻。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "在旧道段没的。"
    "他说完，又低声补了半截。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "旧道第三十步，塌房……记不太清了。"
    "皇甫承宇翻过夹页，硬笔蘸墨，在纸上一行一行落字。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "方才所见条目，在纸面向东第三行。"
    $ vn3_focus("huangfuchengyu", "angry")  # asset-inject:focus
    huangfuchengyu "旧道段的条目，先前录的是第七行。"
    "他把纸角对齐，吹干墨迹。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "两处有出入，需在笔录中注明。"
    "祝明礼在账册边角把位置记号描深一道。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "旧道口径是旧道，条目位置偏西，我照两处分记。"
    "傅敬堂把残片攥得更紧，爪缝里又漏下一点碎屑。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "……老爷记着的是旧道。"
    "晏文昭看了他一眼，没有追问。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "照实录，出入留着。"
    "金诚站在背风处，拨停账串，往桌上瞥了一眼。"
    $ vn3_focus("jincheng", "serious")  # asset-inject:focus
    jincheng "笔录不收钱，费工夫。一刻的口子，快些走。"
    "裴砺卸下背带，把帆布包搁在桌边，站到风口上。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "白医生，药箱封好没有。"
    $ vn3_focus("baijingming", "sad")  # asset-inject:focus
    baijingming "纱布卷数目点过，封了。"
    "白金明把药瓶按大小排进箱内，膝头压住箱盖扣上搭扣。"
    "皇甫承宇的硬笔又落了一行，写完吹干。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "旧道表述，录作：口述旧道段，与纸面位置不符。"
    "傅敬堂没有抬头，只应了一声。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "……照先生录吧。"
    "骆鸣把小本合上，塞回怀里，耳朵朝廊口转了一下。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "西口无风，二十步内没人走动。"
    "祝明礼把账册贴回胸前，铅笔收进袖口。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "这一笔记完了，随时可以动身。"
    "晏文昭把皮筒从内袋取出，摊开第七页看了一眼，又放回。"
    "他抬步，压回队尾，短杖先点了一下门槛外的地砖。"
    "傅敬堂最后一个出门，左爪攥着残片，碎角比先前又少一线。"
    "门厅堂内只剩一盏油灯，灯芯结了花，没人去剪。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "条目要逐处过一遍，抄进账册夹页才作数。"
    "他把账册摊在柜面上，又从文书夹里抽出一张折过的旧纸。"
    "纸上是傅敬堂白天口述的条目位，字迹被夜巡压得深浅不一。"
    "皇甫承宇坐在柜侧，卷宗夹摊开，夹页按角对齐。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "先录原口述，再录纸面实位，两栏并排。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "好，我先念我这边抄的。"
    "祝明礼把账册推到两人中间，指头点在第一行。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "第一份文件，傅老说的是北条东侧第三款。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "纸面实位在北条东侧第四款，差一款。"
    "祝明礼铅笔在夹页上落了两笔，一格一格划清。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "差一款，我记作差一款，不写成错。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "出入与差错要分开录。"
    "他吹干刚落的墨，尾尖压住包带，夹页再翻一页。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "第二处，口述说是库房后款。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "实位是库房前款，门洞旁那一段。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "前后之别，记作方位出入。"
    "祝明礼抄完这一行，铅笔换了枝新的，笔尖在袖口蹭了蹭。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "第三处，傅老说的夹道款，实位也对得上，一字不差。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "相符之项也要录，落一句，相符。"
    "柜面上摊着三张纸，谁的手过去，先把自己的纸角对齐。"
    "油灯的花结得大了，皇甫承宇摘手套，用指腹把灯芯拨了一下。"
    "亮了一圈，第三行那两个字清楚起来。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "一共五处条目，前三处抄完了。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "后两处，等傅老进来再说，我不代录。"
    "祝明礼抬头往门那边看了一眼，又低头把前三行数了一遍。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "三处里两处有出入，一处相符，账面上是这样。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "出入不折损口述，只折损证明的写法。"
    "他把印泥盒往卷宗夹旁挪了半寸，盒口朝外，摆得端正。"
    "傅敬堂从外间进来，左爪还攥着残片，步子轻，落地没有声。"
    "他在柜前站定，先把自己那张旧纸的折角抚平。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "抄到哪一处了。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "傅老，前三处抄完，后两处等您。"
    "傅敬堂低头看那两栏，左爪把残片往袖里又收了一分。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "第四处，西条底，靠门那一款。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "实位是西条底靠屏风那面，门在屏风再过去。"
    "傅敬堂停了半句，眼睛落在案上，没落在纸上。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "……门，是后来的。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "录作，门为后设，款位照实录。"
    "祝明礼铅笔落笔，两栏各一行，中间留了一指宽的空。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "第五处呢，傅老。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "第五处，在后门里。"
    "他说完这半句就停了，左爪的旧蜷收得更拢。"
    "皇甫承宇翻到夹页最后一行，笔悬着，没有立刻落。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "后门里哪一段。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "门里左手，第三款。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "款位是整面后门里款位，无分段。录作，口述有分段，纸面无。"
    "傅敬堂应了一声，声音很低，尾音落在灯影里。"
    "祝明礼把五处都抄进夹页，折好，贴回账册里侧。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "五处齐了，两处方位出入，两处分段出入，一处相符。"
    "裴砺从院门那边走进堂口两步，又停住，站在门框里。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "院门我看着，外头没人。"
    "他背靠着门框，把帆布背带从右肩换到左肩，勒痕那侧朝外。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "灯别挑太亮，门缝透光。"
    "皇甫承宇把夹页按角对齐，合上，压在卷宗夹最上面。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "记账的，这页明早誊一份给我。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "好，先生，天亮前誊完。"
    "祝明礼数了一遍铅笔，三枝都在，收进袖口，账册贴回胸前。"
    "裴砺仍站在院门，短棍立在身侧，眼睛照着廊口那头。"
    "灯花又结了一朵，没人去剪。"
    "傅敬堂把旧纸折回原样，折痕压在左爪底下。"
    "裴砺站在院门，没有挪步。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "后门那处，明早我先走一趟。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "去时留一步，款位要两个见证分开看。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "知道了。"
    "他往门缝外听了一阵，廊口没有动静。"
    "祝明礼把柜面的三张纸收拢，纸角对纸角，摞成一叠。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "夹页这一页我记好了，位置记号画在边角。"
    "账册边角上多了一个小方框，框里点了一笔。"
    "皇甫承宇的硬笔收进夹层，吹了吹笔尖剩下的墨。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "后两处的录文，落字之前我不改口径。"
    "傅敬堂在灯影里坐下来，铜烟杆横在膝上，不点火。"
    "烟杆斜着，偏向左边，和三十年前一样。"
    "裴砺把门闩拨了半寸，留了道缝，自己退回门框里站定。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "轮值我守上半夜。"
    "祝明礼应了一声，把账册塞进贴胸的位置，手压了一下才松开。"
    "柜面上只剩油灯、印泥盒，和那摞对齐了角的纸。"
    "灯芯的花又大了一圈，终于有人伸手，把它剪了。"
    "火苗直起来，五处条目在纸上排成一列，边角那个小方框压着最末一行。"
    "后半夜换值的时候，油灯只剩浅浅一层。"
    "皮筒取出放在柜面上，晏文昭没有打开。"
    "傅敬堂的铜烟杆还横在膝上，烟锅朝左。"
    "皇甫承宇把卷宗夹翻开到最后一页，摘了手套。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "晏领队，方位的口径要定下来。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "五处条目之后，还要一段走法。"
    "晏文昭看了一眼灯芯，又看皮筒筒口的系绳。"
    "他把系绳解开，抽出那卷纸，翻到背面，先看纸角的折痕。"
    "傅敬堂抬起头，左爪攥着膝上的衣料。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "晏领队，那段路，我走过。"
    "灯花跳了一下，纸背的墨线在光里发灰。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "老爷定的走法，绕开北墙，从过道口折出去。"
    "傅敬堂的手指停在烟杆上，没有接话。"
    "三十年前他是从北墙根走的，墙缝里那块松砖他摸过。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "北墙根，那条缝……"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "绕开北墙。"
    "傅敬堂应了一声，尾音落在半截上，烟杆往左挪了半寸。"
    "晏文昭把纸卷回去，系绳打了个结，推到皇甫承宇面前。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "绕开北墙，自过道口折出。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "我照这个口径落字，后录以此为准。"
    "皇甫承宇蘸墨，一行一行写，写完一段吹一次。"
    "晏文昭站在原地没有动，等墨干。"
    "裴砺从门框那边走过来，背带在肩上压出一道印。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "写进文书了？"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "写进文书了。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "那就按这个走。"
    "祝明礼从铺上坐起来，本子贴在胸口，先翻开账册边角的记号。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "过道口要多半日的脚力，粮要重算。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "照重算。"
    "祝明礼低头记了一行，铅笔在纸角又画了个小方框。"
    "晏文昭把皮筒收回内袋，贴着第七页的位置按了一下。"
    "傅敬堂站起身，走到墙边，摸了摸砖缝，摸完退回来坐下。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "老爷吩咐过的，我就记这个。"
    "他没有再往下说，铜烟杆横回膝上，烟锅朝左。"
    "骆鸣推门进来，带进一股夜里的凉气，鼻尖动了动。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "外围无活口，风向转了，偏北。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "我记在本子上。"
    "他掏出辨味小本就着灯写了一行，耳朵贴回领口。"
    "皇甫承宇把写好的纸按角对齐，压进卷宗夹的最后一层。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "落了字的口径，之后不回头改。"
    "晏文昭点头，视线落在卷宗夹的皮面上，没有拿开。"
    "灯芯又结了个小花，裴砺伸手剪了。"
    "柜面上，五处条目和那行新口径排在一起，纸角的方框压着最末。"
    "傅敬堂低头看着那页纸，看了很久，把铜烟杆从膝上拿起来又放下。"
    "北墙根三个字没有出现在纸上，也不会再出现在纸上。"
    "晏文昭转身往铺位走，经过傅敬堂身边时停了半步。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "傅老，歇吧。"
    "傅敬堂应了声，左爪在衣料上按了按，闭上了眼。"
    "裴砺回到门框里，把那道门缝留成原来的半寸。"
    "灯油见了底，火苗矮下去，屋里只剩呼吸的动静。"
    "天没亮透，门厅外院的铜铃先响了一声，风钩磕在檐沿上。"
    "晏文昭睁眼，先摸内袋，皮筒的皮面贴着指腹，位置没变。"
    "他坐起来，把皮筒取出来，横在膝上，看了一眼两端的扎绳，又放回去。"
    "对面铺上，裴砺已经坐起，正把旧绑腿一圈一圈解开。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "茶盏剩两盏。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "案上续。"
    "裴砺应了一声，把绑腿卷成卷，塞进包底。"
    "祝明礼蹲在桌腿边，本子贴在胸前，铅笔夹在指缝里。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "昨夜核对过，文书夹八份都在，钱数我念一遍。"
    "他数到一半停下，用袖口擦了擦指尖，重新从第一串数起。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "数目对上，和草约上的三笔能抵。"
    "金诚坐在门槛上，账串从腕上褪下来，一粒一粒捻过。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "捻到第三笔，划销线我昨晚用指甲压过，压透了。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "我看见了，压痕直。"
    "金诚把钱袋贴身收好，起身时拍了拍膝上的尘屑。"
    "骆鸣站在后门的高台阶上，鼻尖朝北动了两下。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "北风，三十步内没人走动。"
    "他把辨味小本掏出来，记了一行风向，又把皮哨在掌心掂了掂。"
    "皇甫承宇在桌角摊开卷宗夹，四页纸的角对着角，压着镇纸。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "今日走完北段，夜里须有一处可落笔录的地方。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "到了再定。"
    "皇甫承宇吹了吹墨迹未干的一行小字，合上夹页。"
    "白金明把药箱架在桌上，膝头压住箱盖，点数药瓶。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "大瓶三，中瓶五，纱布两卷，抗感染的一份昨夜用过，还剩一格。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "省着用。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "我记账上，用到见底我再报。"
    "他把药瓶按大小排回去，箱扣扣上，掌根压了压才松手。"
    "傅敬堂在后墙根，左爪贴着砖缝，从下往上摸了一段，停在第三块砖上。"
    "他收回爪子，从旧皮囊里摸出那片文书残片，对着窗纸的微光看了看。"
    "残片边角缺了一小块，他攥进左爪，塞回皮囊最里层。"
    "晏文昭把半块干粮掰成两半，一半递给傅敬堂。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "傅老，吃了走。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "晏领队先吃。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "都吃。"
    "傅敬堂接过来，掰下一小块放进嘴里，剩下的用手帕包好。"
    "裴砺把两个包捆上背带，先替傅敬堂那份上了肩，才背自己的。"
    "背带勒过左肩的旧痕，他换到右肩，勒了两道。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "队列照旧，我殿后前一位。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "我在前，先探三十步。"
    "骆鸣两声皮哨，短，齐。"
    "祝明礼把文书夹贴回胸前，铅笔三枝按长短插进夹层。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "出门前我再报一次今日趟次，北段到门洞十九里，门洞之后看图。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "走了。"
    "晏文昭最后看了一眼铺位，被褥叠回去，压平了角。"
    "裴砺把后门那道缝推开，先探半个身子，再让开。"
    "晏文昭压在队尾跨出门槛，内袋那处用手按了一下。"
    "门在身后合上，门厅院里的铜铃又响了一声。"
    "外间空了多年，门框歪着，廊下的旧纸堆齐膝。"
    "晏文昭站在厅心，先看一圈案。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "傅老，这份旧案，你认哪一款。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "北条，晏领队。三十年前那款没改。"
    "北条下半截盖过印，印皮剥了大半，露出纸缝。"
    "傅敬堂走近，左爪先落在纸缝上，顺着缝一路摸过去。"
    "裴砺把包卸下，靠墙放好，人站到风口那一侧。"
    "骆鸣上了半截矮柜，鼻尖朝风动了两下。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "西面三十步无人。北面有灯影，远。"
    "祝明礼把本子从怀里掏出来，凑到案前最近处。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "这里有条款，不止一处。"
    "纸缝底下是写出的字，一笔一划都浅，深浅不匀。"
    "晏文昭蹲下身，短杖横搁膝上，指尖拂过纸屑。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "数一数。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "七处条款。其中一处被灰盖死，抠不动。"
    "傅敬堂的左爪停在第三处条款上，停了很久。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "这份案，当年立的是款。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "谁立的。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "经手的人。落到这里的，留个款。"
    "晏文昭起身，退开半步，让出整面案。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "明礼，辨得出的，逐处报。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "第一处，两个字，姓磨平了，名里有个水旁。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "第二处，单字，认得出，是个成字。"
    "金诚从队尾走到案前，账串在腕上停住。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "成字。不是我的姓，别多想。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "第三处，三个字，中间一字缺角。第四处只剩一个姓，笔画宽，像凿了又补。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "第五处最浅，指腹才摸得出，是两个字。第六处刻得深，一个名字，齐齐整整。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "第七处呢。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "灰皮底下，抠不开。位置在案角，最末那款。"
    "皇甫承宇翻开卷宗夹，摘了手套，先看夹页。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "条款当有对照。傅老，你当年见过这份案。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "见过。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "案上几款，你记得几款。"
    "傅敬堂左爪蜷了蜷，铜烟杆在腰上晃了一下。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "当年立款的人，有个没落笔。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "哪一位。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "这人卡在外款。"
    "厅里静了一息，风把北条的纸屑吹下来一层。"
    $ vn3_focus("peili", "surprised")  # asset-inject:focus
    peili "傅老，没落笔，款怎么会在案上。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "先签的立的，替他留的。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "替他留款，按文书看，也该列在此处。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "案上的位次，和签的次序，对不上。"
    "晏文昭把短杖换到左手，走到案角最末那款前。"
    "他用短杖头点了点纸皮，纸皮没掉，裂纹细细一道。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "七处，辨出六处。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "卡在外款的那位，案上有位次。"
    "裴砺伸手按住要递回去的那份纸，没有签；两份文件的条款，互为条件。"
    "皇甫承宇的笔尖停在纸上，抬头看傅敬堂。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "位次与款不符。这一条，我先记口径。"
    "傅敬堂低头应了一声，左爪又摸回第三处条款。"
    if wire_auto:
        jump vn9_ch14_a
    else:
        menu:
            "皇甫承宇记下口述与款位出入":
                jump vn9_ch14_b
            "暂不拆穿，留待后续物证对质":
                jump vn9_ch14_c
    jump vn9_ch15

label vn9_ch14_a:
    "祝明礼逐处把条款抄进夹页，墙名、款位一条不落。"
    "他左手执笔，右手悬着压纸，抄完一行吹一遍墨。"
    "皇甫承宇在旁对口述与款位，出入之处另记一栏。"
    "骆鸣贴着门框守着，耳朵留意廊道上下的动静。"
    "名目先落纸，当堂对质时才有据可翻。"
    jump vn9_ch15

label vn9_ch14_b:
    $ flag_口述记档 = True
    "皇甫承宇不抄条款，只把口述与款位的出入逐条记进自己的记档。"
    "他笔尖压得慢，哪句是堂上所说、哪条是案卷所录，分栏另写。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "口述归口述，款位归款位，两处对不上的，我另存一栏。"
    "祝明礼在旁把笔让出半寸，由着这一栏另记，没并到夹页里。"
    "名目先存档，等对上物证，再翻这一栏的出入。"
    jump vn9_ch15

label vn9_ch14_c:
    $ flag_留待对质 = True
    "口径先按下不拆穿，三物留到当堂，凭物证对质，不抢先口争。"
    "晏文昭把话头压住，没在堂上当场点破。"
    "金诚拨账串的手一顿，眼神在众人脸上扫了一圈。"
    "裴砺守在门侧，短棍压在身侧，等后头物证说话。"
    "口径暂且按下，等物证齐了再翻出来。"
    jump vn9_ch15

# ---------- Ch15 ----------
label vn9_ch15:
    $ vn3_bgm("emotional")
    scene bg vn9_shu_fang_wai_jian  # asset-inject:bg
    # CG: CG16（相符 · 照挂）
    "书房的门推开，门轴上积的灰落下来一线，落在门槛内侧。"
    "窗缝透进一道灰白的光，光里浮着陈年的纸味。"
    if flag_留待对质:
        "口径先按住，进书房后谁也没先开口提那桩对质。"
    else:
        "条款名目已抄进夹页，各人进书房时都随身带着记下的一份。"
    if flag_口述记档:
        "皇甫承宇那栏口述与款位出入另存着，进书房后他先把记档压在卷宗夹底。"
    "书案靠墙摆着，案上摞着旧相册，封皮磨得起毛，边角压着一方旧砚。"
    "晏文昭在案前站定，先看一圈书架，再低头，把最上面那册相册抽出来。"
    $ vn3_focus("yanwenzhao", "angry")  # asset-inject:focus
    yanwenzhao "都别动案上的东西。先看。"
    "骆鸣贴着书架走了半圈，鼻尖朝砖缝动了动，又凑近案沿。"
    $ vn3_focus("luoming", "angry")  # asset-inject:focus
    luoming "屋里只有旧纸味，潮味压在最底下。"
    $ vn3_focus("luoming", "sad")  # asset-inject:focus
    luoming "近三日没人进来过，灰层没新擦痕。"
    "他翻开辨味小本，在夹页上记了一行方位，收好。"
    "祝明礼把账册贴在胸前，先在案侧清出一块空地，把铅笔从袖口取下来。"
    $ vn3_focus("zhumingli", "angry")  # asset-inject:focus
    zhumingli "各位，相册里的物件，我先照原样记位置，不挪动次序。"
    "白金明把药箱放在案角干燥的地方，膝压住箱盖，先点数。"
    $ vn3_focus("baijingming", "angry")  # asset-inject:focus
    baijingming "纱布四卷，夹板一副，药瓶按大小排过，箱里数没动。"
    "他抬眼扫了一遍众人气色，目光在晏文昭右肩上停了一息，没开口。"
    "皇甫承宇解下卷宗夹，翻开夹页，纸角对齐，摘了手套搁在案边。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "按文书看，相册属遗物取证，前后次序、撕口、缺角，都要留照录。"
    "金诚靠在门框上，账串绕在腕上，用指甲拨了一粒。"
    $ vn3_focus("jincheng", "angry")  # asset-inject:focus
    jincheng "一本旧册子，看就看吧，别耽搁后头的正账。"
    "这句没人接。"
    "晏文昭把相册平推到案心，短杖横在膝前，一页一页翻。"
    "相纸发黄，有的相角已经脱胶，翘起来一线。"
    "翻到中段，他的手停住了。"
    "那一页缺了一角，茬口整齐，不是自然磨掉的边。"
    "骆鸣凑到案前，指腹悬在撕口上方，没落下去。"
    call vn9_cg_mount_cg16  # CG 挂载: cg16
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "这道撕口，不是后人撕的。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "茬口齐，纸纤维起得短，是照着折痕一刀切过去的。"
    "晏文昭抬眼看他。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "和哪一处对得上。"
    "骆鸣没马上答，回身从怀里取出辨味小本，又走到门边，把昨夜记下的条目翻出来。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "阁楼那本管事日记，缺页的撕口，是同一种撕法。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "都是齐茬，起短毛，不撕毛边。"
    "皇甫承宇上前一步，把相册往光里挪了半寸，摘了手套的右手悬在撕口上方。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "两处撕口同源，记成一条物证链。"
    $ vn3_focus("huangfuchengyu", "angry")  # asset-inject:focus
    huangfuchengyu "日记缺页记的是三十年前托付经过，相册这页缺角，缺的多半是同一件事。"
    "祝明礼铅笔落进账册边角，先画了个位置记号。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "撕口一处，相册此页；日记缺页一处，阁楼手账。两处同源，我并录入册。"
    "傅敬堂一直站在书架阴影里，左爪蜷着，爪背贴着旧皮囊的带子。"
    "听见撕口两个字，他才慢慢走到案边，低头看那页相纸。"
    $ vn3_focus("fujingtang", "angry")  # asset-inject:focus
    fujingtang "这一页，我认得。"
    "他停了半句，铜烟杆在腰上晃了一下，没取下来。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "认得什么。"
    $ vn3_focus("fujingtang", "sad")  # asset-inject:focus
    fujingtang "相上两个人。"
    "他左爪抬起，在相纸上方虚点了一下，没有碰到纸面。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "一位是老爷晏敬，一位是前代管事，周老。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "三十年前，老爷封宅之前，在这屋里留下的合影。"
    "祝明礼笔尖顿了一下，抬头看了傅敬堂一眼。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "周老……是老爷什么人。"
    "傅敬堂的左爪在皮囊口上按了按。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "不是一族骨肉。是老爷托底的旧部。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "后来收进门里的那个晚辈，是老爷与周老一道托付着长大的，成年之后才进的队。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "旧事一句两句说不清，我只认方位，不评价人。"
    "皇甫承宇把这句逐字听进去，硬笔在夹页上落了一行。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "此段录作：合影二人，旧主晏敬、前代管事周氏；托付关系为旧部收养，成年口径。"
    "他吹干墨，纸角对齐。"
    "晏文昭把相纸翻过来，看相纸背面。"
    "背面上有一行小字，墨色比正面旧，笔画收笔处往上挑，和卷宗夹层里那张旧纸条一个走法。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "这笔迹，与第七页压痕旁的挑尖相近。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "深浅不一，像是先后两回落笔。"
    "骆鸣的鼻尖又凑近半寸，耳朵朝窗缝偏了偏。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "相纸边有一股淡胶味，不是新糊的，是早年相角脱胶之后重新压过。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "压的人手法细，边角没留指印。"
    "裴砺一直守在书房门口，这会儿把短棍从腰后抽出半截，又推回去。"
    $ vn3_focus("peili", "angry")  # asset-inject:focus
    peili "外头廊下没人过。我看着门，你们里头仔细看。"
    "金诚拨账串的手停了，视线落在那张合影上，停了一息，又移开。"
    $ vn3_focus("jincheng", "sad")  # asset-inject:focus
    jincheng "旧相一张，能当什么凭据。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "凭据不在相本身，在撕口和背字。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "行，先生说算就算。"
    "他笑了一下，把账串往腕上又绕紧一圈。"
    "白金明蹲在药箱边，把剩下来的药瓶重新数了一遍，瓶底朝里排齐。"
    "起身时他往案前走了两步，在晏文昭侧后半步站定，没说话。"
    "案上争执的话一时起不来，他就站在那个位置，手搭在箱扣上。"
    "晏文昭听见身侧动静，回头看了他一眼。"
    "白金明下颌动了一下，药箱在身边，人也在。"
    "晏文昭转回去，短杖头在地上碰了一下。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "相不动，位记全。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "相册一册，相纸若干，缺角一页，背字一行，位置都记了。"
    "他把账册边角那个小方框描深一道，合上贴回胸前。"
    "傅敬堂在案边又站了片刻，目光落在合影里前代管事的位置上。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "周老走得早，老爷封宅那几年，管事的事，多半是他先顶下来的。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "那位晚辈的来历，老爷没让我多嘴。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "现在问到了，照实说。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "说是收养托付，不如说是两个人看着长大的。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "成年之后入队，位次三，就是骆鸣。"
    "骆鸣在门边听见自己的位次，耳朵动了一下，没有接话。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "我只查到这一步。缘由在旧主与周老身上，不在别处。"
    "皇甫承宇提笔，在见证卷旁另起一行，把这段身世录成年口径。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "无血统名分记法，入卷只录收养托付一节。"
    "晏文昭把相册合上，封皮对齐案沿，没让人把册子带走。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "册子留在书房，原位。取证的条目落卷，原件不动。"
    "金诚在门口听完最后一段，拨了一颗珠子。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "旧账旧人，翻到这一页，后头还有多少。"
    $ vn3_focus("peili", "sad")  # asset-inject:focus
    peili "翻到清楚为止。"
    "白金明把药箱扣好，掌根压了压箱盖。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "先说各人身上的伤：裴砺肩带勒痕，骆鸣指裂，明礼右手僵，傅老左爪旧蜷。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "今日在屋里坐着取证，不耗体力，药暂不动。"
    "祝明礼应了一声，把铅笔三枝按长短插进袖口。"
    $ vn3_focus("zhumingli", "serious")  # asset-inject:focus
    zhumingli "书房这一段，笔录与账册都齐了，随时可移到正厅对下一页。"
    "祝明礼把案侧空地又清出半尺，从怀里取出账册，翻到新的一页。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "书架搁架上的旧纸物，我逐件记名目与位置，认不出的先画框存疑。"
    "他先从案上那摞簿册记起，指甲顺着书脊一道一道划过去。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "簿册四本，封皮裂的两本，无字签的一本。"
    "白金明走到搁架前，把上层一只只旧陶罐捧下来，排在案角。"
    "第一罐揭盖，里面结着深褐色硬块，他捻了一点凑到鼻前。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "失效，结块。"
    "第二罐盖缝里长出白毛，他没开，直接挪到弃物一边。"
    "第三罐里是干叶片，他指尖搓开，闻了闻，又放回去。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "叶子陈了，气味还正，单独摆回搁架下层。"
    "第四罐、第五罐，罐底只剩粉灰，他敲了敲罐身，也归到弃物堆。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "明礼，旧药罐废五，留一。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "记下了。"
    "铅笔在纸面上走了一行，他吹掉纸屑。"
    "金诚从门框上直起身，踱到案边看了一眼弃罐。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "废罐子不值钱，占地方的话，搬去廊下搁着就是。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "物件不动，要挪也等取证录完。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "行行，听护卫的。"
    "他拨了下账串，退回门边。"
    "傅敬堂在搁架深处翻出一只旧木匣，双手捧出来放在膝前。"
    "匣盖推开，里面三样东西：一枚磨平的铜钱，一截火镰，一块叠方的旧布帕。"
    "他把布帕展开，帕角绣着一个字，线色褪成了灰。"
    "他的手停在帕角上方，没有碰到那个字。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "针脚……"
    "后半句没说出来，他把布帕照原样叠回，四角对齐。"
    "晏文昭站在两步外，没有靠近。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "东西原地放着，账上记名目，不取走。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "好。"
    "傅敬堂应了一声，把木匣推回搁架深处。"
    "天色压暗下来，皇甫承宇把卷宗夹在案心摊开，四个纸角对齐。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "今日书房取证一段，夜里要先把见证口径过一遍。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "落笔录的位次、在场人名、物件名目，缺一不成立。"
    "祝明礼把路条夹从账册夹层抽出来，指尖先在衣角擦了擦，再翻开点数。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "路条夹在我贴身收着，纸页齐的，睡前我再点一遍数。"
    "晏文昭在案首坐下，短杖横在膝上，先听众人把账目报完。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "今夜轮值照旧，屋里不留空门。"
    "裴砺把短棍立在门边，脊背挡在门缝那侧。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "门我看头一班，后半夜换骆鸣。"
    "骆鸣应了一声，把皮哨从领口取出来掂了掂，又叼回嘴边。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "廊下有风，我贴着窗听，有活物先报方位。"
    "白金明挨着药箱坐下，把药瓶按大小重新排过一遍，箱盖虚掩留一条缝。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "抗感染的药还剩一份，今夜谁都别硬扛，有不对劲先喊我。"
    "祝明礼翻到账册边角，铅笔停着没落。"
    $ vn3_focus("zhumingli", "serious")  # asset-inject:focus
    zhumingli "明日对副本，笔录要补一段今日书房的条目，我先把空格留出来。"
    "金诚靠墙根坐下，账串从腕上褪到膝头，拨了两颗。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "屋里翻旧物，不花脚钱，笔墨纸砚走公账，别另立名目。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "纸笔损耗入公账，不占个人酬份。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "那就这么记。"
    "傅敬堂坐在案侧角落，铜烟杆横在膝上，不点火，左爪搭在旧皮囊口。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "老爷当年在这书房，也是这样一盏灯，一摞册子。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "那一夜还在这儿做过什么。"
    "傅敬堂停了半句，杆身在掌中转了半圈。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "后半句，等对着缺页再说。"
    "晏文昭没追问，把内袋里的皮筒隔着衣料按了一下。"
    "约莫入夜，骆鸣一直贴在窗侧，耳朵朝窗缝外转了两息。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "对街有人站过，旧味，不到半日。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "几人。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "一个，脚步轻，在窗影外停了一阵，没进来。"
    "裴砺起身把门闩推上半寸，自己退回门框里站定。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "不追。夜里不出屋。"
    "晏文昭抬眼，目光从窗缝扫到门口。"
    $ vn3_focus("yanwenzhao", "serious")  # asset-inject:focus
    yanwenzhao "记下，明早入笔录。谁在对街，站了多久，照实录。"
    "皇甫承宇摘了手套，硬笔在夹页悬了一悬。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "窥伺一节不入当场证词，只作旁注，留到对质时并录。"
    "白金明把药箱往案角又推近一寸，手搭在箱扣上。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "灯压低些，门缝不透光。"
    "屋里的火捻子压矮，光只照着案心一圈。"
    "傅敬堂望着窗缝，声音放得很低。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "三十年前封宅那几日，对街也有人这么站过。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "站的人换了一拨又一拨，老爷没出门。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "我们也不出门。"
    "金诚在墙根把钱袋口收紧两道，贴身塞回怀里，没接话。"
    "祝明礼借着案上那点光，把铅笔三枝并排插进袖口，账册贴回胸前。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "条目我都留了空格，等先生补正文。"
    "骆鸣换回蹲姿，皮哨含在嘴边，没吹。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "风转北，廊下静。"
    "他在小本上记了一行风向，本子塞回领口。"
    "天光未透，屋里先有了动静。"
    "白金明先起身，把药箱搁到案上，掀盖点数。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "纱布四卷，夹板一副，药瓶五只，按大小排过，箱里数没动。"
    "他逐只摸过瓶身，塞子都压紧，才合上箱盖，膝压住盖沿。"
    "祝明礼坐起来，先把账册摊在膝上，左手把昨夜的条目誊到新页。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "书房物件名目齐了：簿册四，陶罐五，木匣一，旧布帕一。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "旧药罐废五留一，弃物原位封存。"
    "裴砺把门缝推开一线，往外看了一圈，回身点头。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "廊下没人，对街那味散了。"
    "金诚坐起先数钱袋绳结，数完把账串在腕上绕了两圈。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "结是两道，晨起还是两道，夜里没人碰过。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "守夜的就我和骆鸣，没离门。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "我记一笔，不为难谁。"
    "皇甫承宇把卷宗夹翻开到夹页，摘了手套。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "今日移到正厅，把两份副本并排对光，前夜书房条目随卷带上。"
    "傅敬堂醒得最早，左爪攥着那片文书残片，右爪把铜烟杆擦了一遍。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "先生，别急着录我那后半句。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "先录时点，后录内容，不冲突。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "后半句，得对着副本说。"
    "晏文昭坐直，先摸内袋，皮筒贴着指腹，位置没变。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "收拾完，移正厅。"
    "祝明礼应了一声，把账册边角的位置记号描深一道。"
    "移案之前，白金明把药箱重新打开，挨个看过一遍队里的旧伤。"
    "他先走到裴砺肩前，指腹隔着衣裳按了按背带勒过的地方。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "勒痕深了，左右肩都换过，皮下发硬。今日不许再背包，包搁我箱边。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "嗯。"
    "裴砺把肩上的帆布包解下来，搁在药箱另一侧，没多话。"
    "白金明转向骆鸣，骆鸣把两根指头探过来，指尖裂口结了薄皮。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "裂口收口了，睡前抹一层油膏，抹完合上手心焐着。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "好。"
    "祝明礼坐在案边，右手搁在膝上，指头不太动。白金明托起那只手，翻过来对着窗光看了看。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "僵到第几根了。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "三根，笔换左手了。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "写字慢些，别攥死，睡前热水泡一回。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "是，白医生。"
    "傅敬堂在搁架边码旧书，左爪抬起来时又停在半空。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "傅老，左爪给我看看。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "老毛病，不碍。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "伸出来。"
    "傅敬堂把手伸过去，旧蜷的指头僵着，皮下发凉。白金明按了几处，从箱里取一小瓶，倒两粒在他掌心。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "睡前咽了，夜里疼就喊我。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "哎，劳您。"
    "金诚靠在背风的墙角，账串还挂在腕上。白金明没过去，隔案看了看他走路的姿势。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "金爷，脚踝昨日崴的那边，今夜垫高歇着，别盘腿坐。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "垫了。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "垫了就行。"
    "金诚把腿换了个放法，账串往里收了半圈。"
    "伤患看过，晏文昭把相册重新推到案心，翻到合影那一页，又看了一遍撕口。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "这张相上，除了两位，还照进过旁人没有。"
    "傅敬堂凑近半步，左爪在相纸边虚虚比了一下。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "照的时候，屋里就他们两个。门外站的是我，没入镜。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "相角脱胶那一处，我记得是早年回南潮气顶起来的，不是近人动的。"
    "皇甫承宇把这两句也录进夹页，吹干墨，纸角对齐。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "旧仆口述与相纸现状并录，互不作证，只存照。"
    "骆鸣绕到书架另一侧，鼻尖贴着墙根走了一趟，回来时在小本上添了一笔。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "墙根无味，书架后头有旧绳痕一道，砖缝里留着朽头。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "不是新勒的，年头长。"
    "祝明礼把这条方位也誊进账册边角，笔尖压得很重。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "书房取证到此，物件、撕口、背字、绳痕，四样都入了册。"
    "书房案侧封缄里取出一枚旧钥，白金明收入药箱侧袋；祝明礼在账册边角记上一笔，封藏点不落实数。"
    "金诚听完，拨了一颗珠子，这才开口。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "翻到这些，离那第七页还差多远。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "差多少，查到才算。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "我是怕耽搁。宅里东西翻得越细，外头买家那边压价压得越紧。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "买家不出场，只走书信号牌。金爷这话，笔录里不录情绪，只录名目。"
    "金诚抬了下眼，把话咽回去，账串在腕上转了半圈。"
    "药箱扣好，白金明站回晏文昭侧后半步的位置。"
    "案上一时没人说话，只有窗缝透进来的光在相册封皮上挪了一线。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "箱里数没动，各人的伤我都记在箱单上。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "好。移正厅，对副本。"
    "裴砺先拉开门，让众人依次出去；骆鸣最后一个离屋，回身把窗缝又听了一遍。"
    "祝明礼把账册一页页理平，铅笔别回袖口，又核对了一遍随身物件。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "账册一，路条夹一，笔三枝，都在。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "钱袋一，账串一，齐。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "药箱一，夹板一，纱布四卷。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "旧皮囊，烟杆，齐。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "哨一，小本一，绳一卷。"
    "皇甫承宇把卷宗夹抱到臂弯，摘了手套折好塞进腰侧，指头捏住夹口。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "见证卷一，夹页按角对齐，纸页未受潮。"
    "裴砺在门边听完报数，回身点了一遍人头，八个，一个不少。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "人齐，物件齐，能走。"
    "晏文昭最后把内袋里的皮筒取出来，隔着布面摸了摸纸角折痕，又放回去，掌根把袋口压平。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "今日书房这一段，落卷封存。明日对副本，谁都别先开口认字。"
    "傅敬堂走到门口，停了一步，回头看了一眼书架深处那只木匣。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "名字还在册子上，我先走。"
    "他左爪在门框砖缝上摸了一下，跨出门去。"
    "白金明收药箱时，晏文昭落在最后，两人在门口错了半步。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "夜里肩别再压着。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "你也是。药箱在案边，半夜要用自己拿，拿完报我一声。"
    "两句都落在事务上，说完各自让开。白金明跟上前面的队伍，晏文昭压在队尾。"
    "祝明礼把账册贴回胸前，边角小记号朝里，贴着心口。"
    $ vn3_focus("zhumingli", "serious")  # asset-inject:focus
    zhumingli "书房段笔录成稿，移正厅候对副本。"
    "廊下的潮气盖住脚步，门扇在身后合上一线。"
    "裴砺把门口浮土踩实，回身把书房内的陈设又扫了一遍。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "书架、案、匣，都在原位，没人顺走东西。"
    "骆鸣最后从窗侧退回屋心，鼻尖还朝着窗缝。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "对街那股人味散干净了，剩下的是旧纸和潮土。"
    "祝明礼在账册末行添了一句方位，铅笔压了压纸角。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "书房窗向正南，夹道在西，书架贴东墙，位置都标了记号。"
    "傅敬堂在廊下站定，听见屋里报方位，左爪顺着腰上的皮囊带子抹了一遍。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "这屋我三十年没进过。今日进来，还是老爷立宅那年的摆法。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "摆法没动，动过的只是册子上的字。"
    "皇甫承宇把见证卷的皮扣系上，尾尖压住包带。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "书房取证一段闭环：物证四样，口述两段，在场八人共见。"
    "白金明背起药箱，箱角朝里，背带勒过旧痕，他把带子往上提了提。"
    $ vn3_focus("baijingming", "serious")  # asset-inject:focus
    baijingming "药箱上肩，谁身上有不舒服，出书房就报，别攒到对质场上。"
    "金诚最后一个出门，回手把门框上的灰掸了一下，账串碰在木沿上响了一声。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "走吧走吧，别在旧屋里耗着。"
    "众人沿明廊往正厅去，脚步声一前一后压在砖面上。"
    if wire_auto:
        jump vn9_ch15_a
    jump vn9_ch16

label vn9_ch15_a:
    jump vn9_ch16

label vn9_ch15_b:
    jump vn9_ch16

label vn9_ch15_c:
    jump vn9_ch16

# ---------- Ch16 ----------
label vn9_ch16:
    $ vn3_bgm("suspense")
    scene bg vn9_zhang_ting  # asset-inject:bg
    # CG: CG17（相符 · 照挂）
    "正厅长案擦出一块干净地方，两份卷宗副本并排铺开，骑缝对齐。"
    "案头一盏旧烛，烛芯剪过，光稳稳落在纸面上。"
    "皇甫承宇摘了手套，把两份副本骑缝逐一理顺，翻过折痕。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "按文书看，副本核验分两步：先对字句深浅，再对第七页来路。"
    "金诚从案侧绕过来，账串在腕上停住，俯身把其中一份副本举到烛前。"
    call vn9_cg_mount_cg17  # CG 挂载: cg17
    $ vn3_focus("jincheng", "angry")  # asset-inject:focus
    jincheng "举起来对光，纸纹遮不住笔画。"
    "他手腕转过半圈，让烛光从纸背透过来，另一手的指头顺着字句一行行挪。"
    "晏文昭坐在案首，短杖横在膝上，先听两边报，不开口。"
    "骆鸣靠在厅柱边，鼻尖朝案上纸页动了动，耳朵扫过厅门方向。"
    $ vn3_focus("luoming", "angry")  # asset-inject:focus
    luoming "纸上是旧墨味，没有新添的胶味。"
    "祝明礼把账册摊在案边，铅笔夹在左手指缝里，先腾出右手垫着纸角。"
    $ vn3_focus("zhumingli", "angry")  # asset-inject:focus
    zhumingli "各位，两份副本的名目、份数，我先照原样记一遍。"
    "皇甫承宇把两份副本一前一后推到光里，一页一页并着翻。"
    $ vn3_focus("huangfuchengyu", "angry")  # asset-inject:focus
    huangfuchengyu "第一页，字句合。第二页，骑缝对得上。"
    "他翻得慢，每过一页，就把两份纸边比一下深浅。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "第三页，墨色一致。第四页，押注位置相同。"
    "金诚仍举着副本对光，指节在纸面上敲了一下。"
    $ vn3_focus("jincheng", "sad")  # asset-inject:focus
    jincheng "前头这几页，没什么问题。"
    "翻到第七页，皇甫承宇的手停住了。"
    "这一页的字迹比前六页浅一档，笔画边沿发虚，收笔处的挑尖描得刻意。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "这一页，深浅不对。"
    "晏文昭身子往前倾了半寸。"
    $ vn3_focus("yanwenzhao", "angry")  # asset-inject:focus
    yanwenzhao "怎么个不对法。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "前六页是一笔落到底，这一页是照着底本描摹的。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "摹字的人手稳，但笔锋压不住，横竖交接处有回描的痕。"
    "金诚举纸的手没落，话头在齿间绕了一圈才递出来。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "描摹怎么了，旧本传抄，摹一份留底，也是常事。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "常事不常事，看摹的是哪一页。"
    "骆鸣从柱边直起身，凑近案沿。"
    $ vn3_focus("luoming", "sad")  # asset-inject:focus
    luoming "纸味一样，墨味一样，就是这笔浮在纸上，没吃进去。"
    "祝明礼笔尖在账册上悬着，先没落下。"
    $ vn3_focus("zhumingli", "sad")  # asset-inject:focus
    zhumingli "第七页副本，记深浅不一、有回描痕，对吗。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "照实录。"
    "晏文昭把两份副本并到一处，短杖头点了点第七页。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "真副本，在谁手上。"
    "金诚把副本放回案上，账串撸上撸下拨了两颗。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "我手上这份，是柜坊留的底。真要说原件，经手的不止我一个。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "经手的还有谁。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "买家那边走书信，中人那边走号牌，我只过账串。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "副本第七页既系描摹，真副本的去向须单列一条，不与账串混录。"
    "傅敬堂一直坐在厅侧旧椅上，铜烟杆横在膝上，这时抬了抬眼。"
    $ vn3_focus("fujingtang", "angry")  # asset-inject:focus
    fujingtang "老爷当年留副本，一式两份，一份入柜，一份随封宅文书走。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "随文书走的那份，不在宅里。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "不在宅里，去了哪里。"
    "傅敬堂停了半句，左爪在皮囊口上按了按。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "这条，我记得不真，得对着真页再说。"
    "白金明把药箱放在案角，开箱先点数，纱布卷、药瓶按大小排过一遍。"
    "他抬眼看了看案上几人的神色，没插话，只把箱扣压好。"
    "裴砺守在厅门内侧，短棍立在身侧，脊背挡住门缝那面。"
    $ vn3_focus("peili", "angry")  # asset-inject:focus
    peili "外头廊下没人过，你们里头对仔细。"
    "祝明礼把两份副本的条目逐条誊进账册，右手捏不住笔，全程用左手。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "前六页字句相合，骑缝相符；第七页深浅不一，摹描回描一处。"
    "他写完一行，吹掉纸屑，把账册边角的位置记号描深一道。"
    "皇甫承宇翻开见证卷，硬笔蘸墨，先录格式，再录在场。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "副本核验须两人以上在场，笔录落时辰、落人名、落物件名目。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "在场：晏文昭、皇甫承宇、金诚、祝明礼，余者在厅内共见。"
    "他吹干墨，把纸角对齐，压进夹页。"
    "金诚在旁听着，指头在账串上停了一停。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "摹一份底，又不是抽换真页，诸位别把账算到我头上。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "是否抽换，笔录只记所见，结论留到对质。"
    "白金明从药箱边起身，往晏文昭侧后站了半步。"
    "他没开口，手搭在箱扣上，位置就在领队与金诚之间。"
    "晏文昭察觉到身侧这半步，目光扫过来，白金明下颌动了一下，人在。"
    "晏文昭收回视线，短杖在地上一点。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "副本是摹的，这一条先钉住。真页不在金诚手上，也是一条。"
    "核验暂歇，白金明提着药箱走到众人跟前，挨个看旧伤。"
    "他先看裴砺肩上背带勒过的地方，隔着衣裳按了两下。"
    $ vn3_focus("baijingming", "angry")  # asset-inject:focus
    baijingming "勒痕没消，今日少背包，包搁案边。"
    $ vn3_focus("peili", "sad")  # asset-inject:focus
    peili "记下了。"
    "骆鸣把两根指头递过来，指尖裂口结了薄皮。"
    $ vn3_focus("baijingming", "sad")  # asset-inject:focus
    baijingming "收口了，睡前抹油膏，焐着手心。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "好。"
    "祝明礼右手搁在膝上，指头蜷着。白金明托起翻过来，对着烛光看。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "三根指节僵，笔继续左手，别攥死。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "账我左手记，慢些，不误事。"
    "傅敬堂左爪旧蜷，皮下发凉。白金明按了几处，取小瓶倒两粒在他掌心。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "睡前咽了，夜里疼就喊我。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "哎，劳您。"
    "金诚靠着墙根，脚踝昨日崴过。白金明隔案看了看他的站姿。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "脚踝垫高歇，别盘腿坐。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "垫了。"
    "祝明礼把路条夹从账册里抽出来，就着烛光翻了一遍。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "昨日书房一段的路条，缺一个补签，半程的印没落全。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "格式我来备，落签的位留出来。"
    "裴砺把短棍换到右手，接过路条，手腕压着纸角，一笔一画签了名。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "补签落我名下。"
    "祝明礼对着火光看墨迹，干了才合上夹子，贴回胸前。"
    "日头偏西，厅里的光一寸寸退到墙根。"
    "晏文昭把皮筒从内袋取出，搁在案上，没打开，只看了一眼纸角折痕。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "今夜轮值照旧，门不留空。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "我守上半夜，后半夜换骆鸣。"
    "骆鸣把皮哨从领口取下掂了掂，又叼回嘴边。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "廊下有风，我贴窗听，有动静先报方位。"
    "祝明礼翻开账册新页，铅笔在边角点了个记号。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "明日摊七页对照，凹痕与纸背压痕要并到一处看。"
    "金诚靠墙坐着，钱袋贴身收好，账串搁在膝上拨了两颗。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "对副本归对副本，纸墨损耗走公账，别另立名目。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "纸笔入公账，不占个人酬份。"
    "傅敬堂把铜烟杆在掌中转了半圈，烟锅朝左搁回膝上。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "三十年前对副本，也是在这张长案上。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "那一回对出了什么。"
    "傅敬堂停了半句，左爪垂到身侧。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "那一回对完，老爷就封了宅。"
    "后半句没再往下说。晏文昭没追问，把皮筒收回内袋，掌根压了压衣襟。"
    "白金明把药箱推到案角最近的位置，箱盖虚掩留一条缝。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "药箱在这儿，半夜谁要用，拿完报我一声。"
    "厅里一时安静，烛芯结了个花，没人去剪。"
    "皇甫承宇把副本第七页单独抽出，平贴在案心，先看骑缝，再看纸背。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "骑缝是后补的，压痕比正文浅一线。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "纸况倒与前六页同纸，说明摹写用的是柜坊留存的空页。"
    "金诚垂着眼，账串在指间转了半圈。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "空页谁都能领，领出去写了什么，写字的人不认，我一个过账的怎么知道。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "推得倒干净。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "裴护卫，话不能这么讲。账串上的数我一笔没乱，字不是我描的。"
    "晏文昭听着两人你来我往，指节在短杖头上压了压。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "字是不是你描的，今日本堂不定。摹页这一节，先录进卷里。"
    "骆鸣又凑近半步，鼻尖顺着纸边走了一遍。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "边角有旧指垫的薄印，不止一个人的手碰过这页。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "墨是干的，干了有些日子，不是昨夜才写。"
    "祝明礼把这条也记下，铅笔在小本边角点了两下。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "摹页经手不止一人，墨干日久，照录。"
    "傅敬堂望着案上两页副本，铜烟杆在膝上没动。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "摹页的人，手法细，相角脱胶那种细，是在宅里待过的人才有。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "待过的人，如今还在队里。"
    "傅敬堂没接这句，左爪把皮囊带子攥了攥。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "我只认旧摆法，不认人。"
    "核验的话告一段落，白金明把药箱重新摆到案边，开箱复点。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "纱布四卷，夹板一副，药瓶五只，抗感染的药还剩一份。"
    "他逐只瓶身摸过，塞子压紧，瓶底朝里排齐，才合上箱盖。"
    "祝明礼把今日纸墨损耗先记一笔，铅笔在指缝里转了半圈。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "副本两份，骑缝四道，摹页一页，纸笔损耗另起一行。"
    "皇甫承宇把见证卷按角对齐，硬笔收进夹层。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "今夜落卷：副本前六页相合，第七页摹描，真副本去向待查。"
    "裴砺把门缝又推开一线，朝外听了一阵，回身摇头。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "廊下静，对街那股味没回来。"
    "骆鸣蹲到厅门侧，耳朵贴住门框，皮哨含在嘴边。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "风转东南，三十步内没人走动。"
    "金诚数了两遍钱袋绳结，贴身塞回怀里，账串绕上腕。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "天不早，能歇就歇，明日还有得翻。"
    "晏文昭把案上副本推回卷宗夹，皮筒贴回内袋，按了一下。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "各自安置，轮值排好，屋里灯别灭透。"
    "夜深下来，厅里只剩案头一盏烛。"
    "祝明礼就着烛光把账册再对一遍，左手翻页，右手压在膝上没动。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "书房段与副本段两笔都平了，数目对得上草约。"
    "皇甫承宇半阖着眼，卷宗夹抱在臂弯，尾尖压住包带。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "见证格式已定，明日七页摊案，凹痕一处，压痕一处，并看。"
    "傅敬堂坐在旧椅上，烟锅朝左，望着案心出神。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "老爷封宅那夜，长案上也摆着两份副本，灯也是这样剪过的。"
    $ vn3_focus("fujingtang", "sad")  # asset-inject:focus
    fujingtang "对到第七页，老爷把册子合上，没再翻。"
    $ vn3_focus("yanwenzhao", "sad")  # asset-inject:focus
    yanwenzhao "叹的什么。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "他没说。我站在门外，只听见纸角折了一声。"
    "傅敬堂说到这儿停住，把烟杆换到右爪，烟锅朝下磕了磕。"
    "白金明挨着药箱坐下，手搭在箱盖上，铜扣朝外。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "都歇着，夜里肩别压着，有疼处喊我。"
    "烛芯又结了花，裴砺伸手剪了，火苗直起来一线。"
    "晏文昭坐在案首，闭眼之前，手掌在内袋上按了一下，皮筒还在原处。"
    "厅外风走廊下，一阵过去，又一阵回来。"
    "天光灰白，从厅窗一格格挪进来。"
    "白金明先起身，开箱把药瓶又点了一遍，纱布卷数到第四卷停住。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "纱布四卷，夹板一副，药五只，箱里数没动。"
    "祝明礼坐起，先把账册贴到胸前，左手翻过夜记那一页。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "昨夜条目齐了：副本两份，摹页一页，路条补签一处。"
    "裴砺从门边回身，肩带换到没伤的一侧。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "后半夜廊下无人，对街没回来过人。"
    "金诚起身先数钱袋，结是两道，他点头把袋子贴身收好。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "钱上没短，账串也没乱。"
    "皇甫承宇把见证卷扣上，抬眼看向案心。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "今日七页同案摊开，先对凹痕，再定真页藏处。"
    "傅敬堂把铜烟杆别回腰后，左爪在皮囊口按了按。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "长案够宽，七页铺得开。"
    "晏文昭睁眼，先摸内袋，皮筒位置没变；他坐直，短杖立到身侧。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "收拾完，七页上案。"
    "众人各自归位，祝明礼把铅笔三枝按长短插进袖口。"
    if wire_auto:
        jump vn9_ch16_a
    jump vn9_ch17

label vn9_ch16_a:
    jump vn9_ch17

label vn9_ch16_b:
    jump vn9_ch17

label vn9_ch16_c:
    jump vn9_ch17

# ---------- Ch17 ----------
label vn9_ch17:
    $ vn3_bgm("confrontation", fade=0.6)
    scene bg vn9_ce_men_wai_yuan_lu  # asset-inject:bg
    # CG: CG18（20261202 正文已按现图回写贴合；图未动，未硬挂）
    "宅外坡地背风处，一张旧木案摊在岩石间，七页遗嘱纸按次序在案上铺成一排。"
    call vn9_cg_mount_cg18  # CG 挂载: cg18
    "前六页字面朝上，只第七页朝下扣着，纸背压在案心。"
    "案头两盏提灯，夜露未散，灯影压住纸面，山风从岩缝里穿过去。"
    "晏文昭站在案首，短杖横在膝前，先把六页的次序看了一遍。"
    $ vn3_focus("yanwenzhao", "angry")  # asset-inject:focus
    yanwenzhao "七页都在。祝明礼，翻面。"
    "祝明礼把账册贴在胸前，绕到案心，左手先在衣角擦了擦，才捏住第七页的纸角。"
    $ vn3_focus("zhumingli", "angry")  # asset-inject:focus
    zhumingli "各位，第七页翻面，纸背压痕对着光，请先生见证。"
    "皇甫承宇摘了手套，站到案侧，卷宗夹抱在臂弯，纸角对齐。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "按文书看，凹痕与纸背压痕须当场并对，落笔记两处位置。"
    "裴砺守在厅门内侧，短棍立在身侧，脊背挡住门缝。"
    $ vn3_focus("peili", "angry")  # asset-inject:focus
    peili "外头我看着，你们里头对痕。"
    "祝明礼两指一翻，第七页平贴回案心，字面朝上。"
    "纸面看去仍是空白，只在窗光斜照下，浮出一层浅浅的凹痕。"
    "他把昨夜从棺室带回的纸背拓样取来，压在第七页旁边。"
    $ vn3_focus("zhumingli", "sad")  # asset-inject:focus
    zhumingli "拓样是从第七页纸背取的，凹痕走向在这里。"
    "铅笔顺着拓样上的压痕走了一遍，又移到案上这页空白处比对。"
    "皇甫承宇俯身，指腹悬在凹痕上方，没落下去。"
    $ vn3_focus("huangfuchengyu", "angry")  # asset-inject:focus
    huangfuchengyu "凹痕与纸背压痕对上了。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "起势在左上，收笔在右下，三道横，一竖挑尖，走向一致。"
    "晏文昭走近两步，短杖头在案沿点了一下。"
    $ vn3_focus("yanwenzhao", "sad")  # asset-inject:focus
    yanwenzhao "对上了，说明什么。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "说明这空白页当年压在另一张真页上头，字是压出来的，不是写上去的。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "真页曾经与这页叠在一处，后来被人抽走，只留下凹痕。"
    "祝明礼把拓样按回案心，铅笔顺着凹痕一笔一笔虚走，走出半行残字。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "凹痕里有字：宅产拨公，旧仆抚恤；末笔挑尖，与残片同出一手。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "剩下这一道残划呢。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "末了一道斜划，指向棺后砖壁；藏处先记这一笔，再与夹层并看。"
    "骆鸣贴着案沿走了半圈，鼻尖朝纸面动了动。"
    $ vn3_focus("luoming", "angry")  # asset-inject:focus
    luoming "纸味旧，凹痕里没有新墨，压出来有些年了。"
    "祝明礼把两处位置誊进账册，边角画了个小记号。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "凹痕一处，纸背压痕一处，并录，走向相合。"
    "晏文昭目光从七页上扫过，停在空白第七页上。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "真页被抽走，会藏在哪儿。"
    "傅敬堂一直坐在厅侧旧椅上，这时起身，走到案边。"
    "他左爪蜷着，先摸了摸案沿，又看了看厅内地砖的走向。"
    $ vn3_focus("fujingtang", "angry")  # asset-inject:focus
    fujingtang "宅里能藏纸的地方，我知道两处。"
    $ vn3_focus("fujingtang", "sad")  # asset-inject:focus
    fujingtang "一处，地下棺室，棺盖未钉死，灰里留过脚印。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "一处，书房夹层，断电那夜被人翻过，搁板浮尘有新抹痕。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "藏处两处，真页必在其一。余处只是悬想，不入笔录。"
    "金诚靠在另一侧案边，账串撸上撸下拨了两颗。"
    $ vn3_focus("jincheng", "angry")  # asset-inject:focus
    jincheng "两处都翻一遍，费时费灯油，我看不如先按六页执行，省得折腾。"
    $ vn3_focus("peili", "sad")  # asset-inject:focus
    peili "六页执行，真页落空，老爷托付的人怎么办。"
    $ vn3_focus("jincheng", "sad")  # asset-inject:focus
    jincheng "我是说省事，又不是说不认账。"
    "晏文昭没接他这句，短杖在地上一点。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "两处都查，先棺室，后夹层。真页没取出来之前，遗嘱不按六页落。"
    "白金明把药箱放在案角，膝压住箱盖，先点数。"
    $ vn3_focus("baijingming", "angry")  # asset-inject:focus
    baijingming "纱布四卷，夹板一副，药瓶五只，抗感染一份，箱里数没动。"
    "他抬眼看了一圈众人，记在箱单上。"
    "皇甫承宇把七页逐一标了号，前六页与空白第七页分开摞好，骑缝压平。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "七页对照录毕：前六页字句相合，第七页空白带凹痕。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "凹痕所指真页，藏处二选一：棺室、书房夹层。"
    "他吹干墨，纸角对齐，压进见证卷最后一层。"
    "祝明礼翻开账册新页，左手执笔，把七页名目与藏处两处分列。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "七页入册，棺室、夹层两条，不并作一条。"
    "骆鸣从厅门退回，耳朵朝廊下转了一圈，在小本上记了一笔。"
    $ vn3_focus("luoming", "sad")  # asset-inject:focus
    luoming "廊下风向转北，两处藏点我都先报过味，棺室潮土，夹层旧灰。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "查哪一处，我先去探路，门闩灯烛备好。"
    "傅敬堂望着地砖缝，左爪顺着腰上皮囊带子抹了一遍。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "棺室那级台阶，三十年没人踩过；夹层那道壁龛，缝里还留着旧刻痕。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "两处我都走过，方位我认得。"
    "案前对痕暂歇，白金明把药箱提上桌心，开箱逐项首点。"
    "他把纱布卷一卷卷托在掌心掂，再看封口纸贴。"
    $ vn3_focus("baijingming", "sad")  # asset-inject:focus
    baijingming "纱布卷四，其中一卷开封过半，余量够两回包扎。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "夹板长二短三，绑带九条；抗感染药纸包一份余，昨夜至今未动。"
    "祝明礼凑到案边，左手执笔，先抄药数。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "纱布四，夹板长二短三，抗感染一份余，我照箱单录。"
    "金诚蹲在案角，账串在腕上转了半圈，眼睛跟着药箱的手。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "记上，出宅至今耗了几卷，别到见底才报。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "出宅时纱布六卷，今日报四，途中用去两卷，账上对得平。"
    "白金明的手探进箱底夹层，摸到一角硬物，捏出来。"
    "是一张折成四折的旧纸条，纸角折痕压得很深，墨色发灰。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "旧纸条一，来源待核，我开箱时没见过它。"
    "傅敬堂的头抬了一下，左爪在皮囊口上按住，没伸进去。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "……嗯。"
    "他把烟杆在指间转了半圈，又停住。"
    "晏文昭伸手，白金明把纸条递过去；他先看纸角折痕，展开一半，见一行小字起头，便折回原样。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "先入账，不辨。"
    "皇甫承宇把纸条尺寸在笔录边上记了一行。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "此物入箱账目，须注明白医生报数时刻，作凭证用。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "报数是我报的，时刻落在明礼本子上就行。"
    "骆鸣上到厅侧高处，顺风站着，鼻尖朝窗缝外探了两下。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "北面无味，东面窗缝进来一点潮气，十里上下。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "两处藏点的方向我都记了，棺室下地库，夹层在书房后墙。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "骆鸣，两处风向气味各探一遍，定先后次序。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "棺室潮味重，下压着死灰；夹层旧灰里有新抹痕，有人近过。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "先查有人近过的，顺着痕追。"
    "裴砺把短棍从腰后抽出半截，又推回去。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "行，我压前，门灯备好。"
    "祝明礼把两条路线并录进账册边角，铅笔压了压纸角。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "棺室一线，夹层一线，各自注明来处，不并作一条。"
    "金诚拨完最后一颗珠子，账串绕回腕上两圈。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "查两处要灯油要工夫，这笔开销我记公账。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "纸笔灯油入公账，凭证物件不另折算。"
    "傅敬堂坐回旧椅，铜烟杆横在膝上，不点火。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "三十年前封宅，纸就是在这两处之间挪来挪去，最后才封进夹层。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "最后封的是哪一处。"
    "傅敬堂停了半句，杆身转了半圈。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "记不真了，得见着真页才算。"
    "白金明把箱内物按大小重新排好，旧纸条单独搁在最上格，合上箱盖之前又点了一遍总数。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "纱布卷四，夹板二，抗感染一份余，旧纸条一，来源待核。"
    "祝明礼铅笔停住，抬眼看晏文昭。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "末项怎么处置，请晏领队示下。"
    "晏文昭把七页纸重新摞齐，皮筒从内袋取出，横在案上。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "纸条封存，不辨笔迹；七页入卷，两处藏点明日起查。"
    "皇甫承宇扣上卷宗夹皮扣，尾尖压住包带，站直。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "七页对照一段闭环，见证卷八名齐。"
    "骆鸣把辨味小本塞回领口，皮哨在掌心掂了掂。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "夜前我再听一轮廊下，有活物先报方位。"
    "裴砺把门闩拨了半寸，留一道缝，自己退回门框里站定。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "轮值我守上半夜。"
    "傅敬堂低头看着案上那摞纸，看了很久，把铜烟杆从膝上拿起来又放下。"
    "厅外风穿过走廊，烛芯结了花，火苗缩了一下。"
    "晏文昭把前六页一页页推到光里，指节顺着页边压过去。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "第一页，立契日期，对。第二页，八人名次，对。"
    "皇甫承宇并着副本核字句，硬笔悬在夹页上方。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "第三页，藏品名目，与卷宗副本相合。第四页，酬份位次，次序未乱。"
    "祝明礼左手翻页，右手指节压在纸角，逐项报给账册。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "第五页，旧仆抚恤一节，字句完整。第六页，宅产处置，留有空白一处。"
    "骆鸣绕到案对面，鼻尖从第一页扫到第六页。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "墨味一路一致，没有中途换笔的地方。"
    "金诚看着六页纸，账串在腕上停了一停。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "前六页既没毛病，何必揪着第七页不放。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "第七页是抽换的那一页，六页再齐，也补不上这一页的空。"
    "傅敬堂在案尾站定，目光从六页上慢慢挪到空白页。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "老爷当年立嘱，七页是一套。抽走一页，余下六页算不得全份。"
    "白金明靠在药箱边，听着这番对答，把各人脸色记了一遍。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "都坐稳，别围着案站太久，明礼的右手别压纸。"
    "祝明礼把七页的骑缝逐一描深，纸角对齐，压进夹板。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "七页编号一至七，骑缝四道，位置记号都画在边角。"
    "皇甫承宇把见证卷翻到夹页背面，指腹压平一道旧折痕。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "对照之后须留一句口径：真页未出，遗嘱暂不宣读，宅产暂不交割。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "落这句。"
    "裴砺从门边回身，把帆布背带在肩上勒了勒。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "明日查点，门灯我备，烛支数过，够两处用一夜。"
    "骆鸣在小本上画了两处方位，一处下地库，一处书房后墙。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "棺室在西下地库，夹层在书房东墙根，两条路不交叉。"
    "金诚踱回墙根坐下，钱袋贴身收好。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "两处都跑一遍，跑腿钱另算，我先记在公账末行。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "金爷，纸墨灯油归公账，酬份不占。"
    "傅敬堂蹲下，把砖缝里一块松动的方砖按了按，又放平。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "棺室台阶十七级，夹层壁龛半人高，进去都得低头。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "路我带，哪块砖松、哪道缝窄，我记得。"
    "日头西斜，厅里的光矮到桌腿。"
    "白金明再次开了药箱，把剩下来的药瓶排成一列，逐一摸过塞子。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "明礼，右手抬一下。"
    "祝明礼抬起右手，五指能合拢，握笔处还僵。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "能写字，慢一些而已。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "受限项记着，别用劲。"
    "裴砺把旧绑腿解开重缠一圈，勒痕在肩头压出一道红。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "裴砺肩带换侧，今晚不许再背包。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "记下了。"
    "骆鸣的指裂结了薄皮，白金明递过小罐油膏。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "睡前抹，焐着手心。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "好。"
    "傅敬堂左爪旧蜷，白金明按了几处，倒两粒药在他掌心。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "睡前咽，夜里疼就喊我。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "哎，劳您。"
    "晏文昭坐在案首，把皮筒取出来，看了一眼第七页折痕，又放回去。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "今夜轮值照旧，明日先夹层，后棺室。"
    "皇甫承宇吹干最后一行墨，合上卷宗夹，绳带绕两圈系紧。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "见证卷封存，两处藏点方位另附一页。"
    "厅外风穿廊下一阵，烛芯跳了一下，七页纸角齐齐压住案沿。"
    "祝明礼把前六页一页页翻回正面，左手压纸角，逐项对骑缝。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "第一页立契日期骑缝一道，第二页名次骑缝一道，第三页藏品名目骑缝一道。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "第四页酬份位次、第五页旧仆抚恤、第六页宅产处置，骑缝都在。"
    "皇甫承宇俯身，把每份副本的纸边与真页压痕并排挪到光里。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "纸况一致，均为旧纸；唯第七页空白页压痕最深，叠压次数多于其余六页。"
    "骆鸣绕到案对面，鼻尖从第一页扫到第七页，耳朵偶尔朝厅门偏一偏。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "墨味一路一致，没有中途换笔；纸角旧指垫印，前后对得上。"
    "傅敬堂在案尾站定，望着七页纸，烟杆在腰上晃了一下。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "老爷立嘱那一夜，七页就是这么排的，前六页压卷，第七页压在最上头。"
    "金诚靠在案角，账串撸上撸下拨了两颗。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "对完痕就对藏处，两处都跑，灯油工夫都算公账。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "纸笔灯油入公账，凭证物件不另折算。"
    "裴砺把厅门留成半寸，回身把短棍立在腿边，扫了一眼廊下。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "门我守头一班，后半夜换骆鸣。"
    "骆鸣蹲到门边，皮哨在掌心掂了掂，又叼回嘴边。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "廊下有风，我贴窗听，有活物先报方位。"
    "祝明礼把路条夹从账册夹层抽出，就着烛光翻了一遍，贴身压好。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "纸册齐，未受潮，明早夹层先探。"
    "白金明把药箱推到案角最近的位置，箱盖虚掩留一条缝。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "药箱在这儿，半夜谁要用，拿完报我一声。"
    "傅敬堂坐回旧椅，铜烟杆横在膝上，搁着没点。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "三十年前对完册子，老爷封了宅；这一回，册子对完还要取真页。"
    "晏文昭把皮筒收回内袋，掌根压了压衣襟，闭目之前又看了一眼案心空白第七页。"
    "厅外风又过一阵，烛芯结了花，七页纸角齐齐压住案沿。"
    "天光灰白，从厅窗一格格挪进来。"
    "白金明先起身，开箱把药瓶又点了一遍，纱布卷数到第四卷停住。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "纱布四卷，夹板一副，药五只，箱里数没动。"
    "祝明礼坐起，先把账册贴到胸前，左手翻过夜记那一页。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "七页对照条目齐了：前六相合，第七页空白带凹痕，藏处两处。"
    "裴砺从门边回身，肩带换到没伤的一侧。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "后半夜廊下无人，对街没回来过人。"
    "皇甫承宇把见证卷扣上，抬眼看向案心。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "今日先探书房夹层，再下棺室，两条线并录。"
    "晏文昭睁眼，先摸内袋，皮筒位置没变；他坐直，短杖立到身侧。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "收拾完，先夹层。"
    if wire_auto:
        jump vn9_ch17_a
    jump vn9_ch18

label vn9_ch17_a:
    jump vn9_ch18

label vn9_ch17_b:
    jump vn9_ch18

label vn9_ch17_c:
    jump vn9_ch18

# ---------- Ch18 ----------
label vn9_ch18:
    $ vn3_bgm("emotional")
    scene bg vn9_ce_men_wai_yuan_lu  # asset-inject:bg
    # CG: CG19（相符 · 照挂）
    "出了宅门，沿旧仆踩出来的小道往坡地墓园去。"
    call vn9_cg_mount_cg19  # CG 挂载: cg19
    "道不宽，两侧是落叶与湿泥，霜气贴在地皮上，踩上去发软。"
    "骆鸣走在最前，皮哨叼在嘴边，鼻尖顺道面动了两下。"
    $ vn3_focus("luoming", "angry")  # asset-inject:focus
    luoming "道面旧辙断了，前头三十步内没人新近走过。"
    $ vn3_focus("luoming", "sad")  # asset-inject:focus
    luoming "泥是湿的，落叶压得实，风从坡上下来。"
    "晏文昭跟在队尾半步，短杖点地，一步一声，回头看了一眼宅门。"
    $ vn3_focus("yanwenzhao", "angry")  # asset-inject:focus
    yanwenzhao "这一趟是短程取证，验完旧辙就回宅，不在外过夜。"
    "裴砺压在队伍中段，短棍横在身前，先让傅敬堂走里侧。"
    $ vn3_focus("peili", "angry")  # asset-inject:focus
    peili "傅老靠里，道窄，一个跟一个。"
    "祝明礼把账册贴在胸前，左手按着册角，边走边对方位。"
    $ vn3_focus("zhumingli", "angry")  # asset-inject:focus
    zhumingli "各位，出宅门到墓园小道，这一段里程我先记位置。"
    "白金明药箱反背在胸前，箱底朝外，走得稳当。"
    $ vn3_focus("baijingming", "angry")  # asset-inject:focus
    baijingming "箱盖我反着背，磕不碎；药没受潮，各人手上的伤都在箱单上。"
    "皇甫承宇卷宗夹抱在臂弯，纸角对齐，摘了手套收进袖口。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "按文书看，小道取证一段不落笔，回宅再补录。"
    "金诚走在队侧，账串从腕上撸下来攥在手心，钱袋贴进衣襟。"
    $ vn3_focus("jincheng", "angry")  # asset-inject:focus
    jincheng "不远路，不多耗灯油，这趟跑腿钱我记公账。"
    "傅敬堂走在道边，左爪一路搭着墙根的旧石，摸到第七块石，停了半息。"
    $ vn3_focus("fujingtang", "angry")  # asset-inject:focus
    fujingtang "这块石裂过，三十年前就有。"
    $ vn3_focus("fujingtang", "sad")  # asset-inject:focus
    fujingtang "小道是旧仆上墓园踩出来的，窄处只容一人，湿石先踩稳再迈。"
    "骆鸣蹲下，指腹抹开一层落叶，底下泥里留着旧辙印子。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "辙是旧的，三十年里的；新辙到这里断了，没接着往前。"
    "晏文昭蹲到辙印前，短杖横在膝上，看了很久。"
    $ vn3_focus("yanwenzhao", "sad")  # asset-inject:focus
    yanwenzhao "旧辙通向墓园，新辙绕了边，说明近几日有人踩过另一条线。"
    "祝明礼铅笔在账册边角点了一个记号。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "旧辙一处，断在小道中段；新辙绕道，位置记下。"
    "皇甫承宇站在一旁，把方位听进耳里，尾尖压住包带。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "辙印走向与墓园方向一致，旁注即可，不必拓样。"
    "傅敬堂抬眼望了望坡上，烟杆在腰上晃了一下。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "老爷当年上墓园，走的就是这条道，十七级石板，数得过来。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "前头还多远。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "过半道弯，坡顶凹口，就看见碑了。"
    "转过一道弯，骆鸣忽然停步，耳朵朝坡上转了半圈。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "碑前留了三样东西：一撮新土、一枝没谢的花、一枚旧扣，压在落叶上。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "人没露面，痕迹留在两日以内；是谁留的，身份不给。"
    "裴砺往前半步，短棍换到右手。"
    $ vn3_focus("peili", "sad")  # asset-inject:focus
    peili "有人先来过。"
    "晏文昭目光顺着小道上坡，短杖头点了点湿泥。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "先看痕迹，不上碑前；看完回宅对册子。"
    "白金明在道旁平石边站定，开箱先点纱布卷。"
    $ vn3_focus("baijingming", "sad")  # asset-inject:focus
    baijingming "纱布四卷，夹板一副，药瓶五只，抗感染一份，没动。"
    "他把药箱带往上提了提，扫了一眼众人的脚。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "湿石滑，脚步慢些，水边不许背重。"
    "祝明礼把路条夹从账册夹层取出，贴身压好。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "纸册我单独贴身，过湿处先护本子。"
    "皇甫承宇把卷宗夹的油纸角折进夹缝，压平。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "纸先于东西，潮气进不了纸页，回宅才好复验。"
    "金诚数了两遍钱袋绳结，抬头笑了一下。"
    $ vn3_focus("jincheng", "sad")  # asset-inject:focus
    jincheng "拜祭痕迹归拜祭痕迹，宅里藏品的价，还得回堂里再压。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "少算一步是一步。"
    "队伍在道宽处站定，晏文昭回身点了一遍人头。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "人齐不齐。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "账册一，路条夹一，笔三枝，都在。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "钱袋一，账串一，齐。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "药箱一，夹板一，纱布四卷。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "旧皮囊，烟杆，齐。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "哨一，小本一，绳一卷。"
    "皇甫承宇把卷宗夹从腋下移到胸前，摘了手套折好塞进腰侧。"
    $ vn3_focus("huangfuchengyu", "angry")  # asset-inject:focus
    huangfuchengyu "见证卷一，夹页按角对齐，纸页未受潮。"
    "裴砺听完报数，回身看了一眼来路。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "道上没人跟，风从坡上下来。"
    "骆鸣贴着道边又走了一趟，鼻尖扫过两侧落叶。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "两侧无味，只有湿土和枯叶，没有活物近过。"
    "傅敬堂在一块旧碑旁停住，左爪顺着碑座抹了一遍。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "碑座的砖换过一块，老爷那时候还是整条青石。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "换砖多久了。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "看砖色，二十年上下。"
    "骆鸣蹲在碑前落叶里，把三样东西一样一样拨出来看。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "新土一撮，还没干透，压在碑根；花一枝，花瓣没谢，茎口新折。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "旧扣一枚，铜边磨圆，扣眼里有线头；花上没有新踩的足印。"
    "皇甫承宇在笔录边上记了一行，吹干墨。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "新拜祭一处，物证三样：新土、未谢之花、旧扣；拜者不露面，身份不录，入旁证。"
    "祝明礼把方位、痕迹、时辰一并誊进账册，左手压着纸角。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "墓园坡下取证毕，痕迹与宅中空棺那串脚印对得上方向。"
    "金诚在坡下踱了半步，账串碰在石沿上响了一声。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "痕迹再新，也翻不出宅里那本账，急什么。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "翻不翻得出，回宅接着查。"
    "回程前，白金明把各人脚上绑腿看了一遍，裤脚沾了湿泥的先拍一拍。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "绑腿湿了就晾，湿着回宅，脚要烂。"
    "裴砺把傅敬堂的旧皮囊搭到自己肩上，空手让傅老先走。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "傅老，慢些，石滑。"
    "骆鸣走回队前，皮哨在指间转了半圈，又叼回嘴边。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "来路无味，回宅的道干净。"
    "晏文昭最后望了一眼坡顶凹口，把皮筒从内袋取出，看了一眼纸角折痕，又放回去。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "痕迹记下，人回宅。明日先查书房夹层。"
    "皇甫承宇把见证卷扣好，尾尖压住包带。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "小道一段闭环：旧辙断处、新土花扣三样、碑前空位，三项并录。"
    "傅敬堂往回走了两步，又回头看了一眼墓园方向。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "老爷当年封宅，也是在这坡上站过一回。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "站完就再没下来。"
    "后半句他没往下说，铜烟杆在左爪里转了半圈。"
    "祝明礼把账册贴回胸前，边角记号朝里。"
    $ vn3_focus("zhumingli", "serious")  # asset-inject:focus
    zhumingli "回宅，笔录明早补。"
    "众人沿小道往宅门去，靴底压出一串湿痕，一前一后，慢慢收在落叶里。"
    "祝明礼在道宽处停下，把账册摊在膝上，逐项对过随身物件。"
    $ vn3_focus("zhumingli", "serious")  # asset-inject:focus
    zhumingli "账册一，路条夹一，笔三枝，都在；笔录夹贴身，未受潮。"
    "金诚把钱袋绳结数了两遍，抬头扯了下腮边。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "钱袋一，账串一，齐。这趟短程不耗灯油，回程清单另记。"
    "白金明把药箱带往上提了提，扫过众人脚上绑腿。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "绑腿沾湿的先拍一拍，湿着回宅，脚要烂；药箱反背，磕不碎。"
    "傅敬堂走在道边，左爪一路摸着旧石，摸到裂过的第七块，停了半息。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "这块石裂了三十年，小道窄处只容一人，湿石先踩稳再迈。"
    "骆鸣蹲在辙印前，指腹抹开落叶，把旧辙与新辙的走向并到一处看。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "旧辙通墓园，新辙绕边，近几日有人踩过另一条线，没上碑前。"
    "皇甫承宇站在一旁，方位一一听进耳里，尾尖压着包带。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "辙印走向与墓园方向一致，旁注即可，不必拓样。"
    "晏文昭短杖点地，目光顺着小道上坡，又收回来看了一眼队伍。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "痕迹看完就回，不在坡上久留；明日先探书房夹层。"
    "道旁平石边，白金明把药箱搁稳，逐人看过一遍旧伤，好定谁能跟到底。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "裴砺，肩带勒痕，左右肩都换过皮，发硬；今日不许再背包，包搁我箱边。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "记下了，包交出来。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "骆鸣，指裂结了薄皮，收口了；能走，睡前抹油膏焐手心。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "好。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "明礼，右手三根指节僵，笔换左手；写慢些，别攥死，能不能继续记。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "能记，左手执笔，不误事。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "傅老，左爪旧蜷，皮下发凉；脚步慢些，湿石不靠里侧。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "哎，我走稳。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "金爷，脚踝昨日崴的那边，垫高歇着，别盘腿，回程跟中段。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "垫了。"
    "白金明合上箱盖，掌根压了压。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "八人伤情都在册：三处置旧伤，两处需歇，无一人要留下。"
    "祝明礼把账册翻到随身物件一页，逐项对过，缺件单列。"
    $ vn3_focus("zhumingli", "serious")  # asset-inject:focus
    zhumingli "物件报数：账册一，路条夹一，笔三枝；笔录夹贴身，未受潮。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "钱袋一，账串一，绳结两道，齐。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "药箱一，夹板一副，纱布四卷，药瓶五只，抗感染一份余。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "旧皮囊一，烟杆一，旧笔一，齐。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "皮哨一，辨味小本一，麻绳一卷。"
    "皇甫承宇把卷宗夹挪到胸前，手套摘下折好，塞进腰侧。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "见证卷一，夹页按角对齐；见证人两名：明礼记方位，我录文书。"
    "裴砺短棍立在腿边，回身补了一句。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "短棍一，帆布包一，包里全是文书，无随身补给。"
    "祝明礼铅笔在缺件一栏点了个空框。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "无缺件；手印待回宅再按，道上只录口述。"
    "皇甫承宇摘了手套，把见证格式讲了一遍，尾尖压住包带。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "小道取证回宅落卷：先落时辰，再落在场人名，最后落物证三样。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "见证人两名，旁注不计入八人名次；押印用指印，画押留待回宅对册。"
    "祝明礼把格式条目誊进账册边角，左手压着纸角。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "时辰、人名、物证三栏我都留了空格，回宅补字。"
    "傅敬堂在旁听着，左爪把皮囊带子攥了攥。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "老爷当年上墓园，见证也是两名，一名记方位，一名录文书。"
    "晏文昭短杖头点了点湿泥，点头。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "照旧例办。"
    "裴砺退到道口，短棍横在身前，先看来路再看坡上。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "道口没人跟，风从坡上下来；道边两棵老树后头也没人藏。"
    "骆鸣贴着道边又走了一趟，鼻尖扫过两侧落叶与碑根。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "两侧无味，只有湿土和枯叶；碑前三样东西边上，没有活物近过。"
    "金诚在坡下踱了半步，账串碰在石沿上响了一声，没往碑前再走。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "我在这儿候着，不上碑前。"
    "傅敬堂在旧碑旁站定，回头望了一眼坡顶凹口，脚步没跟上去。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "我也在这儿等，碑前就不去了。"
    "晏文昭看了两人一眼，没勉强。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "留下的人守道口，其余随我看痕迹；看完就回。"
    "回程前，白金明把药箱重新扣好，箱底朝外反背，绑带往上提了提。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "药箱上肩，各人脚上绑腿先拍泥；湿着回宅，脚要烂。"
    "裴砺接过傅敬堂的旧皮囊搭上自己肩，空手让傅老先行。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "傅老，慢些，石滑；我压后队。"
    "骆鸣走回队前，皮哨在指缝转了半圈，重新叼回嘴边。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "来路无味，回宅的道干净；换班到宅门再交。"
    "祝明礼把账册贴回胸前，边角记号朝里，三枝笔按长短插进袖口。"
    $ vn3_focus("zhumingli", "serious")  # asset-inject:focus
    zhumingli "回宅先复点物件，再补笔录；轮值夜里照旧。"
    "皇甫承宇扣好见证卷，尾尖压住包带没松。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "小道一段闭环，回宅归档，不另起新卷。"
    "晏文昭又朝坡顶凹口望了一眼，皮筒取出，看罢纸角折痕，仍放回内袋。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "痕迹记下，人回宅。明日先查书房夹层。"
    "众人沿小道往宅门走，靴底碾出一串湿痕，一前一后，渐渐没入落叶。"
    "裴砺在道口把前后班次对了一遍，短棍换到右手。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "出宅时我压前，回程我压后；骆鸣头前辨味，傅老走里侧，金诚跟中段。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "头前无味，回程也无味；哨在我这儿，到宅门再交。"
    "祝明礼把轮值次序记入账册边角，铅笔压了压纸角。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "出宅、回程两条次序并列，回宅对照夜排班。"
    "皇甫承宇把道宽处停留的时辰记进旁注，吹干墨。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "坡下取证不超半日，不在外生火、不宿道旁。"
    "傅敬堂扶着道边旧石站稳，左爪把烟杆握回掌中。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "三十年没人走这条道了，今日八个人一趟来回，路上没出岔子。"
    "白金明扫过众人脸色，把药箱扣带又勒紧一格。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "都还撑得住；有疼的路上说，别攒到回宅。"
    "金诚最后一个从坡下起身，拍了拍衣摆，账串挂回腕上。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "走就走，回程清单我回堂里再对。"
    "晏文昭在道口站定，把人数又点了一遍，八人一个不少。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "回宅。"
    if wire_auto:
        jump vn9_ch18_a
    else:
        menu:
            "笔录夹与路条夹各做防湿":
                jump vn9_ch18_b
    jump vn9_ch19

label vn9_ch18_a:
    jump vn9_ch19

label vn9_ch18_b:
    $ flag_辎重防水 = True
    jump vn9_ch19

label vn9_ch18_c:
    jump vn9_ch19

# ---------- Ch19 ----------
label vn9_ch19:
    $ vn3_bgm("suspense")
    scene bg vn9_xi_ku_hua_cang_ku_fang  # asset-inject:bg
    # CG: CG20（20261202 正文已按现图回写贴合；图未动，未硬挂）
    "地下旧窖石壁前，证词摊在一块平石上，纸面发旧，边角磨出毛；提灯挂在壁钉上。"
    call vn9_cg_mount_cg20  # CG 挂载: cg20
    "皇甫承宇把证词平推到案心，摘了手套，先看骑缝，再看字句。"
    "证词中段有一道墨迹被人蹭花，字口连成一片，辨不出原字。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "按文书看，证词先念原文，再对蹭花处，旁证另录。"
    "晏文昭坐在案首，短杖横在膝上，先听不念。"
    "裴砺蹲在石旁，指腹顺着证词蹭花的边沿抹开一线，短棍搁在脚边。"
    "金诚立在石壁另一侧，燕尾服下摆垂着，账串绕在腕上，目光不离证词。"
    "祝明礼把账册摊在案边，左手执笔，先腾出右手垫纸角。"
    $ vn3_focus("zhumingli", "angry")  # asset-inject:focus
    zhumingli "各位，证词名目、递来时辰，我先照原样记。"
    "骆鸣贴着厅柱站定，鼻尖朝纸面动了动，耳朵扫过厅门。"
    $ vn3_focus("luoming", "angry")  # asset-inject:focus
    luoming "纸上旧墨味，没有新添的胶味。"
    "皇甫承宇提笔，先把证词能辨的字句逐句念出来。"
    $ vn3_focus("huangfuchengyu", "angry")  # asset-inject:focus
    huangfuchengyu "其一，队中有人按住弃权文件未签。其二，藏品作价由账串经手。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "其三，第七页副本与原件一致，无抽换。"
    "他念到第三句，笔尖在蹭花那道上停住。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "此处原字被蹭，前后文接不上，墨迹是后来抹开的。"
    "裴砺俯身，指腹顺着蹭花的边沿蹭过去，把浮墨抹开一线。"
    $ vn3_focus("peili", "angry")  # asset-inject:focus
    peili "底下压着半笔，横的，收笔挑尖。"
    $ vn3_focus("peili", "sad")  # asset-inject:focus
    peili "不是写糊的，是故意蹭花，怕人认出这半句。"
    "晏文昭身子往前倾了半寸。"
    $ vn3_focus("yanwenzhao", "angry")  # asset-inject:focus
    yanwenzhao "这半句原本说的什么。"
    "皇甫承宇把证词凑近窗光，又移开半尺，看了很久。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "接前两句看，这半句应是摹页与真页的来路，被人抹了。"
    "金诚低着头，账串在指间停住，没接话。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "金爷，证词第三句，你怎么看。"
    "金诚抬眼，话绕了一圈才落出来。"
    $ vn3_focus("jincheng", "angry")  # asset-inject:focus
    jincheng "证词是中人写的，我一个过账串的，认不得字底下压什么。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "作价收钱是我的事，抽换不抽换，不能算到我头上。"
    "骆鸣从柱边直起身，凑近案沿，鼻尖顺着证词纸边走了一遍。"
    $ vn3_focus("luoming", "sad")  # asset-inject:focus
    luoming "纸角有旧指垫的薄印，不止一个人的手碰过。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "墨是干的，干了有些日子，蹭花却在墨干之后。"
    "祝明礼把这两处记进账册，铅笔在边角压了个记号。"
    $ vn3_focus("zhumingli", "sad")  # asset-inject:focus
    zhumingli "证词蹭花一道，浮墨下藏半笔，录为旁注。"
    "皇甫承宇翻出副本摹页那一条，与证词并排铺开。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "摹页、证词、账经手，三条并到一处。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "摹页出自柜坊留存空页，证词压掉真页来路，藏品作价归账串经手。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "三条链条，都指到账串这一线。"
    "裴砺直起身，短棍在掌心转了半圈。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "人证物证都往一处靠了，金爷还说算不到你头上。"
    "金诚把账串往腕上又绕紧一圈，靠回墙根。"
    $ vn3_focus("jincheng", "serious")  # asset-inject:focus
    jincheng "靠不靠得上，当堂对质再说，堂上还没开口呢。"
    "白金明起身离了药箱，往晏文昭侧后站了半步。"
    "他没插话，手搭在箱扣上，位置就在领队与金诚之间。"
    "晏文昭回身看了他一眼；白金明没挪步，他在，不避嫌。"
    "晏文昭收回视线，短杖在地上一点。"
    $ vn3_focus("yanwenzhao", "serious")  # asset-inject:focus
    yanwenzhao "链条先钉在笔录里，当堂对质再收口。"
    "对质证词暂歇，白金明把药箱提到案心，开箱先点数。"
    $ vn3_focus("baijingming", "angry")  # asset-inject:focus
    baijingming "纱布四卷，夹板一副，药瓶五只，抗感染一份，箱里数没动。"
    "他逐只瓶身摸过，塞子压紧，瓶底朝里排齐。"
    "裴砺肩上背带勒过的地方压出红痕，白金明隔着衣裳按了按。"
    $ vn3_focus("baijingming", "sad")  # asset-inject:focus
    baijingming "勒痕没消，今日少背包，包搁案边。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "记下了。"
    "骆鸣指裂结了薄皮，递过两根指头；白金明看了一眼，递回小罐油膏。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "睡前抹，焐着手心。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "好。"
    "祝明礼右手蜷着，白金明托起翻过来对着窗光。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "三根指节僵，笔继续左手，别攥死。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "账我左手记，慢些，不误事。"
    "傅敬堂左爪旧蜷，皮下发凉；白金明按了几处，倒两粒药在他掌心。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "睡前咽，夜里疼就喊我。"
    $ vn3_focus("fujingtang", "angry")  # asset-inject:focus
    fujingtang "哎，劳您。"
    "金诚脚踝昨日崴过，白金明隔案看了看他的站姿。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "脚踝垫高歇，别盘腿坐。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "垫了。"
    "皇甫承宇把证词逐条录进见证卷，硬笔蘸墨，写一段吹一次。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "证词录三句：未签弃权、作价经手、摹页无抽换之说。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "蹭花半句存疑，浮墨半笔另注；链条指向账串，结论留当堂。"
    "他吹干墨，纸角对齐，压进夹页最后一层。"
    "祝明礼左手把账册新页誊满，边角描深位置记号。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "证词一段入册，与书房相册、副本摹页并作一条物证链。"
    "傅敬堂一直坐在厅侧旧椅上，这时抬了抬眼。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "三十年前那封宅，证词也是这么一份，递到案上。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "那一回作证的人，站的位置跟今天金爷差不多。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "后来那人怎么样。"
    "傅敬堂停了半句，左爪在皮囊口上按了按。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "后来宅封了，人散了，老爷没追账。"
    "后半句没再往下说。晏文昭没追问，把皮筒从内袋取出，横在案上。"
    "骆鸣退回厅门侧，耳朵贴住门框，皮哨含在嘴边。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "廊下无风，三十步内没人走动。"
    "裴砺把门缝推开一线，朝外听了一阵，回身摇头。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "对街那股味没回来，门我看着。"
    "日头偏西，厅里的光矮到桌腿。晏文昭把证词与副本摞到一处。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "证词这一段到这儿，链条指向已录，不当堂撕破。"
    "皇甫承宇扣上卷宗夹皮扣，尾尖压住包带。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "今日所录：证词三句、蹭花半句、链条一线，附卷待质。"
    "金诚起身，把钱袋贴身收好，账串绕回腕上两圈。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "录完就录完，我该报的数目一笔没乱，后头堂上见分晓。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "堂上见就堂上见。"
    "白金明把药箱推到案角最近的位置，箱盖虚掩留一条缝。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "都歇着，夜里肩别压着，有疼处喊我。"
    "祝明礼把铅笔三枝按长短插进袖口，账册贴回胸前。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "明日名册补登第七人，末行新字要对身份。"
    "傅敬堂把铜烟杆从膝上拿起又放下，烟锅朝左。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "名册那一行，老爷当年留过话，身份不是继承。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "什么身份。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "明日对着名册，我再讲全。"
    "厅外风走廊下一阵，烛芯结了个花，火苗跳了一下。"
    "皇甫承宇将证词三句与摹页副本、账串经手三条并排铺开，纸角对齐。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "摹页出自柜坊空页，证词压掉真页来路，藏品作价归账串经手。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "三条链条并到一处，都指到账串这一线，结论留当堂。"
    "祝明礼左手翻账册，把链条条目逐条誊入新页，边角压了记号。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "证词一段入册，与书房相册、副本摹页并作一条物证链。"
    "骆鸣从柱边退回门边，耳朵贴住门框，皮哨含在嘴边。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "廊下无风，三十步内没人走动；对街那股味没回来。"
    "裴砺推开一线门缝，朝外听了片刻，回身把头摇了摇。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "门我看着，谁都不许离堂。"
    "傅敬堂坐在厅侧旧椅上，烟杆横在膝上，望着案上凭据出神。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "三十年前那封宅，证词也是这么一份递到案上，作证的人站的位置跟今天金爷差不多。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "后来那人怎么样。"
    "傅敬堂话头停住，左爪在皮囊口上压了压。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "后来宅封了，人散了，老爷没追账。"
    "白金明在案角守着药箱，把各人脸色记了一遍，往晏文昭侧后又站近半步。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "都坐稳，别围着案站太久；明礼的右手别压纸。"
    "对质证词暂歇，白金明把药箱提到堂心，逐人看过旧伤，好定谁还能留在堂上。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "裴砺，肩带勒痕深了，左右肩都换过皮；今日少背包，包搁堂角。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "记下了。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "骆鸣，指裂结了薄皮，收口；能守门边，睡前抹油膏焐手心。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "好。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "明礼，右手三根指节僵，笔换左手；写慢些，别攥死。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "能记，左手执笔，不误事。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "傅老，左爪旧蜷，皮下发凉；堂上久坐，靠里侧坐。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "哎，劳您。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "金爷，脚踝昨日崴的那边，垫高歇着，别盘腿。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "垫了。"
    "白金明合上箱盖，掌根压了压。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "八人伤情在册：五人处置旧伤，三人需久坐歇养，无一人要退堂。"
    "祝明礼把账册翻到随身物件一页，逐项对过，缺件单列。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "账册一，路条夹一，笔三枝；证词原件一，压在案心。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "钱袋一，账串一，绳结两道，齐。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "药箱一，夹板一副，纱布四卷，药瓶五只，抗感染一份余。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "旧皮囊一，烟杆一，旧笔一，齐。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "皮哨一，辨味小本一，麻绳一卷。"
    "皇甫承宇把卷宗夹移到胸前，摘了手套折好塞进腰侧。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "见证卷一，夹页按角对齐；见证人两名：明礼记方位，我录文书。"
    "裴砺短棍立在腿边，回身补了一句。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "短棍一，帆布包一，包里全是文书，无随身补给。"
    "祝明礼铅笔在缺件一栏点了个空框。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "无缺件；指印待当堂落，堂上先录口述。"
    "皇甫承宇摘了手套，把见证格式讲了一遍，尾尖压住包带。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "对质落卷：先落时辰，再落在场八人名，最后落证词三句与蹭花半句。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "见证人两名，旁注不计入名次；供词押指印，画押留待明日对册。"
    "祝明礼把格式条目誊进账册边角，左手压着纸角。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "时辰、人名、证词三栏我都留了空格，回卷补字。"
    "傅敬堂在旁听着，左爪把皮囊带子攥了攥。"
    $ vn3_focus("fujingtang", "serious")  # asset-inject:focus
    fujingtang "老爷当年对质，见证也是两名，一名记方位，一名录文书。"
    "晏文昭短杖头在地上一点，点头。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "照旧例办。"
    "裴砺退到堂口，短棍横在身前，先看门缝再看廊下。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "门我守，外头廊下没人过；门缝留半寸，不透光。"
    "骆鸣贴着厅柱又走了一趟，鼻尖扫过案上凭据与门口。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "堂上纸味旧，没有新添的胶味；对街那股味没回来。"
    "金诚在案角听完，账串从腕上褪下来搁在膝上，没往堂口挪。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "我在堂里候着，不离座。"
    "傅敬堂坐回厅侧旧椅，烟杆横在膝上，没起身。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "我也在堂里等，后头的话听完再走。"
    "晏文昭看了两人一眼，没勉强。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "留下的人守堂口，其余对凭据；对完回卷。"
    "堂上事暂歇，白金明把药箱推到案角最近的位置，箱盖虚掩留一条缝。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "药箱在这儿，半夜谁要用，拿完报我一声。"
    "祝明礼把路条夹从账册夹层取出，就着烛光翻了一遍，贴身压好。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "纸册齐，未受潮；夜排班照旧，门不留空。"
    "皇甫承宇把见证卷扣好，尾尖压住包带。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "证词一段闭环，附卷待质，不另起新卷。"
    "裴砺把门缝又压紧一格，回身点头。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "后半夜我守头班，骆鸣轮换。"
    "晏文昭把皮筒从内袋取出，搁在膝上，看了一眼纸角折痕，又放回去。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "各自安置，灯别灭透；明日名册补登第七人。"
    "傅敬堂把铜烟杆拿起又搁回膝上，烟锅朝左。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "老爷当年对完质，也是这样压着凭据守到天亮。"
    if wire_auto:
        $ flag_伤情排序 = True
        jump vn9_ch19_a
    else:
        # 回收：a 伤情排序（ch20/ch22 回响）；通路清理、即录时点两条纯氛围项已并组删除。
        menu:
            "按伤情排序用药，药用裴砺":
                $ flag_伤情排序 = True
                jump vn9_ch19_a
    jump vn9_ch20

label vn9_ch19_a:
    "伤情先按轻重排过号，重伤居中，轻伤随行；药份按号分发。"
    "白金明蹲在伤患前，逐一看过神色，把重伤的先挪到避风处。"
    "裴砺压着腿伤站到队尾，把轻些的位置让给旁人。"
    "药份按号发到各人手里，纱布夹板先紧着重伤那份走。"
    "次序排定，抬人转移时才不至于先顾了轻的、误了重的。"
    jump vn9_ch20

label vn9_ch19_b:
    "先清侧缝通路，把能救人的缝口一步步扩开，退路留出余量。"
    "骆鸣贴着缝壁嗅了一遍，辨出哪段砖松、哪段还能过人。"
    "裴砺搬开挡路碎石，短棍探过前头暗坎。"
    "皇甫承宇把通路方位录进见证卷，压平折角。"
    "缝口打通，抬人取物都有条来回的道。"
    jump vn9_ch20

label vn9_ch19_c:
    jump vn9_ch20

# ---------- Ch20 ----------
label vn9_ch20:
    $ vn3_bgm("emotional", fade=0.6)
    scene bg vn9_ce_men_wai_yuan_lu  # asset-inject:bg
    # CG: CG21（20261202 正文已按现图回写贴合；图未动，未硬挂）
    "宅外崖石平整处摊开八人位次名册，封皮磨旧，石块压住纸角；山风掠过石面。"
    call vn9_cg_mount_cg21  # CG 挂载: cg21
    "名册前半是契约队名次序，第七行原先被刮过，刮痕还留在纸背。"
    if flag_伤情排序:
        "伤病按号排过，重伤那份先领药，人留在居中。"
    else:
        "侧缝通路先清出来，谁要撤、往哪条缝走，队里已有安排。"
    "晏文昭立在石案旁，短杖横在膝前；祝明礼执笔蹲在石边，把名册从头到尾又翻了一遍。"
    "翻到末尾，他的手停住了。"
    $ vn3_focus("yanwenzhao", "angry")  # asset-inject:focus
    yanwenzhao "末行多了一行新字。"
    "祝明礼把账册贴在胸前，凑到案心，左手先在衣角擦了擦。"
    $ vn3_focus("zhumingli", "angry")  # asset-inject:focus
    zhumingli "各位，名册末行，我照原样描一遍位置。"
    "皇甫承宇摘了手套，卷宗夹抱在臂弯，纸角对齐。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "按文书看，补登一行须对身份：是继承人名位，还是见证人名位。"
    "裴砺守在耳房门侧，短棍立在身侧，脊背挡住门缝。"
    $ vn3_focus("peili", "angry")  # asset-inject:focus
    peili "外头我看着，你们对名册。"
    "骆鸣贴着案沿站定，鼻尖朝纸面动了动，耳朵扫过房门。"
    $ vn3_focus("luoming", "angry")  # asset-inject:focus
    luoming "纸味旧，新字的墨干了有些日子，不是昨夜才添。"
    "晏文昭俯身，指节点在名册末行那行新字上。"
    $ vn3_focus("yanwenzhao", "sad")  # asset-inject:focus
    yanwenzhao "这一行，记的是谁。"
    "傅敬堂从厅侧走到案边，左爪蜷着，先看了看那行字，又看了看晏文昭。"
    "他从袖中取出一支旧笔，双手递过去。"
    $ vn3_focus("fujingtang", "angry")  # asset-inject:focus
    fujingtang "晏领队，这笔是老爷当年记名册用的。"
    $ vn3_focus("fujingtang", "sad")  # asset-inject:focus
    fujingtang "末行这一位，我来讲来路。"
    "晏文昭接过笔，没立刻落，抬眼等他说下去。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "讲。"
    "傅敬堂左爪在皮囊口上按了按，声音放得平稳。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "这第七人，不是承继宅产的名分。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "是老爷三十年前托付留下的见证人，专门守着这份遗嘱，等后来入队的人把册子对上。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "名册第七行先前被刮，刮的也是这一位；刮痕与相册撕口、副本摹页，是连着一条线的。"
    "傅敬堂说到这里，转过脸，目光落到贴案沿站着的骆鸣身上。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "这位见证人，不是册上另留的外人。按名册方位对下来，指向的就是骆鸣；只是证人身份这一层，眼下只能算待确认，要等旧档那一页开了才算落定。"
    "案上一时没了翻纸的声息；骆鸣耳朵朝房门偏了偏，前爪在案沿上按了一下。"
    "皇甫承宇听到这里，硬笔在夹页上落了一行。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "身份录作：旧主托付的见证人，非继承人，不承宅产。"
    "祝明礼把这句誊进账册，边角压了个记号。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "末行新字身份澄清：见证人一位，非继承人名位。"
    "骆鸣从案沿退后半步，耳朵朝房门转了一圈。"
    $ vn3_focus("luoming", "sad")  # asset-inject:focus
    luoming "这一行的方位，我早年被收进门时见过一回；是不是我自己，当时不敢认。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "当时只知是老爷托付的人，不知这一行记的就是见证人身份。"
    "傅敬堂点头，烟杆在腰上晃了一下。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "是。骆鸣自己就是那个被托付进门的孩子，人交托给老爷与周老看着长大，成年之后才入队。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "他守的不是家产，是这页名册别让人抽换。"
    "晏文昭把旧笔搁在案上，短杖头点了点名册。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "见证人不在八人契约名次里，单列末行，不入酬份。"
    "皇甫承宇把名册与见证卷并到一处，骑缝压平。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "补登成立：末行一位，见证人名分，附于队名册之后。"
    "金诚靠在另一侧案角，账串撸上撸下拨了两颗。"
    $ vn3_focus("jincheng", "angry")  # asset-inject:focus
    jincheng "见证人不承产，那藏品作价还是照账串经手，跟这一行不冲突。"
    $ vn3_focus("peili", "sad")  # asset-inject:focus
    peili "冲突不冲突，堂上对完才算。"
    "白金明把药箱放在案角，膝压住箱盖，先点数，目光在众人脸上记了一遍。"
    $ vn3_focus("baijingming", "angry")  # asset-inject:focus
    baijingming "纱布四卷，夹板一副，药瓶五只，抗感染一份，箱里数没动。"
    "祝明礼把名册条目逐条誊入账册，右手捏不住笔，全程用左手。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "契约名次八人，末行见证人一位，前后次序都录了。"
    "他写完一行，吹掉纸屑，把账册边角位置记号描深一道。"
    "皇甫承宇翻开见证卷，硬笔蘸墨，先录格式，再录在场。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "名册补登须两人以上在场，落时辰、落人名、落身份名目。"
    $ vn3_focus("huangfuchengyu", "angry")  # asset-inject:focus
    huangfuchengyu "在场：晏文昭、傅敬堂、皇甫承宇，余者在耳房内共见。"
    "墨吹干后，他把纸角对齐，压进夹页。"
    "傅敬堂在案侧坐下，铜烟杆横在膝上，不点火。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "老爷当年留这行字，就料到册子会被人翻来覆去地对。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "他说，见证人在，遗嘱就赖不掉。"
    "骆鸣蹲到门边，皮哨在掌心掂了掂，又叼回嘴边。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "廊下无风，三十步内没人走动。"
    "补登暂歇，白金明提着药箱走到众人跟前，挨个看旧伤。"
    "先看裴砺肩上背带勒过的地方，隔着衣裳按了两下。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "勒痕深了，左右肩都换过，皮下发硬。今日少背包。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "记下了，背带我换到没伤的一侧。"
    "骆鸣指裂结了薄皮，递过两根指头；白金明看了一眼，递回油膏小罐。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "睡前抹，焐着手心。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "好。"
    "祝明礼右手蜷着，白金明托起翻过来对着窗光。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "三根指节僵，笔继续左手，别攥死，睡前热水泡一回。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "账我左手记，慢些，不误事。"
    "傅敬堂左爪旧蜷，皮下发凉；白金明按了几处，倒两粒药在他掌心。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "睡前咽，夜里疼就喊我。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "哎，劳您。"
    "金诚脚踝昨日崴过，白金明隔案看了看他的站姿。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "脚踝垫高歇，别盘腿坐。"
    $ vn3_focus("jincheng", "sad")  # asset-inject:focus
    jincheng "垫了。"
    "祝明礼把路条夹从账册夹层抽出，就着光翻了一遍，贴身压好。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "名册、路条、卷宗夹，纸册都齐，未受潮。"
    "日头偏西，耳房里的光矮到桌腿。晏文昭把名册合起，皮筒从内袋取出横在案上。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "名册这一段闭环。明日进城，走一趟拍卖行，压住成交。"
    "皇甫承宇把见证卷扣好，尾尖压住包带。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "名册补登附卷：见证人末行，非继承，不承产。"
    "裴砺把门缝推开一线，朝外听了一阵，回身点头。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "廊下没人，对街没回来过人。"
    "金诚起身，把钱袋贴身收好，账串绕回腕上两圈。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "进城拍卖行那一趟，牌号怎么举，我心里有数。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "牌号停不停得住，堂上见。"
    "白金明把药箱推到案角最近的位置，箱盖虚掩留一条缝。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "都歇着，夜里肩别压着，有疼处喊我。"
    "傅敬堂把铜烟杆从膝上拿起又放下，烟锅朝左。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "老爷当年也上过一回拍卖行，那一回宅产没拍出去。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "这一回也拍不出去。"
    "厅外风走廊下一阵，烛芯结了个花，火苗跳了一下。"
    "晏文昭把名册翻回第七行，纸背朝上，指节点在刮痕上。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "这一行先前被刮，刮痕与相册撕口、副本摹页，是连着一条线的。"
    "骆鸣凑近案沿，耳朵朝房门转了一圈。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "这一行写的是我自己的名字。我早年被收进门时就见过；当时只知是老爷托付的人，不知是见证人身份。"
    "傅敬堂点头，铜烟杆在腰上晃了一下。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "骆鸣自己就是被托付进门的孩子，人交托给老爷与周老看着长大，成年之后才入队。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "他守的不是家产，是这页名册别让人抽换。"
    "皇甫承宇把这段录进见证卷旁注，吹干墨，纸角对齐。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "身份录作：旧主托付的见证人，非继承人，不承宅产，单列末行。"
    "祝明礼把契约名次八人与见证人一人分列两栏，铅笔在中间压了一道线。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "名次是名次，见证是见证，两栏不混录。"
    "金诚靠到另一侧案角，账串撸了两圈，拨下两颗。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "见证人不承产，藏品作价还是照账串经手，跟这一行不冲突。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "冲突不冲突，堂上对完才算。"
    "白金明把药箱搁在案角干燥处，开箱复点，目光扫过众人脸上记了一遍。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "纱布四卷，夹板一副，药瓶五只，抗感染一份，箱里数没动。"
    "名册补登暂歇，白金明把药箱提到案心，逐人看过旧伤，好定谁还能留在耳房。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "裴砺，肩带勒痕深了，左右肩都换过皮；今日少背包，包搁案边。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "记下了，背带我换到没伤的一侧。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "骆鸣，指裂结了薄皮，收口；能守门边，睡前抹油膏焐手心。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "好。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "明礼，右手三根指节僵，笔换左手；写慢些，别攥死，睡前热水泡一回。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "能记，左手执笔，不误事。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "傅老，左爪旧蜷，皮下发凉；久坐靠里侧，药睡前咽。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "哎，劳您。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "金爷，脚踝昨日崴的那边，垫高歇着，别盘腿。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "垫了。"
    "白金明合上箱盖，掌根压了压。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "八人伤情在册：五人处置旧伤，三人需久坐歇养，无一人要退房。"
    "祝明礼把账册翻到随身物件一页，逐项对过，缺件单列。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "账册一，路条夹一，笔三枝；名册原件一，压在案心。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "钱袋一，账串一，绳结两道，齐。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "药箱一，夹板一副，纱布四卷，药瓶五只，抗感染一份余。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "旧皮囊一，烟杆一，旧笔一，齐。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "皮哨一，辨味小本一，麻绳一卷。"
    "皇甫承宇把卷宗夹移到胸前，摘了手套折好塞进腰侧。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "见证卷一，夹页按角对齐；见证人两名：明礼记方位，我录文书。"
    "裴砺短棍立在腿边，回身补了一句。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "短棍一，帆布包一，包里全是文书，无随身补给。"
    "祝明礼铅笔在缺件一栏点了个空框。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "无缺件；指印待落卷时按，房内先录口述。"
    "皇甫承宇摘了手套，把见证格式讲了一遍，尾尖压住包带。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "名册补登落卷：先落时辰，再落在场八人名，最后落末行身份名目。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "见证人两名，旁注不计入名次；补登押指印，画押留待对册。"
    "祝明礼把格式条目誊进账册边角，左手压着纸角。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "时辰、人名、名目三栏我都留了空格，回卷补字。"
    "傅敬堂在旁听着，左爪把皮囊带子攥了攥。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "老爷当年记名册，见证也是两名，一名记方位，一名录文书。"
    "晏文昭短杖头在案沿点了一下，点头。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "照旧例办。"
    "裴砺退到耳房门侧，短棍横在身前，先看门缝再看廊下。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "门我守，外头廊下没人过；门缝留半寸，不透光。"
    "骆鸣贴着案沿又走了一趟，鼻尖扫过名册与房门。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "房内旧纸味，没有新添的胶味；走廊无味。"
    "金诚在案角听完，账串从腕上褪下来搁在膝上，没往门口挪。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "我在房里候着，不离座。"
    "傅敬堂坐回案侧旧椅，烟杆横在膝上，没起身。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "我也在房里等，后头的话听完再走。"
    "晏文昭看了两人一眼，没勉强。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "留下的人守门侧，其余对名册；对完回卷。"
    "祝明礼把契约名次八人与末行见证人分开两栏，铅笔在中间压了一道线。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "名次是名次，见证是见证；八人名次在册，见证人单列末行，不入酬份。"
    "皇甫承宇俯身把名册第七行刮痕与末行新字并到一处看。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "刮痕一处、新字一行，与相册撕口、副本摹页并作一条物证链。"
    "骆鸣凑近案沿，耳朵朝房门方向转了一圈。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "这一行写的是我自己的名字。我早年进门时见过，当时只知是老爷托付的人，不知是见证人身份。"
    "傅敬堂应了声，铜烟杆在腰侧晃了一下。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "骆鸣自己就是被托付进门的孩子，人交托给老爷与周老看着长大，成年之后才入队；他守的不是家产，是名册别让人抽换。"
    "晏文昭把名册合起，封皮对齐案沿，没让人把册子带走。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "册子留在耳房，原位；补登条目落卷，原件不动。"
    "补登一段落定，白金明把药箱推到案角干燥处，开箱复点，瓶底朝里排齐。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "纱布四卷，夹板一副，药瓶五只，抗感染一份余；箱里数没动。"
    "祝明礼把路条夹从账册夹层取出，就着光翻了一遍，贴身压好。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "纸册齐，未受潮；夜排班照旧，门不留空。"
    "皇甫承宇扣上见证卷，尾尖压住包带。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "名册补登一段闭环：见证人末行，非继承，不承产，附卷待质。"
    "裴砺推开一线门缝，朝外听了一阵，回身点了下头。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "廊下没人，对街没回来过人。"
    "骆鸣蹲到门边，皮哨在掌心里掂了掂，重新叼回嘴边。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "风转北，三十步内没人走动。"
    "金诚起身，钱袋贴身收好，账串绕回腕上两圈。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "名册这一段我记下了，后头城里拍卖行那一趟，牌号怎么举，我心里有数。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "牌号停不停得住，堂上见。"
    "傅敬堂拿起铜烟杆又搁回膝上，烟锅朝左。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "老爷当年也上过一回拍卖行，那一回宅产没拍出去。"
    "晏文昭把皮筒从内袋取出，横在案上，看了一眼纸角折痕，又收回内袋。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "册子封存，明日进城，走一趟拍卖行，压住成交。"
    "天色压暗，祝明礼把名册条目逐条誊入账册，右手捏不住笔，全程左手。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "契约名次八人，末行见证人一位，前后次序都录了。"
    "皇甫承宇翻开见证卷蘸了硬笔，先录格式，再录在场人名。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "名册补登须两人以上在场，落时辰、落人名、落身份名目。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "在场：晏文昭、傅敬堂、皇甫承宇，余者在耳房内共见。"
    "他等墨干透，对齐纸角，压进夹页。"
    "傅敬堂在案侧坐下，左爪蜷着，看了一眼案上名册。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "老爷当年留这行字，就料到册子会被人翻来覆去地对；他说，见证人在，遗嘱就赖不掉。"
    "白金明挨着药箱坐下，手搭在箱盖上，铜扣朝外。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "都歇着，夜里肩别压着，有疼处喊我。"
    "裴砺把短棍换到右手，接过路条，手腕压着纸角，一笔一画签了名。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "补签落我名下。"
    "祝明礼对着光看墨迹，干了才合上夹子，贴回胸前。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "路条半程印补齐，与名册并录入册。"
    "骆鸣贴着耳房后墙走了一趟，鼻尖扫过砖缝与搁架。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "墙根无味，搁架后头有旧绳痕一道，砖缝里留着朽头，不是新勒的。"
    "祝明礼把这条方位誊进账册边角，笔尖压得很重。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "耳房取证到此：名册、刮痕、末行新字、墙根绳痕，四样都入了册。"
    "金诚听完，拨了一颗珠子，抬起下巴开了口。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "翻到这些，离那第七页还差多远。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "差多少，查到才算。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "我是怕耽搁。宅里东西翻得越细，外头买家那边压价压得越紧。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "买家不出场，只走书信号牌；金爷这话，笔录里不录情绪，只录名目。"
    "金诚抬了下眼，把话咽回去，账串在腕上转了半圈。"
    "药箱扣好，白金明站回晏文昭侧后半步的位置。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "箱里数没动，各人的伤我都记在箱单上。"
    "晏文昭点头，短杖立到身侧。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "好。移正厅，对副本。"
    "裴砺先拉开门，让众人依次出去；骆鸣最后一个离屋，回身把窗缝又听了一遍。"
    "祝明礼把耳房内的陈设又扫了一遍，铅笔在账册上记位置。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "案一，椅二，搁架贴东墙，名册压案心；位置记号都画在边角。"
    "皇甫承宇把补登前后的纸况并到一处，指腹压过纸角。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "名册纸况一致，唯第七行刮痕与末行新字为后添；此节入旁注。"
    "傅敬堂走到搁架边，左爪顺着旧书脊一道一道抹过去。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "这屋我三十年没进过，今日进来，还是老爷立宅那年的摆法。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "摆法没动，动过的只是册子上的字。"
    "裴砺在门边听完，回身把短棍立稳。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "物件没人顺走，门我看着，你们里头对仔细。"
    "骆鸣从后墙退回屋心，鼻尖朝房门偏了偏。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "走廊无味，房内旧纸味压着潮气，没有活物近过。"
    "白金明把各人脸色又记了一遍，药箱扣带勒紧一格。"
    $ vn3_focus("baijingming", "serious")  # asset-inject:focus
    baijingming "都还撑得住；有疼的现在说，别攒到对质场上。"
    "金诚在案角坐了片刻，把账串从腕上褪下搁在膝上。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "退账的事我心里有数，公共份不占，旧仆抚恤不动。"
    "晏文昭在案首坐定，短杖横在膝上，先听众人把账目报完。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "今夜轮值照旧，屋里不留空门；明日进城，短程办事，不在外宿。"
    "祝明礼把笔三枝按长短插进袖口，账册贴回胸前，边角记号朝里。"
    $ vn3_focus("zhumingli", "serious")  # asset-inject:focus
    zhumingli "耳房一段笔录成稿，名册与见证卷并录，回正厅候对副本。"
    "皇甫承宇把卷宗夹抱回臂弯，摘了手套折好塞进腰侧。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "补登条目闭环，明日随卷带上正厅。"
    "傅敬堂起身，把旧皮囊带子理了一遍，烟杆别回腰后。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "老爷等着这一页等了三十年，册子对到末行，总算有个着落。"
    "晏文昭最后看了一眼案上名册，短杖点地，转身往门口去。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "走。"
    if wire_auto:
        jump vn9_ch21
    else:
        menu:
            "白金明药箱减格，抗感染药见底留记":
                $ flag_药箱减格 = True
                jump vn9_ch21
    jump vn9_ch21

# ---------- Ch21 ----------
label vn9_ch21:
    $ vn3_bgm("confrontation", fade=0.6)
    scene bg vn9_pian_ting  # asset-inject:bg
    # CG: CG22 已按图面改挂到雪坡歇脚营地对案节拍（见前章 call vn9_cg_mount_cg22），本章拍卖行堂内不挂 CG22。
    "城中拍卖行的厅堂不大，长条案一排，案后是挂号牌的木架。"
    "窗外街声远远进来，堂内压得低，几件旧宅藏品列在案侧，编号贴着签。"
    "晏文昭进门扫过一圈厅堂，短杖点地，走到案前站定。"
    $ vn3_focus("yanwenzhao", "angry")  # asset-inject:focus
    yanwenzhao "今日只办一件：压住这批藏品的成交，宅产暂不交割。"
    "裴砺先进门，把短棍靠在腿边，人站到堂口那侧。"
    $ vn3_focus("peili", "angry")  # asset-inject:focus
    peili "门我看着，里头谁举牌我都看得见。"
    "皇甫承宇卷宗夹抱在臂弯，摘了手套，纸角对齐。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "按文书看，拍卖行一节须录：号牌、举牌次序、成交是否落槌。"
    "祝明礼把账册摊在案边，左手执笔，先腾出右手垫纸角。"
    $ vn3_focus("zhumingli", "angry")  # asset-inject:focus
    zhumingli "各位，藏品名目、编号、作价，我先照原样记。"
    "骆鸣贴着堂柱站定，鼻尖朝窗缝外动了动，耳朵扫过门口。"
    $ vn3_focus("luoming", "angry")  # asset-inject:focus
    luoming "堂内旧木味，街面无人近过门口。"
    "金诚走到案后站定，账串在腕上绕了两圈，抬手拿起槌。"
    "他是队中账串经手，今日随队到场，名义上帮着对藏品数目。"
    $ vn3_focus("jincheng", "angry")  # asset-inject:focus
    jincheng "这批藏品，外头买家早就看过价，号牌在半空举着，就等落槌。"
    "晏文昭目光扫过木架上的号牌，停在最当中那一块。"
    $ vn3_focus("yanwenzhao", "sad")  # asset-inject:focus
    yanwenzhao "谁举的牌。"
    $ vn3_focus("jincheng", "sad")  # asset-inject:focus
    jincheng "买家不出场，走号牌与递话；我只过账串，举牌的不是我。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "买家和你，是一拨人。"
    "金诚笑了一下，账串在指间转了半圈。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "说不上一拨。他们只买货，不认账，出了事不沾手；我借他们的手把账洗出去，各取各的利。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "两拨人，互相利用，谁也不替谁担。"
    "皇甫承宇把这两句录进旁注，吹干墨。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "按文书看：买家与账串经手非同党，仅互相利用；买家只买不认账，主谋借买家之手洗账。"
    "裴砺从堂口挪到案侧，短棍横在身前，盯着那块半空的号牌。"
    $ vn3_focus("peili", "sad")  # asset-inject:focus
    peili "牌子举着没落，那就还压得住。"
    "骆鸣绕到窗边，耳朵朝街面转了一圈。"
    $ vn3_focus("luoming", "sad")  # asset-inject:focus
    luoming "对街无人停留，递话的人在门外候着，没进来。"
    "皇甫承宇把号牌位置在笔录边上记了一行，吹干墨。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "买家未进场，仅走书信号牌，此节入旁证。"
    "金诚把槌提在手里，开口不紧不慢。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "价压到这份上，藏品出宅是迟早的事；诸位拦这一回，拦不下第二回。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "第一回就拦下。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "裴护卫，话别说满。拍卖有拍卖的规矩，牌子举起来，槌落下去才算数。"
    "晏文昭短杖在地上一点，上前半步。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "规矩我们懂。今日这批，文书未齐，第七页真页未取，不能成交。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "遗嘱真页未出，藏品作价缺乏凭据，成交不成立。"
    "祝明礼把两句说辞誊进账册，边角压了记号。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "抵押凭据未齐，成交一节，录为暂缓。"
    "白金明把药箱放在堂角，开箱先点数；随后他往晏文昭侧后站了半步，手搭箱扣上。"
    "晏文昭回头看了他一眼，白金明没挪步，他在，不避嫌。"
    "傅敬堂坐在堂侧旧椅上，铜烟杆横在膝上，不点火。"
    $ vn3_focus("fujingtang", "angry")  # asset-inject:focus
    fujingtang "老爷当年上拍卖，也是这么站在案前，槌举了几回，没落下去。"
    "外头递话的人又在门边探了一下，裴砺抬眼，正撞上那道目光。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "牌子还举着？"
    "骆鸣耳朵一竖，摇头。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "牌子没落，举牌的手收回去了半截。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "压住了。裴砺，牌号停住，别让它再举起来。"
    "裴砺上前一步，抬手把那块半空的号牌按停在木架上，短棍横在身前。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "牌子在这儿，谁再举，先过我。"
    "金诚握着槌的手没落下去，账串在腕上转了半圈。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "停就停，我本就是帮着对数，槌落不落，不碍我的账。"
    "皇甫承宇把这一幕录进见证卷，硬笔蘸墨，写一段吹一次。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "按文书看：号牌举在半空未落，队中当堂压住成交；拍卖中止，宅产暂不交割。"
    "祝明礼左手把条目誊满，吹掉纸屑。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "成交暂缓，藏品编号、作价、牌号位置，都入了册。"
    "堂内事暂歇，白金明提着药箱走到众人跟前，挨个复查旧伤。"
    "先看裴砺肩上背带勒过的地方，隔着衣裳按了两下。"
    $ vn3_focus("baijingming", "angry")  # asset-inject:focus
    baijingming "勒痕没消，今日少背包，包搁堂角。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "记下了。"
    "骆鸣指裂结了薄皮，递过两根指头；白金明看了一眼，递回油膏小罐。"
    $ vn3_focus("baijingming", "sad")  # asset-inject:focus
    baijingming "睡前抹，焐着手心。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "好。"
    "祝明礼右手蜷着，白金明托起翻过来对着窗光。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "三根指节僵，笔继续左手，别攥死。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "账我左手记，慢些，不误事。"
    "傅敬堂左爪旧蜷，皮下发凉；白金明按了几处，倒两粒药在他掌心。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "睡前咽，夜里疼就喊我。"
    $ vn3_focus("fujingtang", "sad")  # asset-inject:focus
    fujingtang "哎，劳您。"
    "金诚脚踝昨日崴过，白金明隔案看了看他的站姿。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "脚踝垫高歇，别盘腿坐。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "垫了。"
    "成交既压下，晏文昭把案上藏品编号又扫了一遍。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "藏品一件不出宅，编号照册，回宅再对清单。"
    "皇甫承宇扣上卷宗夹皮扣，尾尖压住包带。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "拍卖行一段闭环：号牌未落，成交中止，宅产暂不交割。"
    "骆鸣退回门边，皮哨在指间转了半圈。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "街面无味，递话的人走了，没回头。"
    "金诚把槌放回案后，钱袋贴身收好，账串绕回腕上。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "今日这一趟，钱上没短，账串也没乱。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "乱没乱，后头堂上还对。"
    "白金明把药箱上肩，箱角朝里，背带勒过旧痕，他把带子往上提了提。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "药箱上肩，谁身上有不舒服，出堂就报。"
    "傅敬堂起身，把铜烟杆别回腰后，左爪在皮囊口按了按。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "压下这一回，老爷在地下也看得见。"
    "祝明礼把账册贴回胸前，边角记号朝里。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "回宅，明日上墓园衣冠冢前对钥匙。"
    "众人离了拍卖行，沿短街往旧宅方向去，脚步声一前一后压在石板上。"
    "晏文昭把案上藏品编号又扫了一遍，短杖横在膝前。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "藏品一件不出宅，编号照册，回宅再对清单；真页未取之前，成交一律暂缓。"
    "皇甫承宇把号牌位置、举牌次序、成交状态逐项录进见证卷，硬笔蘸墨。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "买家未进场，仅走书信号牌；拍卖中止，宅产暂不交割，此节入旁证。"
    "祝明礼左手翻账册，把藏品名目、作价、牌号位置誊入新页。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "抵押凭据未齐，成交一节录为暂缓。"
    "骆鸣贴着窗边，耳朵朝街面转了一圈，鼻尖扫过门缝。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "对街无人停留，递话的人在门外候着，没进来。"
    "金诚在案角听完，账串从腕上褪下来搁在膝上，没再绕价。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "牌子没落，槌就不响；我本就是帮着对数，槌落不落不碍我的账。"
    "裴砺把那块按停的号牌又看了一眼，短棍横在身前。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "谁再举，先过我。"
    "傅敬堂坐在堂侧旧椅上，烟杆横在膝上，望着案心。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "老爷当年上拍卖，也是这么站在案前，槌举了几回，没落下去。"
    "堂上事暂歇，白金明把药箱提到堂心，逐人看过旧伤，好定谁还能留在厅里。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "裴砺，肩带勒痕深了，左右肩都换过皮；今日少背包，包搁堂角。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "记下了。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "骆鸣，指裂结了薄皮，收口；能守门边，睡前抹油膏焐手心。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "好。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "明礼，右手三根指节僵，笔换左手；写慢些，别攥死。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "能记，左手执笔，不误事。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "傅老，左爪旧蜷，皮下发凉；久坐靠里侧，药睡前咽。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "哎，劳您。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "金爷，脚踝昨日崴的那边，垫高歇着，别盘腿。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "垫了。"
    "白金明合上箱盖，掌根压了压。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "八人伤情在册：五人处置旧伤，三人需久坐歇养，无一人要退堂。"
    "祝明礼把账册翻到随身物件一页，逐项对过，缺件单列。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "账册一，路条夹一，笔三枝；藏品编号签一摞，压在案心。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "钱袋一，账串一，绳结两道，齐。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "药箱一，夹板一副，纱布四卷，药瓶五只，抗感染一份余。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "旧皮囊一，烟杆一，旧笔一，齐。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "皮哨一，辨味小本一，麻绳一卷。"
    "皇甫承宇把卷宗夹移到胸前，摘了手套折好塞进腰侧。"
    $ vn3_focus("huangfuchengyu", "angry")  # asset-inject:focus
    huangfuchengyu "见证卷一，夹页按角对齐；见证人两名：明礼记方位，我录文书。"
    "裴砺短棍立在腿边，回身补了一句。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "短棍一，帆布包一，包里全是文书，无随身补给。"
    "祝明礼铅笔在缺件一栏点了个空框。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "无缺件；指印待落卷时按，厅内先录口述。"
    "皇甫承宇摘了手套，把见证格式讲了一遍，尾尖压住包带。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "拍卖行一节落卷：先落时辰，再落在场八人名，最后落号牌、举牌次序、成交状态。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "见证人两名，旁注不计入名次；堂供押指印，画押留待对册。"
    "祝明礼把格式条目誊进账册边角，左手压着纸角。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "时辰、人名、名目三栏我都留了空格，回卷补字。"
    "傅敬堂在旁听着，左爪把皮囊带子攥了攥。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "老爷当年上拍卖，见证也是两名，一名记方位，一名录文书。"
    "晏文昭短杖头在地上一点，点头。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "照旧例办。"
    "裴砺退到堂口，短棍横在身前，先看门缝再看街面。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "门我守，外头街上没人近过；门缝留半寸，不透光。"
    "骆鸣贴着窗边又走了一趟，鼻尖扫过堂门与号牌架。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "堂内旧木味，街面无味；递话的人在门外候着，没进来。"
    "金诚在案角听完，账串从腕上褪下来搁在膝上，没往堂口挪。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "我在厅里候着，不离座。"
    "傅敬堂坐回堂侧旧椅，烟杆横在膝上，没起身。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "我也在厅里等，后头的话听完再走。"
    "晏文昭看了两人一眼，没勉强。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "留下的人守堂口，其余对藏品编号；对完回卷。"
    "成交既压下，白金明把药箱推到堂角最近的位置，箱盖虚掩留一条缝。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "药箱在这儿，半夜谁要用，拿完报我一声。"
    "祝明礼把路条夹从账册夹层取出，就着光翻了一遍，贴身压好。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "纸册齐，未受潮；回宅夜排班照旧，门不留空。"
    "皇甫承宇把见证卷扣好，尾尖压住包带。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "拍卖行一段闭环：号牌未落，成交中止，宅产暂不交割。"
    "裴砺把门缝又压紧一格，回身点头。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "后半夜我守头班，骆鸣轮换。"
    "晏文昭把皮筒从内袋取出，搁在膝上，看了一眼纸角折痕，又放回去。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "各自安置，灯别灭透；明日上墓园衣冠冢前对钥匙。"
    "傅敬堂把铜烟杆从膝上拿起又放下，烟锅朝左。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "老爷当年压下这一回，也是这么守到天亮。"
    "祝明礼把案上藏品编号逐一念出，左手翻账册对照。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "藏品编号七件，与册上名目相合；号牌三块，举在半空未落。"
    "皇甫承宇将号牌位置、举牌次序、落槌状态逐项录进见证卷。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "买家未进场，仅走书信号牌；此节入旁证，不作成交凭据。"
    "骆鸣绕到号牌架边，鼻尖扫过木架与牌面。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "木架旧味，牌面没有新指印；对街无人停留。"
    "傅敬堂在堂侧扫过这一屋子藏品，烟杆在指间转了半圈。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "老爷当年上拍卖，槌举了几回没落下去；今日也是一样，牌子压在架上。"
    "晏文昭短杖头点了点案心。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "藏品一件不出宅，编号照册，回宅再对清单；真页未取之前，成交一律暂缓。"
    "裴砺在堂口又听了一轮，回身把短棍换到左手。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "街上无人跟，巷口两棵老树后头也没人藏；门留半寸。"
    "骆鸣贴着门边蹲下，耳朵贴住门框，皮哨含在嘴边。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "风转东南，三十步内没人走动；有活物我先报方位。"
    "金诚把钱袋绳结又数了两遍，抬头笑了一下。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "牌子没落，槌就不响；今日这一趟，钱上没短，账串也没乱。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "乱没乱，后头堂上还对。"
    "白金明在堂角把药箱扣带勒紧一格，扫过众人脸色。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "都还撑得住；有不对劲现在说，别攒到回程。"
    "祝明礼把笔录夹与路条夹各包了一层油布，四角对齐。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "纸先于东西，潮气进不了纸页，回宅才好复验。"
    "回程前，白金明把药箱重新扣好，箱底朝外反背，绑带往上提了提。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "药箱上肩，各人脚上绑腿先拍泥；湿着回宅，脚要烂。"
    "裴砺把傅敬堂的旧皮囊搭到自己肩上，空手让傅老先走。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "傅老，慢些，我压后队。"
    "骆鸣走回队前，皮哨在指间转了半圈，又叼回嘴边。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "来路无味，回宅的道干净；换班到宅门再交。"
    "皇甫承宇扣好见证卷，尾尖压住包带。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "堂内一段闭环，回宅归档，不另起新卷。"
    "晏文昭最后望了一眼堂外街面，把皮筒从内袋取出，看了一眼纸角折痕，又放回去。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "痕迹记下，人回宅。明日墓园对钥匙。"
    "众人离了拍卖行，顺短街往旧宅走，脚步声一前一后压在石板上。"
    "祝明礼把笔三枝按长短插进袖口，账册贴回胸前，边角记号朝里。"
    $ vn3_focus("zhumingli", "serious")  # asset-inject:focus
    zhumingli "拍卖行一段笔录成稿，藏品编号与号牌并录，回宅候对清单。"
    "皇甫承宇把卷宗夹抱回臂弯，摘了手套折好塞进腰侧。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "压价条目闭环，明日随卷带上墓园。"
    "傅敬堂起身，把旧皮囊带子理了一遍，烟杆别回腰后。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "宅子留着，东西一件不出，这就对得起老爷当年的托付。"
    "晏文昭最后看了一眼案心号牌，短杖点地，转身往门口去。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "走。"
    "祝明礼把账册边角记号又对一遍，买家与主谋两拨人各占一栏，互不相混。"
    $ vn3_focus("zhumingli", "serious")  # asset-inject:focus
    zhumingli "笔录成稿，无缺字；纸册随身，不搁案边。"
    "骆鸣在廊口最后辨了一遍来路，皮哨贴回领口。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "廊下无味，道上无新踩痕；可以回堂。"
    "白金明背起药箱，箱角朝里，回头看了一眼堂中。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "药箱上肩，各人跟紧；回堂先复点，再排班。"
    if wire_auto:
        jump vn9_ch21_a
    else:
        menu:
            "伤情复查，各人旧伤入箱单":
                jump vn9_ch21_a
    jump vn9_ch22

label vn9_ch21_a:
    $ flag_伤情排序 = True
    jump vn9_ch22

label vn9_ch21_b:
    jump vn9_ch22

label vn9_ch21_c:
    jump vn9_ch22

# ---------- Ch22 ----------
label vn9_ch22:
    $ vn3_bgm("emotional")
    scene bg vn9_ce_men_wai_yuan_lu  # asset-inject:bg
    # CG: CG23（相符 · 照挂）
    if flag_伤情排序:
        "伤情在前一日已按轻重排过，重伤先留宅休养；墓前一众步履从容，分队有序。"
    else:
        "两名带伤者硬撑着跟上山，碑前站定先靠墙缓了一息。"
    "坡地墓园，旧主衣冠冢立在碑座上，碑前一方平整石台。"
    "台上先摆了六枚钥匙，排成一列，铜色发暗，编号刻在匙柄。"
    "第七枚的位置空着，石台正中那道匙印还在。"
    "晏文昭走到碑前，短杖点地，先看六枚钥匙，再看空位。"
    $ vn3_focus("yanwenzhao", "angry")  # asset-inject:focus
    yanwenzhao "六枚归位，第七枚还在宅里夹层线索上。"
    "傅敬堂在碑侧站定，左爪顺着碑座抹了一遍，铜烟杆横在腰后。"
    $ vn3_focus("fujingtang", "angry")  # asset-inject:focus
    fujingtang "三十年前老爷封宅，七枚钥匙分开七处库房，第七枚留了封印。"
    $ vn3_focus("fujingtang", "sad")  # asset-inject:focus
    fujingtang "碑前这个空位，对的就是棺室干灰里那串脚印。"
    "祝明礼把账册贴在胸前，先把六枚钥匙的编号逐一记下。"
    $ vn3_focus("zhumingli", "angry")  # asset-inject:focus
    zhumingli "各位，钥匙六枚，编号一至六，列于碑前石台；第七枚缺位。"
    "皇甫承宇卷宗夹抱在臂弯，摘了手套，纸角对齐。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "按文书看，衣冠冢前归位一节，须录钥匙数目、空位方位、对应脚印。"
    "骆鸣贴着碑前步道站定，鼻尖朝墓园方向动了动，耳朵扫过坡上。"
    $ vn3_focus("luoming", "angry")  # asset-inject:focus
    luoming "坡上无味，旧土压着落叶，香灰是前日拜祭留下的。"
    "白金明从药箱侧袋取出一枚旧钥，双手捧到碑前石台。"
    call vn9_cg_mount_cg23  # CG 挂载: cg23
    "匙柄磨平，编号与前六枚同式，正是第七枚。"
    $ vn3_focus("baijingming", "angry")  # asset-inject:focus
    baijingming "第七枚，在书房封缄里取到的，我一直收在药箱侧袋。"
    "他把钥匙放在石台正中那道匙印上，手收回，没多停。"
    "晏文昭看着那枚钥匙落位，短杖头在石沿碰了一下。"
    $ vn3_focus("yanwenzhao", "sad")  # asset-inject:focus
    yanwenzhao "七枚齐了。"
    "傅敬堂低头看石台，左爪在皮囊口上按了按。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "钥匙归位，棺室那串脚印也对上了——有人近过棺室，踩的正是这条线。"
    "皇甫承宇把第七枚钥匙的来路录进见证卷，硬笔蘸墨。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "第七枚钥匙由队医携至碑前，与前六枚同式，编号相合。"
    "皇甫承宇另起一行，把封藏点补录进见证卷，编号只写代号。"
    $ vn3_focus("huangfuchengyu", "angry")  # asset-inject:focus
    huangfuchengyu "封藏点补录入卷，编号记「柒·副」；实数不落卷，留后手。"
    "祝明礼照代号誊入账册边角，不写封藏实数。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "第七枚封藏点已录，编号「柒·副」，实数留待后章。"
    "祝明礼把钥匙数目补进账册，边角压了个记号。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "七枚钥匙齐，空位补实，脚印线索并录。"
    "裴砺守在墓园道口，短棍立在身侧，脊背挡住坡下来的风。"
    $ vn3_focus("peili", "angry")  # asset-inject:focus
    peili "道口没人跟，风从北来，各位说话压着声。"
    "骆鸣绕到碑后，耳朵贴住领口，头忽然偏了一侧。"
    $ vn3_focus("luoming", "sad")  # asset-inject:focus
    luoming "不对，气味是风带回来的，源在北，我先前报成东了。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "风向更正：源在北，三百步外下坡，原记北线作废一笔。"
    "皇甫承宇把这处更正录在旁注，吹干墨。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "折返更正不计误报，笔录只记更正后一线。"
    "金诚靠在碑座另一侧，钱袋贴身收好，账串从腕上褪下来。"
    $ vn3_focus("jincheng", "angry")  # asset-inject:focus
    jincheng "墓园这一趟，不花脚钱，回去清单还得对。"
    $ vn3_focus("peili", "sad")  # asset-inject:focus
    peili "对清单归对清单，别又绕到藏品价上。"
    "白金明把药箱搁在碑旁平石上，开箱先点纱布卷。"
    $ vn3_focus("baijingming", "sad")  # asset-inject:focus
    baijingming "纱布四卷，夹板一副，药瓶五只，抗感染一份，没动。"
    "他扫了一眼众人的气色，记在箱单上。"
    "众人在碑前站成半圈，风从坡上压下来，把衣角吹得贴住腿侧。"
    "晏文昭低头看了一眼石台七枚钥匙，又看向身边的白金明。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "真页取出来之后，队伍就要散了。"
    "白金明正扣药箱的手停了一息，抬眼。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "嗯。契约满了，各人按酬份领应得的，路分两头。"
    "晏文昭短杖在石面上一抵，声音压得低。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "我以为你会随队走。"
    "白金明手在箱扣上停了一息，重新搭回去。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "走不走，等第七页读完再说。药箱我一直背着，伤我看住了，旁的不急在这一句。"
    "晏文昭点头，没再追问；两人之间隔着半步，谁都没把话说满。"
    "风掠过碑前，七枚钥匙在台上齐齐排着，铜色慢慢沉进暮色里。"
    "傅敬堂望着碑座，烟杆抵在掌心没动。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "老爷当年留宅，也是盼着人别散干净。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "托付托付，托到最后，是看人肯不肯留下。"
    "祝明礼把墓园一段条目逐条誊进账册，右手捏不住笔，全程左手。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "钥匙七枚，空位补实，脚印对应，风向更正一处，都录了。"
    "皇甫承宇翻开见证卷，把衣冠冢前的在场人名逐一落了格式。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "此节两人以上在场：晏文昭、白金明、傅敬堂，余者道口共见。"
    "他吹干墨，纸角对齐，压进见证卷夹页。"
    "伤情复查，白金明走到众人跟前，先看裴砺肩上勒痕。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "勒痕没消，回宅少背包，包搁堂角。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "记下了。"
    "骆鸣指裂结了薄皮，递过两根指头；白金明看了一眼，递回油膏小罐。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "睡前抹，焐着手心。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "好。"
    "祝明礼右手蜷着，白金明托起翻过来对着光。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "三根指节僵，笔继续左手，别攥死。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "账我左手记，不误事。"
    "傅敬堂左爪旧蜷，白金明按了几处，倒两粒药在他掌心。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "睡前咽，夜里疼就喊我。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "哎，劳您。"
    "天色压暗，晏文昭把皮筒从内袋取出，看了一眼纸角折痕，又放回去。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "回宅。今夜夜搜书房与走廊，夹层门要盯住。"
    "裴砺把门道口的方向又看了一遍，回身点头。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "回宅我落门闩，骆鸣关灯，合围布控。"
    "骆鸣把辨味小本塞回领口，皮哨在掌心掂了掂。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "坡上无味，回程道干净。"
    "金诚把账串挂回腕上，钱袋按进衣襟。"
    $ vn3_focus("jincheng", "sad")  # asset-inject:focus
    jincheng "墓园看完，回去接着翻册子。"
    "皇甫承宇扣上卷宗夹皮扣，尾尖压住包带。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "衣冠冢一段闭环：七钥归位，脚印对应，去留悬而未提散。"
    "白金明背起药箱，箱角朝里，经过晏文昭身侧时停了半步。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "夜里有动静先喊我，药箱在堂角。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "好。"
    "众人沿旧仆小道往旧宅回，暮色一层层压下来，碑前七枚钥匙留在台上。"
    "祝明礼把墓园一段条目逐条誊入账册，右手捏不住笔，全程左手。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "钥匙七枚，空位补实，脚印对应，风向更正一处，都录了。"
    "皇甫承宇把衣冠冢前在场人名逐一落了格式，吹干墨，纸角对齐。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "此节两人以上在场：晏文昭、白金明、傅敬堂，余者道口共见。"
    "骆鸣绕到碑后，耳朵贴住领口，又辨了一遍坡上气味。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "香灰新，压在旧灰上头，不超过两日；碑前脚印两层，旧层风化，新层到两日为止。"
    "傅敬堂望着碑座，左爪顺着石面抹过一道旧缝。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "老爷当年留宅，也是盼着人别散干净；托付托付，托到最后是看人肯不肯留下。"
    "金诚靠在碑座另一侧，钱袋贴身收好，账串挂回腕上。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "墓园这一趟不花脚钱，回去清单还得对。"
    "裴砺守在墓园道口，短棍靠在身侧，脊背挡住坡风。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "道口没人跟，风从北来，各位说话压着声。"
    "白金明在碑旁平石上放好药箱，开箱先点纱布卷，瓶底朝里排齐。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "纱布四卷，夹板一副，药五只，抗感染一份，没动。"
    "碑前事暂歇，白金明把药箱搁在平石上，逐人看过旧伤，好定谁还能跟到底。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "裴砺，肩带勒痕深了，左右肩都换过皮；今日少背包，包搁石边。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "记下了。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "骆鸣，指裂结了薄皮，收口；能守道口，睡前抹油膏焐手心。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "好。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "明礼，右手三根指节僵，笔换左手；写慢些，别攥死。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "能记，左手执笔，不误事。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "傅老，左爪旧蜷，皮下发凉；脚步慢些，湿石不靠里侧。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "哎，我走稳。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "金爷，脚踝昨日崴的那边，垫高歇着，别盘腿。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "垫了。"
    "白金明合上箱盖，掌根压了压。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "八人伤情在册：五人处置旧伤，三人需久坐歇养，无一人要留坡上。"
    "祝明礼把账册翻到随身物件一页，逐项对过，缺件单列。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "账册一，路条夹一，笔三枝；钥匙七枚，列于碑前石台。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "钱袋一，账串一，绳结两道，齐。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "药箱一，夹板一副，纱布四卷，药瓶五只，抗感染一份余。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "旧皮囊一，烟杆一，旧笔一，齐。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "皮哨一，辨味小本一，麻绳一卷。"
    "皇甫承宇把卷宗夹移到胸前，摘了手套折好塞进腰侧。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "见证卷一，夹页按角对齐；见证人两名：明礼记方位，我录文书。"
    "裴砺短棍立在腿边，回身补了一句。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "短棍一，帆布包一，包里全是文书，无随身补给。"
    "祝明礼铅笔在缺件一栏点了个空框。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "无缺件；指印待回宅按，坡上只录口述。"
    "皇甫承宇摘了手套，把见证格式讲了一遍，尾尖压住包带。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "碑前一节落卷：先落时辰，再落在场八人名，最后落钥匙数目与空位对应脚印。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "见证人两名，旁注不计入名次；碑供押指印，画押留待对册。"
    "祝明礼把格式条目誊进账册边角，左手压着纸角。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "时辰、人名、名目三栏我都留了空格，回卷补字。"
    "傅敬堂在旁听着，左爪把皮囊带子攥了攥。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "老爷当年上墓园，见证也是两名，一名记方位，一名录文书。"
    "晏文昭短杖头在石沿点了一下，点头。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "照旧例办。"
    "裴砺退到墓园道口，短棍横在身前，先看来路再看坡上。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "道口没人跟，风从北来；道边老树后头也没人藏。"
    "骆鸣贴着碑前又走了一趟，鼻尖扫过落叶与碑根。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "两侧无味，只有湿土枯叶；碑前花扣边上，没有活物近过。"
    "金诚在坡下踱了半步，账串碰在石沿上响了一声，没往碑前再走。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "我在这儿候着，不上碑前。"
    "傅敬堂在旧碑旁站定，回头望了一眼坡顶凹口，脚步没跟上去。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "我也在这儿等，碑前就不去了。"
    "晏文昭看了两人一眼，没勉强。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "留下的人守道口，其余对痕迹；看完就回。"
    "回程前，白金明把药箱重新扣好，箱底朝外反背，绑带往上提了提。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "药箱上肩，各人脚上绑腿先拍泥；湿着回宅，脚要烂。"
    "裴砺把傅敬堂的旧皮囊搭到自己肩上，空手让傅老先走。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "傅老，慢些，石滑；我压后队。"
    "骆鸣走回队前，皮哨在指间转了半圈，又叼回嘴边。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "来路无味，回宅的道干净；换班到宅门再交。"
    "皇甫承宇把见证卷扣好，尾尖压住包带。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "碑前一段闭环，回宅归档，不另起新卷。"
    "晏文昭最后望了一眼坡顶凹口，把皮筒从内袋取出，看了一眼纸角折痕，又放回去。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "钥匙归位，人回宅。今夜夜搜书房与走廊。"
    "祝明礼把墓园条目逐条誊进账册，右手使不上劲，全程用左手。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "钥匙七枚，空位补实，脚印对应，风向更正一处，都录了。"
    "皇甫承宇把碑前在场人名逐一落了格式，吹干墨，纸角对齐。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "此节两人以上在场：晏文昭、白金明、傅敬堂，余者道口共见。"
    "骆鸣绕到碑后，耳朵贴住领口，坡上的气味又辨了一遍。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "碑前花扣边上没有新踩的足印，旧层风化，新层到两日为止。"
    "傅敬堂望着碑座，左爪沿石面抹过那道旧缝。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "老爷当年留宅，也是盼着人别散干净；托付托付，托到最后是看人肯不肯留下。"
    "金诚靠到碑座另一侧，钱袋贴身收好，账串挂回腕上。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "墓园这一趟不花脚钱，回去清单还得对。"
    "裴砺守在墓园道口，短棍立着，脊背挡住坡下来的风。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "道口没人跟，风从北来，各位说话压着声。"
    "白金明把药箱放上碑旁平石，开箱先点纱布卷，瓶底朝里排齐。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "纱布四卷，夹板一副，药五只，抗感染一份，没动。"
    "祝明礼把路条夹从账册夹层取出，就着光翻了一遍，贴身压好。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "纸册齐，未受潮；回宅夜排班照旧，门不留空。"
    "皇甫承宇把碑前钥匙编号与名册末行并到一处核对，纸角对齐。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "钥匙七枚与名册七行相合，见证卷另附封藏点代号「柒·副」。"
    "裴砺在道口把前后班次对了一遍，短棍换到右手。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "出坡时我压前，回程我压后；骆鸣头前辨味，傅老走里侧。"
    "白金明扫过众人脸色，把药箱扣带又勒紧一格。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "都还撑得住；有疼的路上说，别攒到回宅。"
    "金诚最后一个从坡下起身，拍了拍衣摆，账串挂回腕上。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "走就走，回程清单我回堂里再对。"
    "晏文昭在道口站定，把人数又点了一遍，八人一个不少。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "回宅。"
    "傅敬堂在碑前又站了片刻，左爪扶着碑座石沿。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "老爷封宅那几年，这碑前的花断过一阵；今日有人留了一枝没谢的，是什么来路，册子上没写。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "来路不录，先记三样物证。"
    "皇甫承宇把这一句录进旁注，吹干墨。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "拜祭人身份留白，不入证词，仅存照。"
    "骆鸣蹲下身，把旧扣翻过来对着光看了一眼，又放回原处。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "扣眼有线头，线色旧，不是新缝的；花茎口折得齐，摘的人手法轻。"
    "祝明礼把三样物证的位置、形貌誊入账册边角，左手压着纸角。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "新土一撮、未谢之花一枝、旧扣一枚，原状留在碑前，不取件。"
    "白金明把药箱带往上提了提，扫过众人脚上绑腿。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "绑腿沾湿的先拍一拍，湿着回宅，脚要烂；药箱反背，磕不碎。"
    "裴砺把道口最后一遍看过，回身点头。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "道上干净，可以走。"
    "祝明礼把笔三枝按长短插进袖口，账册贴回胸前，边角记号朝里。"
    $ vn3_focus("zhumingli", "serious")  # asset-inject:focus
    zhumingli "碑前一段笔录成稿，钥匙七枚与物证三样并录，回宅候夜搜。"
    "皇甫承宇扣好见证卷，尾尖压住包带。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "封藏点代号「柒·副」附卷，实数留待后章补录。"
    "傅敬堂最后望了一眼碑前石台，七枚钥匙在台上齐齐排着。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "钥匙凑齐了，老爷那一页也就快见着了。"
    "白金明反背药箱到胸前，箱底朝外，走得稳当。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "药箱上肩，各人跟紧，回宅再复点。"
    "晏文昭最后看了一眼坡顶，短杖点地，转身领队伍往回走。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "走。"
    "祝明礼把账册边角记号又对一遍，钥匙编号、物证三样、封藏代号各占一栏。"
    $ vn3_focus("zhumingli", "serious")  # asset-inject:focus
    zhumingli "碑前笔录三栏齐了，无缺字；回宅候夜搜，纸册随身不搁石上。"
    "骆鸣在道口最后辨了一遍来路，皮哨贴回领口。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "道上无味，旧仆小道无新踩痕；可以回宅。"
    "白金明背起药箱，箱角朝里，回头看了一眼碑前石台。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "药箱上肩，各人绑腿拍干；回宅先复点，再排班。"
    "祝明礼三枝笔按长短插进袖口，账册贴回胸前，边角记号朝里。"
    $ vn3_focus("zhumingli", "serious")  # asset-inject:focus
    zhumingli "碑前笔录三栏齐了，封藏代号「柒·副」附卷；回宅候夜搜。"
    "皇甫承宇把在场人名与名册末行并到一处核对，骑缝对齐。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "此节八人在册，见证卷附钥匙编号与物证三样。"
    "裴砺在道口对完前后班次，短棍换到右手。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "回程我压后，骆鸣头前辨味；傅老走里侧，金爷道口候着。"
    if wire_auto:
        jump vn9_ch22_a
    else:
        menu:
            "卷宗夹与路条夹做防湿包裹":
                jump vn9_ch22_b
    jump vn9_ch23

label vn9_ch22_a:
    jump vn9_ch23

label vn9_ch22_b:
    $ flag_辎重防水 = True
    jump vn9_ch23

label vn9_ch22_c:
    jump vn9_ch23

# ---------- Ch23 ----------
label vn9_ch23:
    $ vn3_bgm("day", fade=0.6)
    scene bg vn9_er_lou_zou_lang  # asset-inject:bg
    # CG: CG24（相符 · 照挂）
    "回宅已是入夜，书房与走廊一线只留了廊下一盏灯。"
    "走廊尽头压着一团黑，墙皮剥落，砖缝里渗着潮气。"
    call vn9_cg_mount_cg24  # CG 挂载: cg24
    "晏文昭立在廊心，短杖点地，把走廊两头看了一遍。"
    $ vn3_focus("yanwenzhao", "angry")  # asset-inject:focus
    yanwenzhao "今夜夜搜书房与走廊，夹层门盯住，谁都别单独靠近。"
    "裴砺先到门边，把短棍横在身前，回身看了一眼走廊两头。"
    $ vn3_focus("peili", "angry")  # asset-inject:focus
    peili "门我落闩，骆鸣关灯，其余人按位次布在廊心。"
    "骆鸣贴着墙根走了一趟，鼻尖朝书房方向动了动，耳朵扫过尽头那团黑。"
    $ vn3_focus("luoming", "angry")  # asset-inject:focus
    luoming "走廊无味，旧灰压着潮气，夹层方向没有活物近过。"
    "祝明礼把账册贴在胸前，左手按着册角，先在廊柱边站定。"
    $ vn3_focus("zhumingli", "angry")  # asset-inject:focus
    zhumingli "各位，夜搜一段，位置与动静我先记。"
    "皇甫承宇卷宗夹抱在臂弯，摘了手套，纸角对齐。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "按文书看，夜搜布控须录：门闩、灯烛、夹层门状态，逐项落记。"
    "白金明把药箱放在廊心干燥处，膝压住箱盖，先点数。"
    $ vn3_focus("baijingming", "angry")  # asset-inject:focus
    baijingming "纱布四卷，夹板一副，药瓶五只，抗感染一份，箱里数没动。"
    "裴砺走到正门，门闩推到底，再晃了晃门板。"
    $ vn3_focus("peili", "sad")  # asset-inject:focus
    peili "门闩落了，外头推不开。"
    "他退回门框里站定，脊背挡住门缝那面，短棍立在腿边。"
    "骆鸣抬手把廊下那盏灯压到最低，灯罩拢住，光只照着廊心一圈。"
    $ vn3_focus("luoming", "sad")  # asset-inject:focus
    luoming "灯压暗，夹层那头看不见这边。"
    "他退回墙边，皮哨从领口取下，叼在嘴边没吹。"
    "晏文昭目光顺着走廊推到尽头，短杖头在地上一点。"
    $ vn3_focus("yanwenzhao", "sad")  # asset-inject:focus
    yanwenzhao "合围。裴砺守门，骆鸣盯夹层，明礼贴柱，先生录卷。"
    "祝明礼应了一声，把账册摊到膝上，铅笔夹在左手指缝。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "布控位次落了：门、灯、夹层、廊心，四处。"
    "傅敬堂坐在廊侧旧椅上，铜烟杆横在膝上，不点火，左爪搭在皮囊口。"
    $ vn3_focus("fujingtang", "angry")  # asset-inject:focus
    fujingtang "这条走廊我走过三十年，哪块砖松，哪道缝窄，我记得。"
    "金诚靠在另一根廊柱边，账串撸上撸下拨了两颗，眼睛扫过夹层方向。"
    $ vn3_focus("jincheng", "angry")  # asset-inject:focus
    jincheng "夜搜归夜搜，别碰坏了案上藏品，赔起来又是一笔。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "少算一步是一步。"
    "骆鸣忽然抬爪，止住要往前的人。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "夹层门，从里头反锁了。"
    "众人顺着他的目光看过去：书房后墙那道夹层门，门闩横在里头，门缝里没有光。"
    "裴砺几步凑到门边，短棍抵住门框，试了试力道。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "闩是从里头插上的，外头开不了。"
    "晏文昭走到门前，短杖尖点了点门缝。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "断电那夜有人翻过夹层，今夜门又从里头锁上。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "里头要么藏着人，要么藏着东西。"
    "皇甫承宇把夹层门状态录进见证卷，硬笔悬着不落。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "内反锁一节须注明：门内无人应声，门缝无光，留待明日棺室并查。"
    "傅敬堂起身，慢慢走到门边，左爪贴着砖缝摸过去。"
    $ vn3_focus("fujingtang", "sad")  # asset-inject:focus
    fujingtang "这道门，老爷当年封的是夹层，放的是旧档。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "夹层底还有一处空，我没进去过。"
    "祝明礼把方位记进账册边角，铅笔压了个记号。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "夹层门内反锁，门缝无光，位置在书房后墙。"
    "骆鸣贴着夹层门又听了一阵，耳朵贴住领口。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "里头没脚步，没呼吸，纸味旧，压着一层浮灰。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "不是今夜刚进去的人。"
    "晏文昭点头，退开半步，不叫人破门。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "门锁着，先不动它。明日先下棺室夹层，取真页。"
    "白金明从药箱边起身，往晏文昭侧后站了半步，手搭箱扣上。"
    "案前一时无话，他就站在那个位置，目光在门与廊柱之间扫了一遍。"
    "金诚在柱后听完，拨了一颗珠子。"
    $ vn3_focus("jincheng", "sad")  # asset-inject:focus
    jincheng "门里若真藏着东西，明日开了，账上又得多一笔名目。"
    $ vn3_focus("huangfuchengyu", "angry")  # asset-inject:focus
    huangfuchengyu "名目入卷，不折算别项。"
    "裴砺回到门框里，把门缝留成半寸，自己守住门口。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "后半夜我守头班，骆鸣轮换。"
    "骆鸣蹲到门边，皮哨含在嘴边，耳朵仍朝夹层方向。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "风转北，廊下静，有动静我先报。"
    "布控暂歇，白金明提着药箱走到众人跟前，挨个看旧伤。"
    "先看裴砺肩上背带勒过的地方，隔着衣裳按了两下。"
    $ vn3_focus("baijingming", "sad")  # asset-inject:focus
    baijingming "勒痕没消，今夜少背包，包搁廊心。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "记下了。"
    "骆鸣指裂结了薄皮，递过两根指头；白金明看了一眼，递回油膏小罐。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "睡前抹，焐着手心。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "好。"
    "祝明礼右手蜷着，白金明托起翻过来对着廊光。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "三根指节僵，笔继续左手，别攥死。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "账我左手记，慢些，不误事。"
    "傅敬堂左爪旧蜷，皮下发凉；白金明按了几处，倒两粒药在他掌心。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "睡前咽，夜里疼就喊我。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "哎，劳您。"
    "金诚脚踝昨日崴过，白金明隔柱看了看他的站姿。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "脚踝垫高歇，别盘腿坐。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "垫了。"
    "皇甫承宇把夜搜一段逐条录完，吹干墨，纸角对齐压进夹页。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "今夜布控：门闩落、灯压低、夹层门内反锁，余者无异常。"
    "祝明礼把账册合上，贴回胸前，边角记号朝里。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "夜搜条目齐了，明日下棺室夹层。"
    "傅敬堂坐回旧椅，烟杆在膝上转了半圈，烟锅朝左。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "老爷当年封宅，夜里也这么守过一回，守到天亮，夹层门没开。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "这一回门要开。"
    "晏文昭把皮筒从内袋取出，搁在膝上，看了一眼纸角折痕，又放回去。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "各自安置，轮值排好，灯别灭透。"
    "裴砺把门闩又压紧一格，回身点头。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "门稳着，后半夜我盯着。"
    "白金明把药箱推到廊心最近的位置，箱盖虚掩留一条缝。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "都歇着，夜里肩别压着，有疼处喊我。"
    "走廊尽头那团黑压着，廊心一圈光稳稳拢着，烛芯结了个花，没人去剪。"
    "皇甫承宇把夜搜布控逐项录进见证卷，硬笔悬着不落。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "布控须录：门闩、灯烛、夹层门状态，逐项落记；门内无人应声，门缝无光。"
    "祝明礼左手翻账册，把门、灯、夹层、廊心四处位置誊入新页。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "布控位次落了，夹层门内反锁，位置在书房后墙。"
    "骆鸣贴着夹层门又听了一阵，耳朵贴住领口，皮哨含在嘴边。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "里头没脚步，没呼吸，纸味旧，压着一层浮灰；不是今夜刚进去的人。"
    "傅敬堂走到门边，左爪贴着砖缝摸过一道旧刻痕。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "这道门老爷当年封的是夹层，放的旧档；龛底还有一处空，我没进去过。"
    "金诚靠到另一根廊柱边，账串撸下两颗，眼睛扫过夹层方向。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "门里若真藏着东西，明日开了，账上又得多一笔名目。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "名目入卷，不折算别项。"
    "裴砺回到门框里，把门缝留成半寸，短棍立在腿边。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "后半夜我守头班，骆鸣轮换。"
    "白金明将药箱推到廊心干燥处，膝压住箱盖，先点数。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "纱布四卷，夹板一副，药五只，抗感染一份，箱里数没动。"
    "夜搜暂歇，白金明把药箱提到廊心，逐人看过旧伤，好定谁还能守到后半夜。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "裴砺，肩带勒痕深了，左右肩都换过皮；今夜少背包，包搁廊心。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "记下了。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "骆鸣，指裂结了薄皮，收口；能守门边，睡前抹油膏焐手心。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "好。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "明礼，右手三根指节僵，笔换左手；写慢些，别攥死。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "能记，左手执笔，不误事。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "傅老，左爪旧蜷，皮下发凉；久坐靠里侧，药睡前咽。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "哎，劳您。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "金爷，脚踝昨日崴的那边，垫高歇着，别盘腿。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "垫了。"
    "白金明合上箱盖，掌根压了压。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "八人伤情在册：五人处置旧伤，三人需久坐歇养，无一人要退廊。"
    "祝明礼翻到账册随身物件一页，逐项对过，缺件单列。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "账册一，路条夹一，笔三枝；夹层门状态一处，记在案边。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "钱袋一，账串一，绳结两道，齐。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "药箱一，夹板一副，纱布四卷，药瓶五只，抗感染一份余。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "旧皮囊一，烟杆一，旧笔一，齐。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "皮哨一，辨味小本一，麻绳一卷。"
    "皇甫承宇把卷宗夹移到胸前，摘了手套折好塞进腰侧。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "见证卷一，夹页按角对齐；见证人两名：明礼记方位，我录文书。"
    "裴砺短棍立在腿边，回身补了一句。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "短棍一，帆布包一，包里全是文书，无随身补给。"
    "祝明礼铅笔在缺件一栏点了个空框。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "无缺件；指印待落卷时按，廊上先录口述。"
    "皇甫承宇摘了手套，把见证格式讲了一遍，尾尖压住包带。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "夜搜布控落卷：先落时辰，再落在场八人名，最后落门闩、灯烛、夹层门状态。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "见证人两名，旁注不计入名次；夜搜录供押指印，画押留待对册。"
    "祝明礼把格式条目誊进账册边角，左手压着纸角。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "时辰、人名、名目三栏我都留了空格，回卷补字。"
    "傅敬堂在旁听着，左爪把皮囊带子攥了攥。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "老爷当年守宅夜，见证也是两名，一名记方位，一名录文书。"
    "晏文昭短杖头在地上一点，点头。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "照旧例办。"
    "裴砺退到宅门侧，短棍横在身前，先看廊下再看门口。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "廊下灯一盏，门闩落了；门缝半寸不透光，外头没人贴门听。"
    "骆鸣贴着书房门口又走了一趟，鼻尖扫过门缝与廊柱根。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "书房无味，廊下只有旧木与灯油；夹层门后没有活物近过。"
    "金诚在廊柱下踱了半步，账串碰在柱根响了一声，没往书房再凑。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "我在廊下候着，不进书房。"
    "傅敬堂在旧椅上坐定，回头望了一眼走廊尽头，脚步没跟过去。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "我也在这儿等，书房就不去了。"
    "晏文昭看了两人一眼，没勉强。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "留下的人守廊下，其余进书房；看完就回。"
    "入夜前，白金明把药箱重新扣好，箱底朝外反背，绑带往上提了提。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "药箱推到案角，各人伤药睡前咽；纸册防湿，别搁桌边。"
    "裴砺把傅敬堂的旧皮囊搭到自己肩上，空手让傅老先坐回椅上。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "傅老靠里侧，椅脚我顶了石；我头班守门。"
    "骆鸣走回廊前，皮哨在指间转了半圈，又叼回嘴边。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "书房无味，走廊干净；换班到三更再交。"
    "皇甫承宇把见证卷扣好，尾尖压住包带。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "夜搜一段闭环，卷不另起；皮筒收内袋，钥匙编号旁注。"
    "傅敬堂靠在椅上，左爪把皮囊口按了按，旧事半句。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "老爷当年守夜，也是轮班不卸衣；夹层里那点东西，他不肯全亮出来。"
    "晏文昭最后望了一眼走廊尽头，把皮筒从内袋取出，看了一眼纸角折痕，又放回去。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "合围书房与走廊。今夜不卸衣。"
    "祝明礼把路条夹从账册夹层取出，就着灯翻了一遍，贴身压好。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "纸册齐，未受潮；夜排班照旧，门不留空。"
    "皇甫承宇把在场人名与名册末行并到一处核对，纸角对齐。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "此节八人在册，见证卷附夜搜时辰与门闩状态。"
    "裴砺在廊口把前后班次对了一遍，短棍换到右手。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "头班我守门，三更骆鸣轮换；明礼与承宇留堂录供，傅老坐里侧。"
    "白金明扫过众人脸色，把药箱扣带又勒紧一格。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "都还撑得住；有疼的廊上说，别攒到天明。"
    "金诚最后在廊下坐定，账串挂回腕上，钱袋按进衣襟。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "夜搜我守着，册子回堂再翻。"
    "晏文昭在廊心站定，把人数又点了一遍，八人一个不少。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "起。"
    "祝明礼把笔三枝按长短插进袖口，账册贴回胸前，边角记号朝里。"
    $ vn3_focus("zhumingli", "serious")  # asset-inject:focus
    zhumingli "夜搜一段笔录成稿，门闩、灯烛、夹层门状态并录，回堂候后半夜。"
    "皇甫承宇扣上见证卷，尾尖压住包带。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "此节供词押指印，画押留待对册；旁注不计名次。"
    "傅敬堂在旧椅上坐稳，左爪把铜烟杆横在膝上。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "老爷守宅那几年，夜里也这么轮班；廊下灯不熄，门不卸闩。"
    "白金明把药箱推到案角，箱底朝外，绑带收进扣眼。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "药箱在堂角，夜里有动静先喊我；伤药睡前咽，别攒着。"
    "裴砺在廊口站定，短棍立在身侧，脊背挡住走廊尽头的风。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "门闩落了，门缝不透光；头班我守，三更交骆鸣。"
    "骆鸣贴着书房门口又听了一遍，耳朵贴住领口。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "书房无味，夹层门后无人；走廊干净。"
    "金诚在廊柱下坐定，账串挂回腕上，没再往书房凑。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "我守廊下，册子回堂再翻。"
    "祝明礼从账册夹层取出路条夹，就着灯翻了一遍，贴身压好。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "纸册齐，未受潮；夜排班照旧，门不留空。"
    "见证卷扣好，皇甫承宇尾尖压住包带。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "此节供词押指印，画押留待对册；旁注不计名次。"
    "裴砺在廊口站定，短棍立着，脊背挡住走廊尽头的风。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "门闩落了，门缝不透光；头班我守，三更交骆鸣。"
    "白金明将药箱推到案角，箱底朝外，绑带塞进扣眼。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "药箱在堂角，夜里有动静先喊我；伤药睡前咽。"
    if wire_auto:
        jump vn9_ch23_a
    else:
        menu:
            "试探傅敬堂旧事，不逼问":
                jump vn9_ch23_c
    jump vn9_ch24

label vn9_ch23_a:
    jump vn9_ch24

label vn9_ch23_b:
    jump vn9_ch24

label vn9_ch23_c:
    $ flag_试探老仆 = True
    jump vn9_ch24

# ---------- Ch24 ----------
label vn9_ch24:
    $ vn3_bgm("confrontation", fade=0.6)
    scene bg vn9_lian_fang  # asset-inject:bg
    # CG: CG25（20261202 正文已按现图回写贴合；图未动，未硬挂）
    if flag_辎重防水:
        "前日捆紧的油布裹着纸册，一路未受潮；真页取出时纸角齐整，没有脆折。"
    else:
        "纸册只按寻常包裹带着，夹层潮气侵了边角；真页取出时纸角发脆，祝明礼当场誊抄补全。"
    "崖壁下便是棺室外壁。石龛凿在背风崖石上，两只旧灯挂在风裂里，夜露沿石纹往下淌。"
    call vn9_cg_mount_cg25  # CG 挂载: cg25
    "龛口对内连通棺室，封条未钉死，盖沿留过一道手印灰痕。"
    "真页封在龛后石壁缝里，砖缝留着旧刻痕，门从内反锁过一夜。"
    "晏文昭先进室，短杖点地，先把棺室与夹层方位看了一遍。"
    $ vn3_focus("yanwenzhao", "angry")  # asset-inject:focus
    yanwenzhao "今日开夹层，取第七页真页；取出之前，谁都别先开口认字。"
    "裴砺压在棺室门口，短棍立在身侧，脊背挡住石阶方向。"
    $ vn3_focus("peili", "angry")  # asset-inject:focus
    peili "门我守，上头廊下没人下来。"
    "骆鸣贴着壁龛走了一趟，鼻尖朝夹层缝动了动，耳朵扫过棺室四角。"
    $ vn3_focus("luoming", "angry")  # asset-inject:focus
    luoming "夹层里纸味旧，压着一层新胶气，不到一日。"
    "祝明礼把账册贴在胸前，先在棺边空地站定。"
    $ vn3_focus("zhumingli", "angry")  # asset-inject:focus
    zhumingli "各位，夹层方位、砖缝刻痕，我先照原样记。"
    "皇甫承宇卷宗夹抱在臂弯，摘了手套，纸角对齐。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "按文书看，取真页一节须录：夹层状态、纸张来路、字句与副本异同。"
    "白金明把药箱放在棺旁干燥处，膝压住箱盖，先点数。"
    $ vn3_focus("baijingming", "angry")  # asset-inject:focus
    baijingming "纱布四卷，夹板一副，药瓶五只，抗感染一份，箱里数没动。"
    "傅敬堂走到壁龛前，左爪顺着砖缝摸过一道旧刻痕。"
    $ vn3_focus("fujingtang", "angry")  # asset-inject:focus
    fujingtang "夹层就这一处，老爷当年把真页封在龛后，封条是他亲手贴的。"
    $ vn3_focus("fujingtang", "sad")  # asset-inject:focus
    fujingtang "龛底还有一层空，放的是旧档，别跟真页混了。"
    "裴砺上前半步，短棍抵住夹层门边缘，试了试松动。"
    $ vn3_focus("peili", "sad")  # asset-inject:focus
    peili "门内反锁那道，从外头一拨就开，锁是旧的。"
    "晏文昭点头，探手进龛，指腹先扫过封条边。"
    $ vn3_focus("yanwenzhao", "sad")  # asset-inject:focus
    yanwenzhao "封条断过，纸边还带胶，刚被人动过不久。"
    "骆鸣凑近半步，鼻尖对着龛缝。"
    $ vn3_focus("luoming", "sad")  # asset-inject:focus
    luoming "胶味新，隔夜之内；动过的人手法细，角上没留指印。"
    "皇甫承宇把封条状态录进见证卷，硬笔悬着。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "夹层曾被开启，封条复贴，纸边余胶未干，此节先记旁证。"
    "晏文昭探手进龛深处，触到一叠折好的纸，抽了出来。"
    "纸页边角发脆，折痕压得深，最上一张正是第七页，字面朝上。"
    "皇甫承宇上前一步，伸手要接。"
    $ vn3_focus("huangfuchengyu", "angry")  # asset-inject:focus
    huangfuchengyu "真页给我，平展开对光。"
    "晏文昭先没递，把真页托在掌心，看了一眼折痕，才交到他手里。"
    "皇甫承宇两指压平纸角，就着地库口透进来的光逐行看下去，神色慢慢沉下来。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "字句……与所有副本都不同。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "哪里不同。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "副本第七页摹的是空页凹痕，真页写的是另一段安排：旧宅与藏品拨作公共善后，旧仆另有抚恤。"
    "他把真页放平，就着地库口透进来的光，把纸背顶出来的字迹一行一行念出声。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "真页字迹，首行：宅产与藏品不分成份，拨作队中公共善后。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "次行：旧仆傅氏守宅三十年，另给终身抚恤，宅内留其住处。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "三行：名册末行所记见证，为当年受托入门之人，非继承、不承产。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "末押：旧主手押一枚，骑缝与前六页同印。"
    "祝明礼把前夜拓样上的残字与真页首行并到一处，笔尖两处都点了点。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "真页首行与压痕残字相合：宅产拨公，旧仆抚恤；压痕所指，就是这一页。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "副本上那些分产次序、酬份位次，真页里一字未见。"
    "祝明礼铅笔悬在账册上，停了一息才落下。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "真页字句与副本相异，照录，不改一字。"
    "傅敬堂站在棺侧，听见这段字句，左爪在皮囊口上按了按，没说话。"
    "金诚靠在棺角，账串撸上撸下拨了两颗，听见真页字句，手停住了。"
    $ vn3_focus("jincheng", "angry")  # asset-inject:focus
    jincheng "公共善后……藏品不分成份，那账串上的作价，全不作数。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "本来就不作数，你心里清楚。"
    "金诚笑不出来，把账串往腕上又绕紧一圈，靠回棺角没再开口。"
    "骆鸣绕到龛后又听了一遍，耳朵贴着砖壁。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "夹层底没有第二叠纸，真页就这一份，旧档在更里一层。"
    "龛底旧档一层今日并录：只取出目录一页摊在棺盖沿，档内名目一行行可辨，纸封未启，内容不展。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "旧档一层目录一页并录入卷；档内内容封缄未启，推到后章再开。"
    "祝明礼照目录页逐行抄下名目，只录目录行，不录档内字句。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "目录一页留档，旧档内容不摘、不读、不展开。"
    "皇甫承宇把真页平贴在棺盖沿上，纸角对齐，与摹页副本并排。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "真页与副本对照：字句、安排、名分三处皆异，副本系摹描空页。"
    "晏文昭看着棺盖上那叠真页，短杖头在地上一点。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "真页取出来了。第七页到底写什么，今日查实。"
    "白金明在棺旁守着药箱，目光在众人脸上记了一遍，往晏文昭侧后站了半步。"
    $ vn3_focus("baijingming", "sad")  # asset-inject:focus
    baijingming "龛口低，弯腰久了头晕的先说，别硬撑。"
    "取页暂歇，白金明提着药箱走到众人跟前，挨个看旧伤。"
    "先看裴砺肩上背带勒过的地方，隔着衣裳按了两下。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "勒痕没消，下棺室少背包，包搁棺旁。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "记下了。"
    "骆鸣指裂结了薄皮，递过两根指头；白金明看了一眼，递回油膏小罐。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "睡前抹，焐着手心。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "好。"
    "祝明礼右手蜷着，白金明托起翻过来对着光。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "三根指节僵，笔继续左手，别攥死。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "账我左手记，不误事。"
    "傅敬堂左爪旧蜷，皮下发凉；白金明按了几处，倒两粒药在他掌心。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "睡前咽，夜里疼就喊我。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "哎，劳您。"
    "金诚脚踝昨日崴过，白金明隔棺看了看他的站姿。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "脚踝垫高歇，别盘腿坐。"
    $ vn3_focus("jincheng", "sad")  # asset-inject:focus
    jincheng "垫了。"
    "他回到药箱边，把剩药瓶重新点了一遍，瓶底朝里排齐。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "纱布四卷，夹板一副，药瓶五只，抗感染一份余，余量复核在册。"
    "祝明礼把真页条目逐条誊进账册，右手捏不住笔，全程左手。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "真页一份，字句与副本相异，夹层封条复贴一处，都录了。"
    "皇甫承宇吹干墨，纸角对齐，把真页压进见证卷最里一层，皮扣系紧。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "取页一段闭环：真页出夹层，字句存卷，副本摹描另附。"
    "傅敬堂望着空棺，铜烟杆在膝上转了半圈。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "老爷封宅那夜，真页就是这么封进龛后的。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "他说，等有人把七枚钥匙凑齐，再把这页取出来。"
    "晏文昭把皮筒从内袋取出，与真页并到一处看了一眼折痕，又收回内袋。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "回正厅，长桌摊清单，分产对真页。"
    "裴砺把棺室门留成半寸，回身看了一眼石阶。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "上来我压前，龛口低，小心碰头。"
    "骆鸣退回门边，皮哨在掌心掂了掂。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "棺室无味，夹层底空，回程道干净。"
    "金诚最后一个离棺角，账串挂回腕上，钱袋按进衣襟，没再绕价。"
    "众人沿石阶回到宅内，地库的潮味一步步落在身后。"
    "祝明礼把真页条目逐条誊入账册，右手捏不住笔，全程左手。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "真页一份，字句与副本相异，夹层封条复贴一处，都录了。"
    "皇甫承宇把真页平贴在棺盖沿上，与摹页副本并排，指腹压过纸角。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "真页与副本对照：字句、安排、名分三处皆异，副本系摹描空页。"
    "骆鸣绕到龛后又听了一遍，耳朵贴住砖壁。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "夹层底没有第二叠纸，真页就这一份，旧档在更里一层。"
    "傅敬堂站在棺侧，望着空棺，烟杆垂在身侧。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "老爷封宅那夜，真页就是这么封进龛后的；他说等有人把七枚钥匙凑齐，再把这页取出来。"
    "金诚靠在棺角，听见真页字句，拨账串的手停住。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "公共善后……藏品不分成份，那账串上的作价全不作数。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "本来就不作数，你心里清楚。"
    "裴砺把棺室门留了半寸缝，回身扫了一眼石阶。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "上来我压前，龛口低，小心碰头。"
    "白金明在棺旁守着药箱，目光在众人脸上记了一遍。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "龛口低，弯腰久了头晕的先说，别硬撑；药箱在棺旁干燥处。"
    "取页事暂歇，白金明把药箱搁在棺旁干处，逐人看过旧伤，好定谁还能留在棺室。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "裴砺，肩带勒痕深了，左右肩都换过皮；今日少背包，包搁棺角。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "记下了。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "骆鸣，指裂结了薄皮，收口；能守龛口，睡前抹油膏焐手心。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "好。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "明礼，右手三根指节僵，笔换左手；写慢些，别攥死。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "能记，左手执笔，不误事。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "傅老，左爪旧蜷，皮下发凉；久坐靠里侧，药睡前咽。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "哎，劳您。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "金爷，脚踝昨日崴的那边，垫高歇着，别盘腿。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "垫了。"
    "白金明合上箱盖，掌根压了压。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "八人伤情在册：五人处置旧伤，三人需久坐歇养，无一人要退出棺室。"
    "祝明礼把账册翻到随身物件一页，逐项对过，缺件单列。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "账册一，路条夹一，笔三枝；真页一份，目录一页，夹层封条状态一处。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "钱袋一，账串一，绳结两道，齐。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "药箱一，夹板一副，纱布四卷，药瓶五只，抗感染一份余。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "旧皮囊一，烟杆一，旧笔一，齐。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "皮哨一，辨味小本一，麻绳一卷。"
    "皇甫承宇把卷宗夹移到胸前，摘了手套折好塞进腰侧。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "见证卷一，夹页按角对齐；见证人两名：明礼记方位，我录文书。"
    "裴砺短棍立在腿边，回身补了一句。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "短棍一，帆布包一，包里全是文书，无随身补给。"
    "祝明礼铅笔在缺件一栏点了个空框。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "无缺件；指印待落卷时按，棺室先录口述。"
    "皇甫承宇摘了手套，把见证格式讲了一遍，尾尖压住包带。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "取真页一节落卷：先落时辰，再落在场八人名，最后落夹层状态、纸张来路、真页与副本异同、目录一页名目。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "见证人两名，旁注不计入名次；棺室录供押指印，画押留待对册。"
    "祝明礼把格式条目誊进账册边角，左手压着纸角。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "时辰、人名、名目三栏我都留了空格，回卷补字。"
    "傅敬堂在旁听着，左爪把皮囊带子攥了攥。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "老爷当年封真页，见证也是两名，一名记方位，一名录文书。"
    "晏文昭短杖头在地上一点，点头。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "照旧例办。"
    "裴砺退到棺室门口，短棍横在身前，先看壁龛再看门口。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "门口灯一盏，门闩落了；门缝半寸不透光，外头没人贴门听。"
    "骆鸣贴着龛后又走了一趟，鼻尖扫过砖缝与棺角。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "棺室无味，只有旧纸与砖灰；夹层底空，旧档一层封缄未动。"
    "金诚在棺角踱了半步，账串碰在棺沿响了一声，没往龛口再凑。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "我在棺角候着，不进龛口。"
    "傅敬堂在旧椅上坐定，回头望了一眼棺室后壁，脚步没跟过去。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "我也在这儿等，龛后就不去了。"
    "晏文昭看了两人一眼，没勉强。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "留下的人守门口，其余对真页；看完就回。"
    "离棺室前，白金明把药箱重新扣好，箱底朝外反背，绑带往上提了提。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "药箱推到干燥处，各人弯腰起立时慢些；纸册防湿，别搁棺沿。"
    "裴砺把傅敬堂的旧皮囊搭到自己肩上，空手让傅老先坐回椅上。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "傅老靠里侧，椅脚我顶了石；我头班守门口。"
    "骆鸣走回棺前，皮哨在指间转了半圈，又叼回嘴边。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "棺室无味，回程道干净；换班到三更再交。"
    "皇甫承宇把见证卷扣好，尾尖压住包带。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "取页一段闭环，卷不另起；皮筒收内袋，目录页夹页另存。"
    "傅敬堂靠在椅上，左爪把皮囊口按了按，旧事半句。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "老爷当年封真页，也是不肯全亮；龛底旧档压了一层，他连名目都没给人看全。"
    "晏文昭最后望了一眼壁龛，把皮筒从内袋取出，看了一眼纸角折痕，又放回去。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "真页出夹层。今夜守棺室，旧档不启。"
    "祝明礼把路条夹从账册夹层取出，就着灯翻了一遍，贴身压好。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "纸册齐，未受潮；夜排班照旧，门不留空。"
    "皇甫承宇把在场人名与名册末行并到一处核对，纸角对齐。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "此节八人在册，见证卷附取页时辰、封条状态与目录一页。"
    "裴砺在门口把前后班次对了一遍，短棍换到右手。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "头班我守门，三更骆鸣轮换；明礼与承宇留堂录供，傅老坐里侧。"
    "白金明扫过众人脸色，把药箱扣带又勒紧一格。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "都还撑得住；有疼的棺室上说，别攒到天明。"
    "金诚最后在棺角坐定，账串挂回腕上，钱袋按进衣襟。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "取页我守着，册子回堂再翻。"
    "晏文昭在棺室心站定，把人数又点了一遍，八人一个不少。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "起。"
    "祝明礼把目录一页重新摊平，左手压住纸角，照页上行名逐行抄进账册，只抄名目不抄档内字句。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "目录一页共列旧档名目若干行，页码可辨；封缄未启，档内内容一字不摘。"
    "皇甫承宇把目录页与真页分夹两处，纸角对齐，吹干墨。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "目录一页附见证卷后；旧档一层留待后章开启，本章不录内容。"
    "骆鸣绕龛底再辨一遍，耳朵贴住砖壁，指尖顺着封条走了一趟。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "封条复贴过，纸边余胶未干；龛底除目录一页外，没有第二叠纸动过。"
    "傅敬堂望着棺盖沿上那叠真页，左爪在膝上慢慢收拢。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "老爷把旧档压在最里一层，本就是留到凭据凑齐才开；今日先见目录，不算破封。"
    "金诚靠在棺角，账串在腕上绕了一圈，没往目录页上凑。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "目录归目录，档内东西今日不提；回去清单还得对。"
    "裴砺守在棺室门口，短棍立在身侧，脊背挡住后壁的风。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "门口没人跟，壁龛无味；各位说话压着声。"
    "复点前，白金明把药箱推到棺旁干处，开箱点了一遍纱布卷与药瓶。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "纱布四卷，夹板一副，药五只，抗感染一份；药箱未受潮，箱里数没动。"
    "祝明礼把笔三枝按长短插进袖口，账册贴回胸前，边角记号朝里。"
    $ vn3_focus("zhumingli", "serious")  # asset-inject:focus
    zhumingli "真页一份、目录一页、封条状态一处，笔录成稿；回堂候后半夜。"
    "皇甫承宇把在场人名、时辰、名目三栏核对齐整，扣上卷宗夹皮扣。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "此节供词押指印，画押留待对册；旁注不计名次。"
    "裴砺在门口把前后班次又对了一遍，短棍换到右手。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "头班我守门，三更骆鸣轮换；明礼与承宇留堂录供，傅老坐里侧，金爷棺角候着。"
    "骆鸣贴着棺室四角最后走了一趟，皮哨贴回领口。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "棺室无味，夹层底空；回程道干净，可以回堂。"
    "晏文昭把真页与目录页各收一份，短杖头在地上一点。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "回堂。旧档封缄，今夜不启。"
    "祝明礼将真页、目录页、封条状态三项在账册并录，左手压着纸角，逐行核对。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "真页一份字句与副本相异，目录一页列旧档名目，封条复贴一处，都录了。"
    "皇甫承宇把目录页单独夹进见证卷后附，纸角对齐，吹干墨。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "旧档一层目录并录入卷；档内内容封缄未启，推到后章再开，本章不摘一字。"
    "骆鸣绕龛底又辨一遍，耳朵贴住砖壁，指尖顺着封条走了一趟。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "龛底除目录一页外，没有第二叠纸动过；封条复贴，纸边余胶未干。"
    "傅敬堂望着棺盖沿上那叠真页，左爪在膝上收拢。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "老爷把旧档压在最里一层，本就是留到凭据凑齐才开；今日先见目录，不算破封。"
    "金诚靠在棺角，账串在腕上绕一圈，没往目录页凑。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "目录归目录，档内东西今日不提；回去清单还得对。"
    "裴砺守在棺室门口，短棍靠在身侧，脊背挡住后壁的风。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "门口没人跟，壁龛无味；各位说话压着声。"
    "复点前，白金明将药箱推到棺旁干处，开箱点过一遍纱布卷与药瓶。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "纱布四卷，夹板一副，药五只，抗感染一份；药箱未受潮，箱里数没动。"
    "祝明礼三枝笔按长短插进袖口，账册贴回胸前，边角记号朝里。"
    $ vn3_focus("zhumingli", "serious")  # asset-inject:focus
    zhumingli "真页一份、目录一页、封条状态一处，笔录成稿；回堂候后半夜。"
    "皇甫承宇将在场人名、时辰、名目三栏核齐，扣上卷宗夹皮扣。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "此节供词押指印，画押留待对册；旁注不计名次。"
    "裴砺在门口再对一遍前后班次，短棍换到右手。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "头班我守门，三更骆鸣轮换；明礼与承宇留堂录供，傅老坐里侧，金爷棺角候着。"
    "骆鸣贴着棺室四角走了最后一趟，皮哨贴回领口。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "棺室无味，夹层底空；回程道干净，可以回堂。"
    "晏文昭把真页、目录页各收一份，短杖头在地上点了一下。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "回堂。旧档封缄，今夜不启。"
    "祝明礼把账册边角记号再核一遍，真页、目录、封条三项分栏落记，无缺字。"
    $ vn3_focus("zhumingli", "serious")  # asset-inject:focus
    zhumingli "棺室笔录成稿，旧档内容不摘、不读、不展开；回堂候夜搜。"
    "皇甫承宇扣好见证卷，尾尖压住包带。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "目录一页附卷，封藏实数留待后章补录。"
    "骆鸣在龛口最后辨了一遍来路，皮哨贴回领口。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "龛后无味，棺室干净；可以回堂。"
    "白金明背起药箱，箱角朝里，回头看了一眼壁龛。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "药箱上肩，各人跟紧；回堂先复点，再排班。"
    if wire_auto:
        jump vn9_ch24_a
    else:
        menu:
            "棺室、夹层两条线并存并录":
                $ flag_两线并存 = True
                jump vn9_ch24_b
            "分卷另证，旁证另寻不全押一份卷":
                $ flag_分卷另证 = True
                jump vn9_ch24_d
    jump vn9_ch25

label vn9_ch24_a:
    "取偏线进龛，先探夹层底再取页，步子贴着壁根走。"
    "骆鸣在前头辨风，鼻尖贴着砖缝扫过一遍，把松砖的位置报出来。"
    "裴砺守在龛口，短棍横在身前，耳朵留意着棺室动静。"
    "皇甫承宇把偏线方位录进见证卷，纸角对齐压平。"
    "单线走到底，进退都压在这一条偏线上。"
    jump vn9_ch25

label vn9_ch24_b:
    "取页两条线都留记号，偏线与正线互为照应，退路不止一处。"
    "祝明礼把两条线的岔口逐一画进夹页，标号分开。"
    "骆鸣沿两条线各嗅一遍，记下哪边砖松、哪边通风。"
    "裴砺把龛口与正廊两处都留了人照应，视线两头都顾到。"
    "双线互为照应，一旦一头出事，另一头还能把人撤出来。"
    jump vn9_ch25

label vn9_ch24_c:
    jump vn9_ch25

label vn9_ch24_d:
    # 第三结局分叉（分卷另证，20261203 补）：后院 → 配扇间走廊，两景背景/在场/事件区别于 a/b/c；cg25 回调，不启用 cg22。
    scene bg vn9_hou_yuan  # asset-inject:bg
    call vn9_cg_mount_cg25
    $ vn3_focus("yanwenzhao", "neutral")
    "后院石阶潮着夜露，晏文昭把真页摊在石墩上，不急于当场定案，只把卷内缺的旁证逐条圈出来，打算分卷另寻，不全押这一份卷。"
    yanwenzhao "主卷先封，缺的旁证另起一卷去补；今夜谁都不把话说死，留得下回转的余地。"
    $ vn3_focus("zhumingli", "serious")
    zhumingli "分卷编号我来落，两卷目录分开抄；哪条证物归哪一卷，页角先标清楚，免得日后并到一处对不上。"

    scene bg vn9_pei_shan_jian_zou_lang  # asset-inject:bg
    $ vn3_focus("huangfuchengyu", "serious")
    "配扇间走廊灯影偏窄，皇甫承宇把分卷名目记进见证夹；裴砺守在廊口把风。两人分头去约能作旁证的旧人，行程不挤在一夜。"
    huangfuchengyu "旁证另约，证词时点分开录；这卷只记今夜在场所见，旧人那卷等另日登门再补。"
    jump vn9_ch25

# ---------- Ch25 ----------
label vn9_ch25:
    $ vn3_bgm("day")
    scene bg vn9_zhang_ting  # asset-inject:bg
    # CG: CG26（图面与环境有差，靠正文圆）
    "正厅长案上摊开遗物清单，按真页字句分成七格，纸笔压在案心。"
    if flag_两线并存:
        "两条线都留了记号，退路两头都在。"
    else:
        "偏线探到底，退路只压在这一条线上。"
    call vn9_cg_mount_cg26  # CG 挂载: cg26
    "晏文昭站在案首，短杖横在膝前，先把清单从头到尾看了一遍。"
    "前六格各列一项，最后一格空着，纸角压着一枚旧镇纸。"
    $ vn3_focus("yanwenzhao", "angry")  # asset-inject:focus
    yanwenzhao "清单照真页切六份，最后一份空着，单列公共善后。"
    "裴砺立在案侧，短棍靠在腿边，先看了一眼空着的那一格。"
    $ vn3_focus("peili", "angry")  # asset-inject:focus
    peili "空着这份，给谁。"
    "皇甫承宇卷宗夹抱在臂弯，摘了手套，纸角对齐。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "按文书看，分产清单须对真页字句：六项各归其主，空份留作队中公共善后与旧仆抚恤。"
    "祝明礼把账册摊在案边，左手执笔，先腾出右手垫纸角。"
    $ vn3_focus("zhumingli", "angry")  # asset-inject:focus
    zhumingli "各位，清单七格，前六有名目，末格空，我先照原样记位置。"
    "骆鸣贴着案沿站定，鼻尖朝纸面动了动，耳朵扫过厅门。"
    $ vn3_focus("luoming", "angry")  # asset-inject:focus
    luoming "纸味旧，真页压在清单底下，墨味一致。"
    "白金明把药箱放在案角，膝压住箱盖，先点数。"
    $ vn3_focus("baijingming", "angry")  # asset-inject:focus
    baijingming "纱布四卷，夹板一副，药瓶五只，抗感染一份，箱里数没动。"
    "晏文昭取过裁纸刀，沿清单格线一道道切开，纸边齐整。"
    "前六份依次推到案心，每份名目不同，对应真页上的安排。"
    "裴砺上前，接过其中一份，短棍换到另一只手。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "这份我接，名目对得上。"
    "骆鸣接过另一份，皮哨在指间转了半圈，夹进小本夹层。"
    $ vn3_focus("luoming", "sad")  # asset-inject:focus
    luoming "这份方位我认得，收着。"
    "金诚停了一息，伸手接过第三份，账串在腕上压住。"
    $ vn3_focus("jincheng", "angry")  # asset-inject:focus
    jincheng "我这份……名目上也有我一份。"
    $ vn3_focus("huangfuchengyu", "angry")  # asset-inject:focus
    huangfuchengyu "真页如此写，照单收。"
    "晏文昭把剩下三份分别推给祝明礼、皇甫承宇、傅敬堂，最后那份空着的清单，留在案心。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "空着这份，不分给个人。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "是队中公共善后份，留着抚恤旧仆、安置宅中余物。"
    "祝明礼把空份名目誊进账册，边角压了个记号。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "末份公共善后，不承个人，不入酬份。"
    "傅敬堂捧着分到的那份清单，左爪蜷着，看了很久。"
    $ vn3_focus("fujingtang", "angry")  # asset-inject:focus
    fujingtang "老爷真页里，还记着旧仆抚恤一节。"
    $ vn3_focus("fujingtang", "sad")  # asset-inject:focus
    fujingtang "我在宅里守了三十年，临了还能分到一份安顿。"
    "皇甫承宇把真页抚恤一节录进见证卷，硬笔蘸墨。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "旧仆抚恤单列，与公共善后份同出真页，不混个人酬份。"
    "金诚低头看着手里那份清单，账串撸上撸下拨了一颗，又停住。"
    $ vn3_focus("jincheng", "sad")  # asset-inject:focus
    jincheng "藏品不作价分成，我这账串经手的名目，一笔一笔都得退回去。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "退得干净，堂上才好说话。"
    "晏文昭把空份清单折好，压回镇纸底下。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "清单切完，谁都没提散。公共份在，队伍就还有一处要守。"
    "白金明在案角听见这句，抬眼看了晏文昭一眼，没插话，手搭在箱扣上。"
    "晏文昭迎着那道目光回头看了他一眼；两人隔着半步，谁都没把去留说满。"
    "骆鸣绕着长案走了一圈，把六份清单的名目又对了一遍。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "六份名目与真页对得上，空份在案心，没有错格。"
    "祝明礼左手翻账册，把每份清单的领受人逐一落名。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "裴砺一份，骆鸣一份，金诚一份，明礼一份，先生一份，傅老一份。"
    "皇甫承宇把领受格式录进见证卷，纸角对齐。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "分产须两人以上见证，落时辰、落领受人、落名目，空份另注。"
    "裴砺把清单折好塞进怀里，短棍立回身侧。"
    $ vn3_focus("peili", "serious")  # asset-inject:focus
    peili "清单我收着，明日对质，凭据都在身上。"
    "傅敬堂把清单叠方，放进旧皮囊最里层，左爪按了按袋口。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "老爷的安排，我认。"
    "分产暂歇，白金明提着药箱走到众人跟前，挨个看旧伤。"
    "先看裴砺肩上背带勒过的地方，隔着衣裳按了两下。"
    $ vn3_focus("baijingming", "sad")  # asset-inject:focus
    baijingming "勒痕没消，今日少背包，包搁案边。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "记下了。"
    "骆鸣指裂结了薄皮，递过两根指头；白金明看了一眼，递回油膏小罐。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "睡前抹，焐着手心。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "好。"
    "祝明礼右手蜷着，白金明托起翻过来对着窗光。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "三根指节僵，笔继续左手，别攥死。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "账我左手记，不误事。"
    "傅敬堂左爪旧蜷，皮下发凉；白金明按了几处，倒两粒药在他掌心。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "睡前咽，夜里疼就喊我。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "哎，劳您。"
    "金诚脚踝昨日崴过，白金明隔案看了看他的站姿。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "脚踝垫高歇，别盘腿坐。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "垫了。"
    "日头偏西，厅里的光矮到桌腿。晏文昭把六份清单的骑缝又压了一遍。"
    $ vn3_focus("yanwenzhao", "serious")  # asset-inject:focus
    yanwenzhao "清单一段闭环。明日当堂对质，账串主谋认下抽换，凭据一并呈上。"
    "皇甫承宇扣上卷宗夹皮扣，尾尖压住包带。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "分产一段闭环：六份领受，空份公共善后，旧仆抚恤附卷。"
    "裴砺把门缝推开一线，朝外听了一阵，回身点头。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "廊下没人，对街没回来过人。"
    "金诚在案角坐了片刻，把账串从腕上褪下来，搁在膝上。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "买家往来的书信，我收在钱袋夹层，明日堂上一并交。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "早交早了。"
    "白金明把药箱推到案角最近的位置，箱盖虚掩留一条缝。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "都歇着，夜里肩别压着，有疼处喊我。"
    "傅敬堂把铜烟杆从膝上拿起又放下，烟锅朝左。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "分完产，队伍还守在一处，老爷的托付才算落了地。"
    "厅外风走廊下一阵，烛芯结了个花，火苗跳了一下，案心空份清单压在镇纸底下。"
    "皇甫承宇把领受格式录进见证卷，纸角对齐，硬笔蘸墨。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "分产须两人以上见证，落时辰、落领受人、落名目，空份另注公共善后。"
    "祝明礼左手翻账册，每份清单的领受人逐一落名。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "裴砺一份，骆鸣一份，金诚一份，明礼一份，先生一份，傅老一份；末份空着。"
    "骆鸣绕着长案走了一圈，把六份清单名目又对了一遍，鼻尖扫过纸角。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "六份名目与真页对得上，空份在案心，没有错格。"
    "傅敬堂捧着分到的清单，左爪蜷着，看了许久。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "老爷真页里还记着旧仆抚恤一节，我守了三十年，临了还能分到一份安顿。"
    "金诚低头看着手里清单，账串撸下一颗，又停住。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "藏品不作价分成，我这账串经手的名目，一笔一笔都得退回去。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "退得干净，堂上才好说话。"
    "晏文昭把空份清单折好，压回镇纸底下，短杖头在案沿点了一下。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "清单切完，谁都没提散；公共份在，队伍就还有一处要守。"
    "白金明在案角听见这句，抬眼看了晏文昭一眼，没插话，手搭箱扣。"
    "分产议暂歇，白金明把药箱搁在案角，逐人看过旧伤，好定谁还能留堂对册。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "裴砺，肩带勒痕深了，左右肩都换过皮；今日少背包，包搁案边。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "记下了。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "骆鸣，指裂结了薄皮，收口；能守门边，睡前抹油膏焐手心。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "好。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "明礼，右手三根指节僵，笔换左手；写慢些，别攥死。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "能记，左手执笔，不误事。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "傅老，左爪旧蜷，皮下发凉；久坐靠里侧，药睡前咽。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "哎，劳您。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "金爷，脚踝昨日崴的那边，垫高歇着，别盘腿。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "垫了。"
    "白金明合上箱盖，掌根压了压。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "八人伤情在册：五人处置旧伤，三人需久坐歇养，无一人要退出堂中。"
    "祝明礼把账册翻到随身物件一页，逐项对过，缺件单列。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "账册一，路条夹一，笔三枝；分产名目一页，名册末行一处。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "钱袋一，账串一，绳结两道，齐。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "药箱一，夹板一副，纱布四卷，药瓶五只，抗感染一份余。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "旧皮囊一，烟杆一，旧笔一，齐。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "皮哨一，辨味小本一，麻绳一卷。"
    "皇甫承宇把卷宗夹移到胸前，摘了手套折好塞进腰侧。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "见证卷一，夹页按角对齐；见证人两名：明礼记方位，我录文书。"
    "裴砺短棍立在腿边，回身补了一句。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "短棍一，帆布包一，包里全是文书，无随身补给。"
    "祝明礼铅笔在缺件一栏点了个空框。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "无缺件；指印待落卷时按，堂上先录口述。"
    "皇甫承宇摘了手套，把见证格式讲了一遍，尾尖压住包带。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "分产一节落卷：先落时辰，再落在场八人名，最后落名目、账串对照、各方签押位置。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "见证人两名，旁注不计入名次；堂中录供押指印，画押留待对册。"
    "祝明礼把格式条目誊进账册边角，左手压着纸角。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "时辰、人名、名目三栏我都留了空格，回卷补字。"
    "傅敬堂在旁听着，左爪把皮囊带子攥了攥。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "老爷当年分户立册，见证也是两名，一名记方位，一名录文书。"
    "晏文昭短杖头在地上一点，点头。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "照旧例办。"
    "裴砺退到堂门侧，短棍横在身前，先看廊下再看门口。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "廊下灯一盏，门闩落了；门缝半寸不透光，外头没人贴门听。"
    "骆鸣贴着书房门口又走了一趟，鼻尖扫过门缝与廊柱根。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "堂上无味，廊下只有旧木与灯油；案后没有活物近过。"
    "金诚在廊柱下踱了半步，账串碰在柱根响了一声，没往案后再凑。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "我在廊下候着，不进案后。"
    "傅敬堂在旧椅上坐定，回头望了一眼走廊尽头，脚步没跟过去。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "我也在这儿等，案后就不去了。"
    "晏文昭看了两人一眼，没勉强。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "留下的人守廊下，其余对名目；看完就回。"
    "入夜前，白金明把药箱重新扣好，箱底朝外反背，绑带往上提了提。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "药箱推到案角，各人伤药睡前咽；纸册防湿，别搁桌边。"
    "裴砺把傅敬堂的旧皮囊搭到自己肩上，空手让傅老先坐回椅上。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "傅老靠里侧，椅脚我顶了石；我头班守门。"
    "骆鸣走回廊前，皮哨在指间转了半圈，又叼回嘴边。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "堂上无味，走廊干净；换班到三更再交。"
    "皇甫承宇把见证卷扣好，尾尖压住包带。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "分产一段闭环，卷不另起；皮筒收内袋，名目页夹页另存。"
    "傅敬堂靠在椅上，左爪把皮囊口按了按，旧事半句。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "老爷当年分户，也是轮班不卸衣；册子压在案角，谁也不能先抽走一页。"
    "晏文昭最后望了一眼走廊尽头，把皮筒从内袋取出，看了一眼纸角折痕，又放回去。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "分产留堂。今夜不卸衣。"
    "祝明礼把路条夹从账册夹层取出，就着灯翻了一遍，贴身压好。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "纸册齐，未受潮；夜排班照旧，门不留空。"
    "皇甫承宇把在场人名与名册末行并到一处核对，纸角对齐。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "此节八人在册，见证卷附分产时辰、名目与签押位置。"
    "裴砺在廊口把前后班次对了一遍，短棍换到右手。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "头班我守门，三更骆鸣轮换；明礼与承宇留堂录供，傅老坐里侧。"
    "白金明扫过众人脸色，把药箱扣带又勒紧一格。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "都还撑得住；有疼的堂上说，别攒到天明。"
    "金诚最后在廊下坐定，账串挂回腕上，钱袋按进衣襟。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "分产我守着，册子回堂再翻。"
    "晏文昭在堂心站定，把人数又点了一遍，八人一个不少。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "起。"
    "祝明礼把分产名目一页重新摊平，左手压住纸角，照名目逐行誊进账册。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "分产名目一行行录毕，与名册末行相合；签押位置各留空格。"
    "皇甫承宇把名目页与真页分夹两处，纸角对齐，吹干墨。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "分产一节见证卷附时辰、名目与各方签押位置；供词押指印，画押留待对册。"
    "骆鸣绕案前再辨一遍，耳朵贴住领口，鼻尖扫过案角与廊柱根。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "堂上无味，廊下只有旧木与灯油；案后没有活物近过。"
    "傅敬堂望着案上那叠册子，左爪在膝上慢慢收拢。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "老爷当年分户立册，也是盼着各归其位；册子压在案角，谁也不能先抽走一页。"
    "金诚靠在廊柱下，账串在腕上绕了一圈，没往名目页上凑。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "分产归分产，账串回堂再对；我不翻案后。"
    "裴砺守在堂门口，短棍立在身侧，脊背挡住走廊的风。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "门口没人跟，廊下无味；各位说话压着声。"
    "复点前，白金明把药箱推到案角，开箱点了一遍纱布卷与药瓶。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "纱布四卷，夹板一副，药五只，抗感染一份；药箱未受潮，箱里数没动。"
    "祝明礼把笔三枝按长短插进袖口，账册贴回胸前，边角记号朝里。"
    $ vn3_focus("zhumingli", "serious")  # asset-inject:focus
    zhumingli "名目一页、名册末行、签押位置，笔录成稿；回堂候后半夜。"
    "皇甫承宇把在场人名、时辰、名目三栏核对齐整，扣上卷宗夹皮扣。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "此节八人在册，旁注不计名次。"
    "裴砺在廊口把前后班次又对了一遍，短棍换到右手。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "头班我守门，三更骆鸣轮换；明礼与承宇留堂录供，傅老坐里侧，金爷廊下候着。"
    "骆鸣贴着堂上四角最后走了一趟，皮哨贴回领口。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "堂上无味，走廊干净；可以回堂。"
    "晏文昭把名目页收好，短杖头在地上一点。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "回堂。分产留册，今夜不卸衣。"
    "祝明礼把账册贴回胸前，边角记号朝里，三枝笔插进袖口。"
    $ vn3_focus("zhumingli", "serious")  # asset-inject:focus
    zhumingli "分产笔录成稿，纸册随身，不搁案边。"
    "白金明背起药箱，箱角朝里，扫过众人脸色。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "药箱上肩，各人跟紧；回堂先复点，再排班。"
    if wire_auto:
        jump vn9_ch25_a
    jump vn9_ch26

label vn9_ch25_a:
    jump vn9_ch26

label vn9_ch25_b:
    jump vn9_ch26

label vn9_ch25_c:
    jump vn9_ch26

# ---------- Ch26 ----------
label vn9_ch26:
    $ vn3_bgm("confrontation", fade=0.6)
    scene bg vn9_zhang_ting  # asset-inject:bg
    # CG: CG27（图面与环境有差，靠正文圆）
    if flag_留待对质:
        "前三证都按原样留到今日当堂，金诚无从改口；账串、摹页、书信三物并案，当堂认账。"
    else:
        "早前口径已先拆开，金诚赶在堂前另备一副假账；对质只得靠骆鸣风闻与残片挑尖补证。"
    "正厅当堂，长案上并排摆着：真页、摹页副本、名册末行、证词、账串与买家书信。"
    "案头两盏旧烛，光从两侧压住纸面，厅内站满八人。"
    "晏文昭坐在案首，短杖横在膝上，先把凭据逐项看了一遍。"
    $ vn3_focus("yanwenzhao", "serious")  # asset-inject:focus
    yanwenzhao "今日当堂对质。账串经手抽换遗嘱副本，认与不认，凭据都在案上。"
    "裴砺守在堂口，短棍靠在身侧，脊背堵住门缝。"
    $ vn3_focus("peili", "angry")  # asset-inject:focus
    peili "门我看着，谁都不许离堂。"
    "皇甫承宇坐在案侧摊开卷宗夹，硬笔蘸好墨搁在砚边。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "按文书看，当堂供词须落字：抽换名目、经手环节、交出凭证，逐句录卷。"
    "祝明礼把账册摊在案边，左手执笔，腾出右手垫住纸角。"
    $ vn3_focus("zhumingli", "angry")  # asset-inject:focus
    zhumingli "各位，当堂名目与时辰，我先照原样记。"
    "骆鸣贴着厅柱站定，鼻尖朝案上凭据动了动，耳朵扫过门口。"
    $ vn3_focus("luoming", "angry")  # asset-inject:focus
    luoming "案上纸味旧，书信墨干有些日子，没有新添的胶味。"
    "白金明把药箱放在案角，膝压住箱盖，先点数。"
    $ vn3_focus("baijingming", "angry")  # asset-inject:focus
    baijingming "纱布四卷，夹板一副，药瓶五只，抗感染一份，箱里数没动。"
    "金诚立在案对面，账串已经从腕上褪下，搁在案心；钱袋夹层露出半封书信。"
    "他低头看了一眼账串，又抬眼扫过案上凭据，喉头动了一下。"
    $ vn3_focus("jincheng", "angry")  # asset-inject:focus
    jincheng "摹页是我找人誊的，空页从柜坊领出，第七页照着凹痕描摹。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "真副本没到我手上，抽换真页的环节，我只递过凭据，没碰真页。"
    "晏文昭短杖头在地上一点。"
    $ vn3_focus("yanwenzhao", "angry")  # asset-inject:focus
    yanwenzhao "证词被蹭花那半句，是不是你抹的。"
    "金诚停了一息，账串珠子被指甲压出一道痕。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "是。证词压掉真页来路，我怕堂上对出链条，抹了那半句。"
    "皇甫承宇提笔，把这句供词逐字录下，供词墨迹未干，纸面还泛着墨光。"
    $ vn3_focus("huangfuchengyu", "angry")  # asset-inject:focus
    huangfuchengyu "供词落卷：摹页誊写、空页领取、证词蹭花，三项供认。"
    "裴砺在堂口听完，短棍在掌心转了半圈。"
    $ vn3_focus("peili", "sad")  # asset-inject:focus
    peili "认了就好，凭据一样一样交出来。"
    "皇甫承宇写完供词，把笔搁回砚边，右手压在卷宗夹上。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "供词待押。傅老，你是旧主托付见证人，按旧例压印在纸面。"
    "傅敬堂走到案前，左爪蜷着，慢慢把手背压上供词纸面。"
    call vn9_cg_mount_cg27  # CG 挂载: cg27
    "他没按指印，只以手背压住供词边角，压住纸面不再翻动。"
    $ vn3_focus("fujingtang", "angry")  # asset-inject:focus
    fujingtang "我压这一道，是替老爷压的。供词写的是抽换，不是宅子的安排。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "真页在案上，谁也翻不回去。"
    "祝明礼把这一节记进账册，铅笔压了个记号。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "供词经见证人压印封存，墨迹未干，纸面不动。"
    "金诚从钱袋夹层取出一叠书信，双手推到案心。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "买家往来书信，全在这儿。谁出的价、递的话、号牌怎么举，信上都有。"
    "皇甫承宇把书信逐封编号，压进见证卷最里一层。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "买家书信为旁证，编号入卷，不与供词混录。"
    "骆鸣凑近案心，鼻尖扫过书信封口。"
    $ vn3_focus("luoming", "sad")  # asset-inject:focus
    luoming "信封折痕旧，传过两三个手，信口没有新封胶。"
    "晏文昭目光从供词移到书信，又移回真页。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "链条收口：摹页出自柜坊空页，证词压掉来路，书信连着买家号牌。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "抽换的是遗嘱副本，真页一句未动。"
    "金诚立在案对面，肩膀松下来一点，账串留在案心没再拿回去。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "我退账，退出多少钱，按真页清单另算，不占公共份。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "退清楚，别留尾巴。"
    "白金明往晏文昭侧后站了半步，手搭箱扣上。"
    "晏文昭回头看了他一眼，白金明没挪步，供词这段他在。"
    "傅敬堂把手背从供词上移开，退回案侧，烟杆在指间转了半圈。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "三十年前那封宅，旧账没追到底；这一回，凭据压在堂里了。"
    "对质暂歇，白金明提着药箱走到众人跟前，挨个看旧伤。"
    "先看裴砺肩上背带勒过的地方，隔着衣裳按了两下。"
    $ vn3_focus("baijingming", "sad")  # asset-inject:focus
    baijingming "勒痕没消，今日少背包，包搁案边。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "记下了。"
    "骆鸣指裂结了薄皮，递过两根指头；白金明看了一眼，递回油膏小罐。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "睡前抹，焐着手心。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "好。"
    "祝明礼右手蜷着，白金明托起翻过来对着窗光。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "三根指节僵，笔继续左手，别攥死。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "账我左手记，不误事。"
    "傅敬堂左爪旧蜷，皮下发凉；白金明按了几处，倒两粒药在他掌心。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "睡前咽，夜里疼就喊我。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "哎，劳您。"
    "金诚脚踝昨日崴过，白金明隔案看了看他的站姿。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "脚踝垫高歇，别盘腿坐。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "垫了。"
    "皇甫承宇把当堂所录逐项吹干墨，纸角对齐，压进夹页。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "对质一段闭环：供词三句，见证人压印，买家书信编号入卷。"
    "祝明礼把账册合上，贴回胸前，边角记号朝里。"
    $ vn3_focus("zhumingli", "serious")  # asset-inject:focus
    zhumingli "当堂凭据齐了，明日封宅前整理笔录，交接物件。"
    "晏文昭把皮筒从内袋取出，与真页并到一处看了一眼折痕，又收回内袋。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "供词封存，书信入卷。明日夜谈，后日正厅宣读遗嘱。"
    "裴砺把门缝留成半寸，回身点头。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "门我守到夜里，凭据一样不出堂。"
    "金诚最后看了一眼案心账串，退到墙根坐下，钱袋贴身收好。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "账串留在堂里，我名下该退的，明日列清单。"
    "白金明把药箱推到案角最近的位置，箱盖虚掩留一条缝。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "都歇着，夜里肩别压着，有疼处喊我。"
    "傅敬堂坐回旧椅，烟杆横在膝上，烟锅朝左。"
    $ vn3_focus("fujingtang", "serious")  # asset-inject:focus
    fujingtang "老爷等着这一页等了三十年，明早笔录理完，就快宣读了。"
    "厅外风走廊下一阵，烛芯结了个花，供词纸面平压在案心，墨光慢慢沉下去。"
    "祝明礼把当堂所录逐条誊入账册，右手捏不住笔，全程左手。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "供词三句、见证人压印、买家书信编号入卷，都录了。"
    "骆鸣凑近案心，鼻尖扫过书信封口，耳朵朝门口转了一圈。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "信封折痕旧，传过两三个手，信口没有新封胶。"
    "皇甫承宇把书信逐封编号，压进见证卷最里一层，皮扣系紧。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "买家书信为旁证，编号入卷，不与供词混录。"
    "傅敬堂退回案侧，烟杆抵着掌心，左爪按了按皮囊口。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "三十年前那封宅，旧账没追到底；这一回，凭据压在堂里了。"
    "金诚立在案对面，肩膀松下来，账串留在案心没再拿回去。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "我退账，退出多少钱按真页清单另算，不占公共份，旧仆抚恤不动。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "退清楚，别留尾巴。"
    "裴砺在堂口听完，短棍在掌心转过半圈。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "认了就好，凭据一样一样交出来。"
    "白金明在案角守着药箱，往晏文昭侧后站了半步，手搭箱扣上。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "都坐稳，别围着案站太久；谁身上有不对劲先报我。"
    "对质暂歇，白金明把药箱搁在案角，逐人看过旧伤，好定谁还能留堂听供。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "裴砺，肩带勒痕深了，左右肩都换过皮；今日少背包，包搁案边。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "记下了。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "骆鸣，指裂结了薄皮，收口；能守门边，睡前抹油膏焐手心。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "好。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "明礼，右手三根指节僵，笔换左手；写慢些，别攥死。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "能记，左手执笔，不误事。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "傅老，左爪旧蜷，皮下发凉；久坐靠里侧，药睡前咽。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "哎，劳您。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "金爷，脚踝昨日崴的那边，垫高歇着，别盘腿。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "垫了。"
    "白金明合上箱盖，掌根压了压。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "八人伤情在册：五人处置旧伤，三人需久坐歇养，无一人要退出堂中。"
    "祝明礼把账册翻到随身物件一页，逐项对过，缺件单列。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "账册一，路条夹一，笔三枝；供词一页，名册末行一处。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "钱袋一，账串一，绳结两道，齐。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "药箱一，夹板一副，纱布四卷，药瓶五只，抗感染一份余。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "旧皮囊一，烟杆一，旧笔一，齐。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "皮哨一，辨味小本一，麻绳一卷。"
    "皇甫承宇把卷宗夹移到胸前，摘了手套折好塞进腰侧。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "见证卷一，夹页按角对齐；见证人两名：明礼记方位，我录文书。"
    "裴砺短棍立在腿边，回身补了一句。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "短棍一，帆布包一，包里全是文书，无随身补给。"
    "祝明礼铅笔在缺件一栏点了个空框。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "无缺件；指印待落卷时按，堂上先录口述。"
    "皇甫承宇摘了手套，把见证格式讲了一遍，尾尖压住包带。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "对质一节落卷：先落时辰，再落在场八人名，最后落供词、辩词、各供押指印位置。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "见证人两名，旁注不计入名次；堂中录供押指印，画押留待对册。"
    "祝明礼把格式条目誊进账册边角，左手压着纸角。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "时辰、人名、名目三栏我都留了空格，回卷补字。"
    "傅敬堂在旁听着，左爪把皮囊带子攥了攥。"
    $ vn3_focus("fujingtang", "serious")  # asset-inject:focus
    fujingtang "老爷当年对质供词，见证也是两名，一名记方位，一名录文书。"
    "晏文昭短杖头在地上一点，点头。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "照旧例办。"
    "裴砺退到堂门侧，短棍横在身前，先看廊下再看门口。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "廊下灯一盏，门闩落了；门缝半寸不透光，外头没人贴门听。"
    "骆鸣贴着书房门口又走了一趟，鼻尖扫过门缝与廊柱根。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "堂上无味，廊下只有旧木与灯油；案后没有活物近过。"
    "金诚在廊柱下踱了半步，账串碰在柱根响了一声，没往案后再凑。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "我在廊下候着，不进案后。"
    "傅敬堂在旧椅上坐定，回头望了一眼走廊尽头，脚步没跟过去。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "我也在这儿等，案后就不去了。"
    "晏文昭看了两人一眼，没勉强。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "留下的人守廊下，其余对供词；看完就回。"
    "入夜前，白金明把药箱重新扣好，箱底朝外反背，绑带往上提了提。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "药箱推到案角，各人伤药睡前咽；纸册防湿，别搁桌边。"
    "裴砺把傅敬堂的旧皮囊搭到自己肩上，空手让傅老先坐回椅上。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "傅老靠里侧，椅脚我顶了石；我头班守门。"
    "骆鸣走回廊前，皮哨在指间转了半圈，又叼回嘴边。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "堂上无味，走廊干净；换班到三更再交。"
    "皇甫承宇把见证卷扣好，尾尖压住包带。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "对质一段闭环，卷不另起；皮筒收内袋，供词页夹页另存。"
    "傅敬堂靠在椅上，左爪把皮囊口按了按，旧事半句。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "老爷当年听供，也是轮班不卸衣；供词压在案角，谁也不能先抽走一页。"
    "晏文昭最后望了一眼走廊尽头，把皮筒从内袋取出，看了一眼纸角折痕，又放回去。"
    $ vn3_focus("yanwenzhao", "serious")  # asset-inject:focus
    yanwenzhao "对质留堂。今夜不卸衣。"
    "祝明礼把路条夹从账册夹层取出，就着灯翻了一遍，贴身压好。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "纸册齐，未受潮；夜排班照旧，门不留空。"
    "皇甫承宇把在场人名与名册末行并到一处核对，纸角对齐。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "此节八人在册，见证卷附对质时辰、供词与押指印位置。"
    "裴砺在廊口把前后班次对了一遍，短棍换到右手。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "头班我守门，三更骆鸣轮换；明礼与承宇留堂录供，傅老坐里侧。"
    "白金明扫过众人脸色，把药箱扣带又勒紧一格。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "都还撑得住；有疼的堂上说，别攒到天明。"
    "金诚最后在廊下坐定，账串挂回腕上，钱袋按进衣襟。"
    $ vn3_focus("jincheng", "serious")  # asset-inject:focus
    jincheng "对质我守着，册子回堂再翻。"
    "晏文昭在堂心站定，把人数又点了一遍，八人一个不少。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "起。"
    "祝明礼把供词一页重新摊平，左手压住纸角，照供词逐行誊进账册。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "供词一行行录毕，与名册末行相合；辩词另列一栏，押指印位置各留空格。"
    "皇甫承宇把供词页与真页分夹两处，纸角对齐，吹干墨。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "对质一节见证卷附时辰、供词、辩词与各方押指印位置；供词押指印，画押留待对册。"
    "骆鸣绕案前再辨一遍，耳朵贴住领口，鼻尖扫过案角与廊柱根。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "堂上无味，廊下只有旧木与灯油；案后没有活物近过。"
    "傅敬堂望着案上那叠册子，左爪在膝上慢慢收拢。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "老爷当年听供，也是盼着各供各录；册子压在案角，谁也不能先抽走一页。"
    "金诚靠在廊柱下，账串在腕上绕了一圈，没往供词页上凑。"
    $ vn3_focus("jincheng", "serious")  # asset-inject:focus
    jincheng "对质归对质，账串回堂再对；我不翻案后。"
    "裴砺守在堂门口，短棍立在身侧，脊背挡住走廊的风。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "门口没人跟，廊下无味；各位说话压着声。"
    "复点前，白金明把药箱推到案角，开箱点了一遍纱布卷与药瓶。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "纱布四卷，夹板一副，药五只，抗感染一份；药箱未受潮，箱里数没动。"
    "祝明礼把笔三枝按长短插进袖口，账册贴回胸前，边角记号朝里。"
    $ vn3_focus("zhumingli", "serious")  # asset-inject:focus
    zhumingli "供词一页、名册末行、押指印位置，笔录成稿；回堂候后半夜。"
    "皇甫承宇把在场人名、时辰、名目三栏核对齐整，扣上卷宗夹皮扣。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "此节八人在册，旁注不计名次。"
    "裴砺在廊口把前后班次又对一遍，短棍换到右手。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "头班我守门，三更骆鸣轮换；明礼与承宇留堂录供，傅老坐里侧，金爷廊下候着。"
    "骆鸣贴着堂上四角最后走了一趟，皮哨贴回领口。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "堂上无味，走廊干净；可以回堂。"
    "晏文昭把供词页收好，短杖头在地上一点。"
    $ vn3_focus("yanwenzhao", "serious")  # asset-inject:focus
    yanwenzhao "回堂。对质留册，今夜不卸衣。"
    "傅敬堂在旧椅上坐稳，左爪把铜烟杆横在膝上，望了一眼案上的供词。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "老爷当年听供，两边都给留了说话的位置；供词与辩词分栏，谁也压不了谁的字。"
    "祝明礼把名册末行与供词页码并到一处，左手压着纸角。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "供词三栏齐了，时辰、人名、名目无缺字；指印待落卷时按。"
    "皇甫承宇把旁注逐条吹干墨，纸角对齐。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "此节两名见证人在卷，明礼记方位，我录文书；旁注不计名次。"
    "骆鸣贴着廊柱根又走了一趟，皮哨在指间转了半圈。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "廊下无味，案后无人；门口灯一盏，门闩落了。"
    "裴砺在堂门侧站定，短棍立在身侧，先看来路再看门口。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "道上没人跟，各位回堂说话压着声；头班我守门。"
    "白金明提了提药箱带，扫过众人脚上绑腿。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "都还撑得住；伤药睡前咽，有疼的堂上再说。"
    "金诚在廊柱下最后坐定，账串挂回腕上，钱袋按进衣襟。"
    $ vn3_focus("jincheng", "serious")  # asset-inject:focus
    jincheng "对质我守着，册子回堂再翻。"
    "祝明礼从账册夹层取出路条夹，就着灯翻一遍，贴身压好。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "纸册齐，未受潮；夜排班照旧，门不留空。"
    "皇甫承宇扣好见证卷，尾尖压住包带。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "对质一段闭环，卷不另起；皮筒收内袋，供词页夹页另存。"
    "裴砺在廊口对完前后班次，短棍换到右手。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "头班我守门，三更骆鸣轮换；明礼与承宇留堂录供，傅老坐里侧。"
    "晏文昭在堂心站定，人数又点一遍，八人一个不少。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "起。"
    "祝明礼把账册贴回胸前，三枝笔插进袖口，边角记号朝里。"
    $ vn3_focus("zhumingli", "serious")  # asset-inject:focus
    zhumingli "对质笔录成稿，纸册随身，不搁案边。"
    "白金明背起药箱，箱角朝里，扫过众人脸色。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "药箱上肩，各人跟紧；回堂先复点，再排班。"
    "裴砺守在堂门侧，短棍立在身侧，先看来路再看门口。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "门闩落了，道上干净；各位回堂。"
    if wire_auto:
        jump vn9_ch26_a
    else:
        menu:
            "折价追问，金诚退账名目单列":
                $ flag_折价追问 = True
                jump vn9_ch26_c
    jump vn9_ch27

label vn9_ch26_a:
    jump vn9_ch27

label vn9_ch26_b:
    jump vn9_ch27

label vn9_ch26_c:
    jump vn9_ch27

# ---------- Ch27 ----------
label vn9_ch27:
    $ vn3_bgm("emotional", fade=2.0)
    scene bg vn9_zhang_ting  # asset-inject:bg
    # CG: 本章无图（大纲口径）
    "封宅之前，正厅长案上摊开这一路的笔录与账册。"
    "见证卷、副本摹页、名册、证词、书信、清单按次序摞成一叠，骑缝对齐。"
    "晏文昭在案首坐定，短杖横在膝前，先把摞好的卷宗扫了一遍。"
    $ vn3_focus("yanwenzhao", "serious")  # asset-inject:focus
    yanwenzhao "今夜整理笔录，交接物件。明日正厅宣读真页遗嘱，八人到齐。"
    "皇甫承宇坐在案侧，把见证卷逐页理平，硬笔收进夹层。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "按文书看，封宅归档须录：笔录成册、凭证入卷、各人交接名目，缺一不立。"
    "祝明礼把账册摊在案边，左手执笔，先把这一路的条目从头到尾对一遍。"
    $ vn3_focus("zhumingli", "serious")  # asset-inject:focus
    zhumingli "各位，笔录与账册两段，我先核数目，不平的另起一行。"
    "裴砺守在堂口，短棍立着，脊背把门缝挡住。"
    $ vn3_focus("peili", "angry")  # asset-inject:focus
    peili "门我看着，整理归整理，凭据一样不出堂。"
    "骆鸣贴着厅柱站定，鼻尖朝卷宗动了动，耳朵扫过门口。"
    $ vn3_focus("luoming", "angry")  # asset-inject:focus
    luoming "堂上纸味旧，没有新添的胶味，夜里没人近过案心。"
    "白金明把药箱放在案角，膝压住箱盖，先点数。"
    $ vn3_focus("baijingming", "angry")  # asset-inject:focus
    baijingming "纱布四卷，夹板一副，药瓶五只，抗感染一份余，箱里数没动。"
    "祝明礼左手翻账册，把物件名目逐一念出来，皇甫承宇在见证卷旁对照。"
    $ vn3_focus("zhumingli", "angry")  # asset-inject:focus
    zhumingli "账册一，路条夹一，笔三枝；见证卷一，夹页按角对齐；药箱一，夹板一，纱布四卷。"
    "金诚坐在案角，把退账清单摊开，账串留在凭证匣里，没再挂回腕上。"
    $ vn3_focus("jincheng", "angry")  # asset-inject:focus
    jincheng "退账名目一列，公共份不占，旧仆抚恤不动；买家书信编号入卷，账串封存。"
    "皇甫承宇把退账清单与清单空份并到一处，纸角对齐。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "退账单列，与公共善后份不相抵。"
    "傅敬堂把旧皮囊、烟杆搁在案侧，左爪把皮囊带子理了一遍。"
    $ vn3_focus("fujingtang", "angry")  # asset-inject:focus
    fujingtang "我的物件简单，一份抚恤清单，一件旧皮囊，一支旧笔。"
    "骆鸣把皮哨、小本、麻绳卷理成一摞，夹进小本夹层。"
    $ vn3_focus("luoming", "sad")  # asset-inject:focus
    luoming "哨一，小本一，绳一卷，都在。"
    "晏文昭听着各人报数，指节在短杖头上压了压。"
    $ vn3_focus("yanwenzhao", "angry")  # asset-inject:focus
    yanwenzhao "去留未定，物件先交接清楚。明日读完遗嘱，再领各自的份。"
    "夜深下来，堂上的人陆续歇到廊侧，案心只剩一盏旧烛。"
    "晏文昭没走，坐在案首，把皮筒取出来搁在膝上。"
    "白金明收完药箱，在案角坐了一阵，见旁人都退到廊侧，才起身往案心走了半步。"
    $ vn3_focus("baijingming", "serious")  # asset-inject:focus
    baijingming "笔录理到这儿，各人身上的伤我都记在箱单上，明日宣读站多久，撑得住。"
    "晏文昭抬眼看他，声音压得低。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "真页读完，队伍就满了。你打算往哪头走。"
    "白金明在案沿坐下来，手搭在箱扣上，停了一息。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "我这一路跟着，看伤、配药、记箱单，做的就是这些。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "走不走，我还没定。只一句：你肩上的勒痕、明礼的右手、骆鸣的指裂，都还没好利索。"
    "晏文昭短杖在地上一抵。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "我以为你会随队领份离开。"
    "白金明摇头，又点头，话说到半句就收住。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "半句留着，等明日真页读完再说。药箱我先背着，伤我看住了，旁的不急。"
    "两人隔着半步，谁都没把去留说满；烛芯结了个花，火苗跳了一下，案心卷宗齐齐压着。"
    "白金明起身，把药箱往案角最近的位置推了推。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "夜里肩别压着，疼了喊我。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "好。"
    "白日整理的笔录，皇甫承宇逐页吹干墨，纸角对齐，压进见证卷最里一层。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "凭证入卷：真页、供词、书信、清单、名册，各归其层，皮扣系紧。"
    "祝明礼把账册边角的位置记号描深，铅笔三枝按长短插进袖口。"
    $ vn3_focus("zhumingli", "serious")  # asset-inject:focus
    zhumingli "笔录成册，账目两平，明日宣读凭据随卷带上。"
    "傅敬堂望着案心卷宗，铜烟杆横在膝上。"
    $ vn3_focus("fujingtang", "serious")  # asset-inject:focus
    fujingtang "老爷封宅那夜，笔录也是这么一摞压到天亮。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "那一夜没人说去留，天一亮人就散了；这一回，先把遗嘱读完。"
    "裴砺把门缝又推开一线，朝外听了一阵，回身摇头。"
    $ vn3_focus("peili", "sad")  # asset-inject:focus
    peili "廊下静，对街那股味没回来。"
    "骆鸣蹲到门边，皮哨叼在嘴边，耳朵贴住门框。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "风转北，三十步内没人走动。"
    "整理暂歇，白金明提着药箱走到众人跟前，挨个复查旧伤。"
    "先看裴砺肩上背带勒过的地方，隔着衣裳按了两下。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "勒痕没消，明日宣读久站，把包搁堂角。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "记下了。"
    "骆鸣指裂结了薄皮，递过两根指头；白金明看了一眼，递回油膏小罐。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "睡前抹，焐着手心。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "好。"
    "祝明礼右手蜷着，白金明托起翻过来对着窗光。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "三根指节僵，笔继续左手，别攥死。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "账我左手记，不误事。"
    "傅敬堂左爪旧蜷，皮下发凉；白金明按了几处，倒两粒药在他掌心。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "睡前咽，夜里疼就喊我。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "哎，劳您。"
    "金诚脚踝昨日崴过，白金明隔案看了看他的站姿。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "脚踝垫高歇，别盘腿坐。"
    $ vn3_focus("jincheng", "sad")  # asset-inject:focus
    jincheng "垫了。"
    "他回到药箱边，把剩药瓶重新排过，瓶底朝里，合上箱盖前又点了一遍总数。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "纱布四卷，夹板一副，药瓶五只，抗感染一份余，余量复核在册。"
    "天色将明未明，晏文昭把见证卷皮扣系紧，尾尖压住包带。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "今夜到此。明日正厅，八人到齐，宣读真页。"
    "皇甫承宇把卷宗夹抱到臂弯，摘了手套折好塞进腰侧。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "封宅前整理一段闭环：笔录成册，凭证入卷，物件交接完毕。"
    "金诚把退账清单折好，塞进衣内袋，账串留在凭证匣里。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "明日堂上，我名下该退的一笔一笔对清。"
    "白金明背起药箱，箱角朝里，经过晏文昭身侧时停了半步。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "明日宣读，我站队尾，药箱在堂角，谁撑不住先说。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "好。"
    "傅敬堂把铜烟杆别回腰后，左爪在皮囊口按了按。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "天亮就好，老爷等这一天等了三十年。"
    "众人各自归位，堂上的灯压到最低，卷宗一摞平压在案心，等着明日宣读。"
    "皇甫承宇把白日整理的笔录逐页吹干墨，纸角对齐，压进见证卷最里一层。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "凭证入卷：真页、供词、书信、清单、名册，各归其层，皮扣系紧。"
    "祝明礼左手翻账册，把物件名目逐一念出，边角记号描深。"
    $ vn3_focus("zhumingli", "serious")  # asset-inject:focus
    zhumingli "笔录成册，账目两平，明日宣读凭据随卷带上。"
    "骆鸣把皮哨、小本、麻绳卷理成一摞，夹进小本夹层，退回门边。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "哨一，小本一，绳一卷，都在；廊下无风，三十步内没人走动。"
    "傅敬堂把旧皮囊、烟杆搁在案侧，左爪把带子理了一遍。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "我的物件简单，一份抚恤清单，一件旧皮囊，一支旧笔。"
    "金诚坐在案角，把退账清单摊开，账串留在凭证匣里。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "退账名目一列，公共份不占，旧仆抚恤不动；买家书信编号入卷，账串封存。"
    "裴砺把门缝又推开一线，朝外听了一阵，回身点头。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "廊下静，对街那股味没回来。"
    "白金明把药箱推到案角最近的位置，箱盖虚掩留一条缝，掌根压了压箱盖。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "药箱在这儿，半夜谁要用，拿完报我一声。"
    "夜谈暂歇，白金明把药箱搁在案角，逐人看过旧伤，好定谁还能留屋说话。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "裴砺，肩带勒痕深了，左右肩都换过皮；今日少背包，包搁案边。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "记下了。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "骆鸣，指裂结了薄皮，收口；能守屋门，睡前抹油膏焐手心。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "好。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "明礼，右手三根指节僵，笔换左手；写慢些，别攥死。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "能记，左手执笔，不误事。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "傅老，左爪旧蜷，皮下发凉；久坐靠里侧，药睡前咽。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "哎，劳您。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "金爷，脚踝昨日崴的那边，垫高歇着，别盘腿。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "垫了。"
    "白金明合上箱盖，掌根压了压。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "八人伤情在册：五人处置旧伤，三人需久坐歇养，无一人要退出屋中。"
    "祝明礼把账册翻到随身物件一页，逐项对过，缺件单列。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "账册一，路条夹一，笔三枝；夜谈条目一页，名册末行一处。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "钱袋一，账串一，绳结两道，齐。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "药箱一，夹板一副，纱布四卷，药瓶五只，抗感染一份余。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "旧皮囊一，烟杆一，旧笔一，齐。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "皮哨一，辨味小本一，麻绳一卷。"
    "皇甫承宇把卷宗夹移到胸前，摘了手套折好塞进腰侧。"
    $ vn3_focus("huangfuchengyu", "angry")  # asset-inject:focus
    huangfuchengyu "见证卷一，夹页按角对齐；见证人两名：明礼记方位，我录文书。"
    "裴砺短棍立在腿边，回身补了一句。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "短棍一，帆布包一，包里全是文书，无随身补给。"
    "祝明礼铅笔在缺件一栏点了个空框。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "无缺件；指印待落卷时按，屋中先录口述。"
    "皇甫承宇摘了手套，把见证格式讲了一遍，尾尖压住包带。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "夜谈一节落卷：先落时辰，再落在场八人名，最后落托付口径、去留半句、各人留座状态。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "见证人两名，旁注不计入名次；屋中录供押指印，画押留待对册。"
    "祝明礼把格式条目誊进账册边角，左手压着纸角。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "时辰、人名、名目三栏我都留了空格，回卷补字。"
    "傅敬堂在旁听着，左爪把皮囊带子攥了攥。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "老爷当年交代后事，见证也是两名，一名记方位，一名录文书。"
    "晏文昭短杖头在地上一点，点头。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "照旧例办。"
    "裴砺退到屋门侧，短棍横在身前，先看廊下再看门口。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "廊下灯一盏，门闩落了；门缝半寸不透光，外头没人贴门听。"
    "骆鸣贴着屋门又走了一趟，鼻尖扫过门缝与廊柱根。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "屋里无味，廊下只有旧木与灯油；案后没有活物近过。"
    "金诚在廊柱下踱了半步，账串碰在柱根响了一声，没往案后再凑。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "我在廊下候着，不进案后。"
    "傅敬堂在旧椅上坐定，回头望了一眼走廊尽头，脚步没跟过去。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "我也在这儿等，案后就不去了。"
    "晏文昭看了两人一眼，没勉强。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "留下的人守廊下，其余对夜谈；说完就回。"
    "入夜前，白金明把药箱重新扣好，箱底朝外反背，绑带往上提了提。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "药箱推到案角，各人伤药睡前咽；纸册防湿，别搁桌边。"
    "裴砺把傅敬堂的旧皮囊搭到自己肩上，空手让傅老先坐回椅上。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "傅老靠里侧，椅脚我顶了石；我头班守门。"
    "骆鸣走回屋前，皮哨在指间转了半圈，又叼回嘴边。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "屋里无味，走廊干净；换班到三更再交。"
    "皇甫承宇把见证卷扣好，尾尖压住包带。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "夜谈一段闭环，卷不另起；皮筒收内袋，条目页夹页另存。"
    "傅敬堂靠在椅上，左爪把皮囊口按了按，旧事半句。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "老爷当年交代后事，也是轮班不卸衣；话压在屋里，谁也不能先传出去一句。"
    "晏文昭最后望了一眼走廊尽头，把皮筒从内袋取出，看了一眼纸角折痕，又放回去。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "夜谈留屋。今夜不卸衣。"
    "祝明礼把路条夹从账册夹层取出，就着灯翻了一遍，贴身压好。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "纸册齐，未受潮；夜排班照旧，门不留空。"
    "皇甫承宇把在场人名与名册末行并到一处核对，纸角对齐。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "此节八人在册，见证卷附夜谈时辰、托付口径与留座状态。"
    "裴砺在廊口把前后班次对了一遍，短棍换到右手。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "头班我守门，三更骆鸣轮换；明礼与承宇留屋录供，傅老坐里侧。"
    "白金明扫过众人脸色，把药箱扣带又勒紧一格。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "都还撑得住；有疼的屋上说，别攒到天明。"
    "金诚最后在廊下坐定，账串挂回腕上，钱袋按进衣襟。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "夜谈我守着，册子回屋再翻。"
    "晏文昭在屋心站定，把人数又点了一遍，八人一个不少。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "起。"
    "祝明礼把夜谈条目一页重新摊平，左手压住纸角，照条目逐行誊进账册。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "条目一行行录毕，与名册末行相合；托付口径、去留半句各留空格。"
    "皇甫承宇把条目页与真页分夹两处，纸角对齐，吹干墨。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "夜谈一节见证卷附时辰、托付口径与留座状态；供词押指印，画押留待对册。"
    "骆鸣绕屋前再辨一遍，耳朵贴住领口，鼻尖扫过案角与廊柱根。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "屋里无味，廊下只有旧木与灯油；案后没有活物近过。"
    "傅敬堂望着案上那叠册子，左爪在膝上慢慢收拢。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "老爷当年交代后事，也是盼着人各留座；册子压在案角，谁也不能先传出去一句。"
    "金诚靠在廊柱下，账串在腕上绕了一圈，没往条目页上凑。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "夜谈归夜谈，账串回屋再对；我不翻案后。"
    "裴砺守在屋门口，短棍立在身侧，脊背挡住走廊的风。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "门口没人跟，廊下无味；各位说话压着声。"
    "复点前，白金明把药箱推到案角，开箱点了一遍纱布卷与药瓶。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "纱布四卷，夹板一副，药五只，抗感染一份；药箱未受潮，箱里数没动。"
    "祝明礼把笔三枝按长短插进袖口，账册贴回胸前，边角记号朝里。"
    $ vn3_focus("zhumingli", "serious")  # asset-inject:focus
    zhumingli "条目一页、名册末行、留座状态，笔录成稿；回屋候后半夜。"
    "皇甫承宇把在场人名、时辰、名目三栏核对齐整，扣上卷宗夹皮扣。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "此节八人在册，旁注不计名次。"
    "裴砺在廊口把前后班次又对一遍，短棍换到右手。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "头班我守门，三更骆鸣轮换；明礼与承宇留屋录供，傅老坐里侧，金爷廊下候着。"
    "骆鸣贴着屋里四角最后走了一趟，皮哨贴回领口。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "屋里无味，走廊干净；可以回屋。"
    "晏文昭把条目页收好，短杖头在地上一点。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "回屋。夜谈留册，今夜不卸衣。"
    "傅敬堂在旧椅上坐稳，左爪把铜烟杆横在膝上，望了一眼案上的条目。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "老爷当年交代后事，两边都给留了坐的位置；托付与去留分栏，谁也压不了谁的话。"
    "祝明礼把名册末行与条目页码并到一处，左手压着纸角。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "条目三栏齐了，时辰、人名、名目无缺字；指印待落卷时按。"
    "皇甫承宇把旁注逐条吹干墨，纸角对齐。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "此节两名见证人在卷，明礼记方位，我录文书；旁注不计名次。"
    "骆鸣贴着廊柱根又走了一趟，皮哨在指间转了半圈。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "廊下无味，案后无人；门口灯一盏，门闩落了。"
    "裴砺在屋门侧站定，短棍立在身侧，先看来路再看门口。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "道上没人跟，各位回屋说话压着声；头班我守门。"
    "白金明提了提药箱带，扫过众人脚上绑腿。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "都还撑得住；伤药睡前咽，有疼的屋上再说。"
    "金诚在廊柱下最后坐定，账串挂回腕上，钱袋按进衣襟。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "夜谈我守着，册子回屋再翻。"
    "祝明礼从账册夹层取出路条夹，就着灯翻一遍，贴身压好。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "纸册齐，未受潮；夜排班照旧，门不留空。"
    "皇甫承宇扣好见证卷，尾尖压住包带。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "夜谈一段闭环，卷不另起；皮筒收内袋，条目页夹页另存。"
    "裴砺在廊口对完前后班次，短棍换到右手。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "头班我守门，三更骆鸣轮换；明礼与承宇留屋录供，傅老坐里侧。"
    "晏文昭在屋心站定，人数又点一遍，八人一个不少。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "起。"
    "祝明礼把账册贴回胸前，三枝笔插进袖口，边角记号朝里。"
    $ vn3_focus("zhumingli", "serious")  # asset-inject:focus
    zhumingli "夜谈笔录成稿，纸册随身，不搁案边。"
    "皇甫承宇把见证卷扣好，尾尖压住包带，旁注逐条对齐。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "此节两名见证人在卷，供词押指印，画押留待对册。"
    "骆鸣贴着屋里四角走了最后一趟，皮哨贴回领口。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "屋里无味，走廊干净；可以回屋。"
    "白金明背起药箱，箱角朝里，扫过众人脸色。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "药箱上肩，各人跟紧；回屋先复点，再排班。"
    "裴砺守在屋门侧，短棍立在身侧，先看来路再看门口。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "门闩落了，道上干净；各位回屋。"
    "傅敬堂起身，把铜烟杆别回腰后，左爪在皮囊口按了按。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "老爷等着这一天等了三十年；话落卷里，人各留座。"
    if wire_auto:
        jump vn9_ch27_a
    jump vn9_ch28

label vn9_ch27_a:
    jump vn9_ch28

label vn9_ch27_b:
    jump vn9_ch28

label vn9_ch27_c:
    jump vn9_ch28

# ---------- Ch28 ----------
label vn9_ch28:
    $ vn3_bgm("ending", fade=2.0)
    scene bg vn9_zhang_ting  # asset-inject:bg
    if flag_两线并存:
        "取页两条线都留了记号，退路不止一处。"
    else:
        "取页只走偏线一条，退路窄；收尾时后人只能沿原路撤回。"
    # CG: CG28（图面与环境有差，靠正文圆）
    "正厅门大开，晨光从堂门一格格铺进来，压过案心那摞卷宗。"
    "八人在长案两侧站定：晏文昭、裴砺、骆鸣、祝明礼、皇甫承宇、傅敬堂、白金明、金诚，一个不少。"
    call vn9_cg_mount_cg28  # CG 挂载: cg28
    "真页平摆在案心，纸角压着旧镇纸，旁边是七枚钥匙与清单空份。"
    "晏文昭站在案首，短杖横在膝前，先把众人扫了一遍。"
    $ vn3_focus("yanwenzhao", "angry")  # asset-inject:focus
    yanwenzhao "今日宣读真页遗嘱。八人到齐，凭据随卷，拍卖一事当场取消。"
    "皇甫承宇坐在案侧，见证卷摊开，硬笔蘸好墨，搁在砚边。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "按文书看，宣读须落：真页字句、各人落位、拍卖取消一节，逐句录卷。"
    "祝明礼把账册摊在案边，左手执笔，先腾出右手垫纸角。"
    $ vn3_focus("zhumingli", "angry")  # asset-inject:focus
    zhumingli "各位，宣读名目与时辰，我先照原样记。"
    "裴砺守在堂口，短棍横在身侧，脊背挡住门缝。"
    $ vn3_focus("peili", "angry")  # asset-inject:focus
    peili "门开着，外头没人近，你们里头宣读。"
    "骆鸣贴着厅柱站定，鼻尖朝真页动了动，耳朵扫过门口。"
    $ vn3_focus("luoming", "angry")  # asset-inject:focus
    luoming "堂上纸味旧，真页墨干日久，没有新添的胶味。"
    "白金明把药箱放在堂角，膝压住箱盖，先点数。"
    $ vn3_focus("baijingming", "angry")  # asset-inject:focus
    baijingming "纱布四卷，夹板一副，药瓶五只，抗感染一份余，箱里数没动。"
    "皇甫承宇展开真页，就着晨光逐句念下去，声音平稳。"
    $ vn3_focus("huangfuchengyu", "angry")  # asset-inject:focus
    huangfuchengyu "其一，旧宅与藏品不作个人分产，拨作公共善后，安置旧仆、抚恤遗属。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "其二，宅中余物归队中公共份，不折价款，不入买家号牌。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "其三，契约队各人按真页领应得一份，见证人末行单列，不承宅产。"
    "他念到末句，笔锋在纸面上停了一息，抬眼看向案首。"
    "晏文昭点头，短杖头在地上一点。"
    $ vn3_focus("yanwenzhao", "sad")  # asset-inject:focus
    yanwenzhao "真页如此写。拍卖取消，藏品不出宅，买家书信封存，不作价。"
    "金诚立在案侧，账串留在凭证匣里，听完这句，肩膀松下来。"
    $ vn3_focus("jincheng", "angry")  # asset-inject:focus
    jincheng "拍卖取消，我名下退账一笔一笔对清，公共份不占。"
    "傅敬堂站在旧椅旁，左爪蜷着，听见旧仆抚恤一节，喉头动了一下。"
    $ vn3_focus("fujingtang", "angry")  # asset-inject:focus
    fujingtang "老爷真页里，到底记着我们这些守宅的人。"
    "祝明礼把宣读字句逐条誊入账册，边角压了个记号。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "真页三条录毕，拍卖取消一节并录。"
    "案头烛芯一跳，火苗直起来一线，各人按真页落位。"
    "裴砺退到堂口守位，骆鸣贴柱辨方位，祝明礼贴案记账，皇甫承宇录卷，傅敬堂坐回旧椅。"
    "白金明本站队尾，听完抚恤一节，往案心挪了半步，停在晏文昭侧后。"
    $ vn3_focus("baijingming", "sad")  # asset-inject:focus
    baijingming "药箱留在堂角，人留下。队里这些伤还没好利索，我接着看。"
    "晏文昭转头看他，两人目光对上一息。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "留下就留下。"
    "他把横在膝前的短杖换到另一只手，空出来的手按在案心真页边上。"
    "皇甫承宇把这一笔记进见证卷，吹干墨。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "队医留宅，药箱随队；领队短杖换手，落位调整，录为在场见证。"
    "骆鸣从柱边直起身，耳朵扫过堂门，鼻子哼了一声。"
    $ vn3_focus("luoming", "sad")  # asset-inject:focus
    luoming "队没散。"
    "裴砺在堂口听见，回身点了一下头。"
    $ vn3_focus("peili", "sad")  # asset-inject:focus
    peili "人都在，位都落了。"
    "傅敬堂望着案心真页，铜烟杆搁在膝上，烟锅朝左。"
    $ vn3_focus("fujingtang", "sad")  # asset-inject:focus
    fujingtang "三十年了，册子对了，页取出来了，宅子还是老爷的宅子。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "只是封宅那几年走散的人，回不来了。"
    "晏文昭停了一息，短杖头在地上压了压。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "查实了，也回不去。旧主不在，旧宅留下，人守着余下的份。"
    "皇甫承宇把这句对读录进旁注，纸角对齐。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "代价一节不入遗嘱正文，仅作笔录存照。"
    "金诚低头看着案心凭证匣，账串珠子被指甲拨了最后一颗。"
    $ vn3_focus("jincheng", "sad")  # asset-inject:focus
    jincheng "我退账之后，不在队里留名目，买家那边的号牌也不再举。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "这样最好。"
    "白金明在案角听见这句，把药箱扣好，掌根压了压箱盖。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "谁身上还有伤，今日别急着走远，箱单上都记着。"
    "宣读暂歇，白金明提着药箱走到众人跟前，挨个复查旧伤。"
    "先看裴砺肩上背带勒过的地方，隔着衣裳按了两下。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "勒痕没消，往后少背包，包搁堂角。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "记下了。"
    "骆鸣指裂结了薄皮，递过两根指头；白金明看了一眼，递回油膏小罐。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "睡前抹，焐着手心。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "好。"
    "祝明礼右手蜷着，白金明托起翻过来对着晨光。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "三根指节僵，笔继续左手，别攥死。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "账我左手记，不误事。"
    "傅敬堂左爪旧蜷，皮下发凉；白金明按了几处，倒两粒药在他掌心。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "睡前咽，夜里疼就喊我。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "哎，劳您。"
    "金诚脚踝昨日崴过，白金明隔案看了看他的站姿。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "脚踝垫高歇，别盘腿坐。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "垫了。"
    "皇甫承宇把宣读一段逐项吹干墨，纸角对齐，压进见证卷最里一层。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "宣读一段闭环：真页三条，各人落位，拍卖取消，队医留宅。"
    "祝明礼把账册合上，贴回胸前，边角记号朝里。"
    $ vn3_focus("zhumingli", "serious")  # asset-inject:focus
    zhumingli "笔录成册，账目两平，凭据封卷入匣。"
    "晏文昭把皮筒从内袋取出，与真页并到一处看了一眼折痕，收回内袋。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "第七页读完。宅子留下，公共份留下，队不散。"
    "骆鸣把皮哨从领口取下，在掌心掂了掂，又叼回嘴边。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "宅里无味，廊下静，余下的事慢慢来。"
    "裴砺把门又推开一线，晨光铺得更进一层。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "门开着，人都在。"
    "白金明背起药箱，箱角朝里，站回晏文昭侧后半步。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "药箱在，伤我看住了。"
    "傅敬堂站起身，把铜烟杆别回腰后，朝案心真页拱了拱手。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "老爷，托付落地了。"
    "堂外晨光一层压一层，案心七枚钥匙齐齐排着，真页压在镇纸底下，卷宗一摞平妥。"
    "皇甫承宇将宣读一段逐项吹干墨，对齐纸角，压进见证卷最里一层。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "宣读一段闭环：真页三条，各人落位，拍卖取消，队医留宅。"
    "祝明礼左手翻账册，把宣读字句与落位条目誊入新页。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "真页三条录毕，拍卖取消一节并录，账目两平。"
    "骆鸣从柱边直起身，耳朵扫过堂门，鼻尖哼了一声。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "宅里无味，廊下静，余下的事慢慢来；队没散。"
    "傅敬堂站起身，铜烟杆别回腰后，朝案心真页拱手。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "老爷，托付落地了；三十年了，册子对了，页取出来了，宅子还是老爷的宅子。"
    "金诚低头看着案心凭证匣，指甲拨过账串最后一颗珠。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "我退账之后不在队里留名目，买家那边的号牌也不再举。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "这样最好。"
    "裴砺把门又推开一线，晨光铺得更进一层，回身点了一下头。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "门开着，人都在。"
    "白金明背起药箱，箱角朝里，退回晏文昭侧后半步。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "药箱在，伤我看住了；谁身上还有伤，今日别急着走远。"
    "宣读暂歇，白金明把药箱搁在案角，逐人看过旧伤，好定谁还能留堂听终页。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "裴砺，肩带勒痕深了，左右肩都换过皮；今日少背包，包搁案边。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "记下了。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "骆鸣，指裂结了薄皮，收口；能守门边，睡前抹油膏焐手心。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "好。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "明礼，右手三根指节僵，笔换左手；写慢些，别攥死。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "能记，左手执笔，不误事。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "傅老，左爪旧蜷，皮下发凉；久坐靠里侧，药睡前咽。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "哎，劳您。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "金爷，脚踝昨日崴的那边，垫高歇着，别盘腿。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "垫了。"
    "白金明合上箱盖，掌根压了压。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "八人伤情在册：五人处置旧伤，三人需久坐歇养，无一人要退出堂中。"
    "祝明礼把账册翻到随身物件一页，逐项对过，缺件单列。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "账册一，路条夹一，笔三枝；终页一份，名册末行一处。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "钱袋一，账串一，绳结两道，齐。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "药箱一，夹板一副，纱布四卷，药瓶五只，抗感染一份余。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "旧皮囊一，烟杆一，旧笔一，齐。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "皮哨一，辨味小本一，麻绳一卷。"
    "皇甫承宇把卷宗夹移到胸前，摘了手套折好塞进腰侧。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "见证卷一，夹页按角对齐；见证人两名：明礼记方位，我录文书。"
    "裴砺短棍立在腿边，回身补了一句。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "短棍一，帆布包一，包里全是文书，无随身补给。"
    "祝明礼铅笔在缺件一栏点了个空框。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "无缺件；指印待落卷时按，堂上先录口述。"
    "皇甫承宇摘了手套，把见证格式讲了一遍，尾尖压住包带。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "宣读终页一节落卷：先落时辰，再落在场八人名，最后落终页字句、位次念名、各供押指印位置。"
    $ vn3_focus("huangfuchengyu", "neutral")  # asset-inject:focus
    huangfuchengyu "见证人两名，旁注不计入名次；堂中录供押指印，画押留待对册。"
    "祝明礼把格式条目誊进账册边角，左手压着纸角。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "时辰、人名、名目三栏我都留了空格，回卷补字。"
    "傅敬堂在旁听着，左爪把皮囊带子攥了攥。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "老爷当年立终页，见证也是两名，一名记方位，一名录文书。"
    "晏文昭短杖头在地上一点，点头。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "照旧例办。"
    "裴砺退到堂门侧，短棍横在身前，先看廊下再看门口。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "廊下灯一盏，门闩落了；门缝半寸不透光，外头没人贴门听。"
    "骆鸣贴着书房门口又走了一趟，鼻尖扫过门缝与廊柱根。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "堂上无味，廊下只有旧木与灯油；案后没有活物近过。"
    "金诚在廊柱下踱了半步，账串碰在柱根响了一声，没往案后再凑。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "我在廊下候着，不进案后。"
    "傅敬堂在旧椅上坐定，回头望了一眼走廊尽头，脚步没跟过去。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "我也在这儿等，案后就不去了。"
    "晏文昭看了两人一眼，没勉强。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "留下的人守廊下，其余对终页；听完就回。"
    "入夜前，白金明把药箱重新扣好，箱底朝外反背，绑带往上提了提。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "药箱推到案角，各人伤药睡前咽；纸册防湿，别搁桌边。"
    "裴砺把傅敬堂的旧皮囊搭到自己肩上，空手让傅老先坐回椅上。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "傅老靠里侧，椅脚我顶了石；我头班守门。"
    "骆鸣走回廊前，皮哨在指间转了半圈，又叼回嘴边。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "堂上无味，走廊干净；换班到三更再交。"
    "皇甫承宇把见证卷扣好，尾尖压住包带。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "终页一段闭环，卷不另起；皮筒收内袋，终页夹页另存。"
    "傅敬堂靠在椅上，左爪把皮囊口按了按，旧事半句。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "老爷当年留终页，也是轮班不卸衣；册子压在案角，谁也不能先抽走一页。"
    "晏文昭最后望了一眼走廊尽头，把皮筒从内袋取出，看了一眼纸角折痕，又放回去。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "终页留堂。今夜不卸衣。"
    "祝明礼把路条夹从账册夹层取出，就着灯翻了一遍，贴身压好。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "纸册齐，未受潮；夜排班照旧，门不留空。"
    "皇甫承宇把在场人名与名册末行并到一处核对，纸角对齐。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "此节八人在册，见证卷附宣读时辰、终页字句与押指印位置。"
    "裴砺在廊口把前后班次对了一遍，短棍换到右手。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "头班我守门，三更骆鸣轮换；明礼与承宇留堂录供，傅老坐里侧。"
    "白金明扫过众人脸色，把药箱扣带又勒紧一格。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "都还撑得住；有疼的堂上说，别攒到天明。"
    "金诚最后在廊下坐定，账串挂回腕上，钱袋按进衣襟。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "终页我守着，册子回堂再翻。"
    "晏文昭在堂心站定，把人数又点了一遍，八人一个不少。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "起。"
    "祝明礼把终页一份重新摊平，左手压住纸角，照终页字句逐行誊进账册。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "终页字句一行行录毕，与名册末行相合；位次念名另列一栏，押指印位置各留空格。"
    "皇甫承宇把终页与真页分夹两处，纸角对齐，吹干墨。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "宣读终页一节见证卷附时辰、终页字句、位次念名与各方押指印位置；供词押指印，画押留待对册。"
    "骆鸣绕案前再辨一遍，耳朵贴住领口，鼻尖扫过案角与廊柱根。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "堂上无味，廊下只有旧木与灯油；案后没有活物近过。"
    "傅敬堂望着案上那叠册子，左爪在膝上慢慢收拢。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "老爷当年立终页，也是盼着各归其位；册子压在案角，谁也不能先抽走一页。"
    "金诚靠在廊柱下，账串在腕上绕了一圈，没往终页上凑。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "终页归终页，账串回堂再对；我不翻案后。"
    "裴砺守在堂门口，短棍立在身侧，脊背挡住走廊的风。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "门口没人跟，廊下无味；各位说话压着声。"
    "复点前，白金明把药箱推到案角，开箱点了一遍纱布卷与药瓶。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "纱布四卷，夹板一副，药五只，抗感染一份；药箱未受潮，箱里数没动。"
    "祝明礼把笔三枝按长短插进袖口，账册贴回胸前，边角记号朝里。"
    $ vn3_focus("zhumingli", "serious")  # asset-inject:focus
    zhumingli "终页一份、名册末行、押指印位置，笔录成稿；回堂候后半夜。"
    "皇甫承宇把在场人名、时辰、名目三栏核对齐整，扣上卷宗夹皮扣。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "此节八人在册，旁注不计名次。"
    "裴砺在廊口把前后班次又对一遍，短棍换到右手。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "头班我守门，三更骆鸣轮换；明礼与承宇留堂录供，傅老坐里侧，金爷廊下候着。"
    "骆鸣贴着堂上四角最后走了一趟，皮哨贴回领口。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "堂上无味，走廊干净；可以回堂。"
    "晏文昭把终页收好，短杖头在地上一点。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "回堂。终页留册，今夜不卸衣。"
    "傅敬堂在旧椅上坐稳，左爪把铜烟杆横在膝上，望了一眼案上的终页。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "老爷当年立终页，两边都给留了念名的位置；终页与位次分栏，谁也压不了谁的字。"
    "祝明礼把名册末行与终页页码并到一处，左手压着纸角。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "终页三栏齐了，时辰、人名、名目无缺字；指印待落卷时按。"
    "皇甫承宇把旁注逐条吹干墨，纸角对齐。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "此节两名见证人在卷，明礼记方位，我录文书；旁注不计名次。"
    "骆鸣贴着廊柱根又走了一趟，皮哨在指间转了半圈。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "廊下无味，案后无人；门口灯一盏，门闩落了。"
    "裴砺在堂门侧站定，短棍立在身侧，先看来路再看门口。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "道上没人跟，各位回堂说话压着声；头班我守门。"
    "白金明把药箱带往上提了提，扫过众人脚上绑腿。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "都还撑得住；伤药睡前咽，有疼的堂上再说。"
    "金诚在廊柱下最后坐定，账串挂回腕上，钱袋按进衣襟。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "终页我守着，册子回堂再翻。"
    "祝明礼从账册夹层取出路条夹，就着灯翻一遍，贴身压好。"
    $ vn3_focus("zhumingli", "neutral")  # asset-inject:focus
    zhumingli "纸册齐，未受潮；夜排班照旧，门不留空。"
    "皇甫承宇扣好见证卷，尾尖压住包带。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "终页一段闭环，卷不另起；皮筒收内袋，终页夹页另存。"
    "裴砺在廊口对完前后班次，短棍换到右手。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "头班我守门，三更骆鸣轮换；明礼与承宇留堂录供，傅老坐里侧。"
    "晏文昭在堂心站定，人数又点一遍，八人一个不少。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "起。"
    "祝明礼把账册贴回胸前，三枝笔插进袖口，边角记号朝里。"
    $ vn3_focus("zhumingli", "serious")  # asset-inject:focus
    zhumingli "终页笔录成稿，纸册随身，不搁案边。"
    "皇甫承宇把见证卷扣好，尾尖压住包带，旁注逐条对齐。"
    $ vn3_focus("huangfuchengyu", "serious")  # asset-inject:focus
    huangfuchengyu "此节两名见证人在卷，供词押指印，画押留待对册。"
    "骆鸣贴着堂上四角走了最后一趟，皮哨贴回领口。"
    $ vn3_focus("luoming", "neutral")  # asset-inject:focus
    luoming "堂上无味，走廊干净；可以回堂。"
    "白金明背起药箱，箱角朝里，目光扫过众人脸色。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "药箱上肩，各人跟紧；回堂先复点，再排班。"
    "裴砺守在堂门侧，短棍立在身侧，先看来路再看门口。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "门闩落了，道上干净；各位回堂。"
    "傅敬堂起身，把铜烟杆别回腰后，左爪在皮囊口按了按。"
    $ vn3_focus("fujingtang", "neutral")  # asset-inject:focus
    fujingtang "老爷留终页，也是盼着各归其位；册子压在案角，谁也不能先抽走一页。"
    "金诚在廊柱下坐定，账串挂回腕上，钱袋按进衣襟。"
    $ vn3_focus("jincheng", "neutral")  # asset-inject:focus
    jincheng "终页我守着，册子回堂再翻。"
    "晏文昭在堂心站定，把终页、名册、见证卷各收一份，短杖头在地上一点。"
    $ vn3_focus("yanwenzhao", "neutral")  # asset-inject:focus
    yanwenzhao "终页宣读毕。人留堂，册归档，今夜不卸衣。"
    "白金明将药箱推到案角，箱底朝外，绑带收进扣眼。"
    $ vn3_focus("baijingming", "neutral")  # asset-inject:focus
    baijingming "药箱在堂角，半夜谁要用，拿完报我一声；伤药睡前咽。"
    "裴砺在堂门侧站定，短棍立在身侧，脊背挡住走廊尽头的风。"
    $ vn3_focus("peili", "neutral")  # asset-inject:focus
    peili "门闩落了，门缝不透光；头班我守，三更交骆鸣。"
    if wire_auto:
        jump vn9_ch28_a
    else:
        menu:
            "带伤收尾，按伤情随队离场":
                $ flag_带伤下山 = True
                jump vn9_ch28_c
            "不带伤收尾，留宅办完善后":
                jump vn9_end
    jump vn9_end

label vn9_ch28_a:
    jump vn9_end

label vn9_ch28_c:
    jump vn9_end

# ---------- 收尾 ----------
label vn9_end:
    if flag_分卷另证:
        jump vn9_ending_e3
    elif flag_带伤下山:
        jump vn9_ending_e2
    else:
        jump vn9_ending_e1


label vn9_ending_e1:
    $ vn3_bgm("emotional", fade=2.0)
    $ vn3_unlock_ending("E1")
    $ _vn9_reached = "E1"
    # CG_PENDING：结局图 vn9_end_e1（外包新增：八人正厅长案群像，晨光铺入；独立编号，不与 cg28 混用）。
    # 占位口径：交付前不 show 未定义图，保持背景 + 立绘；不顶替、不借帧（cg28 为正文群像回调，禁用顶包）。
    # 外包交付后解注下行，CG 挂点 zorder 100（与正文 CG 层一致，避免立绘压在 CG 上）：
    # show cg vn9_end_e1 zorder 100
    "收束一：留宅善后。真页取全，位次录毕，八人契约与见证人末行各归其位。"
    if not flag_药箱减格:
        "药箱未减格，纱布夹板药份齐整；伤药按份留宅。"
    else:
        "药箱减过格，抗感染药见底留了记；留宅后先补这一份，其余纱布夹板按份留宅。"
    if not flag_试探老仆:
        "老仆一节未当堂摊开，留待他年另问；傅敬堂仍守旧宅。"
    else:
        "老仆旧事当堂探过一遍，未逼问；傅敬堂的话记进旁注，旧宅留待他年再核。"
    if not flag_折价追问:
        "藏品折价未再追问，金诚退账从轻，账串封卷入柜。"
    else:
        "藏品折价追问过一轮，金诚退账名目单列入卷；买家书信编号一并备查。"
    # 结局收束 CG · D 集新增槽位 2026-12-07（仅挂点，不增删台词与分支）
    show cg29 at cg_push_slow zorder 100
    "得到：旧宅与藏品拨作公共善后，旧仆另有抚恤，队伍不散。代价：晏文昭留宅督办善后，离队时日推后。"
    jump vn9_end_final


label vn9_ending_e2:
    $ vn3_bgm("tension", fade=2.0)
    $ vn3_unlock_ending("E2")
    $ _vn9_reached = "E2"
    # CG_PENDING：结局图 vn9_end_e2（外包新增：晏文昭、皇甫承宇双人带伤离宅，外院路纵深；其余队员殿后不入主画面）。
    # 占位口径：交付前不 show 未定义图，保持背景 + 立绘；不顶替、不借帧（cg19 林间小径、cg23 墓前构图禁用顶包）。
    # 外包交付后解注下行，CG 挂点 zorder 100（与正文 CG 层一致，避免立绘压在 CG 上）：
    # show cg vn9_end_e2 zorder 100
    "收束二：持卷离场。队伍带伤收尾；善后未及在宅内办结。"
    if flag_带伤下山:
        "两人带伤收尾，按伤情随队离开旧宅，休养另择他处。"
    if not flag_折价追问:
        "账串经手退账从轻，未追折价；买家书信编号入卷备查。"
    else:
        "折价追问过，退账名目单列；队伍离场时这一节随卷带出，不留在旧宅账上。"
    # 结局收束 CG · D 集新增槽位 2026-12-07（仅挂点，不增删台词与分支）
    show cg30 at cg_push_slow zorder 100
    "得到：真页与名册带出旧宅，见证链不断。代价：旧宅仍须部分拍卖充公，抚恤名目暂为残页，队伍分两路撤回。"
    jump vn9_end_final


label vn9_ending_e3:
    $ vn3_bgm("day", fade=2.0)
    # 第三结局：分卷另证。结局景正厅，cg28 群像回调；不启用 cg22（图面待重出）。
    $ vn3_unlock_ending("E3")
    $ _vn9_reached = "E3"
    scene bg vn9_zhang_ting  # asset-inject:bg
    $ vn3_focus("yanwenzhao", "neutral")
    # CG_PENDING：结局图 vn9_end_split（外包新增：晏文昭/祝明礼/皇甫承宇，两摞卷宗半留半走；裴砺、骆鸣、傅敬堂不入主画面）。
    # 占位口径：交付前不 show 未定义图，保持背景 + 立绘；不顶替、不借帧。
    # 外包交付后解注下行，CG 挂点 zorder 100（与正文 CG 层一致，避免立绘压在 CG 上）：
    # show cg vn9_end_split zorder 100
    "收束三：分卷另证。主卷封存，缺证另起一卷；正厅灯照着摊开的两册目录，晏文昭与祝明礼把分卷名目最后核一遍。"
    call vn9_cg_mount_cg28
    yanwenzhao "主卷交回旧宅，旁卷宗我们带出；两卷分走，谁也不替谁圆话，日后凭目录对页。"
    $ vn3_focus("zhumingli", "serious")
    zhumingli "分卷编号抄进台账，旧人那卷另约日子登门；今夜在场所见只入这一册，不混到旁卷里。"
    # 结局收束 CG · D 集新增槽位 2026-12-07（仅挂点，不增删台词与分支）
    show cg31 at cg_push_slow zorder 100
    "得到：见证链分卷保住，真页与旁证各归各卷。代价：旧宅善后仍需另议，队伍留两个人在正厅候补录，离队再延一程。"
    jump vn9_end_final


label vn9_end_final:
    $ vn3_stage_reset()
    "第二十八章终。"
    "真页压回见证卷最末，封缄落定；八人在册，名册末行不另添一笔。"
    $ renpy.pause(1.2, hard=True)
    hide screen say
    if WIRE_QA:
        $ renpy.quit()
    return
