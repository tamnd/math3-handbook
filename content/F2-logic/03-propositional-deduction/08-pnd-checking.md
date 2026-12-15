---
title: Proof checking
---

Property 2 of @sec:pnd-why asks that an algorithm can check a proof. This section gives the algorithm for natural deduction and shows that it runs in linear time. It also gives a second layout of the same derivations, in numbered lines, which is the form used in many textbooks and some proof assistants.

## Derivations as data

A program stores a derivation as a tree of nodes. Each node holds the name of its rule, its labels, its conclusion and the list of the derivations of its premises. An assumption is a node with the rule `hyp`, its own label and no premises. The package examples/F2/nd reads derivations in a text format with one pair of parentheses for each node:

```text
(impI 1 {p → (q → p)} (impI 2 {q → p} (hyp 1 {p})))
```

This is the derivation of @ex:pnd-h1 for $p$ and $q$. The rule names are `andI`, `andE1`, `andE2`, `impI`, `impE`, `orI1`, `orI2`, `orE`, `botE` and `raa`. The rule `orE` takes two labels, the other discharging rules take one, and the other rules take none.

## The checker

A first idea is to compute the open assumptions from the leaves down, as step 2 of @def:pnd-derivation does. The checker of the package goes the other way, from the root up. It keeps a scope, a map from labels to formulas. When it enters a premise in which a rule discharges $\psi$ with the label $n$, it sets $n$ to $\psi$, and when it leaves the premise it restores the old value. An assumption with a label in the scope must carry the formula of the scope, and it is discharged. An assumption whose label is not in the scope is open.

::: algorithm alg:pnd-check (Check a derivation)
Input: a tree $D$ of nodes. Output: the list of its open assumptions, or a fault.

1. walk$(D, s)$ with the empty scope $s$; return the list of open assumptions that the walk collects
2. walk$(D, s)$: if $D$ is an assumption $\varphi$ with the label $n$:
3. if $n \in s$ and $s(n) \neq \varphi$: fault; if $n \notin s$: add $(\varphi, n)$ to the list
4. otherwise: if the conclusion of $D$ and the conclusions of its premises do not form an instance of its rule: fault
5. for each premise $D_i$: if the rule discharges $\psi$ with the label $n \geq 1$ in it, walk$(D_i, s[n \mapsto \psi])$, else walk$(D_i, s)$
:::

The program follows the algorithm. In it, `Norm` replaces $\neg \varphi$ by $\varphi \to \bot$ and $\varphi \leftrightarrow \psi$ by the conjunction of two implications, so that the rules see only $\wedge$, $\vee$, $\to$ and $\bot$. The function `under` walks a premise with one more label in scope.

```go file=examples/F2/nd/check.go region=check
var open []*formula.Formula
scope := map[int]*formula.Formula{}
var walk func(d *Derivation) error
// under walks d with the label l in scope for the formula f, and then restores the scope
under := func(d *Derivation, l int, f *formula.Formula) error {
    if l == 0 {
        return fmt.Errorf("nd: label 0 cannot be discharged")
    }
    old, had := scope[l]
    scope[l] = f
    err := walk(d)
    if had {
        scope[l] = old
    } else {
        delete(scope, l)
    }
    return err
}
walk = func(d *Derivation) error {
    c := Norm(d.Concl)
    s := make([]*formula.Formula, len(d.Sub))
    for i, p := range d.Sub {
        s[i] = Norm(p.Concl)
    }
    bad := func() error { return fmt.Errorf("nd: the rule %s does not give %s", d.Rule, d.Concl) }
    switch d.Rule {
    case "hyp":
        if f, ok := scope[d.Labels[0]]; ok {
            if !formula.Equal(f, c) {
                return fmt.Errorf("nd: the assumption %s has label %d, which discharges %s", d.Concl,
                    d.Labels[0], f)
            }
            return nil
        }
        open = append(open, d.Concl)
        return nil
    case "andI":
        if !formula.Equal(c, formula.Conj(s[0], s[1])) {
            return bad()
        }
    case "andE1", "andE2":
        if s[0].Kind != formula.And || !formula.Equal(c, part(s[0], d.Rule == "andE1")) {
            return bad()
        }
    case "impI":
        if c.Kind != formula.Imp || !formula.Equal(c.B, s[0]) {
            return bad()
        }
        return under(d.Sub[0], d.Labels[0], c.A)
    case "impE":
        if !formula.Equal(s[0], formula.Impl(s[1], c)) {
            return bad()
        }
    case "orI1", "orI2":
        if c.Kind != formula.Or || !formula.Equal(s[0], part(c, d.Rule == "orI1")) {
            return bad()
        }
    case "orE":
        if s[0].Kind != formula.Or || !formula.Equal(s[1], c) || !formula.Equal(s[2], c) {
            return bad()
        }
        if err := walk(d.Sub[0]); err != nil {
            return err
        }
        if err := under(d.Sub[1], d.Labels[0], s[0].A); err != nil {
            return err
        }
        return under(d.Sub[2], d.Labels[1], s[0].B)
    case "botE":
        if !formula.Equal(s[0], bot) {
            return bad()
        }
    case "raa":
        if !formula.Equal(s[0], bot) {
            return bad()
        }
        return under(d.Sub[0], d.Labels[0], formula.Impl(c, bot))
    }
    for _, p := range d.Sub {
        if err := walk(p); err != nil {
            return err
        }
    }
    return nil
}
err := walk(d)
```

