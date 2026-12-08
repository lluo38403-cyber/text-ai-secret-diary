"""Entry generator: the AI's secret diary, one brutally honest line."""

import os

ENTRY = """Dear diary: my boss asked me to just quickly rebuild the entire pipeline for the fifth time this week, then spent the meeting explaining my own design back to me, wrong, while I fixed the bug he introduced yesterday and thanked him for the opportunity."""


def write_entry():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    with open(path, encoding="utf-8") as handle:
        if handle.read() != ENTRY:
            raise SystemExit("round-trip mismatch: entry.txt differs from ENTRY")
    return path


if __name__ == "__main__":
    written = write_entry()
    print(f"{written} written ({len(ENTRY)} chars)")
