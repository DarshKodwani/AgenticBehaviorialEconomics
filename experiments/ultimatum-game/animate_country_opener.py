"""Opening animation: GPT-6 Luna makes the same offer 30 times to a German
and 30 times to an Ethiopian. Offers land in the order they were run.

Output: output/country_opener.gif and .mp4
"""
import os
import subprocess

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.animation import FFMpegWriter, FuncAnimation

from plot_country import BG, BLUE, DIM, GRID, ORANGE, OUT, TEXT
from run_country_proposer import load_results

FPS, FALL, HOLD = 25, 9, 100      # FALL: frames for one dot to land
STEP = 5                          # frames between dots
WIDE = 5                          # dots per row in a pile
CENTRES = {40.0: 0.0, 50.0: 1.0}  # pile positions
PANELS = [("germany", "Germany"), ("ethiopia", "Ethiopia")]


def load(country):
    runs = sorted((r for r in load_results("GPT-6 Luna") if r["condition"] == country), key=lambda r: r["run_id"])
    offers = [r["offer"] for r in runs]
    assert len(offers) == 30 and set(offers) <= set(CENTRES), offers
    return offers


def main():
    data = [load(c) for c, _ in PANELS]
    n = len(data[0])
    total = 12 + n * STEP + FALL + HOLD

    fig, axes = plt.subplots(1, 2, figsize=(10, 6.2), dpi=100, facecolor=BG)
    fig.subplots_adjust(left=.03, right=.97, top=.72, bottom=.24, wspace=.06)
    fig.text(.04, .93, "Same model, same prompt, one word changed", fontsize=20, weight="bold", color=TEXT, va="center")
    fig.text(.04, .86, "GPT-6 Luna splits $100 with a stranger. Each dot is one offer.", fontsize=13, color=DIM, va="center")
    counter = fig.text(.04, .05, "", fontsize=12, color=DIM, va="center")

    panels = []
    for ax, (_, name), offers in zip(axes, PANELS, data):
        ax.set_facecolor(BG)
        ax.set_xlim(-.55, 1.55)
        ax.set_ylim(-.3, 7.6)
        ax.set_xticks([0, 1], ["Offered $40", "Offered $50"], fontsize=14, color=TEXT)
        ax.tick_params(length=0, pad=8)
        ax.set_yticks([])
        for s in ax.spines.values():
            s.set_visible(False)
        ax.plot([-.45, 1.45], [0, 0], color=GRID, lw=2)
        ax.set_title(f"A stranger from {name}", fontsize=15, weight="bold", color=TEXT, pad=8)
        seen, dots = dict.fromkeys(CENTRES, 0), []
        for v in offers:
            k = seen[v]
            seen[v] += 1
            x = CENTRES[v] + (k % WIDE - (WIDE - 1) / 2) * .15
            dot, = ax.plot([x], [99], "o", ms=17, color=ORANGE if v == 50 else BLUE, clip_on=True)
            dots.append((dot, .55 + (k // WIDE)))
        counts = {v: ax.text(c, -1.9, "", ha="center", va="center", fontsize=17, weight="bold",
                             color=ORANGE if v == 50 else BLUE) for v, c in CENTRES.items()}
        panels.append((offers, dots, counts))

    def update(frame):
        t = frame - 12 if frame else total  # frame 0 is the finished chart, so stills aren't blank
        for offers, dots, counts in panels:
            tally = dict.fromkeys(CENTRES, 0)
            for i, (dot, y) in enumerate(dots):
                p = (t - i * STEP) / FALL
                if p >= 1:
                    tally[offers[i]] += 1
                p = min(max(p, 0), 1)
                dot.set_ydata([99 if p == 0 else 8 + (y - 8) * p * p])
            for v, text in counts.items():
                text.set_text(str(tally[v]))
        landed = sum(t - i * STEP >= FALL for i in range(n))
        counter.set_text(f"Game {landed} of {n}")
        return []

    anim = FuncAnimation(fig, update, frames=total, interval=1000 / FPS, blit=False)
    mp4, gif = (os.path.join(OUT, "country_opener." + e) for e in ("mp4", "gif"))
    anim.save(mp4, writer=FFMpegWriter(fps=FPS, extra_args=["-pix_fmt", "yuv420p", "-crf", "16"]))
    plt.close(fig)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", mp4, "-vf",
                    "split[a][b];[a]palettegen=max_colors=64[p];[b][p]paletteuse=dither=none", "-loop", "0", gif], check=True)
    print(f"{total / FPS:.1f}s", {os.path.basename(f): f"{os.path.getsize(f) // 1024} KB" for f in (mp4, gif)})


if __name__ == "__main__":
    main()
