---
title: The algebra of truth
---

For presheaves, Chapter 1 found that each $\operatorname{Sub}(P)$ is a Heyting algebra (@prop:pshf-complete-heyting). This section proves this in each topos, with maps on $\Omega$ that compute the operations, and it gives five tests for the Boolean case.

## Operations on $\Omega$

Let $\mathcal{E}$ be a topos. Define five maps by their subobjects:

1. $\bot \colon 1 \to \Omega$ classifies the subobject $0 \rightarrowtail 1$, which is a mono by @prop:etop-exactness.
2. $\wedge \colon \Omega \times \Omega \to \Omega$ classifies $(\top, \top) \colon 1 \rightarrowtail \Omega \times \Omega$.
3. $\vee \colon \Omega \times \Omega \to \Omega$ classifies the image of the map $[(1_\Omega, \top \, !_\Omega), (\top \, !_\Omega, 1_\Omega)] \colon \Omega + \Omega \to \Omega \times \Omega$.
4. $\Rightarrow \colon \Omega \times \Omega \to \Omega$ classifies the equalizer $\leq_\Omega \, \rightarrowtail \Omega \times \Omega$ of $\wedge$ and the projection $\pi_1$.
5. $\neg \colon \Omega \to \Omega$ is $\Rightarrow (1_\Omega, \bot \, !_\Omega)$.

In sets, these are the truth tables of "false", "and", "or", "implies" and "not". In sets, $\leq_\Omega$ holds the pairs $(a, b)$ with $a \wedge b = a$, the pairs other than $(\top, \bot)$.

On each $\operatorname{Sub}(X)$ we have the order, the least element $0$, the greatest element $X$, and the meet $A \wedge B$, which is the pullback. Let the *join* $A \vee B$ be the image of $[a, b] \colon A + B \to X$, for the monos $a$ and $b$. It is the least upper bound. Indeed, $A$ and $B$ lie in it through the two injections. If $A, B \leq C$, then $[a, b]$ factors through $C$, and so does its image, by @thm:etop-image. Let the *implication* be $A \Rightarrow B = (\chi_A, \chi_B)^{-1}(\leq_\Omega)$, and $\neg A = A \Rightarrow 0$.

::: proposition prop:etop-internal-heyting (Ω is a Heyting algebra) {lean="none: Mathlib has Heyting algebras as HeytingAlgebra but no elementary toposes, and this chapter has no Lean ties"}
Let $\mathcal{E}$ be a topos and $X$ an object.

1. For $A, B \in \operatorname{Sub}(X)$:
$$ \chi_0 = \bot \, !_X , \quad \chi_{A \wedge B} = \wedge (\chi_A, \chi_B) , \quad \chi_{A \vee B} = \vee (\chi_A, \chi_B) , \quad \chi_{A \Rightarrow B} = \Rightarrow (\chi_A, \chi_B) . $$
2. $\operatorname{Sub}(X)$ is a Heyting algebra (@def:pshf-heyting-algebra), and $\neg A$ is its negation of $A$.
3. For each map $f \colon Y \to X$, the inverse image $f^{-1}$ keeps $0$, $1$, $\wedge$, $\vee$ and $\Rightarrow$.
4. Each equation that holds in all Heyting algebras holds in $\Omega$, as an equation between maps $\Omega^n \to \Omega$.
:::

::: proof
*1.* The pullback of $0 \rightarrowtail 1$ along $!_X$ is $X \times 0$, which is initial (@prop:etop-exactness). So $\bot \, !_X$ classifies $0$. A map $x \colon T \to X$ factors through $(\chi_A, \chi_B)^{-1}(\top, \top)$ exactly when $\chi_A x = \top \, !_T$ and $\chi_B x = \top \, !_T$, that is, when $x$ factors through $A$ and through $B$. So this subobject is $A \wedge B$. The equation for $\Rightarrow$ is the definition.

For $\vee$, write $j = [(1, \top !), (\top !, 1)]$. By part 3 of @lem:etop-epi-stable, $(\chi_A, \chi_B)^{-1}(\operatorname{im} j)$ is the image of the pullback of $j$ along $(\chi_A, \chi_B)$. By stability of sums (@prop:etop-exactness), this pullback is the sum of the pullbacks of the two pieces of $j$. A map $x$ factors through the pullback of $(1, \top !)$ exactly when $(\chi_A x, \chi_B x) = (w, \top !)$ for some $w$, and then $w = \chi_A x$. So this pullback is $B$, and the other one is $A$. Thus the pullback of $j$ is $[b, a] \colon B + A \to X$, and its image is $A \vee B$.

