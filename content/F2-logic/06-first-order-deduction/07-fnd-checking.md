---
title: Checking first-order derivations
---

The checker of @sec:pnd-checking extends to first-order derivations. The rules for the connectives need no change. The new rules need two tests on formulas, one for an instance $\varphi[t/x]$ and one for a rewrite by an equation, and the eigenvariable condition needs a test on the open assumptions of each premise.

## The text format

The package examples/F2/nd reads first-order derivations in the format of Chapter 3, with formulas of the package examples/F2/fol of Chapter 5. The new rule names are `allI`, `allE`, `exI`, `exE`, `eqI` and `eqE`. The rule `exE` takes one label, for the assumption $\varphi$ of its second premise, and the other new rules take none. The derivation of @fig:fnd-opening is

```text
(impI 1 {∀x (P(x) ∧ Q(x)) → ∀x P(x)} (allI {∀x P(x)} (andE1 {P(x)}
    (allE {P(x) ∧ Q(x)} (hyp 1 {∀x (P(x) ∧ Q(x))})))))
```

A step of ${\forall}\mathrm{E}$ does not name its term $t$: the checker finds it. Given $\varphi$, $x$ and $\psi$, the function `Instance` walks $\varphi$ and $\psi$ together. Where $\varphi$ has a free occurrence of $x$, the part of $\psi$ at the same place must be $t$, and all these parts must be equal. Elsewhere the two formulas must agree. At the end, `Instance` tests that $t$ is substitutable for $x$ in $\varphi$ (@def:fol-substitutable). If $x$ is not free in $\varphi$, then $\psi$ must be $\varphi$ and any term will do. A step of ${=}\mathrm{E}$ does not name its formula $\varphi$ either. The function `Rewrites` tests that the conclusion comes from the second premise when some occurrences of $t$ are replaced by $u$. It also tests that no replaced occurrence lies in the scope of a quantifier on a variable of $t$ or $u$. Such a set of occurrences gives $\varphi$: put a new variable at the replaced places.

## The eigenvariable test

The condition of a step of ${\forall}\mathrm{I}$ or ${\exists}\mathrm{E}$ concerns the open assumptions of a premise. An assumption leaf is open in the premise of a step $S$ exactly when $S$ lies on the path from the leaf to the root, below the leaf. If a step discharges the leaf, $S$ must also lie above that step. The checker walks from the root, as in @alg:pnd-check, and keeps a stack of the conditions in force. Each label in the scope records the height of the stack at the step that discharges it. At a leaf, the conditions above this height are exactly those of the steps between the leaf and the step that discharges it.

::: algorithm alg:fnd-eigenvariable (Check a first-order derivation)
Input: a tree $D$ of nodes. Output: the list of its open assumptions, or a fault.

1. walk$(D)$ with the empty scope and the empty stack $C$; return the list of open assumptions that the walk collects
2. at an assumption $\gamma$ with the label $n$: let $k = h$ if $n$ is in the scope with the formula $\gamma$ and the height $h$, else $k = 0$. For each $(R, x)$ in $C$ above the height $k$: if $x$ is free in $\gamma$, fault
3. at a step of ${\forall}\mathrm{I}$ on $x$: push $(\forall\mathrm{I}, x)$, walk the premise, pop
4. at a step of ${\exists}\mathrm{E}$ on $x$ with the conclusion $\psi$ and the label $n$: if $x$ is free in $\psi$, fault. Walk the first premise. Push $(\exists\mathrm{E}, x)$, walk the second premise with $n$ in the scope for $\varphi$ at the height $|C|$, pop
5. at another step: test the rule as in @alg:pnd-check, with `Instance` for ${\forall}\mathrm{E}$ and ${\exists}\mathrm{I}$ and `Rewrites` for ${=}\mathrm{E}$; walk the premises, with the labels of discharging rules in the scope at the height $|C|$
:::

In step 4, the label of ${\exists}\mathrm{E}$ enters the scope after its own condition, so the test skips the discharged assumption $\varphi$, in which $x$ may be free. In the program, `test` is step 2, and `with` pushes a condition, walks a premise and pops:

```go file=examples/F2/nd/focheck.go region=fcheck
var conds []condition
// test checks the open assumption f against the conditions that came into force after the first k
test := func(f *fol.Formula, k int) error {
    for _, c := range conds[k:] {
        if f.IsFree(c.x) {
            return fmt.Errorf("nd: %s on %s breaks the eigenvariable condition: %s is free in the open "+
                "assumption %s", c.rule, c.x, c.x, f)
        }
    }
    return nil
}
```

