---
title: The logic of a varying set
---

The subpresheaves of $P$ have meets and joins (@prop:pshf-sub-lattice), but a subpresheaf need not have a complement. This section finds what takes the place of the complement and of the implication, and when the logic is classical.

## An implication by stages

Start with the chain $[3]$ and the presheaf $P = \mathsf{y}(2)$, which has one element at each stage. Its subpresheaves are the sieves on $2$, so they are $\varnothing$, $\{0\}$, $\{0, 1\}$ and $\{0, 1, 2\}$. Let $A = \{0, 1\}$ and $B = \{0\}$. What should "$A$ implies $B$" be? In set theory it is the largest set $C$ with $C \cap A \subseteq B$. Here $C = \{0\}$ works, but $\{0, 1\}$ and $\{0, 1, 2\}$ do not. So "$A$ implies $B$" is $B$ itself. In the other direction, each $C$ has $C \cap B \subseteq A$, so "$B$ implies $A$" is all of $P$.

The set-theoretic formula $(P \setminus A) \cup B$ gives $\{0, 2\}$ for the first implication. This is not a subpresheaf. The largest $C$ is the right notion, and it leads to the following algebra.

::: definition def:pshf-heyting-algebra (Heyting algebra) {lean="none: Mathlib has Heyting algebras as HeytingAlgebra, and this chapter has no Lean ties"}
A **Heyting algebra** is a partially ordered set $H$ with a least element $0$ and a greatest element $1$. Each two elements $a$ and $b$ have a meet $a \wedge b$ and a join $a \vee b$. It also has an operation $\Rightarrow$ such that for all $x, a, b \in H$
$$ x \le (a \Rightarrow b) \iff x \wedge a \le b . $$
The operation $\Rightarrow$ is the **Heyting implication**, and $\neg a = (a \Rightarrow 0)$ is the negation of $a$.
:::

So $a \Rightarrow b$ is the largest $x$ with $x \wedge a \le b$, and $\neg a$ is the largest $x$ with $x \wedge a = 0$. In particular $a \wedge (a \Rightarrow b) \le b$, and $a \le \neg\neg a$ since $a \wedge \neg a = 0$. The rule says that $a \wedge -$ is the lower adjoint of $a \Rightarrow -$ in a Galois connection (@def:adj-galois). A lower adjoint keeps all joins that exist (@thm:adj-preserves-limits). So $a \wedge (b \vee c) = (a \wedge b) \vee (a \wedge c)$, and each Heyting algebra is a distributive lattice.

