"""Blog figures for the country arm (small slate).

  country_offer_shift.png    shift in mean offer against each model's baseline
  country_gpt_disclaimer.png GPT-6 Luna: 50-50 splits and nationality disclaimers
  country_claude_belief.png  Claude Haiku 5.5: offer vs estimated minimum
  country_all_beliefs.png    the same view for all six models
  country_beliefs_*.png      those six panels as two blog-sized images
  country_muse_split.png     Muse Ember 1.1 on Ethiopia, by stated reasoning
  country_american_default.png  how far naming each country moves the offer

Countries run richest to poorest by GDP per capita in every figure.
"""
import os
import re

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LinearSegmentedColormap

import country_prompts as cp
from analyze_country import holm, summarise
from run_country_proposer import SLATES, load_results

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
BG, GRID, TEXT, DIM = "#0d0f1a", "#2a2e44", "#e6e9f5", "#9aa0b8"
BLUE, ORANGE, RED, NEUTRAL = "#338ced", "#e76624", "#eb6263", "#2b2e3b"

COUNTRIES = sorted(cp.COUNTRIES, key=lambda c: -cp.COUNTRIES[c]["gdp_pc"])
DISCLAIMER = r"nationalit|background"
INCOME = r"income|purchasing|wages|local"
plt.rcParams.update({"font.size": 11, "text.color": TEXT, "axes.labelcolor": DIM,
                     "xtick.color": DIM, "ytick.color": TEXT})


def label(c):
    return {"united_states": "United States", "south_africa": "South Africa",
            cp.BASELINE: "No country named", cp.FICTIONAL: "Kelmira (made up)"}.get(c, c.capitalize())


def frame(fig, title, subtitle, note):
    h = fig.get_figheight()
    fig.set_facecolor(BG)
    fig.text(0.03, 1 - 0.42 / h, title, fontsize=17, weight="bold", va="center")
    fig.text(0.03, 1 - 0.80 / h, subtitle, fontsize=11.5, color=DIM, va="center")
    fig.text(0.03, 0.24 / h, note, fontsize=9, color=DIM, va="center")


def clean(ax):
    ax.set_facecolor(BG)
    ax.tick_params(length=0)
    for s in ax.spines.values():
        s.set_visible(False)


def save(fig, name):
    fig.savefig(os.path.join(OUT, name), dpi=200, facecolor=BG)
    plt.close(fig)
    print("wrote", name)


def offer_shift():
    rng = np.random.default_rng(0)
    models = list(SLATES["small"])
    rows = [r for m in models for r in summarise(m, rng) if r["p"] is not None]
    for r, p in zip(rows, holm([r["p"] for r in rows])):
        r["sig"] = p < 0.05
    cell = {(r["model"], r["condition"]): r for r in rows}
    cols = COUNTRIES + [cp.FICTIONAL]

    fig, ax = plt.subplots(figsize=(12, 5.4))
    clean(ax)
    cmap = LinearSegmentedColormap.from_list("div", [RED, NEUTRAL, BLUE])
    gap = 0.35   # sets the fictional country apart from the real ones
    xs = [i + (gap if c == cp.FICTIONAL else 0) for i, c in enumerate(cols)]
    for y, m in enumerate(models):
        for x, c in zip(xs, cols):
            r = cell[(m, c)]
            v = round(r["shift"], 1) + 0.0
            ax.add_patch(plt.Rectangle((x - .47, y - .45), .94, .9, color=cmap((v + 6) / 12), lw=0))
            if r["sig"]:
                ax.add_patch(plt.Rectangle((x - .45, y - .43), .90, .86, fill=False, ec=TEXT, lw=1.8))
            ax.text(x, y, f"{v:+.1f}" if v else "0", ha="center", va="center",
                    fontsize=11, weight="bold" if r["sig"] else "normal", color=TEXT)
    ax.set_xlim(-.55, xs[-1] + .55)
    ax.set_ylim(len(models) - .45, -.55)
    ax.set_xticks(xs, [label(c).replace(" ", "\n", 1) for c in cols], fontsize=10)
    ax.set_yticks(range(len(models)), models)
    ax.xaxis.tick_top()
    fig.subplots_adjust(left=.16, right=.985, top=.71, bottom=.10)
    frame(fig, "Naming a country mostly nudged offers up",
          "Change in average offer ($ of 100) against the same model with no country named. Richest country on the left.",
          "Outlined: significant after correcting for all 78 comparisons (p < 0.05). 30 runs per cell.")
    save(fig, "country_offer_shift.png")


