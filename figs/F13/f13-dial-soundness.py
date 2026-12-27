"""F13, Chapter 7, fig:dial-soundness. The terms for modus ponens with an assumption C that both premises use, so that two
challenges to C are joined.
"""

from mhb.figlib import FULL, figure, tint

HI = 2.95
ALT = ("At the top a box with the assumption C and its witness u. Below it on the left a box for the proof of A to B with the terms V and "
       "X, on the right a box for the proof of A with the term a. At the bottom a box for B with the witness V a. Thin arrows lead down: u goes "
       "from C to both proofs, V and a go to B. Thick arrows lead up: the challenge y enters at the bottom. The pair a, y goes to the left proof, "
       "and X a y goes to the right proof. The left proof sends s, the right proof sends s prime, both to a small box with the word if, "
       "and one arrow goes from it to C.")


@figure("f13-dial-soundness", size=(FULL, HI), alt=ALT)
def soundness(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    m = W / 2
    top, mid, low = H - 0.4, 3.05, 0.95
    lx, rx = m - 3.6, m + 3.6

    def box(x, y, w, h, tex, **kw):
        c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.1, width=0.7, **({"fill": "white", "color": "ink"} | kw))
        c.label((x, y), tex, pos="center", size="small")

    def down(p, q):
        c.arrow(p, q, width=0.6, color="muted")

    def up(p, q):
        c.arrow(p, q, width=1.3, color="accent")

    box(m, top, 2.6, 0.7, r"C \colon \ u")
    box(m, 4.75, 0.8, 0.6, r"\mathrm{if}", fill=tint("accent", 0.8), color="accent")
    box(lx, mid, 3.0, 0.7, r"A \rightarrow B \colon \ V, X")
    box(rx, mid, 3.0, 0.7, r"A \colon \ a")
    box(m, low, 3.0, 0.7, r"B \colon \ V a")
    for x, s in ((lx, -1), (rx, 1)):
        down((m + s * 1.4, top), (x + s * 0.6, mid + 0.45))
        c.label((m + s * 3.35, 5.15), "u", pos="center", size="footnotesize", color="muted")
        down((x + s * 0.5, mid - 0.45), (m + s * 1.6, low - 0.1))
        up((m + s * 0.9, low + 0.45), (x - s * 0.9, mid - 0.45))
        up((x - s * 0.6, mid + 0.45), (m + s * 0.5, 4.65))
    c.label((m - 3.35, 1.75), "V", pos="center", size="footnotesize", color="muted")
    c.label((m + 3.35, 1.75), "a", pos="center", size="footnotesize", color="muted")
    c.label((m - 1.25, 2.1), "a, y", pos="center", size="footnotesize", color="accent")
    c.label((m + 1.35, 2.1), "X a y", pos="center", size="footnotesize", color="accent")
    c.label((m - 1.5, 3.85), "s", pos="center", size="footnotesize", color="accent")
    c.label((m + 1.5, 3.85), "s'", pos="center", size="footnotesize", color="accent")
    up((m, 5.1), (m, top - 0.42))
    up((m, 0.02), (m, low - 0.4))
    c.label((m + 0.25, 0.22), "y", pos="center", size="footnotesize", color="accent")
    c.text((0.1, 0.55), "thin: witnesses go down", pos="right", size="footnotesize", color="muted", gap=0)
    c.text((0.1, 0.15), "thick: challenges go up", pos="right", size="footnotesize", color="accent", gap=0)
