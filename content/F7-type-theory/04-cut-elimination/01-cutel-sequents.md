---
title: Sequents
---

In natural deduction a rule acts at the bottom of a derivation, and an elimination takes a formula apart from above: the rule ${\wedge}\mathrm{E}$ derives $A$ from a derivation of $A \wedge B$ that may be large. Gentzen wanted a calculus in which every rule builds a formula and none takes one apart. He kept the introductions as they are and turned the eliminations into rules that introduce a connective in an assumption. To do this, a line of a derivation has to list its assumptions, and such a line is a sequent.

## Sequents and the rules of LJ

The formulas are those of Chapter 3: the atoms $p$, $q$, $r$, ..., the formula $\bot$, and $A \wedge B$, $A \vee B$ and $A \to B$, with $\neg A$ short for $A \to \bot$.

::: definition def:cutel-sequent (Sequent)
A **sequent** is a pair $\Gamma \Rightarrow C$ of a finite multiset $\Gamma$ of formulas, its *left side*, and a formula $C$, its *right side*. We read it as "the formulas of $\Gamma$ give $C$". We write $\Gamma, A$ for $\Gamma$ with one more copy of $A$, $\Gamma, \Delta$ for the union of two multisets with the copies added, and $\Rightarrow C$ for a sequent whose left side is empty.
:::

A multiset is a set in which an element can occur more than once: the order of $p, q, p$ does not count, but the two copies of $p$ do. So $p, q, p \Rightarrow r$ and $q, p, p \Rightarrow r$ are the same sequent, and $p, q \Rightarrow r$ is another one.

::: definition def:cutel-lj (The calculus LJ)
The rules of the **sequent calculus** LJ are these, where $p$ is an atom, $\Gamma$ is any multiset and $A$, $B$, $C$ are any formulas:
$$ \dfrac{}{\Gamma, p \Rightarrow p}\ \mathrm{Ax} \qquad \dfrac{}{\Gamma, \bot \Rightarrow C}\ \mathrm{L}{\bot} $$
$$ \dfrac{\Gamma \Rightarrow A \quad \Gamma \Rightarrow B}{\Gamma \Rightarrow A \wedge B}\ \mathrm{R}{\wedge} \qquad \dfrac{\Gamma, A, B \Rightarrow C}{\Gamma, A \wedge B \Rightarrow C}\ \mathrm{L}{\wedge} $$
$$ \dfrac{\Gamma \Rightarrow A}{\Gamma \Rightarrow A \vee B}\ \mathrm{R}{\vee}_1 \qquad \dfrac{\Gamma \Rightarrow B}{\Gamma \Rightarrow A \vee B}\ \mathrm{R}{\vee}_2 \qquad \dfrac{\Gamma, A \Rightarrow C \quad \Gamma, B \Rightarrow C}{\Gamma, A \vee B \Rightarrow C}\ \mathrm{L}{\vee} $$
$$ \dfrac{\Gamma, A \Rightarrow B}{\Gamma \Rightarrow A \to B}\ \mathrm{R}{\to} \qquad \dfrac{\Gamma, A \to B \Rightarrow A \quad \Gamma, B \Rightarrow C}{\Gamma, A \to B \Rightarrow C}\ \mathrm{L}{\to} $$
The sequents above the line are the *premises* and the one below is the *conclusion*. In a left rule, the formula $A \wedge B$, $A \vee B$ or $A \to B$ of the conclusion is the *principal formula*, and the rule *acts on* it; in a right rule, the right side of the conclusion is principal. The multiset $\Gamma$ is the *context*. A *derivation* is a finite tree of sequents in which each sequent and the sequents directly above it are an instance of a rule; it is a derivation of the sequent at its root, the *end sequent*. A sequent is *derivable in LJ* if it has a derivation.
:::

The right rules are the introductions of natural deduction, with the assumptions written on the left. The left rules do the work of the eliminations: $\mathrm{L}{\wedge}$ says that whatever follows from $A$ and $B$ follows from $A \wedge B$, and $\mathrm{L}{\to}$ says that if $\Gamma$ gives $A$, then $A \to B$ may be replaced by $B$. The left premise of $\mathrm{L}{\to}$ keeps $A \to B$, and no other premise keeps its principal formula; @sec:cutel-g4ip shows why this matters for a search.

