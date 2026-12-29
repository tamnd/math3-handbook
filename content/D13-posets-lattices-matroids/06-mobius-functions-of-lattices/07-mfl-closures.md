---
title: Closures and down-sets
---

This section moves the Möbius function from a lattice to the closed elements of a closure. It then computes the Möbius function of a lattice of down-sets, and uses it to explain the values of the order polynomial at negative integers.

## Closure operators

A *closure operator* on a finite lattice $L$ is a map $x \mapsto \overline{x}$ on $L$ with $x \le \overline{x}$, with $\overline{x} \le \overline{y}$ for $x \le y$, and with $\overline{\overline{x}} = \overline{x}$. For the lattice of all subsets of a set $E$ these are the three properties of @sec:dml-closure. An element $x$ is *closed* if $\overline{x} = x$. Let $Q$ be the set of the closed elements, with the order of $L$, and let $\mu_Q$ be its Möbius function. The element $\hat{1}$ is always closed, since $\hat{1} \le \overline{\hat{1}} \le \hat{1}$.

::: proposition prop:mfl-closure (Closures and the Möbius function) {lean="none: Mathlib has `ClosureOperator` and `IncidenceAlgebra.mu`, but not this result; planned for Math3/D13/Ch06Mobius.lean, which is not written yet"}
Let $x \mapsto \overline{x}$ be a closure operator on a finite lattice $L$, with the set $Q$ of closed elements. Let $x \in L$ and $w \in Q$, and put $\mu_Q(x, w) = 0$ when $x \in Q$ and $x \not\le w$. Then

