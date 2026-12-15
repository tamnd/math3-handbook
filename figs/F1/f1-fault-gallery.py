"""F1, Chapter 12, fig:fault-gallery. Five wrong proofs, one for each common fault, with the faulty step marked.

(a) Starting from the claim: the chain goes from the claim to a true statement. (b) A missing case: multiplying by x
needs x > 0. (c) Quantifiers in the wrong order: m depends on n. (d) Dividing by a - b, which is 0. (e) Circular:
the base case of the proof of commutativity uses commutativity. The method: the program checks the numbers that the
panels show: the counterexample -3 < 1 with 9 > 1, the values a = b = 1 in (d), and the chain of (a) at a = 4, b = 1.
"""

from math import sqrt

from mhb.figlib import FULL, figure, tint

x, y = -3, 1
assert x < y and x * x > y * y
a = b = 1
assert (a + b) * (a - b) == b * (a - b) and a + b != b
a, b = 4, 1
assert (a + b) / 2 >= sqrt(a * b) and (a + b) ** 2 >= 4 * a * b and (a - b) ** 2 >= 0

PANELS = [
    ("starts from the claim", [r"$\frac{a+b}{2} \geq \sqrt{ab}$", r"$\Rightarrow (a+b)^2 \geq 4ab$",
                               r"$\Rightarrow (a-b)^2 \geq 0$, true"], 0, "assumes the claim"),
    ("a missing case", [r"$x < y$", r"$\Rightarrow x^2 < xy < y^2$", r"but $-3 < 1$, $9 > 1$"], 1,
     r"needs $x > 0$"),
    ("quantifier order", [r"let $n \in \mathbb{N}$, $m = n + 1$", r"then $m > n$",
                          r"so $\exists m \, \forall n \; m > n$"], 2, r"$m$ depends on $n$"),
    ("division by zero", [r"$(a+b)(a-b) = b(a-b)$", r"$\Rightarrow a + b = b$", r"$\Rightarrow 2 = 1$"], 1,
     r"divides by $a - b = 0$"),
    ("circular", [r"case $n = 0$:", r"$m + 0 = 0 + m$", r"by commutativity"], 2, "uses the claim"),
]

ALT = ("Five small panels, each with three lines of a wrong proof; one line in each is in colour, with a note. (a) "
       "(a+b)/2 at least root ab, so (a+b) squared at least 4ab, so (a-b) squared at least 0, true; the first line "
       "is marked 'assumes the claim'. (b) x < y, so x squared < xy < y squared; marked 'needs x > 0'; then 'but "
       "-3 < 1 and 9 > 1'. (c) let n be natural, m = n + 1; then m > n; so there is m with m > n for all n; the last "
       "line is marked 'm depends on n'. (d) (a+b)(a-b) = b(a-b), so a + b = b, so 2 = 1; the middle line is marked "
       "'divides by a - b = 0'. (e) case n = 0: m + 0 = 0 + m by commutativity; marked 'uses the claim'.")

DY = 0.36


@figure("f1-fault-gallery", size=(FULL, 3.0), panels=5, cols=3, alt=ALT)
def gallery(*cs):
    for c, (title, lines, bad, note) in zip(cs, PANELS):
        c.rounded_rect(-0.1, -DY * 4 - 0.05, 2.3, 0.25, 0.06, color="muted", width=0.4, fill=tint("muted", 0.95))
        for k, line in enumerate(lines):
            col = "accent" if k == bad else "ink"
            c.text((0.0, -DY * k), line, pos="right", size="footnotesize", color=col)
        c.text((0.0, -DY * 3.2), note, pos="right", size="scriptsize", color="accent")
        c.caption = title
