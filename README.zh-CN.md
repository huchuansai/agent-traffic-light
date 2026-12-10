# Agent Traffic Light · 智能体红绿灯

[English](README.md) · [技能正文](skills/agent-traffic-light/SKILL.md) · MIT

用一套标准 Agent Skill，在不同智能体里保持一致的任务编号与状态：

```text
[01🟡] 排查启动缓慢    思考、分析中
[01🧩] 排查启动缓慢    正在执行
[01🔴] 排查启动缓慢    等待输入或解除阻碍
[01✅] 排查启动缓慢    已完成
```

同一会话的编号保持不变，状态随进展切换。支持自定义图标、完成后继续、明确要求时重新编号。

## 安装

已安装 Node.js **22.20 或以上版本**时：

```sh
npx skills add huchuansai/agent-traffic-light --skill agent-traffic-light
```

按安装器提示选择智能体和项目/全局范围。也可指定常见平台：

```sh
npx skills add huchuansai/agent-traffic-light --skill agent-traffic-light -a codex cursor antigravity
```

加 `-g` 可安装到用户范围。技能本身是 Markdown，运行时不依赖 Node.js、Python、插件、账号或联网。

**WorkBuddy：**在 [Releases](https://github.com/huchuansai/agent-traffic-light/releases) 下载 `agent-traffic-light-v1.0.0.zip`，通过「技能 → 添加/导入」导入。包内是 `agent-traffic-light/SKILL.md` 和平台参考文件。具体入口以客户端版本为准；CodeBuddy 另外支持项目下的 `.codebuddy/skills/`，不要直接假设两个产品的目录完全一样。

手动安装时，把本仓库 `skills/agent-traffic-light/` 复制到目标智能体文档规定的技能目录。原有 `codex-traffic-light` 与新版都管理同一会话时，选择其中一个启用，避免重复管理。

## 使用

对智能体说：

> 在当前会话启用 agent-traffic-light。后续轮次保留编号，并根据任务进展同步状态。

之后正常提需求即可：

- 「等我确认」→ 🔴。
- 「继续修改」→ 🧩。
- 「把这个任务标为完成」→ ✅。
- 「执行中用 🚧」→ 修改展示图标。
- 「把这个项目里使用红绿灯的任务从 01 重新编号」→ 在宿主能列出并重命名这些任务时执行。

要让新会话也持续采用这套规则，可以在宿主的持久指令或始终应用的规则中加入：

> 每个任务开始及生命周期切换时，应用已安装的 agent-traffic-light 技能，并与任务专用技能同时使用。

安装 skill 不等于安装后台插件。是否自动加载由宿主决定；本仓库不会自动改写全局规则或其他技能。

## 通用能力与限制

| 平台 | 安装方式 | 展示方式 |
| --- | --- | --- |
| Codex | Skills CLI 或宿主技能目录 | 有标题工具时同步原生标题，否则显示对话状态行 |
| Antigravity | Skills CLI、项目 `.agents/skills/` 或全局 `~/.gemini/config/skills/` | 以当前会话实际暴露的标题工具为准，否则显示状态行 |
| Cursor | Skills CLI 或文档规定的技能入口 | 有标题工具时使用，否则显示状态行 |
| WorkBuddy | 导入本地技能包 | 有标题工具时使用，否则显示状态行 |
| CodeBuddy | 导入或项目 `.codebuddy/skills/` | 有标题工具时使用，否则显示状态行 |
| 其他兼容 Agent Skills 的智能体 | 导入或复制同一技能目录 | 有受支持的标题操作时使用，否则显示状态行 |

**通用的是状态规则与技能格式，各平台并没有统一的侧栏改名 API。** 技能不修改聊天数据库，不注入 UI，也不会为改标题自动安装扩展。不能列出其他会话时，编号只在当前会话有效，不宣称跨智能体、跨设备全局唯一。

上述技能格式和安装方式已对照官方资料核对，不代表已经在每个客户端完成端到端运行验证。[验证场景](docs/VALIDATION.md)记录了应检查的行为；仓库保留四种状态与编号约定，原本机 `codex-traffic-light` 不会因发布新版而被覆盖。

## 开源分发

GitHub 仓库是发布源，Skills CLI 可直接安装。[skills.sh 根据安装统计自动收录](https://skills.sh/docs/faq)，不通过向列表仓库提交 PR 上架；其他精选仓库需要单独满足维护者的收录规则。详见[发布说明](docs/PUBLISHING.md)。

反馈兼容问题时，请提供客户端名称与版本、可用的标题工具、预期及实际行为，无需上传聊天内容或凭据。平台实现应使用公开支持的接口并保持可选。

平台文档和规范来源见 [English README 的 Sources](README.md#sources)。
