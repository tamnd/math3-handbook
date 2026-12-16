"""F4, Chapter 11, fig:m3l-attribute. A tied declaration and its entry in book.json.

The code is lines 27 to 32 of Math3Test/Fixture.lean of math3-lean at the commit 58fce46 (tag v0.2.8), and the fields are
those of the entry Math3Test.double_add in tests/golden/fixture.json, the output of bookexport --no-git on that module.
Only some fields are drawn.
"""

from mhb.figlib import FULL, figure, style, tint


def tt(s):
    for a, b in (("\\", r"\textbackslash{}"), ("_", r"\_"), ("$", r"\$"), ("{", r"\{"), ("}", r"\}"),
                 ("#", r"\#"), ("%", r"\%"), ("&", r"\&"), ("^", r"\^{}"), ("~", r"\~{}")):
        s = s.replace(a, b)
    return r"\texttt{" + s.replace(" ", r"\ ") + "}"


CODE = [
    (27, "/-- **Theorem (double of a sum).** For natural numbers $m$ and $n$,"),
    (28, "$2(m + n) = 2m + 2n$. -/"),
    (29, '@[book "thm:double-add"]'),
    (30, "theorem double_add (m n : Nat) : double (m + n) = double m + double n := by"),
    (31, "  unfold double"),
    (32, "  omega"),
]
FROM = [('"label": "thm:double-add"', "the attribute, line 29"),
        ('"name": "Math3Test.double_add"', "the namespace and line 30"),
        ('"file": "Math3Test/Fixture.lean"', "the module"),
        ('"lines": [27, 32]', "the range, docstring included"),
        ('"axioms": ["propext", "Quot.sound"]', "the proof term of lines 30 to 32")]
COMPUTED = ['"kind": "theorem"', '"status": "proved"']

ALT = ("At the top, six lines of Lean, numbered 27 to 32: a docstring, the attribute book with the label "
       "thm:double-add, the theorem double_add and its proof by unfold and omega. Below, two boxes of fields of "
       "the entry in book.json. The left box holds the fields copied from the declaration: label thm:double-add, "
       "name Math3Test.double_add, file Math3Test/Fixture.lean, lines 27 to 32, and axioms propext and Quot.sound. "
       "Next to each field, its source: the attribute, the theorem line, the module, the range and the "
       "proof term. The right box holds the computed fields: kind theorem and status proved.")


@figure("f4-m3l-attribute", size=(FULL, 2.5), aspect="auto", alt=ALT)
def attribute(c):
    top, dy = 5.75, 0.36
    c.rounded_rect(0.0, top - dy * 5 - 0.3, 10.6, top + 0.3, 0.06, color="muted", width=style.CTRL,
                   fill=tint("muted", 0.92))
    c.text((0.1, top + 0.48), tt("Math3Test/Fixture.lean"), pos="right", size="tiny", color="muted")
    ys = {}
    for k, (n, line) in enumerate(CODE):
        y = top - k * dy
        ys[n] = y
        c.text((0.45, y), str(n), pos="left", size="tiny", color="muted")
        c.text((0.55, y), tt(line), pos="right", size="scriptsize")
    # fields copied from the declaration
    bx0, bx1, btop = 0.0, 7.2, 3.05
    c.rounded_rect(bx0, btop - 0.42 * (len(FROM) - 1) - 0.28, bx1, btop + 0.2, 0.06, color="series1", width=style.CTRL,
                   fill=tint("series1", 0.88))
    c.text((bx0 + 0.1, btop + 0.38), "copied from the declaration", pos="right", size="tiny", color="series1")
    for k, (field, src) in enumerate(FROM):
        y = btop - 0.42 * k - 0.05
        c.text((bx0 + 0.15, y), tt(field), pos="right", size="scriptsize")
        c.text((bx0 + 4.3, y), "from " + src, pos="right", size="tiny", color="muted")
    # computed fields
    cx0, cx1, ctop = 7.5, 10.6, 3.05
    c.rounded_rect(cx0, ctop - 0.42 * (len(COMPUTED) - 1) - 0.28, cx1, ctop + 0.2, 0.06, color="series2",
                   width=style.CTRL, fill=tint("series2", 0.88))
    c.text((cx0 + 0.1, ctop + 0.38), "computed from the others", pos="right", size="tiny", color="series2")
    for k, field in enumerate(COMPUTED):
        c.text((cx0 + 0.15, ctop - 0.42 * k - 0.05), tt(field), pos="right", size="scriptsize")
