"""Regression cases for the shipped CLI, using only original fixtures."""
import re
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
import zipfile

SCRIPT = Path(__file__).resolve().parents[1] / "scripts/extract_chapter_context.py"


class ChapterCLI(unittest.TestCase):
    def setUp(self):
        self.scratch = TemporaryDirectory()
        self.addCleanup(self.scratch.cleanup)
        self.path = Path(self.scratch.name) / "书.txt"
        self.write("第一章 灯\n初见。\n第二章 河\n再见。")

    def write(self, value, enc="utf-8"):
        self.path.write_bytes(value.encode(enc))

    def run_cli(self, *args, status=0):
        run = subprocess.run([sys.executable, str(SCRIPT), str(self.path), *map(str,args)],
                             capture_output=True, text=True)
        self.assertEqual(run.returncode, status, run.stderr)
        return run.stdout if not status else run.stderr

    def test_gbk(self):
        self.write(self.path.read_text(), "gbk")
        self.assertIn("再见。", self.run_cli("--start", 2))

    def test_markdown(self):
        self.path = self.path.with_suffix(".md")
        self.write("# 第一章 灯\n初见。\n## 第二章 河\n再见。")
        pack = self.run_cli("--start", 1)
        self.assertIn("初见。", pack)
        self.assertNotIn("再见。", pack)

    def test_excerpt_number(self):
        self.write("第一百八十六章 灯\n原章。\n第一百八十七章 河\n后章。")
        pack = self.run_cli("--start", 186)
        self.assertIn("原章。", pack)
        self.assertNotIn("后章。", pack)

    def test_toc_then_body(self):
        self.write("目录\n第一章 灯\n第二章 河\n正文\n第一章 灯\n初见。\n第二章 河\n再见。")
        self.assertEqual(len(self.run_cli("--list").splitlines()), 2)
        self.assertIn("再见。", self.run_cli("--start", 2))

    def test_epub_spine(self):
        self.path = self.path.with_suffix(".epub")
        with zipfile.ZipFile(self.path, "w") as z:
            z.writestr("META-INF/container.xml", '<container><rootfile full-path="O/book.opf"/></container>')
            z.writestr("O/book.opf", '<package><manifest><item id="n" href="nav.xhtml" properties="nav" media-type="application/xhtml+xml"/><item id="a" href="z.xhtml" media-type="application/xhtml+xml"/><item id="b" href="a.xhtml" media-type="application/xhtml+xml"/></manifest><spine><itemref idref="n"/><itemref idref="a"/><itemref idref="b"/></spine></package>')
            z.writestr("O/nav.xhtml", "<p>导航文字</p>")
            z.writestr("O/z.xhtml", "<head><title>元数据</title></head><h1>第一章 灯</h1><p>初<b>见</b>。</p>")
            z.writestr("O/a.xhtml", "<h1>第二章 河</h1><p>再见。</p>")
        pack = self.run_cli("--by", "index", "--start", 1)
        self.assertIn("初见。", pack)
        self.assertFalse(any(word in pack for word in ("导航文字", "再见。", "元数据")))

    def test_budget_and_lossless_pagination(self):
        raw = "水雨灯桥" * 5300 + "终"
        self.write("第一章 雨\n" + raw)
        recovered = ""
        for page in range(1, 4):
            pack = self.run_cli("--start", 1, "--page", page)
            self.assertLessEqual(len(pack), 8000)
            hit = re.search(r"正文起点 (\d+)\n", pack)
            self.assertEqual(int(hit[1]), len(recovered) + 1)
            recovered += pack[hit.end():].removesuffix("\n")
        self.assertEqual(raw, recovered)
        self.assertIn("片号", self.run_cli("--start", 1, "--page", 4, status=2))

    def test_epub_unlabelled_spine_boundary(self):
        self.path = self.path.with_suffix(".epub")
        with zipfile.ZipFile(self.path, "w") as z:
            z.writestr("META-INF/container.xml", '<container><rootfile full-path="book.opf"/></container>')
            z.writestr("book.opf", '<package><manifest><item id="a" href="c.xhtml" media-type="application/xhtml+xml"/><item id="b" href="d.xhtml" media-type="application/xhtml+xml"/></manifest><spine><itemref idref="a"/><itemref idref="b"/></spine></package>')
            z.writestr("c.xhtml", "<h1>第一章</h1><p>初见。</p>")
            z.writestr("d.xhtml", "<h1>尾声</h1><p>尾声明文。</p>")
        result = self.run_cli("--start", 1, status=2)
        self.assertIn("无法判断", result)
        self.assertNotIn("尾声明文", result)

    def test_two_chapters_one_pack(self):
        pack = self.run_cli("--start", 1, "--end", 2)
        self.assertLess(pack.index("初见。"), pack.index("再见。"))

    def test_duplicate_chapters_need_index(self):
        self.write("第一卷\n第一章 灯\n北。\n第二卷\n第一章 河\n南。")
        self.assertIn("多个候选", self.run_cli("--start", 1, status=2))
        self.assertIn("南。", self.run_cli("--by", "index", "--start", 2))

    def test_gap(self):
        self.write("第一章\n始。\n第三章\n终。")
        self.assertIn("缺章", self.run_cli("--start", 1, "--end", 3, status=2))

    def test_unknown_text(self):
        self.write("短文，没有章节。")
        self.assertIn("贴目标", self.run_cli("--start", 1, status=2))

    def test_empty_body(self):
        self.write("第一章 灯\n")
        self.run_cli("--start", 1, status=2)

    def test_utf16_fullwidth(self):
        self.write("第１８６章 灯\n灯亮。", "utf-16")
        self.assertIn("灯亮。", self.run_cli("--start", 186))

    def test_output_protects_source(self):
        original = self.path.read_bytes()
        self.run_cli("--start", 1, "--out", self.path, status=2)
        self.assertEqual(self.path.read_bytes(), original)

    def test_reversed_range(self):
        self.assertIn("倒置", self.run_cli("--start", 2, "--end", 1))

    def test_no_clipping_missing_end(self):
        self.run_cli("--start", 1, "--end", 3, status=2)

    def test_malformed_epub(self):
        self.path = self.path.with_suffix(".epub")
        self.write("非书")
        self.run_cli("--start", 1, status=2)

    def test_english_and_file_output(self):
        self.write("Chapter 1 Tide\nFirst wave.\nChapter 2 Bell\nLast wave.")
        dest = self.path.with_name("摘录.md")
        self.run_cli("--start", 1, "--out", dest)
        self.assertIn("First wave.", dest.read_text())
        self.assertNotIn("Last wave.", dest.read_text())

    def test_prior_context_label(self):
        pack = self.run_cli("--start", 2)
        self.assertIn("章首摘录", pack)
        self.assertIn("上一章末尾", pack)

if __name__ == "__main__":
    unittest.main()
