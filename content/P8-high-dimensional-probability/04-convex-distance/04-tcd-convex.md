---
title: Convex functions
---

Let $K$ be a convex set in the cube $[0, 1]^n$, and let $x$ be a point of the cube. If $x$ is far from $K$ in the Euclidean distance, it is also far in the convex distance. @fig:tcd-convex shows that the convex distance can be much larger. This connects @thm:tcd-talagrand with geometry.

::: lemma lem:tcd-convex-set (The Euclidean distance to a convex set) {lean="none: it uses the convex distance"}
Let $K \subseteq [0, 1]^n$ be nonempty and convex, and let $x \in [0, 1]^n$. Then $d(x, K) \le d_T(x, K)$ for the Euclidean distance $d$.
:::

::: proof
Let $v = \sum_j \lambda_j h(x, y_j)$ be a point of $V(x, K)$, with $y_j \in K$. The point $z = \sum_j \lambda_j y_j$ is in $K$. For each coordinate $\lvert x_i - y_{j,i} \rvert \le \mathbf{1}_{x_i \ne y_{j,i}}$, because both numbers are in $[0, 1]$. So
$$ \lvert x_i - z_i \rvert \le \sum_j \lambda_j \lvert x_i - y_{j,i} \rvert \le \sum_j \lambda_j \mathbf{1}_{x_i \ne y_{j,i}} = v_i , $$
and $d(x, K) \le \lvert x - z \rvert \le \lvert v \rvert$. Take the minimum over $v$ (@prop:tcd-hull).
:::

::: figure fig:tcd-convex {fig=p8-tcd-convex width=0.98 panels=2}
A convex set $K$ in the square and the corner $x = (1, 1)$. Left: the Euclidean distance from $x$ to $K$ is $0.45$. Right: no point of $K$ has a coordinate $1$, so the only pattern is $(1, 1)$, and the convex distance is $\sqrt2$.
:::