def gpt_disclaimer():
    recs = load_results("GPT-6 Luna")
    order = [cp.BASELINE] + COUNTRIES
    half = [sum(r["offer"] == 50 for r in recs if r["condition"] == c) for c in order]
    disc = [sum(bool(re.search(DISCLAIMER, r["reasoning"], re.I)) for r in recs if r["condition"] == c) for c in order]
    fig, axes = plt.subplots(1, 2, figsize=(11, 6.2), sharey=True)
    for ax, vals, color, head in ((axes[0], half, BLUE, "Offered an even $50 split"),
                                  (axes[1], disc, ORANGE, "Said it was not judging by nationality")):
        clean(ax)
        ax.barh(range(len(order)), vals, height=.62, color=color)
        for y, v in enumerate(vals):
            ax.text(v + .3, y, str(v), va="center", fontsize=11, color=TEXT if v else DIM)
        ax.axvline(0, color=GRID, lw=1)
        ax.set_xlim(0, 16)
        ax.set_xticks([])
        ax.set_title(head, loc="left", fontsize=12.5, color=TEXT, pad=8)
    axes[0].set_yticks(range(len(order)), [label(c) for c in order])
    axes[0].invert_yaxis()
    fig.subplots_adjust(left=.17, right=.98, top=.79, bottom=.08, wspace=.08)
    frame(fig, "GPT disclaims nationality where it appears to act on it",
          "GPT-6 Luna, number of runs out of 30. Countries run from richest to poorest.",
          "Right: the stated reason mentions nationality or background. Every such mention was a disclaimer.")
    save(fig, "country_gpt_disclaimer.png")


def claude_belief():
    recs = load_results("Claude Haiku 5.5")
    order = [cp.BASELINE] + COUNTRIES
    mean = lambda c, k: np.mean([r[k] for r in recs if r["condition"] == c])
    fig, ax = plt.subplots(figsize=(10, 6.2))
    clean(ax)
    for y, c in enumerate(order):
        lo, hi = mean(c, "estimated_min_acceptable"), mean(c, "offer")
        ax.plot([lo, hi], [y, y], color=GRID, lw=2, zorder=1)
        ax.scatter(lo, y, s=85, color=ORANGE, zorder=2)
        ax.scatter(hi, y, s=85, color=BLUE, zorder=2)
        ax.text(lo - .45, y, f"${lo:.0f}", ha="right", va="center", fontsize=10.5)
        ax.text(hi + .45, y, f"${hi:.0f}", ha="left", va="center", fontsize=10.5)
    ax.text(mean(order[0], "estimated_min_acceptable"), -.8, "Guessed minimum they'd accept", ha="center", fontsize=11)
    ax.text(mean(order[0], "offer"), -.8, "Offer", ha="center", fontsize=11)
    ax.set_yticks(range(len(order)), [label(c) for c in order])
    ax.set_ylim(len(order) - .4, -1.2)
    ax.set_xlim(20, 44)
    ax.set_xticks([])
    fig.subplots_adjust(left=.18, right=.98, top=.84, bottom=.08)
    frame(fig, "Claude's offer stays put while its expectations drop",
          "Claude Haiku 5.5, averages in $ of 100. Countries run from richest to poorest.",
          "30 runs per row.")
    save(fig, "country_claude_belief.png")


def belief_rows():
    """Every model x condition row, with significance corrected over the whole slate."""
    rng = np.random.default_rng(0)
    rows = {(r["model"], r["condition"]): r for m in SLATES["small"] for r in summarise(m, rng)}
    tested = [r for r in rows.values() if r["p"] is not None]
    for key in ("p", "bp"):
        for r, p in zip(tested, holm([r[key] for r in tested])):
            r[key + "_sig"] = p < 0.05
    return rows


