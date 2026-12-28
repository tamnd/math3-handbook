"""N15, Chapter 10, fig:stei-slices. The slabs of a box in the induction on the dimension."""

from mhb.figlib import FULL, figure

L, H = 4.6, 2.2
T, D = 2.5, 0.75
CUTS = [0.0, 0.9, 2.1, 3.5, L]
assert CUTS[0] == 0 and CUTS[-1] == L and 0 < T - D and T + D < L

ALT = ("Two panels, each with a rectangle that stands for the box, over an axis x. Left: the axis has the marks "
       "a, t and b. A thick vertical segment K_t stands at x = t, with a shaded strip on both sides of it. "
       "Right: the axis has the marks t_0 to t_4. The rectangle is cut by vertical segments into four strips S_1 "
       "to S_4, every second one shaded. One of the cuts, K_{t_2}, is thick.")


@figure("n15-stei-slices", size=(FULL, 1.75), panels=2, alt=ALT)
def draw(a, b):
    for p in (a, b):
        p.view(-0.35, 5.35, -0.95, 2.75)
        p.path([(-0.2, -0.25), (L + 0.35, -0.25)], width=0.5, arrow="->")
        p.label((L + 0.35, -0.25), "x", pos="right", gap=2)
    a.polygon([(T - D, 0), (T + D, 0), (T + D, H), (T - D, H)], fill="accent", opacity=0.22, color="muted", width=0.5)
    a.polygon([(0, 0), (L, 0), (L, H), (0, H)], color="ink", width=0.8)
    a.path([(T, 0), (T, H)], color="accent", width=1.8)
    a.label((T, H), "K_t", pos="above", gap=3)
    for x, t in ((0, "a"), (T, "t"), (L, "b")):
        a.tick((x, -0.25), (0, 1))
        a.label((x, -0.25), t, pos="below", size="footnotesize", gap=4)
    for j in range(4):
        x0, x1 = CUTS[j], CUTS[j + 1]
        if j % 2 == 0:
            b.polygon([(x0, 0), (x1, 0), (x1, H), (x0, H)], fill="accent", opacity=0.22, color="muted", width=0.5)
        b.label(((x0 + x1) / 2, H / 2), f"S_{j + 1}", pos="center")
    b.polygon([(0, 0), (L, 0), (L, H), (0, H)], color="ink", width=0.8)
    for j in (1, 3):
        b.path([(CUTS[j], 0), (CUTS[j], H)], color="ink", width=0.8)
    b.path([(CUTS[2], 0), (CUTS[2], H)], color="accent", width=1.8)
    b.label((CUTS[2], H), "K_{t_2}", pos="above", gap=3)
    for j, x in enumerate(CUTS):
        b.tick((x, -0.25), (0, 1))
        b.label((x, -0.25), f"t_{j}", pos="below", size="footnotesize", gap=4)
    a.caption, b.caption = "one slice", "finitely many slabs"
