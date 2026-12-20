---
title: Consequences in normed spaces
---

In a normed space we apply @thm:hahn-dominated with a multiple of the norm as the sublinear functional. This gives extensions with the same norm, and functionals that attain the norm of a given vector.

## Extension with the same norm

::: theorem thm:hahn-norming (Extension and norming functionals)
Let $X$ be a normed space.

1. Let $M$ be a subspace of $X$, and let $f \in M^*$. Then there is an $F \in X^*$ with $F = f$ on $M$ and $\lVert F \rVert = \lVert f \rVert$.
2. Let $x_0 \in X$ with $x_0 \ne 0$. Then there is an $f \in X^*$ with $\lVert f \rVert = 1$ and $f(x_0) = \lVert x_0 \rVert$.
:::

::: proof
1. Let $p(x) = \lVert f \rVert \lVert x \rVert$. Then $p$ is sublinear, and $f(m) \le |f(m)| \le p(m)$ for $m \in M$. By @thm:hahn-dominated there is a linear $F$ on $X$ with $F = f$ on $M$ and $F \le p$. Then $-p(-x) \le F(x) \le p(x)$, so $|F(x)| \le \lVert f \rVert \lVert x \rVert$. So $F$ is bounded, with $\lVert F \rVert \le \lVert f \rVert$. Also $\lVert F \rVert \ge \lVert f \rVert$, since $F$ extends $f$.
2. Let $M = \mathbb{R} x_0$ and $g(t x_0) = t \lVert x_0 \rVert$. Then $|g(t x_0)| = \lVert t x_0 \rVert$, so $\lVert g \rVert = 1$. Part 1 extends $g$ to an $f \in X^*$ with $\lVert f \rVert = 1$, and $f(x_0) = g(x_0) = \lVert x_0 \rVert$.
:::

A functional $f$ as in part 2 is a norming functional for $x_0$. Geometrically, the hyperplane $f = \lVert x_0 \rVert$ touches the closed ball of radius $\lVert x_0 \rVert$ about $0$ at $x_0$, and the ball lies in the half-space $f \le \lVert x_0 \rVert$. @fig:hahn-supporting shows a case in $\mathbb{R}^2$.

::: figure fig:hahn-supporting {fig=n7-hahn-supporting width=0.55}
The ball of $\lVert \cdot \rVert_3$ in $\mathbb{R}^2$ with the radius $\lVert x \rVert_3$, for $x = (1, 0.8)$, and the line $f = \lVert x \rVert_3$ for the norming functional $f(y) = (x_1^2 y_1 + x_2^2 y_2)/\lVert x \rVert_3^2$. The line touches the ball at $x$ and leaves the ball on one side.
:::

The functional of @fig:hahn-supporting comes from the test vector in the proof of @thm:bop-dual-ellp. In $\ell^p$ with $1 < p < \infty$, a vector $x \ne 0$ has the norming functional
$$ f(y) = \frac{1}{\lVert x \rVert_p^{p-1}} \sum_k \operatorname{sgn}(x_k) |x_k|^{p-1} y_k . $$
Indeed $f(x) = \lVert x \rVert_p^p / \lVert x \rVert_p^{p-1} = \lVert x \rVert_p$, and the sequence of the coefficients has the norm $1$ in $\ell^q$, since $(p - 1) q = p$. In a general space no such formula is known, and @thm:hahn-norming gives the norming functional.

## Enough functionals

::: corollary cor:hahn-separates-points (The dual separates points)
Let $X \ne \{0\}$ be a normed space.

1. The dual $X^*$ is not $\{0\}$.
2. If $x, y \in X$ and $x \ne y$, then some $f \in X^*$ has $f(x) \ne f(y)$.
3. For each $x \in X$,
$$ \lVert x \rVert = \max \{ |f(x)| : f \in X^*, \ \lVert f \rVert \le 1 \} , $$
and the maximum is attained.
:::

