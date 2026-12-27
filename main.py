"""Grandma Is Still Filming the Ceiling — a smoke detector reviews Maya's birthday cake."""

import os

ENTRY = (
    "Dessert: me, screaming, zero stars. At candle nine of Maya's birthday cake, "
    "fourteen guests ate theirs on the porch; Grandma is still filming the ceiling."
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
