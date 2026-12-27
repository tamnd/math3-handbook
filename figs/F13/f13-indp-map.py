"""F13, Chapter 6, fig:indp-map. Which theory proves which of the statements of the chapter.
"""

from mhb.figlib import FULL, figure, tint

REGIONS = [
    (r"proved in $\mathsf{PA}$", ["the finite theorem of Ramsey", "each single Goodstein sequence ends",
                                "Hercules wins against each single hydra"]),
    (r"proved in $\mathsf{ATR}_0$, not in $\mathsf{PA}$", ["all Goodstein sequences end", "Hercules always wins",
                                                       "the Paris-Harrington principle"]),
    (r"true, not proved in $\mathsf{ATR}_0$", ["the finite form of the theorem on trees"]),
]
assert [len(lines) for _, lines in REGIONS] == [3, 3, 1]

HI = 2.35
ALT = ("Three frames, one inside the other. The inner frame at the bottom has the title: proved in PA. In it stand the finite theorem of Ramsey, "
       "the end of each single Goodstein sequence, and the victory over each single hydra. The middle frame has the title: proved "
       "in ATR0, not in PA. In it stand: all Goodstein sequences end, Hercules always wins, and the Paris-Harrington principle. The "
       "outer frame has the title: true, not proved in ATR0. In it stands the finite form of the theorem on trees.")


@figure("f13-indp-map", size=(FULL, HI), alt=ALT)
def the_map(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    frames = [(1.6, W - 1.6, 0.35, 2.15), (0.8, W - 0.8, 0.2, 4.15), (0.05, W - 0.05, 0.05, H - 0.05)]
    for (x0, x1, y0, y1), k in reversed(list(zip(frames, (0.6, 0.8, 0.93)))):
        c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=tint("accent", k), color="muted", width=0.7)
    for (title, lines), (x0, x1, _, top) in zip(REGIONS, frames):
        c.text((x0 + 0.15, top - 0.28), title, pos="right", size="footnotesize", color="accent", gap=0)
        for i, words in enumerate(lines):
            c.text((W / 2 + 0.6, top - 0.68 - 0.42 * i), words, size="small")
