#!/usr/bin/env python3
"""One Perfect Dish entry: a single fixed Indonesian recipe, written once.

This program produces exactly one artefact for the bounty
``u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3``:
a file called ``entry.txt`` inside the grader's output directory,
holding one recipe text of at most 1000 characters.

The recipe is a module-level constant, so the program is deterministic
by construction: every run writes the same bytes. Before anything is
written the text is checked (non-blank, within the character cap,
encodable as UTF-8); only then is it committed to disk, through a
temporary sibling file that is renamed into place, so the grader can
never observe a half-written output. Both the temporary file and the
final file are made world-readable.

The output directory comes from the ``MAKEFUN_OUTPUT_DIR`` environment
variable and defaults to ``/output`` when that variable is unset.
Standard library only; no network access and no changes to any
directory's permissions.
"""

import os
import sys
from pathlib import Path

LINE = """Soto Ayam Lamongan
Serves 4. Golden chicken soup from Lamongan, East Java.

Ingredients: 1 chicken (1.2 kg), 2 litres water, 3 stalks lemongrass (serai), 4 cm galangal, 3 kaffir lime leaves, 2 tsp turmeric, 6 shallots, 4 garlic cloves, 2 tsp coriander, salt, white pepper. To serve: 200 g vermicelli, 2 boiled eggs, bean sprouts, celery, fried shallots, lime, sambal, koya (ground shrimp crackers, garlic).

1. Simmer the chicken with lemongrass, galangal and lime leaves on medium heat 40 minutes, until tender; skim. 2. Pound shallots, garlic, turmeric and coriander to a paste; fry 3 minutes until fragrant and golden. 3. Stir the paste into the broth, season, simmer 10 minutes more. 4. Shred the chicken; soak vermicelli in hot water 5 minutes until soft. 5. Ladle broth over vermicelli and chicken; top with egg, sprouts, celery, shallots and koya. Serve with lime, sambal.

The broth smells of lemongrass and turmeric, rich yet clear; the koya melts in, adding deep savoury warmth."""
MAX_CHARS = 1000  # brief's cap for the entry text; None if it sets no cap


def validate_line(line):
    """Check one entry text; return an error message, or None if it is fine."""
    if not line.strip():
        return "entry line is blank or only white space"
    if MAX_CHARS is not None and len(line) > MAX_CHARS:
        return f"entry line invalid: {len(line)} chars > cap {MAX_CHARS}"
    try:
        line.encode("utf-8")
    except UnicodeEncodeError:
        return "entry line is not encodable as UTF-8"
    return None


def write_entry(text, out_dir):
    """Write ``text`` to ``entry.txt`` inside ``out_dir`` atomically."""
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    tmp = out_dir / ".entry.txt.tmp"
    tmp.write_text(text, encoding="utf-8")
    os.chmod(tmp, 0o644)
    tmp.replace(target)
    os.chmod(target, 0o644)
    return target


def main() -> int:
    problem = validate_line(LINE)
    if problem is not None:
        print(problem, file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    write_entry(LINE, out_dir)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
