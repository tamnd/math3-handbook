"""F13, Chapter 5, fig:ptot-false-path. The way through the tooth of ex:ptot-ladder, from the last sequent to the witness.
"""

from mhb.figlib import FULL, figure, tint

B, M = 2, 5            # the ladder "x < 2", and the tooth number 5
STEPS = []             # (kind, number, ordinal)
m, o = M - 1, 2 * M    # the literal has the rank 0, so the tooth number M has the height 2 M
while True:
    STEPS.append(("exists", m, o))
    if m < B and not m + 1 < B:
        break
    assert not m < B   # the first part of the conjunction is false, so the way goes to its premise
    STEPS.append(("and", m, o - 1))
    m, o = m - 1, o - 2
assert [s[2] for s in STEPS] == [10, 9, 8, 7, 6, 5, 4] and STEPS[-1] == ("exists", 1, 4)

HI = 3.3
ALT = ("Seven boxes in two columns, joined by arrows that go up from side to side. The left column has four boxes for steps "
       "for the existential formula. From the bottom: 5 below 2, take 4, ordinal 10; 4 below 2, take 3, ordinal 8; 3 below 2, "
       "take 2, ordinal 6; 2 below 2, take 1, ordinal 4. The right column has three boxes between them, with conjunctions: 4 "
       "below 2 and not 5 below 2, ordinal 9; 3 below 2 and not 4 below 2, ordinal 7; 2 below 2 and not 3 below 2, ordinal 5. "
       "In each conjunction the first part is false. The top box is shaded, with a note at its right: the instance for 1 is "
       "true.")


@figure("f13-ptot-false-path", size=(FULL, HI), alt=ALT)
def false_path(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    h, d, half, xs = 0.8, 1.1, 2.75, (2.95, 10.2)
    c.text((xs[0], 0.17), r"step for $\exists$", size="footnotesize", color="muted")
    c.text((xs[1], 0.17), r"step for $\wedge$, first part false", size="footnotesize", color="muted")
    y0 = 0.42
    place = []
    for i, (kind, m, o) in enumerate(STEPS):
        x, y = xs[i % 2], y0 + d * i
        last = i == len(STEPS) - 1
        place.append((x, y))
        c.rounded_rect(x - half, y, x + half, y + h, 0.12, color="accent" if last else "muted", width=0.8 if last else 0.6,
                       fill=tint("accent", 0.8) if last else "white")
        if kind == "exists":
            c.label((x - half + 0.2, y + h / 2), rf"{m + 1} < {B}", pos="right", size="small", gap=0)
            c.text((x + 0.1, y + h / 2), f"take $x = {m}$", size="small", color="accent")
        else:
            c.label((x - half + 0.2, y + h / 2), rf"{m} < {B} \; \wedge \; \neg \, {m + 1} < {B}", pos="right", size="small",
                    gap=0)
        c.label((x + half - 0.2, y + h / 2), str(o), pos="left", size="small", gap=0)
    for i, ((xa, ya), (xb, yb)) in enumerate(zip(place, place[1:])):
        s = 1 if xb > xa else -1
        c.arrow((xa + s * (half + 0.04), ya + h / 2 + 0.1), (xb - s * (half - 0.35), yb - 0.04), width=0.8)
    x, y = place[-1]
    c.label((x + half + 0.3, y + h / 2), rf"1 < {B} \; \wedge \; \neg \, 2 < {B} \; \text{{ is true}}", pos="right", size="small",
            color="accent", gap=0)
