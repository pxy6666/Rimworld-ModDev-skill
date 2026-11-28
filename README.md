# RimWorld ModDev Skill

给 Cursor、Codex 等支持 Agent Skills 的代理使用的 RimWorld mod 开发流程。它帮助代理把玩家需求转换为可查证的 Def、XML、C# 和资源实现，也支持基于其他 mod 的调用、衍生与兼容补丁。

核心顺序是：**先确认用途与真实类型，再查模板和默认值；真正未定的玩法数值与资源才交给玩家或 CLI 决定。**

技能包当前版本为 **1.7.0**。支持按 RimWorld 1.6 / 1.7 分流制作、排错和迁移，包含剧情、任务、地图、美术和音效专项。发行可交给工坊发布技能，按已验收的发行目录和确认过的页面更新计划上传。技能内容包含 AI 辅助编写，静态检查、编译、游戏内验证和上传结果分别记录。

## 插件和纯技能目录

仓库根目录是单一插件 `rimworld-moddev`。也可以只取根目录的 [skills/](skills/)，用纯技能方式手动安装。两种安装方式都提供同一套 16 个入口。

已有素材和原版运行时资源沿用普通流程。任务明确需要生成或编辑位图，且当前有可用、已获授权的工具时，才进入生图流程。

## 按任务选择入口

| 技能 | 什么时候用 |
| --- | --- |
| `rimworld-16-mod` / `rimworld-16-debug` | 明确面向 1.6 的制作或排错 |
| `rimworld-17-mod` / `rimworld-17-debug` | 明确面向 1.7 的制作或排错 |
| `rimworld-17-migrate` | 为已有 1.6 mod 在原工程增加 1.7 支持 |
| `rimworld-help` | 第一次使用、目标尚不明确，或不知道下一步 |
| `rimworld-setup` | 检查游戏路径、编译环境、检索/MCP 和必要工具能力 |
| `rimworld-mod` / `rimworld-debug` | 版本未定、双版本或继续使用旧名称时的路由入口 |
| [`rimworld-story-design`](skills/rimworld-story-design/SKILL.md) | 构思或审阅剧情、开局和事件链，确认触发入口、分支与结局，交付状态图 |
| [`rimworld-quest-build`](skills/rimworld-quest-build/SKILL.md) | 落地已构思的任务和事件，核实游戏支持，连接任务信号、状态继承和结算 |
| [`rimworld-map-build`](skills/rimworld-map-build/SKILL.md) | 制作独立场景或任务地点，配置地形、建筑结构、刷出物、Pawn、防御和出口 |
| [`rimworld-art`](skills/rimworld-art/SKILL.md) | 检查穿戴贴图与身体对位，或验收飞行、悬浮、遮挡等动态渲染 |
| [`rimworld-sound`](skills/rimworld-sound/SKILL.md) | 制作自定义音效，检查循环、动画同步和停止或恢复条件 |
| `rimworld-release` | 核对成果、依赖与资源来源，生成本地发行目录、清单和收据 |
| `rimworld-publish` | 用户授权后将经核验的发行目录上传到 Steam 工坊；可用同一记录续传 |

## 安装

### Cursor

