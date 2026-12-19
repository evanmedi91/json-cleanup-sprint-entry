# Writes the entry text to entry.txt for the grader.
import os

ENTRY = '// Keep the first record for each id, then sort survivors by numeric id.\nconst fs = require("node:fs");\n\nconst records = JSON.parse(fs.readFileSync(0, "utf8"));\n\nconst firstById = new Map();\nfor (const record of records) {\n  if (!firstById.has(record.id)) {\n    firstById.set(record.id, record); // later duplicates never replace it\n  }\n}\n\n// Compare ids directly instead of subtracting, so even the largest\n// safe-integer ids order correctly, negatives included.\nconst cleaned = [...firstById.values()].sort((a, b) =>\n  a.id < b.id ? -1 : a.id > b.id ? 1 : 0\n);\n\nprocess.stdout.write(JSON.stringify(cleaned));'


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
