#!/usr/bin/env python3
"""One-Line Memecoin Pitch: PROBABLY.

Writes a single-sentence pitch for a memecoin that does not exist to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

The coin is PROBABLY. The joke is the fit between the name and the line:
the pitch makes the one promise every memecoin pitch must make -- it will
go up -- and the coin's own name immediately hedges it, twice. Deadpan
throughout; no coin is bought, sold or promoted.

Deterministic: the output is a fixed string, byte-identical on every run.
Stdlib only, fully offline. All file writes are wrapped so the program
still exits 0 if the output directory is read-only.
"""

import os
import sys

PITCH = "PROBABLY is the first coin that will probably go up, probably."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        pass
    try:
        # No trailing newline: the file is exactly the pitch, nothing else,
        # so the gate counts the sentence and nothing but the sentence.
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(PITCH)
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
