---
title: Structural rules
---

Gentzen's calculus had three rules that do not mention a connective, the *structural rules*. Exchange changes the order of the formulas on the left, and LJ does not need it, since its left sides are multisets. The other two are weakening and contraction:
$$ \dfrac{\Gamma \Rightarrow C}{\Gamma, A \Rightarrow C}\ \mathrm{W} \qquad\qquad \dfrac{\Gamma, A, A \Rightarrow C}{\Gamma, A \Rightarrow C}\ \mathrm{C} $$
Weakening adds an assumption that is not used, and contraction uses one assumption twice. This section shows that LJ does not need them as rules: whenever the premise is derivable in LJ, so is the conclusion, with a derivation that is no higher. Then it adds the rule that the rest of the chapter is about, the cut.

A rule is *admissible* in LJ if its conclusion is derivable whenever its premises are. It is *height-preserving admissible* if, moreover, a derivation of the premise of height $h$ gives a derivation of the conclusion of height at most $h$.

## Weakening

::: lemma lem:cutel-weaken (Weakening)
If $\Gamma \Rightarrow C$ has a derivation of height $h$, then $\Gamma, A \Rightarrow C$ has a derivation of height $h$, for every formula $A$.
:::

::: proof
Add $A$ to the left side of every sequent of the derivation. Every step stays an instance of its rule, since each rule of LJ allows any context: an axiom $\Gamma, p \Rightarrow p$ becomes the axiom $\Gamma, A, p \Rightarrow p$, and in every other rule $A$ goes into the context of the conclusion and of each premise. The tree has the same shape, so the same height.
:::

```go file=examples/F7/seq/admissible.go region=cutel-weaken
// Weaken adds a to the left side of every sequent of d: a derivation of Γ ⇒ C becomes one of Γ, a ⇒ C with the
// same height (lem:cutel-weaken).
func Weaken(d *Deriv, a *P) *Deriv {
    return down(d, func(g []*P) []*P { return with(g, a) }, func(p *Deriv) *Deriv { return Weaken(p, a) })
}
```

The helper `down` rebuilds the last step of a derivation with a new left side and new premises, and `with` adds formulas to a left side.

## Inversion

A rule is *invertible* if its premises are derivable whenever its conclusion is. Most rules of LJ are, and this is what lets a search apply them without a choice.

::: proposition prop:cutel-inversion (Inversion)
Let $h$ be the height of a derivation of the sequent on the left. Each sequent on the right has a derivation of height at most $h$.

1. From $\Gamma, A \wedge B \Rightarrow C$, the sequent $\Gamma, A, B \Rightarrow C$.
2. From $\Gamma, A \vee B \Rightarrow C$, the sequents $\Gamma, A \Rightarrow C$ and $\Gamma, B \Rightarrow C$.
3. From $\Gamma, A \to B \Rightarrow C$, the sequent $\Gamma, B \Rightarrow C$.
4. From $\Gamma \Rightarrow A \to B$, the sequent $\Gamma, A \Rightarrow B$.
5. From $\Gamma \Rightarrow A \wedge B$, the sequents $\Gamma \Rightarrow A$ and $\Gamma \Rightarrow B$.
:::

::: proof
We prove part 1 by induction on $h$; @exr:cutel-admissible-proof asks for the other parts, whose proofs are of the same kind. Let $d$ be a derivation of $\Gamma, A \wedge B \Rightarrow C$ of height $h$, and look at its last rule.

If it is $\mathrm{L}{\wedge}$ acting on $A \wedge B$, its premise is $\Gamma, A, B \Rightarrow C$, with a derivation of height $h - 1$. If it is $\mathrm{Ax}$, then $C$ is an atom of the left side, which is not $A \wedge B$, so $C$ is in $\Gamma$ and $\Gamma, A, B \Rightarrow C$ is an axiom too. If it is $\mathrm{L}{\bot}$, then $\bot$ is in $\Gamma$ and the same holds. In every other case the rule acts on the right side or on a formula of $\Gamma$, and each of its premises has $A \wedge B$ on the left: a left rule removes only its principal formula, and the left premise of $\mathrm{L}{\to}$ removes nothing. The premises have heights less than $h$, so the induction hypothesis replaces $A \wedge B$ by $A, B$ in each of them, with no greater height, and the same rule gives $\Gamma, A, B \Rightarrow C$ with height at most $h$.
:::

