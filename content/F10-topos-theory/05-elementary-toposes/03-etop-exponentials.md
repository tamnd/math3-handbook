---
title: Functions from subsets
---

In sets, a function $A \to B$ is a relation in which each element of $A$ has exactly one partner. So the set $B^A$ is a part of the power set $P(A \times B)$. This section makes the same construction in a topos, with power objects and finite limits only. Then it proves that a topos is cartesian closed. No exponential is used before it is built.

## Singletons and graphs

::: definition def:etop-singleton (Singleton map) {lean="none: this chapter has no Lean ties"}
Let $B$ be an object of a topos. The **singleton map** $\{\}_B \colon B \to PB$ is the name of the diagonal $\Delta_B = (1_B, 1_B) \colon B \rightarrowtail B \times B$. So $(\{\}_B \times 1_B)^{-1}(\in_B) = \Delta_B$.
:::

In sets, $\{\}_B(b) = \{ c : (b, c) \in \Delta_B \} = \{ b \}$. Let $f \colon A \to B$ be a map. Its *graph* is the mono $\Gamma_f = (1_A, f) \colon A \rightarrowtail A \times B$. It is a mono since its first coordinate is $1_A$.

::: lemma lem:etop-singleton (Graphs and singletons) {lean="none: this chapter has no Lean ties"}
Let $f \colon A \to B$ be a map in a topos.

1. The subobject $(f \times 1_B)^{-1}(\Delta_B)$ of $A \times B$ is the graph $\Gamma_f$. So the name of $\Gamma_f$ is $\{\}_B f$.
2. If $\Gamma_f = \Gamma_g$ as subobjects, then $f = g$. So $\{\}_B$ is a mono.
3. Let $r \colon R \rightarrowtail A \times B$ be a subobject such that $\pi_1 r \colon R \to A$ is an isomorphism. Then $R = \Gamma_f$ for exactly one $f$.
:::

::: proof
1. A map $(t, b) \colon Z \to A \times B$ factors through the pullback of $\Delta_B$ along $f \times 1_B$ exactly when $(f t, b)$ factors through $\Delta_B$, that is, when $f t = b$. It factors through $\Gamma_f$ exactly when $(t, b) = (u, f u)$ for some $u$, and then $u = t$, so again when $f t = b$. Two subobjects through which the same maps factor are equal. By naturality of names (@def:etop-topos), the name of $(f \times 1_B)^{-1}(\Delta_B)$ is the name $\{\}_B$ of $\Delta_B$ composed with $f$.

2. Let $\Gamma_f = \Gamma_g u$ for an isomorphism $u \colon A \to A$. The first coordinate gives $1_A = u$, and the second gives $f = g u = g$. Now let $\{\}_B f = \{\}_B g$ for $f, g \colon A \to B$. By part 1, $\Gamma_f$ and $\Gamma_g$ have the same name, so they are equal subobjects, and $f = g$.

3. Let $i$ be the inverse of $\pi_1 r$, and put $f = \pi_2 r i$. Then $r i = (\pi_1 r i, \pi_2 r i) = (1_A, f) = \Gamma_f$. As $i$ is an isomorphism, $r$ and $\Gamma_f$ are the same subobject. Part 2 gives the uniqueness.
:::

So a map is a relation whose first projection is an isomorphism. To say this inside the topos, we first need exponentials of power objects.

## Exponentials of power objects

Let $A$ and $X$ be objects. The mono $\in_{A \times X} \, \rightarrowtail P(A \times X) \times (A \times X)$, read through the isomorphism $P(A \times X) \times (A \times X) \cong (P(A \times X) \times A) \times X$, is a subobject of $(P(A \times X) \times A) \times X$. Let
$$ e \colon P(A \times X) \times A \to PX $$
be its name. In sets, $e(S, a) = \{ x : (a, x) \in S \}$.