从仓库导入市场并安装 `rimworld-moddev`，或选择仓库根目录作为本地插件。也可用下方的纯技能安装方式。 [Cursor 插件文档](https://cursor.com/docs/plugins)

安装后可在 Agent 对话输入 `/rimworld-help` 或 `/rimworld-mod`，也可描述目标让代理匹配技能。[Cursor 技能文档](https://cursor.com/docs/skills)

### Codex、Claude Code、ZCode 与 Antigravity

- Codex 用 `codex plugin marketplace add pxy6666/Rimworld-ModDev-skill` 注册市场，再用 `codex plugin add rimworld-moddev@rimworld-moddev-skill` 安装。
- Claude Code 用 `/plugin marketplace add pxy6666/Rimworld-ModDev-skill` 注册市场，再用 `/plugin install rimworld-moddev@rimworld-moddev-skill` 安装。
- ZCode 在插件市场添加本仓库并安装 `rimworld-moddev`。
- Antigravity 在克隆后的仓库根目录执行 `agy plugin validate .`、`agy plugin install .` 和 `agy plugin list --json`。

### GitHub Copilot CLI

注册市场后安装根目录插件。本地安装时，把第一条命令的仓库名换成含 `marketplace.json` 的仓库绝对路径。

```powershell
copilot plugin marketplace add pxy6666/Rimworld-ModDev-skill
copilot plugin marketplace browse rimworld-moddev-skill
copilot plugin install rimworld-moddev@rimworld-moddev-skill
copilot plugin list --json
```

从 GitHub 安装的版本可用 `copilot plugin marketplace update rimworld-moddev-skill` 刷新市场，再用 `copilot plugin update rimworld-moddev` 更新。已有项目级同名技能时，Copilot 会优先加载项目级技能。 [Copilot CLI 插件文档](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-plugin-reference)

### 手动安装纯技能

克隆或下载本仓库，将根目录 `skills/` 内**所有技能文件夹和 catalog.json 整体复制**到目标 mod 工程的 `.agents/skills/`。这个安装方式仅需技能目录。

```text
YourMod/
└── .agents/skills/
    ├── catalog.json
    ├── rimworld-16-mod/
    ├── rimworld-16-debug/
    ├── rimworld-17-mod/
    ├── rimworld-17-debug/
    ├── rimworld-17-migrate/
    ├── rimworld-help/
    ├── rimworld-setup/
    ├── rimworld-mod/
    ├── rimworld-debug/
    ├── rimworld-story-design/
    ├── rimworld-quest-build/
    ├── rimworld-map-build/
    ├── rimworld-art/
    ├── rimworld-sound/
    ├── rimworld-release/
    └── rimworld-publish/
```

保留各技能中的 `references/`、`scripts/` 和 `data/`。已有同名技能时先确认来源，再替换旧版的整套技能。

本说明采用工程级 `.agents/skills/` 安装。会话中可直接要求“请使用 rimworld-help”，或指定对应版本技能；更新未显示时按客户端方式重新发现或开启新会话。其它安装方式以客户端文档为准。[OpenAI 技能文档](https://learn.chatgpt.com/docs/build-skills)

Cursor 也支持项目级 `.agents/skills/` 与 `.cursor/skills/`。两客户端在同一工程使用时可共享前者。单纯打开下载后的本仓库，不等于把技能安装进你的 mod 工程。[Cursor 技能目录](https://cursor.com/docs/skills)

手动复制是插件市场之外的备选方式。其它平台需支持相应技能加载，并具有工程文件访问与执行能力。

## 第一次使用

在实际 mod 工程中开始会话。提供已有项目位置、RimWorld 版本、游戏安装路径及有关 DLC；新工程也可以让代理先整理身份和结构。需要参考上游时提供其名称、路径或仓库，以及你想调用、衍生还是修正什么。

不知道环境是否准备好，可先说：

```text
请使用 rimworld-help。我要为 RimWorld 1.6 制作一个独立 mod。
先检查当前工程与所需环境，说明缺什么，再带我整理需求和计划。
```

明确制作目标时可以这样开始：

```text
请使用 rimworld-16-mod，制作一把可以直接远程投掷的吸血飞刀，目标1.6。
命中造成伤害后为使用者恢复生命，贴图复用原版。
先确认实际攻击类型与实现路径，再给我计划；不要立即制作。
伤害由我选择，其余未定数值参考原版决定，使用混合模式。
```

无需自己填写内部类名、全部 XML 或完整美术规格。代理负责技术查证；玩法取舍、必要资源来源和未定数值按你选的模式解决。

### 剧情、任务与地图

直接在制作需求里说明要做剧情、任务、事件或地图场景，主制作流程会按目标引入对应专项。也可以直接点名技能，从当前进度开始。

- 只有构思时，可以说「我想做一条从调查异象开始的剧情。先一起确认触发入口和结局，给我一张可以审阅的状态图。」
- 有任务方案时，可以说「用 `rimworld-quest-build` 落地这份设计，先查证触发、分支和读档后的状态，再列出需要的地图和其他待制作项。」
- 只做地图时，可以说「用 `rimworld-map-build` 制作任务地点。按我给的布局配置结构、物品、Pawn 和防御，并核对出口与任务结算如何连接。」

策划确定后可交给任务实现，涉及场景时再调用地图技能。任务制作中新想到的物品或美术资源可记入待制作清单，再回到对应制作入口。

随技能提供两套中文文案 prompt。「中文剧情文本」适用于公告、对白、信件和任务提示。「中文物品文本」适用于物品和建筑说明、研究说明与属性面板，分别处理物件用途、技术变化和可核实的数值。 [玩家可见中文文案参考](skills/rimworld-mod/references/player-facing-text.md)

### 迁移与重做怎样选择

迁移时，先选择 **A 基本兼容**（保留约定功能、修复阻断和失效）或 **B 改进实现**（按选定目标评估新接口和必要重做）。未说明时代理会给选项，并澄清必须保留的功能、1.6支持、旧档与有关依赖，不自行默认。

需要重做界面/逻辑时，还要确认本次验收到哪里：

| 交付 | 验收边界 |
| --- | --- |
| 原型/技术交付 | 源码/配置及适用静态、编译检查；游戏未测明确列未验证 |
| 目标功能可用 | 实际操作触发预期结果，检查首次/重复及相关生命周期 |
| 可发行交付 | 功能可用，加选定版本/组合、资源和发行包检查；不自动上传 |

迁移程度与验收范围分别记录。局部重做不自动升级为整包改进；编译通过不能当作已可玩。代理会确认必测操作、预期、可接受保留项和测试分工，沿用已有选择，不重复问已决定的问题。

```text
请使用 rimworld-17-migrate，为这个1.6 mod增加1.7支持。
先让我选择迁移程度并梳理必须保留的功能。
如果需要重做设置界面，先确认验收范围和游戏测试分工，再给具体计划。
```

## 制作过程

1. 分解需求，判断内容的真实用途、类型、触发与执行链，初步判断是否需要 C#。
2. 对关键不确定方向给玩家选项，分析原版或上游 mod 提供的接口。
3. 复用有效证据，优先 MCP 小查询；必要时核对 XML、源码/DLL 或运行时 Def，形成配置契约与记录。
4. 展示经过技术自检的具体计划，确认计划与制作模式后进入制作；已有明确同意或自主规划实施委托可沿用。
5. 每个功能块核对类型/契约、补真正缺项、准备必要资源、制作并复查。
6. 检查整体获取、触发、组合与相关存档/视觉，准确报告通过、失败或未验证项。

独立的取证、已确认功能或审查任务可交给工具支持且获授权的子 agent；先固定依赖与文件归属，公共配置、合并和最终验收统一协调。没有子 agent 能力时按同一边界串行执行。

制作模式只处理真正未定项：

| 模式 | 谁决定 |
| --- | --- |
| 用户控制 | 代理提出有依据的候选与影响，玩家选择 |
| CLI 决定 | 在授权范围内参照同用途、匹配版本的原版或已选上游，并记录理由 |
| 混合 | 玩家锁定关键项，其余明确委托代理 |

已给定的合法 `0`/`false` 不算缺项；已满足目标的继承/默认不用重复填。字段常见不等于必填，少见不等于无效。“数值你定”也不自动代替整个计划确认。

### 迁移必须带上原内容

迁移先冻结旧版内容基线，再为1.7落实原有Def、补丁、语言与资源的实体副本或有效共享；只改About和编译DLL不算内容迁移完成。已有共享根无需机械搬动，但必须证明目标版本实际选择了它。

LoadFolders写内容根，如`1.7`，游戏会在其下找`Defs`等目录；写`1.6/Defs`会找`1.6/Defs/Defs`。显式分支不自动补根/Common。开发期链接不等于可移植发行文件，最终包需实体内容及逐版核对。

技能附带`rimworld-debug/scripts/content_load.py`，可在项目中保存旧版审计并对照新版本：

```text
python <当前rimworld-debug目录>/scripts/content_load.py check --root <mod根> --target 1.6 --out <mod根>/.local/content-before.json
python <当前rimworld-debug目录>/scripts/content_load.py check --root <mod根> --target 1.7 --baseline-file <mod根>/.local/content-before.json
```

它检查磁盘内容根、角色文件、命名Def差集和链接风险；条件组合、Assets.zip/ContentPacks、XML补丁执行与游戏行为分别留未验证，不能把静态通过当成已可玩。纯系统mod可以无Def，检查保留的是原功能所需内容。

### 六种制作范围

| 范围 | 允许的主要工作 |
| --- | --- |
| L1 | 原版/已有自身内容的局部数据、贴图、声音或文案修改 |
| L2 | 原版/DLC XML 内容，不新增自己的 DLL |
| L3 | 原版/DLC C# 逻辑、系统或显示功能，Def 按需出现 |
| L4 | 基于上游的 XML/资源引用、衍生或补丁 |
| L5 | 调用上游代码、衍生逻辑或 C# 兼容补丁 |
| L6 | 在授权内直接编辑上游工程 |

它们限定修改范围，不是必须逐级执行的六步。完整 mod 可以混合多个功能块；库型与内容型 mod 都可能提供可调用的代码或可引用的配置。

### 连续添加内容

后续可以直接要求“继续上次功能”或“给这个 mod 增加一个工作台”。代理从项目概览、功能记录、引用索引和检查点恢复，只补查受影响项，不每次重走全部查询。小项目可共用一份短记录。

每次增量完成后交付并等待新需求。要求中止某部分时保存停止位置与遗留项；再次继续时核对实际文件和证据。项目文档不替代真实实现，来源/版本变化会使相关证据失效。

## 工具与资源准备

普通换图沿用资源短流程，批量换款和多方向组合进入 GFX 批次流程。更换实际穿戴图、头饰或改变飞行、悬浮等动态效果时，主流程会进入美术专项。例如可以说「替换这件帽子的穿戴图，重点检查侧面旋转后的对位」或「检查无人机起飞、越过建筑和降落时的轨迹、遮挡与透明边」。 [资源短流程](skills/rimworld-mod/references/assets.md) · [GFX 批次流程](skills/rimworld-mod/references/gfx-workflow.md) · [美术专项](skills/rimworld-art/SKILL.md)

新增物品贴图默认参照同类原版物品。做扩展 Mod 时，可以指定上游 Mod、某个 Def 或贴图路径，并说明适用于本次还是整个物品系列。例如「这批装备沿用上游 Mod 的配色、线条和材质分区，造型按新物品需求设计」。生成贴图时把这些约束写进提示词，按实际显示尺寸审阅代表稿后再扩展变体。 [贴图风格与参考来源](skills/rimworld-mod/references/texture-style.md) · [图像流程](skills/rimworld-mod/references/image-pipeline.md)

普通单次音效的复用或换绑沿用资源短流程。新增自定义音效、循环或动画同步时进入 [音效专项](skills/rimworld-sound/SKILL.md)。例如可以说「机器工作时播放循环声，重复启动要保持一条声源，取消工作或拆除机器时停播」。音效文件试听和游戏内触发分别验收。

按任务使用 [RimSage](https://github.com/realloon/RimSage)、[RimSearcher](https://github.com/kearril/RimSearcher)、[DecompilerServer](https://github.com/pardeike/DecompilerServer) 或已有检索工具，不要求同时安装全部能力。原始 XML、源码/DLL 和运行时 Def 各回答不同问题；MCP 不可用或版本不匹配时记录回退原因及剩余缺口。

游戏路径和相关程序集由使用方提供。C# 任务才准备相应的构建环境。贴图、声音和文本只请求本功能真正需要的部分，允许经确认的原版或上游运行时资源引用。项目可以记下生图来源偏好，使用时再检查当前工具。

需要查当前安装时，按 [本地批量查证](skills/rimworld-mod/references/local-lookup.md) 查询 Def、父模板、类型、成员和静态引用。XML 查询只需 Python；首次构建 DLL 索引才需可用 .NET SDK，需要方法体时才按构建缓存反编译结果。缓存保存在本机。精选 `catalog.py` 仍可用于已记录的构建基线，迁移方向由 `compatibility.py` 查询。查不到不等于接口删除，静态资料不代替游戏实测。

此仓库分发技能、查询脚本、精选资料和发行打包器。提到的工程 `tools/preflight.ps1`、`tools/mod.ps1`、统计查询或资源导入助手，只有目标工程实际提供时才使用。

## 发行与 Steam 工坊

先用 [rimworld-release](skills/rimworld-release/SKILL.md) 核对游戏验收记录并打包。项目没有配套打包器时，从本仓库完整 checkout，以 Python 3.11+ 运行 `python <checkout>/tools/mod_cli.py package --root <Mod工程根> --target 1.7`，目标为 1.6 时替换参数。它会在工程下生成发行目录、文件哈希和发行收据。

用到身体或头部参考图时，将其路径与 SHA-256 登记到项目的 `.local/art-references.json`。打包器检查实际暂存的发行文件，按路径或哈希发现误放的副本时中止。重新编码的衍生图仍需核对来源与许可。 [清单格式](skills/rimworld-release/references/package.md#仅供参考的美术素材)

使用 [rimworld-publish](skills/rimworld-publish/SKILL.md) 离线制定计划，核对具体发行目录及其验收记录、目标物品和明确选定的页面改动。更新默认只提交 Mod 内容；已存在的页面字段按用户明确选择修改。确认计划并授权后，使用已登录的 Windows Steam 桌面客户端上传。保留本地 journal 以续传；结果未知时先查证再继续。[上传与恢复](skills/rimworld-publish/references/upload.md)

需要补充前置说明时，用 `--append-requirements` 追加到已选描述。需要登记工坊必需项目或 DLC 时，单独选 `--add-dependencies`，上传后回读验证。明确选中的超限图片可用 Pillow 离线压缩。用 `inspect` 只读检查页面与依赖，新建上传完成后可用 `bind` 将新 ID 保存到源工程。

## 更新与反馈

从 1.6.x 升级时，先停用或卸载 `rimworld-moddev-basic` 或 `rimworld-moddev-image`，刷新市场，再安装 `rimworld-moddev`。手动安装的用户用根目录 `skills/` 替换旧的整套技能。已安装新插件的用户后续从同一入口更新。

发行前仍需游戏验收。上传工坊、更改游戏启用列表或启动游戏需要相应任务授权，不由安装技能自动执行。欢迎通过 Issues 提交问题，附客户端、游戏/上游版本、相关需求及必要的脱敏日志片段。

## English quick start

RimWorld ModDev Skill covers mod development, debugging, migration and release for RimWorld 1.6 and 1.7. Skill package version **1.7.0** includes apparel alignment, dynamic rendering and sound effects, plus installation through GitHub Copilot CLI.

Install `rimworld-moddev` as a single plugin. Image generation is used when the task calls for it and an authorized image tool is available.

For skills-only setup, copy the contents of the repository's root `skills/` into your mod project's `.agents/skills/`, including `catalog.json`, references, scripts and data. When upgrading from 1.6.x, disable or remove the old Basic or Image plugin, refresh the marketplace and install `rimworld-moddev`.

Start with `rimworld-help` or `rimworld-setup`. For development, provide your game version, project/game paths, intended player behavior, constraints, and any selected upstream mods. Choose user-controlled values, agent-decided values, or a mixed mode. The agent establishes the actual content type, verifies templates/defaults and interfaces, records a concrete plan, and obtains confirmation before implementation unless an applicable prior approval or explicit delegation already exists.

Describe any story, quest, incident or map work in your mod request to route into the relevant workflow. You can also call `rimworld-story-design` for story outlines and state diagrams, `rimworld-quest-build` for signals and persistent quest state, or `rimworld-map-build` for sites, structures and spawns. The skills include separate Chinese writing prompts for story text and for item, research and stat text. [Player-facing text guide](skills/rimworld-mod/references/player-facing-text.md)

Use `rimworld-art` for apparel alignment or dynamic rendering checks. Simple texture replacements follow the regular asset workflow. [Art workflow](skills/rimworld-art/SKILL.md)

New item textures default to comparable vanilla assets. For add-on mods, specify an upstream mod, a Def, or representative files and which visual traits to inherit. For generation, the workflow turns those observations into prompt constraints and checks a representative draft at its intended display size. [Texture style and references](skills/rimworld-mod/references/texture-style.md)

Use `rimworld-sound` for custom clips, looping sounds and animation sync. The shared asset workflow covers simple one-shot reuse. [Sound workflow](skills/rimworld-sound/SKILL.md)

For migration, choose basic compatibility or improved implementation; if unspecified, the agent asks. For a rewrite, agree on technical delivery, usable target functionality, or release readiness, including relevant test cases and who supplies game-test evidence. These choices are independent; compilation is not gameplay acceptance. Independent work can be delegated to available, authorized subagents.

Project records support incremental additions and resuming work. Evidence is reused only while its source and conditions remain valid. The repository includes selected build catalogs, query scripts and a release packager.

For Workshop publishing, prepare a checked release directory with `rimworld-release`. Use `rimworld-publish` to plan and authorize an upload of that exact directory. Existing page fields are changed only when selected explicitly. Upload uses the Windows Steam desktop session. Keep the journal to resume a failed attempt, and verify ambiguous outcomes before retrying. [Upload and recovery](skills/rimworld-publish/references/upload.md)

Choose `--append-requirements` to extend selected descriptions or `--add-dependencies` to add missing Workshop items and DLC. Oversized selected images can be compressed offline with Pillow. Use `inspect` to read the current page and dependencies, and `bind` to record a new item ID in the source project after uploading.
