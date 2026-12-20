"""F7, Chapter 12, fig:lkern-axioms. The axioms of three theorems of Mathlib, with one chain of uses for each axiom.

CHAINS holds, for each theorem and each axiom that #print axioms lists for it, a shortest chain of declarations from
the theorem to the axiom, each one using the next in its type or value. The chains were found by a search in breadth
over the environment of Mathlib in math3-lean (Lean 4.36.0), with a command written for this figure, and are copied
here; names that begin with _private are internal names. The figure draws each chain as theorem, one declaration of
the chain that tells where the axiom comes from (VIA), and the axiom. The program checks that each declaration of VIA
is on its chain, that each chain starts at its theorem and ends at its axiom, and that the axioms of each theorem are
those of #print axioms: [propext], [propext, Quot.sound] and all three.
"""

from mhb.figlib import FULL, figure

T1, T2, T3 = "Nat.Prime.two_le", "Nat.gcd_comm", "Nat.exists_infinite_primes"
A1, A2, A3 = "propext", "Quot.sound", "Classical.choice"
CHAINS = {
    (T1, A1): [T1, "Nat.not_prime_one", "Irreducible.ne_one", "not_irreducible_one",
               "_private.Mathlib.Algebra.Group.Irreducible.Defs.0.not_irreducible_one._simp_1_1", A1],
    (T2, A1): [T2, "Nat.dvd_antisymm", "Nat.le_of_dvd", "Nat.lt_irrefl._simp_1", "eq_false", A1],
    (T2, A2): [T2, "Nat.dvd_gcd", "Nat.gcd_zero_left", "_private.Init.Data.Nat.Gcd.0.Nat.gcd.eq_1",
               "_private.Init.Data.Nat.Gcd.0.Nat.gcd.eq_def", "_private.Init.Data.Nat.Gcd.0.Nat.gcd._unary.eq_def",
               "WellFounded.Nat.fix_eq", "funext", A2],
    (T3, A1): [T3, "Nat.minFac_prime", "_private.Mathlib.Data.Nat.Prime.Defs.0.Nat.minFac_has_prop",
               "forall_const._simp_1", A1],
    (T3, A2): [T3, "Nat.minFac_prime", "_private.Mathlib.Data.Nat.Prime.Defs.0.Nat.minFac_has_prop", "forall_congr",
               "funext", A2],
    (T3, A3): [T3, "Nat.minFac_prime", "_private.Mathlib.Data.Nat.Prime.Defs.0.Nat.minFac_has_prop",
               "Nat.add_eq_right._simp_1", "Nat.add_eq_right", "_private.Init.Data.Nat.Lemmas.0.Nat.add_eq_right._proof_1_1",
               "Classical.propDecidable", A3],
}
PRINT_AXIOMS = {T1: [A1], T2: [A1, A2], T3: [A1, A2, A3]}
# the declaration shown on each chain, and its text in the figure
VIA = {
    (T1, A1): ("_private.Mathlib.Algebra.Group.Irreducible.Defs.0.not_irreducible_one._simp_1_1", "a simp lemma"),
    (T2, A1): ("eq_false", "eq_false"),
    (T2, A2): ("_private.Init.Data.Nat.Gcd.0.Nat.gcd.eq_def", "equation of Nat.gcd, funext"),
    (T3, A1): ("forall_const._simp_1", "forall_const, a simp lemma"),
    (T3, A2): ("forall_congr", "forall_congr, funext"),
    (T3, A3): ("Classical.propDecidable", "Classical.propDecidable"),
}
for (t, a), ch in CHAINS.items():
    assert ch[0] == t and ch[-1] == a and VIA[(t, a)][0] in ch
    assert a in PRINT_AXIOMS[t]
for t, axs in PRINT_AXIOMS.items():
    assert sorted(a for (u, a) in CHAINS if u == t) == sorted(axs)
for k in [(T2, A2), (T3, A2)]:
    assert "funext" in CHAINS[k]

H = 2.3
TY = {T1: 2.0, T2: 1.2, T3: 0.4}
AY = {A1: 2.0, A2: 1.2, A3: 0.4}
VY = {(T1, A1): 2.15, (T2, A1): 1.85, (T3, A1): 1.55, (T2, A2): 1.2, (T3, A2): 0.9, (T3, A3): 0.4}
COL = {A1: "series1", A2: "series2", A3: "series3"}
XT, XV, XA = 0.05, 2.4, 4.2
ALT = ("A graph with three theorems of Mathlib on the left and the three axioms on the right. Nat.Prime.two_le reaches "
       "propext through a simp lemma. Nat.gcd_comm reaches propext through eq_false and Quot.sound through the "
       "equation lemma of Nat.gcd and funext. Nat.exists_infinite_primes reaches propext through the simp lemma of "
       "forall_const, Quot.sound through forall_congr and funext, and Classical.choice through Classical.propDecidable.")


def esc(s):
    return s.replace("_", r"\_")


@figure("f7-lkern-axioms", size=(FULL, H), alt=ALT)
def axioms(c):
    c.view(0, FULL, 0, H)
    for t, y in TY.items():
        c.text((XT, y), esc(t), pos="right", size="scriptsize", color="ink")
    for a, y in AY.items():
        c.text((XA + 0.05, y), a, pos="right", size="scriptsize", color=COL[a])
    for (t, a), y in VY.items():
        _, text = VIA[(t, a)]
        c.segment(({T1: 1.0, T2: 0.8, T3: 1.55}[t], TY[t]), (XV - 0.05, y), color=COL[a], width=0.45)
        c.text((XV, y), esc(text), pos="right", size="scriptsize", color=COL[a])
        x1 = XV + 0.052 * len(text) + 0.08
        c.arrow((x1, y), (XA, AY[a]), color=COL[a], width=0.45)
