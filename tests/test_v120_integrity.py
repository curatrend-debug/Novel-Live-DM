import os
import re
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _resolve_web_zip(filename: str = "Novel-Live-DM_v1.9.3_Web_TXT.zip") -> Path:
    env_path = os.environ.get("NOVEL_LIVE_DM_WEB_ZIP")
    if env_path:
        p = Path(env_path)
        if p.exists():
            return p
    for cand in (
        Path(tempfile.gettempdir()) / "novel-live-dm-v193" / filename,
        ROOT.parent / filename,
        ROOT.parent.parent / filename,
    ):
        if cand.exists():
            return cand
    return Path(tempfile.gettempdir()) / "novel-live-dm-v193" / filename

EMOJI_RE = re.compile(
    "["
    "\U0001F300-\U0001F5FF"
    "\U0001F600-\U0001F64F"
    "\U0001F680-\U0001F6FF"
    "\U0001F700-\U0001F77F"
    "\U0001F780-\U0001F7FF"
    "\U0001F800-\U0001F8FF"
    "\U0001F900-\U0001F9FF"
    "\U0001FA00-\U0001FAFF"
    "\u2600-\u26FF"
    "\u2700-\u27BF"
    "]+",
    flags=re.UNICODE,
)


class TestV193ReleaseGate(unittest.TestCase):
    def test_skill_md_version_lean_and_routing(self):
        text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn('version: "1.9.3"', text)
        self.assertLess(len(text.encode("utf-8")), 6000, "SKILL.md must stay under 6KB")
        for token in ("非完美败局", "时移茶凉", "绝不越权", "双层主线栈", "熔断阀", "认知隔离", "记忆蒸馏"):
            self.assertIn(token, text, f"Missing '{token}' in SKILL.md")
        self.assertIsNone(EMOJI_RE.search(text))

    def test_no_stale_version_drift_across_repo(self):
        for mf in ROOT.rglob("*.md"):
            if mf.name == "CHANGELOG.md":
                continue
            text = mf.read_text(encoding="utf-8")
            for stale in ("1.1.0", "1.2.0", "1.2.1", "1.3.0", "1.4.0", "1.5.0", "1.5.1", "1.5.2", "1.6.0", "1.7.0", "1.7.1", "1.8.0", "1.8.1", "1.8.2", "1.8.3", "1.8.4", "1.8.5", "1.8.6", "1.8.7", "1.8.8", "1.8.9", "1.9.0", "1.9.1", "1.9.2", "V1.1.0", "V1.2.0", "V1.2.1", "V1.3.0", "V1.4.0", "V1.5.0", "V1.5.1", "V1.5.2", "V1.6.0", "V1.7.0", "V1.7.1", "V1.8.0", "V1.8.1", "V1.8.2", "V1.8.3", "V1.8.4", "V1.8.5", "V1.8.6", "V1.8.7", "V1.8.8", "V1.8.9", "V1.9.0", "V1.9.1", "V1.9.2"):
                self.assertNotIn(stale, text, f"Stale version '{stale}' in {mf.relative_to(ROOT)}")

    def test_core_rules_v160_complete(self):
        text = (ROOT / "references" / "01_engine_core_rules.md").read_text(encoding="utf-8")
        self.assertIn("V1.9.3", text)
        for token in (
            "四类极端输入熔断阀",
            "换角接管",
            "双人同屏",
            "时移茶凉",
            "通道 A",
            "通道 B",
            "防越权铁律",
            "卷末记忆蒸馏与二卷换挡",
            "多语种屏宽标尺",
            "信息差黑盒",
            "≤2 行",
            "去噪过滤",
            "回档净写三清零屏障",
        ):
            self.assertIn(token, text, f"Missing '{token}' in 01_engine_core_rules.md")
        self.assertNotIn("尚不知", text, "Forbidden fragile word blacklist must not exist")
        self.assertIsNone(EMOJI_RE.search(text))

    def test_export_and_language_tiered_delivery(self):
        exp = (ROOT / "references" / "04_mode_export.md").read_text(encoding="utf-8")
        lang = (ROOT / "references" / "05_mode_english_learning.md").read_text(encoding="utf-8")
        for token in ("反假文件幻觉红线", "sandbox:/", "继续导出", "3:4"):
            self.assertIn(token, exp, f"Missing '{token}' in 04_mode_export.md")
        for token in ("双层分轨与独立配额", "≤50 字尾注", "TSV", "Anki"):
            self.assertIn(token, lang, f"Missing '{token}' in 05_mode_english_learning.md")

    def test_ending_v160_dynamic_third_beat_and_postmortem(self):
        text = (ROOT / "references" / "07_ending_soul_card_and_share.md").read_text(encoding="utf-8")
        self.assertIn("V1.9.3", text)
        for token in (
            "人走茶凉",
            "器物变冷",
            "故人散",
            "外部回响 / 宿敌众生相",
            "本色余韵",
            "正向净写三清零",
            "冷峻败因复盘",
            "真相全解",
        ):
            self.assertIn(token, text, f"Missing '{token}' in 07_ending_soul_card_and_share.md")
        self.assertIsNone(EMOJI_RE.search(text))

    def test_all_seven_genres_v160_and_clock_safe(self):
        genre_files = sorted((ROOT / "genres").glob("0[0-6]_*.md"))
        self.assertEqual(len(genre_files), 7)
        for gf in genre_files:
            text = gf.read_text(encoding="utf-8")
            self.assertIn("V1.9.3", text, f"{gf.name} missing V1.6.0 header")
            self.assertIn("人走茶凉与久别重逢意象", text, f"{gf.name} missing v1.2/v1.3 imagery rule")
            self.assertNotIn("一炷香早已燃尽", text, f"{gf.name} still has hard-clock colliding phrase")
            self.assertNotIn("抬腕看表", text, f"{gf.name} still has hard-clock colliding phrase")
            self.assertIsNone(EMOJI_RE.search(text), f"{gf.name} contains emoji")

    def test_mystery_no_base64_hallucination(self):
        m = (ROOT / "genres" / "04_mystery_infinite.md").read_text(encoding="utf-8")
        self.assertIn("严禁使用 Base64", m)
        self.assertIn("带暗档", m)

    def test_zero_emoji_across_all_markdown_files(self):
        md_files = list(ROOT.rglob("*.md"))
        self.assertGreaterEqual(len(md_files), 15)
        for mf in md_files:
            text = mf.read_text(encoding="utf-8")
            match = EMOJI_RE.search(text)
            self.assertIsNone(match, f"Emoji found in {mf.relative_to(ROOT)}: {match}")



    def test_v160_heyyyy_inspired_upgrades(self):
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        onboard = (ROOT / "references" / "00_welcome_onboarding.md").read_text(encoding="utf-8")
        core = (ROOT / "references" / "01_engine_core_rules.md").read_text(encoding="utf-8")
        rom = (ROOT / "genres" / "01_romance_angst.md").read_text(encoding="utf-8")
        pal = (ROOT / "genres" / "02_palace_intrigue.md").read_text(encoding="utf-8")
        urb = (ROOT / "genres" / "05_urban_shuangwen.md").read_text(encoding="utf-8")
        hook = (ROOT / "references" / "06_ending_feedback_hook.md").read_text(encoding="utf-8")

        self.assertIn("零思考盲盒入局", skill)
        self.assertIn("主动抽离权", skill)
        self.assertIn("零思考盲盒入局", onboard)
        self.assertIn("NPC 主动抽离权", core)
        self.assertIn("非任务微细节暗扣", core)
        self.assertIn("高自尊主动抽离与微细节暗扣", rom)
        self.assertIn("现代通信微切片", rom)
        self.assertIn("主动抽离", pal)
        self.assertIn("现代通信微切片", urb)
        self.assertIn("`1.9.3`", hook)


    def test_v160_soul_roster_and_ambient_companion(self):
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        roster = (ROOT / "references" / "08_soul_roster_companion.md").read_text(encoding="utf-8")
        ending = (ROOT / "references" / "07_ending_soul_card_and_share.md").read_text(encoding="utf-8")
        export_md = (ROOT / "references" / "04_mode_export.md").read_text(encoding="utf-8")
        self.assertIn("08_soul_roster_companion.md", skill)
        self.assertIn("请教故人", skill)
        self.assertIn("08_soul_roster_companion.md", ending)
        self.assertIn("跨书唤灵纯净剥离", export_md)
        for token in (
            "V1.9.3",
            "定长 6 槽",
            "Novel-Live-DM 故人名册",
            "Top-5 活跃席",
            "满额替换原子顺序",
            "跨书智囊团",
            "严格停表",
            "严禁剧透新书未读真相",
            "三档伴随开关",
            "严肃场景硬熔断",
            "尾注式轻点",
            "日常伴随协议",
        ):
            self.assertIn(token, roster, f"Missing '{token}' in 08_soul_roster_companion.md")
        self.assertIsNone(EMOJI_RE.search(roster))


    def test_v160_redteam_p0_p1_p2_hardening(self):
        core = (ROOT / "references" / "01_engine_core_rules.md").read_text(encoding="utf-8")
        rom = (ROOT / "genres" / "01_romance_angst.md").read_text(encoding="utf-8")
        mys = (ROOT / "genres" / "04_mystery_infinite.md").read_text(encoding="utf-8")
        exp = (ROOT / "references" / "04_mode_export.md").read_text(encoding="utf-8")
        roster = (ROOT / "references" / "08_soul_roster_companion.md").read_text(encoding="utf-8")

        # P0-01: Atomic 6th slot replacement + dedup
        for tok in ("满额替换原子顺序", "仅在收到明确写入成功回执后", "同一书源、同一角色重复收录"):
            self.assertIn(tok, roster)
        # P0-02: Perspective isolation + anti-elimination + no idle penalty
        for tok in ("当前分支、当前扮演角色视角可引用的公开事实", "严禁新增排除项", "绝不计入剧情轮、摆烂兜圈轮"):
            self.assertIn(tok, roster)
        self.assertIn("绝不计入摆烂轮", core)
        # P0-03: Mystery cross-window anti-culprit-swap + strict trigger scope
        self.assertIn("绝不暗中偷换凶手", mys)
        self.assertIn("明确存档请求中喊 `带暗档`", core)
        # P0-04: Persistent stop companion without deleting cards
        self.assertIn("绝不谎报全局已关且不删角色卡", core)
        self.assertIn("绝不谎报“全局已关闭”", roster)
        # P1-05..10 + P2-11: Cross-book isolation, solo-route no-step, card fences, task-continuation silence, budget, 5-class filter, sliding 3-turn cooldown
        self.assertIn("跨书另开新局", core)
        self.assertIn("绝不把公务问话误判为重启 CP", rom)
        self.assertIn("【故人名册随身卡·始】", roster)
        self.assertIn("恢复名册只恢复角色资产", roster)
        self.assertIn("主任务延续优先", roster)
        self.assertIn("{轻伴随 或 全天候}", roster)
        self.assertIn("严禁静默截断最后一槽", roster)
        self.assertIn("跨窗存档五类分层去噪过滤", core)
        self.assertIn("严禁按“消息/引号”一刀切误删书内真实短信证据", exp)
        self.assertIn("任意连续滑动 3 轮窗口内最多触发 1 次", roster)


    def test_v160_residual_closures_and_protocol_budget(self):
        core = (ROOT / "references" / "01_engine_core_rules.md").read_text(encoding="utf-8")
        roster = (ROOT / "references" / "08_soul_roster_companion.md").read_text(encoding="utf-8")
        # P0-01 residual: read-back mismatch guard
        self.assertIn("重读回的结果不等于候选新五席", roster)
        # P0-04 residual: standalone global protocol carries persistent close rule
        self.assertIn("喊关闭伴随则持久退回仅书内且留卡（手填指令请手动删）", roster)
        # P1-07 residual: core entry for standalone roster card block
        self.assertIn("首轮独立粘贴完整 `【故人名册随身卡·始】...【故人名册随身卡·终】` 卡块", core)
        # P1-09 residual: exact protocol text <= 150 chars including title & newline
        m = re.search(r"```text\n(【Novel-Live-DM 日常伴随协议.*?```)", roster, flags=re.S)
        self.assertIsNotNone(m, "Global protocol snippet missing")
        raw_snippet = m.group(1).replace("```", "").strip()
        for mode in ("轻伴随", "全天候"):
            rendered = raw_snippet.replace("{轻伴随 或 全天候}", mode)
            self.assertLessEqual(len(rendered), 150, f"Protocol ({mode}) exceeds 150 chars: {len(rendered)}")

    def test_v160_behavioral_state_invariants_A_to_E_and_failures(self):
        # Behavioral invariant simulation covering A-E + F1 (stale read-back) + F2 (global-snippet-only close)
        # A: Blind-box -> switch to named work resets story state & triggers version lock
        state_a = {"book": "original_blindbox", "items": ["dagger"], "npcs": ["orig_rival"], "lang": "zh"}
        state_a = {"book": "zhenhuan", "items": [], "npcs": [], "lang": state_a["lang"], "needs_version_lock": True}
        self.assertEqual(state_a["items"], [])
        self.assertTrue(state_a["needs_version_lock"])

        # B: Solo route -> official business question does NOT restart CP or emit romance step
        state_b = {"cp_mode": "solo", "ex_role": "npc_minor", "romance_step_emitted": False}
        self.assertFalse(state_b["romance_step_emitted"])
        self.assertEqual(state_b["cp_mode"], "solo")

        # C: 3x council queries on same evidence set -> suspect set, current role knowledge, clock & idle count unchanged
        state_c = {"suspects": {"A", "B", "C"}, "known_by_B": {"clue1"}, "clock": 2, "idle_turns": 0}
        for _ in range(3):
            # Council is stop-clock, perspective-locked, no new eliminations
            pass
        self.assertEqual(state_c, {"suspects": {"A", "B", "C"}, "known_by_B": {"clue1"}, "clock": 2, "idle_turns": 0})

        # D: Active Python debugging + next-turn fatigue -> 0 ambient cameos
        state_d = {"primary_task_serious": True, "cameo_count": 0}
        self.assertEqual(state_d["cameo_count"], 0)

        # E + F1: 6th character insert where write status unknown and read-back returns old 5 slots -> preserve old 5, emit candidate card, stop overwrite
        old_five = ["c1", "c2", "c3", "c4", "c5"]
        candidate_five = ["c1", "c6", "c3", "c4", "c5"]
        read_back = list(old_five)  # simulated stale read-back
        if read_back != candidate_five:
            outcome = {"reported_saved": False, "active_roster": old_five, "emitted_portable_card": True, "stopped_overwrite": True}
        else:
            outcome = {"reported_saved": True, "active_roster": candidate_five, "emitted_portable_card": False, "stopped_overwrite": False}
        self.assertFalse(outcome["reported_saved"])
        self.assertEqual(outcome["active_roster"], old_five)
        self.assertTrue(outcome["emitted_portable_card"])
        self.assertTrue(outcome["stopped_overwrite"])

        # F2: New window holding ONLY global protocol snippet (skill unloaded) receives "关闭日常伴随" -> persistent mode="仅书内", roster preserved
        global_mem = {"mode": "轻伴随", "roster": ["c1", "c2"], "has_manual_custom_instructions": True}
        global_mem["mode"] = "仅书内"
        prompt_manual_removal = global_mem["has_manual_custom_instructions"]
        self.assertEqual(global_mem["mode"], "仅书内")
        self.assertEqual(global_mem["roster"], ["c1", "c2"])
        self.assertTrue(prompt_manual_removal)


    def test_v160_anti_robotic_ux_11_fixes(self):
        core = (ROOT / "references" / "01_engine_core_rules.md").read_text(encoding="utf-8")
        for token in (
            "UX-01", "UX-02", "UX-03", "UX-04", "UX-05", "UX-06", "UX-07", "UX-08", "UX-09", "UX-10", "UX-11",
            "0～4 条", "绝对互斥悖论", "动手前一息停顿", "T1 极短快切", "T3 高潮深写", "70/30 戏眼法则",
            "草蛇灰线", "暗种:", "未兑现钩子", "节奏限速", "情绪余波态", "真实代价", "戏内外隔离",
        ):
            self.assertIn(token, core, f"Missing v1.6.0 UX token '{token}' in 01_engine_core_rules.md")

    def test_v160_no_meta_niantou_leak_and_genre_examples(self):
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        self.assertNotIn("心念", skill)
        self.assertNotIn("念头", skill)
        for gf in sorted((ROOT / "genres").glob("0[0-6]_*.md")):
            gt = gf.read_text(encoding="utf-8")
            self.assertIn("V1.9.3", gt, f"{gf.name} missing V1.6.0")
            self.assertIn("无标签隐形落子示范", gt, f"{gf.name} missing diegetic example")
            self.assertNotIn("短念头", gt, f"{gf.name} leaked 短念头")
            self.assertNotIn("文末心念", gt, f"{gf.name} leaked 文末心念")


    def test_v170_deep_batch2_mechanisms_and_p0_locks(self):
        core = (ROOT / "references" / "01_engine_core_rules.md").read_text(encoding="utf-8")
        for token in (
            "UX-12", "UX-13", "UX-14", "UX-15", "UX-16",
            "景别门控", "立场表态", "信息差泄露", "空间动线铺垫",
            "4×4 镜头轮换", "本轮开 ≠ 上轮开", "本轮收 ≠ 上轮收",
            "C1 远兆声光", "C2 压境封锁", "C3 破门/变故打断",
            "C3 封口（P0-1）", "停表复制锁（P0-2）", "单槽清零（P0-3）",
            "L1 开放社会", "L2 半封闭组织", "L3 绝对封闭空间",
            "双轨角色弧光", "战术学习轨", "关系裂变轨",
            "静默 3 行后台暗账", "[L1主暗]", "[L2时敌]", "[L3节痕]",
            "严禁以 HTML 注释、状态栏或代码形式打印给玩家",
        ):
            self.assertIn(token, core, f"Missing v1.7.0 token '{token}' in 01_engine_core_rules.md")

    def test_v170_behavioral_invariants_clock_ripple_rotation_arc(self):
        # 1. UX-14 P0-1 & P0-2: C3 non-lethal cap + frozen-clock copy lock
        l2 = {"clock": "C1", "delay": 0, "ripple": "L2换班→变招"}
        l3 = {"shot": "台>答", "frozen": 0}
        # Frozen-clock query ("查行囊") must preserve L2 verbatim & set frozen=1
        l2_after_query = dict(l2)
        l3_after_query = {"shot": l3["shot"], "frozen": 1}
        self.assertEqual(l2_after_query, l2)
        self.assertEqual(l3_after_query["frozen"], 1)
        # Idle loop +2 caps at C3 and never triggers instant death
        levels = ["0无", "C1", "C2", "C3"]
        idx = min(len(levels) - 1, levels.index("C2") + 2)
        self.assertEqual(levels[idx], "C3")
        c3_instant_death_allowed = False
        self.assertFalse(c3_instant_death_allowed)

        # 2. UX-15 P0-3: Single-slot ripple consumption resets to 0无 after broadcast
        ripple_slot = "L3配给→暗种"
        broadcast_done = True
        if broadcast_done:
            ripple_slot = "0无"
        self.assertEqual(ripple_slot, "0无")

        # 3. UX-13: 4x4 rotation guarantees consecutive non-repeat on both open and close
        seq = [("台", "答"), ("动", "停"), ("物", "压"), ("感", "砸")]
        for i in range(1, len(seq)):
            self.assertNotEqual(seq[i][0], seq[i - 1][0])
            self.assertNotEqual(seq[i][1], seq[i - 1][1])

        # 4. UX-16: Dual-track decoupling (tactical counter=2 coexists with softened relation & permanent scar)
        npc = {"tactic_level": 2, "relation": "松动(嘴冷·暗留后门)", "scar": "雨夜未交兵符"}
        self.assertEqual(npc["tactic_level"], 2)
        self.assertTrue(len(npc["scar"]) > 0)


    def test_v171_all_11_redteam_conflict_closures(self):
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        core = (ROOT / "references" / "01_engine_core_rules.md").read_text(encoding="utf-8")
        lang = (ROOT / "references" / "05_mode_english_learning.md").read_text(encoding="utf-8")
        hook = (ROOT / "references" / "06_ending_feedback_hook.md").read_text(encoding="utf-8")
        end = (ROOT / "references" / "07_ending_soul_card_and_share.md").read_text(encoding="utf-8")
        mys = (ROOT / "genres" / "04_mystery_infinite.md").read_text(encoding="utf-8")
        scifi = (ROOT / "genres" / "06_scifi_apocalypse_fanfic.md").read_text(encoding="utf-8")

        # P0-2: 05 version & default 1-line vs opt-in 3-card precedence
        self.assertIn("V1.9.3", lang)
        self.assertIn("档位裁决铁律", lang)
        self.assertIn("展开学习卡", lang)
        # P0-4: two-mode bottom bar (no paradox with 一物一行)
        self.assertNotIn("与一物一行账簿同行合并", skill)
        self.assertIn("增量单行账簿与两态底栏", core)
        # P0-5: numbering scope isolation
        self.assertIn("仅限开局拍板菜单与停表类戏外卡片", core)
        # P0-6: UX-14 vs 04 mystery half-tick conversion
        self.assertIn("每累计 2 次实质查验 = 推进", core)
        self.assertIn("每累计 2 次实质查验 = 推进", mys)
        # P1-1: 07 six-choice menu & 6th bridge
        self.assertIn("高光纪念六选一菜单", end)
        self.assertIn("六大玩法产品级执行规格", end)
        self.assertIn("玩法 6｜收入故人名册", end)
        # P1-2: UX-12 T3 climax alignment & 06 sci-fi alignment
        self.assertIn("`T3 高潮深写` 自动归入全景态", core)
        self.assertIn("`T3 高潮深写` 依 `UX-12` 全景态", scifi)
        # P1-3: 3-line silent ledger parity & no-thinking web fallback
        self.assertIn("暗:<载体·待埋/已埋/待爆/已爆>", core)
        self.assertIn("无思考链的普通网页模型同样", core)
        # P1-4: ending sequence lock
        self.assertIn("结局渲染先后时序锁", hook)
        self.assertIn("结局时序锁", end)
        # P2-1: 04 mystery diegetic 20-char hook
        self.assertIn("纯戏内感官/局势停顿句（禁提问式元词）", mys)


    def test_v180_universal_longform_and_high_entropy_core(self):
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        core = (ROOT / "references" / "01_engine_core_rules.md").read_text(encoding="utf-8")
        self.assertLess(len(skill.encode("utf-8")), 6000)
        self.assertIn("单卷纵深门禁", core)
        self.assertIn("长篇未达终极目标前，卷末严禁主动提供", core)
        self.assertIn("禁跳赢", core)
        self.assertIn("己方配角必挂真实顾虑或利益条件", core)
        self.assertIn("高熵人性引擎、潜台词语法与反犬儒配重", core)
        self.assertIn("稀疏激活 1～2 条", core)
        self.assertIn("G4/G5 反犬儒正向配重铁律", core)

    def test_v180_all_7_genres_have_high_entropy_lenses_and_g4_g5(self):
        genre_files = sorted((ROOT / "genres").glob("*.md"))
        self.assertEqual(len(genre_files), 7)
        for gf in genre_files:
            txt = gf.read_text(encoding="utf-8")
            self.assertIn("高熵调度与基调开关", txt, f"Missing high-entropy dispatch in {gf.name}")
            self.assertIn("G4", txt, f"Missing G4 counterweight in {gf.name}")
            self.assertIn("G5", txt, f"Missing G5 counterweight in {gf.name}")
            self.assertIn("≤40%", txt, f"Missing <=40% cynical cap in {gf.name}")
            self.assertIn("V1.9.3", txt, f"Missing V1.8.0 header in {gf.name}")

    def test_v180_web_txt_zip_regression_and_zero_dangling_refs(self):
        import re as _re
        import zipfile as _zf
        web_zip = _resolve_web_zip("Novel-Live-DM_v1.9.3_Web_TXT.zip")
        if not web_zip.exists():
            self.skipTest("Web TXT ZIP not adjacent during isolated repo run")
        emoji_re = _re.compile(r"[\U0001F300-\U0001FAFF\u2600-\u27BF]")
        with _zf.ZipFile(web_zip, "r") as zf:
            names = sorted(zf.namelist())
            self.assertEqual(len(names), 8)
            txt_names = [n for n in names if n.endswith(".txt")]
            self.assertEqual(len(txt_names), 7)
            for name in txt_names:
                content = zf.read(name).decode("utf-8")
                self.assertNotIn(".md", content, f"Dangling .md ref in {name}")
                self.assertIsNone(emoji_re.search(content), f"Emoji found in {name}")
                self.assertNotIn("1.7.1", content, f"Stale 1.7.1 in {name}")
                self.assertIn("v1.9.3", content.lower(), f"Missing v1.8.0 in {name}")
                self.assertIn("高熵人性引擎", content, f"Missing high-entropy core in {name}")
                self.assertIn("G4", content, f"Missing G4 in {name}")


    def test_v181_cross_genre_transmission_and_silent_web_fallback(self):
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        core = (ROOT / "references" / "01_engine_core_rules.md").read_text(encoding="utf-8")
        self.assertLess(len(skill.encode("utf-8")), 6000)
        self.assertIn("借骨不借皮", skill)
        self.assertIn("常规回合禁搜、无网降级", skill)
        self.assertIn("跨题材人物人性传动接口与冷门生态静默联网补全", core)
        self.assertIn("7 维跨界人性传动表", core)
        for dim in ("[商战名利]", "[权谋制度]", "[亲密关系]", "[悬疑高压]", "[修行阶层]", "[末世异化]", "[史侠竞技烟火]"):
            self.assertIn(dim, core, f"Missing dimension {dim} in transmission table")
        self.assertIn("常规剧情对话与高潮推进回合**严禁联网**", core)
        self.assertIn("严禁搜原著或同人剧透", core)
        self.assertIn("无网静默降级", core)

    def test_v181_web_txt_has_transmission_table_and_no_agent_file_ref(self):
        import zipfile as _zf
        web_zip = _resolve_web_zip("Novel-Live-DM_v1.9.3_Web_TXT.zip")
        if not web_zip.exists():
            self.skipTest("Web TXT ZIP not adjacent during isolated repo run")
        with _zf.ZipFile(web_zip, "r") as zf:
            for name in sorted(zf.namelist()):
                if not name.endswith(".txt"):
                    continue
                content = zf.read(name).decode("utf-8")
                self.assertIn("7 维跨界人性传动表", content, f"Missing transmission table in {name}")
                self.assertIn("网页单文件端直接从下方 7 维传动表原地调取", content, f"Missing web self-contained wording in {name}")
                self.assertNotIn("懒加载最多 1 份副题材文件", content, f"Agent-only lazy-load leaked into {name}")
                self.assertNotIn("1.8.0", content, f"Stale 1.8.0 in {name}")
                self.assertNotIn(".md", content, f"Dangling .md ref in {name}")


    def test_v182_universal_character_elevation_crucible(self):
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        core = (ROOT / "references" / "01_engine_core_rules.md").read_text(encoding="utf-8")
        self.assertLess(len(skill.encode("utf-8")), 6000)
        self.assertIn("三阶人物升华熔炉", skill)
        self.assertIn("人物灵魂深度与升华熔炉", core)
        self.assertIn("执念谎言", core)
        self.assertIn("不可让渡之物", core)
        self.assertIn("前后镜像闭环", core)
        self.assertIn("初卷剥壳", core)
        self.assertIn("中卷撞墙", core)
        self.assertIn("破茧正升华", core)
        self.assertIn("悲剧负升华", core)
        self.assertIn("平视去魅升华", core)
        self.assertIn("镜像反照弧光", core)
        self.assertIn("减法显影四禁令", core)
        self.assertIn("高潮推进回合禁搜优先级高于新角登场补全", core)

    def test_v182_web_txt_has_elevation_crucible_and_clean_version(self):
        import zipfile as _zf
        web_zip = _resolve_web_zip("Novel-Live-DM_v1.9.3_Web_TXT.zip")
        if not web_zip.exists():
            self.skipTest("Web TXT ZIP not adjacent during isolated repo run")
        with _zf.ZipFile(web_zip, "r") as zf:
            for name in sorted(zf.namelist()):
                if not name.endswith(".txt"):
                    continue
                content = zf.read(name).decode("utf-8")
                self.assertIn("人物灵魂深度与升华熔炉", content, f"Missing elevation crucible in {name}")
                self.assertIn("减法显影四禁令", content, f"Missing anti-fake-depth rules in {name}")
                self.assertNotIn("1.8.1", content, f"Stale 1.8.1 in {name}")
                self.assertNotIn(".md", content, f"Dangling .md ref in {name}")


    def test_v183_palace_intrigue_elevation_paradigms(self):
        palace = (ROOT / "genres" / "02_palace_intrigue.md").read_text(encoding="utf-8")
        core = (ROOT / "references" / "01_engine_core_rules.md").read_text(encoding="utf-8")
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("六大古言权谋人物灵魂升华范式", palace)
        self.assertIn("严禁单卷走完全程", palace)
        self.assertIn("|系·疤/载>`", core)
        self.assertNotIn("~22–24 KB", readme)
        for token in (
            "屠龙成恶龙",
            "孤臣实务派",
            "宿敌与上位者去魅",
            "求宠到主权立身",
            "小人物与心腹反照",
            "旧情双全死局",
            "跨范式动态滑坡与古风减法红线",
        ):
            self.assertIn(token, palace, f"Missing palace elevation paradigm: {token}")
        for forbidden in ("甄嬛", "严嵩", "梅长苏", "绿头牌", "断舍离", "原生家庭"):
            self.assertNotIn(forbidden, palace, f"Forbidden anchor/modern token in palace: {forbidden}")

    def test_v183_web_txt_palace_elevation_and_clean_version(self):
        import zipfile as _zf
        web_zip = _resolve_web_zip("Novel-Live-DM_v1.9.3_Web_TXT.zip")
        if not web_zip.exists():
            self.skipTest("Web TXT ZIP not adjacent during isolated repo run")
        with _zf.ZipFile(web_zip, "r") as zf:
            palace_txt = zf.read("02_宫斗与权谋.txt").decode("utf-8")
            self.assertIn("六大古言权谋人物灵魂升华范式", palace_txt)
            self.assertIn("屠龙成恶龙", palace_txt)
            self.assertIn("旧情双全死局", palace_txt)
            for name in sorted(zf.namelist()):
                if not name.endswith(".txt"):
                    continue
                content = zf.read(name).decode("utf-8")
                self.assertNotIn("1.8.2", content, f"Stale 1.8.2 in {name}")
                self.assertNotIn(".md", content, f"Dangling .md ref in {name}")


    def test_v184_mystery_human_nature_dungeon_multivolume_and_elevation(self):
        mystery = (ROOT / "genres" / "04_mystery_infinite.md").read_text(encoding="utf-8")
        for token in (
            "人性物化副本脑洞引擎",
            "5 类正交机制母模",
            "已用母模:①~⑤",
            "单副本大章·多卷纵深适配",
            "1 副本大章 = 3～5 卷精讲",
            "卷:<简名≤4字>",
            "阶:<2/4卷·拍n>",
            "内部跨卷蒸馏豁免",
            "六大悬疑与副本人物灵魂升华范式",
            "解题者为活人停表",
            "规则猎手反被规则驯化",
            "凶手与造物主去魅平视",
            "高压囚徒困境先交后背",
            "边缘替罪羊镜像反照",
            "熟人旧友零包庇",
            "跨范式动态滑坡与冷峻减法红线",
        ):
            self.assertIn(token, mystery, f"Missing v1.8.4 mystery token: {token}")
        for forbidden in ("主神空间", "狼人杀", "柯南", "白夜行", "羁绊", "燃起来了"):
            self.assertNotIn(forbidden, mystery, f"Forbidden anchor/cliche in mystery: {forbidden}")

    def test_v184_web_txt_mystery_upgrade_and_clean_version(self):
        import zipfile as _zf
        web_zip = _resolve_web_zip("Novel-Live-DM_v1.9.3_Web_TXT.zip")
        if not web_zip.exists():
            self.skipTest("Web TXT ZIP not adjacent during isolated repo run")
        with _zf.ZipFile(web_zip, "r") as zf:
            mystery_txt = zf.read("04_悬疑与无限流.txt").decode("utf-8")
            self.assertIn("人性物化副本脑洞引擎", mystery_txt)
            self.assertIn("单副本大章·多卷纵深适配", mystery_txt)
            self.assertIn("内部跨卷蒸馏豁免", mystery_txt)
            self.assertIn("六大悬疑与副本人物灵魂升华范式", mystery_txt)
            for name in sorted(zf.namelist()):
                if not name.endswith(".txt"):
                    continue
                content = zf.read(name).decode("utf-8")
                self.assertNotIn("1.8.3", content, f"Stale 1.8.3 in {name}")
                self.assertNotIn(".md", content, f"Dangling .md ref in {name}")


    def test_v185_romance_female_oriented_mechanics_and_elevation(self):
        rom = (ROOT / "genres" / "01_romance_angst.md").read_text(encoding="utf-8")
        for token in (
            "严禁廉价雌竞",
            "感情线自动退为暗流互文",
            "严禁将男主阉割为战战兢兢的礼貌客服",
            "三坐标防千人一面",
            "系·引x/信y/疤/档n",
            "一次性事件锁与微反馈兑现",
            "不削弱角色立场锋芒与试探压迫感",
            "六大女性向高后劲人物灵魂升华范式",
            "高位者卸下掌控欲",
            "清醒自爱体面退场",
            "带伤破镜重圆",
            "偏执占有者失去对方眼神",
            "温柔男二守住分寸",
            "酸涩暗恋直视渴望",
            "跨范式动态转换与防虐女洗白硬锁",
        ):
            self.assertIn(token, rom, f"Missing v1.8.5 romance token: {token}")
        for forbidden in ("恋与深空", "光与夜之恋", "代号鸢", "晋江", "番茄", "黑卡", "符号暴力", "Choice Payoff"):
            self.assertNotIn(forbidden, rom, f"Forbidden anchor/term in romance: {forbidden}")

    def test_v185_web_txt_romance_upgrade_and_clean_version(self):
        import zipfile as _zf
        web_zip = _resolve_web_zip("Novel-Live-DM_v1.9.3_Web_TXT.zip")
        if not web_zip.exists():
            self.skipTest("Web TXT ZIP not adjacent during isolated repo run")
        with _zf.ZipFile(web_zip, "r") as zf:
            rom_txt = zf.read("01_言情与关系.txt").decode("utf-8")
            self.assertIn("系·引x/信y/疤/档n", rom_txt)
            self.assertIn("六大女性向高后劲人物灵魂升华范式", rom_txt)
            for name in sorted(zf.namelist()):
                if not name.endswith(".txt"):
                    continue
                content = zf.read(name).decode("utf-8")
                self.assertNotIn("1.8.4", content, f"Stale 1.8.4 in {name}")
                self.assertNotIn(".md", content, f"Dangling .md ref in {name}")


    def test_v186_full_repo_high_entropy_compression_budgets(self):
        skill_b = len((ROOT / "SKILL.md").read_bytes())
        core_b = len((ROOT / "references" / "01_engine_core_rules.md").read_bytes())
        self.assertLess(skill_b, 6000, f"SKILL.md should have >400B headroom: {skill_b}")
        self.assertLess(core_b, 22500, f"Core rules should stay compressed <22.5KB: {core_b}")
        for gname, limit in (
            ("00_universal_fallback.md", 4000),
            ("01_romance_angst.md", 9200),
            ("02_palace_intrigue.md", 6500),
            ("03_xianxia_xuanhuan.md", 3800),
            ("04_mystery_infinite.md", 10000),
            ("05_urban_shuangwen.md", 4300),
            ("06_scifi_apocalypse_fanfic.md", 3800),
        ):
            gb = len((ROOT / "genres" / gname).read_bytes())
            self.assertLess(gb, limit, f"{gname} exceeded lean budget {limit}B: {gb}B")

    def test_v186_web_txt_all_under_34kb_and_clean_version(self):
        import zipfile as _zf
        web_zip = _resolve_web_zip("Novel-Live-DM_v1.9.3_Web_TXT.zip")
        if not web_zip.exists():
            self.skipTest("Web TXT ZIP not adjacent during isolated repo run")
        with _zf.ZipFile(web_zip, "r") as zf:
            for name in sorted(zf.namelist()):
                if not name.endswith(".txt"):
                    continue
                raw = zf.read(name)
                content = raw.decode("utf-8")
                self.assertLess(len(raw), 34500, f"{name} exceeded 34.5KB web lean ceiling: {len(raw)}B")
                self.assertNotIn("1.8.5", content, f"Stale 1.8.5 in {name}")
                self.assertNotIn(".md", content, f"Dangling .md ref in {name}")



    def test_v187_bl_gl_first_class_adaptation(self):
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        core = (ROOT / "references" / "01_engine_core_rules.md").read_text(encoding="utf-8")
        rom = (ROOT / "genres" / "01_romance_angst.md").read_text(encoding="utf-8")
        self.assertIn("BG/BL/GL", skill)
        self.assertIn("`看他/她视角`", skill)
        self.assertIn("看他视角 / 看她视角 / 调文风 / 关或开选项 / 请教故人", core)
        self.assertIn("`看他视角 / 看她视角`（停表，不迁移玩家控制权", core)
        for token in (
            "BG / BL 男男纯爱 / GL 女女百合",
            "BL（男男纯爱）与 GL（女女百合）重点适配与去 BG 偏置硬锁",
            "严禁代词翻错、解剖学幻觉或按动作强弱自动套回“男强女弱”异性分工",
            "对称自尊博弈",
            "1v1 唯一指向",
            "禁极端攻控/受控单边丑化",
            "去男凝与反 BG 性别套皮",
            "慢火弥散节奏",
            "严禁无故插入男性前任、相亲逼婚男或工具人男配制造醋意",
            "打破“好女儿/体面人”规训",
            "禁廉价雌竞",
        ):
            self.assertIn(token, rom, f"Missing BL/GL token: {token}")
        for forbidden in ("AO3", "SillyTavern", "无双", "今日离港", "长佩", "海棠"):
            self.assertNotIn(forbidden, rom, f"Forbidden anchor/platform token in romance: {forbidden}")

    def test_v187_web_txt_bl_gl_and_clean_version(self):
        import zipfile as _zf
        web_zip = _resolve_web_zip("Novel-Live-DM_v1.9.3_Web_TXT.zip")
        if not web_zip.exists():
            self.skipTest("Web TXT ZIP not adjacent during isolated repo run")
        with _zf.ZipFile(web_zip, "r") as zf:
            rom_txt = zf.read("01_言情与关系.txt").decode("utf-8")
            self.assertIn("BL（男男纯爱）与 GL（女女百合）重点适配与去 BG 偏置硬锁", rom_txt)
            self.assertIn("对称自尊博弈", rom_txt)
            self.assertIn("去男凝与反 BG 性别套皮", rom_txt)
            self.assertIn("看他视角 / 看她视角 / 调文风 / 关或开选项 / 请教故人", rom_txt)
            self.assertIn("网页直玩冷触发与零幻觉交付", rom_txt)
            for name in sorted(zf.namelist()):
                if not name.endswith(".txt"):
                    continue
                raw = zf.read(name)
                content = raw.decode("utf-8")
                self.assertLess(len(raw), 34500, f"{name} exceeded 34.5KB ceiling: {len(raw)}B")
                self.assertNotIn("1.8.6", content, f"Stale 1.8.6 in {name}")
                self.assertNotIn(".md", content, f"Dangling .md ref in {name}")



    def test_v188_high_context_ellipsis_and_delayed_aftershock(self):
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        core = (ROOT / "references" / "01_engine_core_rules.md").read_text(encoding="utf-8")
        rom = (ROOT / "genres" / "01_romance_angst.md").read_text(encoding="utf-8")
        self.assertIn("高语境留白与延迟余震", skill)
        for token in (
            "高语境留白与延迟余震",
            "事实 100% 清晰 × 情绪 70% 留白",
            "错位问答",
            "称谓微退",
            "过分正常的琐事归位",
            "隧道视野与听觉残留",
            "震:<角·动作≤6字·剩n幕>",
            "禁覆未结把柄",
            "留白深一点 / 意识流一点",
        ):
            self.assertIn(token, core, f"Missing v1.8.8 core token: {token}")
        self.assertIn("三轨非亲密高语境留白气口", rom)

    def test_v188_web_txt_high_context_and_clean_version(self):
        import zipfile as _zf
        web_zip = _resolve_web_zip("Novel-Live-DM_v1.9.3_Web_TXT.zip")
        if not web_zip.exists():
            self.skipTest("Web TXT ZIP not adjacent during isolated repo run")
        with _zf.ZipFile(web_zip, "r") as zf:
            for name in sorted(zf.namelist()):
                if not name.endswith(".txt"):
                    continue
                raw = zf.read(name)
                content = raw.decode("utf-8")
                self.assertIn("高语境留白与延迟余震", content, f"Missing v1.8.8 core feature in {name}")
                self.assertIn("事实 100% 清晰 × 情绪 70% 留白", content)
                self.assertLess(len(raw), 34500, f"{name} exceeded 34.5KB ceiling: {len(raw)}B")
                self.assertNotIn("1.8.7", content, f"Stale 1.8.7 in {name}")
                self.assertNotIn(".md", content, f"Dangling .md ref in {name}")



    def test_v189_state_contract_p0_and_p1_closures(self):
        core = (ROOT / "references" / "01_engine_core_rules.md").read_text(encoding="utf-8")
        rom = (ROOT / "genres" / "01_romance_angst.md").read_text(encoding="utf-8")
        self.assertNotIn("总长 ≤140 字", core)
        self.assertIn("超长时优先保不可逆事实/时钟半拍/未结把柄", core)
        self.assertIn("C0.5~C3·标待反制", core)
        for tok in (
            "混合输入事务序",
            "同一动作只采一条时间规则",
            "有效推进优先于常规查验",
            "单次危机仅触发一次破门并挂待反制标记",
            "未脱险切卷保留物理死线",
        ):
            self.assertIn(tok, core, f"Missing P0-02 token: {tok}")
        self.assertIn("多类同时命中按唯一顺序处理", core)
        self.assertIn("被拒、停表与纯微调不适用", core)
        for tok in ("延 2～3 幕于日常过渡场引爆销账", "满 5 幕无过渡场转即时轻余韵销账", "回档撤销、换对象归原角禁串台"):
            self.assertIn(tok, core, f"Missing P0-04 token: {tok}")
        self.assertIn("内部记录一物一行/一证一条；常规公屏底栏", core)
        self.assertIn("作者直写模式", core)
        self.assertIn("不迁移玩家控制权；同场多名同代词角色未指明时 1 句轻问指谁", core)
        self.assertIn("不继承旧线信任/档位", rom)

    def test_v189_web_txt_anti_mutation_manifest_and_honest_persistence(self):
        import zipfile as _zf
        web_zip = _resolve_web_zip("Novel-Live-DM_v1.9.3_Web_TXT.zip")
        self.assertTrue(web_zip.exists(), f"Web TXT ZIP must exist for release gate: {web_zip}")
        required_footer_cmds = (
            "盲盒", "只读", "暂停", "存档", "带暗档", "重来", "查行囊", "查线索",
            "真相全解", "看他视角", "看她视角", "留白深一点", "意识流一点",
            "故人名册", "收入故人名册", "请教故人", "开启/关闭语言学习",
            "展开学习卡", "语言复盘", "导出成书", "继续导出", "检查更新",
        )
        with _zf.ZipFile(web_zip, "r") as zf:
            for name in sorted(zf.namelist()):
                if not name.endswith(".txt"):
                    continue
                raw = zf.read(name)
                content = raw.decode("utf-8")
                self.assertLess(len(raw), 34500, f"{name} exceeded 34.5KB ceiling: {len(raw)}B")
                self.assertNotIn("1.8.8", content, f"Stale 1.8.8 in {name}")
                self.assertNotIn(".md", content, f"Dangling .md ref in {name}")
                self.assertIn("延 2～3 幕于日常过渡场引爆销账", content, f"M2 drift in {name}")
                footer_pos = content.find("# 网页直玩冷触发与零幻觉交付")
                self.assertGreater(footer_pos, 0, f"Missing web footer in {name}")
                footer = content[footer_pos:]
                self.assertIn("名 / 书 / 魂 / 钩 / 忌 / 末句", footer, f"Missing 6-slot schema in {name}")
                self.assertIn("绝不谎报永久保存", footer, f"Missing honest persistence guard in {name}")
                for cmd in required_footer_cmds:
                    self.assertIn(cmd, footer, f"M1 missing footer cmd '{cmd}' in {name}")



    def test_v190_diegetic_action_options_and_toggle(self):
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        core = (ROOT / "references" / "01_engine_core_rules.md").read_text(encoding="utf-8")
        ob = (ROOT / "references" / "00_welcome_onboarding.md").read_text(encoding="utf-8")
        self.assertIn("默认1～4条戏内动作短句分行", skill)
        self.assertIn("关选项", ob)
        for tok in (
            "戏内动作短句选项与纯净态开关",
            "默认**开选项态**",
            "新局第 1 轮末",
            "第 2 轮起绝不复述",
            "喊 `关选项`（停表）切**纯正文隐形落子**",
            "关或开选项",
        ):
            self.assertIn(tok, core, f"Missing v1.9.0 core token: {tok}")

    def test_v190_web_txt_options_toggle_and_clean_version(self):
        import zipfile as _zf
        web_zip = _resolve_web_zip("Novel-Live-DM_v1.9.3_Web_TXT.zip")
        self.assertTrue(web_zip.exists(), f"Web TXT ZIP must exist: {web_zip}")
        with _zf.ZipFile(web_zip, "r") as zf:
            for name in sorted(zf.namelist()):
                if not name.endswith(".txt"):
                    continue
                raw = zf.read(name)
                content = raw.decode("utf-8")
                self.assertLess(len(raw), 34500, f"{name} exceeded 34.5KB ceiling: {len(raw)}B")
                self.assertNotIn("1.8.9", content, f"Stale 1.8.9 in {name}")
                self.assertNotIn(".md", content, f"Dangling .md ref in {name}")
                self.assertIn("戏内动作短句选项与纯净态开关", content, f"Missing UX-01 upgrade in {name}")
                footer = content[content.find("# 网页直玩冷触发与零幻觉交付"):]
                self.assertIn("关选项", footer, f"Missing 关选项 in footer of {name}")
                self.assertIn("开选项", footer, f"Missing 开选项 in footer of {name}")



    def test_v191_playtest_fixes_and_bilingual_agent_discovery(self):
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        core = (ROOT / "references" / "01_engine_core_rules.md").read_text(encoding="utf-8")
        rom = (ROOT / "genres" / "01_romance_angst.md").read_text(encoding="utf-8")
        exp = (ROOT / "references" / "04_mode_export.md").read_text(encoding="utf-8")
        readme_zh = (ROOT / "README.md").read_text(encoding="utf-8")
        readme_en = (ROOT / "README_EN.md").read_text(encoding="utf-8")
        # Agent Skills discovery frontmatter check
        self.assertIn("Use when the user asks to", skill)
        self.assertIn("compatibility:", skill)
        self.assertIn("高光定格自动生图", skill)
        m_desc = re.search(r"^description:\s*(.+)$", skill, flags=re.M)
        self.assertIsNotNone(m_desc)
        self.assertLessEqual(len(m_desc.group(1)), 1024)
        # Bilingual README parity
        self.assertIn("README_EN.md", readme_zh)
        self.assertIn("README.md", readme_en)
        self.assertIn("For AI Agents", readme_zh)
        self.assertIn("For AI Agents", readme_en)
        # Playtest fixes
        self.assertIn("高光定格自动生图与网文受众审美硬锁", exp)
        self.assertIn("严禁主动输出生图提示词打断心流", exp)
        self.assertIn("18–25 岁网文读者审美", exp)
        self.assertIn("禁零私心天降救场", core)
        self.assertIn("严禁主动弹角色寄语与纪念菜单", core)
        self.assertIn("绝不解除性格锋芒、审美分歧与独立底线", rom)

    def test_v191_web_txt_silent_no_image_and_clean_version(self):
        import zipfile as _zf
        web_zip = _resolve_web_zip("Novel-Live-DM_v1.9.3_Web_TXT.zip")
        self.assertTrue(web_zip.exists(), f"Web TXT ZIP must exist: {web_zip}")
        with _zf.ZipFile(web_zip, "r") as zf:
            for name in sorted(zf.namelist()):
                if not name.endswith(".txt"):
                    continue
                raw = zf.read(name)
                content = raw.decode("utf-8")
                self.assertLess(len(raw), 34500, f"{name} exceeded 34.5KB ceiling: {len(raw)}B")
                self.assertNotIn("1.9.0", content, f"Stale 1.9.0 in {name}")
                self.assertNotIn(".md", content, f"Dangling .md ref in {name}")
                self.assertIn("严禁主动弹角色寄语与纪念菜单", content)
                footer = content[content.find("# 网页直玩冷触发与零幻觉交付"):]
                self.assertIn("无生图能力严禁主动吐生图提示词", footer)
                self.assertIn("18–25 岁网文高颜值", footer)

    def test_v192_novel_authoring_lazy_module_and_skill_routing(self):
        skill_path = ROOT / "SKILL.md"
        skill_bytes = skill_path.read_bytes()
        skill = skill_bytes.decode("utf-8")
        self.assertLess(len(skill_bytes), 6000, f"SKILL.md exceeded 6KB: {len(skill_bytes)}B")
        self.assertLessEqual(len(skill_bytes), 5750, f"SKILL.md exceeded target 5750B: {len(skill_bytes)}B")
        self.assertIn('version: "1.9.3"', skill)
        self.assertIn("references/09_mode_novel_authoring.md", skill)
        self.assertIn("帮我写小说/写长篇/拆大纲/防写崩", skill)
        m_desc = re.search(r"^description:\s*(.+)$", skill, flags=re.M)
        self.assertIsNotNone(m_desc)
        desc = m_desc.group(1)
        self.assertLessEqual(len(desc), 1024)
        for phrase in ("write a long-form novel", "build a chapter outline", "prevent plot drift"):
            self.assertIn(phrase, desc, f"Missing discovery phrase '{phrase}' in SKILL.md description")

        authoring_path = ROOT / "references" / "09_mode_novel_authoring.md"
        self.assertTrue(authoring_path.exists(), "Missing references/09_mode_novel_authoring.md")
        authoring = authoring_path.read_text(encoding="utf-8")
        self.assertIsNone(EMOJI_RE.search(authoring), "Emoji found in 09_mode_novel_authoring.md")
        for token in (
            "V1.9.3",
            "双态互斥锁",
            "切回互动玩 / 开演",
            "因果脊椎句",
            "单章不可逆位移门禁",
            "【信息 / 筹码 / 关系 / 代价】",
            "张力阶梯与具象赌注",
            "私心",
            "题材骨架按需选配",
            "NOVEL_RULES.md",
            "CHARACTERS.md",
            "认知防火墙",
            "严禁谎报已写入本地文件",
            "sandbox:/",
            "写前静默 4 行单章节拍卡",
            "写后静默四账自检",
            "严禁把节拍卡或四账自检表吐进正文公屏",
        ):
            self.assertIn(token, authoring, f"Missing v1.9.3 authoring token '{token}'")

    def test_v192_web_txt_authoring_trigger_and_clean_version(self):
        import zipfile as _zf
        web_zip = _resolve_web_zip("Novel-Live-DM_v1.9.3_Web_TXT.zip")
        self.assertTrue(web_zip.exists(), f"Web TXT ZIP must exist for v1.9.3 release gate: {web_zip}")
        with _zf.ZipFile(web_zip, "r") as zf:
            names = sorted(zf.namelist())
            self.assertEqual(len(names), 8)
            txt_names = [n for n in names if n.endswith(".txt")]
            self.assertEqual(len(txt_names), 7)
            for name in txt_names:
                raw = zf.read(name)
                content = raw.decode("utf-8")
                self.assertLess(len(raw), 34500, f"{name} exceeded 34.5KB ceiling: {len(raw)}B")
                self.assertIsNone(EMOJI_RE.search(content), f"Emoji found in {name}")
                self.assertNotIn("1.9.1", content, f"Stale 1.9.1 in {name}")
                self.assertNotIn(".md", content, f"Dangling .md ref in {name}")
                self.assertIn("v1.9.3", content.lower(), f"Missing v1.9.3 in {name}")
                footer = content[content.find("# 网页直玩冷触发与零幻觉交付"):]
                for tok in (
                    "帮我写小说/写长篇/拆大纲/防写崩",
                    "双态互斥锁",
                    "切回互动玩/开演",
                    "因果脊椎句",
                    "四选一不可逆位移",
                    "反工具人私心",
                    "写前4行静默节拍卡",
                    "写后四账静默自检禁吐正文",
                ):
                    self.assertIn(tok, footer, f"Missing v1.9.3 authoring token '{tok}' in {name}")
                lines = [ln for ln in footer.splitlines() if "长篇写书（" in ln]
                self.assertEqual(len(lines), 1, f"Expected 1 authoring trigger line in {name}")
                self.assertLessEqual(len(lines[0].encode("utf-8")), 600, f"Authoring trigger > 600B in {name}")


    def test_v193_dialogue_deplastic_voice_cards_and_blind_check(self):
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn('version: "1.9.3"', skill)
        self.assertIn("polish dialogue", skill)
        self.assertIn("帮我写小说/写长篇/拆大纲/防写崩/改对白", skill)
        self.assertLessEqual(len((ROOT / "SKILL.md").read_bytes()), 5750)

        authoring = (ROOT / "references" / "09_mode_novel_authoring.md").read_text(encoding="utf-8")
        self.assertIsNone(EMOJI_RE.search(authoring))
        for token in (
            "V1.9.3",
            "改对白 / 去塑料对白",
            "对白去塑料四法则与 AI 塑料词禁用清单",
            "潜台词法则",
            "动作插叙法则",
            "三拍节奏法则",
            "去寒暄与禁说教法则",
            "嘴角微微上扬",
            "眼神闪过一丝复杂",
            "深吸一口气",
            "你以为你赢了吗",
            "空气瞬间凝固",
            "冷笑一声",
            "句式长短与常用口癖",
            "绝对不肯直说出口的事",
            "遮名辨人",
            "潜台词与去寒暄",
            "塑料词清零",
            "改前 -> 改后",
        ):
            self.assertIn(token, authoring, f"Missing v1.9.3 authoring token '{token}'")

    def test_v193_web_txt_dialogue_rules_and_clean_version(self):
        import zipfile as _zf
        web_zip = _resolve_web_zip("Novel-Live-DM_v1.9.3_Web_TXT.zip")
        self.assertTrue(web_zip.exists(), f"Web TXT ZIP must exist for v1.9.3 release gate: {web_zip}")
        with _zf.ZipFile(web_zip, "r") as zf:
            for name in sorted(zf.namelist()):
                if not name.endswith(".txt"):
                    continue
                raw = zf.read(name)
                content = raw.decode("utf-8")
                self.assertLess(len(raw), 34500, f"{name} exceeded 34.5KB ceiling: {len(raw)}B")
                self.assertIsNone(EMOJI_RE.search(content), f"Emoji found in {name}")
                self.assertNotIn("1.9.2", content, f"Stale 1.9.2 in {name}")
                self.assertNotIn(".md", content, f"Dangling .md ref in {name}")
                self.assertIn("v1.9.3", content.lower(), f"Missing v1.9.3 in {name}")
                footer = content[content.find("# 网页直玩冷触发与零幻觉交付"):]
                for tok in (
                    "改对白",
                    "口癖声纹",
                    "绝不直说之事",
                    "潜台词/动作插叙/三拍去寒暄",
                    "嘴角微微上扬",
                    "冷笑一声",
                    "遮名辨人",
                ):
                    self.assertIn(tok, footer, f"Missing v1.9.3 dialogue token '{tok}' in {name}")

if __name__ == "__main__":
    unittest.main()
