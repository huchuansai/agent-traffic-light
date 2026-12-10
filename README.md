<div align="center">
  <img src="docs/images/logo.svg" width="80" alt="Agent Traffic Light 标志" />
  <h1>Agent Traffic Light</h1>
  <p><strong>让智能体任务的状态，一眼可见。</strong></p>
  <p>🟡 正在思考中 · 🟡 正在执行中 · 🔴 正在等待中 · ✅ 已完成</p>
  <p><strong>简体中文</strong> | <a href="README_EN.md">English</a></p>
  <p><a href="https://github.com/huchuansai/agent-traffic-light/releases/latest">v1.2.0 稳定版</a> · <a href="LICENSE">MIT 开源</a> · 标准 Agent Skills · 技能无运行时依赖</p>
  <p><a href="#安装与启用">安装与启用</a> | <a href="#状态与效果">状态与效果</a> | <a href="#主要功能">主要功能</a> | <a href="#平台支持">平台支持</a> | <a href="docs/EXAMPLES.zh-CN.md">用例指南</a></p>
</div>

![四种状态：黄色圆点思考、黄色实心圆点执行、红色圆点等待、绿色对勾完成](docs/images/states-zh-CN.svg)

这是一个**公开、开源、跨智能体的任务状态技能**。支持 Codex、Antigravity、Cursor、WorkBuddy 等能加载标准 `SKILL.md` 的宿主。有标题工具时同步原生标题，否则在对话中显示状态行。

## 安装与启用

### 方式一：整段复制给 Agent（推荐）

**复制下面整段提示词，直接发给你正在使用的智能体。** 安装、检查和当前会话启用可一次说明清楚：

```text
请帮我安装并启用 Agent Traffic Light：
https://github.com/huchuansai/agent-traffic-light

先阅读仓库 README.md 和 docs/INSTALL_AGENT.md。
识别我当前使用的智能体，优先使用已有的兼容 Node.js 和 Skills CLI，
只为当前智能体安装 agent-traffic-light，默认使用用户级范围。
没有兼容运行环境时，按指南使用标准技能目录或正式 Release 导入包，
不要为安装这个 Markdown 技能强行升级系统 Node.js。
保留其他技能、账户设置、聊天记录、全局规则以及已有任务编号，
不要强制退出或重启客户端。
安装后核对技能名称、版本和实际安装路径，读取 SKILL.md，
在当前会话启用，并告诉我使用的是原生标题还是对话状态行。
若必须由我手动导入，请只说明那个必要步骤，不要声称已经安装成功。
```

详细流程见 **[Agent 安装指南](docs/INSTALL_AGENT.md)**。该指南同时覆盖已有本地目录、CLI 安装、无 Node.js 的目录安装和 WorkBuddy 导入。

### 方式二：自己运行安装命令

