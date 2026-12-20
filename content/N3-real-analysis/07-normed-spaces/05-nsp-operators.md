---
title: Bounded linear maps
---

The maps that respect the structure of a vector space are the linear maps. A map $T \colon V \to W$ between vector spaces is a [linear map]{.idx} when $T(x + y) = Tx + Ty$ and $T(cx) = c \, Tx$ for all $x, y \in V$ and $c \in \mathbb{R}$. Then $T0 = 0$. On $\mathbb{R}^n$ the linear maps are the matrices. On spaces of functions they include integrals, derivatives and the evaluation at a point. For a linear map between normed spaces, continuity takes a simple form.

::: definition def:nsp-bounded-operator (Bounded linear map)
Let $V$ and $W$ be normed spaces. A linear map $T \colon V \to W$ is a **bounded linear map** when there is a constant $M$ with
$$ \lVert Tx \rVert \le M \lVert x \rVert \quad \text{for all } x \in V . $$
:::

::: lean def:nsp-bounded-operator
:::

The word refers to the unit ball. A bounded linear map sends the unit ball into the ball of radius $M$, but it is not a bounded function on $V$ unless $T = 0$, since $\lVert T(cx) \rVert = |c| \, \lVert Tx \rVert$.

::: definition def:nsp-operator-norm (Operator norm)
Let $V$ and $W$ be normed spaces. The bounded linear maps $V \to W$ form the **space of bounded linear maps** $L(V, W)$, and $L(V) = L(V, V)$. The **operator norm** of $T \in L(V, W)$ is
$$ \lVert T \rVert = \sup \{ \lVert Tx \rVert : x \in V, \ \lVert x \rVert \le 1 \} . $$
:::

::: lean def:nsp-operator-norm
:::

For $x \ne 0$ the vector $x/\lVert x \rVert$ has the norm $1$, so $\lVert Tx \rVert \le \lVert T \rVert \, \lVert x \rVert$. Each constant $M$ of @def:nsp-bounded-operator is at least $\lVert T \rVert$. So $\lVert T \rVert$ is the least such constant.

::: theorem thm:nsp-bounded-continuous (Bounded is continuous)
Let $V$ and $W$ be normed spaces.

1. For a linear map $T \colon V \to W$ these are equivalent: $T$ is continuous at $0$; $T$ is continuous; $T$ is a Lipschitz map; $T$ is bounded.
2. The space $L(V, W)$ is a vector space, the operator norm is a norm on it, and $\lVert ST \rVert \le \lVert S \rVert \, \lVert T \rVert$ for $T \in L(U, V)$ and $S \in L(V, W)$.
3. If $W$ is a Banach space, then so is $L(V, W)$.
:::

::: proof
For part 1, a bounded $T$ satisfies $\lVert Tx - Ty \rVert = \lVert T(x - y) \rVert \le M \lVert x - y \rVert$, so it is a Lipschitz map. A Lipschitz map is continuous, and a continuous map is continuous at $0$. Let $T$ be continuous at $0$. There is a $\delta > 0$ with $\lVert Tz \rVert < 1$ for $\lVert z \rVert < \delta$. For $x \ne 0$ the vector $z = \delta x/(2 \lVert x \rVert)$ has the norm $\delta/2$, so
$$ \lVert Tx \rVert = \frac{2 \lVert x \rVert}{\delta} \lVert Tz \rVert \le \frac{2}{\delta} \lVert x \rVert , $$
and $T$ is bounded with $M = 2/\delta$.

For part 2, sums and multiples of linear maps are linear, and $\lVert (S + T)x \rVert \le \lVert Sx \rVert + \lVert Tx \rVert$ and $\lVert (cT)x \rVert = |c| \, \lVert Tx \rVert$. Take the sup over $\lVert x \rVert \le 1$. This gives $\lVert S + T \rVert \le \lVert S \rVert + \lVert T \rVert$ and $\lVert cT \rVert = |c| \, \lVert T \rVert$. If $\lVert T \rVert = 0$, then $Tx = 0$ for all $x$. Finally $\lVert STx \rVert \le \lVert S \rVert \, \lVert Tx \rVert \le \lVert S \rVert \, \lVert T \rVert \, \lVert x \rVert$.

