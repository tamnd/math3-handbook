---
title: Dual pairs and separation
---

A normed space $X$ and its dual $X^*$ act on each other. Each $f \in X^*$ is a function on $X$, and by @def:wtop-weak-star each $x \in X$ is a function on $X^*$. A dual pair keeps only this action, and forgets the norms.

## Dual pairs

On $\mathbb{R}^2$ the pairing $\langle x, y \rangle = x_1 y_1 + x_2 y_2$ gives all the linear functionals $x \mapsto \langle x, y \rangle$, and the smallest topology that makes them continuous is the usual topology.

::: definition def:csep-dual-pair (Dual pair) {lean="none: no Lean tie is planned"}
A **dual pair** $(X, Y)$ is a pair of real vector spaces with a bilinear map $\langle \cdot , \cdot \rangle : X \times Y \to \mathbb{R}$ with two properties.

1. For each $x \ne 0$ in $X$ there is a $y \in Y$ with $\langle x, y \rangle \ne 0$.
2. For each $y \ne 0$ in $Y$ there is an $x \in X$ with $\langle x, y \rangle \ne 0$.

The weak topology $\sigma(X, Y)$ is the topology on $X$ of the family of seminorms $x \mapsto \lvert \langle x, y \rangle \rvert$ with $y \in Y$. The topology $\sigma(Y, X)$ on $Y$ is defined in the same way.
:::

