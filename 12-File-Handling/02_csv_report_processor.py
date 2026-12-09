"""CSV report processor that validates rows and aggregates category totals.

Level: Intermediate
Author: Nirav Vala

Sample Output:
    Processed 3 valid rows, skipped 1 invalid row
    Category totals: {'Books': 65.0, 'Electronics': 120.0}
"""

import csv
from pathlib import Path
import tempfile


def summarize_sales_csv(
    input_csv: Path,
    output_csv: Path,
) -> tuple[dict[str, float], int]:
    """Aggregate valid CSV sales rows by category and write a summary CSV.

    Rows with missing fields, negative amounts, or non-numeric amounts are skipped.
    Returns (category_totals, skipped_count).
    """
    if not input_csv.is_file():
        raise FileNotFoundError(f"Input CSV missing: {input_csv}")

    totals: dict[str, float] = {}
    skipped = 0

    with input_csv.open("r", encoding="utf-8", newline="") as infile:
        reader = csv.DictReader(infile)
        for row in reader:
            category = (row.get("category") or "").strip()
            raw_amount = (row.get("amount") or "").strip()
            if not category or not raw_amount:
                skipped += 1
                continue
            try:
                amount = float(raw_amount)
            except ValueError:
                skipped += 1
                continue
            if amount < 0:
                skipped += 1
                continue

            totals[category] = round(totals.get(category, 0.0) + amount, 2)

    with output_csv.open("w", encoding="utf-8", newline="") as outfile:
        writer = csv.DictWriter(outfile, fieldnames=["category", "total"])
        writer.writeheader()
        for category, total in sorted(totals.items()):
            writer.writerow({"category": category, "total": f"{total:.2f}"})

    return totals, skipped


def main() -> None:
    """Demonstrate CSV parsing, invalid-row skipping, and summary export."""
    sample_csv = (
        "item,category,amount\n"
        "Python Book,Books,40.00\n"
        "Keyboard,Electronics,120.00\n"
        "Notebook,Books,25.00\n"
        "Corrupt,Books,not_a_number\n"
    )

    with tempfile.TemporaryDirectory() as tmp_dir:
        src = Path(tmp_dir) / "sales.csv"
        dst = Path(tmp_dir) / "summary.csv"
        src.write_text(sample_csv, encoding="utf-8")

        totals, skipped = summarize_sales_csv(src, dst)
        assert totals == {"Books": 65.0, "Electronics": 120.0}
        assert skipped == 1
        assert dst.is_file()

        print(f"Category totals: {totals} (skipped {skipped} invalid row)")
        print("Generated CSV:\n" + dst.read_text(encoding="utf-8").strip())


if __name__ == "__main__":
    main()
