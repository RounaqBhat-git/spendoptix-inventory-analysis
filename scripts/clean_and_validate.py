"""
SpendOptix Inventory & Audience Data Cleaner, Validator, and Duplicate Detector.

Standard-library-only script built for the SpendOptix Junior PM take-home.
Preserves reach_m and floor_cpm_inr values while normalizing labels, flagging
data quality risks, validating audience split totals, and surfacing potential
duplicate or same-publisher rows.
"""

from __future__ import annotations

import argparse
import csv
import difflib
import re
from collections import Counter, defaultdict
from pathlib import Path

PLATFORM_MAP = {
    "app": "Mobile App",
    "mobile app": "Mobile App",
    "mobile ott": "Mobile OTT",
    "ctv": "CTV",
    "web": "Web",
}

ENVIRONMENT_MAP = {
    "app, ott": "App/OTT",
    "app/ott": "App/OTT",
    "ctv": "CTV",
    "web/mweb": "Web/mWeb",
    "app": "App",
}

CLOSED_OR_UNAVAILABLE = {
    "facebook.com": "NON_OPEN_RTB_ECOSYSTEM",
    "whatsapp.com": "NON_OPEN_RTB_ECOSYSTEM",
    "netflix": "AD_PLAN_UNAVAILABLE_IN_INDIA",
}

KNOWN_LANGUAGE_FIXES = {
    "bhaskar.com": ("Hindi", "Corrected Marathi -> Hindi (Dainik Bhaskar flagship)"),
    "ndtv.in": ("Hindi", "Corrected English -> Hindi (NDTV India Hindi portal)"),
}


def normalize_languages(raw_lang: str) -> str:
    """Clean separator quirks such as 'Telugu, Tamil, + Hindi'."""
    cleaned = re.sub(r",\s*\+\s*", ", ", raw_lang.strip())
    parts = [p.strip() for p in cleaned.split(",") if p.strip()]
    return ", ".join(parts)


def publisher_key(site_or_app: str) -> str:
    """Extract a normalized token for grouping same-publisher inventory."""
    s = site_or_app.lower().strip()
    s = re.sub(r"\.(com|in|org|net)$", "", s)
    s = s.split(" - ")[0].strip()
    s = s.replace("dainik ", "")
    return re.sub(r"[^a-z0-9]", "", s)


def clean_and_validate_inventory(rows: list[dict[str, str]]) -> tuple[list[dict[str, str]], list[str]]:
    """Normalize labels and collect per-row and dataset-level quality warnings."""
    warnings: list[str] = []
    cleaned_rows: list[dict[str, str]] = []

    floor_counts = Counter(row["floor_cpm_inr"].strip() for row in rows)
    dominant_floor, dominant_count = floor_counts.most_common(1)[0]
    if dominant_count >= len(rows) / 2:
        warnings.append(
            f"SUSPECTED_PLACEHOLDER_PRICING: floor_cpm_inr={dominant_floor} appears on {dominant_count}/{len(rows)} rows (requires rate-card verification)."
        )

    for row in rows:
        site = row["site_or_app"].strip()
        site_lower = site.lower()
        row_flags: list[str] = []

        platform_std = PLATFORM_MAP.get(row["platform"].strip().lower(), row["platform"].strip())
        env_std = ENVIRONMENT_MAP.get(row["environment"].strip().lower(), row["environment"].strip())
        lang_std = normalize_languages(row["language"])

        if lang_std != row["language"].strip():
            row_flags.append("LANG_SYNTAX_CLEANED")

        if site_lower in KNOWN_LANGUAGE_FIXES:
            lang_std, note = KNOWN_LANGUAGE_FIXES[site_lower]
            row_flags.append("LANGUAGE_CORRECTED")
            warnings.append(f"Row {row['row']} ({site}): {note}")

        if "way2news" in site_lower and platform_std == "Mobile OTT":
            platform_std = "Mobile App"
            env_std = "App"
            row_flags.append("MISCLASSIFIED_OTT_FIXED")

        if site_lower in CLOSED_OR_UNAVAILABLE:
            row_flags.append(CLOSED_OR_UNAVAILABLE[site_lower])

        if "multilingual" in lang_std.lower():
            row_flags.append("UNSPECIFIED_LANGUAGE")

        if env_std == "Web/mWeb":
            row_flags.append("WEB_MWEB_CONFLATED")

        reach = float(row["reach_m"])
        floor = float(row["floor_cpm_inr"])
        if reach <= 0 or floor <= 0:
            row_flags.append("INVALID_NUMERIC")

        cleaned_rows.append({
            "row": row["row"].strip(),
            "site_or_app": site,
            "platform": platform_std,
            "environment": env_std,
            "media_type": row["media_type"].strip(),
            "reach_m": row["reach_m"].strip(),
            "floor_cpm_inr": row["floor_cpm_inr"].strip(),
            "language": lang_std,
            "flags": "|".join(row_flags) if row_flags else "OK",
        })

    return cleaned_rows, warnings


