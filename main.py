"""Write the JSON cleanup program (Node.js source) to /output/entry.txt."""

import os

ENTRY = '''"use strict";
// JSON cleanup: read a JSON array of records from stdin, keep the first
// record for each id, sort by ascending numeric id, write JSON to stdout.
const fs = require("node:fs");

const records = JSON.parse(fs.readFileSync(0, "utf8"));

// One pass: index the first record seen for each id, drop later duplicates.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) {
    firstById.set(record.id, record);
  }
}

// Compare ids directly, not by subtraction: the gap between opposite
// safe-integer extremes exceeds 2^53, so a.id - b.id could lose precision.
// Direct comparison sorts negatives and large safe integers exactly.
const cleaned = [...firstById.values()].sort((a, b) =>
  a.id < b.id ? -1 : a.id > b.id ? 1 : 0
);
process.stdout.write(JSON.stringify(cleaned));
'''


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
