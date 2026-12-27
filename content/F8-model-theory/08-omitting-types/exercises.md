---
title: Exercises
---

::: exercise exr:omty-two-names {level=1}
Let $T$ be the theory of $(\mathbb{Q}, <, 0, 1)$, with constants for $0$ and $1$. Find all types in $S_1(T)$, and give a formula that isolates each of them.
:::

::: exercise exr:omty-naturals-order {level=1}
Let $T = \operatorname{Th}(\mathbb{N}, <)$. Find formulas $\delta_n(x)$ such that $n$ is the only solution of $\delta_n$ in $\mathbb{N}$. Show that $\mathbb{N}$ is a prime model of $T$, and that $S_1(T)$ is infinite.
:::

::: exercise exr:omty-three-points {level=1}
Let $T$ be the theory of an infinite set in the empty language. List the types in $S_3(T)$, with a formula that isolates each of them.
:::

::: exercise exr:omty-bell {level=1}
Let $B_n = \lvert S_n(T) \rvert$ for the theory $T$ of @exr:omty-three-points, and let $B_0 = 1$. Show that $B_{n+1} = \sum_{k=0}^{n} \binom{n}{k} B_k$. Hint: look at the class of the place $n + 1$. Compute $B_1, \dots, B_5$.
:::

::: exercise exr:omty-finite-acl {level=2}
Let $T$ be a complete $\aleph_0$-categorical theory in a countable language, $\mathfrak{M} \models T$ and $A \subseteq M$ finite. Show that $\operatorname{acl}(A)$ (@def:mstr-closure) is finite. Use this to show again that $\operatorname{Th}(\mathbb{Z}, S)$ is not $\aleph_0$-categorical.
:::

::: exercise exr:omty-colors {level=2}
Let $r \geq 1$. Let $T_r$ say that $<$ is a dense order without endpoints and that the unary relations $U_1, \dots, U_r$ split the universe into $r$ disjoint sets. It also says that each $U_j$ is dense: between two points there is a point of $U_j$.

1. Let $\mathfrak{A}, \mathfrak{B}$ be countable models. Show that each map from a finite subset of $A$ to $B$ that keeps the order and the colors extends to an isomorphism.
2. Show that $T_r$ has a countable model. Conclude that $T_r$ is complete and $\aleph_0$-categorical.
3. Show that $\lvert S_n(T_r) \rvert = \sum_{k=1}^{n} S(n, k) \, k! \, r^k$. Compute $\lvert S_1(T_2) \rvert$ and $\lvert S_2(T_2) \rvert$.
:::

::: exercise exr:omty-groups {level=2}
Let $G$ be an infinite group whose theory is $\aleph_0$-categorical.

1. Show that each element of $G$ has finite order, and that these orders are bounded. Hint: the type of $a$ fixes the order of $a$.
2. Conclude that no infinite field has an $\aleph_0$-categorical theory.
:::

::: exercise exr:omty-integer-names {level=2}
Let $T$ be the theory of dense orders without endpoints with constants $c_i$ for $i \in \mathbb{Z}$, and the sentences $c_i < c_{i+1}$. Show that $T$ is complete and that $I(T, \aleph_0) = 9$.
:::

::: exercise exr:omty-few-models {level=2}
Let $T$ be a complete theory in a countable language with $I(T, \aleph_0) \leq \aleph_0$.

1. Show that $T$ is small, without Section 8.8.
2. Let $T = \operatorname{Th}(\mathbb{Z}, S)$. Show that each countable model is a union of $k$ disjoint copies of $\mathbb{Z}$, with $1 \leq k \leq \aleph_0$. Conclude that $T$ is small.
3. Find the prime model and the countable saturated model of this $T$. (By @exr:omty-scott, $I(T, \aleph_0) = \aleph_0$.)
:::

::: exercise exr:omty-class-sizes {level=2}
Let $T$ say that $E$ is an equivalence relation with exactly one class of size $n$ for each $n \geq 1$.

1. Let $\mathfrak{M}_k$ be the countable model with $k$ infinite classes, $0 \leq k \leq \aleph_0$. Show that each countable model is isomorphic to exactly one $\mathfrak{M}_k$.
2. Show that Duplicator wins the game of $m$ rounds (@def:dfn-ef-game) on $\mathfrak{M}_j$ and $\mathfrak{M}_k$. Hint: treat all classes of size at least $m$ alike. Conclude that $T$ is complete and $I(T, \aleph_0) = \aleph_0$.
3. Show that $\mathfrak{M}_0$ is the prime model and $\mathfrak{M}_{\aleph_0}$ is the countable saturated model.
:::

::: exercise exr:omty-real-field {level=2}
Let $T = \operatorname{RCF}$ (complete by Chapter 6) and $p_\infty(x) = \{\bar{n} < x : n \in \mathbb{N}\}$, with $\bar{n} = 1 + \dots + 1$.

1. Show that $\mathbb{R}$ omits $p_\infty$, so $p_\infty$ is not isolated.
2. Show that a real closed field realizes $p_\infty$ if and only if it realizes $\{0 < x\} \cup \{\bar{n} \cdot x < 1 : n \geq 1\}$.
3. Show that each $\aleph_0$-saturated real closed field realizes $p_\infty$.
:::

::: exercise exr:omty-singletons {level=2}
Let $\mathcal{L}$ have unary relations $P_n$ for $n \in \mathbb{N}$ and constants $c_\alpha$ for $\alpha < \omega_1$. Let $T$ say that the $c_\alpha$ are pairwise different and that each $P_n$ has at most one element. Let $\Sigma(x) = \{\neg P_n(x) : n \in \mathbb{N}\}$.

