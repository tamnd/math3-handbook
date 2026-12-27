---
title: Vector norms
---

A [[norm|norm]] on $F^n$, with $F = \mathbb{R}$ or $\mathbb{C}$, is a function $x \mapsto \lVert x \rVert$ that is positive for $x \ne 0$, satisfies $\lVert cx \rVert = |c| \, \lVert x \rVert$, and satisfies the triangle inequality (@def:rn-norm). The 1, 2 and max norms of A2 (@eq:man-p-norms) are three members of one family. The vectors of $F^n$ are columns, and $y^* = \bar y^{\mathsf T}$ is the conjugate transpose, so that $y^* x = \sum_i \bar y_i x_i$.

## The p-norms

::: definition def:cond-p-norm (p-norm)
Let $1 \le p < \infty$. The **$p$-norm** of $x \in F^n$ is
$$ \lVert x \rVert_p = \Big( \sum_{i=1}^n |x_i|^p \Big)^{1/p} , $$ {#eq:cond-p-norm}
and $\lVert x \rVert_\infty = \max_i |x_i|$.
:::

::: lean def:cond-p-norm
:::

Example: for $x = (3, -4, 12)$, $\lVert x \rVert_1 = 19$, $\lVert x \rVert_2 = \sqrt{169} = 13$ and $\lVert x \rVert_\infty = 12$. The test `TestPNorms` of the package `norms` checks these values with the function `PNorm`.

The name $\lVert x \rVert_\infty$ fits, since $\lVert x \rVert_p \to \lVert x \rVert_\infty$ as $p \to \infty$. Indeed, if $m = \lVert x \rVert_\infty$, then $m \le \lVert x \rVert_p \le n^{1/p} m$, and $n^{1/p} \to 1$. For $p < 1$ the formula @eq:cond-p-norm does not give a norm: for $p = \frac12$ the vectors $e_1$ and $e_2$ have norm 1, but $e_1 + e_2$ has norm $(1 + 1)^2 = 4$.

@fig:cond-unit-balls shows the unit balls $\{x : \lVert x \rVert_p \le 1\}$ in the plane. They grow with $p$: if $p \le q$, then $\lVert x \rVert_q \le \lVert x \rVert_p$. To see this, scale $x$ so that $\lVert x \rVert_p = 1$. Then each $|x_i| \le 1$, so $|x_i|^q \le |x_i|^p$, and the sum of the $|x_i|^q$ is at most 1.

::: figure fig:cond-unit-balls {fig=c3-cond-unit-balls width=0.6}
The unit balls of the $p$-norms in $\mathbb{R}^2$ for $p = 1, 1.5, 2, 4$ and $\infty$, from the inside out. They all touch the axes at distance 1. On the diagonal the boundary point is $2^{-1/p} (1, 1)$. The ball of the 1-norm is the diamond, and its dual, the ball of the $\infty$-norm, is the square.
:::

## Hölder's inequality

The triangle inequality of the $p$-norms is not obvious for $p \ne 1, 2, \infty$. It follows from an inequality for products. For $1 \le p \le \infty$ the conjugate exponent $q$ is defined by $1/p + 1/q = 1$, with $q = \infty$ for $p = 1$ and $q = 1$ for $p = \infty$.

::: theorem thm:cond-holder (Hölder's inequality)
Let $1 \le p \le \infty$ and let $q$ be the conjugate exponent. For all $x, y \in F^n$,
$$ |y^* x| \le \sum_{i=1}^n |x_i| \, |y_i| \le \lVert x \rVert_p \, \lVert y \rVert_q . $$ {#eq:cond-holder}
For each $x$ there is a $y \ne 0$ for which both inequalities are equalities.
:::

::: proof
The first inequality is the triangle inequality for the modulus. For $p = 1$ the second holds because $|y_i| \le \lVert y \rVert_\infty$, and $p = \infty$ is the same case with $x$ and $y$ exchanged. So let $1 < p < \infty$. We first prove Young's inequality
$$ ab \le \frac{a^p}{p} + \frac{b^q}{q} \qquad (a, b \ge 0) . $$ {#eq:cond-young}
It is clear if $a = 0$ or $b = 0$. Otherwise the logarithm is concave and $1/p + 1/q = 1$, so
$$ \log\Big( \frac{a^p}{p} + \frac{b^q}{q} \Big) \ge \frac1p \log a^p + \frac1q \log b^q = \log ab . $$
Now let $x, y \ne 0$, the other cases being clear. Put $a_i = |x_i| / \lVert x \rVert_p$ and $b_i = |y_i| / \lVert y \rVert_q$. Then $\sum_i a_i^p = \sum_i b_i^q = 1$, and @eq:cond-young gives
$$ \sum_i a_i b_i \le \frac1p \sum_i a_i^p + \frac1q \sum_i b_i^q = \frac1p + \frac1q = 1 . $$
Multiply by $\lVert x \rVert_p \, \lVert y \rVert_q$.

For the equality, let $x \ne 0$ and $1 < p < \infty$, and put $y_i = x_i |x_i|^{p-2}$, with $y_i = 0$ when $x_i = 0$. Then $\bar y_i x_i = |x_i|^p$, so $y^* x = \lVert x \rVert_p^p$. Since $(p - 1) q = p$, $\lVert y \rVert_q = (\sum_i |x_i|^p)^{1/q} = \lVert x \rVert_p^{p/q}$, and $\lVert x \rVert_p \, \lVert y \rVert_q = \lVert x \rVert_p^{1 + p/q} = \lVert x \rVert_p^p$. For $p = 1$ take $y_i = x_i / |x_i|$, or $y_i = 0$ when $x_i = 0$. For $p = \infty$ take $y = e_k$, where $|x_k|$ is the largest modulus.
:::

::: lean thm:cond-holder
:::

For $p = 2$ this is the Cauchy-Schwarz inequality. The equality case gives a formula for the $p$-norm as a maximum:
$$ \lVert x \rVert_p = \max_{\lVert y \rVert_q = 1} |y^* x| . $$ {#eq:cond-p-norm-max}
For each $y$ the function $x \mapsto |y^* x|$ satisfies the triangle inequality, and a maximum of such functions does too. So $\lVert x + z \rVert_p \le \lVert x \rVert_p + \lVert z \rVert_p$, which is Minkowski's inequality, and the $p$-norm is a norm for every $p \ge 1$.

## The dual norm

The formula @eq:cond-p-norm-max pairs the $p$-norm with the $q$-norm. Every norm has such a partner.

::: definition def:cond-dual-norm (Dual norm)
Let $\lVert \cdot \rVert$ be a norm on $F^n$. Its **dual norm** is
$$ \lVert y \rVert_D = \max_{x \ne 0} \frac{|y^* x|}{\lVert x \rVert} = \max_{\lVert x \rVert = 1} |y^* x| . $$ {#eq:cond-dual-norm}
A **dual vector** of $x \ne 0$ is a vector $y$ with $\lVert y \rVert_D = 1$ and $y^* x = \lVert x \rVert$.
:::

::: lean def:cond-dual-norm
:::

The maximum exists because the unit sphere of the norm is closed and bounded, as for the operator norm (@def:man-operator-norm). The dual norm is a norm: it is positive, since $|y^* y| > 0$ for $y \ne 0$, and it satisfies the triangle inequality as a maximum of the functions $y \mapsto |y^* x|$. The definition gives the general form of Hölder's inequality:
$$ |y^* x| \le \lVert y \rVert_D \, \lVert x \rVert . $$ {#eq:cond-dual-holder}
By @thm:cond-holder the dual of the $p$-norm is the $q$-norm. So the 1-norm and the $\infty$-norm are dual to each other, and the 2-norm is its own dual. The test `TestDualVector` checks the dual vectors of `DualVector` for $p = 1, 2, 3$ and $\infty$.

::: proposition prop:cond-dual-dual (The dual of the dual)
The dual of the dual norm is the original norm: $\lVert x \rVert_{DD} = \lVert x \rVert$ for all $x \in F^n$. Equivalently, every $x \ne 0$ has a dual vector.
:::

::: proof
By @eq:cond-dual-holder, $|y^* x| \le \lVert y \rVert_D \, \lVert x \rVert$, so $\lVert x \rVert_{DD} \le \lVert x \rVert$. For the other inequality let $x \ne 0$ and $x_0 = x / \lVert x \rVert$. The unit ball $B$ of the norm is closed, convex and has $0$ as an interior point, and $x_0$ lies on its boundary. A closed convex set with an interior point has a supporting hyperplane at each point of its boundary [@hornjohnson2013, Section 5.5]. So there is a nonzero real linear function $\ell$ on $F^n$ with $\ell(z) \le \ell(x_0)$ for all $z \in B$. Every real linear function on $F^n$ has the form $\ell(z) = \operatorname{Re}(y^* z)$, and since $\ell(0) = 0 < \ell(x_0)$ we can scale $y$ so that $\ell(x_0) = 1$. For $z \in B$ choose $\theta$ with $e^{i\theta} y^* z = |y^* z|$. Then $e^{i\theta} z \in B$, and $|y^* z| = \ell(e^{i\theta} z) \le 1$. So $\lVert y \rVert_D \le 1$. Also $|y^* x_0| \le 1$ and $\operatorname{Re}(y^* x_0) = 1$, so $y^* x_0 = 1$, $\lVert y \rVert_D = 1$ and $y^* x = \lVert x \rVert$. This $y$ is a dual vector of $x$, and it shows $\lVert x \rVert_{DD} \ge \lVert x \rVert$.
:::

::: lean prop:cond-dual-dual
:::

Example: the dual vectors of $x = (3, -4, 12)$ are $y = (1, -1, 1)$ for the 1-norm, $y = x/13$ for the 2-norm, and $y = (0, 0, 1)$ for the $\infty$-norm. A dual vector need not be unique. For the $\infty$-norm and $x = (1, 1)$, every $y = (t, 1 - t)$ with $0 \le t \le 1$ is one.

## Absolute and monotone norms

The $p$-norms see only the moduli of the entries. Not every norm does: $\lVert x \rVert = \lVert Mx \rVert_2$ for an invertible $M$ is a norm, and for $M$ with the rows $(1, 1)$ and $(0, 1)$ it gives different values at $(1, 1)$ and $(1, -1)$. We write $|x|$ for the vector of the moduli $|x_i|$, and $|x| \le |y|$ when $|x_i| \le |y_i|$ for each $i$.

::: definition def:cond-absolute-norm (Absolute and monotone norms)
A norm on $F^n$ is **absolute** if $\lVert\, |x| \,\rVert = \lVert x \rVert$ for all $x$. It is **monotone** if $|x| \le |y|$ implies $\lVert x \rVert \le \lVert y \rVert$.
:::

::: lean def:cond-absolute-norm
:::

The $p$-norms are both, and Bauer, Stoer and Witzgall proved that the two properties are the same [@bauerstoerwitzgall1961]. A third form of the property, about diagonal matrices, is the one that later chapters use.

::: proposition prop:cond-absolute-monotone (Absolute norms are monotone) {lean="none: the step from absolute to monotone needs a convexity argument in each coordinate, and Mathlib has no absolute or monotone norms on F^n"}
For a norm on $F^n$ the following are equivalent.

1. The norm is monotone.
2. The norm is absolute.
3. For every diagonal matrix $D = \operatorname{diag}(d_1, \dots, d_n)$ the operator norm is $\lVert D \rVert = \max_i |d_i|$.
:::

::: proof
(1) implies (2): the vectors $x$ and $|x|$ have the same moduli, so $|x| \le \big|\, |x| \,\big|$ and $\big|\, |x| \,\big| \le |x|$, and monotonicity gives both inequalities between $\lVert x \rVert$ and $\lVert\, |x| \,\rVert$.

(2) implies (1): let the norm be absolute and $|x| \le |y|$. Replace $x$ and $y$ by $|x|$ and $|y|$, which does not change their norms. We can go from $|x|$ to $|y|$ by raising one entry at a time, so it is enough to show that raising one entry does not decrease the norm. Fix all entries except entry $k$, and let $f(t)$ be the norm of the vector with $t$ in entry $k$, for real $t$. The function $f$ is convex by the triangle inequality, and even, since the norm is absolute. For $0 \le s \le t$ with $t > 0$ write $s = \lambda t + (1 - \lambda)(-t)$ with $\lambda = (t + s)/(2t)$. Then $f(s) \le \lambda f(t) + (1 - \lambda) f(-t) = f(t)$.

(1) implies (3): $|Dx| \le \max_i |d_i| \cdot |x|$ entry by entry, so $\lVert Dx \rVert \le \max_i |d_i| \, \lVert x \rVert$. If $|d_k|$ is the largest, then $\lVert D e_k \rVert = |d_k| \, \lVert e_k \rVert$, so the bound is reached.

(3) implies (1): let $|x| \le |y|$. Put $d_i = x_i / y_i$ when $y_i \ne 0$, and $d_i = 0$ otherwise, in which case $x_i = 0$ too. Then $x = Dy$ and $|d_i| \le 1$, so $\lVert x \rVert \le \lVert D \rVert \, \lVert y \rVert \le \lVert y \rVert$.
:::

Non-example: the norm $\lVert x \rVert = \lVert Mx \rVert_2$ above is not absolute, since $(1, 1)$ has the norm $\sqrt5$ and $(1, -1)$ has the norm 1. It is not monotone either: $x = (1, 0)$ has the norm 1, and $y = (1, -\frac12)$ has $My = (\frac12, -\frac12)$ and the norm $1/\sqrt2$, although $|x| \le |y|$.

::: check chk:cond-vector-norms
1. Find $\lVert x \rVert_1$, $\lVert x \rVert_2$, $\lVert x \rVert_4$ and $\lVert x \rVert_\infty$ for $x = (1, -2, 2)$.
2. Find a dual vector of $x = (1, -2, 2)$ for the 1-norm and for the $\infty$-norm.
3. Show that $\lVert x \rVert = 2|x_1| + |x_2|$ is an absolute norm on $\mathbb{R}^2$, and find its dual norm.
:::
