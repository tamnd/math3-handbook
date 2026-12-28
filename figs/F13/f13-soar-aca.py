"""F13, Chapter 10, fig:soar-aca. The plan of the proof of the four equivalent statements.
"""

from mhb.figlib import FULL, figure, tint

STEPS = {1: (1, 2), 2: (2, 1), 3: (1, 3), 4: (3, 2), 5: (1, 4), 6: (4, 2)}   # step: from statement, to statement


def reach(a):
    seen, todo = {a}, [a]
    while todo:
        x = todo.pop()
        for p, q in STEPS.values():
            if p == x and q not in seen:
                seen.add(q)
                todo.append(q)
    return seen


assert all(reach(a) == {1, 2, 3, 4} for a in (1, 2, 3, 4))   # every statement gives every other one
assert all({1, 2} & {p, q} for p, q in STEPS.values())       # every arrow has the statement 1 or 2 at an end

HI = 2.7
ALT = ("Four boxes. On the left is statement 1, arithmetical comprehension. In the middle is statement 2, ranges of one-to-one functions. On the right are statement 3, "
       "limits of bounded rising sequences, above, and statement 4, the lemma of König, below. The arrows have the numbers of the steps. "
       "Step 1 goes from 1 to 2, and step 2 goes back from 2 to 1. Step 3 goes from 1 over the top to 3, and step 4 from 3 to 2. "
       "Step 5 goes from 1 below the others to 4, and step 6 from 4 to 2.")


@figure("f13-soar-aca", size=(FULL, HI), alt=ALT)
def aca(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    m = H / 2
    at = {1: (1.6, m), 2: (6.0, m), 3: (W - 1.75, H - 1.35), 4: (W - 1.75, 1.35)}
    half = {1: (1.55, 0.62), 2: (1.35, 0.62), 3: (1.7, 0.62), 4: (1.7, 0.62)}
    words = {1: ("arithmetical", "comprehension"), 2: ("ranges of one-to-", "one functions"), 3: ("limits of bounded", "rising sequences"),
             4: ("paths in trees", "(König)")}
    for k, (x, y) in at.items():
        w, h = half[k]
        c.rounded_rect(x - w, y - h, x + w, y + h, 0.12, width=0.7, color="accent" if k == 1 else "ink",
                       fill=tint("accent", 0.85) if k == 1 else "white")
        c.text((x, y + 0.2), words[k][0], size="footnotesize")
        c.text((x, y - 0.2), words[k][1], size="footnotesize")
        c.label((x - w + 0.02, y + h + 0.2), str(k), pos="right", size="small", color="accent" if k == 1 else "muted", gap=0)

    def num(p, s):
        c.circle(p, 0.2, color="muted", width=0.5, fill="white")
        c.label(p, str(s), pos="center", size="footnotesize")

    a, b = at[1][0] + half[1][0] + 0.08, at[2][0] - half[2][0] - 0.08
    c.arrow((a, m + 0.25), (b, m + 0.25), width=1.0)
    c.arrow((b, m - 0.25), (a, m - 0.25), width=1.0)
    num(((a + b) / 2 - 0.05, m + 0.55), 1)
    num(((a + b) / 2 + 0.05, m - 0.55), 2)
    top, low = H - 0.3, 0.3
    x1, x3 = at[1][0], at[3][0]
    c.polyline([(x1, m + 0.7), (x1, top), (x3, top), (x3, at[3][1] + 0.7)], width=1.0, arrow="->")
    c.polyline([(x1, m - 0.7), (x1, low), (x3, low), (x3, at[4][1] - 0.7)], width=1.0, arrow="->")
    num((at[2][0], top), 3)
    num((at[2][0], low), 5)
    e, f = at[2][0] + half[2][0] + 0.06, at[3][0] - half[3][0] - 0.08
    for k, s, d in ((3, 4, 1), (4, 6, -1)):
        p, q = (f, at[k][1]), (e, m + d * 0.25)
        c.arrow(p, q, width=1.0)
        num(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2 + d * 0.38), s)
