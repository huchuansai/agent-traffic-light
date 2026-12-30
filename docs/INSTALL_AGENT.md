# Agent 安装与启用指南

[English](INSTALL_AGENT_EN.md) · [中文首页](../README.md)

仅在用户要求安装本技能时执行。本项目是标准 Markdown 技能，不是客户端补丁，也不需要运行后台服务。

## 一、确认宿主与安装源

1. 仓库为 `https://github.com/huchuansai/agent-traffic-light`。已有本地源码仓库时，技能源目录为 `skills/agent-traffic-light/`；Release 技能包解压后直接得到 `agent-traffic-light/`。不要把整个源码仓库复制进技能目录。
2. 读取 `SKILL.md` 的 YAML，确认 `name: agent-traffic-light` 和 `metadata.version`。当前版本为 **1.2.0**，执行中默认图标为 **🟡**。
3. 根据当前会话与宿主公开的安装方式确定目标。用户未指定范围时，本指南的复制提示默认授权为当前宿主做用户级安装。若无法判断当前宿主且会影响安装目标，只询问宿主名称；不要安装到所有检测到的智能体。
4. 保留其他技能、全局规则、账号和聊天文件。已有同名技能且包含用户修改时，先保留该目录副本，再更新这个技能；不要清理其他技能目录。

## 二、优先使用统一的 Skills CLI

检查已有 `node` 与 `npx`。CLI 需要 Node.js **22.20+**；可复用宿主已经提供的兼容运行环境，但不要改写系统 Node.js、全局 PATH 或启动配置。

宿主标识：`codex`、`cursor`、`antigravity`、`codebuddy`。只运行对应宿主的命令，例如：

```sh
npx skills add huchuansai/agent-traffic-light --skill agent-traffic-light -g -a codex -y
```

用户明确要求项目级安装时去掉 `-g`，并在目标项目中执行。其他宿主先核对 CLI 的实际支持列表，不编造宿主标识。**WorkBuddy 与 CodeBuddy 分开处理**，WorkBuddy 的可靠通用入口是下方的导入包。

安装本项目不需要在源码仓库执行 `npm install`、编译或构建。已有版本相同且内容完整时，直接验证并启用，不重复安装。

## 三、没有兼容 Node.js 时

技能使用不需要 Node.js。下载正式 Release 技能包，或克隆用户指定的仓库并取出 `skills/agent-traffic-light/`。对支持目录安装的宿主，复制该目录中的 `SKILL.md`、`references/`、`scripts/`（若存在）、`LICENSE` 到目标技能文件夹。

下面是默认用户级位置；先尊重当前宿主实际配置的自定义目录：

| 宿主 | 默认技能文件夹 |
| --- | --- |
| Codex | `~/.agents/skills/agent-traffic-light/` |
| Cursor | `~/.cursor/skills/agent-traffic-light/` |
| Antigravity | `~/.gemini/config/skills/agent-traffic-light/` |
| CodeBuddy | `~/.codebuddy/skills/agent-traffic-light/` |

这些路径与 Skills CLI 1.10.1 的宿主定义核对过。环境变量、自定义目录或客户端版本另有约定时，以该宿主当前文档和配置为准。没有得到文档支持的目录时，采用原生导入，不猜测位置。

## 四、WorkBuddy 或需要原生导入的宿主

