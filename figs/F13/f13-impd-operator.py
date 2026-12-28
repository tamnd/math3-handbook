"""F13, Chapter 12, fig:impd-operator. A cut with a premise for each countable ordinal, and the cut that takes its place.
"""

from mhb.figlib import FULL, figure

WHO = 7


def step(x):
    """The rule of the rumor: person n calls 2n and 3n + 1."""
    return {1} | {2 * n for n in x} | {3 * n + 1 for n in x}


BELOW = [set()]   # BELOW[g] is the union of the stages below g
while WHO not in BELOW[-1]:
    BELOW.append(step(BELOW[-1]))
assert len(BELOW) - 1 == 3 and WHO in step(BELOW[2]) and WHO not in step(BELOW[1])   # the stage is 2, so the bound is 3
KEEP = [0, 1, 2]

HI = 2.0
ALT = ("Two derivations side by side, each with its end Gamma at the bottom, and a thick arrow from the first to the second. In the first one, two lines go up from Gamma. The left one leads to Gamma with the statement that 7 is in a stage below Omega; above it stands a triangle for its derivation. "
       "The right one leads to Gamma with the negation of this statement. From there a fan of lines goes up to one point for each ordinal below Omega: the points 0, 1 and 2 are colored, and the points 3, omega and dots are gray. "
       "In the second derivation the same two lines go up, but the statements are about the stages below 3, and the fan has only the three colored points 0, 1 and 2.")


@figure("f13-impd-operator", size=(FULL, HI), alt=ALT)
def operator(c):
    w, h = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, w, 0, h)
    end, mid, top = 0.3, 1.9, 4.1

    def cut(x, left, right, bound, fan):
        c.label((x, end), r"\Gamma", pos="center")
        for u, neg in ((left, ""), (right, r"\neg ")):
            c.segment((x + (0.2 if u > x else -0.2), end + 0.22), (u, mid - 0.3), color="ink", width=0.9)
            c.label((u, mid), rf"\Gamma, {neg}I^{{<{bound}}}(7)", pos="center", size="small")
        c.polygon([(left, mid + 0.3), (left - 0.6, top - 0.35), (left + 0.6, top - 0.35)], color="ink", width=0.8)
        for u, t, keep in fan:
            col = "accent" if keep else "muted"
            c.segment((right, mid + 0.3), (u, top - (0.12 if t[0] != "\\" or t == r"\omega" else 0.3)), color=col, width=1.1 if keep else 0.6, dash="solid" if keep else "dashed")
            if t == r"\cdots":
                c.label((u, top), t, pos="center", size="small", color="muted")
                continue
            c.point((u, top), color=col, r=2.1)
            c.label((u, top + 0.36), t, pos="center", size="small", color=col)

    fan = [(3.9 + 0.62 * i, t, t in map(str, KEEP)) for i, t in enumerate(["0", "1", "2", "3", r"\cdots", r"\omega", r"\cdots"])]
    c.label((3.62, top + 0.36), r"\gamma =", pos="left", size="footnotesize", color="muted", gap=0)
    cut(3.1, 1.15, 5.1, r"\Omega", fan)
    c.arrow((7.0, 1.1), (8.0, 1.1), color="accent", width=2)
    cut(10.2, 9.0, 11.75, "3", [(11.75 + 0.62 * (i - 1), str(g), True) for i, g in enumerate(KEEP)])