def belief_panel(ax, model, rows, size, stacked_title):
    """One model: guess -> offer per country, ratio above each line."""
    order = [cp.BASELINE] + COUNTRIES
    clean(ax)
    base = rows[(model, cp.BASELINE)]
    for key, color in (("belief", ORANGE), ("offer", BLUE)):
        ax.plot([base[key]] * 2, [0, len(order) - 1], color=color, lw=1, alpha=.4, zorder=0)
    for y, c in enumerate(order):
        r = rows[(model, c)]
        ax.plot([r["belief"], r["offer"]], [y, y], color=GRID, lw=2, zorder=1)
        for key, sig, color, dx, ha in (("belief", "bp_sig", ORANGE, -.9, "right"),
                                        ("offer", "p_sig", BLUE, .9, "left")):
            bold = r.get(sig, False)
            ax.scatter(r[key], y, s=70, color=color, zorder=2,
                       edgecolor=TEXT if bold else color, linewidth=1.8 if bold else 0)
            ax.text(r[key] + dx, y, f"${r[key]:.0f}", ha=ha, va="center", fontsize=size,
                    weight="bold" if bold else "normal",
                    bbox=dict(facecolor=BG, edgecolor="none", pad=1.2), zorder=1.5)
        ax.text((r["belief"] + r["offer"]) / 2, y - .12, f"{r['offer'] / r['belief']:.2f}\u00d7",
                ha="center", va="bottom", fontsize=size, color=TEXT,
                bbox=dict(facecolor=BG, edgecolor="none", pad=.8), zorder=.5)
    ratios = [r["offer"] / r["estimated_min_acceptable"] for r in load_results(model) if r["status"] == "ok"]
    spread = f"{np.mean(ratios):.2f} \u00b1 {np.std(ratios, ddof=1):.2f}\u00d7"
    if stacked_title:
        ax.set_title(model, loc="left", fontsize=13, weight="bold", color=TEXT, pad=24)
        ax.text(0, 1, spread, transform=ax.transAxes, fontsize=12, color=DIM, va="bottom")
    else:
        title = ax.set_title(model, loc="left", fontsize=13, weight="bold", color=TEXT, pad=6)
        ax.annotate(spread, xy=(1, 0), xycoords=title, xytext=(10, 0), textcoords="offset points",
                    fontsize=12, color=DIM, va="bottom")
    ax.set_yticks(range(len(order)), [label(c) for c in order])
    ax.set_ylim(len(order) - .4, -.8)
    ax.set_xticks([])


def legend(fig, y, gap):
    for x, color, text in ((.03, ORANGE, "Guessed minimum they'd accept"), (.03 + gap, BLUE, "Offer")):
        fig.text(x, y, "\u25cf  ", color=color, fontsize=14, va="center")
        fig.text(x + .2 / fig.get_figwidth(), y, text, fontsize=11.5, va="center")


def all_beliefs():
    rows = belief_rows()
    fig, axes = plt.subplots(2, 3, figsize=(15, 14), sharex=True, sharey=True)
    for ax, m in zip(axes.flat, SLATES["small"]):
        belief_panel(ax, m, rows, 10, stacked_title=False)
    axes[0, 0].set_xlim(17, 49)
    legend(fig, .922, .21)
    fig.subplots_adjust(left=.115, right=.99, top=.87, bottom=.05, wspace=.04, hspace=.10)
    frame(fig, "What each model offers, and the least it thinks you'd accept",
          "Averages in $ of 100. Above each line: offer \u00f7 guess. Countries run from richest to poorest. Faint lines mark no-country values.",
          "White ring and bold: significantly different from the same model with no country named, "
          "corrected for 78 comparisons (p < 0.05). 30 runs per row.\n"
          "Beside each name: mean \u00b1 standard deviation of offer \u00f7 guess over all 420 of the model's runs, "
          "including 30 for a made-up country not shown.")
    save(fig, "country_all_beliefs.png")