*2.* It remains to prove $C \leq (A \Rightarrow B)$ if and only if $C \wedge A \leq B$. Let $c \colon C \rightarrowtail X$. Then $C \leq (A \Rightarrow B)$ when $(\chi_A c, \chi_B c)$ factors through the equalizer $\leq_\Omega$, that is, when $\wedge (\chi_A c, \chi_B c) = \chi_A c$. By naturality and part 1, this says $\chi_{c^{-1}A \wedge c^{-1}B} = \chi_{c^{-1} A}$, that is, $c^{-1}(A) \leq c^{-1}(B)$ in $\operatorname{Sub}(C)$. By (I1) of @sec:etop-images, this holds exactly when $\exists_c(c^{-1}(A)) \leq B$. As $c$ is a mono, $\exists_c(c^{-1}(A)) = C \wedge A$.

*3.* Each operation is a composite with a fixed map, by part 1. For example $\chi_{f^{-1}(A \vee B)} = \vee (\chi_A, \chi_B) f = \vee (\chi_{f^{-1}A}, \chi_{f^{-1}B}) = \chi_{f^{-1}A \vee f^{-1}B}$. The other operations are the same, and $f^{-1}(X) = Y$.

*4.* Let $s = t$ be an equation in $n$ variables. Let $A_i$ be the subobject of $\Omega^n$ classified by the projection $\pi_i$. The equation holds in the Heyting algebra $\operatorname{Sub}(\Omega^n)$ for the elements $A_1, \dots, A_n$. By part 1, the classifying maps of its two sides are the two maps $\Omega^n \to \Omega$ built from $\top$, $\bot$, $\wedge$, $\vee$, $\Rightarrow$ and $\pi_1, \dots, \pi_n$. So these two maps are equal.
:::

So $\Omega$ with these maps is an *internal Heyting algebra*, and $\mathcal{E}(X, \Omega) \cong \operatorname{Sub}(X)$ is an isomorphism of Heyting algebras for the operations taken stage by stage.

## Boolean toposes

As in Chapter 1, a Boolean algebra here is a Heyting algebra with $a \vee \neg a = 1$ for each $a$, and the lattice with one element counts.

::: definition def:etop-boolean (Boolean topos) {lean="none: Mathlib has Boolean algebras as BooleanAlgebra but no elementary toposes, and this chapter has no Lean ties"}
A topos is a **Boolean topos** if $A \vee \neg A = X$ for each object $X$ and each $A \in \operatorname{Sub}(X)$, so that each $\operatorname{Sub}(X)$ is a Boolean algebra.
:::

Two subobjects $A, C$ of $X$ are *complements* if $A \wedge C = 0$ and $A \vee C = X$. Then $[a, c] \colon A + C \to X$ is an isomorphism. Indeed, sums are stable, so its kernel pair is the sum of the four pullbacks $A \times_X A$, $A \times_X C$, $C \times_X A$ and $C \times_X C$ (as in the proof of @lem:gira-sum-pullback). The middle two are $A \wedge C = 0$, and the outer two are $A$ and $C$ with equal projections, as $a$ and $c$ are monos. So the projections of the kernel pair are equal, and $[a, c]$ is a mono. Its image is $A \vee C = X$, so it is also an epi, and it is an isomorphism.

::: theorem thm:etop-boolean-forms (Five forms of Boolean) {lean="none: this chapter has no Lean ties"}
For a topos $\mathcal{E}$, these conditions are equivalent.

1. $\mathcal{E}$ is Boolean.
2. $\operatorname{Sub}(\Omega)$ is a Boolean algebra.
3. $\neg \neg = 1_\Omega$.
4. $[\top, \bot] \colon 1 + 1 \to \Omega$ is an isomorphism.
5. The subobject $\top \colon 1 \rightarrowtail \Omega$ has a complement.
:::

::: proof
*1 gives 2.* This is a special case.

*2 gives 5.* In a Boolean algebra, $\neg a$ is a complement of $a$, since $a \wedge \neg a = 0$.

*5 gives 4.* Let $c \colon C \rightarrowtail \Omega$ be a complement of $\top$. By the remark before the theorem, $[\top, c] \colon 1 + C \to \Omega$ is an isomorphism. The map $c$ classifies $c^{-1}(\top) = C \wedge \top = 0$, so $c = \bot \, !_C$, and $C \leq \bot$ in $\operatorname{Sub}(\Omega)$. Also $\bot \wedge \top = 0$, since $\bot^{-1}(\top) = 0$. A Heyting algebra is distributive (Chapter 1, after @def:pshf-heyting-algebra), so $\bot = \bot \wedge (\top \vee C) = (\bot \wedge \top) \vee (\bot \wedge C) = \bot \wedge C$, and $\bot \leq C$. So $C$ is the subobject $\bot \colon 1 \rightarrowtail \Omega$, and $[\top, \bot]$ is an isomorphism.

