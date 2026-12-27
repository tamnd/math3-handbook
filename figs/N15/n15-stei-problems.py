"""N15, Chapter 10, fig:stei-problems. Three problems and their exact sequences."""

from mhb.figlib import FULL, figure

X = (0.0, 4.0, 8.0)
ROWS = [
    ("poles", (r"\mathcal{O}", r"\mathcal{M}", r"\mathcal{M}/\mathcal{O}"), ("m", "(m_i)")),
    ("extension", (r"z_n\mathcal{O}", r"\mathcal{O}", r"\mathcal{O}/z_n\mathcal{O}"), ("f", "g")),
    ("division", (r"\mathcal{R}", r"\mathcal{O}^2", r"\mathcal{O}"), ("(a_1, a_2)", "1")),
]
W, H = 2.6, 1.1
ALT = ("Three rows with the names poles, extension and division. Each row has three boxes with a sheaf in each, and "
       "arrows from left to right. Under the first sheaf stands its first cohomology group. Under the second one stands "
       "the unknown, and under the third one the data. The third box is shaded. A heading over the columns says "
       "obstruction, solution and data.")


@figure("n15-stei-problems", size=(FULL, 2.55), alt=ALT)
def draw(a):
    a.view(-4.3, 9.4, -3.95, 1.35)
    for x, t in zip(X, ("obstruction", "solution", "data")):
        a.text((x, 1.0), t, size="footnotesize", color="muted")
    for i, (name, sheaves, (m, d)) in enumerate(ROWS):
        y = -1.6 * i
        a.text((-3.0, y), name)
        for k, x in enumerate(X):
            box = [(x - W / 2, y - H / 2), (x + W / 2, y - H / 2), (x + W / 2, y + H / 2), (x - W / 2, y + H / 2)]
            if k == 2:
                a.polygon(box, fill="accent", opacity=0.2)
            a.path(box, closed=True, color="accent" if k == 2 else "muted", width=0.7)
            a.label((x, y + 0.26), sheaves[k], pos="center")
            a.label((x, y - 0.26), (rf"H^1(\Omega, {sheaves[0]})", m + r"\ ?", d)[k], pos="center", size="footnotesize")
        for x in X[:2]:
            a.arrow((x + W / 2 + 0.15, y), (x + 4 - W / 2 - 0.15, y), color="ink", width=0.7)
