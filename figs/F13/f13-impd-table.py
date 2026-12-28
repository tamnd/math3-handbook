"""F13, Chapter 12, fig:impd-table. The theories of the table of Section 12.8 as steps, by their ordinals.
"""

from mhb.figlib import FULL, figure

ROWS = [(r"\omega^{\omega}", r"$\mathsf{RCA}_0$, $\mathsf{WKL}_0$"),
        (r"\varepsilon_0", r"$\mathsf{PA}$, $\mathsf{ACA}_0$"),
        (r"\Gamma_0", r"$\mathsf{ATR}_0$, universes without W-types"),
        (r"\psi(\varepsilon_{\Omega + 1})", r"$\mathsf{ID}_1$, $\Pi^1_1\text{-}\mathsf{CA}_0$ without parameters"),
        (r"\psi_0(\Omega_{\omega})", r"$\Pi^1_1\text{-}\mathsf{CA}_0$, $\mathsf{ID}_{<\omega}$"),
        (r"\psi_0(\varepsilon_{\Omega_{\omega} + 1})", r"$\Pi^1_1\text{-}\mathsf{CA} + \mathsf{BI}$"),
        (r"\psi_0(\varepsilon_{\mathrm{I} + 1})", r"$\Delta^1_2\text{-}\mathsf{CA} + \mathsf{BI}$, one universe with W-types")]
OWN = 3   # the row of this chapter

HI = 2.75
ALT = ("Seven bars above each other, and each bar is longer than the one below it. The ordinal stands at the left of its bar, and the theories stand in the bar. From below: omega to the omega with the two weakest theories of Chapter 10; epsilon zero with Peano arithmetic and arithmetical comprehension; "
       "Gamma zero with arithmetical transfinite recursion and type theory with universes but without W-types; then, in color, the ordinal of Bachmann and Howard with the theory of one inductive definition and comprehension without parameters. "
       "Above it are comprehension for one quantifier over sets with finitely many repeated definitions, the same comprehension with bar induction, and at the top the next stronger comprehension with bar induction and type theory with one universe and W-types.")


@figure("f13-impd-table", size=(FULL, HI), alt=ALT)
def table(c):
    w, h = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, w, 0, h)
    x0, dy = 2.75, (h - 0.1) / len(ROWS)
    for i, (o, t) in enumerate(ROWS):
        y = 0.05 + dy * (i + 0.5)
        x1 = x0 + 5.0 + (w - 0.1 - x0 - 5.0) * i / (len(ROWS) - 1)
        own = i == OWN
        c.rounded_rect(x0, y - 0.36, x1, y + 0.36, 0.08, color="accent" if own else "muted", width=1.4 if own else 0.7, fill="white", layer=4)
        c.label((x0 - 0.2, y), o, pos="left", size="small", color="accent" if own else "ink", gap=0)
        c.text((x0 + 0.2, y), t, pos="right", size="small", gap=0)
