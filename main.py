"""Pizza From the Bathroom — a smoke detector reviews Dana's dinner."""

import os

ENTRY = (
    "One star: I screamed for six minutes while Dana fanned me with a tea towel, "
    "the garlic bread cremated, and her date quietly ordered pizza from the bathroom."
)


def main():
    assert "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 180
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
