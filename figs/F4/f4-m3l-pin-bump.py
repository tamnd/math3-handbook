"""F4, Chapter 11, fig:m3l-pin-bump. A renamed lemma of Mathlib in three stages.

The lemma is Nat.infinite_setOf_prime, renamed to Nat.infinite_setOfPred_prime. At Mathlib v4.36.0, the pin of
math3-lean, Mathlib/Data/Nat/PrimeFin.lean line 30 reads
@[deprecated (since := "2026-07-09")] alias infinite_setOf_prime := infinite_setOfPred_prime, and a use of the old
name gives the warning drawn here (checked on server3). The style guide of Mathlib says that deprecated declarations
can be deleted after six months, so from 9 January 2027 the alias may be gone; the error drawn for that stage is the
one Lean gives for an unknown constant. The first stage shows the time before the rename, when the new name did not
exist.
"""

from mhb.figlib import FULL, figure, style, tint


def tt(s):
    return r"\texttt{" + s.replace("_", r"\_") + "}"


STAGES = ["before 9 July 2026", "from 9 July 2026 (the pin, v4.36.0)", "from 9 January 2027"]
OLD = [("compiles", "ink"), ("warning: deprecated,", "series2"), ("error: Unknown constant", "series2")]
OLD2 = ["", r"so \texttt{--wfail} fails", "(if the alias is deleted)"]
NEW = [("unknown name", "muted"), ("compiles", "ink"), ("compiles", "ink")]

ALT = ("Three columns, one per stage of a renamed lemma of Mathlib: before 9 July 2026, from 9 July 2026, which "
       "includes the pin v4.36.0, and from 9 January 2027. The first row uses the old name "
       "Nat.infinite_setOf_prime: it compiles in the first stage, gives a deprecation warning in the second, so that "
       "a build with --wfail fails, and gives the error Unknown constant in the third if the alias is deleted. The "
       "second row, in teal, uses the new name Nat.infinite_setOfPred_prime: it does not exist in the first stage "
       "and compiles in the second and third.")


@figure("f4-m3l-pin-bump", size=(FULL, 2.0), aspect="auto", alt=ALT)
def pin_bump(c):
    left, colw = 3.2, 2.45
    c.arrow((left, 3.55), (left + 3 * colw + 0.1, 3.55), color="muted", width=style.CTRL)
    for k, st in enumerate(STAGES):
        x = left + k * colw + colw / 2
        c.segment((left + k * colw, 3.45), (left + k * colw, 3.65), color="muted", width=style.CTRL)
        c.text((x, 3.85), st, size="tiny", color="muted")
    rows = [(2.6, "Nat.infinite_setOf_prime", "series1", OLD, OLD2), (1.0, "Nat.infinite_setOfPred_prime",
                                                                       "series3", NEW, ["", "", ""])]
    for y, name, col, outs, outs2 in rows:
        c.rounded_rect(0.0, y - 0.45, left - 0.15, y + 0.45, 0.06, color=col, width=style.CTRL,
                       fill=tint(col, 0.85))
        c.text(((left - 0.15) / 2, y + 0.12), "a proof that uses", size="tiny")
        c.text(((left - 0.15) / 2, y - 0.15), tt(name), size="tiny")
        for k, ((word, wc), word2) in enumerate(zip(outs, outs2)):
            x0 = left + k * colw + 0.08
            c.rounded_rect(x0, y - 0.45, x0 + colw - 0.16, y + 0.45, 0.06, color=col, width=style.GRID,
                           fill=tint(col, 0.94))
            x = x0 + (colw - 0.16) / 2
            if word2:
                c.text((x, y + 0.12), word, size="tiny", color=wc)
                c.text((x, y - 0.15), word2, size="tiny", color=wc)
            else:
                c.text((x, y), word, size="tiny", color=wc)
    c.text((0.0, 0.25), "the fix: write the new name", pos="right", size="tiny", color="series3")