::: proposition prop:pnd-check (The checker is correct and linear)
@alg:pnd-check reports a fault exactly when $D$ is not a derivation. If $D$ is a derivation, it returns the open assumptions of @def:pnd-open-assumption. It visits each node once, and its time is linear in the total length of the formulas of $D$.
:::

::: proof
By induction on $D$ we show that walk$(D, s)$ ends without a fault if and only if $D$ is a derivation and each open pair $(\chi, n)$ of $D$ with $n \in s$ has $\chi = s(n)$. In that case it collects the open pairs of $D$ whose label is not in $s$. For a leaf this is step 3. For a node with a rule, step 4 checks the instance. Let the rule discharge $\psi$ with the label $n$ in the premise $D_i$. By the hypothesis, the walk on $D_i$ succeeds exactly when $D_i$ is a derivation, its open pairs with the label $n$ have the formula $\psi$, and its other open pairs agree with $s$. The middle part is the condition of step 2 of @def:pnd-derivation. It collects the open pairs of $D_i$ without the label $n$ and without the labels of $s$, which are those that stay open in $D$. With the empty scope at the root, this is the claim. Each node is visited once, and the work at a node is a comparison of formulas, in time linear in their length; a map gives each step of the scope in constant time on average.
:::

@fig:pnd-checker shows the scope at each row of the derivation of H2. A program that checks a derivation needs no search and no truth table. The derivation carries all the information, and the checker only confirms each step. This is what makes proof assistants trustworthy: the program that checks proofs is small, and all the search for proofs happens outside it.

::: figure fig:pnd-checker {fig=f2-pnd-checker width=0.95}
@alg:pnd-check on the derivation of the axiom H2. From the conclusion up, each ${\to}\mathrm{I}$ adds its label to the scope, shown on the right row by row. Each leaf, in colour, finds its label in the scope of its row with the same formula, so all four leaves are discharged and the derivation has no open assumptions.
:::

## Lines with boxes

A derivation can also be written as numbered lines. Each line has a formula and a reason. An assumption opens a box, drawn as a vertical bar, and the rule that discharges the assumption closes the box: it cites the whole box as a range of lines. A line inside a box may use the lines above it in the same box or in an enclosing box, but not lines inside a box that is already closed. This is the layout of F. B. Fitch, and @fig:pnd-fitch shows the same derivation both ways.

::: figure fig:pnd-fitch {fig=f2-pnd-fitch width=0.95}
The derivation of $(p \vee q) \to (q \vee p)$ as a tree (left) and as seven lines with boxes (right). The box of line 1 runs to line 6, and ${\to}\mathrm{I}$ on line 7 closes it. The boxes from line 2 to line 3 and from line 4 to line 5 are the two cases of ${\vee}\mathrm{E}$ on line 6.
:::

The two layouts carry the same information. To turn lines into a tree, start from the last line and draw above each line the trees of the lines that it cites, with an assumption that a box closes as a discharged leaf. A line that is cited twice gives two copies, so the tree can be larger than the list of lines. To turn a tree into lines, list its nodes so that each premise comes before its conclusion, and draw a box for each discharged assumption around the lines that depend on it. The lines are easier to write by hand, since they grow from top to bottom. The tree shows at a glance which assumptions each formula depends on.

::: check chk:pnd-checking
1. Write the right tree of @fig:pnd-discharge in the text format.
2. What does @alg:pnd-check report for `(impI 1 {p → q} (hyp 1 {q}))`?
3. In @fig:pnd-fitch, may line 5 cite line 3? Why not?
:::