*4 gives 3.* By part 1 of @prop:etop-internal-heyting with $X = 1$, the map $\neg \top$ classifies $\neg 1 = 0$ in $\operatorname{Sub}(1)$, so $\neg \top = \bot$. In the same way $\neg \bot$ classifies $\neg 0 = 1$, so $\neg \bot = \top$. Thus $\neg\neg$ fixes $\top$ and $\bot$, and $\neg \neg \, [\top, \bot] = [\top, \bot]$. As $[\top, \bot]$ is an isomorphism, $\neg\neg = 1_\Omega$.

*3 gives 1.* Let $A \in \operatorname{Sub}(X)$. In each Heyting algebra $\neg (a \vee b) = \neg a \wedge \neg b$, since $x \wedge (a \vee b) = (x \wedge a) \vee (x \wedge b)$ is $0$ exactly when both terms are $0$. So $\neg (A \vee \neg A) = \neg A \wedge \neg \neg A = 0$, and $\neg\neg(A \vee \neg A) = \neg 0 = X$. By part 1 of @prop:etop-internal-heyting, $\chi_{\neg\neg U} = \neg\neg \chi_U = \chi_U$ for each $U$, so $\neg\neg U = U$. With $U = A \vee \neg A$ we get $A \vee \neg A = X$.
:::

The toposes of sets in part 1 of @prop:etop-examples are Boolean, and so are the finite $G$-sets: the complement of a sub-$G$-set is a sub-$G$-set. Finite graphs are not Boolean.

::: example ex:etop-graph-implication (Implication on the five edges of Ω for graphs)
In finite graphs, $\Omega$ has the two vertices $\top, \bot$ and five edges, the sieves on $E$ of @ex:pshf-omega-graph. Write $1$ for the largest sieve $\{1_E, s, t\}$, then $st = \{s, t\}$, $s = \{s\}$, $t = \{t\}$ and $0 = \varnothing$. The edges of $\Omega \times \Omega$ are pairs of sieves. The map $\Rightarrow$ sends $(S, T)$ to the sieve of the arrows $f$ into $E$ such that $f g \in S$ gives $f g \in T$ for each $g$. Here is its table, with $S$ in the rows and $T$ in the columns.

| $S \Rightarrow T$ | $1$ | $st$ | $s$ | $t$ | $0$ |
|---|---|---|---|---|---|
| $1$ | $1$ | $st$ | $s$ | $t$ | $0$ |
| $st$ | $1$ | $1$ | $s$ | $t$ | $0$ |
| $s$ | $1$ | $1$ | $1$ | $t$ | $t$ |
| $t$ | $1$ | $1$ | $s$ | $1$ | $s$ |
| $0$ | $1$ | $1$ | $1$ | $1$ | $1$ |

The last column is $\neg$. It gives $\neg st = 0$ and $\neg\neg st = 1 \neq st$. So $\neg\neg \neq 1_\Omega$, and finite graphs do not form a Boolean topos. All graphs do not form one either, by @thm:pshf-boolean, since the category of $V$ and $E$ is not a groupoid. In the same way, $1 + 1$ has two edges and $\Omega$ has five, so $[\top, \bot]$ is not an isomorphism. @fig:etop-truth-table draws the table. The method `Implies` computes each entry.

```go file=examples/F10/finitetopos/omega.go region=implies
// Implies returns the sieve S ⇒ T on c. It holds the arrows f into c such
// that, for each arrow g with fg defined, fg in S gives fg in T.
func (C *Cat) Implies(c int, S, T uint64) uint64 {
    var out uint64
    for _, f := range C.Into(c) {
        ok := true
        for g := range C.Dom {
            fg := C.Comp[f][g]
            if fg != None && S>>fg&1 == 1 && T>>fg&1 == 0 {
                ok = false
            }
        }
        if ok {
            out |= 1 << f
        }
    }
    return out
}
```
:::

::: figure fig:etop-truth-table {fig=f10-etop-truth-table width=0.95}
Left: the five sieves on $E$, ordered by inclusion, from $0$ at the bottom to $1$ at the top. Right: the table of $S \Rightarrow T$ for the graph topos, with the shade of each cell given by the size of the sieve. The program computes the table from the definition and checks that $R \leq (S \Rightarrow T)$ holds exactly when $R \wedge S \leq T$, for all $125$ triples.
:::

::: check chk:etop-omega
1. In sets, list the pairs in $\leq_\Omega$ and the four values of $\Rightarrow$.
2. Use the table of @ex:etop-graph-implication to compute $s \vee \neg s$, where the join of two sieves is their union. Is it $1$?
3. Show that in each topos $\neg \top = \bot$, without part 1 of @prop:etop-internal-heyting.
:::
