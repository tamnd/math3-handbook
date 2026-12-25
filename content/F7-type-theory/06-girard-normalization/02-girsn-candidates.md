---
title: "Reducibility candidates"
---

A candidate is a set of terms with the three properties that Tait's proof uses. This section defines candidates, proves that they are closed under the two constructions that the types need, and finds the least one.

## Neutral terms and candidates

::: definition def:girsn-neutral (Neutral term)
A **neutral term** is a term that is not an abstraction: a variable or an application, as in @def:stlc-reducible.
:::

::: lean def:girsn-neutral
:::

A neutral term $M$ makes no new redex when it is put in front of an argument: the redexes of $M N$ are those of $M$ and of $N$. This is the reason for the condition CR3 below, as in the proof of @prop:stlc-reducible-sn.

::: definition def:girsn-candidate (Reducibility candidate)
A **reducibility candidate** is a set $R$ of terms with three properties.

1. (CR1) $R \subseteq \mathrm{SN}$.
2. (CR2) If $M \in R$ and $M \to_\beta M'$, then $M' \in R$.
3. (CR3) If $M$ is neutral and every $M'$ with $M \to_\beta M'$ is in $R$, then $M \in R$.

We write $\mathcal{C}$ for the set of all candidates.
:::

::: lean def:girsn-candidate
:::

A neutral term in normal form has no reduct, so CR3 puts it in every candidate. In particular every candidate contains every variable, and so it is not empty.

CR3 also fills a candidate from below. Let a neutral term be in SN, and let every term that it reaches be neutral. Then CR3 puts the normal ones in first and then each term whose reducts are already in, in the order of $\nu$ (@fig:girsn-conditions). An abstraction stops this, since CR3 says nothing about it.

::: figure fig:girsn-conditions {fig=f7-girsn-conditions width=1.0}
CR3 on two reduction graphs. Left, the four terms that $(\lambda x.x\,y)\,((\lambda z.z)\,w)$ reaches are all neutral. The numbers give the order in which CR3 puts them in every candidate: first $w\,y$, which has no reduct, then the two terms with $\nu = 1$, in either order, then the top term with $\nu = 2$. Right, the only reduct of $(\lambda x.x)\,(\lambda y.y)$ is the abstraction $\lambda y.y$, so CR3 forces neither term into every candidate.
:::

::: proposition prop:girsn-sn-candidate (SN is a candidate)
The set SN is a candidate, and it contains every candidate.
:::

::: proof
CR1 holds by the definition. For CR2, an infinite reduction of $M'$ would give one of $M$, with the step $M \to_\beta M'$ in front. For CR3, an infinite reduction of $M$ starts with a step to some $M'$ and goes on as an infinite reduction of $M'$; if every such $M'$ is in SN, there is none. Every candidate is a subset of SN by CR1.
:::

::: lean prop:girsn-sn-candidate
:::

## The arrow and the intersection

For sets $R$ and $S$ of terms, let
$$ R \to S = \{ M \mid M N \in S \text{ for every } N \in R \}. $$
For candidates $R$ and $S$ this is the set that Tait's method gives to an arrow type, with $R$ and $S$ in place of $\mathrm{Red}_A$ and $\mathrm{Red}_B$.

::: proposition prop:girsn-arrow (Arrow of candidates)
If $R$ and $S$ are candidates, then so is $R \to S$.
:::

