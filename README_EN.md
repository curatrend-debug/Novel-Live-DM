# Novel-Live-DM · v1.9.3

**English** | [中文](README.md)

![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)
![Release: v1.9.3](https://img.shields.io/badge/Release-v1.9.3-brightgreen.svg)
![Agent Skills Spec](https://img.shields.io/badge/Agent%20Skills-agentskills.io-blueviolet.svg)
![Tests: 66 Passing](https://img.shields.io/badge/Tests-66%20Passing-brightgreen.svg)
![Stars](https://img.shields.io/github/stars/curatrend-debug/Novel-Live-DM)

**A zero-backend, multilingual Interactive Novel DM, Text RPG, and Ending-Rewrite Agent Skill.**
Drop it into Claude Code, Cursor, Codex, OpenCode, GitHub Copilot, Gemini, ChatGPT, DeepSeek, or Kimi to turn any LLM into a sharp, long-form narrative director—no server, no API keys, no coding required.

---

## Why Most AI Interactive Novels Fall Apart by Turn 5

| Common AI Roleplay Failure | What You Get with Novel-Live-DM |
| :--- | :--- |
| **Every NPC collapses into a polite customer-service bot** within 3 turns | **Sharp, self-respecting characters**: Rivals adapt to repeated tactics, high-pride characters pull back if mistreated, and committed partners keep their edge and independent judgment |
| **Immersion-breaking "Choose A / B / C" menus** that feel like a quiz | **Diegetic action lines**: 1–4 first-person prose action lines at the end of each scene (reply with a number or type freely), plus a 1-word toggle (`关选项` / hide options) for pure uninterrupted prose |
| **Instant wins & premature endings** that kill long-form tension | **Structured multi-volume arcs**: Mandatory 4-beat volume pacing, real execution friction, zero deus-ex-machina helpers, no premature ending menus on small wins, and cross-volume memory distillation |
| **BG/Heteronormative drift in BL & GL stories** (pronoun flips, stereotypes, forced rivals) | **First-class BG / BL / GL parity**: Strict gender/pronoun locks, symmetric pride dynamics & 1v1 focus for BL, anti-male-gaze slow-burn pacing & zero token male rivals for GL |
| **Purple prose, clichés, and heavy-handed narration** | **High-context literary restraint & delayed aftershocks**: 100% clear facts with 70% emotional subtext, plus delayed habit callbacks 2–3 scenes after major turning points |
| **Cross-session amnesia & off-tone realistic business-photo illustrations** | **In-character reunions & novel-grade visuals**: Seamless resume after long breaks; optional auto-illustration (<=1 per volume) on peak moments with youthful novel-art aesthetics—and silent when image generation is unavailable |

---

## 10-Second Quick Start

### Option 1: Agent Skills Clients (Claude Code / Cursor / Codex / OpenCode / GitHub Copilot)
Download **`Novel-Live-DM_v1.9.3.zip`** from [Releases](https://github.com/curatrend-debug/Novel-Live-DM/releases/latest) and place the `novel-live-dm/` folder into your Skills directory. It follows the open `agentskills.io` specification for automatic discovery and progressive lazy-loading.

### Option 2: Instant Web Chat (ChatGPT / Gemini / Claude / DeepSeek / Kimi / Doubao)
- **Standalone TXT Pack**: Download **`Novel-Live-DM_v1.9.3_Web_TXT.zip`** from [Releases](https://github.com/curatrend-debug/Novel-Live-DM/releases/latest), pick 1 genre `.txt` (27.6–33.7 KiB, zero external dependencies), and paste or attach it to start.
- **Direct URL (no download)**: Ask your AI to read `https://cdn.jsdelivr.net/gh/curatrend-debug/Novel-Live-DM@main/docs/play.txt` (or `https://curatrend-debug.github.io/Novel-Live-DM/play.txt`).

> Upgrading? Remove or disable older versions of the skill or TXT file to prevent rule conflicts.

---

## 5 Ways to Start Playing Immediately

1. **Rewrite a painful ending**: Name any book/show and the exact scene you want to change.
2. **Continue from source text**: Paste 1–3 paragraphs or extract chapters from local TXT/EPUB files.
3. **One-sentence original world**: Pitch a single premise—the engine locks tone and stakes immediately without tedious questionnaires.
4. **Zero-thought blind box**: Just type `blind box` (or a mood like `rivals to allies` / `dark rules`) to be dropped straight into a live hook.
5. **Immersive bidirectional language learning**: Toggle language learning in any story—Chinese speakers learn English, and non-Chinese speakers learn Chinese (Hanzi + Pinyin + native gloss + Anki/TSV export).
6. **Long-form novel authoring, anti-drift outlining & dialogue de-plastification (lazy-loaded)**: Trigger with `帮我写小说 / 写长篇 / 拆大纲 / 防写崩 / 改对白` (or ask to write a long-form novel / build a chapter outline / prevent plot drift / polish dialogue) to switch off DM bars/options and enter clean authoring mode with causal-spine outlining, per-chapter irreversible-shift gates, cognitive-firewall voice-cards, subtext/3-beat dialogue rules, AI-cliche bans, and silent post-checks (`切回互动玩 / 开演` restores DM play).

---

## 7 Specialized Genre Modules

| Genre Focus | Prefix | Key Capabilities |
| :--- | :--- | :--- |
| Universal, Historical, Wuxia, Sports, Slice-of-Life & Original | `00` | Instant 1-sentence world anchoring, 4-track grounded human-nature lenses |
| Romance, BL (Danmei), GL (Baihe), Second-Chance & Relationships | `01` | BG/BL/GL parity & pronoun lock, 4-stage intimacy gates, anti-customer-service lock, 6 elevation arcs |
| Historical Court, Palace Intrigue & Political Strategy | `02` | Evidence chains, ruler-balance iron laws, 6 high-aftertaste elevation arcs |
| Xianxia, Xuanhuan, Cultivation & System Progression | `03` | Resource-bound advancement, cross-tier costs, sect/rogue politics |
| Mystery, Whodunit, Rule-Horror & Infinite-Flow Dungeons | `04` | Human-nature dungeon generator, 3–5 volume deep dungeon arcs, 6 elevation arcs |
| Urban, Workplace, Business Warfare & Comebacks | `05` | Real cashflow/leverage constraints, modern chat micro-slices |
| Sci-Fi, Post-Apocalyptic Survival & Ensemble Fanfic | `06` | Hard physical units & comms delay, scarcity triage & deep-space isolation lenses |

---

## For AI Agents & Automated Skill Discovery

- **Specification**: Standard `agentskills.io` `SKILL.md` YAML frontmatter (`name`, `description`, `license`, `compatibility`, `metadata`) with 1-level-deep lazy-loaded `references/` and `genres/` modules to minimize context overhead.
- **Zero Dependencies**: Pure Markdown rules + optional Python 3.10+ stdlib CLI (`scripts/extract_chapter_context.py`) supporting TXT, Markdown, EPUB, GBK, and UTF-16.
- **Verification**: 66 automated unit, CLI, and anti-mutation contract tests (`python3 -B -m unittest discover -s tests -v`), strict byte ceilings (`SKILL.md` < 6 KB, all 7 standalone web TXTs < 34.5 KB, zero dangling `.md` links, zero Emoji).
- **Ideal Trigger Scenarios**: Interactive fiction DM, ending rewrite, character roleplay, text adventure/RPG, write a long-form novel, build a chapter outline, prevent plot drift, BG/BL/GL narrative engine, mystery/dungeon master, or story-driven language learning.

---

## Local CLI & Regression Tests (Python 3.10+, Stdlib Only)

```sh
python3 scripts/extract_chapter_context.py "book.epub" --list
python3 scripts/extract_chapter_context.py "book.epub" --start 186 --end 187
python3 -B -m unittest discover -s tests -v
```

## License & Community

- **License**: MIT License (see `LICENSE`). User-supplied novels, translations, and images remain subject to their respective copyrights.
- **Issues & Contributions**: Star or open an issue on [curatrend-debug/Novel-Live-DM](https://github.com/curatrend-debug/Novel-Live-DM). Free and open-source forever.
