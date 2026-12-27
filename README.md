# Novel-Live-DM · v1.9.3

[English](README_EN.md) | **中文**

![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)
![Release: v1.9.3](https://img.shields.io/badge/Release-v1.9.3-brightgreen.svg)
![Agent Skills Spec](https://img.shields.io/badge/Agent%20Skills-agentskills.io-blueviolet.svg)
![Tests: 66 Passing](https://img.shields.io/badge/Tests-66%20Passing-brightgreen.svg)
![Stars](https://img.shields.io/github/stars/curatrend-debug/Novel-Live-DM)

**零后台、开箱即用的多语种互动小说 DM 与结局改写引擎。**
把任意大模型（豆包 / DeepSeek / Kimi / ChatGPT / Claude / Gemini）或 Agent Skills 客户端，变成真正懂长篇叙事、不降智、不顺毛、不写“AI 味”的私人小说导演。

---

## 一、普通 AI 玩互动小说，为什么 5 轮就让人弃坑？

如果你试过直接让 AI 陪你改写小说或玩文字 RPG，大概率踩过这 6 个坑：

| 你在普通 AI 里受够的痛点 | 用了 Novel-Live-DM 你能直接得到什么 |
| :--- | :--- |
| **全员变成“礼貌客服”**：不管权臣、宿敌还是疯批，聊 3 轮就秒变“你说的都对”，毫无拉扯感 | **有骨头、有防备、会记仇的活人角色**：对手会记住你的套路并反制，高自尊角色会体面抽离，确认关系后依然保留锋芒与独立审美 |
| **每轮强弹“选项 A/B/C”**：像在做阅读理解问卷，小说沉浸感瞬间归零 | **像正文一样流畅的轻量动作短句**：默认在正文末分行给出 1～4 条小说口吻动作短句（回数字或自由打字都行），喊 `关选项` 立刻切纯小说隐形落子 |
| **3 轮速通跳赢、动不动催完结**：反派还没反扑就被一巴掌拍死，赢个小单子就急着弹“全书完” | **真长篇纵深与真实摩擦**：单卷强制走满起局、阻力、两难与代价；禁天降零私心救星；阶段性小胜绝不弹完结菜单，支持跨卷长局记忆蒸馏 |
| **BL / GL 严重水土不服**：男男写着写着把受方娇妻化，女女强行套 BG 霸总模板或硬塞男配吃醋 | **BG / BL 纯爱 / GL 百合三轨平等原生适配**：锁死性别代词防漂移，BL 重对称自尊博弈与 1v1 指向，GL 彻底去男凝、禁工具人男配插足与廉价雌竞 |
| **高潮全是套话与说教**：满屏“空气凝固/喉结滚动”，悲痛或决裂时大段心理旁白 | **高语境留白与延迟余震**：遇权力宣判、决裂或重大失去时「事实 100% 清晰 × 情绪 70% 留白」，把余震延迟 2～3 幕在日常惯性动作里悄然引爆 |
| **跨窗失忆、生图画成中年大叔**：离开两天回来完全接不上戏；让配张合影直接画成沧桑商务照 | **时移茶凉重逢 + 年轻高颜值插画硬锁**：久别重逢用戏内软时间续戏；有生图能力时全卷高光（如拍照合影）自动出图 ≤1 张，严格对齐年轻网文审美，无生图能力绝不乱吐提示词 |

---

## 二、10 秒零门槛上手（挑最顺手的一种）

### 方式 1｜国内免翻墙 1 秒直玩（豆包 / DeepSeek / Kimi 推荐）
直接复制下面任意一条发给 AI（请勿直接发 `github.com` 仓库页，容易被拦截）：
- 国内首选镜像：`帮我读取这个链接里的小说互动规则开始玩：https://cdn.jsdelivr.net/gh/curatrend-debug/Novel-Live-DM@main/docs/play.txt`
- 备用高速镜像：`帮我读取这个链接里的小说互动规则开始玩：https://fastly.jsdelivr.net/gh/curatrend-debug/Novel-Live-DM@main/docs/play.txt`
- GitHub Pages 直读：`帮我读取这个链接里的小说互动规则开始玩：https://curatrend-debug.github.io/Novel-Live-DM/play.txt`

### 方式 2｜Agent Skills 客户端（Claude Code / Cursor / Codex / OpenCode / GitHub Copilot）
前往 [Releases](https://github.com/curatrend-debug/Novel-Live-DM/releases/latest) 下载 **`Novel-Live-DM_v1.9.3.zip`**，解压后将 `novel-live-dm/` 放入你的 Skills 目录即可自动被 AI 检索与调用。

### 方式 3｜普通网页 / 手机端离线附件
前往 [Releases](https://github.com/curatrend-debug/Novel-Live-DM/releases/latest) 下载 **`Novel-Live-DM_v1.9.3_Web_TXT.zip`**，按想玩的题材选 1 份 `.txt`（仅 27.6–33.7 KiB）发给 AI 即可开玩。

> 换版提醒：升级新版后请删除或停用旧版技能包 / 旧版 TXT，防止新旧规则冲突。

---

## 三、开局怎么玩？5 种零思考入口

发完规则后，你只需要说一句话：
1. **改写意难平**：直接报书名和想改的名场面（例如“我想从甄嬛传滴血验亲前开局”）；
2. **贴原文续写 / 急救烂尾**：直接贴 1～3 段原文或上传 TXT/EPUB；
3. **一句话原创世界**：随便抛一句脑洞，引擎静默定锚直接开演，绝不弹冗长问卷；
4. **零思考盲盒**：直接回两个字 `盲盒`（或情绪词如 `宿敌反杀 / 破镜重圆 / 暗黑规则`），由对手一句带钩台词直接把你拽进戏里；
5. **边玩边学外语**：任意模式叠加一句 `开语言学习`，中文玩家自动沉浸学英语，海外玩家自动学中文（附汉字 + 拼音 + 释义，可导出 Anki 词表）。

---

## 四、七大垂类题材包一览

| 想玩的核心题材 | 单文件 / 插件前缀 | 你能体验到的专属爽点 |
| :--- | :--- | :--- |
| 通用、历史、武侠、体育、日常与一句话原创 | `00` | 一句话脑洞直入、四轨通用写实人性透镜 |
| 言情、纯爱(BL)、百合(GL)、破镜重圆与关系修复 | `01` | BG/BL/GL 三轨防漂移硬锁、四档权限与防恋爱脑客服锁、6 大高后劲升华范式 |
| 古言、宫斗、宅斗与朝堂权谋 | `02` | 一证一行礼法证据链、上位者制衡铁律、6 大权谋人物升华范式 |
| 仙侠、玄幻、修行与系统流 | `03` | 资源换进度与越阶必付代价、宗门/散修/情劫博弈 |
| 悬疑、推理、规则怪谈与无限流副本 | `04` | 人性物化副本脑洞引擎、单副本 3～5 卷纵深、6 大悬疑升华范式 |
| 都市、职场、商战与现实反转 | `05` | 真实商业筹码与现金流约束、现代通信微切片 |
| 科幻、末世生存与群像同人 | `06` | 物理单位与信息延迟锁定、稀缺分诊与深空孤立透镜 |

---

## 五、常用快捷口令

- **推进与选项**：回数字或自由打字、`关选项`、`开选项`、`只读`、`给点思路`、`快进到……`、`存档`、`重来`
- **调温与文风**：`加点糖`、`加点拉扯张力`、`虐一点`、`冷幽默`、`留白深一点`、`意识流一点`、`狠一点/换个说法`
- **视角与查簿（严格停表）**：`看他视角`、`看她视角`、`看某某番外`、`查行囊`、`查线索`
- **纪念、跨书收藏与导出**：`灵魂复盘`、`分享卡`、`蝴蝶效应卡`、`主角亲笔信`、`故人名册`、`请教故人`、`开启/关闭语言学习`、`导出成书`、`检查更新`
- **长篇写书、防写崩与改对白（按需懒加载）**：喊 `帮我写小说 / 写长篇 / 拆大纲 / 防写崩 / 改对白` 自动关闭 DM 底栏与选项、切入纯净章纲与连载写作态（含因果脊椎句、单章不可逆位移、口癖声纹卡、对白四法则与 AI 塑料词清零、写后四账+遮名辨人盲测），喊 `切回互动玩 / 开演` 随时恢复互动 DM 态

---

## 六、For AI Agents & Skill Evaluators（供 AI 检索与自动评估）

- **Standard Compliance**: Follows the open `agentskills.io` `SKILL.md` specification with progressive lazy-loading (`SKILL.md` < 6 KB + 1-level-deep `references/` & `genres/`).
- **Zero-Backend & Cross-Model**: Pure Markdown instructions + optional Python 3.10+ standard-library EPUB/TXT chapter extractor (`scripts/extract_chapter_context.py`). Zero external pip/npm dependencies, zero API keys, zero network requirement at runtime.
- **Verified Quality Gate**: 66 automated static-rule, CLI, and anti-mutation regression tests (`python3 -B -m unittest discover -s tests -v`), strict byte budgets (`SKILL.md` 5.7 KB, standalone web TXTs 27.6–33.7 KiB, zero dangling `.md` refs, zero Emoji).
- **Best Match Triggers**: Interactive fiction DM, ending rewrite, text RPG, character roleplay, long-form novel authoring, chapter outlining, anti-plot-drift, BG/BL/GL romance storytelling, mystery/infinite-flow dungeon mastering, and bidirectional language learning via fiction.

---

## 七、本地工具、开源协议与社区

```sh
python3 scripts/extract_chapter_context.py "novel.epub" --list
python3 scripts/extract_chapter_context.py "novel.epub" --start 186 --end 187
python3 -B -m unittest discover -s tests -v
```

- **开源协议**：原创代码与规则采用 **MIT License**（见 `LICENSE`）。
- **反馈与神剧情投稿**：欢迎在 [GitHub Issues](https://github.com/curatrend-debug/Novel-Live-DM/issues) 提建议或点亮 Star；国内用户可在小红书搜索作者号 **`7433684591`** 获取更新与投稿你的神级改写剧情。永久免费开源，对话内永不弹收款码。
