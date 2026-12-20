"""F7, Chapter 12, fig:lkern-defeq. The steps of the definitional equality check of def:lkern-defeq on one pair.

The pair is (fun p : Nat × Nat => (p.1, p.2)) q and q, with q a free variable of type Nat × Nat. STEPS holds, for
each of the steps 1 to 9 of def:lkern-defeq, what the step finds on this pair: "no" when it applies and fails,
"skip" when it does not apply, "yes" when it answers. The program checks that the steps are numbered 1 to 9 in the
order of the definition, that the only change of a term is the β-step inside step 3, and that the first answer is
step 9, η for structures, as Section 12.3 says. Lean 4.36.0 accepts the example p = (p.1, p.2) := rfl of that section.
"""

from mhb.figlib import FULL, figure

STEPS = [
    (1, "quick test", r"an application and a variable", "no"),
    (2, r"$s$ is $\mathrm{true}$", r"$s$ is $q$", "skip"),
    (3, r"whnf\_core, no $\delta$", r"$\beta$ gives $(q.1,\, q.2) \equiv q$", "no"),
    (4, "proof irrelevance", r"$\mathrm{Nat} \times \mathrm{Nat}$ is not a proposition", "skip"),
    (5, r"lazy $\delta$", r"no definition at the heads $\mathrm{Prod.mk}$ and $q$", "skip"),
    (6, "same constant", r"the left side is not a constant", "no"),
    (7, "applications", r"$q$ is not an application", "no"),
    (8, r"$\eta$ for functions", r"no $\lambda$ on either side", "skip"),
    (9, r"$\eta$ for structures", r"$q.1 \equiv q.1$ and $q.2 \equiv q.2$", "yes"),
]
assert [n for n, *_ in STEPS] == list(range(1, 10))
assert [n for n, _, what, _ in STEPS if "gives" in what] == [3]
assert [a for *_, a in STEPS].index("yes") + 1 == 9
COLOR = {"no": "ink", "skip": "muted", "yes": "series2"}

ROW = 0.25
H = 0.45 + ROW * len(STEPS)
X = [0.12, 0.3, 1.75, 4.95]
ALT = ("A table of the nine steps of the definitional equality check on the term fun p => (p.1, p.2) applied to q, "
       "against q. Step 1, the quick test, fails. Step 2 does not apply. Step 3 makes a beta step, which gives the pair "
       "q.1, q.2 against q, and fails. Steps 4 and 5 do not apply, since the type is not a proposition and no head has "
       "a definition. Steps 6 and 7 fail, since the heads differ. Step 8 does not apply. Step 9, eta for structures, "
       "compares q.1 with q.1 and q.2 with q.2 and answers yes.")


@figure("f7-lkern-defeq", size=(FULL, H), alt=ALT)
def defeq(c):
    c.view(0, FULL, 0, H)
    c.text((X[0], H - 0.15), r"$(\mathrm{fun}\ p : \mathrm{Nat} \times \mathrm{Nat} \Rightarrow (p.1,\, p.2))\ q"
           r" \equiv q$", pos="right", size="scriptsize", color="ink")
    c.segment((X[0], H - 0.3), (FULL - 0.05, H - 0.3), color="light", width=0.4)
    for i, (n, name, what, ans) in enumerate(STEPS):
        y = H - 0.45 - i * ROW
        col = COLOR[ans]
        c.text((X[0], y), str(n), pos="center", size="scriptsize", color=col)
        c.text((X[1], y), name, pos="right", size="scriptsize", color=col)
        c.text((X[2], y), what, pos="right", size="scriptsize", color=col)
        c.text((X[3], y), ans, pos="right", size="scriptsize", color=col)
