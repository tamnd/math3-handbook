---
title: Uses of the duality
---

## Boolean algebras

::: proposition prop:prd-boolean (Boolean lattices) {lean="none: Mathlib has BooleanAlgebra and Order.PFilter.IsPrime at commit fc4f59e577f and no form of this result; the tie waits for Math3/A14/Ch04Priestley.lean"}
A bounded distributive lattice $L$ is a Boolean algebra exactly when the order of $X(L)$ is equality. Then $X(L)$ is the Stone space $S(L)$, and $\operatorname{ClopUp} X(L) = \operatorname{Clop} S(L)$.
:::

::: proof
Let $L$ be a Boolean algebra, and let $F \subseteq G$ be prime filters. Suppose that $a \in G \setminus F$. Since $a \vee a' = 1 \in F$ and $F$ is prime, $a' \in F \subseteq G$. Then $0 = a \wedge a' \in G$, which is false. So $F = G$.

Conversely, let the order be equality. Then each subset of $X(L)$ is an up-set, and $\operatorname{ClopUp} X(L) = \operatorname{Clop} X(L)$. The complement of a clopen set is clopen, so this lattice is a Boolean algebra. By @thm:prd-recover (1), $L$ is isomorphic to it.

In a Boolean algebra the prime filters are the ultrafilters (@prop:stn-prime-ultrafilter). The complement of $\widehat{a}$ is $\widehat{a'}$, so the subbasis of $X(L)$ consists of the basic sets of $S(L)$. So the two spaces are equal.
:::

So Priestley duality contains Stone duality. A Boolean space with equality as its order is a Priestley space: for $x \ne y$, some clopen set lies in $X \setminus \{y\}$ and contains $x$. Each map keeps the order of equality. A bounded homomorphism $h$ of Boolean algebras keeps complements, since $h(a) \wedge h(a') = 0$ and $h(a) \vee h(a') = 1$, and complements in a distributive lattice are unique. So @thm:prd-recover and @thm:prd-maps become @thm:stn-stone-space, @thm:stn-recover and @thm:stn-maps.

## Free lattices

Let $S$ be a set. A *free bounded distributive lattice* on $S$ is a bounded distributive lattice $F$ with a map $g \colon S \to F$ with the following property. For each bounded distributive lattice $D$ and each map $d \colon S \to D$, there is exactly one bounded homomorphism $h \colon F \to D$ with $h \circ g = d$. Unlike @def:mdi-free-distributive, this definition keeps the bounds.

::: proposition prop:prd-free (Free bounded distributive lattices) {lean="none: Mathlib at commit fc4f59e577f has no free distributive lattice; the tie waits for Math3/A14/Ch04Priestley.lean"}
Let $S$ be a set, and let $e(s)$ be the clopen up-set of @eq:prd-cube-e. Then $\operatorname{ClopUp} 2^S$ with the map $e$ is a free bounded distributive lattice on $S$. Its dual space is $2^S$ with the order of @ex:prd-cube.
:::

::: proof
Let $D$ be a bounded distributive lattice and $d \colon S \to D$ a map. Define $f \colon X(D) \to 2^S$ by $f(G)(s) = 1$ exactly when $d(s) \in G$. Then $f^{-1}(e(s)) = \widehat{d(s)}$, and the complements correspond. So $f$ is continuous by @prop:tmap-subbasis-test, and it keeps the order. Let $\varepsilon$ be the map of @thm:prd-recover (2) for $X = 2^S$. By @thm:prd-maps (2) the continuous map $\varepsilon \circ f$, which keeps the order, is $h^*$ for exactly one bounded homomorphism $h \colon \operatorname{ClopUp} 2^S \to D$.

By @thm:prd-maps (1) and $\varepsilon(U) = \widehat{U}$, for each $U \in \operatorname{ClopUp} 2^S$,
$$ \widehat{h(U)} = (h^*)^{-1}(\widehat{U}) = f^{-1}(\varepsilon^{-1}(\widehat{U})) = f^{-1}(U) . $$
For $U = e(s)$ this gives $\widehat{h(e(s))} = \widehat{d(s)}$, so $h(e(s)) = d(s)$ by @thm:prd-recover (1).

Let $k$ be a bounded homomorphism with $k(e(s)) = d(s)$ for all $s$. Let $G \in X(D)$, and write $k^*(G) = \varepsilon(x)$. Then $x(s) = 1$ exactly when $e(s) \in \varepsilon(x) = k^{-1}(G)$, that is, when $d(s) \in G$. So $x = f(G)$ and $k^* = \varepsilon \circ f = h^*$. By @thm:prd-maps (2), $k = h$. The dual space is $2^S$ by @thm:prd-recover (2).
:::

@exr:prd-generators shows that each element of $\operatorname{ClopUp} 2^S$ is a finite join of finite meets of the generators $e(s)$.

::: example ex:prd-free-two (Two generators)
Let $S = \{s, t\}$, and write a point $x$ of $2^S$ as the pair $x(s) x(t)$. The order of $2^S$ has $00$ at the bottom, $11$ at the top, and $10$ and $01$ in between. Its up-sets are $\varnothing$, $\{11\}$, $\{10, 11\}$, $\{01, 11\}$, $\{10, 01, 11\}$ and $2^S$. Here $e(s) = \{10, 11\}$ and $e(t) = \{01, 11\}$. So the free bounded distributive lattice on two generators has six elements:
$$ 0 < s \wedge t < s , t < s \vee t < 1 . $$
It is $\operatorname{FD}(2)$ of @sec:mdi-free-distributive with a new $0$ and a new $1$.
:::

The test of the package builds the free lattices on two and three generators as lattices of monotone maps. It finds $6$ and $20$ elements, and it checks that their dual spaces are the cubes $2^2$ and $2^3$. @fig:prd-free shows $2^3$.

::: figure fig:prd-free {fig=a14-prd-free width=0.6}
The cube $2^3$, the dual space of the free bounded distributive lattice on three generators $r$, $s$, $t$. A point is written as the triple of its values at $r$, $s$, $t$. The marked up-set is $e(r) \cap e(s)$, which stands for $r \wedge s$.
:::

## Filters

::: proposition prop:prd-filters (Filters and closed up-sets) {lean="none: Mathlib has Order.PFilter at commit fc4f59e577f and no form of this result; the tie waits for Math3/A14/Ch04Priestley.lean"}
Let $L$ be a bounded distributive lattice. The map $F \mapsto \bigcap_{a \in F} \widehat{a}$ is a bijection of the set of the filters of $L$ onto the set of the closed up-sets of $X(L)$. It reverses inclusion. Its inverse sends $Z$ to $\{a \in L : Z \subseteq \widehat{a}\}$.
:::

::: proof
Call the two maps $\Phi$ and $\Psi$. Both reverse inclusion. Each $\Phi(F)$ is an intersection of clopen up-sets, so it is a closed up-set. If $a \le b$, then $\widehat{a} \subseteq \widehat{b}$. With @thm:prd-dual-space (2) this shows that $\Psi(Z)$ is a filter.

Let $Z$ be a closed up-set. By @thm:prd-recover (1) the sets $\widehat{a}$ are all the clopen up-sets. So $\Phi(\Psi(Z))$ is the intersection of the clopen up-sets that contain $Z$, which is $Z$ by @cor:prd-clopen-basis.

Let $F$ be a filter. If $a \in F$, then each prime filter that contains $F$ contains $a$, so $F \subseteq \Psi(\Phi(F))$. Let $b \notin F$. The filter $F$ and the ideal $\mathord{\downarrow} b$ are disjoint, since $F$ is an up-set. By @thm:mdi-prime-ideal and @lem:mdi-prime-complement some prime filter $G$ contains $F$ and not $b$. Then $G \in \Phi(F)$ and $G \notin \widehat{b}$, so $b \notin \Psi(\Phi(F))$.
:::

A prime filter $F$ goes to the closed up-set $\mathord{\uparrow} F$ of the point $F$. The filter $L$ goes to $\varnothing$. @exr:prd-ideals matches the ideals with the open up-sets. In @ex:prd-omega-dual the ideal of the numbers goes to the open up-set $N$, which is not closed.

::: check chk:prd-uses

1. Find the closed up-sets of $X(\mathbf{3})$ and the filters of $\mathbf{3}$ that they give.
2. How many elements has the free bounded distributive lattice on one generator?
:::
