---
title: Solutions
---

## Check yourself

::: answer chk:prd-opening

1. The join-irreducible elements are $a$, $d$ and $1$. So the prime filters are $\mathord{\uparrow} 1 \subseteq \mathord{\uparrow} d \subseteq \mathord{\uparrow} a$, a chain of three points. Its up-sets are $\varnothing$, $\{\mathord{\uparrow} a\}$, $\{\mathord{\uparrow} d, \mathord{\uparrow} a\}$ and the whole chain. They form a chain with four elements, a copy of the lattice.
2. The up-sets are $\varnothing$, $\{y\}$ and $X$, and $\{x\}$ is not one. A complement of $\{y\}$ would be disjoint from $\{y\}$ with union $X$, so it would be $\{x\}$. So $\{y\}$ has no complement.
:::

::: answer chk:prd-ordered-spaces

1. They are $\varnothing$ and the sets $[n, \omega]$ with $n \ge 0$. A nonempty up-set that contains a number is $[m, \omega]$ for the least such number $m$. The only other nonempty up-set is $\{\omega\}$, which is not open.
2. No, it contains $2$ and not $3$. The set $\{\omega\}$ is not open, since each open set that contains $\omega$ contains numbers.
:::

::: answer chk:prd-dual-space

1. The only bounded homomorphism $\mathbf{2} \to \mathbf{2}$ is the identity. So $X(\mathbf{2})$ has one point, the identity map, which is the prime filter $\{1\}$.
2. Its only filter is $L$ itself, which is not proper. So $X(L) = \varnothing$, and $\operatorname{ClopUp} \varnothing = \{\varnothing\}$ has one element, as @thm:prd-recover (1) predicts.
:::

::: answer chk:prd-recover

1. The clopen up-sets are $\varnothing$, $\{y\}$ and $X$. So $\varepsilon(x) = \{X\}$ and $\varepsilon(y) = \{\{y\}, X\}$. Here $\varepsilon(x) \subseteq \varepsilon(y)$, as $x < y$.
2. For a number $n$ the set $\widehat{n}$ is finite, while $N$ is infinite. The set $\widehat{\omega}$ contains $\mathord{\uparrow} \omega$, and $N$ does not.
:::

::: answer chk:prd-maps

1. Here $X(\mathbf{3}) = \{\mathord{\uparrow} a, \mathord{\uparrow} 1\}$, and $h^{-1}(\{a, 1\}) = h^{-1}(\{1\}) = \{1\}$. So $h^*$ sends both points to the one point of $X(\mathbf{2})$. It is onto, as @thm:prd-maps (4) predicts for the injective $h$.
2. The join-irreducible divisors are the prime powers $2$, $4$ and $3$, with $2 < 4$. So $X(L) = \{\mathord{\uparrow} 2, \mathord{\uparrow} 4, \mathord{\uparrow} 3\}$ with the discrete topology. Its only strict relation is $\mathord{\uparrow} 4 \subsetneq \mathord{\uparrow} 2$.
:::

::: answer chk:prd-uses

1. The space has the points $x = \mathord{\uparrow} 1 < y = \mathord{\uparrow} a$, and its closed up-sets are $\varnothing$, $\{y\}$ and $X$. They give the filters $\mathbf{3}$, $\{a, 1\}$ and $\{1\}$, which are all the filters of $\mathbf{3}$.
2. The space $2^1$ has two points $0 < 1$ and three up-sets. So the lattice is $0 < s < 1$, with three elements.
:::

::: answer chk:prd-heyting

1. The point $0$ has $\mathord{\downarrow} 0 \cap \{0, 1\} = \{0\}$. The points $1$ and $2$ give $\{0, 1\} \not\subseteq \{0\}$. So the answer is $\{0\}$.
2. It is the interior of $(-\infty, 0]$, that is, $(-\infty, 0)$.
:::

::: answer chk:prd-spectral