::: proof
The proof of @prop:stlc-reducible-sn for the type $A \to B$ uses only CR1 to CR3 for $\mathrm{Red}_A$ and $\mathrm{Red}_B$. We repeat it with $R$ and $S$. For CR1, let $M \in R \to S$. A variable $x$ is in $R$, so $M x \in S \subseteq \mathrm{SN}$, and an infinite reduction of $M$ would give one of $M x$. For CR2, if $M \in R \to S$ and $M \to_\beta M'$, then for $N \in R$ we have $M N \in S$ and $M N \to_\beta M' N$, so $M' N \in S$ by CR2 for $S$. For CR3, let $M$ be neutral with all its one-step reducts in $R \to S$, and let $N \in R$. We prove $M N \in S$ by induction on $\nu(N)$, which exists by CR1 for $R$. The term $M N$ is neutral, so by CR3 for $S$ it is enough that each one-step reduct of $M N$ is in $S$. Since $M$ is not an abstraction, $M N$ is not a redex, so a step of $M N$ is a step of $M$ or of $N$. A step to $M' N$ has $M' \in R \to S$, so $M' N \in S$. A step to $M N'$ has $N' \in R$ by CR2 for $R$ and $\nu(N') < \nu(N)$, so $M N' \in S$ by the induction hypothesis.
:::

::: lean prop:girsn-arrow
:::

::: proposition prop:girsn-forall (Intersections of candidates)
1. The intersection of a nonempty family of candidates is a candidate.
2. Let $\mathrm{N}_0$ be the set of the terms $M \in \mathrm{SN}$ such that no reduction of $M$ ends in an abstraction. Then $\mathrm{N}_0$ is a candidate, and it is contained in every candidate. So $\mathrm{N}_0$ is the intersection of all candidates.
:::

::: proof
1. Let $R = \bigcap_i R_i$, with at least one index $i_0$. Then $R \subseteq R_{i_0} \subseteq \mathrm{SN}$. If $M \in R$ and $M \to_\beta M'$, then $M' \in R_i$ for each $i$ by CR2 for $R_i$. If $M$ is neutral and its reducts are in $R$, they are in each $R_i$, so $M \in R_i$ by CR3 for $R_i$, for each $i$.
2. CR1 holds by the definition. For CR2, the reductions of a reduct $M'$ of $M$ are parts of reductions of $M$. For CR3, let $M$ be neutral with all its one-step reducts in $\mathrm{N}_0$. Then $M \in \mathrm{SN}$, as in @prop:girsn-sn-candidate. A reduction of $M$ is either empty, and ends in the neutral $M$, or it starts with a step to a reduct, and then it does not end in an abstraction. So $M \in \mathrm{N}_0$. Now let $R$ be a candidate. We show that each $M \in \mathrm{N}_0$ is in $R$, by induction on $\nu(M)$. The term $M$ is neutral, since the empty reduction ends in $M$. Its one-step reducts are in $\mathrm{N}_0$ by CR2, with a smaller $\nu$, so they are in $R$ by the induction hypothesis, and $M \in R$ by CR3 for $R$.
:::

::: lean prop:girsn-forall
:::

So the candidates, ordered by inclusion, lie between the least candidate $\mathrm{N}_0$ and the largest candidate SN (@fig:girsn-lattice). Every family of candidates has a greatest lower bound, its intersection, or SN for the empty family. Every family also has a least upper bound, the intersection of the candidates that contain all its members, so $\mathcal{C}$ is a complete lattice. @exr:girsn-reach gives many candidates between the two ends.

::: figure fig:girsn-lattice {fig=f7-girsn-lattice width=1.0}
The candidates between $\mathrm{N}_0$ and SN. The inner set $\mathrm{N}_0$ holds the variables, $x\,(\lambda y.y)$ and $(\lambda y.y)\,x$, terms in SN that never reach an abstraction. The candidate $\mathrm{N}_0 \to \mathrm{N}_0$ of @prop:girsn-arrow adds $\lambda y.y$ and $\lambda x.x\,x$, which send each term of $\mathrm{N}_0$ to a term of $\mathrm{N}_0$. The candidate SN holds all strongly normalizing terms, among them $\lambda x.\lambda y.y$, which sends $x$ to $\lambda y.y$. The term $\Omega$ is in no candidate.
:::

## Testing the conditions

A candidate is an infinite set, so a program cannot test it. It can test the conditions on a finite set $U$ of terms in SN that is closed under one-step reduction. If $R$ is a candidate, then $R \cap U$ passes the tests of CR2 and CR3 inside $U$, since the reducts of a term of $U$ are in $U$. The function `Close` builds such a $U$ from a list of terms, with $\nu$ of each term. `Check` tests a subset, and `Least` computes $\mathrm{N}_0 \cap U$ by CR3, in the order of $\nu$:

```go file=examples/F7/girsn/cand.go region=girsn-neutral
// Neutral tells whether m is neutral: a variable or an application, and not
// an abstraction. Put in front of an argument, a neutral term makes no redex.
func Neutral(m *ulc.Term) bool { return m.Kind != ulc.Lam }

// Universe is a finite set of strongly normalizing terms that is closed under
// one-step reduction: Next[i] lists the reducts of Terms[i], and Nu[i] is ν.
type Universe struct {
    Terms []*ulc.Term
    Next  [][]int
    Nu    []int
}

// Check tests CR2 and CR3 for the subset r of u, where r[i] says whether
// Terms[i] is in it. CR1 holds since every term of u is strongly normalizing.
// It gives "" when r passes, or the first failure.
func (u *Universe) Check(r []bool) string {
    for i, m := range u.Terms {
        all := true
        for _, j := range u.Next[i] {
            if r[i] && !r[j] {
                return fmt.Sprintf("CR2 fails: %s is in, its reduct %s is not", ulc.Show(m), ulc.Show(u.Terms[j]))
            }
            all = all && r[j]
        }
        if !r[i] && Neutral(m) && all {
            return fmt.Sprintf("CR3 fails: %s is neutral, its reducts are in, it is not", ulc.Show(m))
        }
    }
    return ""
}

// Least gives the least subset of u that satisfies CR3: a term is in it when
// it is neutral and all its reducts are in it. The reducts of a term have a
// smaller ν, so the terms are decided in the order of ν.
func (u *Universe) Least() []bool {
    r := make([]bool, len(u.Terms))
    for v := 0; ; v++ {
        more := false
        for i, m := range u.Terms {
            if u.Nu[i] != v {
                more = more || u.Nu[i] > v
                continue
            }
            r[i] = Neutral(m)
            for _, j := range u.Next[i] {
                r[i] = r[i] && r[j]
            }
        }
        if !more {
            return r
        }
    }
}
```

`ExampleUniverse` takes for $U$ the terms that five terms reach. The set of all of them passes. The set of the normal terms fails, at the first term that CR3 forces in, and the least set holds the neutral terms that reach no abstraction:

```text
U: (λx.x)y, (λx.x)(λy.y), (λx.xx)(λy.y), x(λy.y), λx.(λy.y)x, y, λy.y
all of U: passes
normal terms: CR3 fails: (λx.x)y is neutral, its reducts are in, it is not
least: (λx.x)y, x(λy.y), y
least set: passes
```

::: check chk:girsn-candidates
1. Which of $(\lambda x.x)\,y$ and $(\lambda x.x)\,(\lambda y.y)$ are in $\mathrm{N}_0$?
2. Why does every candidate contain $x\,y$?
3. Why is the set of the neutral terms in SN not a candidate?
:::