$$ \sum_{z \ge x, \; \overline{z} = w} \mu(x, z) = \begin{cases} \mu_Q(x, w) & \text{if } x \in Q, \\ 0 & \text{if } x < \overline{x}. \end{cases} $$ {#eq:mfl-closure}
:::

::: proof
Fix $x$, and let $F(w)$ be the left side of @eq:mfl-closure, for $w \in Q$. Let $v \in Q$. For $z \in L$ we have $\overline{z} \le v$ exactly when $z \le v$: if $z \le v$, then $\overline{z} \le \overline{v} = v$, and if $\overline{z} \le v$, then $z \le \overline{z} \le v$. So

$$ \sum_{w \in Q, \; w \le v} F(w) = \sum_{z \ge x, \; \overline{z} \le v} \mu(x, z) = \sum_{x \le z \le v} \mu(x, z) = \delta(x, v) . $$

These equations, one for each $v \in Q$, fix the values $F(v)$ one by one along a linear extension of $Q$. If $x \notin Q$, then $\delta(x, v) = 0$ for all $v \in Q$, and so $F = 0$. If $x \in Q$, then $F(w) = 0$ unless $w \ge x$, since $\overline{z} \ge z \ge x$. So the equations read $\sum_{x \le w \le v} F(w) = \delta(x, v)$, and $w \mapsto \mu_Q(x, w)$ satisfies them too. Hence $F(w) = \mu_Q(x, w)$.
:::

Part 1 of @thm:mfl-weisner is a case of this. Let $a > \hat{0}$, and let $\overline{x} = x \vee a$. The closed elements are those of $[a, \hat{1}]$, and $\hat{0}$ is not closed. So @eq:mfl-closure with $x = \hat{0}$ is @eq:mfl-weisner. In general the case $x = \hat{0}$ and $w = \hat{1}$ says: if $\overline{\hat{0}} \ne \hat{0}$, then the values $\mu(\hat{0}, z)$ with $\overline{z} = \hat{1}$ add up to $0$.

::: example ex:mfl-closure-three (A closure on three points)
Take the closure operator of the check in @sec:dml-closure, on the subsets of $\{1, 2, 3\}$: $\overline{\varnothing} = \varnothing$, and $\overline{X} = X \cup \{3\}$ for $X \ne \varnothing$. Here $\varnothing$ is closed. The closed sets are $\varnothing$, $3$, $13$, $23$ and $123$, and $Q$ has the Möbius values $1$, $-1$, $0$, $0$, $0$ from $\varnothing$. @fig:mfl-closure shows how @eq:mfl-closure with $x = \varnothing$ produces them. For instance, the sets with closure $123$ are $12$ and $123$, and $\mu(\varnothing, 12) + \mu(\varnothing, 123) = 1 - 1 = 0$. With $x = 1$, which is not closed, the sets $z \ge 1$ with closure $13$ are $1$ and $13$, and $\mu(1, 1) + \mu(1, 13) = 1 - 1 = 0$.
:::

::: figure fig:mfl-closure {fig=d13-mfl-closure width=0.8}
Left: the subsets of $\{1, 2, 3\}$ with the values $\mu(\varnothing, z)$. The closed sets are the large dots, and each thick line joins a set that is not closed to its closure. Right: the closed sets with the values $\mu_Q(\varnothing, w)$. Each value on the right is the sum of the values on the left with that closure.
:::

## The Möbius function of a lattice of down-sets

Let $P$ be a finite poset, and let $J(P)$ be its lattice of down-sets (@def:brk-down-sets), with $\hat{0} = \varnothing$ and $\hat{1} = P$.

::: proposition prop:mfl-down-sets (Möbius function of down-sets) {lean="none: Mathlib has `LowerSet` and `IncidenceAlgebra.mu`, but not this result; planned for Math3/D13/Ch06Mobius.lean, which is not written yet"}
Let $D \subseteq E$ be down-sets of a finite poset $P$. Then $\mu(D, E) = (-1)^{\lvert E \setminus D \rvert}$ if $E \setminus D$ is an antichain, and $\mu(D, E) = 0$ otherwise.
:::

::: proof
Let $R = E \setminus D$, with the order of $P$. We show that $F \mapsto F \setminus D$ is an isomorphism from the interval $[D, E]$ of $J(P)$ onto $J(R)$. Let $F$ be a down-set with $D \subseteq F \subseteq E$. If $p \le q$ with $q \in F \setminus D$ and $p \in R$, then $p \in F \setminus D$. So $F \setminus D$ is a down-set of $R$. Conversely let $G$ be a down-set of $R$, and let $p \le q$ with $q \in D \cup G$. If $q \in D$, then $p \in D$. If $q \in G$ and $p \notin D$, then $p \in E$, since $E$ is a down-set, so $p \in R$ and then $p \in G$. So $D \cup G$ is a down-set. The two maps are inverse to each other and preserve inclusion.

So $\mu(D, E) = \mu_{J(R)}(\varnothing, R)$. The atoms of $J(R)$ are the sets $\{p\}$ with $p$ minimal in $R$, and a join of atoms is a set of minimal elements. If $R$ is an antichain, then $J(R)$ is the lattice of all subsets of $R$, and @thm:mob-boolean gives $(-1)^{\lvert R \rvert}$. If $R$ is not an antichain, then $R$ is not a set of minimal elements of $R$, so it is not a join of atoms, and @cor:mfl-atoms gives $0$.
:::

For $D = \varnothing$ and $E = P$ this gives $\mu(\varnothing, P) = (-1)^{\lvert P \rvert}$ if $P$ is an antichain, and $0$ otherwise. By Part 3 of @prop:brk-zeta-values and @prop:brk-zeta-order, this value is $\Omega(P, -1)$. For $P = 2 + 1$ (@ex:brk-two-one) the set $P$ is not an antichain, so $\Omega(2 + 1, -1) = 0$, as @eq:lnx-omega-two-one gives. We now find all the negative values.

## Reciprocity for the order polynomial

::: definition def:mfl-strict-order-polynomial (Strict order polynomial) {lean="none: planned for Math3/D13/Ch06Mobius.lean, which is not written yet"}
Let $P$ be a finite poset, and let $m \ge 0$. Then $\Omega^{\circ}(P, m)$ is the number of maps $f : P \to [m]$ such that $x < y$ implies $f(x) < f(y)$. These maps are *strictly order-preserving*.
:::

So $\Omega(P, m)$ counts the maps with $x \le y \Rightarrow f(x) \le f(y)$, and $\Omega^{\circ}(P, m)$ counts the maps with $x < y \Rightarrow f(x) < f(y)$. A strictly order-preserving map is order-preserving.

::: theorem thm:mfl-reciprocity (Reciprocity for the order polynomial) {lean="none: Mathlib has no order polynomial; planned for Math3/D13/Ch06Mobius.lean, which is not written yet"}
Let $P$ be a finite poset with $n$ elements. For each integer $m \ge 1$,

$$ \Omega(P, -m) = (-1)^n \, \Omega^{\circ}(P, m) . $$ {#eq:mfl-reciprocity}

So $\Omega^{\circ}(P, m)$ is a polynomial in $m$.
:::

::: proof
Let $Q = J(P)$ and $\eta = \zeta - \delta$ in the incidence algebra of $Q$. We compute $\mu^m(\varnothing, P)$ in two ways.

First way. By @prop:mob-zeta-powers, $\eta^i(\varnothing, P)$ is the number $b_i$ of chains $\varnothing = D_0 \subset \dots \subset D_i = P$, and $\eta^i = 0$ for $i > n$. Since $\zeta = \delta + \eta$, we have $\mu = \sum_{j \ge 0} (-1)^j \eta^j$, because the product of this finite sum with $\delta + \eta$ is $\delta$. A product of $m$ such sums contains $\eta^i$ once for each way to write $i = j_1 + \dots + j_m$ with all $j_k \ge 0$. There are $\binom{m + i - 1}{i}$ ways, and $(-1)^i \binom{m + i - 1}{i} = \binom{-m}{i}$ as polynomials. So

$$ \mu^m(\varnothing, P) = \sum_{i \ge 0} b_i \binom{-m}{i} = Z(Q, -m) = \Omega(P, -m) , $$

by Part 2 of @prop:brk-zeta-values and by @prop:brk-zeta-order, as identities of polynomials.

Second way. By the definition of the product,

$$ \mu^m(\varnothing, P) = \sum \mu(D_0, D_1) \, \mu(D_1, D_2) \cdots \mu(D_{m-1}, D_m) , $$

over all sequences of down-sets $\varnothing = D_0 \subseteq D_1 \subseteq \dots \subseteq D_m = P$. The layers $D_k \setminus D_{k-1}$ have sizes with sum $n$. By @prop:mfl-down-sets, a term is $(-1)^n$ if each layer is an antichain, and $0$ otherwise. Such a sequence gives the map $f$ for which $f(x)$ is the least $k$ with $x \in D_k$. Since the $D_k$ are down-sets, $f$ is order-preserving. Since the layers $f^{-1}(k)$ are antichains, $x < y$ gives $f(x) \ne f(y)$, so $f(x) < f(y)$. Conversely, a strictly order-preserving $f$ gives the down-sets $D_k = \{x : f(x) \le k\}$ with antichains as layers. So $\mu^m(\varnothing, P) = (-1)^n \, \Omega^{\circ}(P, m)$.
:::

For $P = \varnothing$ both sides of @eq:mfl-reciprocity are $1$. For $m = 1$ a strictly order-preserving map to $[1]$ exists only if $P$ is an antichain, and the theorem gives @prop:mfl-down-sets with $D = \varnothing$ and $E = P$.

We check the theorem on three posets. For an antichain with $n$ elements, $\Omega(P, m) = m^n$, so $\Omega(P, -m) = (-1)^n m^n$, and every map is strictly order-preserving, so $\Omega^{\circ}(P, m) = m^n$. For a chain $x_1 < x_2$, $\Omega(P, m) = \binom{m + 1}{2}$ and $\Omega(P, -m) = \frac{(-m)(-m + 1)}{2} = \binom{m}{2}$, which counts the pairs $f(x_1) < f(x_2)$. For $2 + 1$, @eq:lnx-omega-two-one gives $\Omega(2 + 1, -m) = -\frac{m^2 (m - 1)}{2}$. A strictly order-preserving map has $f(a) < f(b)$, in $\binom{m}{2}$ ways, and any $f(c)$, so $\Omega^{\circ}(2 + 1, m) = \frac{m^2 (m - 1)}{2}$. @fig:mfl-reciprocity shows the values.

::: figure fig:mfl-reciprocity {fig=d13-mfl-reciprocity width=0.75}
The order polynomial $\Omega(2 + 1, m) = m^2 (m + 1)/2$ at $m = -3, \dots, 3$. At $m = 1, 2, 3$ it counts order-preserving maps: $1$, $6$, $18$. At $m = -1, -2, -3$ its values $0$, $-2$, $-9$ are $-\Omega^{\circ}(2 + 1, k)$ for $k = 1, 2, 3$.
:::

::: check chk:mfl-closures

1. In @ex:mfl-closure-three, check @eq:mfl-closure for the closed set $x = 3$ and each closed $w \ge 3$.
2. Let $P$ be the poset with $a < c$ and $b < c$ only. Find $\mu(\varnothing, P)$, $\mu(\{a\}, P)$ and $\mu(\varnothing, \{a, b\})$ in $J(P)$.
3. For the same $P$, count the strictly order-preserving maps to $[2]$, and compare with $\Omega(P, -2)$.
:::
