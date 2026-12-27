"""P5, Chapter 7, fig:cpty-typewriter. A part of the noisy typewriter, with the keys A to H.

Each key prints its own letter or the next one, each with the chance 1/2. The dark keys are every second key. The
program checks that no two dark keys can print the same letter, also in the full typewriter with 26 keys.
"""

from mhb.figlib import FULL, figure, tint

KEYS = "ABCDEFGH"
SAFE = range(0, 26, 2)
prints = {x: {x, (x + 1) % 26} for x in range(26)}
assert len(SAFE) == 13 and all(not prints[a] & prints[b] for a in SAFE for b in SAFE if a != b)
assert set().union(*(prints[a] for a in SAFE)) == set(range(26))

ALT = ("Two rows of squares with the letters A to H. From each key in the upper row an arrow goes down to the same "
       "letter in the lower row, and a second arrow goes to the next letter. The keys A, C, E and G and their arrows "
       "are dark. The arrows of two dark keys never meet. The second arrow of H is a short dashed piece, because the "
       "next letter is not drawn.")


@figure("p5-cpty-typewriter", size=(FULL, 1.75), alt=ALT)
def typewriter(c):
    s, top, low = 0.36, 2.1, 0.0
    for i, letter in enumerate(KEYS):
        x = 1.35 * i
        dark = i in SAFE
        color, width = ("accent", 1.2) if dark else ("muted", 0.5)
        c.polygon([(x - s, top - s), (x + s, top - s), (x + s, top + s), (x - s, top + s)],
                  fill="accent" if dark else None, color=color, width=0.8)
        c.polygon([(x - s, low - s), (x + s, low - s), (x + s, low + s), (x - s, low + s)], color="ink", width=0.6)
        c.label((x, top), f"\\mathrm{{{letter}}}", pos="center", color="white" if dark else "ink")
        c.label((x, low), f"\\mathrm{{{letter}}}", pos="center")
        c.arrow((x, top - s), (x, low + s + 0.04), color=color, width=width)
        if i + 1 < len(KEYS):
            c.arrow((x + 0.12, top - s), (x + 1.35 - 0.12, low + s + 0.04), color=color, width=width)
        else:
            c.segment((x + 0.12, top - s), (x + 0.75, 1.27), color=color, width=width, dash="dashed")
    x = 1.35 * len(KEYS)
    c.label((x - 0.35, top), "\\cdots", pos="center")
    c.label((x - 0.35, low), "\\cdots", pos="center")
    c.label((-0.75, top), "\\text{key}", pos="left", size="footnotesize", gap=0)
    c.label((-0.75, low), "\\text{print}", pos="left", size="footnotesize", gap=0)
