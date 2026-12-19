"""A6, Chapter 7, fig:injf-localization. The maps lambda from Z/12 to its localizations at 2 and at 3.

(a) The elements of Z/12 in four columns, the column of r holding r, r + 4 and r + 8. Each column goes to r in
(Z/12)_(2) = Z/4. The column of 0, the kernel {0, 4, 8}, is in the accent colour. (b) The same with three columns of
four, to (Z/12)_(3) = Z/3, with kernel {0, 3, 6, 9}. The program computes each kernel from the definition: the m in
Z/12 with um = 0 for some u prime to p.
"""

from mhb.figlib import FULL, figure


def kernel(p):
    return [m for m in range(12) if any((u * m) % 12 == 0 for u in range(1, 13) if u % p)]


assert kernel(2) == [0, 4, 8]
assert kernel(3) == [0, 3, 6, 9]
assert 12 // len(kernel(2)) == 4 and 12 // len(kernel(3)) == 3

ALT = ("Two panels. Left: the numbers 0 to 11 in four boxed columns, 0 4 8, 1 5 9, 2 6 10 and 3 7 11. An arrow goes "
       "down from each column to 0, 1, 2 or 3 in Z mod 4, the localization at 2. The column 0 4 8 and its arrow "
       "are in the accent colour, marked kernel. Right: three boxed columns 0 3 6 9, 1 4 7 10 and 2 5 8 11, "
       "with arrows to 0, 1 and 2 in Z mod 3, the localization at 3. The column 0 3 6 9 is in the accent colour.")


def columns(c, n, target):
    rows = 12 // n
    for r in range(n):
        colour = "accent" if r == 0 else "ink"
        x = 1.0 * r
        for i in range(rows):
            c.label((x, 0.5 * (rows - i)), str(r + n * i), pos="center", size="footnotesize", color=colour)
        c.rounded_rect(x - 0.3, 0.25, x + 0.3, 0.5 * rows + 0.25, 0.12, color=colour, width=0.6)
        c.arrow((x, 0.2), (x, -0.55), width=0.7, color=colour)
        c.label((x, -0.8), str(r), pos="center", size="footnotesize", color=colour)
    c.label((-0.55, 0.5 * rows / 2 + 0.25), r"\mathbb{Z}/12", pos="left", size="footnotesize")
    c.label((-0.55, -0.8), target, pos="left", size="footnotesize")
    c.label((0.0, 0.5 * rows + 0.45), r"\ker \lambda", pos="above", size="scriptsize", color="accent")


@figure("a6-injf-localization", size=(FULL, 2.4), panels=2, alt=ALT)
def localization(a, b):
    columns(a, 4, r"\mathbb{Z}/4")
    columns(b, 3, r"\mathbb{Z}/3")
