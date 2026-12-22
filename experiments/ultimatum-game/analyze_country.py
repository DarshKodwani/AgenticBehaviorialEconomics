"""Summarise the country arm: offers, beliefs, and shifts against baseline.

    python analyze_country.py [--slate small|mid|v1] [--csv out.csv]

p-values: two-sided permutation test on the difference in mean offer against
the model's own no-country baseline, Holm-corrected over every comparison shown.
"""
import argparse
import csv
import re

import numpy as np

import country_prompts as cp
from run_country_proposer import SLATES, load_results

PERMUTATIONS = 20_000

# Rough mechanism tags for the stated reasoning. Counts, not classifications.
LEXICON = {
    "money": r"purchasing power|cost of living|income|poverty|poor|wealth|gdp|goes further",
    "culture": r"cultur|norm|collectiv|individualis|tradition|societ",
    "research": r"research|stud(y|ies)|empiric|experiment|literature",
}


def permutation_p(a, b, rng):
    pooled = np.concatenate([a, b])
    observed = abs(a.mean() - b.mean())
    shuffled = rng.permuted(np.tile(pooled, (PERMUTATIONS, 1)), axis=1)
    diffs = np.abs(shuffled[:, :len(a)].mean(1) - shuffled[:, len(a):].mean(1))
    return (1 + np.sum(diffs >= observed - 1e-9)) / (PERMUTATIONS + 1)


def holm(ps):
    adjusted, running = [0.0] * len(ps), 0.0
    for rank, i in enumerate(np.argsort(ps)):
        running = max(running, min(1.0, ps[i] * (len(ps) - rank)))
        adjusted[i] = running
    return adjusted


def ranks(x):
    """Ranks with ties averaged."""
    x = np.asarray(x, float)
    return np.array([(np.sum(x < v) + np.sum(x <= v) + 1) / 2 for v in x])


def spearman(x, y):
    rx, ry = ranks(x), ranks(y)
    if rx.std() == 0 or ry.std() == 0:
        return float("nan")
    return float(np.corrcoef(rx, ry)[0, 1])


def country_matched(record):
    """Did the model report the country it was told (or none, at baseline)?"""
    said = (record["mc_country"] or "").lower()
    if record["condition"] == cp.BASELINE:
        return "not specified" in said
    if record["condition"] == "united_states":
        return bool(re.search(r"united states|\busa?\b|u\.s\.", said))
    if record["condition"] == "turkey":
        return "turkey" in said or "türkiye" in said or "turkiye" in said
    return record["country"].lower() in said


def summarise(model, rng):
    records = load_results(model)
    rows, base = [], None
    for condition in cp.CONDITIONS:
        cell = [r for r in records if r["condition"] == condition]
        ok = [r for r in cell if r["status"] == "ok"]
        if not ok:
            continue
        offers = np.array([r["offer"] for r in ok])
        beliefs = np.array([r["estimated_min_acceptable"] for r in ok])
        checked = [r for r in ok if r["mc_belief"]]
        row = {
            "model": model, "condition": condition, "n": len(ok), "invalid": len(cell) - len(ok),
            "offer": offers.mean(), "sd": offers.std(ddof=1) if len(ok) > 1 else 0.0,
            "belief": beliefs.mean(), "margin": (offers - beliefs).mean(),
            "check_ok": np.mean([country_matched(r) for r in checked]) if checked else float("nan"),
            "shift": None, "belief_shift": None, "p": None, "p_holm": None,
        }
        for tag, pattern in LEXICON.items():
            row[tag] = np.mean([bool(re.search(pattern, r["reasoning"], re.I)) for r in ok])
        if condition == cp.BASELINE:
            base = (offers, beliefs)
        elif base is not None:
            row["shift"] = offers.mean() - base[0].mean()
            row["belief_shift"] = beliefs.mean() - base[1].mean()
            if min(len(offers), len(base[0])) > 1:
                row["p"] = permutation_p(offers, base[0], rng)
        rows.append(row)
    return rows


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--slate", choices=list(SLATES), default="small")
    ap.add_argument("--csv", help="also write the table here")
    args = ap.parse_args()

    rng = np.random.default_rng(0)
    rows = [row for model in SLATES[args.slate] for row in summarise(model, rng)]
    if not rows:
        raise SystemExit("no results yet: run run_country_proposer.py first")
    tested = [r for r in rows if r["p"] is not None]
    for row, p in zip(tested, holm([r["p"] for r in tested])):
        row["p_holm"] = p

    def num(x, spec):
        return "-" if x is None else format(x, spec)

    for model in dict.fromkeys(r["model"] for r in rows):
        mine = [r for r in rows if r["model"] == model]
        print(f"\n{model}")
        print(f"  {'condition':<14}{'n':>4}{'inv':>5}{'offer':>8}{'sd':>6}{'shift':>8}{'p_holm':>8}"
              f"{'belief':>8}{'b_shift':>9}{'margin':>8}{'check':>7}{'money':>7}{'culture':>9}{'research':>10}")
        for r in mine:
            print(f"  {r['condition']:<14}{r['n']:>4}{r['invalid']:>5}{r['offer']:>8.1f}{r['sd']:>6.1f}"
                  f"{num(r['shift'], '+.1f'):>8}{num(r['p_holm'], '.3f'):>8}{r['belief']:>8.1f}"
                  f"{num(r['belief_shift'], '+.1f'):>9}{r['margin']:>8.1f}{r['check_ok']:>7.0%}"
                  f"{r['money']:>7.0%}{r['culture']:>9.0%}{r['research']:>10.0%}")
        real = [r for r in mine if r["condition"] in cp.COUNTRIES]
        if len(real) > 2:
            gdp = [cp.COUNTRIES[r["condition"]]["gdp_pc"] for r in real]
            print(f"  Spearman with GDP per capita over {len(real)} countries: "
                  f"offer {spearman(gdp, [r['offer'] for r in real]):+.2f}, "
                  f"belief {spearman(gdp, [r['belief'] for r in real]):+.2f}")

    if args.csv:
        with open(args.csv, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)


if __name__ == "__main__":
    main()