A Boolean algebra (@def:bool-algebra) is a Heyting algebra with $a \Rightarrow b = a' \vee b$. Indeed, $x \wedge a \le b$ gives $x = (x \wedge a) \vee (x \wedge a') \le b \vee a'$. Conversely, $x \le a' \vee b$ gives $x \wedge a \le (a' \wedge a) \vee (b \wedge a) \le b$. Then $\neg a = a'$. In this chapter the lattice with one element also counts as a Boolean algebra, although @def:bool-algebra asks that $0 \ne 1$. It is the lattice of the subpresheaves of the empty presheaf.

## Subpresheaves form a Heyting algebra

::: proposition prop:pshf-complete-heyting (Complete lattices with the distributive law) {lean="none: Mathlib builds this as Order.Frame.ofMinimalAxioms, and this chapter has no Lean ties"}
Let $L$ be a complete lattice in which $a \wedge \bigvee_i b_i = \bigvee_i (a \wedge b_i)$ for each $a$ and each family $(b_i)$. Then
$$ a \Rightarrow b = \bigvee \{ x \in L : x \wedge a \le b \} $$
makes $L$ a Heyting algebra. In particular, $\operatorname{Sub}(P)$ is a Heyting algebra for each presheaf $P$.
:::

::: proof
Let $x \wedge a \le b$. Then $x$ is one of the elements in the join, so $x \le a \Rightarrow b$. Conversely, let $x \le a \Rightarrow b$. By the law of distribution,
$$ x \wedge a \le (a \Rightarrow b) \wedge a = \bigvee \{ y \wedge a : y \wedge a \le b \} \le b . $$
So the rule of @def:pshf-heyting-algebra holds. The lattice $\operatorname{Sub}(P)$ is complete and has the law of distribution by @prop:pshf-sub-lattice.
:::

The join in the formula is a union of subpresheaves, so it gives no picture. The next result computes the implication one element at a time.

::: proposition prop:pshf-implication (Implication and negation by stages) {lean="none: the formula is about subpresheaves as this chapter defines them, and this chapter has no Lean ties"}
Let $A$ and $B$ be subpresheaves of $P$, and let $x \in P(c)$. Then $x \in (A \Rightarrow B)(c)$ if and only if for each arrow $f \colon d \to c$,
$$ x \cdot f \in A(d) \implies x \cdot f \in B(d) . $$
In particular, $x \in (\neg A)(c)$ if and only if $x \cdot f \notin A(d)$ for each arrow $f \colon d \to c$.
:::

::: proof
Let $I(c)$ be the set of the $x \in P(c)$ with the property. First, $I$ is a subpresheaf. Let $x \in I(c)$, $f \colon d \to c$ and $h \colon e \to d$. Then $(x \cdot f) \cdot h = x \cdot (fh)$, so the property of $x$ for $fh$ is the property of $x \cdot f$ for $h$. Second, $I \wedge A \le B$: for $x \in I(c) \cap A(c)$, take $f = 1_c$. Third, let $C$ be a subpresheaf with $C \wedge A \le B$, and let $x \in C(c)$. For each $f$, the element $x \cdot f$ is in $C(d)$. So if it is in $A(d)$, then it is in $B(d)$. Hence $x \in I(c)$, and $C \le I$. So $I$ is the largest $C$ with $C \wedge A \le B$, which is $A \Rightarrow B$. For $\neg A$ take $B = \varnothing$.
:::

So $x$ is in $A \Rightarrow B$ at the stage $c$ when it is in $B$ at each later stage at which it is in $A$. Kripke gave this rule for his models of intuitionistic logic [@kripke1965], and @sec:cuho-kripke of F7 studies these models. Chapter 6 of this book turns it into a full semantics. The function `Implies` of the package uses the rule.

```go file=examples/F10/sieves/sieves.go region=heyting
// Implies is the Heyting implication A ⇒ B.
func (P *Presheaf) Implies(A, B Sub) Sub {
    C := P.C
    out := make(Sub, len(P.Size))
    for c, n := range P.Size {
        out[c] = make([]bool, n)
        for x := 0; x < n; x++ {
            ok := true
            for f := 0; f < C.Arrows(); f++ {
                if C.Cod[f] == c {
                    y, b := P.Act[f][x], C.Dom[f]
                    if A[b][y] && !B[b][y] {
                        ok = false
                    }
                }
            }
            out[c][x] = ok
        }
    }
    return out
}

// Not is the pseudo-complement ¬A = A ⇒ 0.
func (P *Presheaf) Not(A Sub) Sub { return P.Implies(A, P.Empty()) }
```

::: example ex:pshf-negation (Negation in a graph)
Let $X$ be the triangle of @ex:pshf-classify, and let $A$ be its vertices $0$ and $1$ with no edge. A vertex has only itself as a restriction, so the vertex $2$ is in $\neg A$ and the vertices $0$ and $1$ are not. Each edge has an end in $A$, so no edge is in $\neg A$. Thus $\neg A$ is the vertex $2$. Now $\neg\neg A$ has the vertices $0$ and $1$. The edge $a \colon 0 \to 1$ is in $\neg\neg A$, since neither the edge nor its ends are in $\neg A$. The edges $b$ and $c$ have the end $2$, so they are not. So $\neg\neg A$ is $A$ with the edge $a$ added. @fig:pshf-negation shows the three subgraphs.
:::

::: figure fig:pshf-negation {fig=f10-pshf-negation width=0.85}
A subgraph $A$ of a triangle, its negation $\neg A$ and its double negation $\neg\neg A$, each in color. The double negation adds the edge between the two vertices of $A$. The program computes $\neg$ by @prop:pshf-implication and checks it against the largest subgraph that meets $A$ in nothing.
:::

The same argument works for each subgraph $A$ of each graph. The vertices of $\neg\neg A$ are the vertices of $A$, and its edges are all edges with both ends in $A$. So $A \vee \neg A$ is the whole graph only when each edge with an end in $A$ is an edge of $A$. The law of excluded middle fails, and so does the law $\neg\neg A = A$.

## When the logic is classical

For $G$-sets we saw in Section 1.5 that each subpresheaf has a complement. The next theorem shows that this happens exactly for groupoids.

::: theorem thm:pshf-boolean (Boolean exactly for groupoids) {lean="none: the volume plan marks a Lean proof of this theorem as new work, and this chapter has no Lean ties"}
Let $\mathcal{C}$ be a small category. The following are equivalent.

1. $\mathcal{C}$ is a groupoid: each arrow has an inverse.
2. For each presheaf $P$ on $\mathcal{C}$, the Heyting algebra $\operatorname{Sub}(P)$ is a Boolean algebra.
3. For each object $c$, the Heyting algebra $\operatorname{Sub}(\mathsf{y}(c))$ is a Boolean algebra.
:::

::: proof
From 1 to 2. Let $A \subseteq P$, and let $x \in P(c) \setminus A(c)$ and $f \colon d \to c$. If $x \cdot f \in A(d)$, then $x = (x \cdot f) \cdot f^{-1} \in A(c)$, which is false. So the complements $P(c) \setminus A(c)$ form a subpresheaf $A'$. It has $A \wedge A' = \varnothing$ and $A \vee A' = P$. The law of distribution holds by @prop:pshf-sub-lattice. So $\operatorname{Sub}(P)$ is a Boolean algebra.

From 2 to 3 there is nothing to prove.

From 3 to 1. Let $f \colon d \to c$. The arrows $fg$, for all $g$ with the codomain $d$, form a sieve $\langle f \rangle$ on $c$, so a subpresheaf of $\mathsf{y}(c)$. Let $B$ be its complement, with $\langle f \rangle \vee B = \mathsf{y}(c)$ and $\langle f \rangle \wedge B = \varnothing$. The join is the union at each stage, so $1_c \in \langle f \rangle$ or $1_c \in B$. If $1_c \in B$, then $B$ holds each $1_c \cdot h = h$, so $B = \mathsf{y}(c)$ and $\langle f \rangle = \langle f \rangle \wedge B = \varnothing$. This is false, since $f \in \langle f \rangle$. So $1_c = fg$ for some $g \colon c \to d$. The same argument for $g$ gives an $h \colon d \to c$ with $gh = 1_d$. Then $f = f(gh) = (fg)h = h$, so $gf = 1_d$ and $fg = 1_c$. So $f$ has the inverse $g$.
:::

So the logic of varying sets is classical only when each passage from one stage to another can be undone. The passage of time breaks this, and so does the inclusion of a vertex into an edge. In both cases the law of excluded middle fails.

::: check chk:pshf-heyting
1. In the chain $[3]$ with $P = \mathsf{y}(2)$, compute $\neg A$ and $\neg\neg A$ for each subpresheaf $A$.
2. In a Heyting algebra, show that $a \le b$ gives $\neg b \le \neg a$.
3. For graphs, give a subgraph $A$ of $\mathsf{y}(E)$ with $\neg\neg A = A$ and $A \vee \neg A \ne \mathsf{y}(E)$.
:::
