"""F1, Chapter 12, fig:draft-and-final. A draft of the proof that a composite of surjections is surjective, beside
the final text.

(a) The draft: three chains of arrows, written from the goal back to the hypotheses: z in C, then a y with g(y) = z,
then an x with f(x) = y, and the word "done". (b) The final text: five sentences, from "Let z in C" to the claim. The
method: the program checks the proof on a small example, f(x) = x mod 3 from {0, ..., 5} onto {0, 1, 2} and
g(y) = y mod 2 from {0, 1, 2} onto {0, 1}, by finding the x of the proof for each z.
"""

from mhb.figlib import FULL, figure, tint

A, B, C = range(6), range(3), range(2)


def f(x):
    return x % 3


def g(y):
    return y % 2


for z in C:
    y = next(b for b in B if g(b) == z)
    x = next(a for a in A if f(a) == y)
    assert g(f(x)) == z

ALT = ("Two panels. (a) A draft in short notes: 'want: z in C is hit'; an arrow 'g onto' to 'y in B, g(y) = z'; an "
       "arrow 'f onto' to 'x in A, f(x) = y'; then 'g(f(x)) = z' and the word done. (b) The final proof in five "
       "sentences: Let z in C. Since g is surjective, there is y in B with g(y) = z. Since f is surjective, there is "
       "x in A with f(x) = y. Then (g after f)(x) = g(f(x)) = g(y) = z. So g after f is surjective.")

DRAFT = [r"want: $z \in C$ is hit", r"$y \in B$, $g(y) = z$", r"$x \in A$, $f(x) = y$", r"$g(f(x)) = z$, done"]
WHY = [r"$g$ onto", r"$f$ onto", "plug in"]
FINAL = [r"Let $z \in C$.",
         r"Since $g$ is surjective, there is $y \in B$",
         r"\quad with $g(y) = z$.",
         r"Since $f$ is surjective, there is $x \in A$",
         r"\quad with $f(x) = y$.",
         r"Then $(g \circ f)(x) = g(f(x)) = g(y) = z$.",
         r"So $g \circ f$ is surjective."]
assert len(DRAFT) == len(WHY) + 1


@figure("f1-draft-and-final", size=(FULL, 2.0), panels=2, ratios=(1, 1.45), alt=ALT)
def draft_final(a, b):
    a.rounded_rect(-0.2, -2.2, 2.6, 0.3, 0.08, color="muted", width=0.5, fill=tint("muted", 0.93))
    for k, line in enumerate(DRAFT):
        a.text((0.0, -0.65 * k), line, pos="right", size="footnotesize")
        if k < len(WHY):
            a.arrow((0.15, -0.65 * k - 0.15), (0.15, -0.65 * (k + 1) + 0.15), color="muted", width=0.6)
            a.text((0.25, -0.65 * k - 0.32), WHY[k], pos="right", size="scriptsize", color="muted")
    a.caption = "draft"
    b.rounded_rect(-0.2, -2.2, 3.9, 0.3, 0.08, color="ink", width=0.5, fill="white")
    for k, line in enumerate(FINAL):
        b.text((0.0, -0.335 * k), line, pos="right", size="footnotesize")
    b.caption = "final text"
