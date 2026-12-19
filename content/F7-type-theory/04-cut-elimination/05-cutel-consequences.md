---
title: Consequences of cut elimination
---

A cut-free derivation builds its end sequent from the parts of its formulas and from nothing else. This section draws four consequences: the subformula property, consistency with the disjunction property, decidability, and the interpolation theorem of Craig. Chapter 3 proved the first three from normal proof terms; here they come from the form of the rules, and the proofs are shorter.

## The subformula property

::: proposition prop:cutel-subformula (Subformula property)
Every formula in a derivation in LJ is a subformula of a formula of its end sequent.
:::

::: proof
For each rule of LJ, every formula of a premise is a subformula of a formula of the conclusion: the right rules and the left rules for $\wedge$ and $\vee$ replace a formula by its parts, and the premises of $\mathrm{L}{\to}$ have $A$ on the right and $B$ on the left, both parts of $A \to B$. Induction on the height gives the claim for the whole derivation.
:::

With @thm:cutel-hauptsatz, a sequent derivable in LJ + Cut has a derivation in which every formula is a subformula of the end sequent. This is the sense in which a proof by lemmas can always be replaced by a direct proof.

## Consistency and the disjunction property

The sequent $\Rightarrow \bot$ is not derivable in LJ + Cut. By @thm:cutel-hauptsatz it would be derivable in LJ, and no rule of LJ ends in $\Rightarrow \bot$: an axiom and $\mathrm{L}{\bot}$ need a formula on the left, a left rule needs one to act on, and a right rule makes a compound formula on the right. So LJ + Cut is consistent, and by @thm:cutel-translation so is intuitionistic natural deduction.

::: proposition prop:cutel-disjunction (Disjunction property)
If $\Rightarrow A \vee B$ is derivable in LJ + Cut, then $\Rightarrow A$ or $\Rightarrow B$ is derivable.
:::

::: proof
Take a derivation in LJ, by @thm:cutel-hauptsatz. The left side of its end sequent is empty, so its last rule is not an axiom, $\mathrm{L}{\bot}$ or a left rule. It is a right rule for $\vee$, and its premise is $\Rightarrow A$ or $\Rightarrow B$.
:::

The proof looks at the last rule only. Compare @prop:cuho-disjunction, which needed the shape of all normal terms.

## Decidability

The subformula property limits the formulas, but not the number of copies of a formula on the left, and the rule $\mathrm{L}{\to}$ keeps its principal formula in its left premise. So the search of @sec:cutel-sequents can go on for ever, and @sec:cutel-g4ip shows a sequent on which it does. The structural rules of @sec:cutel-structural give a bound on the height that we need to search.

::: proposition prop:cutel-decidable (LJ is decidable)
There is an algorithm that decides, for each sequent, if it is derivable in LJ.
:::

::: proof
Fix a sequent $S$, let $\mathrm{Sub}$ be the set of subformulas of its formulas, and let $s$ be the number of elements of $\mathrm{Sub}$. By @prop:cutel-subformula, every sequent $\Gamma \Rightarrow C$ in a derivation of $S$ has its formulas in $\mathrm{Sub}$. For a derivable sequent, let $h^*(\Gamma \Rightarrow C)$ be the least height of its derivations.

The value $h^*(\Gamma \Rightarrow C)$ depends only on the set of formulas of $\Gamma$ and on $C$, and not on the number of copies. Indeed, if $\Gamma$ and $\Gamma'$ have the same formulas, contraction takes $\Gamma$ to the set of its formulas and weakening takes this set to $\Gamma'$, and both keep the height (@lem:cutel-weaken, @thm:cutel-admissible).

