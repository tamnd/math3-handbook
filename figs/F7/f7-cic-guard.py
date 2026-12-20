"""F7, Chapter 9, fig:cic-guard. A fixpoint that passes the guard condition of def:cic-guard and one that fails.

ADD and BAD are the two Coq fixpoints of Section 9.4. The program finds the recursive calls in each body and checks
the guard: a call passes when its argument is the variable bound by the branch S k of the match. It then runs BAD on
1 with the rule of def:cic-guard (unfold when the argument is a constructor) and finds that the argument after each
unfolding is again S 0, so the run never ends.
"""

import re

from f7cic import fits, ktex

from mhb.figlib import FULL, figure

ADD = "fix add (n m : nat) {struct m} : nat := match m with O => n | S k => S (add n k) end"
BAD = "fix f (m : nat) : nat := match m with O => O | S k => f (S k) end"


def calls(code, name):
    """The last argument of each recursive call of name in the body of the fixpoint code."""
    body = code.split(":=", 1)[1]
    return [m.group(1).strip() for m in re.finditer(name + r" (?:n )?(\w|\(S k\))", body)]


def guarded(code, name):
    return all(a == "k" for a in calls(code, name))


assert calls(ADD, "add") == ["k"] and guarded(ADD, "add")
assert calls(BAD, "f") == ["(S k)"] and not guarded(BAD, "f")


def run_bad(n, limit):
    """Unfold f on the numeral n at most limit times; each unfolding matches S k and calls f on S k."""
    args = [n]
    for _ in range(limit):
        if args[-1] == 0:
            return args, True
        k = args[-1] - 1
        args.append(k + 1)
    return args, False


ARGS, ENDS = run_bad(1, 50)
assert not ENDS and set(ARGS) == {1}

H = 1.4
CODE = [(ktex(s.replace("{struct m}", "{ struct m }")).replace(r"\{ \mathrm{struct} \,m \}", r"\{\mathrm{struct}\,m\}"))
        for s in (ADD, BAD)]
assert all(fits(s, FULL - 0.2, "scriptsize") for s in CODE)
ALT = ("Two Coq fixpoints on nat, one above the other. Above, add, whose match on m calls add n k in the branch S k, "
       "marked passes, since k is a part of m. Below, f, which calls f on S k in the branch S k, marked refused, "
       "since S k is not a part of m. Last, the run of f on 1 without the guard: f 1 steps to f of S 0, which is f 1 "
       "again, with no end.")


@figure("f7-cic-guard", size=(FULL, H), alt=ALT)
def guard(c):
    c.view(0, FULL, 0, H)
    x0, dy = 0.1, 0.25
    y = H - 0.15
    for s, col, word in zip(CODE, ("series1", "series2"), ("passes: k is a part of m", "refused: S k is not a part of m")):
        c.label((x0, y), s, pos="right", gap=0, size="scriptsize", color="ink")
        c.text((x0 + 0.2, y - dy), word, pos="right", size="scriptsize", color=col)
        y -= 2 * dy + 0.05
    c.text((x0 + 0.2, y + 0.05), "without the guard:", pos="right", size="scriptsize", color="muted")
    c.label((x0 + 1.4, y + 0.05), ktex("f 1 → f (S 0) = f 1 → f (S 0)") + r" \to \cdots", pos="right", gap=0,
            size="scriptsize", color="series2")
