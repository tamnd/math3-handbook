"""F13, Chapter 1, fig:hilp-opening. The derivation of SS0 + SS0 = SSSS0 from the eight rules for sums, as a tree with
the conclusion at the bottom. The program checks each step of the tree with the rules before it draws the tree, and it
checks that the three leaves are instances of the two rules for sums.
"""

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import text_size

ZERO = "0"


def S(t):
    return ("S", t)


def plus(t, u):
    return ("+", t, u)


def num(n):
    return ZERO if n == 0 else S(num(n - 1))


def tex(t):
    if t == ZERO:
        return "0"
    if t[0] == "S":
        return "S(" + tex(t[1]) + ")" if t[1][0] == "+" else "S" + tex(t[1])
    return tex(t[1]) + "+" + tex(t[2])


def step(rule, *prem):
    """The conclusion of a rule with premises, as a pair of terms. A chain needs a common middle term."""
    if rule == "S on both sides":
        (a, b), = prem
        return S(a), S(b)
    (a, b), (c, d) = prem
    assert rule == "chain" and b == c
    return a, d


def leaf(t, u):
    """An instance of t + 0 = t or of t + Su = S(t + u)."""
    return (plus(t, u), t) if u == ZERO else (plus(t, u), S(plus(t, u[1])))


two = num(2)
L1, L2, L3 = leaf(two, num(2)), leaf(two, num(1)), leaf(two, num(0))
L4 = step("S on both sides", L3)
L5 = step("chain", L2, L4)
L6 = step("S on both sides", L5)
L7 = step("chain", L1, L6)
assert L7 == (plus(num(2), num(2)), num(4))

ALT = ("A derivation tree with the conclusion SS0 plus SS0 equals SSSS0 at the bottom. The last rule is the chain rule. "
       "Its left premise is SS0 plus SS0 equals S of (SS0 plus S0), an instance of the rule for a sum with S. Its "
       "right premise is S of (SS0 plus S0) equals SSSS0, which comes from SS0 plus S0 equals SSS0 by S on both "
       "sides. That equation comes by the chain rule from SS0 plus S0 equals S of (SS0 plus 0), a sum with S, and "
       "from S of (SS0 plus 0) equals SSS0. The last one comes by S on both sides from SS0 plus 0 equals SS0, an "
       "instance of the rule for a sum with 0.")

HI = 1.85
ROW = 0.78


@figure("f13-hilp-opening", size=(FULL, HI), alt=ALT)
def opening(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    x1, x5, x2, x4 = 1.9, 8.2, 5.9, 10.5
    y = [0.25 + ROW * i for i in range(5)]
    place = {"1": (L1, x1, y[1]), "2": (L2, x2, y[3]), "3": (L3, x4, y[4]), "4": (L4, x4, y[3]),
             "5": (L5, x5, y[2]), "6": (L6, x5, y[1]), "7": (L7, (x1 + x5) / 2, y[0])}
    half = {}
    for k, ((a, b), x, yy) in place.items():
        s = tex(a) + "=" + tex(b)
        half[k] = 0.5 * text_size(s, "small")[0]
        c.label((x, yy), s, pos="center", size="small", color="accent" if k in "123" else "ink")
    over = {"1": ([], "sum with $S$"), "2": ([], "sum with $S$"), "3": ([], "sum with $0$"),
            "4": ("3", "$S$ on both sides"), "5": ("24", "chain"), "6": ("5", "$S$ on both sides"),
            "7": ("16", "chain")}
    for k, (up, name) in over.items():
        _, x, yy = place[k]
        ks = [k] + list(up)
        lo = min(place[j][1] - half[j] for j in ks)
        hi = max(place[j][1] + half[j] for j in ks)
        c.segment((lo, yy + ROW / 2), (hi, yy + ROW / 2), width=0.5)
        c.text((hi + 0.04, yy + ROW / 2), name, pos="right", size="scriptsize", color="muted", gap=0.5)
