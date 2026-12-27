"""N15, Chapter 9, fig:ochr-three. The three cases of the theorem on exact sequences with two coherent members."""

from mhb.figlib import FULL, figure

COLS = {"F": 0.0, "G": 4.0, "H": 8.0}
TEX = {"F": r"\mathcal{F}", "G": r"\mathcal{G}", "H": r"\mathcal{H}"}
# name of the case, the member to find, and what each member gives (or gets)
CASES = [
    ("(a)", "F", {"F": "f_l = \\sum_i c_{li}g_i", "G": "g_i", "H": "\\mathcal{R}(\\beta g_i) \\ni c_l"}),
    ("(b)", "H", {"F": "f_j", "G": "\\mathcal{R}(g_i, f_j)", "H": "\\mathcal{R}(h_i)"}),
    ("(c)", "G", {"F": "\\mathcal{R}(f_l) \\ni d_m", "G": "\\sum_l d_{ml}c_l", "H": "\\mathcal{R}(\\beta g_i) \\ni c_l"}),
]
W, H = 2.6, 1.1

ALT = ("Three rows, each with three boxes for the sheaves F, G and H and arrows from left to right. In the first row "
       "the box of F is not shaded, in the second the box of H, in the third the box of G. The shaded boxes are known. "
       "In each box stand the generators or relations that the proof uses.")


@figure("n15-ochr-three", size=(FULL, 2.7), alt=ALT)
def draw(a):
    a.view(-2.4, 9.6, -5.15, 0.95)
    for i, (name, unknown, notes) in enumerate(CASES):
        y = -2.1 * i
        a.label((-1.75, y), name, pos="center")
        for s, x in COLS.items():
            box = [(x - W / 2, y - H / 2), (x + W / 2, y - H / 2), (x + W / 2, y + H / 2), (x - W / 2, y + H / 2)]
            if s != unknown:
                a.polygon(box, fill="accent", opacity=0.2)
            a.path(box, closed=True, color="accent" if s == unknown else "muted", width=1.1 if s == unknown else 0.6)
            a.label((x, y + 0.26), TEX[s], pos="center")
            a.label((x, y - 0.25), notes[s], pos="center", size="footnotesize")
        for x in (0.0, 4.0):
            a.arrow((x + W / 2 + 0.15, y), (x + 4 - W / 2 - 0.15, y), color="ink", width=0.7)
        a.label((6.0, y), r"\beta", pos="above", size="footnotesize", gap=2)
