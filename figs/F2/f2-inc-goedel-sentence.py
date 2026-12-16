"""F2, Chapter 11, fig:inc-goedel-sentence. The two cases of the first incompleteness theorem. Left: a derivation of
G_T gives a proof of Prov_T and, by the fixed point, of its negation, so T is inconsistent. Right: a derivation of
not G_T gives a proof of an existential sentence whose instances T all refutes, so T is not omega-consistent.

The program checks that the two panels fit side by side and that the boxes of a panel do not overlap.
"""

from mhb.figlib import FULL, figure, tint

W_CM = (FULL - 0.12) * 2.54
PANEL = 6.35
BW, BH = 2.95, 0.62
assert 2 * PANEL + 0.3 < W_CM
assert 2 * BW + 0.15 < PANEL

LEFT = [r"T \vdash G_T", r"T \vdash \mathrm{Prov}_T(\overline{\ulcorner G_T \urcorner})",
        r"T \vdash \neg \mathrm{Prov}_T(\overline{\ulcorner G_T \urcorner})", r"T \text{ is inconsistent}"]
RIGHT = [r"T \vdash \neg G_T", r"T \vdash \exists x \, \mathrm{Prf}_T(x, \overline{\ulcorner G_T \urcorner})",
         (r"T \vdash \neg \mathrm{Prf}_T(\bar{n}, \overline{\ulcorner G_T \urcorner})", r"\text{for each } n"),
         r"T \text{ is not } \omega\text{-consistent}"]
NOTES = [(r"\text{code } n", r"\text{fixed point}"), (r"\text{fixed point}", r"T \nvdash G_T")]

ALT = ("Two panels. Left panel: a box T proves G_T has two arrows down, labelled code n and fixed "
       "point, to boxes T proves Prov_T of the number of G_T and T proves its negation; both lead to a shaded box: "
       "T is inconsistent. Right panel: a box T proves not G_T has arrows, labelled fixed point and T does not prove "
       "G_T, to boxes T proves there is x with Prf_T(x, number of G_T) and T refutes Prf_T(n, number of G_T) for "
       "each n; both lead to a shaded box: T is not omega-consistent.")

H_IN = 1.8


def panel(c, x0, texs, notes):
    mid = x0 + PANEL / 2
    top, midy, low = 3.85, 2.2, 0.55
    xs = [x0 + 0.05 + BW / 2, x0 + PANEL - 0.05 - BW / 2]
    c.rounded_rect(mid - 1.2, top - BH / 2, mid + 1.2, top + BH / 2, 0.15, color="muted", width=0.6)
    c.label((mid, top), texs[0], pos="center", size="scriptsize")
    for j, (x, t, note) in enumerate(zip(xs, texs[1:3], notes)):
        h = BH + 0.3
        c.rounded_rect(x - BW / 2, midy - h / 2, x + BW / 2, midy + h / 2, 0.15, color="muted", width=0.6)
        if isinstance(t, tuple):
            c.label((x, midy + 0.15), t[0], pos="center", size="scriptsize")
            c.label((x, midy - 0.2), t[1], pos="center", size="scriptsize")
        else:
            c.label((x, midy), t, pos="center", size="scriptsize")
        xa = mid + (-0.6 if j == 0 else 0.6)
        c.arrow((xa, top - BH / 2), (x, midy + h / 2), color="muted", width=0.5)
        c.label((0.5 * (xa + x) + (-0.2 if j == 0 else 0.2), 0.5 * (top - BH / 2 + midy + h / 2)), note,
               pos="left" if j == 0 else "right", size="scriptsize", color="muted")
        c.arrow((x, midy - h / 2), (mid + (-0.6 if j == 0 else 0.6), low + BH / 2), color="muted", width=0.5)
    c.rounded_rect(mid - 1.7, low - BH / 2, mid + 1.7, low + BH / 2, 0.15, color="accent", width=0.6,
                   fill=tint("accent", 0.85))
    c.label((mid, low), texs[3], pos="center", size="scriptsize")


@figure("f2-inc-goedel-sentence", size=(FULL, H_IN), alt=ALT)
def goedel_sentence(c):
    W, H = (FULL - 0.12) * 2.54, (H_IN - 0.12) * 2.54
    c.view(0, W, 0, H)
    panel(c, 0.0, LEFT, NOTES[0])
    c.segment((W / 2, 0.2), (W / 2, H - 0.2), color="light", width=0.5)
    panel(c, W - PANEL, RIGHT, NOTES[1])
