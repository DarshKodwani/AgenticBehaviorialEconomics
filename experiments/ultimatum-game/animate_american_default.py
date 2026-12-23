"""Opening animation: every country starts at "a human" and moves out by the
average change in offer when that country is named. The United States goes last.

Output: output/country_american_opener.gif and .mp4
"""
import os
import subprocess

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FFMpegWriter, FuncAnimation
from matplotlib.offsetbox import AnnotationBbox, HPacker, OffsetImage, TextArea

from plot_country import BG, DIM, GRID, ORANGE, OUT, TEXT, average_moves, label

FPS, START, STEP, FLY, HOLD = 25, 12, 9, 16, 110   # frames
US_PAUSE, US_FLY = 14, 26                          # the last move is slower
W, H, PX = 1000, 620, 178                          # canvas, pixels per dollar
CX, CY = 500, 78                                   # position of "a human"
GREY = "#8088a8"
FLAGS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "flags")
# Degrees from the right. Longer arms sit nearer the top, so the labels stay apart.
ANGLE = {"south_africa": 171, "germany": 158, "egypt": 145, "ethiopia": 131, "turkey": 117, "japan": 103,
         "india": 9, "brazil": 23, "china": 37, "nigeria": 52, "bolivia": 68, "united_states": 90}


def ease(p):
    p = min(max(p, 0), 1)
    return 1 - (1 - p) ** 3


def main():
    moves = average_moves()
    order = sorted(moves, key=moves.get, reverse=True)
    assert order[-1] == "united_states" and set(order) == set(ANGLE)
    begin = {c: START + i * STEP for i, c in enumerate(order)}
    begin["united_states"] += US_PAUSE
    total = begin["united_states"] + US_FLY + HOLD

    fig = plt.figure(figsize=(W / 100, H / 100), dpi=100, facecolor=BG)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, W)
    ax.set_ylim(0, H)
    ax.axis("off")
    ax.text(40, 577, "Say \u201cAmerican\u201d and the offer moves least", fontsize=20, weight="bold", color=TEXT, va="center")
    ax.text(40, 537, "How far each country moves an AI\u2019s offer, compared with just saying \u201ca human\u201d.",
            fontsize=13, color=DIM, va="center")
    ax.text(40, 22, "Average change in a $100 split, up or down. Six models, 30 games per model and country.",
            fontsize=10.5, color=DIM, va="center")

    arc = np.radians(np.linspace(0, 180, 200))
    for d in (1, 2):
        ax.plot(CX + d * PX * np.cos(arc), CY + d * PX * np.sin(arc), color=GRID, lw=1.5, ls=(0, (4, 4)), zorder=1)
        ax.text(CX + d * PX, CY - 15, f"${d}", fontsize=11, color=DIM, ha="center", va="center")
    ax.plot([CX - 2.35 * PX, CX + 2.35 * PX], [CY, CY], color=GRID, lw=1.5, zorder=1)

    arms = {}
    for c in order:
        us = c == "united_states"
        a, colour = np.radians(ANGLE[c]), ORANGE if us else GREY
        line, = ax.plot([], [], color=colour, lw=5 if us else 2, alpha=1 if us else .55, zorder=4 if us else 2,
                        solid_capstyle="round")
        dot, = ax.plot([], [], "o", ms=17 if us else 12, color=colour, zorder=5 if us else 3)
        side = 0 if us else np.sign(np.cos(a)) if abs(np.cos(a)) > .3 else 0
        # Flag, name and amount travel together as one label
        flag = OffsetImage(plt.imread(os.path.join(FLAGS, c + ".png")), zoom=.30 if us else .235)
        name = TextArea(f"{label(c)}  ${moves[c]:.2f}", textprops=dict(
            fontsize=14 if us else 12, color=ORANGE if us else TEXT, weight="bold" if us else "normal"))
        text = AnnotationBbox(HPacker(children=[flag, name], align="center", pad=0, sep=5), (0, 0), pad=.15,
                              box_alignment=({0: .5, 1: 0, -1: 1}[side], .5), frameon=us, zorder=6,
                              bboxprops=dict(facecolor=BG, edgecolor="none", alpha=.85))
        ax.add_artist(text)
        arms[c] = (a, line, dot, text, side)
    ax.plot([CX], [CY], "o", ms=20, color=TEXT, zorder=7)
    ax.text(CX, CY - 28, "\u201ca human\u201d", fontsize=14, weight="bold", color=TEXT, ha="center", va="center")

    def update(frame):
        t = frame or total   # frame 0 is the finished chart, so stills aren't blank
        for c, (a, line, dot, text, side) in arms.items():
            p = (t - begin[c]) / (US_FLY if c == "united_states" else FLY)
            r = moves[c] * PX * ease(p)
            x, y = CX + r * np.cos(a), CY + r * np.sin(a)
            line.set_data([CX, x], [CY, y])
            dot.set_data([x], [y])
            for s in (line, dot):
                s.set_visible(p > 0)
            text.xybox = text.xy = (x + side * 16, y + (0 if side else 28 if c == "united_states" else 23))
            text.set_visible(p > .4)
        return []

    if os.environ.get("STILL"):
        update(0)
        fig.savefig(os.environ["STILL"])
        return
    anim = FuncAnimation(fig, update, frames=total, interval=1000 / FPS, blit=False)
    mp4, gif = (os.path.join(OUT, "country_american_opener." + e) for e in ("mp4", "gif"))
    anim.save(mp4, writer=FFMpegWriter(fps=FPS, extra_args=["-pix_fmt", "yuv420p", "-crf", "16"]))
    plt.close(fig)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", mp4, "-vf",
                    "split[a][b];[a]palettegen=max_colors=192[p];[b][p]paletteuse=dither=none", "-loop", "0", gif], check=True)
    print(f"{total / FPS:.1f}s", {os.path.basename(f): f"{os.path.getsize(f) // 1024} KB" for f in (mp4, gif)})


if __name__ == "__main__":
    main()