::: proof
For part 2, apply @thm:hahn-norming to $x_0 = x - y \ne 0$. The functional $f$ has $f(x) - f(y) = \lVert x - y \rVert \ne 0$. Part 1 follows from part 2, since $X$ has two different points. For part 3, each $f$ with $\lVert f \rVert \le 1$ has $|f(x)| \le \lVert x \rVert$. For $x \ne 0$ the norming functional of @thm:hahn-norming attains this bound, and for $x = 0$ the functional $0$ attains it.
:::

Part 3 is dual to the definition of the norm of a functional, $\lVert f \rVert = \sup \{ |f(x)| : \lVert x \rVert \le 1 \}$. There is one difference. The supremum over $x$ need not be attained, as for the functionals on $c_0$ of Chapter 3, but the maximum over $f$ is always attained.

Part 1 completes an argument of Chapter 3. There we needed one functional $\varphi \ne 0$ on $X$ to show that $B(X, Y)$ is complete only when $Y$ is complete. Part 1 gives such a functional on each normed space $X \ne \{0\}$. So $B(X, Y)$ is a Banach space exactly when $Y$ is a Banach space.

## The distance to a subspace

The annihilator of a subspace $M$ of a normed space $X$ is $M^0 = \{ f \in X^* : f = 0 \text{ on } M \}$. It is the annihilator of A2 (@def:dual-annihilator), with the dual $X^*$ in place of the dual space of all linear functionals.

::: proposition prop:hahn-distance (Distance to a subspace)
Let $M$ be a subspace of a normed space $X$, and let $x_0 \in X$. Then
$$ \operatorname{dist}(x_0, M) = \max \{ f(x_0) : f \in M^0, \ \lVert f \rVert \le 1 \} , $$
and the maximum is attained.
:::

::: proof
Let $d = \operatorname{dist}(x_0, M)$. For $f \in M^0$ with $\lVert f \rVert \le 1$ and each $m \in M$, we have $f(x_0) = f(x_0 - m) \le \lVert x_0 - m \rVert$. Take the infimum over $m$ to get $f(x_0) \le d$.

If $d = 0$, then $f = 0$ attains the value $d$. Let $d > 0$. Then $x_0 \notin M$, so each vector of $N = M + \mathbb{R} x_0$ has exactly one form $m + t x_0$. Let $g(m + t x_0) = t d$ on $N$. For $t \ne 0$ we have $-m/t \in M$, so
$$ |g(m + t x_0)| = |t| \, d \le |t| \, \lVert x_0 + m/t \rVert = \lVert m + t x_0 \rVert . $$
For $t = 0$ both sides of $|g(m)| \le \lVert m \rVert$ hold trivially. So $\lVert g \rVert \le 1$. By @thm:hahn-norming, $g$ has an extension $f \in X^*$ with $\lVert f \rVert \le 1$. Then $f = 0$ on $M$ and $f(x_0) = d$.
:::

Two consequences are used often. A vector $x_0$ lies in the closure $\overline{M}$ exactly when each $f \in M^0$ has $f(x_0) = 0$, since both say that $\operatorname{dist}(x_0, M) = 0$. In particular $M$ is dense in $X$ exactly when $M^0 = \{0\}$.

::: example ex:hahn-dist-c0 (The distance to $c_0$)
Let $X = \ell^\infty$, $M = c_0$ and $x \in c$, with the limit $L$. The sequence $x - L \mathbf{1}$ lies in $c_0$, so $\operatorname{dist}(x, c_0) \le \lVert L \mathbf{1} \rVert_\infty = |L|$. For the other bound, the limit is a functional on $c$ with the norm $1$, and it is $0$ on $c_0$. By @thm:hahn-norming it has an extension $f \in (\ell^\infty)^*$ with $\lVert f \rVert = 1$. Then $\pm f \in M^0$, and $\pm f(x) = \pm L$. So $\operatorname{dist}(x, c_0) = |L|$ by @prop:hahn-distance.
:::

## Finite-dimensional subspaces are complemented

Chapter 1 defined a complemented subspace of a Banach space (@def:bsp-complemented), and it showed that a closed subspace of finite codimension is complemented. It promised the same for a subspace of finite dimension.

