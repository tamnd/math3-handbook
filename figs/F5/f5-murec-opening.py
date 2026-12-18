"""F5, Chapter 4, fig:murec-opening. The circle of simulations between the models of computation.

Three boxes, register programs, Turing machines and partial recursive functions, with an arrow from one model to
another when every partial function computed in the first is computed in the second, labelled by the theorem that
proves it: thm:turm-simulates-regm and thm:turm-regm-simulates of Chapter 2, thm:murec-recursive-computable and
thm:murec-normal-form of Chapter 4. A dashed box for the λ-calculus, with dashed arrows, is Chapter 5. The program
checks one turn of the circle on small inputs: the term for addition, compiled into a register program (f5kit, after
examples/F5/mu), computes x + y, and U(s) read off the code s of a run of the program Add of Chapter 1 gives x + y. The run of the
compiled program is too long to code: the code of a run grows about twice as long with each configuration.
"""

from f5kit import ADD, M_ADD, m_compile, run, seq_code, seq_decode, trace

from mhb.figlib import FULL, figure

PROG = m_compile(M_ADD)
for x in range(3):
    for y in range(3):
        ok, steps, out = run(PROG, x, y)
        assert ok and out == x + y
# The code of a run grows about twice as long with each configuration, so U(s) is checked on the short runs of Add.
for x in range(2):
    for y in range(2):
        s = seq_code(*[seq_code(l, *regs) for l, regs in trace(ADD, x, y)])
        assert seq_decode(seq_decode(s)[-1])[1] == x + y      # U(s) reads R0 in the last configuration

ALT = ("Three rounded boxes in a triangle: register programs at the top left, Turing machines at the top right, and "
       "partial recursive functions at the bottom. Arrows in both directions join register programs and Turing "
       "machines, labelled as the two simulations of Chapter 2. Arrows in both directions join partial "
       "recursive functions and register programs: the compiler of this chapter one way, and Kleene's normal form "
       "the other. A dashed box for the lambda calculus at the bottom right, joined by dashed arrows, is Chapter 5.")


@figure("f5-murec-opening", size=(FULL, 2.5), alt=ALT)
def opening(c):
    c.view(-0.3, 6.3, -2.45, 0.55)
    B = {"reg": (0.0, 0.0, 1.8, 0.45, "register programs"), "tm": (4.2, 0.0, 6.0, 0.45, "Turing machines"),
         "rec": (1.6, -2.2, 4.4, -1.75, "partial recursive functions")}
    for key, (x0, y0, x1, y1, words) in B.items():
        c.rounded_rect(x0, y0, x1, y1, 0.1, color="accent", width=0.6)
        c.text(((x0 + x1) / 2, (y0 + y1) / 2), words, pos="center", size="small")
    c.arrow((1.85, 0.3), (4.15, 0.3), width=0.6)
    c.text((3.0, 0.32), "Chapter 2: the registers on a tape", pos="above", size="scriptsize", color="muted")
    c.arrow((4.15, 0.15), (1.85, 0.15), width=0.6)
    c.text((3.0, 0.13), "Chapter 2: the tape in registers", pos="below", size="scriptsize", color="muted")
    c.arrow((2.2, -1.7), (0.9, -0.05), width=0.6, color="accent")
    c.text((1.45, -0.9), "compiler", pos="left", size="footnotesize", color="accent")
    c.text((1.45, -1.12), "a program for each term", pos="left", size="scriptsize", color="muted")
    c.arrow((1.25, -0.05), (2.55, -1.7), width=0.6, color="accent")
    c.text((2.05, -0.72), "normal form", pos="right", size="footnotesize", color="accent")
    c.text((2.05, -0.94), "a search for the run", pos="right", size="scriptsize", color="muted")
    c.rounded_rect(4.75, -1.45, 6.2, -1.0, 0.1, color="muted", width=0.5, dash="dashed")
    c.text((5.475, -1.225), "λ-calculus", pos="center", size="small", color="muted")
    c.arrow((4.45, -1.85), (4.75, -1.35), width=0.5, dash="dashed", color="muted")
    c.arrow((5.4, -0.95), (5.1, -0.05), width=0.5, dash="dashed", color="muted")
    c.text((5.3, -0.5), "Chapter 5", pos="right", size="scriptsize", color="muted")
