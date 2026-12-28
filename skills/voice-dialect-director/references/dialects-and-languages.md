# Dialects, Languages & Natural Spoken Register Guide

Use this reference to translate flat textbook lines into authentic regional Chinese dialects, lived-in Mandarin, or natural foreign-language dialogue without slipping into caricature.

---

## 1. Three-Tier Dialect Intensity Control (影视三档方言浓度)

| Tier | When to Use | What Changes | Readability |
| :--- | :--- | :--- | :--- |
| **`lite`** *(Default for film)* | General audiences, subtle character roots, native AI video audio where clear pronunciation matters | Keep standard grammar; add regional cadence, 1–2 natural particles, and light accent lock in English (`subtle Sichuan-inflected Mandarin`) | 100% understood nationwide |
| **`normal`** | Grounded realism, regional cinema, street/family drama | Swap high-frequency verbs, pronouns, and sentence structures alongside regional particles | High, rich local texture |
| **`hardcore`** | Documentary grit, intense local conflict, or subtitled festival cinema | Full vernacular idioms, elisions, and local slang | Authentic local; pair with subtitles |

---

## 2. Chinese Dialects & Spoken Registers (中文普通话 + 7 大高频影视方言)

> **Critical Kling Native Audio Rule:** Always write the spoken dialogue in **native Chinese characters** (matching the dialect's natural spoken wording) AND lock the exact accent/dialect in English inside `SPOKEN LANGUAGE LOCK` + `<ROLE> VOICE LOCK`. **Never write `"Chinese-accented"`** (which makes models speak English with a Chinese accent).

| Register / Dialect | English Accent Lock (for `[LOGIC]` / `[AUDIO]`) | Core Spoken Particles & Cadence | Authentic Film-Style Lexical Swaps (`原句 -> 影视口语`) |
| :--- | :--- | :--- | :--- |
| **普通话生活口语** *(Lived-in Mandarin)* | `natural conversational Beijing/northern Mandarin, zero broadcast announcer polish` | `嗯……`、`哎`、`那啥`、`得了`、`行吧`、`不是我说`；吞尾音、短气口 | “这件事非常困难” -> “这事儿吧……真不好办。” |
| **东北话** *(Northeastern)* | `natural Northeastern Chinese Mandarin (Dongbei accent), warm candid falling-rising cadence` | `嗷`、`咋`、`整`、`贼`、`那指定`、`别介`、`拉倒吧`；直爽带轻微儿化与拖音 | “别紧张，这件事我来处理” -> *(lite)* “别慌嗷，这事儿交给我整。” / *(normal)* “你稳住，这事儿我来整，指定差不了。” |
| **川渝话** *(Sichuan-Chongqing)* | `authentic Sichuan-Chongqing dialect Mandarin, relaxed melodic tone-contour, soft flat retroflexes` | `嘛`、`撒`、`哦`、`莫`、`啷个`、`要得`、`晓得`、`巴适`；语调轻快带松弛感 | “你不要着急，慢慢说” -> *(lite)* “你莫慌嘛，慢慢讲。” / *(normal)* “急啥子嘛，坐倒慢慢摆。” |
| **粤语** *(Cantonese)* | `authentic Hong Kong / Pearl River Delta Cantonese (Yue Chinese), crisp tonal shifts, clipped pragmatic endings` | `啦`、`啫`、`㗎`、`唔好`、`睇下`、`搞掂`、`點算`、`係咪`；节奏干脆利落 | “你确定没人跟着你吗？” -> *(lite)* “你肯定冇人跟住你？” / *(normal)* “喂，真係冇人跟尾㗎嘛？” |
| **上海话 / 沪普** *(Shanghainese)* | `authentic Shanghainese (Wu Chinese) / soft Shanghai-accented Mandarin, gentle nasal vowels, unhurried crisp poise` | `侬`、`伐`、`额`、`搿个`、`老灵额`、`勿要`、`晓得伐`；软糯克制、句尾微扬 | “这东西不能放在这里” -> *(lite)* “搿个东西勿好放勒此地伐。” / *(normal)* “侬听我讲，搿个物事勿好摆勒搿搭额。” |
| **西北 / 陕北话** *(Northwestern / Shaanbei)* | `earthy Northwestern Shaanxi Mandarin, dry open-throat projection, grounded heavy cadence` | `咋`、`额`、`哈`、`嫑（不要）`、`美得很`、`碎娃`、`弄啥咧`；浑厚干涩、实诚克制 | “天快黑了，赶紧回家吧” -> *(lite)* “天擦黑了，赶紧回屋去。” / *(normal)* “天麻麻黑咧，嫑磨蹭，赶紧回屋去。” |
| **河南话** *(Henan)* | `grounded Henan Central Plains Mandarin, steady low-mid cadence, crisp direct endings` | `中`、`弄啥嘞`、`咋弄`、`得劲`、`不沾弦`、`妥了`；干脆朴实、不绕弯 | “这样安排可以吗？” -> *(lite)* “这么弄，你看中不中？” / *(normal)* “就这么着，妥妥的，中不中？” |
| **台湾腔 / 国语** *(Taiwanese Mandarin)* | `natural colloquial Taiwanese Mandarin, soft un-retroflexed sibilants, gentle rising sentence tails` | `欸`、`啦`、`喔`、`吼`、`真的假的`、`蛮…的`、`不要这样`；柔和松弛、无儿化音 | “你真的确定要走吗？” -> *(lite)* “你真的确定要走喔？” / *(normal)* “欸，你真的决定要走了喔？不要这样啦。” |

---

## 3. Multilingual Natural Spoken Registers (常用外语影视口语)

| Language | English Lock & Acoustic Notes | Natural Spoken Rules (Avoid Textbook/Dubbing Feel) |
| :--- | :--- | :--- |
| **American / British English** | `contemporary conversational American English` (or `understated London British English`), natural contractions, zero theatrical elocution | Always use contractions (`don't`, `won't`, `it's`, `gonna` when casual); drop stiff transitions (`however`, `therefore`); keep clauses short (`4–9` words per breath). |
| **Japanese (日本語)** | `natural contemporary Tokyo Japanese, restrained conversational pitch-accent, soft breathy endings` | Avoid stiff textbook `です/ます` in intimate/tense drama unless hierarchy demands it; use lived-in sentence endings (`…かな`, `…でしょ`, `…じゃん`, `いや、別に`) and soft inhalations (`あっ…`, `えっと…`). |
| **Korean (한국어)** | `natural Seoul conversational Korean, realistic casual-to-polite register shifts, grounded emotional cadence` | Match relationship hierarchy (`반말` vs `존댓말`); include natural spoken fillers (`아…`, `아니`, `잠깐만`, `진짜?`) and trailing sentence endings (`…거든`, `…잖아`) rather than stiff news-anchor endings. |

---

## 4. Anti-AI Spoken Hygiene Checklist (台词去 AI 味自检)
Before finalizing any line, check:
1. **Read-Aloud Test:** Would a tired or tense human actually say this in one breath? If it sounds like an essay or trailer narration, cut half the words.
2. **Zero Canned Emotional Clichés:** Ban generic `"我愣了一下"`, `"你听我解释"`, `"一切都将改变"`, `"命运的齿轮"` unless deliberately subverted.
3. **Dialect Respect:** Never use insulting caricature or unreadable phonetic puns; `lite` dialect + authentic cadence beats over-acted slang every time.
