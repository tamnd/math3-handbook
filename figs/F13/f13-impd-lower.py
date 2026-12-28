"""F13, Chapter 12, fig:impd-lower. The jumps above Omega, and what the collapsing function makes of them.
"""

from mhb.figlib import FULL, figure

# (name, the same ordinal to the base Omega, the value of the collapsing function); the values are those of thm:impd-psi-values
STEPS = [(r"\Omega_0", r"\Omega + 1", r"\varepsilon_{\varphi_2(0)+1}"), (r"\Omega_1", r"\Omega \cdot \omega", r"\varphi_2(\omega)"),
         (r"\Omega_2", r"\Omega^{\omega}", r"\varphi_{\omega}(0)"), (r"\Omega_3", r"\Omega^{\Omega^{\omega}}", r"\psi(\Omega_3)")]

HI = 1.75
ALT = ("Two horizontal lines. On the upper one are four points with the names Omega with the index 0, 1, 2 and 3, and above them the same ordinals written with Omega: Omega plus 1, Omega times omega, Omega to the power omega, and Omega to the power Omega to the power omega. "
       "Then come dots and the limit, the epsilon number after Omega. Curved arrows with the word jump lead from each point to the next one. From each point an arrow with psi leads down to the lower line. There the values are the epsilon number after the first value of the function with index 2, "
       "the value of this function at omega, the first value of the function with index omega, psi of Omega with index 3, then dots and the value of psi at the limit. Gray marks on the lower line show epsilon zero and the first value of the function with index 2 at the left end, before all of them, and Gamma zero between the third and the fourth value.")


@figure("f13-impd-lower", size=(FULL, HI), alt=ALT)
def lower(c):
    w, h = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, w, 0, h)
    up, lo = 2.85, 0.85
    xs = [3.0 + 2.3 * i for i in range(4)]
    lim = w - 0.85
    dots = (xs[-1] + lim) / 2 - 0.05
    for y in (up, lo):
        c.segment((xs[0] if y == up else 0.35, y), (dots - 0.25, y), color="muted", width=0.6)
        c.label((dots, y), r"\cdots", pos="center", size="small", color="muted")
    for x, (n, big, small) in zip(xs, STEPS):
        c.point((x, up), color="ink", r=2.1)
        c.point((x, lo), color="accent", r=2.1)
        c.label((x + 0.1, up - 0.32), n, pos="right", size="small", gap=0)
        c.label((x, up + 0.95), big, pos="center", size="small", color="muted")
        c.arrow((x, up - 0.13), (x, lo + 0.14), color="accent", width=1.2)
        c.label((x + 0.08, (up + lo) / 2 - 0.1), r"\psi", pos="right", size="small", color="accent")
        c.label((x, lo - 0.45), small, pos="center", size="small", color="accent")
    for x, u in zip(xs, xs[1:]):
        c.path([(x + 0.1, up + 0.16), (x + 0.55, up + 0.42), ((x + u) / 2, up + 0.5), (u - 0.55, up + 0.42), (u - 0.12, up + 0.17)], color="ink", width=0.9, arrow="->", smooth=True)
        c.text(((x + u) / 2, up + 0.75), "jump", size="footnotesize", color="muted")
    c.point((lim, up), hollow=True, r=2.3)
    c.point((lim, lo), hollow=True, color="accent", r=2.3)
    c.label((lim, up + 0.45), r"\varepsilon_{\Omega + 1}", pos="center", size="small")
    c.label((lim, lo - 0.45), r"\psi(\varepsilon_{\Omega + 1})", pos="center", size="small", color="accent")
    c.arrow((lim, up - 0.14), (lim, lo + 0.15), color="accent", width=0.8, dash="dashed")
    for x, t in ((0.6, r"\varepsilon_0"), (1.6, r"\varphi_2(0)"), (xs[2] + 1.15, r"\Gamma_0")):
        c.segment((x, lo - 0.1), (x, lo + 0.1), color="muted", width=0.9)
        c.label((x, lo + 0.36), t, pos="center", size="footnotesize", color="muted", halo=True)
