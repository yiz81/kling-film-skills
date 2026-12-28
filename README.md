# Kling Film Director（可灵影视总导演 · `kling-film-skills` v3）

一套面向**真实创作者与可灵 MCP 用户**的一站式 AI 影视导演 Skill（**单一总入口 `kling-film-director`**），**纯对话即可在 ChatGPT、Claude、Codex、Cursor、Antigravity 等任意主流平台丝滑运行**，不强制依赖本地脚本；有本地 Python 环境时自动静默启用校验与拼图加分项。全景流程图见 [kling-film-director-v3-flow.png](./docs/kling-film-director-v3-flow.png)。

## 核心特点

- **单一总入口，全自然语言对话**：不用记 4 个英文模块名。无论你是刚冒出一个模糊想法（“想用可灵 4.5 创作有啥建议”）、想写 1 条 30–45 秒短片、拍 3–12 幕连载、准备首帧，还是成片穿帮要修，**直接跟 `kling-film-director` 聊即可**。
- **三挡自动换挡（4.5 默认优先 · 全能参考零冲突）**：
  - **挡位 1 · 默认优先 `可灵 4.5 Preview`**：遵守实时 `who_am_i` 默认值（会员 `30s/1080p`、非会员 `10s/480p`，上限 `45s`）；仅在单首帧需引入 2–4 个角色时自动启用 `1888×1072` 拼版首帧；支持 `480p` 试拍升 `1080p`。
  - **挡位 2 · 一句话切 `可灵 4.0 全能参考（omni_ref_video）`**：自动关闭白底拼图与拼版防误读词，改用干净原图分槽直传（`image_1..N`、`video_1`、`VOICE_ID`、Element），并自动收紧单段时长与镜数。
  - **挡位 3 · `可灵 4.0 Flash`**：自动切 `720p`、`≤20s` 快速出稿。
- **防失忆状态卡 + 跨平台防偷跑抽卡硬刹车**：长对话拍片每轮顶部自动回显 4 行《制片状态卡》（幕次、挡位、尾帧/拼图门禁、音色与声音状态、下一步唯一合法动作）；任何宿主（Kling MCP / MiniMax / CLI）在未收到用户明确“提交/生成/开抽”指令前严禁调用生成工具，杜绝把“可以/下一幕”误判成直接抽卡。
- **跨幕尾帧接力与拼图重制铁律**：连续动作幕次强制等待上一幕视频验收并截取真实尾帧，再按需直接绑定首帧或把真实尾帧嵌入右下角场景格重拼下一幕 `1888×1072` 拼图，绝不提前凭空预画。
- **人声表演导演 + 四层电影声音架构（`VO / SFX / AMB / MUS`）**：内置 `sound-and-voice.md`（跨幕音色锁、物理材质拟音与收拍速查、可灵 Audio 1.0 四轨救声），并配套独立可嵌入外挂 Skill **`voice-dialect-director`**（去播音腔、普通话 + 7 大中文方言 + 英/日/韩、三档方言浓度 `lite/normal/hardcore`、2–4 折情绪弧线与生理副语言微表情联动、默认适配可灵原生出声且按需支持 Kling Audio 1.0 / CosyVoice / Fish Speech / Seed TTS）。
- **前台说人话，后台静默护航**：只向用户交付可读的中文分场/连戏表、可直接复制的英文 Prompt、首帧图与肉眼验收标准；本地 Lint、拼图、哈希防篡改与 MCP 付费前确认全部在后台按需静默执行。
- **思维激发型按需外挂（`references/packs/`）**：导演节奏反平庸与打戏物理力学外挂默认不强套，仅按题材按需挂载，绝不覆盖用户显式风格。

## 安装方式（支持所有主流宿主）

### 1. 通用一键安装（推荐 · 在电脑「终端 / Terminal」运行）
> 注意：请直接在系统终端运行，不要发给受限沙箱里的 AI 联网安装。装完后**新开一个对话窗口**即可生效。

```bash
# 通用安装（Claude Code / Codex / Cursor / Antigravity / Gemini CLI 等）
npx skills add https://github.com/yiz81/kling-film-skills --global --yes

# 如需明确指定 Codex 全局安装
npx skills add https://github.com/yiz81/kling-film-skills --agent codex --global --yes
```

### 2. 手动安装（无 `npx` 或离线环境）
```bash
git clone https://github.com/yiz81/kling-film-skills.git /tmp/kling-film-skills

# 通用项目级（Codex / Cursor / Antigravity / Gemini CLI）
mkdir -p .agents/skills && cp -R /tmp/kling-film-skills/skills/kling-film-director .agents/skills/

# Codex 全局
mkdir -p ~/.codex/skills && cp -R /tmp/kling-film-skills/skills/kling-film-director ~/.codex/skills/

# Claude Code 全局
mkdir -p ~/.claude/skills && cp -R /tmp/kling-film-skills/skills/kling-film-director ~/.claude/skills/

# Antigravity 整包插件模式
cp -R /tmp/kling-film-skills ~/.gemini/config/plugins/kling-film-skills
```

## 目录结构

```text
skills/kling-film-director/
├── SKILL.md                             # 唯一总入口（4 阶段自动路由 + 前台人话规范）
├── references/
│   ├── model-gears.md                   # 3 挡自动换挡（4.5 / 4.0 全能参考 / Flash）+ MCP 计费安全
│   ├── dsl-and-audio.md                 # 5 块英语 DSL、双帧与超长拆段、字幕卫生
│   ├── sound-and-voice.md               # 说话人声表演导演、跨幕音色锁与四层声音架构（VO/SFX/AMB/MUS）
│   ├── visual-and-continuity.md         # 条件拼版（仅 4.5）+ 尾帧重拼双模式 + 多幕连戏规则
│   ├── critic-and-repair.md             # 通用审片返修（480p/1080p/PE）+ 止损与升清分支
│   └── packs/                           # 按需思维激发外挂（不灌百科、不锁流派）
├── examples/sample-45s-neonoir.txt      # 45s 完整示范脚本
├── assets/continuity_bible_template.json
└── scripts/                             # 可选后台静默辅助脚本（Python 3.9+；拼图需 Pillow）

skills/voice-dialect-director/           # 独立/可嵌入外挂：真实人声、多方言与口语表演导演
├── SKILL.md                             # 4 步活人说话管线 + 3 路引擎适配器（默认可灵原生出声）
└── references/
    ├── dialects-and-languages.md        # 影视三档方言浓度 + 7 大中文方言 + 英/日/韩自然口语词库
    └── paralinguistics-and-adapters.md  # 生理副语言与微表情映射 + 可灵原生 / Audio 1.0 / TTS 语法适配
```
