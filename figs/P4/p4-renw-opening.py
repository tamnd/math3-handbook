"""P4, Chapter 7, fig:renw-opening. A simulated lamp up to the time 20, one bar for the life of each bulb.

The lifetimes are gamma with shape 2 and rate 1, from numpy seed 39. The program checks that the bulb that burns at
the time 14 has a life of 5.67.
"""

from _renw import SEED, lamp

from mhb.figlib import FULL, figure

T, LOOK = 20.0, 14.0
S = lamp(SEED, T)
I = max(i for i, s in enumerate(S) if s <= LOOK)
assert f"{S[I + 1] - S[I]:.2f}" == "5.67" and len(S) == 14

ALT = ("A horizontal time axis from 0 to 20 with thirteen bars side by side, in two shades by turns. A dashed vertical "
       "line at the time 14 crosses the longest bar, which reaches from 9.9 to 15.5. Most other bars have a length "
       "between 0.4 and 2.")


@figure("p4-renw-opening", size=(FULL, 0.95), aspect="auto", alt=ALT)
def opening(c):
    c.axes(0, T, 0, 1, xlabel="t", ylabel="", xticks=[5, 10, 14, 20], yticks=(), over=0.4)
    for i, (x, y) in enumerate(zip(S, S[1:])):
        y = min(y, T)
        c.region([(x, 0), (y, 0), (y, 0.62), (x, 0.62)], color="series1", k=0.45 if i % 2 else 0.8, edge="muted",
                 width=0.3)
    c.path([(LOOK, 0), (LOOK, 0.95)], color="ink", width=0.8, dash="dashed")
    c.label(((S[I] + LOOK) / 2, 0.31), f"{S[I + 1] - S[I]:.2f}", pos="center", size="footnotesize")
