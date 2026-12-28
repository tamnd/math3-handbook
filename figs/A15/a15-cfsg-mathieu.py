"""A15, Chapter 11, fig:cfsg-mathieu. The two chains of transitive extensions.

The program multiplies the orders along each chain."""

from mhb.figlib import figure, tint

CHAINS = [(["M_9", "M_{10}", "M_{11}", "M_{12}"], 9, 72, (False, False, True, True), 95040),
          ([r"\mathrm{PSL}_3(4)", "M_{22}", "M_{23}", "M_{24}"], 21, 20160, (True, True, True, True), 244823040)]

ALT = ("Two rows of four boxes. Each box has the name of a group, the number of its points and its order, and an arrow "
       "leads to the next box. Upper row: M_9, 9 points, order 72; then an arrow with times 10 to M_10, 10 points, order "
       "720; an arrow with times 11 to M_11, 11 points, order 7920; an arrow with times 12 to M_12, 12 points, order "
       "95040. Lower row: PSL_3(4), 21 points, order 20160; an arrow with times 22 to M_22, 22 points, order 443520; an "
       "arrow with times 23 to M_23, 23 points, order 10200960; an arrow with times 24 to M_24, 24 points, order "
       "244823040. All boxes except those of M_9 and M_10 are shaded.")


@figure("a15-cfsg-mathieu", size=(5.35, 1.85), alt=ALT)
def mathieu(c):
    c.view(0, 5.23, 0, 1.73)
    w, d = 0.95, 0.47
    for row, (names, n, order, simple, last) in enumerate(CHAINS):
        y = 1.36 - 1.0 * row
        for i, name in enumerate(names):
            x = 0.01 + i * (w + d)
            if i:
                n += 1
                order *= n
                c.arrow((x - d + 0.03, y), (x - 0.03, y), width=0.9)
                c.text((x - d / 2, y), f"$\\times {n}$", pos="above", size="footnotesize", gap=3)
            c.rounded_rect(x, y - 0.35, x + w, y + 0.35, 0.05, width=0.8, fill=tint("accent", 0.82) if simple[i] else None)
            for k, s in enumerate((f"${name}$", f"{n} points", str(order))):
                c.text((x + w / 2, y + 0.2 * (1 - k)), s, size="footnotesize")
        assert order == last
