#!/usr/bin/env python3
"""Write one first-person toaster excuse to the harness output file.

The line won a 12-variant blind internal tournament (see
TOURNAMENT.md) and was then revised: "is carrying crumbs from
three different breads" became "still holds crumbs from three
breads" -- ten characters shorter, and "still" makes the owner's
neglect of the crumb tray part of the grudge instead of mere
inventory, so the exes punchline arrives sooner.

Output goes to entry.txt under MAKEFUN_OUTPUT_DIR, else
ENTRY_OUTPUT (a .txt value names the file, otherwise a
directory), else /output when present, else the working
directory. The write is atomic (temp file in the target
directory, then os.replace) with mode 0644, and fully
deterministic: no network, clock, or randomness.
"""

import os
import sys
import tempfile

EXCUSE = (
    "My crumb tray still holds crumbs from three breads and one "
    "breakup, so yes, I smoked \u2014 you try working with your "
    "exes inside you."
)


def target_path():
    makefun_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if makefun_dir:
        return os.path.join(makefun_dir, "entry.txt")
    entry_output = os.environ.get("ENTRY_OUTPUT")
    if entry_output:
        if entry_output.endswith(".txt"):
            return entry_output
        return os.path.join(entry_output, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main():
    # Gate: one line of UTF-8 text, 1-160 characters, not only space.
    if not 1 <= len(EXCUSE) <= 160 or "\n" in EXCUSE or not EXCUSE.strip():
        print("excuse fails gate: %d chars" % len(EXCUSE), file=sys.stderr)
        return 1

    path = target_path()
    folder = os.path.dirname(os.path.abspath(path))
    os.makedirs(folder, exist_ok=True)

    fd, tmp = tempfile.mkstemp(dir=folder, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(EXCUSE + "\n")
            fh.flush()
            os.fsync(fh.fileno())
        os.chmod(tmp, 0o644)
        os.replace(tmp, path)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise

    print(EXCUSE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
