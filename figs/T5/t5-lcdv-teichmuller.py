"""T5, Chapter 4, fig:lcdv-teichmuller. The four fourth roots of unity of Z_5 in the tree of classes modulo 5, 25, 125.

The roots are the powers a^(5^2) modulo 125. The program checks that their fourth powers are 1 modulo 125.
"""

from mhb.figlib import FULL, figure, tint

ROOTS = {a: pow(a, 25, 125) for a in range(1, 5)}
assert ROOTS == {1: 1, 2: 57, 3: 68, 4: 124} and all(pow(r, 4, 125) == 1 for r in ROOTS.values())
PATH = {a: (a, r % 25, r) for a, r in ROOTS.items()}
assert PATH[2] == (2, 7, 57) and PATH[3] == (3, 18, 68)

ALT = ("A tree with the root at the top. Below it are the four classes 1, 2, 3, 4 modulo 5, and each has five classes "
       "modulo 25. One marked path goes down from each class: "
       + "; ".join(", ".join(map(str, PATH[a])) for a in PATH) + ". The last number of each path is modulo 125.")


def place(s, i):
    """The place of the class with the digit s, with more room around the marked digit i."""
    return 0.85 * s + (0.35 if s == i else 0.7 if s > i else 0.0)


@figure("t5-lcdv-teichmuller", size=(FULL, 2.35), aspect="auto", alt=ALT)
def plot(c):
    c.view(-1.5, 27.1, -3.75, 0.6)
    top = (11.6, 0.2)
    nodes = []
    for k, a in enumerate(PATH):
        x0 = 6.2 * k
        p1 = (x0 + 2.05, -1.0)
        i, j = PATH[a][1] // 5, PATH[a][2] // 25
        p2, p3 = (x0 + place(i, i), -2.15), (x0 + place(j, j), -3.35)
        for s in range(5):
            if s != i:
                c.segment(p1, (x0 + place(s, i), -2.15), color="muted", width=0.6)
                c.point((x0 + place(s, i), -2.15), color="muted", r=1.5)
            if s != j:
                c.segment(p2, (x0 + place(s, j), -3.35), color="muted", width=0.6)
                c.point((x0 + place(s, j), -3.35), color="muted", r=1.5)
        for p, q in ((top, p1), (p1, p2), (p2, p3)):
            c.segment(p, q, color="accent", width=1.6)
        nodes += [(p1, PATH[a][0]), (p2, PATH[a][1]), (p3, PATH[a][2])]
    for (x, y), r in nodes:
        w = 0.4 + 0.18 * len(str(r))
        c.rounded_rect(x - w, y - 0.25, x + w, y + 0.25, 0.12, color="accent", width=0.8, fill=tint("accent", 0.78))
        c.label((x, y), str(r), pos="center", size="footnotesize")
    c.label((top[0], top[1] + 0.05), r"\mathbb{Z}_5^\times", pos="above", size="footnotesize")
    for y, m in ((-1.0, 5), (-2.15, 25), (-3.35, 125)):
        c.label((26.9, y), rf"\text{{mod }}{m}", pos="left", size="scriptsize", color="muted")
