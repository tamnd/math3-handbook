---
title: Growth at infinity
---

Why does $(1 + x^2)^{1/2}$ have a minimum while $e^x$ has none? The first grows like $\lvert x \rvert$ in both directions, and the second stays bounded as $x \to -\infty$. In this section we measure the slopes far out, read them from $f^*$, and get minimizers from them.

## The recession function

For a convex $f$ and $x \in \operatorname{dom} f$ the quotient $q(t) = (f(x + t u) - f(x)) / t$ does not decrease in $t > 0$. Indeed, for $0 < s < t$ convexity gives $f(x + s u) \le (1 - \frac{s}{t}) f(x) + \frac{s}{t} f(x + t u)$, and this is $q(s) \le q(t)$.

::: theorem thm:lcvf-recession (Recession function) {lean="none: the statement is left to a later pass"}
Let $(X, Y)$ be a dual pair and $f \in \Gamma_0(X)$. For $u \in X$ and $x \in \operatorname{dom} f$ put
$$ f_\infty(u) = \sup_{t > 0} \frac{f(x + t u) - f(x)}{t} = \lim_{t \to \infty} \frac{f(x + t u) - f(x)}{t} . $$ {#eq:lcvf-recession}
Then $f_\infty$ does not depend on $x$, its epigraph is the recession cone of $\operatorname{epi} f$, and $f_\infty = \sigma_{\operatorname{dom} f^*}$.
:::

::: proof
The limit is the supremum, since $q$ does not decrease. Fix $x \in \operatorname{dom} f$ and a real $r$. Then $f_\infty(u) \le r$ means $f(x + t u) \le f(x) + t r$ for all $t > 0$. This says that $(x, f(x)) + t (u, r) \in \operatorname{epi} f$ for all $t \ge 0$. The set $\operatorname{epi} f$ is nonempty, closed and convex in $X \times \mathbb{R}$. So by @prop:csep-recession this holds exactly when $(u, r)$ lies in the recession cone of $\operatorname{epi} f$, which does not depend on the point $(x, f(x))$. Thus the epigraph of $f_\infty$ is this cone, and $f_\infty$ does not depend on $x$.

Now let $\sigma = \sigma_{\operatorname{dom} f^*}$. The set $\operatorname{dom} f^*$ is not empty, since $f^* \in \Gamma_0(Y)$. For $y \in \operatorname{dom} f^*$ the Fenchel-Young inequality gives $f(x + t u) \ge \langle x + t u, y \rangle - f^*(y)$. Dividing by $t$ and letting $t \to \infty$ gives $f_\infty(u) \ge \langle u, y \rangle$, so $f_\infty \ge \sigma$. For the other direction we use $f = f^{**}$:
$$ f(x + t u) = \sup_{y \in \operatorname{dom} f^*} \big( \langle x, y \rangle - f^*(y) + t \langle u, y \rangle \big) \le f(x) + t \sigma(u) . $$
So every quotient is at most $\sigma(u)$, and $f_\infty \le \sigma$.
:::

The function $f_\infty$ is the **recession function** of $f$. By the theorem it is in $\Gamma_0(X)$ and positively homogeneous. A nonempty sublevel set $S = \{ f \le r \}$ has the recession cone $\{ u : f_\infty(u) \le 0 \}$. Indeed, for $x \in S$, $f(x + t u) \le r$ for all $t > 0$ exactly when the quotient $q(t)$, which does not decrease, is at most $(r - f(x)) / t$ for all $t$, that is, when $f_\infty(u) = \sup q \le 0$. On $\mathbb{R}^n$, @prop:csep-recession-rn then shows that the nonempty sublevel sets of $f$ are bounded exactly when $f_\infty(u) > 0$ for all $u \ne 0$.

::: example ex:lcvf-recession (Three recession functions)
**Log-sum-exp.** Let $f(x) = \log \sum_{i = 1}^n e^{x_i}$ be the [[log-sum-exp]] function, and $m(u) = \max_i u_i$. Then $t m(u) \le f(t u) \le t m(u) + \log n$, so $f_\infty(u) = m(u)$. For $n = 2$ and $u = (1, -2)$ the quotients $(f(t u) - f(0)) / t$ are $0.3554$, $0.6547$ and $0.8614$ for $t = 1, 2, 5$. They increase to $m(u) = 1$. Here $f(0) = \log 2 = 0.6931$. By the theorem, $\sigma_{\operatorname{dom} f^*} = \max_i u_i = \sigma_\Delta$ for the simplex $\Delta$ of probability vectors, so the closed convex hull of $\operatorname{dom} f^*$ is $\Delta$ (@prop:csep-support-function).

**A smooth absolute value.** For $f(x) = (1 + x^2)^{1/2}$ we have $\lvert t u \rvert \le f(t u) \le 1 + \lvert t u \rvert$, so $f_\infty(u) = \lvert u \rvert = \sigma_{[-1, 1]}(u)$. Indeed, $\operatorname{dom} f^* = [-1, 1]$, with $f^*(y) = -(1 - y^2)^{1/2}$ there (@fig:lcvf-recession).

**A quadratic function that is not definite.** Let $f(x) = \frac12 x_1^2 + x_2$ on $\mathbb{R}^2$. Then $(f(t u) - f(0)) / t = \frac12 t u_1^2 + u_2$, so $f_\infty(u) = u_2$ if $u_1 = 0$ and $+\infty$ otherwise. This is the support function of the line $\{ y_2 = 1 \} = \operatorname{dom} f^*$. Since $f_\infty(0, -1) < 0$, $f$ is not bounded below.
:::

::: figure fig:lcvf-recession {fig=c17-lcvf-recession width=0.8}
The graph of $f(x) = (1 + x^2)^{1/2}$ and the cone $(0, 1) + \operatorname{epi} f_\infty$, with $f_\infty(u) = \lvert u \rvert$. The cone lies in $\operatorname{epi} f$. Its edges are parallel to the asymptotes $\pm x$ of the graph.
:::

## Coercive functions

::: theorem thm:lcvf-coercive (Coercive functions) {lean="none: the statement is left to a later pass"}
Let $X$ be a normed space and $f \in \Gamma_0(X)$. These are equivalent.

1. There are $a > 0$ and $b \in \mathbb{R}$ with $f(x) \ge a \lVert x \rVert - b$ for all $x$.
2. Each sublevel set $\{ f \le r \}$ with $r \in \mathbb{R}$ is bounded.
3. The conjugate $f^*$ is finite on a ball of $X^*$ around $0$, and it is continuous at $0$ for the norm of $X^*$.
4. The point $0$ lies in $\operatorname{core} \operatorname{dom} f^*$.
:::

::: proof
(1) implies (2): on $\{ f \le r \}$ we have $\lVert x \rVert \le (r + b) / a$.

(2) implies (1). Fix $x_0 \in \operatorname{dom} f$. The set $\{ f \le f(x_0) + 1 \}$ is bounded, so it lies in the open ball $B(x_0, R)$ for some $R > 0$. Let $\lVert x - x_0 \rVert \ge R$ and $\lambda = R / \lVert x - x_0 \rVert \in (0, 1]$. The point $z = (1 - \lambda) x_0 + \lambda x$ has $\lVert z - x_0 \rVert = R$, so $f(z) > f(x_0) + 1$. Convexity gives $f(z) \le (1 - \lambda) f(x_0) + \lambda f(x)$. Together, $\lambda f(x) > \lambda f(x_0) + 1$, that is, $f(x) > f(x_0) + \lVert x - x_0 \rVert / R$. For $\lVert x - x_0 \rVert < R$ we use a continuous affine minorant $\langle x, y_0 \rangle - c$ of $f$ (@thm:lcvf-affine). It gives $f(x) \ge -\lVert y_0 \rVert (\lVert x_0 \rVert + R) - c$. In both cases $f(x) \ge \lVert x \rVert / R - b$ for a large enough $b$.

(1) implies (3). For $\lVert y \rVert \le a$ we get $\langle x, y \rangle - f(x) \le a \lVert x \rVert - a \lVert x \rVert + b = b$, so $f^* \le b$ on the ball $a B_*$. Also $f^* > -\infty$, since $f$ is proper. So @thm:lcvf-lipschitz, applied to $f^*$ on the normed space $X^*$, makes $f^*$ finite and Lipschitz near $0$.

(3) implies (1). By continuity there are $r > 0$ and $M$ with $f^* \le M$ on $r B_*$. By @thm:lcvf-fenchel-moreau for the dual pair $(X, X^*)$,
$$ f(x) = \sup_{y \in X^*} \big( \langle x, y \rangle - f^*(y) \big) \ge \sup_{\lVert y \rVert \le r} \langle x, y \rangle - M = r \lVert x \rVert - M . $$
The last step uses a norming functional for $x$ (@thm:hahn-norming).

(3) and (4) are equivalent. If (3) holds, then $0$ is an interior point of $\operatorname{dom} f^*$, and so a core point. Conversely, $f^*$ is convex, proper and $\sigma(X^*, X)$-lower semicontinuous, so it is lower semicontinuous for the norm. The dual space $X^*$ is a Banach space, so @thm:lcvf-core applies to $f^*$ and gives (3).
:::

The space $X$ need not be complete. The proof uses only that $X^*$ is complete, and this holds for every normed space $X$. A function with the properties of the theorem is called [[coercive-function|coercive]].

::: proposition prop:lcvf-supercoercive (Superlinear growth) {lean="none: the statement is left to a later pass"}
Let $X$ be a normed space and $f \in \Gamma_0(X)$. Then $f(x) / \lVert x \rVert \to \infty$ as $\lVert x \rVert \to \infty$ exactly when $f^*$ is bounded above on each bounded set of $X^*$.
:::

::: proof
Suppose that $f(x) / \lVert x \rVert \to \infty$, and let $r > 0$. There is an $R$ with $f(x) \ge r \lVert x \rVert$ for $\lVert x \rVert \ge R$. On the ball $\lVert x \rVert \le R$ an affine minorant gives $f \ge -m$ with some $m \ge 0$. So $f(x) \ge r \lVert x \rVert - m - r R$ for all $x$, and the step (1) to (3) above gives $f^* \le m + r R$ on $r B_*$. Conversely, let $f^* \le M_r$ on $r B_*$ for each $r > 0$. The step (3) to (1) gives $f(x) \ge 2 r \lVert x \rVert - M_{2r}$. So $f(x) \ge r \lVert x \rVert$ as soon as $\lVert x \rVert \ge M_{2r} / r$.
:::

For example, $\frac1p \lVert x \rVert^p$ with $p > 1$ has the conjugate $\frac1q \lVert y \rVert_*^q$, bounded on bounded sets, while the norm has the conjugate $\iota_{B_*}$.

## Minimizers

::: corollary cor:lcvf-minimizer (Existence of a minimizer) {lean="none: the statement is left to a later pass"}
Let $X$ be a reflexive Banach space, and let $f \in \Gamma_0(X)$ have bounded sublevel sets. Then $f$ has a minimizer.
:::

::: proof
Let $m = \inf f < +\infty$, and fix $r > m$. The set $S = \{ f \le r \}$ is nonempty, convex, closed and bounded. It is weakly closed by @prop:lcvf-weak-lsc, and it lies in a ball $\rho \overline{B}_X$, which is weakly compact by @thm:wtop-reflexive-ball. So $S$ is weakly compact. For $m < s \le r$ the sets $\{ f \le s \}$ are weakly closed, nonempty and decrease as $s$ decreases. By compactness of $S$ their intersection over $s > m$ contains a point $x$. Then $f(x) \le s$ for all $s > m$. Since $f$ is proper, this forces $m > -\infty$ and $f(x) = m$.
:::

The direct method of N7 (@prop:wtop-direct-method) assumes that the function is continuous. Here lower semicontinuity is enough, since for a convex function it gives weak lower semicontinuity (@prop:lcvf-weak-lsc).

On $\mathbb{R}$ the function $e^x$ fails the hypothesis. Its conjugate is $y \log y - y$ on $[0, \infty)$, so $0$ is a boundary point of $\operatorname{dom} f^*$, and $f_\infty = \sigma_{[0, \infty)}$ is $0$ for $u \le 0$.

::: example ex:lcvf-no-minimizer (No minimizer on a Hilbert space)
On $\ell^2$ let $f(x) = \sum_n 2^{-n} (x_n - 1)^2$. The sum is finite, since $(x_n - 1)^2 \le 2 x_n^2 + 2$. As a supremum of continuous convex partial sums, $f$ is in $\Gamma_0(\ell^2)$. Let $x^{(N)}$ have the entries $1$ for $n \le N$ and $0$ after. Then $f(x^{(N)}) = 2^{-N}$, which is $0.000977$ for $N = 10$, so $\inf f = 0$. But $f(x) = 0$ forces $x_n = 1$ for all $n$, and so $f$ has no minimizer.

By @cor:lcvf-minimizer some sublevel set is unbounded: $f(x^{(N)}) \le 1$ and $\lVert x^{(N)} \rVert = \sqrt N$. The conjugate shows it too. One coordinate has the conjugate $c_n(s) = s + 2^{n - 2} s^2 = 2^{n - 2} (s + 2^{1 - n})^2 - 2^{-n}$. Coordinate by coordinate, with truncations as in @sec:lcvf-opening, $f^*(y) = \sum_n c_n(y_n)$, which is finite exactly when $\sum_n 2^n y_n^2 < \infty$. The direction $d_n = 2^{-n/2}$ has $t d \notin \operatorname{dom} f^*$ for $t \ne 0$, so $0 \notin \operatorname{core} \operatorname{dom} f^*$. Yet $f_\infty(u) = +\infty$ for every $u \ne 0$, so the test of $\mathbb{R}^n$ fails on $\ell^2$.
:::

::: check chk:lcvf-recession
(a) Find the recession function of $f(x) = \lvert x - 1 \rvert + 2x$ on $\mathbb{R}$, and decide whether $f$ is coercive. (b) Find the recession function of $f(x) = x_1^2 + x_2^2$ on $\mathbb{R}^2$, and the support function of $\operatorname{dom} f^*$.
:::