Now build for each derivable sequent $T$ a derivation $e(T)$, by induction on $h^*(T)$: take a derivation of $T$ of least height, and replace the derivation of each premise $T'$ of its last rule by $e(T')$. Since $h^*(T') \leq h^*(T) - 1$, induction shows that $e(T)$ has height $h^*(T)$, and that along every branch of $e(T)$ the value of $h^*$ goes down strictly at each step. Two sequents on a branch therefore have different values of $h^*$, so they differ in the set of formulas on the left or in the formula on the right. There are at most $2^s$ sets and $s$ right sides, so a branch has at most $s \cdot 2^s$ sequents, and $h^*(S) \leq s \cdot 2^s$.

So $S$ is derivable if and only if it has a derivation of height at most $s \cdot 2^s$. Each sequent is the conclusion of finitely many instances of the rules, so there are finitely many such derivations, and a search through all of them decides the question.
:::

The bound is large, and the search that it gives is slow. @sec:cutel-g4ip gives a calculus in which every search stops by itself.

## Interpolation

If $A \to B$ is a tautology of classical logic and $A$ and $B$ share some atoms, then there is a formula $I$ in the shared atoms such that $A \to I$ and $I \to B$ are tautologies: take for $I$ the formula that says "some assignment to the atoms of $A$ outside $B$ makes $A$ true", written with $\vee$ over the finitely many choices. Craig proved the theorem for predicate logic with a cut-free calculus [@craig1957]. For intuitionistic logic the truth tables are not available, but the cut-free derivation gives the formula.

::: theorem thm:cutel-interpolation (Craig interpolation)
Let $\Gamma_1, \Gamma_2 \Rightarrow C$ be derivable in LJ. Then there is a formula $I$ such that $\Gamma_1 \Rightarrow I$ and $\Gamma_2, I \Rightarrow C$ are derivable in LJ, and every atom of $I$ occurs both in $\Gamma_1$ and in $\Gamma_2, C$. In particular, if $A \Rightarrow B$ is derivable, there is a formula $I$ with $A \Rightarrow I$ and $I \Rightarrow B$ derivable, whose atoms occur in both $A$ and $B$.
:::

The formula $I$ is an **interpolant**, and the theorem is **Craig interpolation**. It may have no atoms at all; then it is built from $\bot$ and the formula $\top$, which we define as $\bot \to \bot$. The sequent $\Gamma \Rightarrow \top$ is derivable for every $\Gamma$, by $\mathrm{R}{\to}$ over $\mathrm{L}{\bot}$. The proof is due to Maehara, and it goes up a cut-free derivation with the two parts of the left side in hand.

::: proof
Induction on the height of a derivation $d$ in LJ of $\Gamma_1, \Gamma_2 \Rightarrow C$, for all ways to split the left side into $\Gamma_1$ and $\Gamma_2$. We say that a formula of the left side is *in part 1* or *in part 2*. In each case we give $I$ and leave to the reader the check that its atoms are in the right place, which follows from the same property of the interpolants of the premises.

*Axiom* $\Gamma, p \Rightarrow p$. If $p$ is in part 1, take $I = p$: then $\Gamma_1 \Rightarrow p$ and $\Gamma_2, p \Rightarrow p$ are axioms. If $p$ is in part 2, take $I = \top$: then $\Gamma_1 \Rightarrow \top$, and $\Gamma_2, \top \Rightarrow p$ is an axiom. The rule $\mathrm{L}{\bot}$ is the same, with $I = \bot$ if $\bot$ is in part 1 and $I = \top$ if not.

*Right rules.* For $\mathrm{R}{\wedge}$, the premises give $I_1$ and $I_2$ with the same split, and $I = I_1 \wedge I_2$: we get $\Gamma_1 \Rightarrow I_1 \wedge I_2$ by $\mathrm{R}{\wedge}$, and $\Gamma_2, I_1 \wedge I_2 \Rightarrow A \wedge B$ by $\mathrm{L}{\wedge}$, $\mathrm{R}{\wedge}$ and weakening. For $\mathrm{R}{\vee}$, take the interpolant of the premise. For $\mathrm{R}{\to}$, put $A$ in part 2: an interpolant $I$ of $\Gamma_1 \mid \Gamma_2, A \Rightarrow B$ gives $\Gamma_2, I \Rightarrow A \to B$ by $\mathrm{R}{\to}$, and its atoms in $\Gamma_2, A, B$ are in $\Gamma_2, A \to B$.

*Left rules for $\wedge$ and $\vee$.* The parts of the principal formula go to its part. For $\mathrm{L}{\wedge}$, the premise gives $I$ for the conclusion. For $\mathrm{L}{\vee}$ on $A \vee B$ in part 1, the premises give $I_1$ and $I_2$, and $I = I_1 \vee I_2$: we get $\Gamma_1 \Rightarrow I_1 \vee I_2$ by $\mathrm{L}{\vee}$ and $\mathrm{R}{\vee}$, and $\Gamma_2, I_1 \vee I_2 \Rightarrow C$ by $\mathrm{L}{\vee}$. In part 2, $I = I_1 \wedge I_2$.

*$\mathrm{L}{\to}$ on $A \to B$ in part 2.* The left premise $\Gamma, A \to B \Rightarrow A$, with the same split, gives $J$ with $\Gamma_1 \Rightarrow J$ and $\Gamma_2, J \Rightarrow A$. The right premise, with $B$ in part 2, gives $K$ with $\Gamma_1 \Rightarrow K$ and $\Gamma_2', B, K \Rightarrow C$, where $\Gamma_2 = \Gamma_2', A \to B$. Take $I = J \wedge K$. Then $\Gamma_1 \Rightarrow J \wedge K$, and $\Gamma_2, J \wedge K \Rightarrow C$ follows by $\mathrm{L}{\wedge}$ and $\mathrm{L}{\to}$ on $A \to B$ from the two sequents above, weakened.

*$\mathrm{L}{\to}$ on $A \to B$ in part 1.* Here the left premise has $A$ on the right, and $A$ comes from part 1, so we split it the other way: with $\Gamma_2$ as the first part, it gives $J$ with $\Gamma_2 \Rightarrow J$ and $\Gamma_1, J \Rightarrow A$. The right premise, with $B$ in part 1, gives $K$ with $\Gamma_1', B \Rightarrow K$ and $\Gamma_2, K \Rightarrow C$, where $\Gamma_1 = \Gamma_1', A \to B$. Take $I = J \to K$. For $\Gamma_1 \Rightarrow J \to K$, apply $\mathrm{R}{\to}$ and then $\mathrm{L}{\to}$ on $A \to B$ to $\Gamma_1, J \Rightarrow A$ and to $\Gamma_1', J, B \Rightarrow K$. For $\Gamma_2, J \to K \Rightarrow C$, apply $\mathrm{L}{\to}$ on $J \to K$ to $\Gamma_2, J \to K \Rightarrow J$ (from $\Gamma_2 \Rightarrow J$ by weakening) and to $\Gamma_2, K \Rightarrow C$. The atoms of $J$ occur in $\Gamma_2$ and in $\Gamma_1, A$, so in $\Gamma_1$, and those of $K$ occur in $\Gamma_1$ and in $\Gamma_2, C$.

For the last claim, take $\Gamma_1 = A$ and $\Gamma_2$ empty.
:::

The function `Interpolate` is this proof. It also simplifies with the laws of $\top$ and $\bot$, such as $\top \wedge A = A$, so that the interpolants stay small; the simplified formula is equivalent to the one of the proof and has no new atoms.

```go file=examples/F7/seq/interp.go region=cutel-interpolate
// Interpolate reads an interpolant off a cut-free derivation of Γ1, Γ2 ⇒ C, where g1 lists Γ1 (thm:cutel-
// interpolation): a formula I with Γ1 ⇒ I and Γ2, I ⇒ C, whose atoms occur both in Γ1 and in Γ2, C. It goes up
// the derivation and keeps track of which part each formula of Γ belongs to. At the left premise of L→ the two
// parts change roles, since the formula A on the right of that premise comes from the part that holds A → B.
func Interpolate(d *Deriv, g1 []*P) (*P, error) {
    g2 := minus(d.Seq.Gamma, g1)
    c, m := d.Seq.C, d.Main
    in1 := m != nil && index(g1, m) >= 0
    sub := func(i int, g1 []*P) (*P, error) { return Interpolate(d.Prem[i], g1) }
    two := func(g1a, g1b []*P, join func(a, b *P) *P) (*P, error) {
        a, err := sub(0, g1a)
        if err != nil {
            return nil, err
        }
        b, err := sub(1, g1b)
        if err != nil {
            return nil, err
        }
        return simp(join(a, b)), nil
    }
    switch d.Rule {
    case Ax:
        if index(g1, c) >= 0 {
            return c, nil
        }
        return Top(), nil
    case LBot:
        if index(g1, cuho.Falsum()) >= 0 {
            return cuho.Falsum(), nil
        }
        return Top(), nil
    case RAnd:
        return two(g1, g1, cuho.Cj)
    case ROr1, ROr2, RImp:
        return sub(0, g1)
    case LAnd:
        if in1 {
            return sub(0, with(without(g1, m), m.A, m.B))
        }
        return sub(0, g1)
    case LOr:
        if in1 {
            rest := without(g1, m)
            return two(with(rest, m.A), with(rest, m.B), cuho.Dj)
        }
        return two(g1, g1, cuho.Cj)
    case LImp:
        if in1 { // J with Γ2 ⇒ J and Γ1, J ⇒ A; K from the right premise; I = J → K
            return two(g2, with(without(g1, m), m.B), cuho.Im)
        }
        return two(g1, g1, cuho.Cj)
    }
    return nil, fmt.Errorf("%s at %s: the derivation has a cut", d.Rule, d.Seq)
}
```

The command `seq -interpolate` takes a sequent with a bar between $\Gamma_1$ and $\Gamma_2$. It finds a derivation with the prover of @sec:cutel-g4ip, turns it into LJ, removes the cuts, reads off the interpolant and prints it after `interpolant:`. Six examples:

| input | interpolant |
|---|---|
| `p ∧ q \| q → r ⇒ r ∨ s` | `q` |
| `p → q, p \| q → r ⇒ r` | `q` |
| `p ∨ q, ¬p \| q → r ⇒ r` | `q` |
| `p \| p → q ∧ r ⇒ q` | `p` |
| `s ∧ (p ∨ q) \| (p → r) ∧ (q → r) ⇒ r ∨ t` | `p ∨ q` |
| `p → q \| (p → q) → r ⇒ r` | `p → q` |

In the third line, $p \vee q$ and $\neg p$ together give $q$, and $q$ is all that the right part needs. In the fifth, the atom $s$ is only in part 1 and $t$ only on the right, and neither is in the interpolant. The last line uses both cases of $\mathrm{L}{\to}$. The rule on $(p \to q) \to r$ in part 2 gives $I = J \wedge K$, with $K = \top$, since its right premise has $r$ in part 2. In its left premise, $\mathrm{R}{\to}$ puts $p$ in part 2, and the rule on $p \to q$ in part 1 gives the implication $J = p \to q$. The program writes $(p \to q) \wedge \top$ as $p \to q$.

::: check chk:cutel-consequences
1. Why can a cut-free derivation of $\Rightarrow p \vee q$ not exist? Use the proof of @prop:cutel-disjunction.
2. Give an interpolant of $p \wedge q \mid \;\Rightarrow q \vee r$.
3. In the proof of @prop:cutel-decidable, what is $s$ for the sequent $\Rightarrow p \to p$, and what is the bound on the height?
:::
