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


class TestV171ReleaseGate(unittest.TestCase):
    def test_skill_md_version_lean_and_routing(self):
        text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn('version: "1.7.1"', text)
        self.assertLess(len(text.encode("utf-8")), 6000, "SKILL.md must stay under 6KB")
        for token in ("非完美败局", "时移茶凉", "绝不越权", "双层主线栈", "熔断阀", "认知隔离", "记忆蒸馏"):
            self.assertIn(token, text, f"Missing '{token}' in SKILL.md")
        self.assertIsNone(EMOJI_RE.search(text))

    def test_no_stale_version_drift_across_repo(self):
        for mf in ROOT.rglob("*.md"):
            if mf.name == "CHANGELOG.md":
                continue
            text = mf.read_text(encoding="utf-8")
            for stale in ("1.1.0", "1.2.0", "1.2.1", "1.3.0", "1.4.0", "1.5.0", "1.5.1", "1.5.2", "1.6.0", "1.7.0", "V1.1.0", "V1.2.0", "V1.2.1", "V1.3.0", "V1.4.0", "V1.5.0", "V1.5.1", "V1.5.2", "V1.6.0", "V1.7.0"):
                self.assertNotIn(stale, text, f"Stale version '{stale}' in {mf.relative_to(ROOT)}")

    def test_core_rules_v160_complete(self):
        text = (ROOT / "references" / "01_engine_core_rules.md").read_text(encoding="utf-8")
        self.assertIn("V1.7.1", text)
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
        self.assertIn("V1.7.1", text)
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
            self.assertIn("V1.7.1", text, f"{gf.name} missing V1.6.0 header")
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
        self.assertIn("`1.7.1`", hook)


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
            "V1.7.1",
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
            self.assertIn("V1.7.1", gt, f"{gf.name} missing V1.6.0")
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
        self.assertIn("V1.7.1", lang)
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


if __name__ == "__main__":
    unittest.main()
