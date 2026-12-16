"""Compare the LLM labels with the human reference labels."""

import csv
from collections import Counter
from pathlib import Path


def main():
    # Resolve the CSV next to this script, regardless of where Python is launched.
    csv_path = Path(__file__).with_name("evaluation.csv")
    with csv_path.open(encoding="utf-8-sig", newline="") as csv_file:
        rows = list(csv.DictReader(csv_file))

    if not rows:
        raise SystemExit("evaluation.csv has no data rows.")

    case_totals = Counter(row["case_id"] for row in rows)
    case_matches = Counter()
    mismatches = []

    # Count exact label matches and keep the original rows for the review list.
    for row in rows:
        if row["expected"] == row["ai_status"]:
            case_matches[row["case_id"]] += 1
        else:
            mismatches.append(row)

    matches = sum(case_matches.values())
    print(f"Total matches: {matches}/{len(rows)} ({matches / len(rows):.1%})")

    print("\nPer-case accuracy (label agreement)")
    for case_id, total in sorted(case_totals.items()):
        correct = case_matches[case_id]
        print(f"  {case_id}: {correct}/{total} ({correct / total:.1%})")

    print(f"\nMismatches ({len(mismatches)})")
    for row in mismatches:
        print(f"  {row['case_id']} / {row['item_id']}")
        print(f"    Expected: {row['expected']} | AI: {row['ai_status']}")
        print(f"    AI evidence: {row['ai_evidence'] or '(none quoted)'}")
        print(f"    Review note: {row['review_note']}")


if __name__ == "__main__":
    main()
