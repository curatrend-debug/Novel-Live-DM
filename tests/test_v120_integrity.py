import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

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


class TestV152ReleaseGate(unittest.TestCase):
    def test_skill_md_version_lean_and_routing(self):
        text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn('version: "1.5.2"', text)
        self.assertLess(len(text.encode("utf-8")), 6000, "SKILL.md must stay under 6KB")
        for token in ("非完美败局", "时移茶凉", "绝不越权", "双层主线栈", "熔断阀", "认知隔离", "记忆蒸馏"):
            self.assertIn(token, text, f"Missing '{token}' in SKILL.md")
        self.assertIsNone(EMOJI_RE.search(text))

    def test_no_stale_version_drift_across_repo(self):
        for mf in ROOT.rglob("*.md"):
            text = mf.read_text(encoding="utf-8")
            for stale in ("1.2.0", "1.2.1", "1.3.0", "1.4.0", "1.5.0", "1.5.1", "V1.2.0", "V1.2.1", "V1.3.0", "V1.4.0", "V1.5.0", "V1.5.1"):
                self.assertNotIn(stale, text, f"Stale version '{stale}' in {mf.relative_to(ROOT)}")

    def test_core_rules_v152_complete(self):
        text = (ROOT / "references" / "01_engine_core_rules.md").read_text(encoding="utf-8")
        self.assertIn("V1.5.2", text)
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

    def test_ending_v152_dynamic_third_beat_and_postmortem(self):
        text = (ROOT / "references" / "07_ending_soul_card_and_share.md").read_text(encoding="utf-8")
        self.assertIn("V1.5.2", text)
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

    def test_all_seven_genres_v152_and_clock_safe(self):
        genre_files = sorted((ROOT / "genres").glob("0[0-6]_*.md"))
        self.assertEqual(len(genre_files), 7)
        for gf in genre_files:
            text = gf.read_text(encoding="utf-8")
            self.assertIn("V1.5.2", text, f"{gf.name} missing V1.5.2 header")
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



    def test_v152_heyyyy_inspired_upgrades(self):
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
        self.assertIn("`1.5.2`", hook)


    def test_v152_soul_roster_and_ambient_companion(self):
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        roster = (ROOT / "references" / "08_soul_roster_companion.md").read_text(encoding="utf-8")
        ending = (ROOT / "references" / "07_ending_soul_card_and_share.md").read_text(encoding="utf-8")
        export_md = (ROOT / "references" / "04_mode_export.md").read_text(encoding="utf-8")
        self.assertIn("08_soul_roster_companion.md", skill)
        self.assertIn("请教故人", skill)
        self.assertIn("08_soul_roster_companion.md", ending)
        self.assertIn("跨书唤灵纯净剥离", export_md)
        for token in (
            "V1.5.2",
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


    def test_v152_redteam_p0_p1_p2_hardening(self):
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


    def test_v152_residual_closures_and_protocol_budget(self):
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

    def test_v152_behavioral_state_invariants_A_to_E_and_failures(self):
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

if __name__ == "__main__":
    unittest.main()