1. Show that each model of $T$ realizes $\Sigma$, and that $\Sigma$ is not isolated over $T$.
2. Let $T_0 \subseteq T$ be the sentences that mention no constant. Find a model of $T_0$ that omits $\Sigma$. Why can no such model be expanded to a model of $T$?
:::

::: exercise exr:omty-binary-space {level=2}
Let $T$ be the theory of infinite vector spaces over $\mathbb{F}_2$, as in Section 8.6.

1. Let $b$ list the distinct entries of an $n$-tuple $a$. Show that the pattern and the space $W_b$ fix $\operatorname{tp}(a)$, and that $W_b$ contains no $e_i - e_j$ with $i \neq j$.
2. Let $P(k)$ be the number of subspaces of $\mathbb{F}_2^k$ that contain no $e_i - e_j$. Find $P(1)$, $P(2)$ and $P(3)$ by hand. Check that $\sum_k S(n, k) \, P(k)$ gives $2, 5, 16$ for $n = 1, 2, 3$, and check $16$ by counting all subspaces of $\mathbb{F}_2^3$.
:::

::: exercise exr:omty-between {level=3}
On $\mathbb{Q}$ let $B(x, y, z)$ mean $x < y < z$ or $z < y < x$, and let $T = \operatorname{Th}(\mathbb{Q}, B)$.

1. Show that the automorphisms of $(\mathbb{Q}, B)$ are the increasing and the decreasing bijections of $\mathbb{Q}$.
2. Show that $T$ is $\aleph_0$-categorical.
3. Let $F_n = \lvert S_n(\mathrm{DLO}) \rvert$, so $F_n = 1, 3, 13, 75$ for $n = 1, \dots, 4$. Show that $\lvert S_n(T) \rvert = (F_n + 1)/2$, which gives $1, 2, 7, 38$.
:::

::: exercise exr:omty-scott {level=3}
Let $T$ say that the binary relation $R$ is the graph of a bijection $S$ with no cycles, that is, $S^m(x) \neq x$ for $m \geq 1$. Each model is a union of disjoint copies of $(\mathbb{Z}, R)$. Let $\delta(u, v) = m$ if $v = S^m(u)$, and $\delta(u, v) = \infty$ if there is no such $m$, with $\lvert \infty \rvert = \infty$. Tuples $a$ in $\mathfrak{A}$ and $b$ in $\mathfrak{B}$ of the same length are *$k$-close* if for all $i, j$ the values $\delta(a_i, a_j)$ and $\delta(b_i, b_j)$ are equal or both have absolute value at least $2^{k+1}$.

1. Show that $a_i \mapsto b_i$ is a partial isomorphism if $a$ and $b$ are $0$-close.
2. Let $a$ and $b$ be $(k+1)$-close, and let $c \in A$. Find $c' \in B$ such that $ac$ and $bc'$ are $k$-close. Hint: is $c$ near some $a_i$?
3. Conclude that $T$ is complete.
4. Let $\mathfrak{A}$ have two copies and $\mathfrak{B}$ one. Let $a$ be two points in different copies, and $b$ two points with $\delta(b_1, b_2) = d$ finite. Show that Spoiler wins from $(a, b)$ with $m$ rounds left when $2^m \geq \lvert d \rvert$.
:::

::: exercise exr:omty-prime-divisors {level=3}
Let $T = \operatorname{Th}(\mathfrak{N})$. For a set $X$ of primes let
$$ \Sigma_X(x) = \{\bar{p} \mid x : p \in X\} \cup \{\neg (\bar{p} \mid x) : p \notin X, \ p \text{ prime}\} , $$
where $\bar{p} \mid x$ is the formula $\exists y \, (\bar{p} \cdot y = x)$.

1. Show that each $\Sigma_X$ is a partial type of $T$.
2. Show directly, without @cor:omty-not-small, that $T$ has $2^{\aleph_0}$ countable models up to isomorphism.
3. Why have all of them except $\mathfrak{N}$ the same order type?
4. For which $X$ is $\Sigma_X$ realized in $\mathfrak{N}$? Which $\Sigma_X$ are isolated?
:::

::: exercise exr:omty-exactly-n {level=4 source=vaught1961}
Let $n \geq 3$ and $r = n - 2$. Let $T$ be the theory $T_r$ of @exr:omty-colors with constants $c_i$ for $i \in \mathbb{N}$, and the sentences $c_i < c_{i+1}$ and $U_1(c_i)$. Show that $T$ is complete and that $I(T, \aleph_0) = n$. For $n = 3$ this is @prop:omty-ehrenfeucht.
:::

::: exercise exr:omty-triangle-free {level=2 compute=true}
Use the package `types`. Let $T$ be the theory of the countable graph of Chapter 9 without triangles that contains each finite graph without triangles. Assume, as Chapter 9 proves, that $T$ eliminates quantifiers and that each finite graph without triangles occurs. So the pieces are these graphs on $\{1, \dots, k\}$.

1. Count these graphs by hand for $k \leq 4$: you should find $1, 2, 7, 41$.
2. Compute $\lvert S_n(T) \rvert$ for $n \leq 6$ with `CountTypes` and `TriangleFree`. Is $T$ $\aleph_0$-categorical?
:::

## Talk about it

- Your friend says: "A type that each model realizes must have a formula that implies it." When is this true? Look at @ex:omty-uncountable.
- *Teach it.* Explain with Ehrenfeucht's three models why the prime model is the smallest and the saturated model the largest.
- Compare the proof of the omitting types theorem with the proof of the completeness theorem in F2. What is new?
