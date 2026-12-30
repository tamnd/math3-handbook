"""F10, Chapter 10, fig:clto-fragments. Four nested fragments of geometric logic.

Each fragment allows a set of connectives: algebraic logic only equations, regular logic adds truth, meets and
"there is", coherent logic adds finite joins with the empty join, and geometric logic adds joins over any set. Each
fragment has a sample axiom from a theory whose axioms need it. The program records the connectives that each sample
uses, and checks that they lie in its fragment and not in the next smaller one.
"""

from mhb.figlib import FULL, figure

FRAGMENTS = ["algebraic", "regular", "coherent", "geometric"]
ADDS = {
    "algebraic": {"eq"},
    "regular": {"top", "and", "exists"},
    "coherent": {"or_finite", "bot"},
    "geometric": {"or_any"},
}
ALLOWED = {}
acc = set()
for f in FRAGMENTS:
    acc = acc | ADDS[f]
    ALLOWED[f] = set(acc)

SAMPLES = {
    "algebraic": ("groups", "m(x, i(x)) = e", {"eq"}),
    "regular": ("onto maps", "\\top \\vdash_{y} \\exists x \\, (f(x) = y)", {"top", "exists", "eq"}),
    "coherent": ("local rings", "0 = 1 \\vdash \\bot", {"eq", "bot"}),
    "geometric": ("torsion groups", "\\top \\vdash_{x} \\bigvee_{n \\ge 1} x^n = e", {"top", "or_any", "eq"}),
}
for k, f in enumerate(FRAGMENTS):
    used = SAMPLES[f][2]
    assert used <= ALLOWED[f]
    if k > 0:
        assert not used <= ALLOWED[FRAGMENTS[k - 1]]
for a, b in zip(FRAGMENTS, FRAGMENTS[1:]):
    assert ALLOWED[a] < ALLOWED[b]

NAMES = {
    "algebraic": "algebraic: equations",
    "regular": "regular: $\\top$, $\\wedge$, $\\exists$",
    "coherent": "coherent: finite $\\bigvee$, $\\bot$",
    "geometric": "geometric: $\\bigvee$ over any set",
}

ALT = ("Four nested rounded boxes. The innermost is algebraic logic, with equations, and a group axiom. Around it "
       "regular logic adds true, and, there is, with the axiom of an onto map. Next coherent logic adds finite or and "
       "false, with an axiom of local rings. The outermost, geometric logic, adds or over any set, with the axiom of "
       "torsion groups.")

W = 6.0
H0 = 0.5
BAND = 0.5


@figure("f10-clto-fragments", size=(FULL * 0.85, 2.0), alt=ALT)
def fragments(c):
    c.view(-0.75, W + 0.75, -0.55, H0 + 3 * BAND + 0.1)
    for k in reversed(range(4)):
        f = FRAGMENTS[k]
        x0, x1 = -0.2 * k, W + 0.2 * k
        y0, y1 = -0.15 * k, H0 + BAND * k
        c.rounded_rect(x0, y0, x1, y1, 0.12, color="ink" if k == 3 else "muted", width=0.6,
                       fill=None)
        y = y1 - 0.25
        c.text((x0 + 0.1, y), NAMES[f], pos="right", size="scriptsize")
        name, axiom, _ = SAMPLES[f]
        c.label((x1 - 0.1, y), f"\\text{{{name}: }} {axiom}", pos="left", size="scriptsize", color="accent")
