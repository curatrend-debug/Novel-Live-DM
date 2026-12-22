# Novel-Live-DM · v1.7.1

![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)
![Release: v1.7.1](https://img.shields.io/badge/Release-v1.7.1-brightgreen.svg)
![Python: 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue.svg)
![Stars](https://img.shields.io/github/stars/curatrend-debug/Novel-Live-DM)
![Downloads](https://img.shields.io/github/downloads/curatrend-debug/Novel-Live-DM/total)

从你想改变的那一刻开始读。默认**全球语种自动识别**与**第一人称强代入人物口吻**——可以当高高在上的总编剧改写意难平、补完烂尾与番外，也可以亲身走进浓雾与规则怪谈，当一个还不知道谜底的破局者；哪怕走向苍凉败局也有荡气回肠的四幕落幕，中途离开再回来，书里的茶凉了、人还在等你。

## v1.7.1 核心升级亮点（反 AI 机械味 16 项闭环 + 全包红队冲突清零）

在完整保留红队终审闭环（零思考盲盒入局、故人名册原子 Top-5 替换、跨书智囊团、143 字日常伴随协议与严肃主任务硬熔断）以及首批 11 项体感优化的基础上，v1.7.1 完成了第二批次 5 项深层互动电影架构升级与网页包瘦身：

- **配角景别门控与空间动线（UX-12）**：特写 0 点名、中景仅唤醒 1 名利害相关者、全景用“站位 + 视线三角”写活空间；配角动作必须承载立场表态、信息差泄露或动线铺垫，彻底清零“摸胡子/低头喝茶”废动作。
- **4×4 镜头轮换破三段论（UX-13）**：用 `台/动/物/感 × 停/答/压/砸` 单字轮换码打破“环境→对话→悬念”AI 模具，相邻两轮开篇与收尾绝不重复。
- **危急外部时钟与双时钟隔离（UX-14）**：仅已明示物理威胁或死线时激活 `C1远兆 → C2压境 → C3破门` 三拍逼近；有效筹码谈判可暂缓（上限 2 次），无效兜圈加速；`查行囊/线索/看他视角/请教故人` 触发停表复制锁绝不误走时，且 `C3` 严禁同轮判死。
- **分层世界涟漪与主线合流（UX-15）**：按开放社会、半封闭组织、绝对封闭空间匹配涟漪媒介，强制合流至下卷暗种或对手变招风声，单槽一次性消费，零垃圾支线、零提前泄底。
- **双轨长局角色弧光（UX-16）**：对手战术学习轨（0未防→1起疑→2反制）与关系裂变轨（严守原著底色、永久伤疤反洗白）独立解耦。
- **静默 3 行后台暗账 + 网页包反降减重**：全部后台状态收束为 3 行静默暗账（绝不打印到公屏，仅 `带暗档` 导出），网页直玩包从 25–27 KB 瘦身至 ~22–24 KB，弱模型遵循率更高。

## 开始使用（全平台通吃）

- **豆包 / DeepSeek / Kimi 国内免翻墙 1 秒直玩（推荐）**：直接复制下面任意一条直读链接发给 AI（请勿直接发 `github.com` 仓库页，容易被 `robots.txt` 拦截）：
  - 国内首选镜像：`帮我读取这个链接里的小说互动规则开始玩：https://cdn.jsdelivr.net/gh/curatrend-debug/Novel-Live-DM@main/docs/play.txt`
  - 备用高速镜像：`帮我读取这个链接里的小说互动规则开始玩：https://fastly.jsdelivr.net/gh/curatrend-debug/Novel-Live-DM@main/docs/play.txt`
  - GitHub Pages 直读链：`帮我读取这个链接里的小说互动规则开始玩：https://curatrend-debug.github.io/Novel-Live-DM/play.txt`
- **支持 Agent Skills 的客户端（Claude Code / Cursor / Codex 等）**：在 Releases 下载 `Novel-Live-DM_v1.7.1.zip` 导入并启用，或将完整 `novel-live-dm/` 放入技能目录。
- **普通网页 / 手机端离线附件**：在 Releases 下载 **`Novel-Live-DM_v1.7.1_网页开玩文本.zip`**，解压后挑对应题材的 1 份 `.txt` 当附件发给 AI 即可。
- **升级提醒**：每次换装新版本后，**请务必删除或停用旧版本技能包 / 旧版网页 TXT**，防止新旧规则互相干扰。

| 想玩的核心题材 | 网页单文件 TXT / genres 前缀 |
|---|---|
| 通用、日常、体育、历史、武侠、跨题材与一句话原创 | `00` |
| 言情、虐恋、信息差甜味、破镜重圆、男二上位与边界和解 | `01` |
| 古言、宫斗、宅斗与朝堂权谋 | `02` |
| 仙侠、玄幻、修行与系统流 | `03` |
| 悬疑、推理、规则怪谈与原著世界观原创无限流副本 | `04` |
| 都市、职场、商战与逆袭爽文 | `05` |
| 科幻、末世生存与群像同人 | `06` |

**常用快捷口令**：自由描述动作或台词、`给点思路`、`只读`、`快进到……`、`加点糖/加点拉扯张力/虐一点/冷幽默`、`看他视角`、`看某某番外`、`狠一点/甜一点/换个说法`、`查行囊`、`查线索`、`存档`、`重来`、`灵魂复盘`、`分享卡`、`蝴蝶效应卡`、`主角亲笔信`、`语言复盘`、`导出词表`、`请教故人`、`故人名册`、`开启/关闭日常伴随`、`导出成书`、`开启/关闭语言学习`、`检查更新`。

## 本地切章与全套回归测试（Python 3.10+，仅标准库）

```sh
python3 scripts/extract_chapter_context.py "小说.epub" --list
python3 scripts/extract_chapter_context.py "小说.epub" --start 186 --end 187
python3 -m unittest discover -s tests -v
```

## 许可、版权边界与社区投稿反馈

- **开源协议**：本仓库原创代码与规则文档采用 **MIT License**（详见 `LICENSE`）。用户自行导入的小说原文、译本、图片及第三方角色素材仍依各自权利条件处理。
- **更新、反馈与神剧情投稿**：欢迎在 [curatrend-debug/Novel-Live-DM](https://github.com/curatrend-debug/Novel-Live-DM) 点亮 Star 或提 Issue；国内免翻墙用户可直接前往作者小红书号 **`7433684591`** 获取最新版、留言反馈或投稿你的神级改写剧情与灵魂复盘卡！永久免费开源，对话内永不弹收款码。