For part 3, let $(T_n)$ be a Cauchy sequence in $L(V, W)$. For each $x$, $\lVert T_n x - T_m x \rVert \le \lVert T_n - T_m \rVert \, \lVert x \rVert$, so $(T_n x)$ is a Cauchy sequence of $W$ with a limit $Tx$. The map $T$ is linear, since $T_n(x + y) = T_n x + T_n y$ and $T_n(cx) = c T_n x$, and the operations are continuous by @prop:nsp-operations. Let $\varepsilon > 0$, and take $N$ with $\lVert T_n - T_m \rVert < \varepsilon$ for $m, n \ge N$. For $\lVert x \rVert \le 1$ and $m, n \ge N$, this gives $\lVert T_n x - T_m x \rVert < \varepsilon$. Let $m \to \infty$: then $\lVert T_n x - Tx \rVert \le \varepsilon$. So $T_n - T$ is bounded, $T = T_n - (T_n - T)$ is bounded, and $\lVert T_n - T \rVert \le \varepsilon$ for $n \ge N$.
:::

::: lean thm:nsp-bounded-continuous
:::

The proof of part 3 is the proof of @prop:nsp-uniformly-cauchy: convergence in $L(V, W)$ is uniform convergence on the unit ball of $V$.

::: example ex:nsp-operators (Bounded linear maps)
1. A matrix $A = (a_{ij})$ with $m$ rows and $n$ columns gives a linear map $\mathbb{R}^n \to \mathbb{R}^m$. With the norm $\lVert \cdot \rVert_\infty$ on both sides, $|(Ax)_i| \le \sum_j |a_{ij}| \, \lVert x \rVert_\infty$. So $\lVert A \rVert$ is at most the largest row sum $\max_i \sum_j |a_{ij}|$. For a row $i$ with the largest sum, the vector with $x_j = \pm 1$ of the sign of $a_{ij}$ gives equality, so $\lVert A \rVert$ is the largest row sum.
2. Let $K$ be a compact metric space and $a \in K$. The evaluation $f \mapsto f(a)$ is a linear map $C(K) \to \mathbb{R}$ with $|f(a)| \le \lVert f \rVert_\infty$, and the constant $1$ gives equality. So its norm is $1$.
3. The integral $f \mapsto \int_a^b f$ is a linear map $C[a, b] \to \mathbb{R}$ of norm $b - a$, by @prop:nsp-integral-limit and the constant function $1$.
4. The left shift $(x_1, x_2, x_3, \dots) \mapsto (x_2, x_3, \dots)$ is a linear map of norm $1$ on $\ell^1$, $\ell^2$ and $\ell^\infty$. The right shift $(x_1, x_2, \dots) \mapsto (0, x_1, x_2, \dots)$ keeps the norm of each sequence.
:::

## Integral operators

