"""F13, Chapter 10, fig:soar-sorts. Numbers and sets, and the two kinds of axioms between them.
"""

from mhb.figlib import FULL, figure, tint

NUMBERS = range(6)
SETS = {"even": [n for n in range(7) if any(n == m + m for m in range(n + 1))],
        "square": [n for n in range(10) if any(n == m * m for m in range(n + 1))]}
assert SETS == {"even": [0, 2, 4, 6], "square": [0, 1, 4, 9]}

HI = 2.5
ALT = ("Two boxes side by side. The left box has the title numbers, with small letters n and m for the "
       "variables, and shows the row 0, 1, 2, 3, 4, 5 and dots. The right box has the title sets, with capital "
       "letters X and Y for the variables, and shows the even numbers, the square numbers and dots. A coloured "
       "arrow above goes from the left box to the right one, with the words comprehension, a formula gives a "
       "set. An arrow below goes back from right to left, with the words induction, a set that has 0 and is "
       "closed under the successor has all numbers.")


@figure("f13-soar-sorts", size=(FULL, HI), alt=ALT)
def sorts(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    lo, hi, w = 1.6, 4.35, 4.7
    for x0, title, var, fill in ((0.05, "numbers", "n, m", "white"), (W - w - 0.05, "sets", "X, Y", tint("accent", 0.88))):
        c.rounded_rect(x0, lo, x0 + w, hi, 0.15, width=0.7, color="ink", fill=fill)
        c.text((x0 + 0.25, hi - 0.35), title, pos="right", gap=0)
        c.label((x0 + w - 0.25, hi - 0.35), var, pos="left", size="small", color="muted", gap=0)
    c.label((0.05 + w / 2, 2.65), ", ".join(map(str, NUMBERS)) + r", \dots", pos="center")
    x = W - 0.05 - w / 2
    for y, k in ((3.2, "even"), (2.6, "square")):
        c.label((x, y), r"\{" + ", ".join(map(str, SETS[k])) + r", \dots\}", pos="center")
    c.label((x, 2.05), r"\cdots", pos="center")
    a, b = 0.05 + w / 2, W - 0.05 - w / 2
    c.polyline([(a, hi + 0.08), (a, hi + 0.45), (b, hi + 0.45), (b, hi + 0.08)], width=1.1, color="accent", arrow="->")
    c.label((W / 2, hi + 0.85), r"\text{comprehension: the formula } A(n) \text{ gives the set } \{ n : A(n) \}", pos="center", size="small")
    c.polyline([(b, lo - 0.08), (b, lo - 0.45), (a, lo - 0.45), (a, lo - 0.08)], width=1.1, color="ink", arrow="->")
    c.text((W / 2, lo - 0.82), "induction: a set that has 0, and with each number", size="small")
    c.text((W / 2, lo - 1.25), "also the next one, has all numbers", size="small")
