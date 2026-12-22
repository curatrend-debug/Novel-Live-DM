# Novel-Live-DM（v1.7.1）

![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)
![Release: v1.7.1](https://img.shields.io/badge/Release-v1.7.1-brightgreen.svg)
![Python: 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue.svg)
![Stars](https://img.shields.io/github/stars/curatrend-debug/Novel-Live-DM)
![Downloads](https://img.shields.io/github/downloads/curatrend-debug/Novel-Live-DM/total)

**把任何一本小说变成你能亲自下场改命的互动电影。**

不用写代码、不用配 API、永久免费开源。你可以当总编剧重回名场面改写意难平、替烂尾书补全结局，也可以零思考抽一局原创悬疑、宫斗、言情或规则怪谈副本。

## 为什么玩起来不像普通 AI 写文

- **彻底告别“每次给你 3 个选项”的机械味**：没有出戏的“选项 1/2/3”或系统弹窗，剧情会根据当下紧张度自然收尾——生死关头只留一条活路，大局博弈才给多个切口，甚至在你既想杀又想救时把剑悬在半空等你拍板。
- **会呼吸的篇幅与镜头**：轻声试探只写百余字快切，大殿对质与身份揭穿放慢镜头写透千字；相邻两轮绝不重复“环境→对话→悬念”的 AI 老套路。
- **对手会记仇变招，世界不会原地冻结**：同一套路用两次，高智商对手会提前堵死证人甚至反设假证；危急关头原地兜圈会听见脚步逼近，而查线索、看他视角则严格停表不坑人。
- **伏笔提前埋、结局不仓促**：当前大戏演到中段就悄悄埋下下一卷的草蛇灰线；哪怕走向苍凉败局，也有荡气回肠的四幕落幕与随时可翻盘的悔笔入口。
- **中途离开，书里的人还在等你**：隔半小时或隔天回来，茶凉了、香短了，心腹、宿敌与攻略对象会按各自脾气把戏无缝接上。
- **养成的角色能带进下一本书**：通关后可把心仪角色收入「故人名册」，开新书卡关时喊 `请教故人` 隔空支招。

## 10 秒上手（选最顺手的一种）

### 方式一：豆包 / DeepSeek / Kimi 国内免翻墙直玩（最推荐）
不用下载任何文件，直接复制下面这句话发给 AI（不要直接发 GitHub 仓库主页，容易被拦截）：

```text
帮我读取这个链接里的小说互动规则开始玩：https://cdn.jsdelivr.net/gh/curatrend-debug/Novel-Live-DM@main/docs/play.txt
```

- 备用高速链接：`https://fastly.jsdelivr.net/gh/curatrend-debug/Novel-Live-DM@main/docs/play.txt`
- GitHub Pages 链接：`https://curatrend-debug.github.io/Novel-Live-DM/play.txt`

### 方式二：手机 / 网页离线发送单文件（题材专精版）
前往 [Releases](https://github.com/curatrend-debug/Novel-Live-DM/releases/latest) 下载 **`Novel-Live-DM_v1.7.1_Web_TXT.zip`**，解压后挑 1 份对应题材的 `.txt` 当附件发给任意 AI 即可：

| 想玩什么题材 | 选这份文件 |
|---|---|
| 通用、历史、武侠、日常、一句话原创 | `00_通用与跨题材.txt` |
| 言情、虐恋、破镜重圆、男二上位 | `01_言情与关系.txt` |
| 古言、宫斗、宅斗、朝堂权谋 | `02_宫斗与权谋.txt` |
| 仙侠、玄幻、修行、系统流 | `03_仙侠与玄幻.txt` |
| 悬疑推理、无限流、规则怪谈 | `04_悬疑与无限流.txt` |
| 都市、职场、商战、逆袭爽文 | `05_都市与职场.txt` |
| 科幻、末世生存、群像同人 | `06_科幻末世与群像.txt` |

### 方式三：支持 Agent Skills 的客户端（Claude Code / Cursor / Codex 等）
前往 [Releases](https://github.com/curatrend-debug/Novel-Live-DM/releases/latest) 下载 **`Novel-Live-DM_v1.7.1.zip`** 导入并启用。每次升级新版后，请删除旧版技能包或旧 `.txt`，避免新旧规则互相干扰。

## 开局怎么说第一句话（任选一句直接开演）

- **改写名场面**：“我想演《甄嬛传》滴血验亲，这一世我要提前布局保住果郡王。”
- **贴原文续写 / 烂尾急救**：直接粘贴 1～3 章小说原文，说“从这里接手，把结局改成双向奔赴”。
- **一句话原创副本**：“给我开一个民国浓雾列车规则怪谈副本，我是最后一个上车的失忆乘客。”
- **懒得想设定（盲盒开局）**：直接回复 `盲盒`，或发一个情绪词如 `禁忌拉扯`、`宿敌反杀`、`死对头破冰`、`暗黑规则`，角色直接一句台词拉你入戏。

## 游玩中随时可用的快捷口令

- **调口味与节奏**：`加点糖` / `加点拉扯张力` / `虐一点` / `加点冷幽默` / `无CP` / `快进到……` / `只读` / `给点思路` / `狠一点` / `换个说法`
- **看秘密与支线（均不消耗时间）**：`看他视角`（回看对方刚才的内心戏）/ `看某某番外` / `查行囊` / `查线索`
- **存档与翻盘**：`存档` / `重来` / `回到某某节点前`
- **高光纪念与成书**：`分享卡` / `灵魂复盘` / `蝴蝶效应卡` / `主角亲笔信` / `导出成书`
- **故人与边玩边学外语**：`故人名册` / `请教故人` / `开启日常伴随` / `开启语言学习`（中文玩家学英语，海外玩家沉浸学中文）/ `导出词表` / `检查更新`

## 开发者工具（本地切章与回归测试）

支持 Python 3.10+（仅标准库），可把整本 `.epub` / `.txt` 精准切出指定章节喂给 AI：

```bash
python3 scripts/extract_chapter_context.py "小说.epub" --list
python3 scripts/extract_chapter_context.py "小说.epub" --start 186 --end 187
python3 -m unittest discover -s tests -v
```

## 开源协议与社区交流

- 原创规则与脚本采用 **MIT License**（详见 `LICENSE`），永久免费，对话内永不弹收款码。用户自行导入的小说原文与图片素材请遵守各自版权条件。
- 欢迎在 [GitHub](https://github.com/curatrend-debug/Novel-Live-DM) 点 Star 或提建议；国内玩家可直接搜作者小红书号 **`7433684591`** 获取新版动态、反馈体验或投稿你的神级改写剧情与灵魂复盘卡。
