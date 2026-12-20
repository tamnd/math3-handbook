"""F5, Chapter 13, fig:mrdp-bounded. Packing the witnesses 1, 4, 9 of x = k^2 for k = 1, 2, 3 with t = 6.

pack, the mirror of Pack in bounded.go, gives the moduli 1 + k t = 7, 13, 19, the number c = 288 with
1 + 6c = 7 * 13 * 19 = 1729, and the witness e = 1681. The program checks that c = k and e = k^2 modulo 1 + k t,
and that 1729 divides e - c^2. A table shows the three residues, and a box the one condition that replaces them.
"""
from f5mrdp import pack

from mhb.figlib import FULL, figure, tint

T, W = 6, [1, 4, 9]
MODS, C, E = pack(T, W)
assert MODS == [7, 13, 19] and C == 288 and E == 1681
assert 1 + T * C == 7 * 13 * 19 == 1729
assert all(C % m == k and E % m == w for k, (m, w) in enumerate(zip(MODS, W), start=1))
assert (E - C * C) % (1 + T * C) == 0

ALT = ("A table with three columns, k = 1, 2, 3. Row 1 + 6k: 7, 13, 19. Row c mod: 1, 2, 3. Row e mod: 1, 4, 9. "
       "An arrow leads to a box: 1 + 6c = 1729 divides e - c squared, with c = 288 and e = 1681.")

CW, RH = 1.1, 0.42
ROWS = [("k", [str(k) for k in range(1, len(W) + 1)]),
        (rf"1 + {T}k", [str(m) for m in MODS]),
        (r"c \bmod (1 + 6k)", [str(C % m) for m in MODS]),
        (r"e \bmod (1 + 6k)", [str(E % m) for m in MODS])]


@figure("f5-mrdp-bounded", size=(FULL, 1.3), alt=ALT)
def bounded(c):
    for r, (name, cells) in enumerate(ROWS):
        y = -r * RH
        c.label((-0.1, y + RH / 2), name, pos="left", size="footnotesize")
        for k, v in enumerate(cells):
            fill = tint("accent", 0.8) if r == 0 else "white"
            c.path([(k * CW, y), ((k + 1) * CW, y), ((k + 1) * CW, y + RH), (k * CW, y + RH)], closed=True,
                   color="muted", width=0.3, fill=fill)
            c.label(((k + 0.5) * CW, y + RH / 2), v, pos="center", size="footnotesize")
    x0, y0 = 3 * CW + 1.2, -1.4 * RH
    c.arrow((3 * CW + 0.2, y0 + 0.2), (x0 - 0.1, y0 + 0.2), color="muted", width=0.5)
    c.rounded_rect(x0, y0 - 0.45, x0 + 4.2, y0 + 0.85, 0.12, color="ink", width=0.5, fill=tint("accent", 0.85))
    c.label((x0 + 2.1, y0 + 0.5), rf"1 + {T}c = {1 + T * C} \mid e - c^2", pos="center", size="footnotesize")
    c.label((x0 + 2.1, y0 - 0.1), rf"c = {C}, \quad e = {E}", pos="center", size="footnotesize")
