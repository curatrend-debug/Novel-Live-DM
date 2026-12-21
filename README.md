# Novel-Live-DM · v1.1.1

![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)
![Release: v1.1.1](https://img.shields.io/badge/Release-v1.1.1-brightgreen.svg)
![Python: 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB.svg)
![GitHub Stars](https://img.shields.io/github/stars/curatrend-debug/Novel-Live-DM)
![GitHub Downloads](https://img.shields.io/github/downloads/curatrend-debug/Novel-Live-DM/total)

从你想改变的那一刻开始读。默认**全球语种自动识别**与**第一人称强代入人物口吻**——可以当高高在上的总编剧改写意难平、补完烂尾与番外，也可以亲身走进浓雾与规则怪谈，当一个还不知道谜底的破局者；每打完一卷高潮或完整结局，还能随时停表解锁**局中人灵魂复盘（角色亲口评语+金句）**与**实物文创级社媒分享卡**。

> **English Quick Overview**: **Novel-Live-DM v1.1.1** is a multilingual interactive novel DM, ending-rewrite engine, original infinite-flow dungeon generator, bidirectional language-learning companion (Chinese users learn English; English & global users play in their native language and learn **Chinese** with Hanzi + Pinyin + Anki/Notion vocab export), and mid-arc/ending soul-profile & collectible share-card studio. Features two-tier mainline anti-drift anchors, 7 genre rulebooks, and plug-and-play web direct-read links. Download `Novel-Live-DM_v1.1.1.zip` (Agent Skills for Claude Code / Cursor / Codex) or `Novel-Live-DM_v1.1.1_网页开玩文本.zip` (Web TXTs) from **[Releases](https://github.com/curatrend-debug/Novel-Live-DM/releases)**.

> **快速导航**：[v1.1.1 核心升级亮点](#v111-核心升级亮点) · [开始使用（全平台通吃）](#开始使用全平台通吃) · [题材规则对照表](#题材规则对照表) · [常用快捷口令](#常用快捷口令) · [本地切章脚本](#本地切章脚本可选python-310仅标准库) · [许可与投稿反馈](#许可版权边界与社区投稿反馈)

## v1.1.1 核心升级亮点

- **双层主线栈防漂移引擎**：同时锁死「当前卷主线（如滴血验亲）」与「全书终极主线」，支线第 2～3 轮自然戏内重力回拉、支线收获反哺主线；卷末按原著体量与玩家意愿无缝交接（开第二卷 / 换视角接力 / 刷下一座无限流副本 / 见好就收），彻底杜绝走支线丢主线或强行草草完结。
- **随时高光切片分享（不终结故事）+ 零拖慢懒加载**：打完一卷名场面想立刻晒图？随时喊 `分享卡 / 灵魂复盘 / 蝴蝶效应卡 / 主角亲笔信 / 语言复盘 / 导出词表`，停表出卡，晒完无缝继续开下一卷。
- **双向沉浸式语言学习正反馈**：自动识别玩家母语全程创作；中文玩家默认学英语，英语及其他所有非中文语种玩家默认用母语畅玩并沉浸式学中文（含实战搭档微点评、隐性间隔复现、双语战利品手账卡与 Anki/Notion 复习词表）。

## 开始使用（全平台通吃）

- **豆包 / DeepSeek / Kimi 国内免翻墙 1 秒直玩（推荐）**：直接复制下面任意一条直读链接发给 AI（请勿直接发 `github.com` 仓库页，容易被 `robots.txt` 拦截）：
  - 国内首选镜像：`帮我读取这个链接里的小说互动规则开始玩：https://cdn.jsdelivr.net/gh/curatrend-debug/Novel-Live-DM@main/docs/play.txt`
  - 备用高速镜像：`帮我读取这个链接里的小说互动规则开始玩：https://fastly.jsdelivr.net/gh/curatrend-debug/Novel-Live-DM@main/docs/play.txt`
  - GitHub Pages 直读链：`帮我读取这个链接里的小说互动规则开始玩：https://curatrend-debug.github.io/Novel-Live-DM/play.txt`（也可访问直读首页 `https://curatrend-debug.github.io/Novel-Live-DM/` 获取 7 大题材独立直读链接 `genres/00.txt`～`06.txt`）
- **支持 Agent Skills 的客户端（Claude Code / Cursor / Codex 等）**：在 [Releases](https://github.com/curatrend-debug/Novel-Live-DM/releases) 下载 `Novel-Live-DM_v1.1.1.zip` 导入并启用，或将完整 `novel-live-dm/` 放入技能目录（确认可见 `novel-live-dm/SKILL.md`，外面不要再套版本目录）。
- **普通网页 / 手机端离线附件**：在 [Releases](https://github.com/curatrend-debug/Novel-Live-DM/releases) 下载 **`Novel-Live-DM_v1.1.1_网页开玩文本.zip`**，解压后挑对应题材的 1 份 `.txt` 当附件发给 AI 即可。
- **升级提醒**：每次换装新版本后，**请务必删除或停用旧版本技能包 / 旧版网页 TXT**，防止新旧规则互相干扰。

## 题材规则对照表

| 想玩的核心题材 | 网页单文件 TXT / genres 前缀 |
|---|---|
| 通用、日常、体育、历史、武侠、跨题材与一句话原创 | `00` |
| 言情、虐恋、信息差甜味、破镜重圆、男二上位与边界和解 | `01` |
| 古言、宫斗、宅斗与朝堂权谋 | `02` |
| 仙侠、玄幻、修行与系统流 | `03` |
| 悬疑、推理、规则怪谈与原著世界观原创无限流副本 | `04` |
| 都市、职场、商战与逆袭爽文 | `05` |
| 科幻、末世生存与群像同人 | `06` |

## 常用快捷口令

自由描述动作或台词、`给点思路`、`只读`、`快进到……`、`加点糖/加点拉扯张力/虐一点/冷幽默`、`看他视角`、`看某某番外`、`狠一点/甜一点/换个说法`、`查行囊`、`查线索`、`存档`、`重来`、`灵魂复盘`、`分享卡`、`蝴蝶效应卡`、`主角亲笔信`、`语言复盘`、`导出词表`、`导出成书`、`开启/关闭语言学习`、`检查更新`。可随时声明 `无CP/独美`、切第三人称、要求少给选项或关闭结局寄语。

## 本地切章脚本（可选，Python 3.10+，仅标准库）

```sh
python3 scripts/extract_chapter_context.py "小说.epub" --list
python3 scripts/extract_chapter_context.py "小说.epub" --start 186 --end 187
python3 scripts/extract_chapter_context.py "小说.epub" --start 186 --end 187 --page 2 --out "第2片.md"
```

默认按原书章号切取，卷内重号用 `--list` 查序号再加 `--by index`；每片最多 8,000 字符，EPUB 按 OPF `spine` 顺序读取，全面兼容 UTF-8 / GBK / Markdown。运行全套 19 项回归测试：

```sh
python3 -m unittest discover -s tests -v
```

## 许可、版权边界与社区投稿反馈

- **开源协议**：本仓库原创代码与规则文档采用 **MIT License**（详见 `LICENSE`）。用户自行导入的小说原文、译本、图片及第三方角色素材仍依各自权利条件处理。
- **更新、反馈与神剧情投稿**：欢迎在 [curatrend-debug/Novel-Live-DM](https://github.com/curatrend-debug/Novel-Live-DM) 点亮 Star 或提 Issue；国内免翻墙用户可直接前往作者小红书号 **`7433684591`** 获取最新版、留言反馈或投稿你的神级改写剧情与灵魂复盘卡！永久免费开源，对话内永不弹收款码。
