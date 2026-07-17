"""Verify that Poppler produced one structurally valid PNG per PDF page."""

from pathlib import Path
import struct
import sys

from pypdf import PdfReader


ROOT = Path(__file__).resolve().parents[1]
pdf = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "output/pdf/foundations-of-computer-science.pdf"
render_dir = ROOT / "tmp/render"
expected = len(PdfReader(str(pdf)).pages)
pages = sorted(render_dir.glob("page-*.png"))
assert len(pages) == expected, f"expected {expected} rendered pages, found {len(pages)}"

signature = b"\x89PNG\r\n\x1a\n"
for page in pages:
    data = page.read_bytes()
    assert data.startswith(signature), f"invalid PNG signature: {page.name}"
    assert data[12:16] == b"IHDR", f"missing PNG IHDR chunk: {page.name}"
    width, height = struct.unpack(">II", data[16:24])
    assert width > 0 and height > 0, f"invalid PNG dimensions: {page.name}"

print(f"Render checks passed: {len(pages)} PNG pages at {width}x{height} pixels.")
