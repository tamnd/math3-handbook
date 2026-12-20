"""F5, Chapter 11, fig:tdeg-finite-extension. The strings sigma and tau after each step of KleenePost.

One row for each of the eight steps: the step, the program, the input x, the strings sigma and tau as cells, and
the output of the run (a dash when no run halts). The new bit of the own string is boxed, and the bits that the
run fixes in the other string are shaded. The program runs kleene_post, the mirror of KleenePostSteps, and checks
the steps of the text: at step 0 sigma = 1, at step 4 the output 3 with tau = 1111, and the final strings
111010 and 111100.
"""

from f5tdeg import NAMES, OPPONENTS, kleene_post

from mhb.figlib import FULL, figure, tint

(SIGMA, TAU), STEPS = kleene_post(OPPONENTS)
assert len(STEPS) == 8 and SIGMA == [1, 1, 1, 0, 1, 0] and TAU == [1, 1, 1, 1, 0, 0]
assert STEPS[0][2] == 0 and STEPS[0][4] == [1]
assert STEPS[4][1:3] == (3, 3) and STEPS[4][5] == [1, 1, 1, 1]
assert [s[2] for s in STEPS] == [0, 0, 0, 0, 3, 4, None, None]

ALT = ("A table of eight rows, steps 0 to 7. Columns: step, program, x, the string sigma, the string tau, and the "
       "output. Sigma grows 1, 11, 111, 111, 1110, 11101, 111010, 111010; tau grows 1, 11, 11, 111, 1111, 11110, "
       "11110, 111100. The outputs are 0, 0, 0, 0, 3, 4, dash, dash. The new bit of the own string is boxed and "
       "the bits fixed in the other string are shaded.")

RH, CW = 0.36, 0.34
X_STEP, X_PROG, X_X, X_SIG, X_TAU, X_OUT = 0.0, 1.0, 2.3, 2.9, 5.3, 7.7


def cells(c, bits, x0, y, new, fixed):
    for k, b in enumerate(bits):
        fill = tint("accent", 0.75) if k in fixed else None
        c.polygon([(x0 + k * CW, y - RH / 2), (x0 + (k + 1) * CW, y - RH / 2), (x0 + (k + 1) * CW, y + RH / 2),
                   (x0 + k * CW, y + RH / 2)], color="accent" if k == new else "light",
                  width=0.9 if k == new else 0.4, fill=fill)
        c.label((x0 + (k + 0.5) * CW, y), str(b), pos="center", size="scriptsize")


@figure("f5-tdeg-finite-extension", size=(FULL, 2.4), alt=ALT)
def finite_extension(c):
    c.view(-0.4, 8.4, -8.5 * RH, 1.0 * RH)
    y = 0.4 * RH
    for x, t in ((X_STEP, r"\text{step}"), (X_PROG + 0.3, r"\text{program}"), (X_X, "x"), (X_SIG + 1.0, r"\sigma"),
                 (X_TAU + 1.0, r"\tau"), (X_OUT, r"\text{out}")):
        c.label((x, y), t, pos="center", size="scriptsize", color="muted")
    prev = [[], []]
    for k, (i, x, out, _, sig, tau) in enumerate(STEPS):
        y = -(k + 0.5) * RH - 0.1
        own = i % 2
        strs = [sig, tau]
        fixed = set(range(len(prev[1 - own]), len(strs[1 - own])))
        c.label((X_STEP, y), str(i), pos="center", size="scriptsize")
        c.label((X_PROG + 0.3, y), rf"\mathtt{{{NAMES[i // 2]}}}", pos="center", size="scriptsize")
        c.label((X_X, y), str(x), pos="center", size="scriptsize")
        for side, x0 in ((0, X_SIG), (1, X_TAU)):
            cells(c, strs[side], x0, y, len(strs[side]) - 1 if side == own else -1,
                  fixed if side != own else set())
        c.label((X_OUT, y), "-" if out is None else str(out), pos="center", size="scriptsize")
        prev = strs