1. All five, since each subset of a finite space is compact.
2. No. Let $Y$ be spectral and Hausdorff, and let $x \ne y$ in $Y$. By @thm:tcpt-compact-closed each compact open set is closed. A compact open set in the open set $Y \setminus \{y\}$ contains $x$. It is clopen, nonempty and not $Y$, so $Y$ is not connected.
:::

::: answer chk:prd-next

1. Compactness. The class also asks only for a preorder, not a partial order.
2. @thm:prd-recover (2): each Priestley space $X$ is homeomorphic and order isomorphic to $X(\operatorname{ClopUp} X)$.
:::

## Exercises

::: solution exr:prd-chain
Let $L$ be $c_1 < c_2 < \dots < c_n$. Each proper filter of a chain is prime, as in @ex:prd-omega-dual, and each filter of a finite lattice is some $\mathord{\uparrow} c_k$. It is proper exactly when $k \ge 2$, so there are $n - 1$ prime filters. Since $\mathord{\uparrow} c_k \subseteq \mathord{\uparrow} c_l$ exactly when $l \le k$, they form a chain.
:::

::: solution exr:prd-square
By @sec:prd-opening the prime filters are $\mathord{\uparrow} b$ and $\mathord{\uparrow} c$, and neither contains the other. The space is discrete by @prop:prd-finite, and each of its four subsets is a clopen up-set. The map of @thm:prd-recover (1) sends $0 \mapsto \varnothing$, $b \mapsto \{\mathord{\uparrow} b\}$, $c \mapsto \{\mathord{\uparrow} c\}$ and $1 \mapsto X$. It is a bijection that keeps the order both ways, so it is an isomorphism.
:::

::: solution exr:prd-two-by-three
The elements of $\mathbf{2} \times \mathbf{3}$ are the pairs $(i, c)$. Only $(0, 0)$ lies below $(1, 0)$, and the same holds for $(0, a)$. The elements below $(0, 1)$ are $(0, 0)$ and $(0, a)$, with join $(0, a)$. So these three elements are join-irreducible. The others are not, since $(0, 0)$ is the least element, $(1, a) = (1, 0) \vee (0, a)$ and $(1, 1) = (1, 0) \vee (0, 1)$.

By @prop:prd-finite, $X(\mathbf{2} \times \mathbf{3})$ is the discrete space of the points $u = \mathord{\uparrow} (1, 0)$, $x = \mathord{\uparrow} (0, 1)$ and $y = \mathord{\uparrow} (0, a)$. Its only strict relation is $x < y$. Its up-sets are $\varnothing$, $\{y\}$, $\{x, y\}$, $\{u\}$, $\{u, y\}$ and the whole space. All of them are clopen, and there are six, one for each element of $\mathbf{2} \times \mathbf{3}$.
:::

::: solution exr:prd-closed-order
Let $x \not\le y$. Some clopen up-set $U$ contains $x$ and not $y$. Then $U \times (X \setminus U)$ is an open set of $X \times X$ that contains $(x, y)$. If $(x', y')$ lies in it, then $x' \in U$ and $y' \notin U$, so $x' \not\le y'$, since $U$ is an up-set. So the complement of the order is open.
:::

::: solution exr:prd-ideals
Let $\Theta(I) = \bigcup_{a \in I} \widehat{a}$ and $\Lambda(O) = \{a : \widehat{a} \subseteq O\}$. Each $\Theta(I)$ is an open up-set, and $\Theta$ keeps inclusion. By @thm:prd-dual-space (2), $\Lambda(O)$ contains $0$, is a down-set, and is closed under joins, so it is an ideal.

By @cor:prd-clopen-basis an open up-set $O$ is the union of the clopen up-sets in it. By @thm:prd-recover (1) these are the sets $\widehat{a}$ with $a \in \Lambda(O)$, so $\Theta(\Lambda(O)) = O$.