::: lemma lem:etop-power-exponential (Power objects have exponentials) {lean="none: this chapter has no Lean ties"}
In a topos, $P(A \times X)$ with the map $e$ is an exponential $(PX)^A$ in the sense of @def:mcc-cartesian-closed. For $X = 1$ this gives an exponential $\Omega^A = PA$, up to the isomorphism $A \times 1 \cong A$.
:::

::: proof
Let $g \colon Y \times A \to PX$ be a map. It names a subobject $R_g$ of $(Y \times A) \times X$. Read $R_g$ as a subobject of $Y \times (A \times X)$, and let $\hat g \colon Y \to P(A \times X)$ be its name. We prove that $\hat g$ is the only map $h$ with $e (h \times 1_A) = g$.

For any $h \colon Y \to P(A \times X)$, the map $e (h \times 1_A)$ names the inverse image of the subobject named by $e$ along $(h \times 1_A) \times 1_X$. This is the inverse image of $\in_{A \times X}$ along $h \times 1_{A \times X}$, read through the same isomorphism. It is the subobject named by $h$, read in $(Y \times A) \times X$. So $e(h \times 1_A)$ and $g$ name the same subobject if and only if $h$ and $\hat g$ name the same subobject. Names are unique, so $e(h \times 1_A) = g$ if and only if $h = \hat g$.
:::

So in a topos $PX \cong \Omega^X$ for each $X$. Chapter 1 proved this for presheaves (@prop:pshf-power) by the other road, from the exponential to the power object.

## The exponential $B^A$

Let $A$ and $B$ be objects of a topos, and let $e \colon P(A \times B) \times A \to PB$ be the map of the lemma, for $X = B$. Let
$$ S = e^{-1}(\{\}_B) \rightarrowtail P(A \times B) \times A $$
be the inverse image of the mono $\{\}_B \colon B \rightarrowtail PB$. In sets, $(R, a) \in S$ when $a$ has exactly one partner in $R$. Let $\sigma = \chi_S$, and let $\hat\sigma \colon P(A \times B) \to \Omega^A$ be its transpose, by @lem:etop-power-exponential. Let $\tau \colon 1 \to \Omega^A$ be the transpose of $\top \, !_{1 \times A}$. In sets, $\hat\sigma(R)$ is the set of the $a$ with exactly one partner, and $\tau$ is all of $A$. Define $B^A$ as the pullback
$$ i \colon B^A \rightarrowtail P(A \times B) \quad \text{of } \tau \text{ along } \hat\sigma . $$
The map $i$ is a mono, since $\tau$ is a mono with domain $1$.

::: theorem thm:etop-ccc (A topos is cartesian closed) {lean="none: Mathlib has no elementary toposes, and this chapter has no Lean ties"}
Let $\mathcal{E}$ be a category with finite limits. These two conditions are equivalent.

1. $\mathcal{E}$ is a topos.
2. $\mathcal{E}$ has a subobject classifier and is cartesian closed.

In a topos, $B^A$ above, with the map $\operatorname{ev} \colon B^A \times A \to B$ defined by $\{\}_B \operatorname{ev} = e (i \times 1_A)$, is an exponential.
:::

::: proof
*Plan.* The direction 2 to 1 is @lem:etop-ccc-power. For 1 to 2, the classifier is @prop:etop-p1. We show first that $\operatorname{ev}$ exists, and then that it has the property of an exponential.

*A test for $B^A$.* Let $u \colon Y \to P(A \times B)$. Then $u$ factors through $i$ exactly when $\hat\sigma u = \tau \, !_Y$. Both sides are maps into the exponential $\Omega^A$, so this holds exactly when their transposes are equal, that is, when $\sigma (u \times 1_A) = \top \, !_{Y \times A}$. By naturality of classifying maps, this says that $(u \times 1_A)^{-1}(S)$ is all of $Y \times A$. Now $(u \times 1_A)^{-1}(S) = \bigl(e (u \times 1_A)\bigr)^{-1}(\{\}_B)$. This subobject is all of $Y \times A$ exactly when $e (u \times 1_A)$ factors through $\{\}_B$. So:

