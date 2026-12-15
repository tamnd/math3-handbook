"""D2, Chapter 3, fig:pst-stack-sort. One pass through a stack, for 231 and for 312.

Each small picture shows the output on the left, the stack in the middle with its top up, and the input not yet
read on the right, after each letter is read and at the end. Top row: 231 gives the output 213, which is not
sorted; 231 is the pattern that stops the stack. Bottom row: 312 gives 123. The method: the program runs the stack
sort of alg:pst-stack-sort, records the states, checks the two outputs, and checks for all permutations of [6]
that the output is sorted exactly when the permutation has no entries b, c, a in this order with a < b < c.
"""

from itertools import combinations, permutations

from mhb.figlib import FULL, figure, style, tint


def run(w):
    out, stack, states = [], [], []
    for i, x in enumerate(w):
        while stack and stack[-1] < x:
            out.append(stack.pop())
        stack.append(x)
        states.append((list(out), list(stack), list(w[i + 1:])))
    while stack:
        out.append(stack.pop())
    states.append((list(out), [], []))
    return out, states


def has231(w):
    return any(w[k] < w[i] < w[j] for i, j, k in combinations(range(len(w)), 3))


OUT1, S1 = run([2, 3, 1])
OUT2, S2 = run([3, 1, 2])
assert OUT1 == [2, 1, 3] and OUT2 == [1, 2, 3]
assert all((run(list(w))[0] == sorted(w)) != has231(w) for w in permutations(range(1, 7)))

ALT = ("Two rows of four small pictures. Each picture has a stack drawn as an open box, with a list of output "
       "letters on its left and input letters on its right. Top row for 231: the output ends as 2 1 3, with the "
       "1 out of order shaded. Bottom row for 312: the output ends as 1 2 3.")


def state(c, x0, y0, st, bad):
    out, stack, rest = st
    c.polyline([(x0 - 0.25, y0 + 1.05), (x0 - 0.25, y0), (x0 + 0.25, y0), (x0 + 0.25, y0 + 1.05)],
               color="ink", width=style.VECTOR)
    for k, v in enumerate(stack):
        c.label((x0, y0 + 0.17 + 0.33 * k), str(v), pos="center", size="footnotesize")
    for k, v in enumerate(out):
        x = x0 - 0.55 - 0.28 * (len(out) - 1 - k)
        if bad and k == 1 and len(out) == 3:
            c.polygon([(x - 0.13, y0 + 0.02), (x + 0.13, y0 + 0.02), (x + 0.13, y0 + 0.32), (x - 0.13, y0 + 0.32)],
                      fill=tint("accent", 0.6), color=None)
        c.label((x, y0 + 0.17), str(v), pos="center", size="footnotesize")
    for k, v in enumerate(rest):
        c.label((x0 + 0.5 + 0.28 * k, y0 + 0.75), str(v), pos="center", size="footnotesize", color="muted")


@figure("d2-pst-stack-sort", size=(FULL, 1.9), alt=ALT)
def stack_sort(c):
    for r, (states, w, bad) in enumerate(((S1, "231", True), (S2, "312", False))):
        y0 = -r * 1.5
        c.text((-0.9, y0 + 0.5), w, pos="center", size="footnotesize")
        for s, st in enumerate(states):
            state(c, 1.4 + 2.0 * s, y0, st, bad)