Gentzen's own LJ had more rules: rules that add a formula to the left side, remove a second copy of it, or change the order of the formulas [@gentzen1935]. The calculus above has none of them. The order is gone because $\Gamma$ is a multiset, and @sec:cutel-structural shows that the other two can be done without a rule. The calculus in this form goes back to Kleene's calculus G3 [@kleene1952], and in [@troelstra2000] it is called G3ip. We keep the name LJ for it.

Here is a derivation of $p \wedge q \Rightarrow q \wedge p$:
$$ \dfrac{\dfrac{\dfrac{}{p, q \Rightarrow q}\ \mathrm{Ax} \qquad \dfrac{}{p, q \Rightarrow p}\ \mathrm{Ax}}{p, q \Rightarrow q \wedge p}\ \mathrm{R}{\wedge}}{p \wedge q \Rightarrow q \wedge p}\ \mathrm{L}{\wedge} $$
Read from the bottom up, it is a search. The sequent $p \wedge q \Rightarrow q \wedge p$ can only end with $\mathrm{L}{\wedge}$ on $p \wedge q$ or with $\mathrm{R}{\wedge}$, and either rule says which premises to look for. Every formula in a premise of a rule of LJ is a subformula of a formula of its conclusion, so the search never has to guess a formula. @sec:cutel-consequences draws the consequences of this.

::: definition def:cutel-height (Height and size)
The *height* of a derivation is the number of rules on its longest branch, and its *size* is the number of its rules. An axiom $\mathrm{Ax}$ or $\mathrm{L}{\bot}$ by itself has height $1$ and size $1$.
:::

The derivation above has height $3$ and size $4$. The proofs of this chapter go by induction on the height. Since a premise of a rule has a derivation of smaller height than its conclusion, this is the induction on derivations of F2 (@lem:pnd-induction-derivations) in another form.

The axiom needs an atom. A sequent $\Gamma, A \Rightarrow A$ with a compound $A$ is still derivable, and the derivation takes $A$ apart on both sides.

::: lemma lem:cutel-identity (Identity)
For every multiset $\Gamma$ and formula $A$, the sequent $\Gamma, A \Rightarrow A$ is derivable in LJ.
:::

::: proof
Induction on $A$. If $A$ is an atom, use $\mathrm{Ax}$, and if $A = \bot$, use $\mathrm{L}{\bot}$. If $A = B \wedge C$, the induction hypothesis gives $\Gamma, C, B \Rightarrow B$ and $\Gamma, B, C \Rightarrow C$; $\mathrm{R}{\wedge}$ gives $\Gamma, B, C \Rightarrow B \wedge C$ and $\mathrm{L}{\wedge}$ gives $\Gamma, B \wedge C \Rightarrow B \wedge C$. If $A = B \vee C$, the hypothesis gives $\Gamma, B \Rightarrow B$ and $\Gamma, C \Rightarrow C$, and $\mathrm{R}{\vee}_1$, $\mathrm{R}{\vee}_2$ and then $\mathrm{L}{\vee}$ give $\Gamma, B \vee C \Rightarrow B \vee C$. If $A = B \to C$, the hypothesis gives $\Gamma, B \to C, B \Rightarrow B$ and $\Gamma, B, C \Rightarrow C$, which are the premises of $\mathrm{L}{\to}$ with the conclusion $\Gamma, B \to C, B \Rightarrow C$, and $\mathrm{R}{\to}$ gives $\Gamma, B \to C \Rightarrow B \to C$.
:::

The function `Id` of the package builds this derivation.

## A checker for derivations

The package `examples/F7/seq` uses the formulas of `examples/F7/cuho`. A `Sequent` has a slice `Gamma` that it treats as a multiset and a formula `C`, and a `Deriv` has its end sequent, the name of its last rule, the principal formula (the cut formula for the cut of @sec:cutel-structural) and the derivations of its premises.

::: algorithm alg:cutel-lj (Check a derivation in LJ)
Input: a derivation $d$. Output: nothing if every step of $d$ is an instance of a rule of LJ, and otherwise a step that is not, with the reason. The premises of a rule are checked before the rule, so the step that is reported has correct steps above it.

1. Check the derivations of the premises of $d$; if one of them fails, return its failure.
2. Check that the last rule of $d$ has the right number of premises.
3. For $\mathrm{Ax}$, check that the right side is an atom of the left side, and for $\mathrm{L}{\bot}$, that $\bot$ is on the left. For a right rule, check that the right side has its connective and that each premise is the sequent the rule asks for, with the left sides compared as multisets. For a left rule, check that the principal formula is on the left with the connective of the rule, remove one copy of it, and compare the premises in the same way.
:::

