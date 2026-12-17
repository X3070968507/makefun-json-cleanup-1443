"""Entry for the make.fun bounty "JSON Cleanup Sprint: One Program,
Perfect Output".

Writes one text to /output/entry.txt: the source code of a Node.js 22
program (standard library only) that reads a JSON array of objects
from stdin, keeps the first record for each id, sorts the survivors
by ascending numeric id, and writes the resulting JSON array to
stdout with every field preserved.
"""

import os

# The submitted program. It indexes records by id in a single pass
# with a Map (first occurrence wins), then sorts with a direct
# comparison so negatives and large safe integers order exactly.
PROGRAM = """// Keep the first record per id, then sort by ascending numeric id.
const fs = require("node:fs");

// Read all of stdin; input is always one valid JSON array.
const records = JSON.parse(fs.readFileSync(0, "utf8"));

// One pass: index by id, never overwriting an earlier record,
// so the first occurrence of each id survives.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) firstById.set(record.id, record);
}

// Compare ids directly, not by subtraction, so negatives and
// large safe integers order exactly (ids are unique by now).
const sorted = [...firstById.values()].sort((a, b) =>
  a.id < b.id ? -1 : 1
);

// Write only the resulting JSON array, every field untouched.
process.stdout.write(JSON.stringify(sorted) + "\\n");
"""


def _write(path):
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(PROGRAM)
    os.chmod(path, 0o644)
    return path


def write_entry():
    """Write PROGRAM to /output/entry.txt, falling back locally.

    The gate accepts one UTF-8 text of 1 to 1000 characters that is
    not only whitespace, so validate the embedded program before
    writing anything.
    """
    if not 1 <= len(PROGRAM) <= 1000 or not PROGRAM.strip():
        raise ValueError("entry text must be 1-1000 non-blank characters")
    try:
        os.makedirs("/output", exist_ok=True)
        return _write("/output/entry.txt")
    except OSError:
        os.makedirs("output", exist_ok=True)
        return _write(os.path.join("output", "entry.txt"))


if __name__ == "__main__":
    write_entry()