```go file=examples/F7/seq/admissible.go region=cutel-invert
// InvAnd turns a derivation of Γ, A ∧ B ⇒ C into one of Γ, A, B ⇒ C, no higher (prop:cutel-inversion).
func InvAnd(d *Deriv, ab *P) *Deriv {
    if acts(d, ab) {
        return d.Prem[0]
    }
    edit := func(g []*P) []*P { return with(without(g, ab), ab.A, ab.B) }
    return down(d, edit, func(p *Deriv) *Deriv { return InvAnd(p, ab) })
}

// InvOr turns a derivation of Γ, A ∨ B ⇒ C into one of Γ, A ⇒ C (side 0) or of Γ, B ⇒ C (side 1).
func InvOr(d *Deriv, ab *P, side int) *Deriv {
    if acts(d, ab) {
        return d.Prem[side]
    }
    x := ab.A
    if side == 1 {
        x = ab.B
    }
    edit := func(g []*P) []*P { return with(without(g, ab), x) }
    return down(d, edit, func(p *Deriv) *Deriv { return InvOr(p, ab, side) })
}

// InvImpL turns a derivation of Γ, A → B ⇒ C into one of Γ, B ⇒ C.
func InvImpL(d *Deriv, ab *P) *Deriv {
    if acts(d, ab) {
        return d.Prem[1]
    }
    edit := func(g []*P) []*P { return with(without(g, ab), ab.B) }
    return down(d, edit, func(p *Deriv) *Deriv { return InvImpL(p, ab) })
}

// InvImpR turns a derivation of Γ ⇒ A → B into one of Γ, A ⇒ B. Every premise of a left rule has A → B on the
// right, except the left premise of L→, which gets A by weakening.
func InvImpR(d *Deriv) *Deriv {
    ab := d.Seq.C
    if d.Rule == RImp {
        return d.Prem[0]
    }
    prem := make([]*Deriv, len(d.Prem))
    for i, p := range d.Prem {
        if d.Rule == LImp && i == 0 {
            prem[i] = Weaken(p, ab.A)
        } else {
            prem[i] = InvImpR(p)
        }
    }
    return mk(with(d.Seq.Gamma, ab.A), ab.B, d.Rule, d.Main, prem...)
}
```

The function `acts` tells whether the last rule is a left rule that acts on a given formula. On the axioms the functions fall through to `down`, which leaves an axiom an axiom with the new left side; this is the argument of the proof.

Some rules are missing from the list. The rules $\mathrm{R}{\vee}_1$ and $\mathrm{R}{\vee}_2$ are not invertible: $p \vee q \Rightarrow p \vee q$ is derivable by @lem:cutel-identity, but neither $p \vee q \Rightarrow p$ nor $p \vee q \Rightarrow q$ is. The left premise of $\mathrm{L}{\to}$ is not determined by the conclusion either: $p \to q \Rightarrow p \to q$ is derivable, but $p \to q \Rightarrow p$ is not. For $p \vee q \Rightarrow p$, no axiom applies, and the only other rule is $\mathrm{L}{\vee}$, whose premise $q \Rightarrow p$ is the conclusion of no rule at all. For $p \to q \Rightarrow p$, the only rule that applies is $\mathrm{L}{\to}$, whose left premise is $p \to q \Rightarrow p$ again; so a derivation of least height would contain a lower one of the same sequent, which is not possible. A search has to try these rules with backtracking, and @sec:cutel-g4ip builds on this.

## Contraction

::: theorem thm:cutel-admissible (Weakening and contraction are admissible)
Weakening and contraction are height-preserving admissible in LJ: a derivation of $\Gamma \Rightarrow C$ of height $h$ gives one of $\Gamma, A \Rightarrow C$ of height $h$, and a derivation of $\Gamma, A, A \Rightarrow C$ of height $h$ gives one of $\Gamma, A \Rightarrow C$ of height at most $h$.
:::

::: proof
Weakening is @lem:cutel-weaken. For contraction we use induction on $h$, for all $\Gamma$, $A$ and $C$ at once. Let $d$ derive $\Gamma, A, A \Rightarrow C$ with height $h$.

If the last rule of $d$ does not act on a copy of $A$, then, as in the proof of @prop:cutel-inversion, an axiom stays an axiom with one copy of $A$ less, and in every other rule both copies of $A$ are in the left side of each premise. The induction hypothesis removes one copy from each premise, and the same rule gives $\Gamma, A \Rightarrow C$.

If the last rule acts on a copy of $A$, we look at the form of $A$.

