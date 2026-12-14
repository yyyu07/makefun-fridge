"""Your Fridge Light Saw Everything at 3 A.M.

Writes one deadpan line, spoken by the fridge light, to /output/entry.txt
(creating the directory if needed) and prints it for local testing.
"""

from pathlib import Path

LINE = (
    "3 a.m., Dad's last cold pork chop, over the sink: "
    "'just checking it's still good.' "
    "Breakfast, you'll blame your brother. "
    "Door shuts, I go dark; he's guilty."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} characters"
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
