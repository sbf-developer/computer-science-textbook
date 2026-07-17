"""Static checks for the modular source tree."""

from pathlib import Path
import re
import sys


ROOT = Path(__file__).resolve().parents[1]
main_path = ROOT / "main.tex"
main = main_path.read_text()
bib = (ROOT / "references.bib").read_text()

chapters = sorted((ROOT / "chapters").glob("*.tex"))
assert len(chapters) == 24, f"expected 24 chapter files, found {len(chapters)}"
assert "TODO" not in main
assert "TBD" not in main

for chapter in chapters:
    text = chapter.read_text()
    assert "\\chapter{" in text, f"missing chapter heading in {chapter.name}"
    assert "\\begin{chaptersummary}" in text, f"missing summary in {chapter.name}"
    assert "\\begin{keyterms}" in text, f"missing key terms in {chapter.name}"
    assert "\\begin{exercises}" in text, f"missing exercises in {chapter.name}"
    assert "\\begin{solutions}" in text, f"missing selected solutions in {chapter.name}"
    assert "TODO" not in text and "TBD" not in text, f"placeholder in {chapter.name}"

all_text = "\n".join(path.read_text() for path in [ROOT / "main.tex", *chapters])
keys = set(re.findall(r"\\citep\{([^}]+)\}", all_text))
entries = set(re.findall(r"^@\w+\{([^,]+),", bib, flags=re.MULTILINE))
missing = sorted(key for group in keys for key in group.split(",") if key.strip() not in entries)
assert not missing, f"missing bibliography keys: {missing}"
assert not re.search(r"\[[A-Z][^\]]+,\s*\d{4}\]", all_text), (
    "manual author-year citation found; use \\citep for bibliography integrity"
)

included = re.findall(r"\\include\{([^}]+)\}", main)
for included_path in included:
    assert (ROOT / f"{included_path}.tex").exists(), f"missing include: {included_path}"

listing_files = re.findall(
    r"\\(?:codefile|cfile|sqlfile|jsfile)\{([^}]+)\}", all_text
)
for listing_file in listing_files:
    assert (ROOT / "code" / listing_file).exists(), f"missing code listing: {listing_file}"

assert "\\bibliography{references}" in main
assert "\\makeindex" in main
assert "\\tableofcontents" in main
assert "\\listoffigures" in main
assert "\\listoftables" in main

caption_count = all_text.count("\\caption")
source_note_count = all_text.count("\\sourceNote")
assert caption_count == source_note_count, (
    f"every figure/table caption should have a source note: {caption_count} captions, "
    f"{source_note_count} source notes"
)
labels = re.findall(r"\\label\{([^}]+)\}", all_text)
assert len(labels) == len(set(labels)), "duplicate LaTeX labels found"

for path in [main_path, ROOT / "references.bib", *chapters]:
    text = path.read_text()
    assert "\u2014" not in text and "\u2013" not in text, f"non-ASCII dash in {path}"

print(f"Source checks passed: {len(chapters)} chapters, {len(keys)} cited keys.")