::: proposition prop:hahn-finite-complemented (Finite-dimensional subspaces)
Let $X$ be a normed space, and let $M$ be a subspace of finite dimension $n$, with a basis $e_1, \dots, e_n$. There are $f_1, \dots, f_n \in X^*$ with $f_i(e_j) = 1$ for $i = j$ and $0$ otherwise. The map $P x = \sum_i f_i(x) e_i$ is a bounded projection of $X$ onto $M$. If $X$ is a Banach space, then $M$ is complemented.
:::

::: proof
Each $m \in M$ has one form $m = \sum_j t_j e_j$. The coordinate functionals $g_i(m) = t_i$ are linear on $M$. They are bounded, since each linear map on a normed space of finite dimension is bounded (@cor:nsp-finite-dim). By @thm:hahn-norming each $g_i$ has an extension $f_i \in X^*$, and $f_i(e_j) = g_i(e_j)$ is $1$ for $i = j$ and $0$ otherwise.

The map $P$ is linear, and $\lVert P x \rVert \le \big( \sum_i \lVert f_i \rVert \lVert e_i \rVert \big) \lVert x \rVert$. Its range lies in $M$, and $P e_j = e_j$ for each $j$, so $P m = m$ for $m \in M$. Hence $P^2 = P$ with the range $M$. The kernel $N = \{ x : P x = 0 \}$ is closed, $M$ is closed by @cor:nsp-finite-dim, and $x = P x + (x - P x)$ with $P x \in M$ and $x - P x \in N$. If $x \in M \cap N$, then $x = P x = 0$. So $M$ is complemented when $X$ is a Banach space.
:::

For example, let $M$ be the line of the constants in $C[0, 1]$, with the basis $e_1 = \mathbf{1}$. The functional $f_1(u) = u(0)$ has $f_1(\mathbf{1}) = 1$, and $P u = u(0) \mathbf{1}$ is a projection with the norm $1$. Its kernel is the closed subspace of the $u$ with $u(0) = 0$.

## Separable duals

::: proposition prop:hahn-dual-separable (A separable dual)
Let $X$ be a normed space. If $X^*$ is separable, then $X$ is separable.
:::

::: proof
We may assume $X \ne \{0\}$. The unit sphere $S$ of $X^*$ is a subset of a separable metric space, so it has a dense sequence $(f_n)$. For each $n$ choose $x_n \in X$ with $\lVert x_n \rVert \le 1$ and $f_n(x_n) \ge \frac12$. This is possible, since $\lVert f_n \rVert = 1$. Let $M$ be the closure of the span of the $x_n$. The finite combinations of the $x_n$ with rational coefficients are dense in $M$, so $M$ is separable.

Suppose $M \ne X$, and let $x_0 \in X$ with $x_0 \notin M$. Then $\operatorname{dist}(x_0, M) > 0$, since $M$ is closed. By @prop:hahn-distance there is an $f \in M^0$ with $f(x_0) > 0$, so $f \ne 0$, and $f/\lVert f \rVert$ lies in $S \cap M^0$. So we may assume $f \in S$. Choose $n$ with $\lVert f - f_n \rVert < \frac12$. Then $f(x_n) = 0$, and
$$ \tfrac12 \le f_n(x_n) = (f_n - f)(x_n) \le \lVert f_n - f \rVert \lVert x_n \rVert < \tfrac12 . $$
This is false, so $M = X$, and $X$ is separable.
:::

The converse is false. The space $\ell^1$ is separable, but its dual $\ell^\infty$ (@thm:bop-dual-ell1) is not separable (@prop:bsp-ellinfty-nonseparable).

::: check chk:hahn-normed
1. In $\mathbb{R}^2$ with $\lVert \cdot \rVert_\infty$, find all the norming functionals for $x_0 = (1, 1)$ and for $x_0 = (1, 0)$.
2. For which $a \in \ell^1$ does the functional $\varphi_a(x) = \sum_k a_k x_k$ on $c_0$ attain its norm at some $x$ with $\lVert x \rVert_\infty \le 1$?
3. Let $M$ be a subspace of a normed space $X$. Show that $M^0 = (\overline{M})^0$.
:::
