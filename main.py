"""Midnight Toast Recipe Contest entry (make.fun).

Writes the winning toast recipe to /output/entry.txt.
Standard library only. The recipe is embedded verbatim.
"""

import os
import tempfile

ENTRY = (
    "Midnight Hot-Honey Butter Toast\n"
    "One thick slice of white bread. Toast it until the edges turn deep gold "
    "and the middle stays soft. While it is still hot, spread 1 tablespoon "
    "salted butter so it pools into the crumb. Drizzle 1 teaspoon honey over "
    "the top, scatter a pinch of chilli flakes, then a pinch of flaky sea "
    "salt. The honey turns to amber syrup, the chilli bites back, the salt "
    "crunches. Eat it at once, standing in the fridge light, while it still "
    "crackles. Four ingredients, one knife, nothing else to wash."
)


def main():
    # The sealed scorer only accepts 1-600 UTF-8 characters, not only
    # whitespace: refuse to write an entry that would fail the gate.
    if not 1 <= len(ENTRY) <= 600 or not ENTRY.strip():
        raise SystemExit("entry fails the 1-600 character gate")
    os.makedirs("/output", exist_ok=True)
    data = ENTRY.encode("utf-8")
    fd, tmp_path = tempfile.mkstemp(dir="/output", prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
        # entry.txt must be world-readable (0644): a 0600 file fails run_completes.
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, "/output/entry.txt")
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