::: theorem thm:tcd-convex (Convex Lipschitz functions) {lean="none: rests on thm:tcd-talagrand"}
Let $X_1, \ldots, X_n$ be independent random variables with values in $[0, 1]$, let $f : [0, 1]^n \to \mathbb{R}$ be convex and $1$-Lipschitz for the Euclidean distance, and let $Mf$ be a median of $f(X)$. Then for each $t \ge 0$
$$ \mathbb{P}\big( \lvert f(X) - Mf \rvert \ge t \big) \le 4e^{-t^2/4} . $$ {#eq:tcd-convex}
:::

There is no hypothesis about the laws of the $X_i$. They can be discrete, and they can be different.

The proof applies @cor:tcd-borel to a set where $f$ is small and a set where $f$ is large. The set where $f$ is small is convex. Both tails come from one inequality, with two choices of the level.

::: proof
Let $a \in \mathbb{R}$ and $t > 0$. Put $A = \{ x : f(x) \le a \}$ and $D = \{ x : f(x) \ge a + t \}$. We show that
$$ \mathbb{P}\big( f(X) \le a \big) \, \mathbb{P}\big( f(X) \ge a + t \big) \le e^{-t^2/4} . $$ {#eq:tcd-two-levels}
This is trivial for $A = \emptyset$. Let $A \ne \emptyset$. The set $A$ is convex because $f$ is convex, and both sets are closed. For $x \in D$ and $y \in A$ we have $t \le f(x) - f(y) \le \lvert x - y \rvert$. So $d_T(x, A) \ge d(x, A) \ge t$ by @lem:tcd-convex-set, and @cor:tcd-borel gives @eq:tcd-two-levels.

Take $a = Mf$. The first factor is at least $\frac12$, so $\mathbb{P}(f(X) \ge Mf + t) \le 2e^{-t^2/4}$. Now take $a = Mf - t$. The second factor is $\mathbb{P}(f(X) \ge Mf) \ge \frac12$, so $\mathbb{P}(f(X) \le Mf - t) \le 2e^{-t^2/4}$. The sum of the two bounds is @eq:tcd-convex. For $t = 0$ the bound is larger than $1$.
:::

If the values of $X_i$ are in an interval of length $\ell$ and $f$ is convex and $L$-Lipschitz with $L > 0$, rescale both. The bound becomes $4 \exp\big( -\frac{t^2}{4\ell^2L^2} \big)$. For random signs $\ell = 2$. @exr:tcd-mean replaces the median by the mean.

## The norm of a random matrix

::: corollary cor:tcd-matrix-norm (The norm of a matrix with bounded entries) {lean="none: rests on thm:tcd-convex"}
Let $R$ be an $m \times n$ matrix with independent random entries in $[-1, 1]$, and let $M$ be a median of its [[operator-norm|operator norm]] $\lVert R \rVert$. Then for each $t \ge 0$
$$ \mathbb{P}\big( \big\lvert \lVert R \rVert - M \big\rvert \ge t \big) \le 4e^{-t^2/16} . $$ {#eq:tcd-matrix-norm}
:::

::: proof
The norm is a convex function of the $mn$ entries, by the triangle inequality. For two matrices $R$ and $R'$ we have $\big\lvert \lVert R \rVert - \lVert R' \rVert \big\rvert \le \lVert R - R' \rVert$. This is at most the root of the sum of the squares of the entries of $R - R'$ (@thm:norm-sigma), which is the Euclidean distance. So the norm is $1$-Lipschitz, and we use @thm:tcd-convex with $\ell = 2$ and $L = 1$.
:::

The bound contains neither $m$ nor $n$. The norm itself grows: each row has the length $\sqrt n$ if the entries are signs, so $\lVert R \rVert \ge \sqrt n$.

::: example ex:tcd-signs (The matrices of the opening)
For $m = n = 200$ and random signs, $1{,}000$ runs gave the median $27.79$ and the standard deviation $0.31$. The bound @eq:tcd-matrix-norm is $0.05$ for $t = 8.4$. So it is far from sharp here, but it has the right form: the window does not grow with $n$. @fig:tcd-norms shows four sizes. The bounded differences inequality for $n^2$ entries, with the change $2$ for each, gives a window of the order $n$.
:::

## Sums of vectors with random signs

Let $v_1, \ldots, v_n$ be vectors of a normed space $E$, and let $E^*$ be the space of the bounded linear functionals. The *weak variance* of the sum $\sum \varepsilon_i v_i$ is
$$ \sigma^2 = \sup \Big\{ \sum_{i=1}^n \varphi(v_i)^2 : \varphi \in E^*, \ \lVert \varphi \rVert \le 1 \Big\} . $$ {#eq:tcd-weak-variance}
It is the largest variance of a real variable $\varphi\big( \sum \varepsilon_i v_i \big)$ with $\lVert \varphi \rVert \le 1$.

::: corollary cor:tcd-banach (A random sum in a normed space) {lean="none: rests on thm:tcd-convex"}
Let $\varepsilon_1, \ldots, \varepsilon_n$ be independent random signs, let $\sigma > 0$, and let $M$ be a median of $N = \big\lVert \sum \varepsilon_i v_i \big\rVert$. Then $\mathbb{P}(\lvert N - M \rvert \ge t) \le 4e^{-t^2/(16\sigma^2)}$ for each $t \ge 0$.
:::

The function $x \mapsto \lVert \sum x_i v_i \rVert$ is convex, and @exr:tcd-banach shows that $\sigma$ is its least Lipschitz constant. The matrix with random signs is an example: $E$ is the space of the matrices, and the $v_i$ are the $mn$ matrices with a single entry $1$. There $\sigma = 1$, while $M \ge \sqrt n$.

::: check chk:tcd-convex
1. Let $f$ be concave and $1$-Lipschitz on $[0, 1]^n$. Does @eq:tcd-convex hold for $f$?
2. The function $f(x) = d(x, A)$ of @sec:tcd-opening is $1$-Lipschitz. Why does @thm:tcd-convex not apply, and for which set in the place of $A$ does it apply?
3. For which $t$ is the bound @eq:tcd-convex below $1$?
:::
