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


class TestV130ReleaseGate(unittest.TestCase):
    def test_skill_md_version_lean_and_routing(self):
        text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn('version: "1.3.0"', text)
        self.assertLess(len(text.encode("utf-8")), 6000, "SKILL.md must stay under 6KB")
        for token in ("非完美败局", "时移茶凉", "绝不越权", "双层主线栈", "熔断阀", "认知隔离", "记忆蒸馏"):
            self.assertIn(token, text, f"Missing '{token}' in SKILL.md")
        self.assertIsNone(EMOJI_RE.search(text))

    def test_no_stale_version_drift_across_repo(self):
        for mf in ROOT.rglob("*.md"):
            text = mf.read_text(encoding="utf-8")
            for stale in ("1.2.0", "1.2.1", "V1.2.0", "V1.2.1"):
                self.assertNotIn(stale, text, f"Stale version '{stale}' in {mf.relative_to(ROOT)}")

    def test_core_rules_v130_complete(self):
        text = (ROOT / "references" / "01_engine_core_rules.md").read_text(encoding="utf-8")
        self.assertIn("V1.3.0", text)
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

    def test_ending_v130_dynamic_third_beat_and_postmortem(self):
        text = (ROOT / "references" / "07_ending_soul_card_and_share.md").read_text(encoding="utf-8")
        self.assertIn("V1.3.0", text)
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

    def test_all_seven_genres_v130_and_clock_safe(self):
        genre_files = sorted((ROOT / "genres").glob("0[0-6]_*.md"))
        self.assertEqual(len(genre_files), 7)
        for gf in genre_files:
            text = gf.read_text(encoding="utf-8")
            self.assertIn("V1.3.0", text, f"{gf.name} missing V1.3.0 header")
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


if __name__ == "__main__":
    unittest.main()