The cases of the new rules follow. Each comment states the rule, and the conditions of ${\forall}\mathrm{E}$, ${\exists}\mathrm{I}$ and ${=}\mathrm{E}$ are inside `Instance` and `Rewrites`:

```go file=examples/F2/nd/focheck.go region=quantifiers
case "allI": // ∀x φ from φ; x is not free in an open assumption of the premise
    if c.Kind != fol.All || !fol.Equal(c.A, s[0]) {
        return bad()
    }
    return with(d.Sub[0], "allI", c.Var, 0, nil)
case "allE": // φ[t/x] from ∀x φ, for a term t substitutable for x in φ
    if s[0].Kind != fol.All {
        return bad()
    }
    if _, ok := Instance(s[0].A, s[0].Var, c); !ok {
        return bad()
    }
case "exI": // ∃x φ from φ[t/x], for a term t substitutable for x in φ
    if c.Kind != fol.Ex {
        return bad()
    }
    if _, ok := Instance(c.A, c.Var, s[0]); !ok {
        return bad()
    }
case "exE": // ψ from ∃x φ and a derivation of ψ from [φ]; x is not free in ψ nor in another open assumption
    if s[0].Kind != fol.Ex || !fol.Equal(s[1], c) {
        return bad()
    }
    x := s[0].Var
    if c.IsFree(x) {
        return fmt.Errorf("nd: exE on %s breaks the eigenvariable condition: %s is free in the "+
            "conclusion %s", x, x, d.Concl)
    }
    if err := walk(d.Sub[0]); err != nil {
        return err
    }
    return with(d.Sub[1], "exE", x, d.Labels[0], s[0].A)
case "eqI": // t = t
    if c.Kind != fol.Eq || !fol.EqualTerms(c.Args[0], c.Args[1]) {
        return bad()
    }
case "eqE": // φ[u/x] from t = u and φ[t/x]
    if s[0].Kind != fol.Eq || !Rewrites(s[1], c, s[0].Args[0], s[0].Args[1]) {
        return bad()
    }
```

On the faulty derivation of @fig:fnd-faulty-forall, the checker stops at the leaf $P(x)$. Its label 1 entered the scope at the height 1, below the inner ${\forall}\mathrm{I}$, and the message is

```text
nd: allI on x breaks the eigenvariable condition: x is free in the open assumption P(x)
```

::: proposition prop:fnd-check (The checker is correct)
@alg:fnd-eigenvariable accepts a tree $D$ exactly when $D$ is a first-order derivation, and then it returns the open assumptions of $D$. Let $n$ be the total length of the formulas of $D$, and $q$ the largest number of steps of ${\forall}\mathrm{I}$ and ${\exists}\mathrm{E}$ on a path from a leaf to the root. If $D$ has no step of ${=}\mathrm{E}$, the algorithm takes at most $c \cdot n (1 + q)$ steps for a constant $c$. A step of ${=}\mathrm{E}$ adds at most $c$ times the product of the lengths of its formulas.
:::

::: proof
The tests of the rules are those of @def:fnd-forall-rules, @def:fnd-exists-rules and @def:fnd-equality-rules, and the scope works as in @prop:pnd-check. For the conditions, by induction on the walk, the stack holds the conditions of the steps on the path from the root to the current node, in order. A label in the scope records the number of those steps below the step that took the label. So at a leaf, the conditions above the recorded height, or all of them for a leaf that is open in $D$, are those of the steps in whose premise the leaf is open. Step 2 tests each of them, and step 4 tests the conclusion of ${\exists}\mathrm{E}$.

For the cost, each node is visited once. The test of a rule compares the formulas at its step. The comparisons in `Instance` and in the test of the other rules are linear in the lengths of the formulas, since each part of a formula is compared once. In `Rewrites` each place of the formula may be compared with $t$, which gives the product. At a leaf $\gamma$, step 2 tests at most $q$ conditions, each in time linear in the length of $\gamma$.
:::

For the derivations of this chapter $q$ is at most 2, and the test is cheap. A derivation with $q$ large has long chains of quantifier steps, and the test then reads each leaf once for each step.

::: check chk:fnd-checking
1. Write the derivation of @prop:fnd-exchange in the text format.
2. At which node and with which message does the checker reject the tree of @ex:fnd-exists-faulty?
3. What does `Instance` return for $\varphi = P(x)$, $\psi = P(y)$, and for $\varphi = R(x, x)$, $\psi = R(c, y)$?
:::
