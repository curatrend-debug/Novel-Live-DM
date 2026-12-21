#!/usr/bin/env python3
"""Build one bounded page of context for a novel. Python 3.10+, standard library."""
import argparse
from collections import Counter
from dataclasses import dataclass
from html.parser import HTMLParser
from pathlib import Path
import posixpath
import re
import sys
import unicodedata
from urllib.parse import unquote
from xml.etree import ElementTree as ET
import zipfile

LIMIT = 8000
DIGITS = dict(zip("零一二三四五六七八九", range(10)))
DIGITS.update({"〇": 0, "两": 2})
UNITS = {"十": 10, "百": 100, "千": 1000}
HEADING = re.compile(
    r"^(?:第\s*([零〇一二两三四五六七八九十百千万\d]+)\s*([章回节卷部])"
    r"|Chapter\s+(\d+)\b).*?$", re.IGNORECASE
)
NAMES = re.compile(r"(?:^|[。！？\n])\s*([\u4e00-\u9fff]{2,3})(?:说|问|答)道?[：:]")
STRUCTURAL = {"目录", "正文", "正文开始", "Contents", "Table of Contents"}


@dataclass
class Chapter:
    number: int
    title: str
    body: str
    unit: str


def number_of(token):
    if token.isdecimal():
        return int(token)
    if all(ch in DIGITS for ch in token):
        return int("".join(str(DIGITS[ch]) for ch in token))
    whole = section = digit = 0
    for ch in token:
        if ch in DIGITS:
            digit = DIGITS[ch]
        elif ch in UNITS:
            section += (digit or 1) * UNITS[ch]
            digit = 0
        elif ch == "万":
            whole += (section + digit or 1) * 10000
            section = digit = 0
        else:
            raise ValueError(f"章号写法无法确定：{token}，请贴片段。")
    return whole + section + digit


