"""Not a Dinner Bell — a kitchen smoke detector reviews Sam's fish fingers."""

import os

ENTRY = (
    "Smoke detector's review: not a dinner bell — I rang eleven minutes while "
    "smoke poured off Sam's fish fingers; three neighbours are still outside "
    "holding plates."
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
