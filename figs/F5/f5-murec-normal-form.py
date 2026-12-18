"""F5, Chapter 4, fig:murec-normal-form. Kleene's normal form U(mu s [T_k(e, x, s)]) as a pipeline.

A counter feeds s = 0, 1, 2, ... with fixed e and x into the primitive recursive test T_k; the first s that passes goes
to the primitive recursive U, which reads R0 in the last configuration. Only the loop around T_k is unbounded. The
program checks the pipeline on the program Add of Chapter 1 on small inputs. The code of a run is huge (210 digits
for the input 1, 0), so the program tests the 199 numbers below the code instead of all of them: none passes, the code
passes, and U gives x + y.
"""

from f5kit import ADD, halted, seq_code, seq_decode, start, step, trace

from mhb.figlib import FULL, figure, tint


def code(c):
    return seq_code(c[0], *c[1])


def t_pred(prog, x, s):
    zs = seq_decode(s)
    if not zs or zs[0] != code(start(prog, *x)):
        return False
    for i, z in enumerate(zs):
        e = seq_decode(z)
        c = (e[0], tuple(e[1:]))
        if halted(prog, c):
            return i == len(zs) - 1
        if i + 1 == len(zs) or zs[i + 1] != code(step(prog, c)):
            return False
    return False


for x, y in [(0, 0), (0, 1), (1, 0), (1, 1)]:
    s = seq_code(*[code(c) for c in trace(ADD, x, y)])
    assert not any(t_pred(ADD, (x, y), s - d) for d in range(1, 200))
    assert t_pred(ADD, (x, y), s) and seq_decode(seq_decode(s)[-1])[1] == x + y

ALT = ("A pipeline from left to right. A box s = 0, 1, 2, ... feeds a diamond-shaped test T_k(e, x, s), with e and x "
       "coming in from above. The arrow marked no goes back to the counter as s + 1; the arrow marked yes goes on to a "
       "box U(s), which outputs the value. The test and U are shaded as primitive recursive; only the loop is "
       "unbounded.")


@figure("f5-murec-normal-form", size=(FULL, 1.9), alt=ALT)
def normal_form(c):
    c.view(-0.1, 6.5, -1.1, 1.0)
    pr = tint("accent", 0.85)
    c.rounded_rect(0.0, -0.2, 1.3, 0.2, 0.08, color="ink", width=0.5)
    c.label((0.65, 0.0), r"s = 0, 1, 2, \ldots", pos="center", size="footnotesize")
    c.polygon([(2.0, 0.0), (2.9, 0.42), (3.8, 0.0), (2.9, -0.42)], fill=pr, color="accent", width=0.5)
    c.label((2.9, 0.0), r"T_k(e, x, s)?", pos="center", size="footnotesize")
    c.arrow((1.3, 0.0), (2.0, 0.0), width=0.5)
    c.arrow((2.9, 0.85), (2.9, 0.43), width=0.5, color="muted")
    c.label((2.9, 0.85), r"e,\ x", pos="above", size="footnotesize", color="muted")
    c.rounded_rect(4.5, -0.2, 5.3, 0.2, 0.08, color="accent", width=0.5, fill=pr)
    c.label((4.9, 0.0), r"U(s)", pos="center", size="footnotesize")
    c.arrow((3.8, 0.0), (4.5, 0.0), width=0.5, color="accent")
    c.text((4.15, 0.02), "yes", pos="above", size="scriptsize", color="accent")
    c.arrow((5.3, 0.0), (6.0, 0.0), width=0.5)
    c.label((6.0, 0.0), r"\varphi^{(k)}_e(x)", pos="right", size="footnotesize")
    c.path([(2.9, -0.43), (2.9, -0.75), (0.65, -0.75)], width=0.5, color="ink")
    c.arrow((0.65, -0.75), (0.65, -0.21), width=0.5)
    c.text((1.8, -0.75), "no: try s + 1", pos="below", size="scriptsize")
    c.text((3.2, -0.95), "shaded: primitive recursive; only the loop is unbounded", pos="right", size="scriptsize",
           color="muted")
