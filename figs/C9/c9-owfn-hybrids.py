"""C9, Chapter 2, fig:owfn-hybrids. The hybrids of the next-bit theorem for a word of five bits.

Row i shows H_i: its first i bits come from G(s) and the other bits are fair coins. The program asserts that
neighbours differ in one place, and that the first row is uniform and the last row is the output of G.
"""

from mhb.figlib import figure, style, tint

L = 5
ROWS = [["z" if j < i else "u" for j in range(L)] for i in range(L + 1)]
assert set(ROWS[0]) == {"u"} and set(ROWS[-1]) == {"z"}
assert all(sum(a != b for a, b in zip(p, q)) == 1 for p, q in zip(ROWS, ROWS[1:]))

ALT = ("Six rows H0 to H5 of five cells. In row number i the first i cells are shaded and hold bits z of the generator, "
       "and the other cells are white and hold fair bits u. A thick frame marks the third cell in the rows H2 and H3, "
       "the only place where these two rows differ. To the left of it stands the prefix that the predictor sees.")


@figure("c9-owfn-hybrids", size=(4.4, 2.3), aspect="auto", alt=ALT)
def hybrids(c):
    c.view(-1.4, 17.2, -0.2, 8.1)
    for i, row in enumerate(ROWS):
        y = 6.7 - 1.3 * i
        c.label((-0.3, y + 0.55), f"H_{i}", pos="left", size="footnotesize")
        for j, k in enumerate(row):
            c.polygon([(2 * j, y), (2 * j + 2, y), (2 * j + 2, y + 1.1), (2 * j, y + 1.1)],
                      fill=tint("accent", 0.6) if k == "z" else "white", color="ink", width=style.AXIS)
            c.label((2 * j + 1, y + 0.55), f"{k}_{j + 1}", pos="center", size="footnotesize")
    y2, y3 = 6.7 - 2.6, 6.7 - 3.9
    for y in (y2, y3):
        c.polygon([(4, y), (6, y), (6, y + 1.1), (4, y + 1.1)], color="ink", width=1.6)
    c.text((10.4, 7.25), "uniform bits", pos="right", size="footnotesize")
    c.text((10.4, 0.75), "the output of G", pos="right", size="footnotesize")
    c.brace((10.3, y2 + 1.1), (10.3, y3), "")
    c.text((10.9, (y2 + 1.1 + y3) / 2), "differ in bit 3 only", pos="right", size="footnotesize")
