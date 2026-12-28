"""A15, Chapter 11, fig:cfsg-extension. The points and the group in the lemma on one more point.

The program checks the count for the six steps of the section: (|X| + 1)|G| is the order of the next group."""

from mhb.figlib import figure, tint

STEPS = [(9, 72, 720), (10, 720, 7920), (11, 7920, 95040), (21, 20160, 443520), (22, 443520, 10200960), (23, 10200960, 244823040)]
assert all((n + 1) * g == h for n, g, h in STEPS)

ALT = ("Two panels. (a) An oval with the name X contains seven points. Two of them have the names x and gx. The point infinity "
       "stands outside, above x. An arrow with two tips and the letter h joins infinity and x, and an arrow with the letter g "
       "goes from x to gx. (b) A row of six boxes of the same size. The first box is shaded and has the name G. The others have "
       "the names hG, ghG, three dots, ahG, and three dots. Below the boxes stand the images of infinity: infinity, x, gx, "
       "three dots, ax, three dots. A brace over the five boxes at the right has the name GhG.")


@figure("a15-cfsg-extension", size=(5.35, 1.75), panels=2, ratios=(0.36, 0.64), alt=ALT)
def extension(a, b):
    from math import cos, pi, sin
    a.polygon([(0.95 + 0.85 * cos(2 * pi * k / 90), 0.45 + 0.42 * sin(2 * pi * k / 90)) for k in range(90)], width=0.8,
              fill=tint("accent", 0.9))
    x, gx, inf = (0.55, 0.52), (1.3, 0.52), (0.55, 1.22)
    for p in ((0.33, 0.33), (0.6, 0.2), (0.95, 0.15), (1.3, 0.24), (1.55, 0.42)):
        a.point(p, r=1.2, color="muted")
    a.point(x, "x", pos="left", size="footnotesize")
    a.point(gx, "gx", pos="right", size="footnotesize")
    a.point(inf, r"\infty", pos="left", size="footnotesize")
    a.arrow((0.55, 1.15), (0.55, 0.59), both=True, width=0.9, color="accent")
    a.text((0.55, 0.98), "$h$", pos="right", size="footnotesize", color="accent", gap=3)
    a.arrow((0.62, 0.52), (1.23, 0.52), width=0.9)
    a.text((0.93, 0.52), "$g$", pos="above", size="footnotesize", gap=2)
    a.text((1.7, 0.95), "$X$", size="footnotesize")
    a.caption = "the points"
    names = ["$G$", "$hG$", "$ghG$", r"$\cdots$", "$ahG$", r"$\cdots$"]
    images = [r"$\infty$", "$x$", "$gx$", r"$\cdots$", "$ax$", r"$\cdots$"]
    w = 0.52
    for i in range(6):
        b.polygon([(i * w, 0.38), (i * w + w, 0.38), (i * w + w, 0.8), (i * w, 0.8)], width=0.8,
                  fill=tint("accent", 0.8) if i == 0 else None)
        b.text((i * w + w / 2, 0.59), names[i], size="footnotesize")
        b.text((i * w + w / 2, 0.2), images[i], size="footnotesize")
    b.brace((w + 0.02, 0.86), (6 * w, 0.86), "GhG", size="footnotesize")
    b.text((3 * w, 0.0), r"image of $\infty$", size="footnotesize")
    b.caption = "the elements of $G^{+}$"
