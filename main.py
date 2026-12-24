"""One Bowl, Five Minutes: Best High-Protein Snack.

Writes one vivid plain-text recipe (max 180 characters) to
/output/entry.txt, or to $MAKEFUN_OUTPUT_DIR/entry.txt when set,
falling back to ./entry.txt for local runs.

The bowl: Greek yogurt whisked with peanut butter, honey, cinnamon
and salt for a creamy, high-protein base, crowned with banana, oats,
crushed peanuts and chocolate chips for crunch. No cooking, everyday
ingredients, ready in about three minutes.
"""

import os

ENTRY = (
    "Whisk silky 200g Greek yogurt with 1 tbsp peanut butter, honey, "
    "cinnamon & salt; top with banana, oats, crushed peanuts & choc "
    "chips — creamy, crunchy, 30g protein in 3 minutes."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or (
        "/output" if os.path.isdir("/output") else "."
    )
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {out_path} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