$u$ factors through $i$ if and only if $e (u \times 1_A) = \{\}_B g$ for some $g \colon Y \times A \to B$.

The map $g$ is unique, since $\{\}_B$ is a mono by @lem:etop-singleton.

*The map $\operatorname{ev}$.* Take $u = i$, which factors through $i$. The test gives exactly one map $\operatorname{ev} \colon B^A \times A \to B$ with $\{\}_B \operatorname{ev} = e (i \times 1_A)$.

*Existence of transposes.* Let $g \colon Y \times A \to B$. By @lem:etop-power-exponential there is a $u \colon Y \to P(A \times B)$ with $e (u \times 1_A) = \{\}_B g$. By the test, $u = i v$ for a map $v \colon Y \to B^A$. Then
$$ \{\}_B \operatorname{ev} (v \times 1_A) = e (i v \times 1_A) = e (u \times 1_A) = \{\}_B g , $$
and $\operatorname{ev}(v \times 1_A) = g$, since $\{\}_B$ is a mono.

*Uniqueness.* Let $v' \colon Y \to B^A$ satisfy $\operatorname{ev}(v' \times 1_A) = g$. The same computation gives $e (i v' \times 1_A) = \{\}_B g = e(u \times 1_A)$. By the uniqueness in @lem:etop-power-exponential, $i v' = u = i v$. As $i$ is a mono, $v' = v$. So $B^A$ with $\operatorname{ev}$ is an exponential, and $\mathcal{E}$ is cartesian closed.
:::

Many books define a topos by condition 2 of the theorem. The form with power objects has fewer axioms, and @sec:etop-colimits uses it.

::: example ex:etop-two-to-three (Functions from three points to two points)
Let $A = \{1, 2, 3\}$ and $B = \{1, 2\}$ in $\mathsf{FinSet}$. The set $P(A \times B)$ has $2^6 = 64$ elements. A relation $R$ lies in $B^A$ when each column $a$ of the grid $A \times B$ holds exactly one point of $R$. There are $2$ choices in each of the $3$ columns, so $B^A$ has $2^3 = 8$ elements, as it must. @fig:etop-graph-of-function shows one of them. The function below counts both numbers and returns $64$ and $8$.

```go file=examples/F10/finitetopos/sets.go region=functional
// FunctionalRelations counts the relations R ⊆ A × B, for |A| = a and
// |B| = b, and among them the relations in which each element of A has
// exactly one partner. These are the graphs of the functions A -> B.
func FunctionalRelations(a, b int) (all, functional int) {
    for R := 0; R < 1<<(a*b); R++ {
        all++
        ok := true
        for x := 0; x < a; x++ {
            partners := 0
            for y := 0; y < b; y++ {
                partners += R >> (x*b + y) & 1
            }
            if partners != 1 {
                ok = false
            }
        }
        if ok {
            functional++
        }
    }
    return all, functional
}
```
:::

::: figure fig:etop-graph-of-function {fig=f10-etop-graph-of-function width=0.8}
The graph of the function $f \colon \{1, 2, 3\} \to \{1, 2\}$ with $f(1) = 2$, $f(2) = 1$, $f(3) = 2$, as a subset of the grid $A \times B$. Each column holds exactly one mark, so $\hat\sigma$ sends this relation to all of $A$. The program checks that the marks form the graph of a function, and it counts $64$ relations of which $8$ are graphs.
:::

::: check chk:etop-exponentials
1. Show that the singleton map $\{\}_1 \colon 1 \to P1 = \Omega$ is the map $\top$.
2. In sets, let $A = \{1, 2\}$ and $B = \{1, 2, 3\}$. How many elements has $P(A \times B)$, and how many of them lie in $B^A$?
3. In the proof of @thm:etop-ccc, where is it used that $\{\}_B$ is a mono?
:::
