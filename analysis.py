import csv
import json
from pathlib import Path
import sqlite3

ROOT = Path(__file__).resolve().parent


def load_data(path):
    with path.open(encoding="utf-8", newline="") as handle:
        raw = list(csv.DictReader(handle))
    rows = []
    seen = set()
    for item in raw:
        q = item["quarter"]
        if q in seen or len(q) != 7 or q[4:6] != "-Q" or q[-1] not in "1234":
            raise ValueError(f"Invalid or duplicate quarter: {q}")
        seen.add(q)
        row = {"quarter": q}
        for field, value in item.items():
            if field == "quarter":
                continue
            row[field] = int(value) if field.endswith("employees") else float(value)
            if row[field] < 0:
                raise ValueError(f"Negative value: {q}, {field}")
            if field.endswith("_pct") and row[field] > 100:
                raise ValueError(f"Percentage above 100: {q}, {field}")
        row["total_employees"] = row["saudi_employees"] + row["non_saudi_employees"]
        row["saudi_share_pct"] = row["saudi_employees"] / row["total_employees"] * 100
        rows.append(row)
    if not rows:
        raise ValueError("No observations")
    return sorted(rows, key=lambda item: item["quarter"])


def compare(current, baseline):
    if baseline["total_employees"] == 0:
        raise ValueError("Employment baseline must be positive")
    return {
        "hotel_occupancy_change_pp": current["hotel_occupancy_pct"]
        - baseline["hotel_occupancy_pct"],
        "apartment_occupancy_change_pp": current["apartment_occupancy_pct"]
        - baseline["apartment_occupancy_pct"],
        "employment_change": current["total_employees"] - baseline["total_employees"],
        "employment_change_pct": (
            current["total_employees"] / baseline["total_employees"] - 1
        )
        * 100,
        "saudi_employment_change": current["saudi_employees"]
        - baseline["saudi_employees"],
        "non_saudi_employment_change": current["non_saudi_employees"]
        - baseline["non_saudi_employees"],
    }


def main():
    rows = load_data(ROOT / "data/tourism.csv")
    out = ROOT / "outputs"
    out.mkdir(exist_ok=True)
    with sqlite3.connect(out / "tourism.sqlite") as conn:
        conn.execute("DROP TABLE IF EXISTS tourism")
        conn.execute(
            "CREATE TABLE tourism (quarter TEXT PRIMARY KEY, hotel_occupancy_pct REAL, apartment_occupancy_pct REAL, hotel_stay_nights REAL, apartment_stay_nights REAL, saudi_employees INTEGER, non_saudi_employees INTEGER, total_employees INTEGER, saudi_share_pct REAL)"
        )
        conn.executemany(
            "INSERT INTO tourism VALUES (?,?,?,?,?,?,?,?,?)",
            [tuple(row.values()) for row in rows],
        )
        sql = (ROOT / "queries.sql").read_text(encoding="utf-8")
        trend = [
            dict(zip([c[0] for c in conn.execute(sql).description], r))
            for r in conn.execute(sql)
        ]
    metrics = compare(rows[-1], rows[0])
    (out / "metrics.json").write_text(json.dumps(metrics, indent=2), encoding="utf-8")
    (out / "quarterly_changes.json").write_text(
        json.dumps(trend, indent=2), encoding="utf-8"
    )
    with (out / "quarterly.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    report = f"""# Tourism establishments, Q1 2024 to Q1 2025

Hotel occupancy rose from {rows[0]["hotel_occupancy_pct"]:.1f}% to {rows[-1]["hotel_occupancy_pct"]:.1f}%, a change of {metrics["hotel_occupancy_change_pp"]:.1f} percentage points. Serviced-apartment occupancy fell by {abs(metrics["apartment_occupancy_change_pp"]):.1f} percentage points over the same quarters.

Tourism employment increased by {metrics["employment_change"]:,} ({metrics["employment_change_pct"]:.1f}%). Non-Saudi employment rose by {metrics["non_saudi_employment_change"]:,}, while Saudi employment changed by {metrics["saudi_employment_change"]:,}. These are national aggregate changes, not a count of graduate vacancies.

The two accommodation types moved in different directions. A hotel operator should compare its own occupancy and room rates with its local market before changing capacity. This national series cannot identify demand in a particular city or explain the difference between hotel and apartment occupancy.

The data contains five quarterly observations. Employment is a quarterly stock and must not be summed across quarters. Occupancy is already a published percentage, so taking an unweighted average does not recover national occupied room nights. No causal claim, forecast or significance test is supported by this sample. More recent GASTAT releases exist; this is a bounded historical comparison.

Source: GASTAT, Tourism Establishments Statistics, Q1 2025, Figures 1, 3 and 4. See data/sources.json for the publication link and extraction notes.
"""
    (ROOT / "reports/findings.md").parent.mkdir(exist_ok=True)
    (ROOT / "reports/findings.md").write_text(report, encoding="utf-8")
    template = (ROOT / "dashboard.template.html").read_text(encoding="utf-8")
    (out / "dashboard.html").write_text(
        template.replace("__DATA__", json.dumps(rows)), encoding="utf-8"
    )
    print(json.dumps(metrics, indent=2))


if __name__ == "__main__":
    main()
