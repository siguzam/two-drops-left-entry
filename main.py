"""Validate and copy the polite two-drops coffee machine note."""

from pathlib import Path
import os
import shutil


source = Path(__file__).with_name("entry.txt")
text = source.read_text(encoding="utf-8")
entry = text.removesuffix("\n")

if "\n" in entry or "\r" in entry or len(entry) > 180:
    raise ValueError(
        "Please keep entry.txt to one line with no more than 180 characters."
    )

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
shutil.copyfile(source, output_dir / "entry.txt")
print(len(entry))