If $A = B \wedge D$, the premise is $\Gamma, A, B, D \Rightarrow C$, of height $h - 1$. Inversion (@prop:cutel-inversion, part 1) gives $\Gamma, B, D, B, D \Rightarrow C$ with height at most $h - 1$, the induction hypothesis applied twice gives $\Gamma, B, D \Rightarrow C$ with height at most $h - 1$, and $\mathrm{L}{\wedge}$ gives $\Gamma, A \Rightarrow C$.

If $A = B \vee D$, the premises are $\Gamma, A, B \Rightarrow C$ and $\Gamma, A, D \Rightarrow C$. Inversion (part 2) turns the first into $\Gamma, B, B \Rightarrow C$ and the second into $\Gamma, D, D \Rightarrow C$, the induction hypothesis contracts them, and $\mathrm{L}{\vee}$ gives $\Gamma, A \Rightarrow C$.

If $A = B \to D$, the premises are $\Gamma, A, A \Rightarrow B$, since the left premise of $\mathrm{L}{\to}$ keeps both copies, and $\Gamma, A, D \Rightarrow C$. The induction hypothesis turns the first into $\Gamma, A \Rightarrow B$. Inversion (part 3) turns the second into $\Gamma, D, D \Rightarrow C$, and the induction hypothesis into $\Gamma, D \Rightarrow C$. Then $\mathrm{L}{\to}$ gives $\Gamma, A \Rightarrow C$.

The case where $A$ is an atom or $\bot$ cannot occur here, since no rule acts on an atom or on $\bot$ on the left. In each case the new derivation has height at most $h$.
:::

The proof is a program. The function `Contract` follows it case by case.

```go file=examples/F7/seq/admissible.go region=cutel-contract
// Contract turns a derivation of Γ, A, A ⇒ C into one of Γ, A ⇒ C, no higher (thm:cutel-admissible). If the last
// rule acts on one copy of A, the other copy is taken apart by an inversion, and the parts are contracted.
func Contract(d *Deriv, a *P) *Deriv {
    g, c := without(d.Seq.Gamma, a), d.Seq.C
    if !acts(d, a) {
        return down(d, func(h []*P) []*P { return without(h, a) }, func(p *Deriv) *Deriv { return Contract(p, a) })
    }
    switch a.Kind {
    case cuho.And:
        p := InvAnd(d.Prem[0], a) // Γ', A, B, A, B ⇒ C
        return mk(g, c, LAnd, a, Contract(Contract(p, a.A), a.B))
    case cuho.Or:
        p0 := Contract(InvOr(d.Prem[0], a, 0), a.A)
        p1 := Contract(InvOr(d.Prem[1], a, 1), a.B)
        return mk(g, c, LOr, a, p0, p1)
    }
    p0 := Contract(d.Prem[0], a)               // Γ', A → B ⇒ A
    p1 := Contract(InvImpL(d.Prem[1], a), a.B) // Γ', B ⇒ C
    return mk(g, c, LImp, a, p0, p1)
}
```

The proof of contraction needs the inversions to be height-preserving: the induction hypothesis applies to the inverted derivation only because it is no higher than the premise. The same will hold in the proof of the Hauptsatz.

## The cut rule

::: definition def:cutel-cut (Cut)
The **cut rule** is the rule
$$ \dfrac{\Gamma \Rightarrow D \qquad \Gamma, D \Rightarrow C}{\Gamma \Rightarrow C}\ \mathrm{Cut} $$
for any multiset $\Gamma$ and formulas $D$ and $C$. The formula $D$ is the *cut formula*. LJ with the cut rule is the calculus LJ + Cut.
:::

The cut is how a mathematician uses a lemma: prove $D$ from $\Gamma$, then use $D$ with $\Gamma$ to prove $C$. It is sound for the reading of sequents, and it is the rule that makes derivations short. It is also the only rule that breaks the subformula property: the cut formula $D$ does not occur in the conclusion, so a search that reads the cut from the bottom up would have to guess it out of infinitely many formulas. Gentzen's Hauptsatz, in @sec:cutel-hauptsatz, says that the cut rule is admissible in LJ. @sec:cutel-translation first shows that cuts are what natural deduction makes of its eliminations.

::: check chk:cutel-structural
1. Apply weakening by $r$ to the derivation of $p \wedge q \Rightarrow q \wedge p$ of @sec:cutel-sequents. What changes?
2. Find a derivation of $p \to q, p \Rightarrow q$ and invert it by part 3 of @prop:cutel-inversion. Which sequent do you get?
3. Why does the proof of @thm:cutel-admissible need part 3 of @prop:cutel-inversion and not a form of it for the left premise of $\mathrm{L}{\to}$?
:::
