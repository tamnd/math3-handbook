"""F7, Chapter 7, fig:dept-nbe. Normalization by evaluation on the term (λf x. f (f x)) (λy. succ y).

Evaluation turns the term into a value: here a closure that waits for x. Read-back applies the closure to a fresh
variable x, which is a neutral value, gets the neutral value succ (succ x), and quotes it back into the normal form
λx. succ (succ x). The program runs the evaluator of f7dept on the term, checks each stage, and checks that the
result is the one ExampleNormalize in examples/F7/dept prints.
"""

from f7dept import app, evaluate, lam, quote, show, var

from mhb.figlib import FULL, figure

TERM = app(lam("f", lam("x", app(var("f"), app(var("f"), var("x"))))), lam("y", app(var("succ"), var("y"))))
VAL = evaluate({}, TERM)
assert VAL[0] == "vlam" and VAL[1] == "x"
BODY = VAL[2](("nvar", "x"))
assert BODY == ("napp", ("nvar", "succ"), ("napp", ("nvar", "succ"), ("nvar", "x")))
NF = show(quote({"succ"}, VAL))
assert NF == "λx. succ (succ x)", NF
H = 1.85
STAGES = [
    (r"\text{term}", r"(\lambda f\,x.\,f\,(f\,x))\,(\lambda y.\,\mathrm{succ}\,y)", "ink"),
    (r"\text{value}", r"\mathsf{closure}\ x \mapsto \ldots", "series1"),
    (r"\text{neutral}", r"\mathrm{succ}\,(\mathrm{succ}\,x)", "series1"),
    (r"\text{normal form}", r"\lambda x.\,\mathrm{succ}\,(\mathrm{succ}\,x)", "series3"),
]
STEPS = [r"\text{eval}", r"\text{apply to fresh } x", r"\text{quote}"]
ALT = ("Four boxes in two rows, joined by arrows that go round clockwise from the top left. The term (lambda f x dot "
       "f (f x)) (lambda y dot succ y); an arrow eval to the value, a closure x maps to and so on; an arrow apply to "
       "fresh x to the neutral value succ (succ x); an arrow quote to the normal form lambda x dot succ (succ x).")


@figure("f7-dept-nbe", size=(FULL, H), alt=ALT)
def nbe(c):
    c.view(0, FULL, 0, H)
    pos = [(1.0, H - 0.34), (4.15, H - 0.34), (4.15, 0.34), (1.0, 0.34)]
    w = 1.9
    for (head, body, col), (x, y) in zip(STAGES, pos):
        c.rounded_rect(x - w / 2, y - 0.3, x + w / 2, y + 0.3, 0.05, color=col, width=0.6)
        c.label((x, y + 0.13), head, pos="center", size="scriptsize", color="muted")
        c.label((x, y - 0.08), body, pos="center", size="scriptsize")
    for (p, q), word in zip(zip(pos, pos[1:]), STEPS):
        if p[1] == q[1]:
            s = 1 if q[0] > p[0] else -1
            a, b = (p[0] + s * (w / 2 + 0.05), p[1]), (q[0] - s * (w / 2 + 0.05), q[1])
            c.arrow(a, b, color="muted", width=0.6)
            c.label(((a[0] + b[0]) / 2, a[1] + 0.02), word, pos="above", size="scriptsize", color="muted")
        else:
            a, b = (p[0], p[1] - 0.35), (q[0], q[1] + 0.35)
            c.arrow(a, b, color="muted", width=0.6)
            c.label((a[0] + 0.06, (a[1] + b[1]) / 2), word, pos="right", size="scriptsize", color="muted", gap=0)
