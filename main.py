"""Write one cold brew concentrate recipe (<=180 chars) to /output/entry.txt."""

import os

ENTRY = (
    "100g coarse sea-salt coffee + 800g cold water (1:8) in jar; "
    "stir 30s, cover, fridge 4°C, 16h. Filter 2x. "
    "Secret: never squeeze grounds—bitter fines! Dilute 1:1 with water on ice."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)} chars -> {path})")


if __name__ == "__main__":
    main()