```go file=examples/F7/seq/seq.go region=cutel-check
// Check tests that every step of d is an instance of a rule of LJ, and gives the first step that is not.
func Check(d *Deriv) error {
    for _, p := range d.Prem {
        if err := Check(p); err != nil {
            return err
        }
    }
    return checkStep(d)
}

// checkStep tests the last step of d, and not its premises.
func checkStep(d *Deriv) error {
    g, c := d.Seq.Gamma, d.Seq.C
    bad := func(why string) error { return fmt.Errorf("%s at %s: %s", d.Rule, d.Seq, why) }
    n := map[string]int{Ax: 0, LBot: 0, RAnd: 2, LAnd: 1, ROr1: 1, ROr2: 1, LOr: 2, RImp: 1, LImp: 2, Cut: 2}
    want, ok := n[d.Rule]
    if !ok {
        return bad("no such rule")
    }
    if len(d.Prem) != want {
        return bad(fmt.Sprintf("%d premises, not %d", len(d.Prem), want))
    }
    prem := func(i int, gamma []*P, cc *P) bool {
        s := d.Prem[i].Seq
        return same(s.Gamma, gamma) && cuho.Equal(s.C, cc)
    }
    left := func(k cuho.PKind) ([]*P, bool) {
        if d.Main == nil || d.Main.Kind != k || index(g, d.Main) < 0 {
            return nil, false
        }
        return without(g, d.Main), true
    }
    switch d.Rule {
    case Ax:
        if c.Kind != cuho.Atom || index(g, c) < 0 {
            return bad("the right side is not an atom of the left side")
        }
    case LBot:
        if index(g, cuho.Falsum()) < 0 {
            return bad("no ⊥ on the left")
        }
    case RAnd:
        if c.Kind != cuho.And || !prem(0, g, c.A) || !prem(1, g, c.B) {
            return bad("the premises are not Γ ⇒ A and Γ ⇒ B")
        }
    case ROr1, ROr2:
        side := c.A
        if d.Rule == ROr2 {
            side = c.B
        }
        if c.Kind != cuho.Or || !prem(0, g, side) {
            return bad("the premise is not Γ ⇒ A or Γ ⇒ B")
        }
    case RImp:
        if c.Kind != cuho.Imp || !prem(0, with(g, c.A), c.B) {
            return bad("the premise is not Γ, A ⇒ B")
        }
    case LAnd:
        rest, ok := left(cuho.And)
        if !ok || !prem(0, with(rest, d.Main.A, d.Main.B), c) {
            return bad("the premise is not Γ, A, B ⇒ C")
        }
    case LOr:
        rest, ok := left(cuho.Or)
        if !ok || !prem(0, with(rest, d.Main.A), c) || !prem(1, with(rest, d.Main.B), c) {
            return bad("the premises are not Γ, A ⇒ C and Γ, B ⇒ C")
        }
    case LImp:
        rest, ok := left(cuho.Imp)
        if !ok || !prem(0, g, d.Main.A) || !prem(1, with(rest, d.Main.B), c) {
            return bad("the premises are not Γ, A → B ⇒ A and Γ, B ⇒ C")
        }
    case Cut:
        if d.Main == nil || !prem(0, g, d.Main) || !prem(1, with(g, d.Main), c) {
            return bad("the premises are not Γ ⇒ D and Γ, D ⇒ C")
        }
    }
    return nil
}
```

The function `Show` prints a derivation from the end sequent up, one rule a line, with the premises of a rule indented under it. The example `ExampleCheck` of the package builds the derivation above, checks it, and then replaces the right axiom by a step that claims $q \Rightarrow p$:

```text
L∧   p ∧ q ⇒ q ∧ p
  R∧   p, q ⇒ q ∧ p
    Ax   p, q ⇒ q
    Ax   p, q ⇒ p
<nil>
Ax at q ⇒ p: the right side is not an atom of the left side
```

The first check returns no error, which Go prints as `<nil>`. The second fails at the top, since the checker tests the premises first. @sec:cutel-g4ip gives the prover that finds derivations, and its command `seq -prove` prints them in the same format.

::: check chk:cutel-sequents
1. Give a derivation of $\Rightarrow p \to (q \to p)$ in LJ.
2. Which rules of LJ can end a derivation of $p \vee q \Rightarrow q \vee p$? Which of them lead to a derivation?
3. Is $p, p \Rightarrow q \wedge p$ the same sequent as $p \Rightarrow q \wedge p$? Is either one derivable?
:::
