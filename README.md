# Novel-Live-DM · v1.3.0

![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)
![Release: v1.3.0](https://img.shields.io/badge/Release-v1.3.0-brightgreen.svg)
![Python: 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue.svg)
![Stars](https://img.shields.io/github/stars/curatrend-debug/Novel-Live-DM)
![Downloads](https://img.shields.io/github/downloads/curatrend-debug/Novel-Live-DM/total)

从你想改变的那一刻开始读。默认**全球语种自动识别**与**第一人称强代入人物口吻**——可以当高高在上的总编剧改写意难平、补完烂尾与番外，也可以亲身走进浓雾与规则怪谈，当一个还不知道谜底的破局者；哪怕走向苍凉败局也有荡气回肠的四幕落幕，中途离开再回来，书里的茶凉了、人还在等你。

## v1.3.0 核心升级亮点
- **非完美终局「人走茶凉」四幕落幕法则**：走向失势、破产、众叛亲离或任务失败时，彻底告别冷冰冰的“你失败了，是否重来”；严格按「器物变冷 → 故人散 → 宿敌众生相 → 本色余韵」四拍自然段收束，回扣真实抉择、绝不强行洗白，无缝衔接灵魂复盘卡与悔笔重开。
- **「时移茶凉 · 活人感戏内重逢」**：隔了一会儿回来、跨窗口贴存档或说“我回来了”，AI 绝不跳出戏外客服寒暄，而是按 7 大题材软时间锚点（凉茶、残香、冷咖啡、换岗）与人物关系分流自然接戏，且严守防越权铁律（绝不借离开擅自替玩家做决定或判输）。
- **双层主线栈防漂移 + 随时高光切片分享 + 双向语言学习正反馈**：支线 2～3 轮自然重力回拉、单卷高光停表出卡不终结剧情（灵魂复盘+角色亲口评语+6大题材 Style DNA 海报+蝴蝶效应卡+亲笔信+双语词表）。

## 开始使用（全平台通吃）

- **豆包 / DeepSeek / Kimi 国内免翻墙 1 秒直玩（推荐）**：直接复制下面任意一条直读链接发给 AI（请勿直接发 `github.com` 仓库页，容易被 `robots.txt` 拦截）：
  - 国内首选镜像：`帮我读取这个链接里的小说互动规则开始玩：https://cdn.jsdelivr.net/gh/curatrend-debug/Novel-Live-DM@main/docs/play.txt`
  - 备用高速镜像：`帮我读取这个链接里的小说互动规则开始玩：https://fastly.jsdelivr.net/gh/curatrend-debug/Novel-Live-DM@main/docs/play.txt`
  - GitHub Pages 直读链：`帮我读取这个链接里的小说互动规则开始玩：https://curatrend-debug.github.io/Novel-Live-DM/play.txt`
- **支持 Agent Skills 的客户端（Claude Code / Cursor / Codex 等）**：在 Releases 下载 `Novel-Live-DM_v1.3.0.zip` 导入并启用，或将完整 `novel-live-dm/` 放入技能目录。
- **普通网页 / 手机端离线附件**：在 Releases 下载 **`Novel-Live-DM_v1.3.0_网页开玩文本.zip`**，解压后挑对应题材的 1 份 `.txt` 当附件发给 AI 即可。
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

**常用快捷口令**：自由描述动作或台词、`给点思路`、`只读`、`快进到……`、`加点糖/加点拉扯张力/虐一点/冷幽默`、`看他视角`、`看某某番外`、`狠一点/甜一点/换个说法`、`查行囊`、`查线索`、`存档`、`重来`、`灵魂复盘`、`分享卡`、`蝴蝶效应卡`、`主角亲笔信`、`语言复盘`、`导出词表`、`导出成书`、`开启/关闭语言学习`、`检查更新`。

## 本地切章与全套回归测试（Python 3.10+，仅标准库）

```sh
python3 scripts/extract_chapter_context.py "小说.epub" --list
python3 scripts/extract_chapter_context.py "小说.epub" --start 186 --end 187
python3 -m unittest discover -s tests -v
```

## 许可、版权边界与社区投稿反馈

- **开源协议**：本仓库原创代码与规则文档采用 **MIT License**（详见 `LICENSE`）。用户自行导入的小说原文、译本、图片及第三方角色素材仍依各自权利条件处理。
- **更新、反馈与神剧情投稿**：欢迎在 [curatrend-debug/Novel-Live-DM](https://github.com/curatrend-debug/Novel-Live-DM) 点亮 Star 或提 Issue；国内免翻墙用户可直接前往作者小红书号 **`7433684591`** 获取最新版、留言反馈或投稿你的神级改写剧情与灵魂复盘卡！永久免费开源，对话内永不弹收款码。