Let $I$ be an ideal. If $a \in I$, then $\widehat{a} \subseteq \Theta(I)$, so $I \subseteq \Lambda(\Theta(I))$. Let $\widehat{b} \subseteq \Theta(I)$. The set $\widehat{b}$ is closed, so it is compact, and finitely many sets $\widehat{a_1}, \dots, \widehat{a_n}$ with $a_i \in I$ cover it. Put $a = a_1 \vee \dots \vee a_n$, with $a = 0$ when $n = 0$. Then $a \in I$ and $\widehat{b} \subseteq \widehat{a}$. By @thm:prd-recover (1), $b \le a$, so $b \in I$. Thus $\Lambda(\Theta(I)) = I$, and $\Theta$ is a bijection.
:::

::: solution exr:prd-onto
Let $b \in M$, and put $A = h^*(\widehat{b})$ and $B = h^*(X(M) \setminus \widehat{b})$. The sets $\widehat{b}$ and $X(M) \setminus \widehat{b}$ are closed in a compact space, so they are compact (@thm:tcpt-closed-subset). Their images $A$ and $B$ are compact by @thm:tcpt-image. They are closed in the Hausdorff space $X(L)$ by @thm:tcpt-compact-closed.

Let $h^*(G) \in A$ and $h^*(G') \in B$, with $b \in G$ and $b \notin G'$. If $h^*(G) \subseteq h^*(G')$, then $G \subseteq G'$, since $h^*$ is an order embedding. This gives $b \in G'$, which is false. So $h^*(G) \not\subseteq h^*(G')$.

By @thm:prd-recover (1) the clopen up-sets of $X(L)$ are the sets $\widehat{a}$. So @lem:prd-separate gives an $a \in L$ with $A \subseteq \widehat{a}$ and $\widehat{a} \cap B = \varnothing$. By @thm:prd-maps (1), $G \in \widehat{h(a)}$ exactly when $h^*(G) \in \widehat{a}$. This holds for $G \in \widehat{b}$ and fails for $G \notin \widehat{b}$. So $\widehat{h(a)} = \widehat{b}$, and $h(a) = b$ by @thm:prd-recover (1).
:::

::: solution exr:prd-finite-subsets
The union and the intersection of two finite sets are finite. A union with $\mathbb{N}$ is $\mathbb{N}$, and an intersection with $\mathbb{N}$ is the other set. So $L$ is a sublattice of $\mathcal{P}(\mathbb{N})$ with bounds $\varnothing$ and $\mathbb{N}$, and it is distributive.

For $n \in \mathbb{N}$ let $F_n$ be the set of the $a \in L$ with $n \in a$. It is a proper filter, and it is prime. Let $F_\infty = \{\mathbb{N}\}$. It is a proper filter. It is prime, since the union of two finite sets is not $\mathbb{N}$.

These are all the prime filters. Let $F$ be a prime filter that contains a finite set $a$. Then $a \ne \varnothing$, and $a$ is the join of its points. So $\{n\} \in F$ for some $n$, and $F_n \subseteq F$. If $b \in F$ and $n \notin b$, then $\{n\} \cap b = \varnothing$ lies in $F$, which is false. So $F = F_n$. A prime filter with no finite set is $F_\infty$.

The order has $F_\infty$ below all $F_n$, and $\{n\} \in F_n \setminus F_m$ for $m \ne n$. So no other relations hold. For finite $a$ the set $\widehat{a} = \{F_n : n \in a\}$ is finite, and $\widehat{\mathbb{N}} = X(L)$. So each $F_n$ is isolated. The open sets that contain $F_\infty$ contain all but finitely many $F_n$. Thus $X(L)$ is the space $\mathbb{N}^*$ with $F_\infty$ as the point at infinity. The clopen up-sets are the finite sets of points $F_n$ and $X(L)$, a copy of $L$.
:::

::: solution exr:prd-compute
The function `DistributiveLattices` of the package lists the distributive lattices with $n$ elements up to isomorphism. The test `TestEightElements` runs it for $n = 8$. It finds $15$ lattices. For each one, `JoinSpace` builds $J(L)$ with the reversed order, and `UpSetLattice` forms the lattice of its up-sets. Then `Isomorphic` checks that the result is $L$. The table counts the lattices by the number of elements of $J(L)$.

| $\lvert J(L) \rvert$ | 3 | 4 | 5 | 6 | 7 |
| --- | --- | --- | --- | --- | --- |
| lattices | 1 | 2 | 6 | 5 | 1 |

For $\lvert J(L) \rvert = 3$ the poset $J(L)$ is an antichain, and $L = 2^3$. For $7$ it is a chain, and $L$ is a chain. The two posets with four elements are a chain of three with a separate point, and the poset $a < c$, $b < c$, $b < d$. The number of elements of $J(L)$ is the length of the longest chain in $L$. A chain in $L$ has at most $8$ elements, so the length is at most $7$. Since $L$ has at most $2^{\lvert J(L) \rvert}$ elements, $\lvert J(L) \rvert \ge 3$.
:::

::: solution exr:prd-open-heyting
The open sets form a bounded lattice under $\cup$ and $\cap$, with bounds $\varnothing$ and $X$. Let $W$ be the interior of $(X \setminus U) \cup V$. It is open, and $U \cap W \subseteq U \cap ((X \setminus U) \cup V) \subseteq V$. If $O$ is open and $U \cap O \subseteq V$, then $O \subseteq (X \setminus U) \cup V$. Since $O$ is open, $O \subseteq W$. So $W$ is the largest such open set.
:::

::: solution exr:prd-heyting-distributive
First, $c \le a \to b$ exactly when $a \wedge c \le b$. One direction is the definition. For the other, $a \wedge c \le a \wedge (a \to b) \le b$.

Let $d = (a \wedge b) \vee (a \wedge c)$. Since $a \wedge b \le d$, we get $b \le a \to d$, and in the same way $c \le a \to d$. So $b \vee c \le a \to d$, which gives $a \wedge (b \vee c) \le d$. The reverse inequality holds in each lattice. So the first distributive law holds.
:::

::: solution exr:prd-spec-z
(1) The ideals of $\mathbb{Z}$ are the sets $n\mathbb{Z}$ with $n \ge 0$, and the prime ones are $(0)$ and the $(p)$ with $p$ prime. Now $V((0))$ is the whole space and $V((1)) = \varnothing$. For $n \ge 2$, $V((n))$ is the finite set of the $(p)$ with $p \mid n$. Each finite set of ideals $(p_1), \dots, (p_k)$ is $V((p_1 \cdots p_k))$. So the closed sets are the whole space and the finite sets of ideals $(p)$. Their complements are $\varnothing$ and the sets that contain $(0)$ and miss finitely many $(p)$.

(2) Let $U$ be a nonempty open set and $\mathcal{W}$ an open cover of $U$. Some $W \in \mathcal{W}$ contains $(0)$, and it misses finitely many points of $U$. Finitely many more members of $\mathcal{W}$ cover these points. So each open set is compact. Hence the space is compact, and its compact open sets form a basis closed under intersections.

A finite set with two points $(p) \ne (q)$ or more is the union of $\{(p)\}$ and the rest, both closed and proper. So it is not irreducible. The set $\{(p)\}$ is closed, so it is the closure of $(p)$, and of no other point. The whole space is irreducible, since two finite sets do not cover it. It is the closure of $(0)$, since it is the only closed set that contains $(0)$, and it is not the closure of any $(p)$. So the space is sober, and it is spectral.

(3) Give the space the topology of @thm:prd-spectral (2), generated by the compact open sets and their complements. Here each open set is compact by (2), so the open sets and the closed sets generate this topology. So each finite set of ideals $(p)$ becomes open, and each $(p)$ is isolated. The only closed set that contains $(0)$ is the whole space. So the neighbourhoods of $(0)$ are the open sets that contain it. The space is the one-point compactification of the discrete set of the $(p)$, with $(0)$ at infinity. The closure of $(0)$ is everything, and the closure of $(p)$ is $\{(p)\}$. So $(p) < (0)$ for each prime $p$, and no other strict relations hold. This is the space of @exr:prd-finite-subsets with the order reversed.
:::

::: solution exr:prd-generators
Let $U$ be a clopen up-set and $x \in U$. Let $y \notin U$. Then $x \not\le y$, since $U$ is an up-set. So there is an $s$ with $x(s) = 1$ and $y \notin e(s)$. The open sets $2^S \setminus e(s)$ with $x(s) = 1$ cover the compact set $2^S \setminus U$. So finitely many of them cover it, for $s$ in a finite set $T_x$. Then $x \in e(T_x) \subseteq U$, with $T_x = \varnothing$ when $U = 2^S$.

The open sets $e(T_x)$ with $x \in U$ cover the compact set $U$. So $U$ is the union of finitely many of them, and the empty union when $U = \varnothing$. In $\operatorname{ClopUp} 2^S$ the set $e(T)$ is the meet of the generators $e(s)$ with $s \in T$. A finite union is a finite join. With @prop:prd-free this proves the last claim.
:::

::: solution exr:prd-products
Let $L \cong L_1 \times L_2$, with $0 \ne 1$ in both factors. An isomorphism gives a homeomorphism and order isomorphism of the dual spaces by @thm:prd-maps, so we may take $L = L_1 \times L_2$. Put $d_1 = (1, 0)$ and $d_2 = (0, 1)$. Then $d_1 \wedge d_2 = 0$ and $d_1 \vee d_2 = 1$. So $\widehat{d_1}$ and $\widehat{d_2}$ are disjoint clopen up-sets with union $X(L)$. They are nonempty, since $d_i \ne 0$ and $a \mapsto \widehat{a}$ is injective. Let $F \in \widehat{d_1}$ and $G \in \widehat{d_2}$. If $F \subseteq G$, then $G \in \widehat{d_1}$, which is false. In the same way $G \subseteq F$ is false.

Conversely, let $X(L) = K_1 \cup K_2$ as stated. If $F \in K_1$ and $F \subseteq G$, then $G \notin K_2$, so $G \in K_1$. So $K_1$ is an up-set, and so is $K_2$. Each $K_i$ is closed, so it is compact. With the induced order it is a Priestley space, since $U \cap K_i$ is a clopen up-set of $K_i$ for each $U \in \operatorname{ClopUp} X(L)$. The map $U \mapsto (U \cap K_1, U \cap K_2)$ is a bounded homomorphism of $\operatorname{ClopUp} X(L)$ into $\operatorname{ClopUp} K_1 \times \operatorname{ClopUp} K_2$. It is injective, since $U$ is the union of the two parts.

It is onto. Let $U_i$ be a clopen up-set of $K_i$ for $i = 1, 2$. Since $K_i$ is clopen, $U_1 \cup U_2$ is clopen in $X(L)$. It is an up-set, since each $K_i$ is an up-set. By @thm:prd-recover (1), $L$ is isomorphic to the product. Each factor has the two elements $\varnothing \ne K_i$.
:::

::: solution exr:prd-local-ring
The set $R$ contains $(0, 0)$ and $(1, 1)$, and it is closed under sums and negatives. It is closed under products, since $aa' - bb' = a(a' - b') + (a - b)b'$. So $R$ is a ring. By @ex:prd-two-point-spectrum the units of $S$ are the elements outside $pS$, and $0$ and $pS$ are the only prime ideals of $S$.

(1) Let $(a, b) \in R$. Since $a - b \in pS$, $a \in pS$ exactly when $b \in pS$. If $a \notin pS$, then $a$ and $b$ are units of $S$, and $a^{-1} - b^{-1} = (b - a) a^{-1} b^{-1} \in pS$. So $(a^{-1}, b^{-1})$ lies in $R$, and $(a, b)$ is a unit of $R$. If $a \in pS$, then $a$ is no unit of $S$, so $(a, b)$ is no unit of $R$. Thus the non-units form $M = \{(a, b) \in R : a \in pS\}$, an ideal since $pS$ is one. A proper ideal contains no unit, so it lies in $M$. So $M$ is the only maximal ideal.

(2) The ideal $M$ is prime. Indeed, $(a, b)(a', b') \in M$ gives $aa' \in pS$, so $a \in pS$ or $a' \in pS$. Let $\pi_1(a, b) = a$ and $\pi_2(a, b) = b$. These ring homomorphisms $R \to S$ are onto, since $(a, a) \in R$. Their kernels are
$$ P_1 = \{(0, b) : b \in pS\} , \quad P_2 = \{(a, 0) : a \in pS\} . $$
The kernel of a homomorphism onto the domain $S$ is prime, so $P_1$ and $P_2$ are prime. Both lie in $M$. The three ideals are distinct, since $(0, p) \in P_1 \setminus P_2$, $(p, 0) \in P_2 \setminus P_1$ and $(p, p) \in M \setminus (P_1 \cup P_2)$.

Let $Q$ be a prime ideal. The elements $(p, 0)$ and $(0, p)$ lie in $R$, and their product $0$ lies in $Q$. So $Q$ contains one of them, say $(0, p)$; the other case is symmetric. Let $(0, b) \in P_1$, and write $b = pb'$ with $b' \in S$. Then $(0, b) = (0, p)(b', b') \in Q$, so $P_1 \subseteq Q$.

Put $J = \pi_1(Q)$, an ideal of $S$, since $\pi_1$ is onto. If $\pi_1(r) = \pi_1(q)$ with $q \in Q$, then $r - q \in P_1 \subseteq Q$, so $r \in Q$. Thus $Q = \pi_1^{-1}(J)$. The ideal $J$ is prime. It misses $1$, since $(1, 1) \notin Q$. If $cc' \in J$, then $(c, c)(c', c') \in Q$, so $c \in J$ or $c' \in J$. So $J = 0$ and $Q = P_1$, or $J = pS$ and $Q = M$. Hence $P_1$, $P_2$ and $M$ are the only prime ideals.

(3) The closed sets are the sets $V(I)$. Each $V(I)$ is an up-set for inclusion, since a prime ideal that contains a member of $V(I)$ contains $I$. The order has $P_1 \subseteq M$ and $P_2 \subseteq M$ and no other strict relations. Its up-sets are $\varnothing$, $\{M\}$, $\{P_1, M\}$, $\{P_2, M\}$ and the whole set. They are $V(R)$, $V(M)$, $V(P_1)$, $V(P_2)$ and $V(0)$, so they are the closed sets.

The open sets are their complements $\varnothing$, $\{P_1, P_2\}$, $\{P_2\}$, $\{P_1\}$ and the whole set. The bijection $M \mapsto x$, $P_1 \mapsto y$, $P_2 \mapsto z$ maps them onto the five up-sets of @fig:prd-spectral. So it is a homeomorphism. It maps the closure $\{P_1, M\}$ of $P_1$ onto the closure $\{x, y\}$ of $y$.
:::

::: solution exr:prd-lean
The set `Set.Ici x` of the elements above $x$ is an up-set by `IsUpperSet.Ici`. Each set is clopen in a discrete space by `isClopen_discrete`. It contains $x$, and it misses $y$ by the hypothesis. The same term with `Set.Ici _` gives an instance `PriestleySpace α`. Then `exists_isClopen_upper_of_not_le` gives the result, since it needs only `[Preorder α]` and `[PriestleySpace α]`. Mathlib proves the lemma directly from the class, with no topology argument. We checked the solution with Lean 4.36.0 and Mathlib at commit fc4f59e577f.

```lean
import Mathlib.Topology.Order.Priestley
import Mathlib.Topology.Clopen
import Mathlib.Order.Interval.Set.Basic

example {α : Type*} [PartialOrder α] [TopologicalSpace α] [DiscreteTopology α] {x y : α}
    (h : ¬x ≤ y) : ∃ U : Set α, IsClopen U ∧ IsUpperSet U ∧ x ∈ U ∧ y ∉ U :=
  ⟨Set.Ici x, isClopen_discrete _, IsUpperSet.Ici x, Set.self_mem_Ici, h⟩
```
:::