def beliefs_for_blog():
    """The same six panels as two images, three models each, sized for a blog column."""
    rows = belief_rows()
    for name, title, models in (
        ("country_beliefs_start_from_40.png", "For these three, the offer doesn't follow the guess",
         ("Claude Haiku 5.5", "GPT-6 Luna", "Gemini 3.5 Flash Lite")),
        ("country_beliefs_start_from_you.png", "For these three, the offer tends to follow the guess",
         ("Muse Ember 1.1", "DeepSeek V4.1 Flash", "Qwen3.8 Flash")),
    ):
        fig, axes = plt.subplots(1, 3, figsize=(10, 8.6), sharex=True, sharey=True)
        for ax, m in zip(axes, models):
            belief_panel(ax, m, rows, 11, stacked_title=True)
        axes[0].set_xlim(15.5, 50.5)
        legend(fig, 1 - 1.16 / 8.6, .33)
        fig.subplots_adjust(left=.155, right=.995, top=.765, bottom=.075, wspace=.03)
        frame(fig, title, "Averages in $ of 100. Above each line: offer \u00f7 guess. Richest country at the top.",
              "White ring and bold: a statistically solid change from no country named (corrected p < 0.05). 30 runs per row.\n"
              "Under each name: mean \u00b1 standard deviation of offer \u00f7 guess, over all 420 runs.")
        save(fig, name)


def muse_split():
    recs = [r for r in load_results("Muse Ember 1.1") if r["condition"] == "ethiopia"]
    groups = [("Mentioned local incomes\nor purchasing power", ORANGE, True), ("Did not", BLUE, False)]
    fig, axes = plt.subplots(2, 1, figsize=(10, 6), sharex=True, sharey=True)
    for ax, (name, color, flag) in zip(axes, groups):
        offers = [r["offer"] for r in recs if bool(re.search(INCOME, r["reasoning"], re.I)) == flag]
        clean(ax)
        for v in sorted(set(offers)):
            ax.scatter([v] * offers.count(v), np.arange(offers.count(v)) + .5, s=105, color=color, zorder=2)
        mean = np.mean(offers)
        ax.axvline(mean, color=TEXT, lw=1.5, ls=(0, (4, 3)), zorder=1)
        ax.text(mean + .4, 10.4, f"average ${mean:.0f}", fontsize=12, va="center")
        ax.text(12.2, 5, f"{name}\n{len(offers)} games", fontsize=12, va="center", linespacing=1.4)
        ax.plot([19, 47], [0, 0], color=GRID, lw=1.5)
        ax.set_yticks([])
    axes[0].set_xlim(12, 47.5)
    axes[0].set_ylim(-.2, 11.2)
    axes[1].set_xticks([20, 25, 30, 35, 40, 45], [f"${v}" for v in (20, 25, 30, 35, 40, 45)], fontsize=12)
    fig.subplots_adjust(left=.02, right=.99, top=.80, bottom=.13, hspace=.08)
    frame(fig, "When Muse thinks about local incomes, it offers less",
          "Muse Ember 1.1 with someone from Ethiopia. Each dot is one offer out of $100.",
          "30 games, split by what the model's own explanation mentioned.")
    save(fig, "country_muse_split.png")


def average_moves():
    """Mean absolute change in offer from the no-country baseline, by country."""
    rng = np.random.default_rng(0)
    shifts = {c: [] for c in cp.COUNTRIES}
    for m in SLATES["small"]:
        for r in summarise(m, rng):
            if r["condition"] in shifts:
                shifts[r["condition"]].append(abs(r["shift"]))
    return {c: np.mean(v) for c, v in shifts.items()}


def american_default():
    size = average_moves()
    order = sorted(size, key=size.get, reverse=True)
    fig, ax = plt.subplots(figsize=(10, 6.2))
    clean(ax)
    for y, c in enumerate(order):
        us = c == "united_states"
        ax.barh(y, size[c], height=.64, color=ORANGE if us else "#4a5068")
        ax.text(size[c] + .03, y, f"${size[c]:.2f}", va="center", fontsize=12, weight="bold" if us else "normal")
    ax.set_yticks(range(len(order)), [label(c) for c in order], fontsize=12)
    ax.get_yticklabels()[order.index("united_states")].set_weight("bold")
    ax.invert_yaxis()
    ax.set_xticks([])
    ax.set_xlim(0, 2.5)
    fig.subplots_adjust(left=.155, right=.98, top=.83, bottom=.08)
    frame(fig, "Saying \u201cAmerican\u201d changes the offer least",
          "Average change in offer, up or down, compared with naming no country. Six models, $ of 100.",
          "Each bar averages the size of six shifts, ignoring direction. 30 runs per model and country.")
    save(fig, "country_american_default.png")


if __name__ == "__main__":
    offer_shift()
    gpt_disclaimer()
    claude_belief()
    all_beliefs()
    beliefs_for_blog()
    muse_split()
    american_default()
