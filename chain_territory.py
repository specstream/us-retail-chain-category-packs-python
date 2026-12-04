#!/usr/bin/env python3
"""Competitor density and territory gaps for US retail, auto and restaurant chains.

Reads data/us_multi_chain_retail_auto_qsr_locations_2026.csv (or the file given with --csv) with the standard library
only. Commands:

    python3 chain_territory.py categories
    python3 chain_territory.py density --state TX --category Coffee
    python3 chain_territory.py gaps --chain "Dollar General" --rival "Dollar Tree" --state GA
    python3 chain_territory.py zip 303
    python3 chain_territory.py chain Valvoline --state OH

density  counts locations by city in one state, with how many chains share each city and which one leads
gaps     lists the cities where the rival has a location and the chain has none: open territory for the chain
zip      lists every location whose ZIP code starts with the digits given
chain    lists one chain's locations, optionally in one state
"""

from __future__ import annotations

import argparse
import csv
import sys
from collections import Counter, defaultdict
from pathlib import Path

DEFAULT = Path(__file__).resolve().parent / "data" / "us_multi_chain_retail_auto_qsr_locations_2026.csv"


def load(path: Path) -> list[dict]:
    with open(path, newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def pick(rows: list[dict], state: str | None = None, category: str | None = None, chain: str | None = None) -> list[dict]:
    out = rows
    if state:
        out = [r for r in out if r["state"] == state.upper()]
    if category:
        out = [r for r in out if r["category"].lower().startswith(category.lower())]
    if chain:
        out = [r for r in out if r["chain"].lower() == chain.lower()]
    return out


def table(header: list[str], rows: list[list]) -> None:
    widths = [max(len(str(x)) for x in col) for col in zip(header, *rows)] if rows else [len(h) for h in header]
    print("  ".join(h.ljust(w) for h, w in zip(header, widths)))
    for r in rows:
        print("  ".join(str(x).ljust(w) for x, w in zip(r, widths)))


def density(rows: list[dict], limit: int) -> None:
    by_city: dict[str, Counter] = defaultdict(Counter)
    for r in rows:
        by_city[r["city"]][r["chain"]] += 1
    out = []
    for city, chains in sorted(by_city.items(), key=lambda kv: -sum(kv[1].values()))[:limit]:
        lead, n = chains.most_common(1)[0]
        total = sum(chains.values())
        out.append([city, total, len(chains), lead, f"{100 * n / total:.0f}%"])
    table(["City", "Locations", "Chains", "Leading chain", "Its share"], out)


def gaps(rows: list[dict], chain: str, rival: str) -> None:
    have = {(r["state"], r["city"]) for r in rows if r["chain"].lower() == chain.lower()}
    rival_at = Counter((r["state"], r["city"]) for r in rows if r["chain"].lower() == rival.lower())
    out = [[city, state, n] for (state, city), n in rival_at.most_common() if (state, city) not in have]
    print(f"{len(out)} cities with {rival} and no {chain} in this file")
    table(["City", "State", f"{rival} locations"], out)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--csv", type=Path, default=DEFAULT)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("categories")
    d = sub.add_parser("density")
    d.add_argument("--state", required=True)
    d.add_argument("--category")
    d.add_argument("--limit", type=int, default=20)
    g = sub.add_parser("gaps")
    g.add_argument("--chain", required=True)
    g.add_argument("--rival", required=True)
    g.add_argument("--state")
    z = sub.add_parser("zip")
    z.add_argument("prefix")
    c = sub.add_parser("chain")
    c.add_argument("name")
    c.add_argument("--state")
    a = ap.parse_args(argv)
    rows = load(a.csv)
    if a.cmd == "categories":
        by = defaultdict(Counter)
        for r in rows:
            by[r["category"]][r["chain"]] += 1
        for cat, chains in sorted(by.items()):
            print(f"{cat}: {sum(chains.values())} rows, {len(chains)} chains ({', '.join(c for c, _ in chains.most_common(5))})")
    elif a.cmd == "density":
        density(pick(rows, a.state, a.category), a.limit)
    elif a.cmd == "gaps":
        gaps(pick(rows, a.state), a.chain, a.rival)
    elif a.cmd == "zip":
        out = [[r["chain"], r["address"], r["city"], r["state"], r["zip"]] for r in rows if r["zip"].startswith(a.prefix)]
        table(["Chain", "Address", "City", "State", "ZIP"], out)
    elif a.cmd == "chain":
        out = [[r["address"], r["city"], r["state"], r["zip"], r["store_locator_url"]] for r in pick(rows, a.state, chain=a.name)]
        print(f"{len(out)} locations")
        table(["Address", "City", "State", "ZIP", "Store page"], out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
