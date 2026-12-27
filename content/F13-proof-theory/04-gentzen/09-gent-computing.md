---
title: Names on a computer
---

The definition of the names is already a program. The package `examples/F13/omegaproofs` contains it, and the tables and numbers of Section 4.8 come from its tests. The formulas and the finite derivations are those of the package of @sec:focl-computing, and the codes are those of @sec:onot-computing.

## The algorithm

::: algorithm alg:gent-names (A walk through an infinite derivation) {lean="none: the program in examples/F13/omegaproofs checks it by tests"}
Input: a name $h$, a limit for the number of steps, and a way to choose a premise of each rule.

1. Compute $r = \operatorname{rule}(h)$ by recursion on the expression $h$, with the clauses of @def:gent-names.
2. If $r$ is an axiom, stop.
3. Choose a premise $n$ of $r$: only 0 for a rule with one premise, 0 or 1 for a rule with two, and any number for the ω-rule.
4. Replace $h$ by $h[n]$. Compute its last sequent, its ordinal and its number $c$. Go to step 1, unless the limit is reached.
:::

By @thm:gent-names the ordinals fall on the walk, and the codes are a well-order. So the walk ends at an axiom also without a limit. It goes through a tree that may have infinitely many branches, and it looks only at one of them.

The three operations make a name from other names. The program stores the last sequent, the ordinal and the number $c$ (called `rank`) with each name.

```go file=examples/F13/omegaproofs/name.go region=operations
// Invert puts the sign of inversion on h. It replaces c = ∀x B in the last sequent by B(k), and c = B_0 ∧ B_1 by B_k.
func Invert(c *Formula, k int, h *Name) *Name {
    return &Name{Kind: Inv, F: c, K: k, Sub: []*Name{h}, end: h.end.Minus(c).Plus(minor(c, k)), ord: h.ord,
        rank: h.rank}
}

// Reduce puts the sign of reduction on names h and g for sequents with c and ¬c. It exchanges them if needed, so that c
// is a conjunction, a formula ∀x B, a true literal or a formula X(n).
func Reduce(c *Formula, h, g *Name) *Name {
    n := cutelim.Not(c)
    if c.Op == cutelim.Or || c.Op == cutelim.Ex || TrueLit(n) || c.Op == cutelim.Lit && c.Rel == "X" && c.Neg {
        c, h, g = n, g, h
    }
    return &Name{Kind: Red, F: c, Sub: []*Name{h, g}, end: joined(c, h, g), ord: ordinals.Oplus(h.ord, g.ord),
        rank: max(h.rank, g.rank, c.Rank())}
}

// Eliminate puts the sign of elimination on h. It lowers the rank of each cut.
func Eliminate(h *Name) *Name {
    return &Name{Kind: Elim, Sub: []*Name{h}, end: h.end, ord: ordinals.Pow(h.ord), rank: max(h.rank-1, 0)}
}
```

The last rule and the parts follow the cases (a) to (d) and the clauses for $\mathsf{I}$ and $\mathsf{E}$ word for word.

```go file=examples/F13/omegaproofs/part.go region=rule
// Rule is the last rule of the derivation with the name h.
func (h *Name) Rule() Rule {
    switch h.Kind {
    case Inv:
        r := h.Sub[0].Rule()
        if r.uses(h.F) {
            return Rule{Kind: RepR}
        }
        return r
    case Red:
        if IsAxiom(h.end) {
            return Rule{Kind: AxR}
        }
        switch r := h.Sub[1].Rule(); {
        case r.uses(cutelim.Not(h.F)):
            return Rule{Kind: CutR, Main: minor(h.F, r.K)}
        case r.Kind == AxR:
            return h.Sub[0].Rule()
        default:
            return r
        }
    case Elim:
        r := h.Sub[0].Rule()
        if r.Kind == CutR {
            return Rule{Kind: RepR}
        }
        return r
    }
    return h.ownRule()
}

// Part is the name of the premise number n of h.
func (h *Name) Part(n int) *Name {
    switch h.Kind {
    case Inv:
        if r := h.Sub[0].Rule(); r.uses(h.F) {
            n = h.K
        }
        return Invert(h.F, h.K, h.Sub[0].Part(n))
    case Red:
        c, h0, h1 := h.F, h.Sub[0], h.Sub[1]
        switch r := h1.Rule(); {
        case r.uses(cutelim.Not(c)) && n == 0:
            return Invert(c, r.K, h0)
        case r.uses(cutelim.Not(c)):
            return Reduce(c, h0, h1.Part(0))
        case r.Kind == AxR:
            return h0.Part(n)
        default:
            return Reduce(c, h0, h1.Part(n))
        }
    case Elim:
        g := h.Sub[0]
        if r := g.Rule(); r.Kind == CutR {
            return Reduce(r.Main, Eliminate(g.Part(0)), Eliminate(g.Part(1)))
        }
        return Eliminate(g.Part(n))
    }
    return h.ownPart(n)
}

// uses says whether r is a logical rule with the main formula f.
func (r Rule) uses(f *Formula) bool { return r.Kind != CutR && r.Main != nil && r.Main.Eq(f) }
```

The function `Path` is the walk of @alg:gent-names. With the name `Small(3)` of @eq:gent-small-name and two signs $\mathsf{E}$ it gives the ten lines of @ex:gent-names.

## A theorem of arithmetic

The package also has the proof of $\forall x \, (0 + x = x)$ from @ex:gent-embedding, with three cuts on axioms. Its name has the ordinal $\omega + 7$ and $c = 5$. Five signs $\mathsf{E}$ give a name without cuts, and its ordinal is a tower of five powers of $\omega$ with $\omega + 7$ at the top. The walk from this name begins with 8 repetitions. Then comes the ω-rule with the main formula $\forall x \, (0 + x = x)$. If we choose the premise number 5, the next sequent contains $\bar{5} = \bar{5}$, and it is an axiom. So the program finds the derivation of the height 1 from @ex:gent-left-identity again, apart from the repetitions. It computed it from the proof by induction.

What do the tests say about @thm:gent-names? One test walks along 1000 random paths that start from 50 names. One of them is the name with the ordinal $\omega + 7$, two are small names as in @eq:gent-small-name, and the others have cuts on random formulas of rank at most 4. Every second path starts after all cuts are eliminated. The premise of each ω-rule is a random number from 0 to 5. At each step the test checks the three parts of the theorem. In the paths without cuts it also checks that no rule is a cut and that each formula is a subformula of the first sequent, where an instance $B(n)$ counts as a subformula of $\forall x \, B(x)$ and of $\exists x \, B(x)$. Another test checks the derivations of the eight axioms of $\mathsf{Q}$ for the premises 0 to 7 of each ω-rule. For $\mathsf{T}(A)$ the program looks for a witness only up to the largest number in the formula, and this is right for the axioms of $\mathsf{Q}$ but not for each formula. The tests say nothing about larger numbers or other names. For them we have the proof.

::: check chk:gent-computing

1. Which lines of the function `Rule` are the case (c) of the reduction?
2. Why does the walk from a name without cuts for $\bar{0} = \bar{1}$ never reach step 2 with an axiom?
3. The function `Part` calls `Rule` for smaller expressions only. Which call in the case `Red` shows this?
:::
