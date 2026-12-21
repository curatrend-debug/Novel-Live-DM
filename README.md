# Novel-Live-DM

![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)
![Release: v1.0.3](https://img.shields.io/badge/Release-v1.0.3-brightgreen.svg)
![Python: 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB.svg)
![GitHub Stars](https://img.shields.io/github/stars/curatrend-debug/Novel-Live-DM)
![GitHub Downloads](https://img.shields.io/github/downloads/curatrend-debug/Novel-Live-DM/total)

从你想改变的那一刻开始读。默认**全球语种自动识别**与**第一人称强代入人物口吻**——可以当高高在上的总编剧改写意难平、补完烂尾与番外，也可以亲身走进浓雾与规则怪谈，当一个还不知道谜底的破局者。

> **English Quick Overview**: **Novel-Live-DM** is a multilingual interactive novel DM, ending-rewrite engine, and original infinite-flow dungeon generator. It auto-detects your native language for immersive first-person storytelling, and its optional **Language Learning Mode** lets English & global readers play in their native language while learning **Chinese** (Hanzi + Pinyin + idioms) — and lets Chinese readers learn English. Download `Novel-Live-DM_v1.0.3.zip` (Agent Skills for Claude Code / Cursor / Codex) or `Novel-Live-DM_v1.0.3_网页开玩文本.zip` (plug-and-play TXTs for ChatGPT / Gemini / DeepSeek) from **[Releases](https://github.com/curatrend-debug/Novel-Live-DM/releases)**.

> **快速导航**：[核心亮点](#核心亮点) · [开始使用（双发行包）](#开始使用双发行包国内外全平台通吃) · [题材规则对照表](#题材规则对照表) · [常用快捷口令](#常用快捷口令) · [本地切章脚本](#本地切章脚本可选python-310仅标准库) · [许可与投稿反馈](#许可版权边界与社区投稿反馈)

## 核心亮点

- **全球多语种自适应 + 双向沉浸式语言学习**：自动识别玩家使用的语言（中文、英文、日文、韩文、法文、西班牙文等）并全程以玩家母语创作。开启语言学习模式后，**中文玩家默认边玩边学英语；英语及其他所有语种玩家，默认用母语畅玩小说并沉浸式学中文（汉字 + 拼音 + 地道释义）**。
- **第一人称强代入 + 防降智高智叙事**：默认贴身人物口吻沉浸演绎、千人千声、高频 AI 套话冷却、一物一行增量线索账簿，以及公私分档存档与状态回滚。
- **零门槛全平台通吃**：同时提供 Agent Skills 标准技能包与国内网页/手机直玩单文件 TXT，无需复杂配置即可秒开局。

**第一句话可以这样写**：“我想改《甄嬛传》滴血验亲，把举报对象换成果郡王，我想代入皇上视角。”或者：“我刚看完一本烂尾小说，帮我从结局倒数两章接手填坑，顺便多写两章婚后日常。”也可以说：“基于我喜欢的小说世界观，直接给我生成一个全新的无限流规则副本！”

## 开始使用（双发行包，国内外全平台通吃）

- **支持 Agent Skills 的客户端（Claude Code / Cursor / Codex 等）**：在 [Releases](https://github.com/curatrend-debug/Novel-Live-DM/releases) 下载 `Novel-Live-DM_v1.0.3.zip` 导入并启用，或将完整 `novel-live-dm/` 放入技能目录（确认可见 `novel-live-dm/SKILL.md`，外面不要再套版本目录）。
- **普通网页 / 手机 App 对话框（ChatGPT / Gemini / DeepSeek / 豆包 / Kimi 等）**：
  - **免下载 1 秒直读开玩（推荐国内手机/网页用户）**：
    - 国内免翻墙首选镜像直链：`https://cdn.jsdelivr.net/gh/curatrend-debug/Novel-Live-DM@main/docs/play.txt`（备用：`https://fastly.jsdelivr.net/gh/curatrend-debug/Novel-Live-DM@main/docs/play.txt`）
    - GitHub Pages 直读链：`https://curatrend-debug.github.io/Novel-Live-DM/play.txt`（也可访问直读首页 `https://curatrend-debug.github.io/Novel-Live-DM/` 获取 7 大题材独立直读链接 `genres/00.txt`～`06.txt`）
    - **重要提示**：请勿直接把 `github.com` 仓库首页发给豆包（会被 `robots.txt` 拦截），直接发送上面任意一条 `play.txt` 直链并说“帮我读取这个链接里的小说互动规则开始玩”即可 1 秒开局。
  - **离线单文件 TXT 玩法**：在 [Releases](https://github.com/curatrend-debug/Novel-Live-DM/releases) 下载 **`Novel-Live-DM_v1.0.3_网页开玩文本.zip`**，解压后按想玩的题材挑对应那 **1 份 `.txt`**，直接发给 AI 即可秒开游玩，完全无需懂任何配置。
- **升级更新必看（防干扰）**：每次安装新版本后，**请务必删除或停用旧版本技能包 / 旧版网页 TXT**，只保留最新一份，防止新旧规则冲突影响体验。
- **小说来源**：可贴 1～3 章片段，或上传自己可合法使用的文件并指定起止章；仅报书名时会先核对公开设定；一句话原创脑洞也能直接开局。没有图像工具也能纯文字畅玩。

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

自由描述动作或台词、`给点思路`、`只读`、`快进到……`、`加点糖/加点拉扯张力/虐一点/冷幽默`、`看他视角`、`看某某番外`、`狠一点/甜一点/换个说法`、`查行囊`、`查线索`、`存档`、`重来`、`导出成书`、`开启/关闭语言学习`、`检查更新`。可随时声明 `无CP/独美`、切第三人称、要求少给选项或关闭结局寄语。

## 本地切章脚本（可选，Python 3.10+，仅标准库）

```sh
python3 scripts/extract_chapter_context.py "小说.epub" --list
python3 scripts/extract_chapter_context.py "小说.epub" --start 186 --end 187
python3 scripts/extract_chapter_context.py "小说.epub" --start 186 --end 187 --page 2 --out "第2片.md"
```

默认按原书章号切取，卷内重号用 `--list` 查序号再加 `--by index`；每片最多 8,000 字符（含标题、近 4 章章首摘录、上一章末尾文风指纹与续取提示），EPUB 按 OPF `spine` 顺序读取，全面兼容 UTF-8 / GBK / Markdown。运行全套 19 项回归测试：

```sh
python3 -m unittest discover -s tests -v
```

## 许可、版权边界与社区投稿反馈

- **开源协议**：本仓库原创代码与规则文档采用 **MIT License**（详见 `LICENSE`）。用户自行导入的小说原文、译本、图片及第三方角色素材仍依各自权利条件处理；公开示例仅使用自有、获授权或已核实公版文本。
- **更新、反馈与神剧情投稿**：欢迎在官方仓库 [https://github.com/curatrend-debug/Novel-Live-DM](https://github.com/curatrend-debug/Novel-Live-DM) 点亮 Star 或提 Issue；国内免翻墙用户可直接前往作者小红书号 **`7433684591`** 获取最新版包体、留言反馈改进，或**投稿你亲手改写出的神级剧情与名场面**！永久免费开源，对话内永不弹收款码。
