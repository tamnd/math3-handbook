"""G5, Chapter 11, fig:pdual-betti. The Betti numbers of some closed manifolds as bars.

Each manifold gets a group of bars b_0, ..., b_n, one unit of height 0.3. The groups are S^2 (1, 0, 1), the torus
(1, 2, 1), M_2 (1, 4, 1), RP^3 (1, 0, 0, 1) and CP^2 (1, 0, 1, 0, 1), in the accent colour, and RP^2 twice: with the
integers (1, 0, 0), in grey, and over Z/2 (1, 1, 1), in the accent colour. The program checks that each accent
group reads the same from both ends, that the grey group does not, and that the Euler characteristics are 2, 0, -2,
0, 3 and 1, the last one both for the integers and for Z/2.
"""

from mhb.figlib import FULL, figure

GROUPS = [("S^2", [1, 0, 1], "accent"), ("T", [1, 2, 1], "accent"), ("M_2", [1, 4, 1], "accent"),
          (r"\mathbb{R}P^3", [1, 0, 0, 1], "accent"), (r"\mathbb{C}P^2", [1, 0, 1, 0, 1], "accent"),
          (r"\mathbb{R}P^2", [1, 0, 0], "muted"), (r"\mathbb{R}P^2, \mathbb{Z}/2", [1, 1, 1], "accent")]
H, W, GAP = 0.3, 0.26, 0.42


def euler(b):
    return sum((-1) ** k * x for k, x in enumerate(b))


assert all((b == b[::-1]) == (col == "accent") for _, b, col in GROUPS)
assert [euler(b) for _, b, _ in GROUPS] == [2, 0, -2, 0, 3, 1, 1]

ALT = ("Seven groups of bars, one bar for each Betti number b zero up to b n. S two: 1, 0, 1. The torus: 1, 2, 1. "
       "The surface of genus 2: 1, 4, 1. R P three: 1, 0, 0, 1. C P two: 1, 0, 1, 0, 1. These read the same from "
       "both ends. R P two with integers, in grey: 1, 0, 0, not symmetric. R P two over Z mod 2: 1, 1, 1, "
       "symmetric.")


@figure("g5-pdual-betti", size=(FULL * 0.85, 1.55), alt=ALT)
def plot(c):
    x = 0.0
    for name, b, col in GROUPS:
        x0 = x
        for k, v in enumerate(b):
            if v:
                c.region([(x, 0), (x + W, 0), (x + W, v * H), (x, v * H)], color=col, k=0.35, edge=col,
                         width=0.6)
            c.label((x + W / 2, 0), str(k), pos="below", size="scriptsize", color="muted", gap=1.2)
            x += W
        c.label(((x0 + x) / 2, -0.22), name, pos="below", size="footnotesize")
        x += GAP
    c.segment((-0.1, 0), (x - GAP + 0.1, 0), color="ink", width=0.6)
    c.view(-0.15, x - GAP + 0.15, -0.6, 4 * H + 0.05)
