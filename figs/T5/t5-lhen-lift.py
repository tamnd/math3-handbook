"""T5, Chapter 3, fig:lhen-lift. The constant terms u, w of the factors x^2 + u, x^2 + w of x^4 + 1 modulo 5^n.

The program lifts the factorization step by step by solving the linear system of the text, and checks the products.
"""

from mhb.figlib import FULL, figure, tint

N = 5
STEPS = [(2, 3)]
for n in range(1, N):
    q = 5 ** n
    u, w = STEPS[-1]
    found = [(u + s * q, w + t * q) for s in range(5) for t in range(5)
             if (u + s * q + w + t * q) % (5 * q) == 0 and ((u + s * q) * (w + t * q) - 1) % (5 * q) == 0]
    assert len(found) == 1
    STEPS.append(found[0])
assert STEPS[1] == (7, 18) and STEPS[2] == (57, 68)


def digits(x, n):
    return [x // 5 ** i % 5 for i in range(n)]


TABLE = [[digits(s[k], i + 1) for i, s in enumerate(STEPS)] for k in (0, 1)]
assert TABLE[0][-1] == [2, 1, 2, 1, 3] and TABLE[1][-1] == [3, 3, 2, 3, 1]

ALT = ("Two staircases of digits. Row n belongs to the modulus 5 to the power n and has n digits. For the first factor "
       f"the last row is {', '.join(map(str, TABLE[0][-1]))}, for the second it is {', '.join(map(str, TABLE[1][-1]))}, "
       "with the lowest digit first. Each row repeats the row above and adds one filled cell.")


@figure("t5-lhen-lift", size=(FULL * 0.9, 2.2), aspect="auto", alt=ALT)
def plot(c):
    c.view(-2.4, 12.6, -5.8, 1.5)
    for k, x0 in enumerate((0.0, 7.0)):
        for i, row in enumerate(TABLE[k]):
            for j, d in enumerate(row):
                x = x0 + j
                c.polygon([(x, -i - 1), (x + 1, -i - 1), (x + 1, -i), (x, -i)], color="muted", width=0.5,
                          fill=tint("accent", 0.7) if j == i else None)
                c.label((x + 0.5, -i - 0.5), str(d), pos="center", size="footnotesize")
        c.label((x0 + 2.5, 0.75), (r"x^2 + u", r"x^2 + w")[k], pos="center", size="footnotesize")
        for j in range(N):
            c.label((x0 + j + 0.5, -5.1), rf"5^{{{j}}}", pos="below", size="scriptsize", color="muted")
    for i in range(N):
        c.label((-0.3, -i - 0.5), r"\text{mod }5" + (rf"^{{{i + 1}}}" if i else ""), pos="left", size="scriptsize",
                color="muted")
