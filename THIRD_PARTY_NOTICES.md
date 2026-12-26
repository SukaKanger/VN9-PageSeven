# THIRD_PARTY_NOTICES — 第三方组件署名与许可清单

> 原创代码与原创内容（剧情、设定、界面文案、原创美术、原创音频）采用 **MIT License**，Copyright (c) 2026 SukaKanger（见 [LICENSE](LICENSE)）；第三方组件许可见 [LICENSE-ASSETS.txt](LICENSE-ASSETS.txt)。
> 本文件列出本软件分发包中包含/依赖的第三方组件及其许可。按各许可要求如实署名。
> 逐组件的链接方式、再分发义务与证据文件，以 `docs/80_许可与合规清单_v0.1.md` 为准。

---

## 1. 编辑器框架与 Dart 依赖

| 组件 | 许可 | 版权/来源 |
|---|---|---|
| **Flutter** 框架与工具链（含 Dart） | BSD 3-Clause | Google LLC |
| **archive**（zip 读写，工程互通/快照/插件包） | MIT | Brendan Duncan 及贡献者 |
| **audioplayers**（编辑器内音频试听） | MIT | Blue Fire |
| **path_provider**（工作/临时目录定位） | BSD 3-Clause | The Flutter Authors |
| **cupertino_icons**（图标字体） | MIT | Vladimir Kharlampidi |
| **jni** / **jni_flutter** / **jni_util**（Windows JNI 桥，`dartjni.dll`） | BSD 3-Clause | Dart project authors |
| **ffi**（Dart FFI） | BSD 3-Clause | Dart project authors |
| **crypto**（哈希/校验） | BSD 3-Clause | Dart project authors |
| **uuid**（工程 GUID） | MIT | Yulian Kuncheff |

> 以上为 `pubspec.lock` 当前解析到的直接/传递依赖，均为 MIT / BSD 3-Clause 宽松许可；无 GPL / AGPL / LGPL / SSPL / 非商业限制组件。

### 1.1 随包字体

| 组件 | 许可 | 版权 / 来源 | 随包许可文本 |
|---|---|---|---|
| **Noto Sans SC**（教程与界面中文字体，`NotoSansSC.ttf`） | **SIL Open Font License 1.1** | Copyright (c) 2014-2021 Adobe，Reserved Font Name `Source`；Copyright 2014-2021 Google LLC；字体未改名 | `docs/licenses/OFL-1.1-NotoSansSC.txt` |
| **Material Icons**（Flutter 内置图标字体，`MaterialIcons-Regular.otf`） | **CC BY 4.0** | Copyright 2019 Google LLC；Flutter 打包/子集化，未改字形设计 | `docs/licenses/CC-BY-4.0-MaterialIcons.txt` |

## 2. 随包 Ren'Py SDK（运行时/工具链）

| 组件 | 许可 | 说明 |
|---|---|---|
| **Ren'Py** SDK 核心 | MIT | Tom Rothamel（renpy.org）。新版发行包**随包分发完整 Ren'Py SDK 运行时/工具链**（`renpy-sdk\`，含 `renpy.exe` / `renpy\` / `lib\` / `renpy.app\` 等），供编辑器编译与产物运行使用；用户再分发游戏时须遵守 Ren'Py 的署名与许可要求（Ren'Py 默认 about/菜单已内置其署名）。 |
| SDK 内 LGPL 派生部分 | **GNU LGPL** | chardet、FFmpeg（libav）、Fribidi 等，来自 Ren'Py SDK 自带源码/二进制，仅随包分发、未修改；再分发须满足 LGPL 义务。 |
| certifi（SDK 内第三方组件） | **Mozilla Public License 2.0** | 仅随包分发、未修改；MPL-2.0 全文见 `docs/licenses/MPL-2.0.txt`。 |

> Ren'Py SDK 完整许可文件随包：`renpy-sdk\LICENSE.txt`，仓库副本 `docs\licenses\RenPy-SDK-LICENSE.txt`。SDK 内其余第三方组件（ANGLE BSD、aom BSD/AOM-PL、brotli MIT、bzip2、Freetype Zlib、harfbuzz MIT 等）的许可清单以该 LICENSE.txt 原文为准。
>
> 边界澄清：FluffVN 自有代码仍为 MIT；MPL-2.0 只是上述第三方组件的许可边界，本仓库**不是 MIT 与 MPL 双许可**。WebGAL 4.6.4 仅作行为参考、未复制源码（见 §5）。

## 3. 教程工程随包素材

| 素材 | 作者/来源 | 授权 | 署名要求 |
|---|---|---|---|
| 教程背景音乐 ×4（moonlit_pad / night_rain / sea_jewels / midnight_waltz） | **FluffVN 本地程序化生成**（`tools/gen_ambient.py`） | **MIT License**，Copyright (c) 2026 SukaKanger | 生成脚本可复现，不含外部采样 |
| 界面提示音 ×2（warn / ding） | **FluffVN 本地程序化生成**（`fluffvn_app/tools/gen_sounds.dart`，纯 Dart 写 WAV） | **MIT License**，Copyright (c) 2026 SukaKanger | 生成脚本可复现，无外部采样 |
| 角色立绘（Huck 五表情）与月夜背景 | **FluffVN 教程组**（开发者以 AI 辅助生成） | **MIT License**，Copyright (c) 2026 SukaKanger | 随教程工程分发，供学习使用 |

> **合规判定（2026-11-22）**：原先带题材限制的 4 首第三方配乐已不再随包分发；教程工程改用本地加法合成的无缝循环 WAV（原创 MIT，SukaKanger）。
> 生成脚本可复现，不含外部采样或云端服务。旧文件保留在源码目录作历史对照，但不进入 `pubspec.yaml` 资产清单与分发包。

## 4. 品牌资源

- FluffVN 狼头 logo 与加载图：**项目自有**（开发者提供），已通过 `tools/gen_icons.dart` 自动转换为各平台图标。

## 5. 参考与致谢（未直接分发其代码，思想致谢）

- **WebGAL**（OpenWebGAL，4.6.4 样本）— **MPL-2.0**。FluffVN 只对齐交互与命令面，**未复制其源码**；若后续引入/改写 WebGAL 源文件，该文件按 MPL-2.0 分发并在文件头标注 `SPDX-License-Identifier: MPL-2.0`，许可全文见 `docs/licenses/MPL-2.0.txt`。FluffVN 自有代码仍为 MIT。
- **VoidNovelEngine**（VoidmatrixHeathcliff）— GUID 资源注册表/双格式/UI 模板工作区架构思想
- **Scratch**（MIT）— 积木式编程交互范式
- **ComfyUI**（开源项目）— 节点连线工作流范式；仅思想参考，**未分发其代码或模型**
- **inkle ink**（MIT）— weave/gather 支线叙事模型
- **战矛酒馆 Tavern of Spear / Wolf World** — 玩法参考（仅玩法思想，无代码/素材引用）

---

*本文件由 FluffVN 项目维护。新增第三方依赖时必须同步更新本清单（构建 lint 项，漏一个即报错）。*
*最后更新：2026-11-23（许可口径修正：随包 Ren'Py SDK 按其 LICENSE.txt，含 LGPL/MPL 边界；FluffVN 自有代码仍 MIT；WebGAL 4.6.4 仅行为参考、未复制源码）*