def detect_potential_duplicates(rows: list[dict[str, str]]) -> list[str]:
    """Identify same-publisher groups and likely duplicate feeds."""
    findings: list[str] = []
    groups: dict[str, list[dict[str, str]]] = defaultdict(list)

    for row in rows:
        groups[publisher_key(row["site_or_app"])].append(row)

    for key, items in groups.items():
        if len(items) > 1:
            platforms = {item["platform"] for item in items}
            row_ids = [f"Row {i['row']} ({i['site_or_app']}, {i['platform']}, {i['media_type']})" for i in items]
            kind = (
                "POTENTIAL_DUPLICATE_OR_SEPARATE_PLACEMENT"
                if len(platforms) == 1
                else "SAME_PUBLISHER_CROSS_ENV"
            )
            findings.append(f"{kind} [{key}]: " + " | ".join(row_ids))

    # Fuzzy check across distinct keys in case naming diverges further
    names = [(r["row"], r["site_or_app"], publisher_key(r["site_or_app"])) for r in rows]
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            if names[i][2] == names[j][2]:
                continue
            ratio = difflib.SequenceMatcher(None, names[i][2], names[j][2]).ratio()
            if ratio >= 0.80:
                findings.append(
                    f"FUZZY_MATCH ({ratio:.2f}): Row {names[i][0]} ({names[i][1]}) <-> Row {names[j][0]} ({names[j][1]})"
                )

    return findings


def validate_audience_split(
    audience_rows: list[dict[str, str]], inventory_sites: set[str]
) -> list[str]:
    """Check dimension totals == 100% and verify entity exists in inventory."""
    issues: list[str] = []
    totals: dict[tuple[str, str], float] = defaultdict(float)

    for row in audience_rows:
        site = row["site_or_app"].strip()
        dim = row["dimension"].strip()
        totals[(site, dim)] += float(row["percentage"])

    checked_sites = {site for site, _ in totals}
    for site in sorted(checked_sites):
        if site.lower() not in inventory_sites:
            issues.append(f"ORPHANED_AUDIENCE_ENTITY: '{site}' is not present in the inventory dataset.")

    for (site, dim), total in sorted(totals.items()):
        if abs(total - 100.0) > 1e-6:
            issues.append(
                f"INVALID_SPLIT_SUM: {site} / {dim} sums to {total:.1f}% (expected 100%; may result from rounding or export error)."
            )

    return issues


def run_self_tests() -> None:
    """Run lightweight assertions to verify core cleaning and validation logic."""
    assert normalize_languages("Telugu, Tamil, + Hindi") == "Telugu, Tamil, Hindi"
    assert publisher_key("Way2News - Short News App") == "way2news"
    assert publisher_key("Dainik Bhaskar") == "bhaskar"
    assert publisher_key("bhaskar.com") == "bhaskar"

    sample_aud = [
        {"site_or_app": "tv9hindi.com", "dimension": "Income", "percentage": "60"},
        {"site_or_app": "tv9hindi.com", "dimension": "Income", "percentage": "41"},
    ]
    aud_issues = validate_audience_split(sample_aud, {"bhaskar.com"})
    assert len(aud_issues) == 2
    assert any("ORPHANED_AUDIENCE_ENTITY" in x for x in aud_issues)
    assert any("101.0%" in x for x in aud_issues)
    print("All self-tests passed.")


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate and clean SpendOptix sample data.")
    parser.add_argument("--inventory", default="data/original_inventory.csv", help="Path to inventory CSV")
    parser.add_argument("--audience", default="data/original_audience_split.csv", help="Path to audience CSV")
    parser.add_argument("--out", default="", help="Optional path to write script-normalized CSV")
    parser.add_argument("--test", action="store_true", help="Run built-in unit tests and exit")
    args = parser.parse_args()

    if args.test:
        run_self_tests()
        return

    with open(args.inventory, newline="", encoding="utf-8") as f:
        inv_rows = list(csv.DictReader(f))
    with open(args.audience, newline="", encoding="utf-8") as f:
        aud_rows = list(csv.DictReader(f))

    cleaned, inv_warnings = clean_and_validate_inventory(inv_rows)
    duplicates = detect_potential_duplicates(cleaned)
    inv_sites = {r["site_or_app"].lower() for r in cleaned}
    aud_issues = validate_audience_split(aud_rows, inv_sites)

    print(f"Loaded {len(inv_rows)} inventory rows and {len(aud_rows)} audience split rows.\n")
    print("=== INVENTORY WARNINGS ===")
    for w in inv_warnings:
        print(" -", w)
    print("\n=== FLAGGED ROWS ===")
    for r in cleaned:
        if r["flags"] != "OK":
            print(f" - Row {r['row']} ({r['site_or_app']}): {r['flags']}")
    print("\n=== PUBLISHER GROUPING & DUPLICATE CHECK ===")
    for d in duplicates:
        print(" -", d)
    print("\n=== AUDIENCE SPLIT VALIDATION ===")
    for a in aud_issues:
        print(" -", a)

    if args.out:
        out_path = Path(args.out)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        with open(out_path, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=list(cleaned[0].keys()))
            writer.writeheader()
            writer.writerows(cleaned)
        print(f"\nWrote normalized CSV to {out_path}")


if __name__ == "__main__":
    main()
