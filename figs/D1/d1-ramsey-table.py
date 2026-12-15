"""D1, Chapter 14, fig:ramsey-table. The known Ramsey numbers R(s, t) for 3 <= s <= 5 and s <= t <= 9.

Each cell shows the exact value in black, or the bounds 43-46 for R(5, 5), or a question mark when the value is not
known; below it, in grey, the binomial bound C(s+t-2, s-1) of eq:ram-binomial. The values come from the survey of
Radziszowski (version of April 2026). The method: the program computes the binomial bounds and checks that each
known value lies below its bound and grows along each row.
"""

from math import comb

from mhb.figlib import FULL, figure, tint

KNOWN = {(3, 3): "6", (3, 4): "9", (3, 5): "14", (3, 6): "18", (3, 7): "23", (3, 8): "28", (3, 9): "36",
         (4, 4): "18", (4, 5): "25", (5, 5): "43-46"}
LOW = {k: int(v.split("-")[0]) for k, v in KNOWN.items()}
for (s, t), v in LOW.items():
    assert v <= comb(s + t - 2, s - 1), (s, t)
    if (s, t + 1) in LOW:
        assert LOW[(s, t + 1)] > v
KNOWN[(5, 5)] = "43\\text{--}46"
CW, CH = 0.95, 0.62

ALT = ("A table with rows s = 3, 4, 5 and columns t = 3 to 9; only the cells with t at least s are filled. Row 3: "
       "6, 9, 14, 18, 23, 28, 36. Row 4: 18, 25, then question marks. Row 5: 43 to 46, then question marks. Under "
       "each entry a grey binomial bound: 6, 10, 15, 21, 28, 36, 45 in row 3; 20, 35, 56, 84, 120, 165 in row 4; "
       "70, 126, 210, 330, 495 in row 5.")


@figure("d1-ramsey-table", size=(FULL, 1.9), alt=ALT)
def table(c):
    ts = range(3, 10)
    for j, t in enumerate(ts):
        c.label(((j + 1.5) * CW, 0.45 * CH), f"t = {t}", pos="center", size="scriptsize")
    for i, s in enumerate(range(3, 6)):
        y = -(i + 0.5) * CH
        c.label((0.5 * CW, y), f"s = {s}", pos="center", size="scriptsize")
        for j, t in enumerate(ts):
            x0, y0 = (j + 1) * CW, -(i + 1) * CH
            box = [(x0, y0), (x0 + CW, y0), (x0 + CW, y0 + CH), (x0, y0 + CH)]
            if t < s:
                continue
            fill = tint("accent", 0.88) if (s, t) in KNOWN else None
            c.polygon(box, fill=fill, color="muted", width=0.4)
            c.label((x0 + CW / 2, y0 + 0.64 * CH), KNOWN.get((s, t), "?"), pos="center", size="small")
            c.label((x0 + CW / 2, y0 + 0.24 * CH), str(comb(s + t - 2, s - 1)), pos="center", size="tiny",
                    color="muted")
