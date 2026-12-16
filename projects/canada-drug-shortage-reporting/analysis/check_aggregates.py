"""Check selected report totals using published annual aggregate counts."""

import csv
from pathlib import Path


def check():
    csv_path = Path(__file__).with_name("annual-counts.csv")
    with csv_path.open(encoding="utf-8", newline="") as source:
        rows = [
            {key: int(value) for key, value in row.items()} for row in csv.DictReader(source)
        ]

    if [row["year"] for row in rows] != list(range(2017, 2027)):
        raise ValueError("Expected one row for each year from 2017 through 2026")

    for row in rows:
        year = row["year"]
        before = row["created_before_onset"]
        same_day = row["created_on_onset"]
        after = row["created_after_onset"]
        over_5 = row["created_over_5_days_after_onset"]
        over_30 = row["created_over_30_days_after_onset"]
        if row["partial_year"] != int(year in (2017, 2026)):
            raise ValueError(f"Incorrect partial-year flag for {year}")
        if min(before, same_day, after) < 0 or before + same_day + after != row["reports"]:
            raise ValueError(f"Onset categories do not sum to the report count for {year}")
        if not 0 <= over_30 <= over_5 <= after:
            raise ValueError(f"Delay thresholds do not reconcile for {year}")

    expected = {
        "reports": 23376,
        "created_before_onset": 4243,
        "created_on_onset": 6227,
        "created_after_onset": 12906,
        "created_over_5_days_after_onset": 3443,
        "created_over_30_days_after_onset": 1065,
    }
    totals = {column: sum(row[column] for row in rows) for column in expected}
    if totals != expected:
        raise ValueError(f"Totals differ from the report: {totals}")

    reports = totals["reports"]
    at_or_before = totals["created_before_onset"] + totals["created_on_onset"]
    over_5 = totals["created_over_5_days_after_onset"]
    over_30 = totals["created_over_30_days_after_onset"]
    with csv_path.with_name("timing-bands.csv").open(encoding="utf8", newline="") as f:
        bands = {row["band"]: int(row["reports"]) for row in csv.DictReader(f)}
    within = sum(bands[k] for k in ("1_to_7_before", "same_day", "1_to_7_after"))
    if (sum(bands.values()) != reports or within != 17284
            or bands["same_day"] != totals["created_on_onset"]
            or bands["more_than_7_before"] + bands["1_to_7_before"] != totals["created_before_onset"]
            or bands["more_than_7_after"] + bands["1_to_7_after"] != totals["created_after_onset"]):
        raise ValueError("Timing bands differ from published counts")
    print(f"Within seven days inclusive: {within:,} ({within / reports:.1%})")
    print(f"Dated reports: {reports:,}")
    print(f"Created on or before onset: {at_or_before:,} ({at_or_before / reports:.1%})")
    print(f"Created over 5 days after onset: {over_5:,} ({over_5 / reports:.1%})")
    print(f"Created over 30 days after onset: {over_30:,} ({over_30 / reports:.1%})")


if __name__ == "__main__":
    check()