By property 1 the family of seminorms separates points, so $X$ with $\sigma(X, Y)$ is a locally convex space (@def:lcvx-locally-convex). The sets
$$ U(y_1, \dots, y_n; \varepsilon) = \{ x \in X : \lvert \langle x, y_i \rangle \rvert < \varepsilon \text{ for } i \le n \} $$ {#eq:csep-basic-nbhd}
with $y_1, \dots, y_n \in Y$ and $\varepsilon > 0$ form a base of the neighbourhoods of $0$. A net $(x_\alpha)$ converges to $x$ in $\sigma(X, Y)$ exactly when $\langle x_\alpha, y \rangle \to \langle x, y \rangle$ for each $y \in Y$. The topology $\sigma(X, Y)$ is the smallest topology on $X$ for which each map $x \mapsto \langle x, y \rangle$ is continuous.

There are two main examples.

1. For a normed space $X$, the pair $(X, X^*)$ with $\langle x, f \rangle = f(x)$ is a dual pair. Property 1 holds by @thm:hahn-norming. Here $\sigma(X, X^*)$ is the weak topology of @def:wtop-weak, and $\sigma(X^*, X)$ is the weak-star topology of @def:wtop-weak-star.
2. For a locally convex space $X$, the pair $(X, X^*)$ is a dual pair. Property 1 holds by @thm:lcvx-hahn-banach.

## The functionals of a weak topology

::: lemma lem:csep-kernels (Kernels and linear combinations) {lean="none: no Lean tie is planned"}
Let $f, f_1, \dots, f_n$ be linear functionals on a real vector space $X$, and let $f(x) = 0$ for each $x$ with $f_1(x) = \dots = f_n(x) = 0$. Then there are $c_1, \dots, c_n \in \mathbb{R}$ with $f = c_1 f_1 + \dots + c_n f_n$.
:::

::: proof
Let $T : X \to \mathbb{R}^n$ be the linear map $T x = (f_1(x), \dots, f_n(x))$. If $T x = T x'$, then $f_i(x - x') = 0$ for each $i$, so $f(x - x') = 0$. Hence $g(T x) = f(x)$ defines a linear functional $g$ on the subspace $T(X)$ of $\mathbb{R}^n$. Extend $g$ to a linear functional on $\mathbb{R}^n$, with a basis of $T(X)$ completed to a basis of $\mathbb{R}^n$. Then $g(t) = c_1 t_1 + \dots + c_n t_n$ for some numbers $c_i$, and $f(x) = g(T x) = \sum_i c_i f_i(x)$.
:::

::: theorem thm:csep-dual-pair (The dual of a weak topology) {lean="none: no Lean tie is planned"}
Let $(X, Y)$ be a dual pair, and let $f : X \to \mathbb{R}$ be linear. Then $f$ is continuous for $\sigma(X, Y)$ exactly when there is a $y \in Y$ with $f(x) = \langle x, y \rangle$ for each $x \in X$. This $y$ is unique.
:::

::: proof
Each map $x \mapsto \langle x, y \rangle$ is continuous for $\sigma(X, Y)$ by definition. Conversely let $f$ be continuous at $0$. Then there is a neighbourhood $U = U(y_1, \dots, y_n; \varepsilon)$ of @eq:csep-basic-nbhd with $\lvert f \rvert < 1$ on $U$. Let $\langle x, y_i \rangle = 0$ for each $i$. Then $t x \in U$ for each $t \in \mathbb{R}$, so $\lvert t f(x) \rvert < 1$ for each $t$, and $f(x) = 0$. @lem:csep-kernels with $f_i = \langle \cdot , y_i \rangle$ gives numbers $c_i$ with $f = \sum_i c_i \langle \cdot , y_i \rangle = \langle \cdot , y \rangle$ for $y = \sum_i c_i y_i$. If $\langle \cdot , y \rangle = \langle \cdot , y' \rangle$, then $\langle x, y - y' \rangle = 0$ for each $x$, and $y = y'$ by property 2.
:::

So the dual of $X$ with $\sigma(X, Y)$ is $Y$. For a normed space $X$, the weak topology has the dual $X^*$, and the weak-star topology has the dual $X$.

## Separation in a locally convex space

The separation theorems of N7, Chapter 4, extend to locally convex spaces. There the sets $\{ x : p_i(x) < \varepsilon \text{ for } i \le k \}$ with $p_i$ in the family of seminorms form a base of open, convex and symmetric neighbourhoods of $0$.

::: theorem thm:csep-separation (Separation in a locally convex space) {lean="none: Mathlib has the parts as geometric_hahn_banach_open and geometric_hahn_banach_closed_compact, and the tie is left to a later pass"}
Let $A$ and $B$ be nonempty disjoint convex subsets of a locally convex space $X$.

1. If $A$ is open, then there are an $f \in X^*$ and an $\alpha \in \mathbb{R}$ with $f(a) < \alpha \le f(b)$ for all $a \in A$ and $b \in B$.
2. If $A$ is compact and $B$ is closed, then there is an $f \in X^*$ with $\sup_A f < \inf_B f$.
:::

::: proof
Part 1. Fix $a_0 \in A$ and $b_0 \in B$, put $z_0 = b_0 - a_0$, and let $C = A - B + z_0$. The set $C$ is convex, it contains $0$, and it is open as a union of the open sets $A - b + z_0$. Also $z_0 \notin C$, since $A \cap B = \emptyset$.

The set $C$ is absorbing: for $x \in X$ the map $t \mapsto t x$ is continuous, so $t x \in C$ for small $t > 0$. Let $p$ be its Minkowski functional, which is sublinear by @prop:hahn-gauge. We claim that $C = \{ x : p(x) < 1 \}$. If $p(x) < 1$, then $x \in C$ by @prop:hahn-gauge. If $x \in C$, then $(1 + \delta) x \in C$ for some $\delta > 0$, since $C$ is open, and so $p(x) \le 1/(1 + \delta) < 1$.

Define $g(s z_0) = s$ on the line $\mathbb{R} z_0$. For $s > 0$ we have $p(s z_0) = s \, p(z_0) \ge s$, since $z_0 \notin C$. For $s \le 0$ we have $g(s z_0) \le 0 \le p(s z_0)$. So $g \le p$ on the line, and @thm:hahn-dominated gives a linear $f$ on $X$ with $f \le p$ and $f(z_0) = 1$. On the neighbourhood $V = C \cap (-C)$ of $0$ we have $f < 1$ and $-f < 1$. So $\lvert f(x) - f(x') \rvert < \varepsilon$ when $x - x' \in \varepsilon V$, and $f$ is continuous.

For $a \in A$ and $b \in B$ the point $a - b + z_0$ lies in $C$, so $f(a) - f(b) + 1 < 1$. Hence $\sup_A f \le \alpha = \inf_B f$. Finally $f(A)$ is open in $\mathbb{R}$: if $a \in A$, then $a + t z_0 \in A$ for small $\lvert t \rvert$, and $f(a + t z_0) = f(a) + t$. So the supremum of $f$ on $A$ is not attained, and $f(a) < \alpha$ for each $a \in A$.

Part 2. For $a \in A$ we have $a \notin B$, and $X \setminus B$ is open. By the continuity of $(u, v, w) \mapsto a + u + v + w$ there is a convex symmetric open neighbourhood $V_a$ of $0$ with $a + V_a + V_a + V_a \subseteq X \setminus B$. The sets $a + V_a$ cover the compact set $A$, so finitely many of them cover it, say for $a_1, \dots, a_m$. Let $V = V_{a_1} \cap \dots \cap V_{a_m}$.

Each $a \in A$ lies in some $a_i + V_{a_i}$, so $a + V + V \subseteq a_i + V_{a_i} + V_{a_i} + V_{a_i}$, which misses $B$. Since $V = -V$, the open convex set $A + V$ misses $B + V$, and in particular misses $B$. Part 1 gives $f \in X^*$ and $\alpha$ with $f(a + v) < \alpha \le f(b)$ for all $a \in A$, $v \in V$, $b \in B$. As $f \ne 0$ and $V$ is absorbing and symmetric, some $v_0 \in V$ has $f(v_0) > 0$. Then $f(a) < \alpha - f(v_0)$ for each $a \in A$, so $\sup_A f \le \alpha - f(v_0) < \inf_B f$.
:::

For $X$ with $\sigma(X, Y)$, the functional $f$ is $\langle \cdot , y \rangle$ for some $y \in Y$, by @thm:csep-dual-pair.

## Closed convex sets and the dual

::: corollary cor:csep-mazur (Closed convex sets depend only on the dual) {lean="none: the statement on two topologies with the same dual is left to a later pass"}
Let $\tau_1$ and $\tau_2$ be two locally convex topologies on a vector space $X$ with the same continuous linear functionals. Then a convex set $C \subseteq X$ is closed for $\tau_1$ exactly when it is closed for $\tau_2$. Each closed convex set is the intersection of the closed half-spaces $\{ x : f(x) \le \beta \}$ with $f \in X^*$ that contain it.
:::

::: proof
The empty set is closed for both topologies, and it is the half-space $\{ x : 0 \le -1 \}$. So let $C$ be closed for $\tau_1$ and nonempty, and let $x_0 \notin C$. Part 2 of @thm:csep-separation, with $A = \{ x_0 \}$ and $B = C$ in the topology $\tau_1$, gives a linear $f$ that is continuous for $\tau_1$ and has $f(x_0) < \inf_C f$. Then $\{ x : -f(x) \le -\inf_C f \}$ is a half-space that contains $C$ and misses $x_0$. So $C$ is the intersection of such half-spaces. The functional $f$ is also continuous for $\tau_2$, so each half-space is closed for $\tau_2$, and so is $C$. The roles of $\tau_1$ and $\tau_2$ are symmetric.
:::

For a normed space $X$ the norm topology and $\sigma(X, X^*)$ have the same dual $X^*$, by @thm:csep-dual-pair. So a convex set is closed in norm exactly when it is weakly closed, which is Mazur's theorem (@thm:wtop-mazur).

The dual matters, and not only the space. In $\ell^1$ the set $H = \{ x : \sum_n x_n = 1 \}$ is a level set of a functional in $\ell^\infty = (\ell^1)^*$, so it is weakly closed. But $\ell^1 = c_0^*$ (@sec:bop-dual), and $e_n \to 0$ in $\sigma(\ell^1, c_0)$, since $\langle e_n, y \rangle = y_n \to 0$ for each $y \in c_0$. Each $e_n$ lies in $H$, and $0 \notin H$. So $H$ is not closed for $\sigma(\ell^1, c_0)$, a topology with the dual $c_0$ by @thm:csep-dual-pair.

Convexity matters too. In $\ell^2$ the unit sphere is closed in norm, and its weak closure is the closed unit ball (@prop:wtop-sphere-dense).

::: check chk:csep-dual-pairs
1. In the dual pair $(\ell^2, c_{00})$ with $\langle x, y \rangle = \sum_n x_n y_n$, which linear functionals on $\ell^2$ are continuous for $\sigma(\ell^2, c_{00})$? Is $x \mapsto \sum_n x_n / n$ one of them?
2. Let $A$ be the closed unit ball of $\ell^2$ and $B = \{ 2 e_1 \}$. Give an $f$ with $\sup_A f < \inf_B f$.
3. Is the set $\{ x \in \ell^2 : x_n \ge 0 \text{ for each } n \}$ weakly closed?
:::