class ProseHTML(HTMLParser):
    blocks = {"p", "div", "section", "article", "h1", "h2", "h3", "h4", "li", "br", "hr"}
    omit = {"head", "nav", "script", "style"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.hidden = 0
        self.parts = []

    def handle_starttag(self, tag, attrs):
        if tag in self.omit:
            self.hidden += 1
        if not self.hidden and tag in self.blocks:
            self.parts.append("\n")

    def handle_endtag(self, tag):
        if tag in self.omit:
            self.hidden = max(0, self.hidden - 1)
        if not self.hidden and tag in self.blocks:
            self.parts.append("\n")

    def handle_data(self, data):
        if not self.hidden:
            self.parts.append(data)


def decode(raw):
    if raw.startswith((b"\xff\xfe", b"\xfe\xff")):
        return raw.decode("utf-16")
    for enc in ("utf-8-sig", "gb18030"):
        try:
            return raw.decode(enc)
        except UnicodeDecodeError:
            pass
    raise ValueError("文本编码无法可靠识别，请导出 UTF-8 或粘贴目标段。")


def epub_text(path):
    with zipfile.ZipFile(path) as book:
        package = ET.fromstring(book.read("META-INF/container.xml")).find(".//{*}rootfile")
        if package is None:
            raise ValueError("EPUB 缺少 OPF 路径。")
        opf = package.attrib["full-path"]
        root = ET.fromstring(book.read(opf))
        manifest = {i.attrib["id"]: i for i in root.findall(".//{*}manifest/{*}item")}
        parts = []
        seen_numbered = False
        for ref in root.findall(".//{*}spine/{*}itemref"):
            item = manifest[ref.attrib["idref"]]
            if ref.get("linear") == "no" or "nav" in item.get("properties", "").split():
                continue
            if item.get("media-type") not in {"application/xhtml+xml", "text/html"}:
                raise ValueError("阅读顺序含不支持的正文格式，请粘贴目标段。")
            href = unquote(item.attrib["href"].split("#")[0])
            name = posixpath.normpath(posixpath.join(posixpath.dirname(opf), href))
            parser = ProseHTML()
            parser.feed(decode(book.read(name)))
            parser.close()
            prose = "".join(parser.parts).strip()
            if not prose:
                continue
            has_heading = any(HEADING.fullmatch(unicodedata.normalize("NFKC", line.strip()))
                              for line in prose.splitlines())
            if seen_numbered and not has_heading:
                raise ValueError("EPUB 正文后出现无章号的独立阅读项，无法判断续页或新章。请贴目标段。")
            seen_numbered |= has_heading
            parts.append(prose)
        if not parts:
            raise ValueError("EPUB 无可读 spine 正文。")
        return "\n".join(parts)


def read_novel_text(path):
    if path.suffix.lower() == ".epub":
        return epub_text(path)
    if path.suffix.lower() not in {".txt", ".md"}:
        raise ValueError("支持 TXT、Markdown 和 EPUB；也可手动贴目标段。")
    return decode(path.read_bytes())


def split_chapters(text):
    heads = []
    lines = text.splitlines()
    for i, line in enumerate(lines):
        title = re.sub(r"^\s*#{1,6}\s+", "", line.strip()).strip()
        hit = HEADING.fullmatch(unicodedata.normalize("NFKC", title))
        if hit:
            heads.append((i, number_of(hit[1] or hit[3]), title, hit[2] or "章"))
    chapters = []
    for j, (i, number, title, unit) in enumerate(heads):
        end = heads[j + 1][0] if j + 1 < len(heads) else len(lines)
        body = "\n".join(lines[i + 1:end]).strip()
        if body and body not in STRUCTURAL:
            chapters.append(Chapter(number, title, body, unit))
    if any(c.unit not in {"卷", "部"} for c in chapters):
        chapters = [c for c in chapters if c.unit not in {"卷", "部"}]
    if not chapters:
        raise ValueError("未识别到带正文的章标题。请贴目标章节，或为自有片段加上“第一章”等标题。")
    return chapters


def select(chapters, start, end, by):
    note = ""
    if end < start:
        start, end = end, start
        note = "已调正倒置范围。"
    if by == "index":
        if not 1 <= start <= end <= len(chapters):
            raise ValueError(f"识别序号范围是 1～{len(chapters)}。")
        return start - 1, end, note
    indices = {}
    for i, c in enumerate(chapters):
        if start <= c.number <= end:
            indices.setdefault(c.number, []).append(i)
    for n, hits in indices.items():
        if len(hits) > 1:
            candidates = "、".join(f"{i+1} {chapters[i].title}" for i in hits)
            raise ValueError(f"原书第 {n} 章有多个候选：{candidates}；用 --by index 指定识别序号。")
    if len(indices) != end - start + 1:
        raise ValueError("指定范围有缺章或空正文；用 --list 查看候选后缩小范围。")
    first = indices[start][0]
    last = indices[end][0]
    if [c.number for c in chapters[first:last+1]] != list(range(start,end+1)):
        raise ValueError("章号顺序不连续。请用 --list 核对后按 --by index 选择。")
    return first, last + 1, note


def context_intro(path, chapters, first, stop, note):
    prior = chapters[max(0, first - 4):first]
    lines = [f"# {path.name}｜目标：{chapters[first].title} ～ {chapters[stop-1].title}", note]
    if prior:
        lines.append("## 前四章章首摘录（非完整前情）")
        lines.extend(f"{c.title[:100]}｜{c.body[:200]}" for c in prior)
        lines.extend(["## 上一章末尾", prior[-1].body[-1200:]])
        names = Counter(n for c in prior for n in NAMES.findall(c.body))
        frequent = [name for name, count in names.most_common(8) if count >= 2]
        if frequent:
            lines.append("称谓候选（需与原文核对）：" + "、".join(frequent))
    return "\n".join(line for line in lines if line)


def pages_for(chapters, capacity):
    pages = []
    chunks = []
    used = 0
    for c in chapters:
        offset = 0
        while offset < len(c.body):
            heading = f"\n### {c.title}｜正文起点 {offset+1}\n"
            space = capacity - used - len(heading)
            if space <= 0:
                if not chunks:
                    raise ValueError("标题过长，请手动贴目标段。")
                pages.append("".join(chunks))
                chunks, used = [], 0
                continue
            part = c.body[offset:offset + space]
            chunks.extend((heading, part))
            used += len(heading) + len(part)
            offset += len(part)
    if chunks:
        pages.append("".join(chunks))
    return pages


def extract_context(path: Path, start_ch: int, end_ch: int | None = None, *, by="number", page=1):
    chapters = split_chapters(read_novel_text(path))
    first, stop, note = select(chapters, start_ch, start_ch if end_ch is None else end_ch, by)
    intro = context_intro(path, chapters, first, stop, note)
    pages = pages_for(chapters[first:stop], LIMIT - len(intro) - 96)
    if not 1 <= page <= len(pages):
        raise ValueError(f"片号应在 1～{len(pages)}。")
    hint = f"下片：原命令改用 --page {page+1}" if page < len(pages) else "本范围已完"
    return f"{intro}\n第 {page}/{len(pages)} 片｜{hint}\n{pages[page-1]}"


def main():
    ap = argparse.ArgumentParser(description="按原书章号截取上下文；每片最多 8000 字符。")
    ap.add_argument("file", type=Path)
    ap.add_argument("--start", type=int)
    ap.add_argument("--end", type=int)
    ap.add_argument("--by", choices=("number", "index"), default="number")
    ap.add_argument("--page", type=int, default=1)
    ap.add_argument("--list", action="store_true", help="仅列识别序号和章名")
    ap.add_argument("--out", type=Path)
    args = ap.parse_args()
    try:
        if args.list:
            chapters = split_chapters(read_novel_text(args.file))
            result = "\n".join(f"{i}\t{c.title}" for i, c in enumerate(chapters, 1))
        else:
            if args.start is None:
                ap.error("需要 --start 或 --list。")
            result = extract_context(args.file, args.start, args.end, by=args.by, page=args.page)
        if args.out:
            if args.out.resolve() == args.file.resolve() or (args.out.exists() and args.out.samefile(args.file)):
                raise ValueError("输出不能覆盖原书。")
            args.out.write_text(result, encoding="utf-8")
        else:
            print(result)
    except (OSError, ValueError, KeyError, ET.ParseError, zipfile.BadZipFile) as exc:
        print(f"[提示] {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
