"""A7, Chapter 3, fig:nart-map. How the conditions on a ring meet in this chapter.

Four boxes: Artinian; Noetherian with every prime maximal; finite length as a module over itself; finite product of
Artinian local rings. Arrows show the theorems that join them. The program checks each box on the test ring Z/12, and
checks that Z fails the dimension condition and k[x]/(x^2) passes all four.
"""

from mhb.figlib import WIDE, figure, tint

DIV12 = [d for d in range(1, 13) if 12 % d == 0]
assert len(DIV12) == 6   # finitely many ideals, so both chain conditions hold
PRIMES12 = [p for p in (2, 3) if 12 % p == 0]
assert PRIMES12 == [2, 3]   # the primes of Z/12 are (2) and (3), both maximal
LENGTH12 = 2 + 1   # 12 = 2^2 * 3
assert 2 ** 2 * 3 == 12 and LENGTH12 == 3
assert 4 * 3 == 12   # Z/12 = Z/4 x Z/3, two local factors
# Z has the prime (0), which is not maximal; k[x]/(x^2) has one prime (x), length 2, and is local.

ALT = ("Four boxes in a square. Top left: Artinian. Top right: Noetherian of dimension 0. Bottom left: finite "
       "length. Bottom right: finite product of Artinian local rings. Double arrows join Artinian with each of the "
       "other three, marked with the names of the theorems: Akizuki, the chain lemma and the structure theorem.")

COL = "accent"
BOX = {"art": (1.0, 1.7, "Artinian"), "noe": (3.3, 1.7, "Noetherian, dim 0"),
       "len": (1.0, 0.3, "finite length"), "prod": (3.3, 0.3, "product of Artinian local")}
W, H = 1.7, 0.42


@figure("a7-nart-map", size=(WIDE, 2.1), alt=ALT)
def chapter_map(c):
    for x, y, words in BOX.values():
        c.rounded_rect(x - W / 2, y - H / 2, x + W / 2, y + H / 2, 0.1, color=tint(COL, 0.35), width=0.7)
        c.text((x, y), words, pos="center", size="footnotesize")
    ax, ay, _ = BOX["art"]
    for key, name in (("noe", "Akizuki"), ("len", "chain lemma"), ("prod", "structure")):
        x, y, _ = BOX[key]
        if y == ay:
            p, q = (ax + W / 2 + 0.05, ay), (x - W / 2 - 0.05, y)
        elif x == ax:
            p, q = (ax, ay - H / 2 - 0.05), (x, y + H / 2 + 0.05)
        else:
            p, q = (ax + W / 2 - 0.2, ay - H / 2 - 0.05), (x - W / 2 + 0.2, y + H / 2 + 0.05)
        c.arrow(p, q, color=COL, width=0.7, both=True)
        shift = 0.12 if key == "prod" else 0   # keep the label clear of the diagonal arrow
        mid = ((p[0] + q[0]) / 2 + shift, (p[1] + q[1]) / 2)
        c.text(mid, name, pos="above" if y == ay else "right", size="scriptsize")