已有 Node.js **22.20+** 时，使用 [Skills CLI](https://github.com/vercel-labs/skills)：

```sh
npx skills add huchuansai/agent-traffic-light --skill agent-traffic-light
```

按提示选择宿主和安装范围。下面以 Codex 用户级安装为例；Cursor、Antigravity、CodeBuddy 对应把 `codex` 换成 `cursor`、`antigravity`、`codebuddy`：

```sh
npx skills add huchuansai/agent-traffic-light --skill agent-traffic-light -g -a codex -y
```

不加 `-g` 时默认安装到项目范围。技能本身只是 Markdown，使用时不需要 Node.js、Python、额外插件、账号或联网。

### 方式三：下载技能包导入

在 [Releases](https://github.com/huchuansai/agent-traffic-light/releases/latest) 的 Assets 中下载 **`agent-traffic-light-v1.2.0.zip`**，通过客户端的技能导入入口安装。WorkBuddy 使用其「技能 → 添加/导入」入口，具体菜单以版本为准。

请选择命名为 `agent-traffic-light-v*.zip` 的**技能包**，不要把 GitHub 自动生成的整个源码 ZIP 当成技能包。包内包含 `SKILL.md`、平台参考和 MIT 许可。

### 安装后，复制这句开始使用

```text
在当前会话启用 agent-traffic-light，保留已有编号和任务标题，
按实际进展切换 🟡 思考、🟡 执行、🔴 等待、✅ 完成。
```

希望新会话也采用时，可以自行把下面一句加入宿主的持久指令或始终应用规则：

```text
每个任务开始及生命周期切换时，应用已安装的 agent-traffic-light 技能，
并与任务专用技能同时使用。
```

## 状态与效果

| 符号 | 形状与颜色 | 状态 | 何时使用 |
| --- | --- | --- | --- |
| 🟡 | 黄色实心圆点 | 正在思考中 `thinking` | 阅读、理解、分析和规划。 |
| 🟡 | 黄色实心圆点 | 正在执行中 `active` | 开始执行已授权的修改或实质性操作。 |
| 🔴 | 红色实心圆点 | 正在等待中 `waiting` | 因必要输入、确认、明确暂停或实际阻碍而停止推进。 |
| ✅ | 绿色方框对勾 | 已完成 `completed` | 交付请求结果并完成相应检查，或用户明确要求标记完成。 |

状态说明的展示形式：

```text
[42🟡] 正在思考中
[42🟡] 正在执行中
[42🔴] 正在等待中
[42✅] 已完成
```

这里是状态说明文案，真实任务保留原有标题，例如 `[42🟡] 项目文档更新`；`42` 只是示例编号。**黄色同时表示思考和执行，绿色对勾表示完成。** 思考与执行切换时，标题图标不变，具体阶段由进展文案说明。Emoji 的具体字形随宿主字体变化。

<table>
  <tr>
    <td width="50%"><img src="docs/images/active-running.gif" alt="黄色圆点呼吸的执行中动效示意" /><p><strong>执行中动效示意</strong>：用于文档展示。标题中的 🟡 是静态字符，不依赖后台高频改名。</p></td>
    <td width="50%"><img src="docs/images/lifecycle-zh-CN.svg" alt="思考、执行、等待、完成的切换流程" /><p><strong>按实际进展切换</strong>：思考与执行共用黄色；等待是可选分支，收到必要输入后继续执行。</p></td>
  </tr>
</table>

## 主要功能

- **四种状态**：把理解任务、执行操作、等待输入和完成交付区分开。
- **稳定编号**：状态切换、完成后追问时保留当前会话编号；支持用户指定编号。
- **跨平台展示**：发现可用的原生标题工具时使用；没有时使用对话状态行。
- **用户控制**：支持明确暂停、继续、标记完成和自定义图标。
- **按范围重新编号**：宿主能列出并改名时，只调整用户指定范围内的受管任务。
- **轻量安装**：标准技能目录、Skills CLI 和导入 ZIP 共用同一份技能正文。

## 三个直接可用的例子

| 你发给 Agent 的话 | 预期变化 |
| --- | --- |
| 「分析我提供的内容，给出结论，不修改文件。」 | 🟡 分析 → ✅ 交付结论。 |
| 「先给实施计划，等我确认后再修改。」 | 🟡 规划 → 🔴 等待；确认后 🟡 执行 → ✅ 交付。 |
| 「把我提供的会议纪要整理成行动清单，保存到指定文件。」 | 🟡 理解材料 → 🟡 整理与保存 → ✅ 交付文件。 |

完整可复制提示词、界面前后效果与真实操作记录见 **[用例与真实结果](docs/EXAMPLES.zh-CN.md)**。

## 平台支持

| 宿主 | 推荐安装方式 | 可见效果 |
| --- | --- | --- |
| Codex | Skills CLI 或标准技能目录 | 有标题工具时更新任务标题，否则显示状态行。 |
| Antigravity | Skills CLI、`.agents/skills` 或 `~/.gemini/config/skills` | 使用当前会话实际提供的标题能力，否则显示状态行。 |
| Cursor | Skills CLI 或宿主技能入口 | 有标题能力时使用，否则显示状态行。 |
| WorkBuddy | 正式 Release 技能包导入 | 有标题能力时使用，否则显示状态行。 |
| CodeBuddy | Skills CLI、导入或 `.codebuddy/skills` | 有标题能力时使用，否则显示状态行。 |
| 其他 Agent Skills 宿主 | 导入或复制同一技能目录 | 遵循相同规则，使用宿主实际提供的展示能力。 |

安装成功不代表宿主一定提供原生标题工具；实际完成的验证范围见 [验证记录](docs/VALIDATION.md)。

## 更新与卸载

通过 Skills CLI 用户级安装时：

```sh
npx skills update agent-traffic-light -g
npx skills remove agent-traffic-light -g -a codex -y
```

卸载命令中的宿主名称应与安装时一致；项目级安装去掉 `-g`。手动导入的技能通过同一客户端的技能管理入口更新或移除。

v1.2.0 的思考与执行共用 🟡 黄色圆点，完成仍为 ✅。升级时识别 v1.0.0、v1.1.0 的旧执行标记，保留编号与标题。用户明确配置过的自定义图标仍以用户选择为准。

## 常见问题

**为什么安装后没自动显示？** 安装与加载由宿主管理。通过宿主支持的方式重新加载技能或新建会话，再明确说一次「启用 agent-traffic-light」。

**它能让所有客户端的侧栏标题都变吗？** 原生改名需要宿主暴露标题工具；没有时显示对话状态行，不修改聊天数据库。

**编号是不是跨设备、跨智能体全局唯一？** 只在可观察的任务列表范围内编号；无法读取任务列表时，编号仅在当前会话内有效。

**工具还在运行，要不要显示红灯？** 不需要；只有确实暂停推进时才使用等待状态。检查失败且仍有必需工作时，也不能直接标为完成。

## 真实截图

<details>
<summary>展开查看真实公开仓库和发布结果</summary>

![真实中文首页：整段复制给 Agent 的安装提示和复制按钮](docs/images/agent-install-entry.jpg)

![公开仓库截图，可见 Public 标识](docs/images/github-public.jpg)

![真实 Release 页面和技能包下载](docs/images/github-release.jpg)

截图与说明插图的来源见 [图片说明](docs/images/README.md)。

</details>

## 文档与开源

- [English README](README_EN.md)
- [Agent 安装指南](docs/INSTALL_AGENT.md)
- [用例与真实结果](docs/EXAMPLES.zh-CN.md)
- [验证记录](docs/VALIDATION.md) · [发布与目录收录](docs/PUBLISHING.md)
- [技能正文](skills/agent-traffic-light/SKILL.md) · [MIT License](LICENSE)

首页组织、双语切换与「整段复制给 Agent 安装」入口参考了 [Agy Powertools](https://github.com/WhiteBr1ck/agy-powertools)；本项目的状态规则与图示为独立实现。格式遵循 [Agent Skills 规范](https://agentskills.io/specification)，分发使用 [Skills CLI](https://github.com/vercel-labs/skills)。
