"""P4, Chapter 7, fig:renw-age. The age and the residual life of the bulb in the lamp of fig:renw-opening.

The same renewal times as in fig:renw-opening, from numpy seed 39. At the time 14 the program checks that the age and
the residual life add up to the life 5.67.
"""

from _renw import SEED, lamp

from mhb.figlib import FULL, figure

T, LOOK = 20.0, 14.0
S = lamp(SEED, T)
I = max(i for i, s in enumerate(S) if s <= LOOK)
AGE, REST = LOOK - S[I], S[I + 1] - LOOK
assert f"{AGE + REST:.2f}" == "5.67" and max(y - x for x, y in zip(S, S[1:])) == S[I + 1] - S[I]

ALT = ("Two sawtooth curves over the time from 0 to 20. In panel a each tooth rises with slope 1 from 0 and drops to 0 "
       "at a renewal. In panel b each tooth starts at its highest point and falls with slope minus 1 to 0. The largest "
       "tooth of both has the height 5.7, over the bulb that burns at the time 14.")


@figure("p4-renw-age", size=(FULL, 1.8), panels=2, share=False, aspect="auto", alt=ALT)
def age(a, b):
    for c, name in ((a, "A_t"), (b, "R_t")):
        c.axes(0, T, 0, 6, xlabel="t", ylabel=name, xticks=[5, 10, 14, 20], yticks=[2, 4, 6], over=0.3)
        for x, y in zip(S, S[1:]):
            z = min(y, T)
            c.path([(x, 0), (z, z - x)] if c is a else [(x, y - x), (z, y - z)], color="series1", width=1.0)
            if y <= T:
                c.path([(y, 0), (y, y - x)] if c is a else [(x, 0), (x, y - x)], color="muted", width=0.4,
                       dash="dotted")
    a.path([(LOOK, 0), (LOOK, AGE)], color="ink", width=0.7, dash="dashed")
    b.path([(LOOK, 0), (LOOK, REST)], color="ink", width=0.7, dash="dashed")
    a.point((LOOK, AGE), color="ink", r=1.5)
    b.point((LOOK, REST), color="ink", r=1.5)
    a.caption = "the age"
    b.caption = "the residual life"
