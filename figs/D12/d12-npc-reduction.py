"""D12, Chapter 11, fig:npc-reduction. A reduction maps the instances of A into those of B, yes to yes and no to no.

The picture is a scheme. Six instances of A, three yes and three no, are sent by f to instances of B. The program
checks that each arrow ends in the part of B of the same answer, and that f need not be onto or one to one: two
instances go to the same image, and some instances of B are not hit.
"""

from mhb.figlib import FULL, figure, style, tint

A = {"a1": ((0.5, 0.75), True), "a2": ((0.9, 0.35), True), "a3": ((0.4, 0.2), True),
     "a4": ((0.6, -0.35), False), "a5": ((0.3, -0.75), False), "a6": ((0.95, -0.7), False)}
B = {"b1": ((3.9, 0.7), True), "b2": ((4.3, 0.3), True), "b3": ((4.6, 0.75), True),
     "b4": ((4.0, -0.4), False), "b5": ((4.5, -0.75), False), "b6": ((4.7, -0.3), False)}
F = {"a1": "b1", "a2": "b2", "a3": "b2", "a4": "b4", "a5": "b5", "a6": "b4"}
assert all(A[a][1] == B[b][1] for a, b in F.items())
assert len(set(F.values())) < len(F) and set(B) - set(F.values())

ALT = ("Two columns of two rounded boxes each. The left column holds the instances of A, the right column the "
       "instances of B; the upper box of each holds the yes instances, shaded, and the lower box the no instances. "
       "Arrows labelled f lead from each instance of A to an instance of B. The yes instances go to yes instances "
       "and the no instances to no instances. In each half two instances of A go to the same instance of B, and one "
       "instance of B gets no arrow.")


@figure("d12-npc-reduction", size=(FULL * 0.85, 2.0), alt=ALT)
def reduction(c):
    for x0, name in ((0.0, "A"), (3.6, "B")):
        c.rounded_rect(x0, 0.0, x0 + 1.3, 1.0, 0.25, color="ink", width=style.CTRL, fill=tint("accent", 0.8))
        c.rounded_rect(x0, -1.0, x0 + 1.3, 0.0, 0.25, color="ink", width=style.CTRL)
        # the words of B go on its right, away from the arrows of f
        side, sx = ("left", x0 - 0.08) if name == "A" else ("right", x0 + 1.38)
        c.text((sx, 0.5), "yes", pos=side, size="footnotesize")
        c.text((sx, -0.5), "no", pos=side, size="footnotesize")
        c.label((x0 + 0.65, 1.05), r"\text{instances of } " + name, pos="above", size="footnotesize")
    for d in (A, B):
        for p, _ in d.values():
            c.point(p, r=1.6)
    for a, b in F.items():
        (x0, y0), (x1, y1) = A[a][0], B[b][0]
        t = 0.08 / ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5
        c.arrow((x0 + t * (x1 - x0), y0 + t * (y1 - y0)), (x1 - t * (x1 - x0), y1 - t * (y1 - y0)),
                color="accent" if A[a][1] else "muted", width=style.CTRL)
    c.label((2.45, 0.02), "f", pos="above", size="footnotesize")
