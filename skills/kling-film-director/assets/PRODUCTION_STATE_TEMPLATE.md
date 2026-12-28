# Production State Ledger（轻量跨会话制片单）

> 每次跨幕、验收或更新首帧后顺手更新本文件；新开对话或上下文压缩后，先读本文件即可 100% 恢复进度。

- **项目名称**：`<片名>`
- **剧本冷读状态**：`⏳ 待第一遍冷读`（`Logic: -` · `Story: -` · `BLOCKER: -` · `MAJOR: -`）
- **默认挡位**：`Gear 1: kling-video-v4_5_preview`（或 `4.0 全能参考` / `4.0 Flash`）
- **画幅 / 默认规格**：`16:9` · `30s / 1080p`（以实时 `who_am_i` 为准）

## 角色音色锁（Voice Bible · 跨幕逐字复用 · 严禁偷懒套预设库）
- **`<ROLE_1>`**：`捏音色方式: prompt_native / audio_model_sculpted | <语言/方言与浓度> | <6维 VOICE LOCK 原文> | 干声样音: <无/路径> | VOICE_ID: <无/自定义ID>`
- **`<ROLE_2>`**：`捏音色方式: prompt_native / audio_model_sculpted | <语言/方言与浓度> | <6维 VOICE LOCK 原文> | 干声样音: <无/路径> | VOICE_ID: <无/自定义ID>`

## 分幕接力进度表
| 幕次 | 时长 | 上幕依赖模式 | 真实尾帧路径 | 首帧/拼图路径 | Prompt 文件 | 验收状态 | 备注 / 不可逆状态变化 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Act 1 | 30s | `fresh_scene` | 不适用 | `collage_act_01.png` | `act_01_prompt.txt` | `⏳ 待确认` | — |
| Act 2 | 30s | `tail_frame_collage_rebuild` | `⏳ 待截 Act 1 尾帧` | `⏳ 严禁提前画` | `⏳ 待写` | `🔒 锁定` | 需等 Act 1 验收后截尾帧重拼 |
