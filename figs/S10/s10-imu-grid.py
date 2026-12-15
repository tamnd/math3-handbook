"""S10, Chapter 5, fig:imu-grid. The products a x b for a and b from -3 to 3. The negative products are shaded:
they fill the two corners where the signs of a and b are different."""

from mhb.figlib import figure, tint

K = 0.44
N = 3


@figure("s10-imu-grid", size=(3.6, 3.6), alt="A multiplication table for the numbers from -3 to 3. The cells with a negative product are shaded; they are in the upper left and lower right corners, where the signs of the two factors are different. The cells with a positive product are in the other two corners. The middle row and column are all 0.")
def grid(c):
    vals = list(range(-N, N + 1))
    top = 0.0
    c.label((0, top), r"\times", size="small", pos="center")
    for j, b in enumerate(vals):
        c.label(((j + 1) * K, top), str(b), size="footnotesize", pos="center")
    for i, a in enumerate(vals[::-1]):
        y = top - (i + 1) * K
        c.label((0, y), str(a), size="footnotesize", pos="center")
        for j, b in enumerate(vals):
            x = (j + 1) * K
            p = a * b
            assert (p < 0) == ((a < 0) != (b < 0) and a != 0 and b != 0)
            fill = tint("accent", 0.75) if p < 0 else "white"
            c.polygon([(x - K / 2, y - K / 2), (x + K / 2, y - K / 2), (x + K / 2, y + K / 2), (x - K / 2, y + K / 2)],
                      fill=fill, color="muted", width=0.4)
            c.label((x, y), str(p), size="footnotesize", pos="center")
    c.path([(K / 2, top + K / 2), (K / 2, top - (2 * N + 1.5) * K)], color="ink", width=0.7)
    c.path([(-K / 2, top - K / 2), ((2 * N + 1.5) * K, top - K / 2)], color="ink", width=0.7)