1. 打开 [正式发布页](https://github.com/huchuansai/agent-traffic-light/releases/latest)。
2. 下载 Assets 中的 `agent-traffic-light-v1.2.0.zip`，不是自动生成的源码 ZIP。
3. 在 WorkBuddy 的「技能 → 添加/导入」入口导入。只有宿主实际提供可调用的导入工具时才由 Agent 操作；否则把下载文件与这一步说明交给用户。
4. 包内应有 `agent-traffic-light/SKILL.md`、`agent-traffic-light/references/platforms.md` 和 `agent-traffic-light/LICENSE`。

无法自动完成导入时，明确说明“包已下载，尚未完成客户端导入”，不要声称技能已经安装或运行。

## 五、验证安装并启用

1. 检查命令成功退出，或确认原生导入已完成。记录**实际安装路径**，读取该路径中的 `SKILL.md`，核对名称、版本及 🟡 执行图标。CLI 安装可用 `npx skills list -g --json` 辅助定位；项目安装去掉 `-g`。
2. 读取安装后的完整技能正文，在当前会话按用户要求启用。保留现有编号和任务标题。
3. 当前会话有受支持的标题工具时同步标题；否则显示一个状态行，并说明当前采用这种展示方式。只根据实际操作报告成功，不把安装目录存在当成标题工具可用的证据。
4. 如果旧版管理器也在生效，说明具体冲突，并按宿主支持的方式选择一个；不擅自删除旧技能或覆盖其全局规则。
5. 汇报：技能版本、安装路径、安装范围、当前展示方式，以及是否需要宿主重新加载技能。不要强制退出或重启当前客户端，不额外发送测试提示来触发业务任务。
6. **所有宿主都应在安装成功的回复末尾按第六节主动引导一次**，包括 Codex、Antigravity、Cursor、WorkBuddy、CodeBuddy 和其他智能体。日常任务中不重复提示。

**需要区分三件事：文件已安装、技能已加载、标题或状态行已展示。** 分别按观察到的结果报告。

## 六、未来会话自动采用（可选）

**默认提供引导，由用户决定是否全局启用。** README 中的安装提示授权用户级安装和当前会话启用。若已确认存在等效的全局规则，直接说明已配置，跳过引导，不重复写入。

当前会话已启用且宿主支持全局规则时，按以下示例回复。将「当前智能体」替换为实际宿主名称，并附上可复制的规则。

> 已在当前会话启用 Agent Traffic Light，未修改全局规则。要让新会话也自动使用它，可以将下面这段话加入当前智能体的全局规则。

```text
每个任务开始及生命周期切换时，应用已安装的 agent-traffic-light 技能，
并与任务专用技能同时使用。
```

- **可以代写时**，在规则后补充「也可以直接回复『帮我全局启用』，我来为你配置。」仅在用户明确授权后，按当前宿主支持的方式添加这条规则，保留原有内容并核对写入结果。
- **宿主需配合受支持的内置接口更新标题时**（如 Antigravity 的 `product.v1.ConversationService`），在对应全局规则中直接写明状态映射与附带辅助脚本调用方式（`python3 ~/.gemini/config/skills/agent-traffic-light/scripts/antigravity_title.py set <thinking|active|waiting|completed> "<简短标题>"`），日常任务无需重复读取 `agent-traffic-light` 和 `conversations` 的 `SKILL.md`；仅在脚本返回 `FALLBACK`、环境变量缺失或接口调用失败时降级为状态行，仅在批量重编号或自定义配置等特殊场景按需查阅 `SKILL.md`。
- **宿主已直接暴露原生标题工具时**（如 Codex 的 `set_thread_title`），同样建议在全局规则（如 `~/.codex/AGENTS.md`）中内嵌精简状态映射（`🟡`/`🔴`/`✅`）、保留原编号/正文约定以及“`thinking`→`active` 渲染标题未变时跳过重复写入”，让日常任务免于反复读取 `SKILL.md`，仅在批量重编号或自定义配置时按需查阅。
- **只能手动配置时**，说明已确认的设置入口。若宿主不支持全局规则或无法确认支持，建议在新会话中粘贴上面的指令。
- **仅安装到项目或仍待加载时**，按实际范围和状态调整提示。全局规则不会扩大技能的安装范围。新会话能否加载技能、更新原生标题，取决于宿主能力。

## 更新与卸载

通过 Skills CLI 用户级安装时，按名称更新或移除本技能即可：

```sh
npx skills update agent-traffic-light -g
npx skills remove agent-traffic-light -g -a codex -y
```

替换为实际宿主标识；项目级操作去掉 `-g`。目录安装只移除已确认归属于本技能的文件夹；导入安装通过宿主原生技能管理入口操作。