Let $k$ be a continuous function on the square $[a, b]^2$. For $f \in C[a, b]$ put
$$ (Tf)(x) = \int_a^b k(x, y) f(y) \, dy . $$
The square is compact by @thm:cpt-heine-borel, so $k$ is uniformly continuous by @thm:mcont-heine-cantor. Let $\varepsilon > 0$, and take $\delta$ with $|k(x, y) - k(x', y)| < \varepsilon$ for $|x - x'| < \delta$. Then $|Tf(x) - Tf(x')| \le (b - a) \varepsilon \lVert f \rVert_\infty$, so $Tf$ is continuous. The map $T \colon C[a, b] \to C[a, b]$ is linear, and
$$ |Tf(x)| \le \int_a^b |k(x, y)| \, |f(y)| \, dy \le \Big( \int_a^b |k(x, y)| \, dy \Big) \lVert f \rVert_\infty . $$
So $T$ is a bounded linear map with $\lVert T \rVert \le \max_x \int_a^b |k(x, y)| \, dy$. @exr:nsp-integral-operator-norm shows that this bound is the norm. For $k(x, y) = xy$ on $[0, 1]^2$ the bound is $\max_x x/2 = \tfrac12$, and $f = 1$ gives $Tf(x) = x/2$ with the norm $\tfrac12$.

## The derivative is not bounded

The derivative $D f = f'$ is a linear map from $C^1[0, \pi]$ to $C[0, \pi]$. Its boundedness depends on the norm of $C^1[0, \pi]$. With the sup norm, the functions $f_n(x) = \sin(nx)$ have $\lVert f_n \rVert_\infty = 1$ and $\lVert D f_n \rVert_\infty = n$, as in @fig:nsp-unbounded-derivative. No constant $M$ gives $\lVert f' \rVert_\infty \le M \lVert f \rVert_\infty$ for all $f$, so $D$ is not bounded, and by @thm:nsp-bounded-continuous it is not continuous. Indeed $\sin(nx)/n \to 0$, while the derivatives $\cos(nx)$ do not tend to $0$.

::: figure fig:nsp-unbounded-derivative {fig=n3-nsp-unbounded-derivative width=0.75}
The functions $\sin 2x$ and $\sin 6x$ on $[0, \pi]$ have the sup norm $1$. Their derivatives have the sup norm $2$ and $6$, the slopes of the short tangents at $0$. A fast wave of small height is close to $0$ in the sup norm, and its derivative is not.
:::

With the norm $\lVert f \rVert_{C^1} = \lVert f \rVert_\infty + \lVert f' \rVert_\infty$ the same map satisfies $\lVert Df \rVert_\infty \le \lVert f \rVert_{C^1}$, so it is bounded, with the norm $1$. The choice of the norm on the domain decides the question. @sec:nsp-finite-dim shows that the question does not arise in finite dimension: there each linear map is bounded.

## Series of operators

Let $V$ be a Banach space. The space $L(V) = L(V, V)$ is a Banach space by @thm:nsp-bounded-continuous, and it has a product, the composition $ST$. By part 2 of the theorem, $\lVert T^k \rVert \le \lVert T \rVert^k$. So @thm:nsp-absolute-series gives sums of series of operators. For each $T \in L(V)$,
$$ \sum_{k = 0}^\infty \Big\lVert \frac{T^k}{k!} \Big\rVert \le \sum_{k = 0}^\infty \frac{\lVert T \rVert^k}{k!} = e^{\lVert T \rVert} , $$
so the series $\sum_k T^k/k!$ converges in $L(V)$. Its sum is the exponential $e^T$ of $T$. For a square matrix $A$, the map $t \mapsto e^{tA} x_0$ solves the linear differential equation $x' = Ax$ with $x(0) = x_0$, and N4 develops this.

In the same way, the geometric series $\sum_k T^k$ converges in $L(V)$ when $\lVert T \rVert < 1$. Chapter 8 shows that its sum is the inverse of $I - T$, where $I$ is the identity map, and uses it to solve integral equations of the form
$$ f(x) - \lambda \int_a^b k(x, y) f(y) \, dy = g(x) . $$

::: check chk:nsp-operators
1. Find the norm of the matrix with the rows $(1, -2)$ and $(3, 1)$, as a map of $\mathbb{R}^2$ with $\lVert \cdot \rVert_\infty$.
2. Is the map $f \mapsto f'(0)$ bounded on $C^1[0, 1]$ with the sup norm? With $\lVert \cdot \rVert_{C^1}$?
3. Let $T$ be the integral operator with $k(x, y) = xy$ on $[0, 1]^2$. Find $T^k 1$ for $k \ge 1$. Show that $\sum_k T^k$ converges in $L(C[0, 1])$.
:::
