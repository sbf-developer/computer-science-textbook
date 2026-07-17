"""Quick structural checks for the compiled PDF."""

from pathlib import Path
import re
import sys

from pypdf import PdfReader


pdf = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("output/pdf/foundations-of-computer-science.pdf")
reader = PdfReader(str(pdf))
assert len(reader.pages) >= 90, f"unexpectedly short PDF: {len(reader.pages)} pages"
text = "\n".join(page.extract_text() or "" for page in reader.pages)
assert "Foundations of Computer Science" in text
assert "Glossary" in text
assert "Bibliography" in text
assert "Index" in text
assert "Exercises" in text
assert "??" not in text, "unresolved cross-reference markers found"
for heading in ["Chapter summary", "Key terms", "Conceptual questions", "Exercises", "Selected solutions"]:
    assert text.count(heading) == 24, f"expected 24 occurrences of {heading!r}"
log = pdf.parent.parent / "tmp" / "pdfs" / "main.log"
if log.exists():
    log_text = log.read_text(errors="replace")
    assert "Overfull \\hbox" not in log_text
    assert "Overfull \\vbox" not in log_text
    assert "There were undefined" not in log_text
assert re.search(r"\b1\b", text)
print(f"PDF checks passed: {len(reader.pages)} pages and {len(text):,} extracted characters.")
