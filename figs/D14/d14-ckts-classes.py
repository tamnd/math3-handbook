"""D14, Chapter 6, fig:ckts-classes. The chain of the classes of the chapter, with the strict inclusions."""

from mhb.figlib import FULL, figure, tint

CHAIN = [r"\mathrm{AC}^0", r"\mathrm{NC}^1", r"\mathrm{L}", r"\mathrm{NL}", r"\mathrm{AC}^1", r"\mathrm{NC}^2",
         r"\mathrm{NC}", r"\mathrm{P}", r"\mathrm{BPP}", r"\mathrm{P/poly}"]
STRICT = {0, 8}   # the places of the inclusions that are strict by the theorems of the chapter
assert len(CHAIN) == 10 and max(STRICT) == len(CHAIN) - 2

ALT = ("A row of ten boxes from left to right, joined by lines: AC 0, NC 1, L, NL, AC 1, NC 2, NC, P, BPP and P/poly. "
       "Each class is contained in the next one. Colored signs for not equal stand above the first line, between AC 0 and NC 1, and "
       "above the last line, between BPP and P/poly. A brace below the boxes from NC 1 to BPP has the text this book "
       "does not decide which are strict. The first and the last box are colored.")


@figure("d14-ckts-classes", size=(FULL, 1.3), alt=ALT)
def classes(c):
    half = [0.36, 0.36, 0.25, 0.27, 0.36, 0.36, 0.33, 0.25, 0.4, 0.55]
    x, at = 0.0, []
    for k, w in enumerate(half):
        x += w + (0 if k == 0 else half[k - 1] + (0.55 if k - 1 in STRICT else 0.32))
        at.append(x)
    for k in range(9):
        a, b = at[k] + half[k], at[k + 1] - half[k + 1]
        c.segment((a, 0), (b, 0), width=0.8)
        if k in STRICT:
            c.label(((a + b) / 2, 0.02), r"\neq", pos="above", color="accent")
    for k, (p, w) in enumerate(zip(at, half)):
        c.rounded_rect(p - w, -0.26, p + w, 0.26, 0.08, fill=tint("accent", 0.7) if k in (0, 9) else "white")
        c.label((p, 0), CHAIN[k], pos="center", size="footnotesize")
    left, right, y = at[1] - half[1], at[8] + half[8], -0.5
    c.segment((left, y + 0.12), (left, y), width=0.6, color="muted")
    c.segment((right, y + 0.12), (right, y), width=0.6, color="muted")
    c.segment((left, y), (right, y), width=0.6, color="muted")
    c.text(((left + right) / 2, y), "this book does not decide which are strict", pos="below", size="footnotesize",
           color="muted")
    c.view(-0.45, at[-1] + 0.65, -0.95, 0.45)
