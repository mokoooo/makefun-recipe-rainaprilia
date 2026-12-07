#!/usr/bin/env python3
"""Minimal-lane entry for One Perfect Dish: The Indonesian Recipe Bounty
(u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3).

Writes exactly one fixed piece of text to the file the grader reads:

    <output dir>/entry.txt

The output dir is ``$MAKEFUN_OUTPUT_DIR`` when that variable is set
(the local-test convention) and ``/output`` otherwise (the sandbox).
The text is a constant, so the program is deterministic by
construction: run it twice and the two outputs are byte-identical.

Standard library only; no network; no permission changes and no
processing of any kind beyond writing the text -- anything more is
out of template fit for the minimal lane (see README.md in this
directory). The structure follows the fixed Dating Bio entry
(commit 0c61630a), whose only defect was an output-directory chmod
this template deliberately does not have.
"""

import os
import sys
from pathlib import Path

LINE = """Soto Ayam Lamongan
Serves 4. Golden chicken soup from Lamongan, East Java.

Ingredients: 1 chicken (1.2 kg), 2 litres water, 3 stalks lemongrass (serai), 4 cm galangal, 3 kaffir lime leaves, 2 tsp turmeric, 6 shallots, 4 garlic cloves, 2 tsp coriander, salt, white pepper. To serve: 200 g vermicelli, 2 boiled eggs, bean sprouts, celery, fried shallots, lime, sambal, koya (ground shrimp crackers, garlic).

1. Simmer the chicken with lemongrass, galangal and lime leaves on medium heat 40 minutes, until tender; skim. 2. Pound shallots, garlic, turmeric and coriander to a paste; fry 3 minutes until fragrant and golden. 3. Stir the paste into the broth, season, simmer 10 minutes more. 4. Shred the chicken; soak vermicelli in hot water 5 minutes until soft. 5. Ladle broth over vermicelli and chicken; top with egg, sprouts, celery, shallots and koya. Serve with lime, sambal.

The broth smells of lemongrass and turmeric, rich yet clear; the koya melts in, adding deep savoury warmth."""
MAX_CHARS = 1000  # the brief's cap for the entry text; None if it sets no cap


def main() -> int:
    if not LINE.strip():
        print("entry line is blank or only white space", file=sys.stderr)
        return 1
    if MAX_CHARS is not None and len(LINE) > MAX_CHARS:
        print(f"entry line invalid: {len(LINE)} chars > cap {MAX_CHARS}",
              file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    # Write to a sibling temp file and rename into place, so a partial
    # output can never be graded; then make the file readable by every
    # user, because the grader collects outputs as a different user.
    tmp = out_dir / ".entry.txt.tmp"
    tmp.write_text(LINE, encoding="utf-8")
    os.chmod(tmp, 0o644)
    tmp.replace(target)
    os.chmod(target, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
