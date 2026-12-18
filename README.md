# Kling Episodic Film Skills (`kling-film-skills`)

一套面向**可灵 MCP 用户与长时多镜头 AI 影视短片（15s–45s/幕）**的四层产品级 Agent Skill 套件（3 个短链路原子 Skill + 1 个长链路编排 Skill），遵循标准 `agentskills.io` 规范，**支持 Claude Code、Codex、Cursor、Antigravity、Gemini CLI 等所有主流 Agent 宿主**，并内置可灵官方 MCP 执行门禁。架构全景图见 [kling-film-skills-architecture.png](./docs/kling-film-skills-architecture.png)。

## 4 个 Skill 分工

| 层级 | Skill | 类型 | 核心输入 → 输出 |
| :--- | :--- | :--- | :--- |
| L1 导演编译 | `kling-director-dsl` | 短链路 | 三问前置闸门 + 节拍/时长 → 纯净 5 块式英语 DSL + `lint_hash`（纯写稿零账号调用） |
| L3 视觉装配 | `collage-startframe-builder` | 短链路 | 三模式选路（尾帧/`omni_ref_video` 多槽/`4.5` 拼版）→ `1888×1072` PNG + `output_sha256` |
| L4 诊断止损 | `kling-shot-debugger` | 短链路 | 画面/真实 PE 证据/`query_tasks` → `Class A/B/C/D` 止损或 `480p -> draft_to_final_video` |
| L2 状态编排 | `episodic-film-showrunner` | 长链路 | 多幕大纲 → `Continuity_Bible` + 3 模式门禁（`plan`/`submit`/`final` + `--strict-mcp`） |

## 面向可灵 MCP 用户的产品级保障（内核 + 外挂双层解耦）

- **内核层（默认生效 · 零风格绑架）**：
  - **默认优先 + 条件切换路由**：实时 `who_am_i` 存在 `kling-video-v4_5_preview` 且未指定其他模型或独占功能时，**默认优先推荐它并开启全流程**（遵守账户实时默认值：会员 `30s/1080p`、非会员 `10s/480p`，上限 `45s`；首+尾帧预留到达时间；超上限拆段保全局+局部时间戳）；当用户改选 `kling-video-v4_0`（上限 `30s`、`omni_ref_video` 原生多图直绑）或 `kling-video-v4_0_flash`（上限 `20s`、`720p`、无 `VOICE_ID`）时，自动停用白底拼图、重设分镜时长上限并在脚本层校验匹配度。
  - **交付边界与交互模式**：区分纯文字 `plan_only`（不查号/不传图/不弹报价）与实际出片交互模式（`one_pass` / `stage_review` / `adaptive`）。
  - **前置能力与计费门禁**：提交前先核实 `who_am_i.availableModels`（严禁本地预拦截 `4.5 Preview`）、最后顺序调用 `query_membership_and_credits`、展示参数与计费口径并取得单次 `authorization_ref`；`AUTH.MembershipNeed` 必须给出“升级会员 / 切换账户实时可用模型”二选一。
  - **防自动重发与防冲突**：`outcome_unknown` 严禁自动重试；签名 URL 与上传票据严禁写入状态文件；经由官方 `kling-ai` MCP 提交已锁定脚本时明确走 **`direct` 执行**，防止被其他文案流覆盖。
- **外挂层（`references/packs/` · 默认不加载、按需热插拔、思维激发不灌百科）**：
  - `pack-directing-thinking.md`（L1 导演思维与反平庸探针：自我检索流派机制 + `L1–L5` 张力坐标 + 去 AI 味克制测试）
  - `pack-action-choreography.md`（L1 打戏/强动作力学：四段物理因果 + 极强运镜锚点 + 过载先减副效果再拆镜）
  - `pack-critic-lens.md`（L4 专业审片视角：`480p` 三点必查 + `1080p` 必复检 + 静音验片 + 单因修改与可见通过条件）

## 安装与打包（支持主流 Agent 宿主）

### 1. 通用一键安装（推荐 · `skills` CLI）
支持 **Claude Code、Codex、Cursor、Antigravity、Gemini CLI、OpenCode** 等遵循 `agentskills.io` 规范的宿主：
```bash
npx skills add https://github.com/yiz81/kling-film-skills
```

### 2. 手动拷贝到指定宿主目录
先克隆仓库，再按你使用的宿主拷贝 `skills/` 下的 4 个 Skill 目录：
```bash
git clone https://github.com/yiz81/kling-film-skills.git
cd kling-film-skills

# 通用项目级标准（Codex / Cursor / Antigravity / Gemini CLI 等均自动识别）
cp -r ./skills/* .agents/skills/

# Claude Code（全局或当前项目）
cp -r ./skills/* ~/.claude/skills/
# 或 cp -r ./skills/* .claude/skills/

# OpenAI Codex（全局）
cp -r ./skills/* ~/.codex/skills/

# Cursor（当前项目）
cp -r ./skills/* .cursor/skills/

# Antigravity（整包插件模式，或单独拷贝到 ~/.gemini/config/skills/）
cp -r . ~/.gemini/config/plugins/kling-film-skills
```

### 3. 打包分发（Zip）
```bash
zip -r kling-film-skills.zip plugin.json LICENSE README.md docs/ skills/
```

## 依赖说明

- Python `3.9+`
- `collage-startframe-builder/scripts/compose_collage.py` 依赖 `Pillow`（`pip install pillow`；无本地 Shell/Pillow 宿主下可直切多图 `omni_ref_video` 路线）；其余校验脚本仅使用 Python 标准库。
