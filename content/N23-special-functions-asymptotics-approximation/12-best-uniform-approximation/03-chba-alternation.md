---
title: Criteria for the best
---

## Kolmogorov's criterion

When is $p \in V$ the best approximation of $f$? Only the points where the error is extreme decide this. If a function $q \in V$ has the sign of the error at all these points, then $p + tq$ is better for small $t > 0$. If there is no such $q$, then $p$ is best. This is true for each linear space, with or without the Haar condition.

::: theorem thm:chba-kolmogorov (Kolmogorov criterion) {lean="none: Mathlib has no criterion for best uniform approximation; the proof comes with the Lean file of the volume"}
Let $V \subseteq C(K)$ be a linear space, $f \in C(K)$ and $p \in V$. Let $E = \{ x \in K : |f(x) - p(x)| = \lVert f - p \rVert \}$. Then $p$ is a best approximation of $f$ in $V$ if and only if
$$ \min_{x \in E} \, (f(x) - p(x)) \, q(x) \le 0 \qquad \text{for each } q \in V . $$ {#eq:chba-kolmogorov}
This is the **Kolmogorov criterion**.
:::

::: proof
Let $e = f - p$ and $d = \lVert e \rVert$. $E$ is compact and nonempty, so the minimum exists. If $d = 0$, then $p$ is best, and the minimum is 0 for each $q$. Let $d > 0$.

Suppose that @eq:chba-kolmogorov holds, and let $u \in V$. For $q = u - p$ there is an $x \in E$ with $e(x) q(x) \le 0$. At this point
$$ (f(x) - u(x))^2 = (e(x) - q(x))^2 = e(x)^2 - 2 e(x) q(x) + q(x)^2 \ge d^2 . $$
So $\lVert f - u \rVert \ge d$, and $p$ is best.

Now suppose that @eq:chba-kolmogorov fails for some $q \in V$. Then $e q > 0$ on $E$, and by @lem:chba-descent $\lVert f - (p + tq) \rVert < d$ for small $t > 0$. So $p$ is not best.
:::

@fig:chba-kolmogorov shows the criterion at work for lines.

::: figure fig:chba-kolmogorov {fig=n23-chba-kolmogorov width=1}
Kolmogorov's criterion for $f = e^x$ and lines. (a) The error of the chord $p(x) = \cosh 1 + x \sinh 1$ is extreme at one point only, at $0.1614$, with the value $-0.5576$. The function $q = -1$ has the sign of the error there, so $p$ is not best. (b) The error of the best line is extreme at three points with the signs $+$, $-$, $+$. No line has these three signs. The dashed line has the right sign at two of the points and the wrong one at the point 1.
:::

The criterion speaks about all $q \in V$. For a space of finite dimension there is a finite form of it. We need a lemma about convex combinations, that is, sums $\sum \lambda_i s_i$ with $\lambda_i \ge 0$ and $\sum \lambda_i = 1$.

::: lemma lem:chba-hull (A linear form or a combination) {lean="none: Mathlib has Carathéodory's theorem as convexHull_eq_union and the separation theorem as geometric_hahn_banach_point_closed; the lemma comes with the Lean file of the volume"}
Let $S \subset \mathbb{R}^n$ be compact and nonempty. Then exactly one of the following holds.

1. There is a $y \in \mathbb{R}^n$ with $y \cdot s > 0$ for all $s \in S$.
2. There are $k \le n + 1$ different points $s_1, \dots, s_k \in S$ and numbers $\lambda_i > 0$ with $\sum_{i=1}^k \lambda_i = 1$ and $\sum_{i=1}^k \lambda_i s_i = 0$.
:::

::: proof
Both cannot hold, since $\sum \lambda_i \, y \cdot s_i$ would be positive and 0.

*At most $n + 1$ points.* Let $z = \sum_{i=1}^k \lambda_i s_i$ be a convex combination of points of $S$ with $k$ as small as possible. Then all $\lambda_i > 0$, and the $s_i$ are different. Suppose $k \ge n + 2$. The $k - 1 > n$ vectors $s_i - s_k$ with $i < k$ are linearly dependent. So there are numbers $\mu_1, \dots, \mu_k$, not all 0, with $\sum \mu_i s_i = 0$ and $\sum \mu_i = 0$. Some $\mu_i$ is positive. Let $t$ be the least of the quotients $\lambda_i / \mu_i$ with $\mu_i > 0$. Then $z = \sum (\lambda_i - t\mu_i) s_i$ is a convex combination in which at least one coefficient is 0. This contradicts the choice of $k$. So $k \le n + 1$.

*The hull is compact.* Let $H$ be the set of all convex combinations of points of $S$. By the first step, $H$ is the image of the compact set of all $(\lambda, s_1, \dots, s_{n+1})$ with $\lambda_i \ge 0$, $\sum \lambda_i = 1$ and $s_i \in S$ under a continuous map. So $H$ is compact (@thm:mcont-compact-image).

If $0 \in H$, then 2 holds. If $0 \notin H$, let $y$ be a point of $H$ with the least norm. For $s \in S$ and $0 < t \le 1$ the point $y + t(s - y)$ is in $H$, so $|y|^2 \le |y + t(s - y)|^2 = |y|^2 + 2t \, y \cdot (s - y) + t^2 |s - y|^2$. We divide by $t$ and let $t \to 0$. This gives $y \cdot s \ge |y|^2 > 0$, which is 1.
:::

::: proposition prop:chba-certificate (A finite certificate) {lean="none: Mathlib has no criterion for best uniform approximation; the proof comes with the Lean file of the volume"}
Let $V \subseteq C(K)$ be a linear space of dimension $n \ge 1$, let $f \in C(K)$ with $f \notin V$, and let $p \in V$. Let $e = f - p$ and $d = \lVert e \rVert$. Then $p$ is a best approximation if and only if there are $k \le n + 1$ different points $x_1, \dots, x_k$ with $|e(x_i)| = d$ and numbers $\lambda_i > 0$ with $\sum_{i=1}^k \lambda_i = 1$ and
$$ \sum_{i=1}^k \lambda_i \, \operatorname{sgn} e(x_i) \, v(x_i) = 0 \qquad \text{for all } v \in V . $$ {#eq:chba-certificate}
If $V$ is a Haar space, then $k = n + 1$.
:::

::: proof
Suppose that such points exist. For $u \in V$ we use @eq:chba-certificate for $v = p - u$ and get
$$ d = \sum_{i=1}^k \lambda_i \operatorname{sgn} e(x_i) \, e(x_i) = \sum_{i=1}^k \lambda_i \operatorname{sgn} e(x_i) \, (f - u)(x_i) \le \lVert f - u \rVert . $$
So $p$ is best. For the converse, let $v_1, \dots, v_n$ be a basis of $V$, and let $S$ be the set of the vectors $e(x) \, (v_1(x), \dots, v_n(x))$ with $x \in E$, where $E = \{ |e| = d \}$. As the image of a compact set, $S$ is compact. If @lem:chba-hull gave a $y$ with $y \cdot s > 0$ on $S$, then $q = \sum_j y_j v_j$ would have $eq > 0$ on $E$, against @thm:chba-kolmogorov. So 0 is a convex combination of $k \le n + 1$ points of $S$, with $\lambda_i > 0$. This is @eq:chba-certificate, multiplied by $d > 0$.

Let $V$ be a Haar space, and suppose $k \le n$. By @lem:chba-interpolation there is a $v \in V$ with $v(x_i) = \operatorname{sgn} e(x_i)$ for all $i$. Then the sum in @eq:chba-certificate is $\sum \lambda_i = 1$, a contradiction.
:::

The points and the numbers are a certificate. Whoever has them can check with a finite computation that $p$ is best.

## Weights with alternate signs

Now let $K = [a, b]$, or let $K$ be a circle. We write a circle as $[0, 2\pi)$ and call the points $0 \le x_0 < x_1 < \dots < x_n < 2\pi$ in order. On the circle the arc from $x_n$ on to $x_0$ has no other $x_i$ in it.

::: lemma lem:chba-weights (Weights) {lean="none: Mathlib has the weights of Lagrange interpolation as Lagrange.nodalWeight for polynomials, but not for Haar spaces"}
Let $V$ be a Haar space of dimension $n$ on $K$, and let $x_0, \dots, x_n$ be different points. The real numbers $c_0, \dots, c_n$ with
$$ \sum_{i=0}^n c_i \, v(x_i) = 0 \qquad \text{for all } v \in V $$ {#eq:chba-weights}
form a space of dimension 1, and if they are not all 0, then none of them is 0. If $K$ is an interval or a circle and the points are in order, then $c_i c_{i+1} < 0$ for $0 \le i < n$.
:::

::: proof
The $n + 1$ linear maps $v \mapsto v(x_i)$ on the space $V$ of dimension $n$ are linearly dependent, so there is a nonzero solution $c$. If $c_j = 0$, take $v \in V$ with $v(x_i) = c_i$ for the $n$ indices $i \ne j$. Then @eq:chba-weights is $\sum c_i^2 = 0$, so $c = 0$. If $c$ and $c'$ are two nonzero solutions, then $c_0' c - c_0 c'$ is a solution whose first entry is 0. So it is 0, and the dimension is 1.

Now let the points be in order and $0 \le i < n$. By @lem:chba-interpolation there is a $v \in V$ with $v(x_i) = 1$ and $v(x_j) = 0$ for the $n - 1$ indices $j$ different from $i$ and $i + 1$. These are all zeros of $v$. So $v$ has no zero between $x_i$ and $x_{i+1}$, and $v(x_{i+1}) > 0$ by the intermediate value theorem (@thm:intermediate-value). From $c_i v(x_i) + c_{i+1} v(x_{i+1}) = 0$ we get $c_i c_{i+1} < 0$.
:::

For polynomials of degree at most $n - 1$ the weights are $c_i = \prod_{j \ne i} (x_i - x_j)^{-1}$. Indeed, $\sum c_i v(x_i)$ is the coefficient of $x^n$ in the interpolation polynomial of $v$ at the $n + 1$ points (@prop:dual-lagrange), and this polynomial is $v$ itself. The signs alternate, as the lemma says.

On a circle the lemma also holds for the pair $x_n$, $x_0$, for $n \ge 2$, with the same proof. So the signs alternate around the whole circle, and the number $n + 1$ of the points is even. A Haar space on a circle has an odd dimension.

::: proposition prop:chba-lower-bound (Lower bound) {lean="none: Mathlib has no lower bound of de la Vallée Poussin; the proof comes with the Lean file of the volume"}
Let $V$ be a Haar space of dimension $n$ on $[a, b]$ or on a circle, let $f \in C(K)$ and $q \in V$. Suppose that $f - q$ is not 0 at the points $x_0 < \dots < x_n$ and has alternate signs there. With the weights $c_i$ of @eq:chba-weights,
$$ \min_i |f(x_i) - q(x_i)| \le \frac{\sum_i |c_i| \, |f(x_i) - q(x_i)|}{\sum_i |c_i|} = \frac{\big| \sum_i c_i f(x_i) \big|}{\sum_i |c_i|} \le \operatorname{dist}(f, V) . $$ {#eq:chba-lower-bound}
The last inequality holds for all points, also without a $q$.
:::

::: proof
The first expression is at most the second, since the second is a mean. By @lem:chba-weights the numbers $c_i (f - q)(x_i)$ have all the same sign, so $\sum |c_i| |(f - q)(x_i)| = |\sum c_i (f - q)(x_i)|$, and this is $|\sum c_i f(x_i)|$ by @eq:chba-weights. In the same way, for each $u \in V$,
$$ \Big| \sum_i c_i f(x_i) \Big| = \Big| \sum_i c_i (f - u)(x_i) \Big| \le \lVert f - u \rVert \sum_i |c_i| . $$
:::

::: example ex:chba-rounded (A rounded polynomial)
Let $q(x) = 0.99 + 1.13 x + 0.554 x^2$. At the points $-1$, $-0.44$, $0.56$, $1$ the error $e^x - q(x)$ is $-0.046121$, $0.043982$, $-0.045862$, $0.044282$. The signs alternate, so $E_2(e^x) \ge 0.04398$. The weights $|c_i|$, divided by their sum, are $0.141026$, $0.305556$, $0.358974$, $0.194444$, and the mean is $0.0450167$. The largest error of $q$ on $[-1, 1]$ is $0.0461206$, at $-1$. So four values of the exponential function show that
$$ 0.0450167 \le E_2(e^x) \le 0.0461206 . $$
The true value is $0.0450174$. The mean is much closer to it than the minimum.
:::

## The alternation theorem

::: theorem thm:chba-alternation (Alternation) {lean="none: Mathlib has no alternation theorem; the proof comes with the Lean file of the volume"}
Let $V$ be a Haar space of dimension $n$ on $K$, where $K$ is $[a, b]$ or a circle. Let $f \in C(K)$ with $f \notin V$, and let $p \in V$. Then $p$ is the best approximation of $f$ if and only if there are points $x_0 < x_1 < \dots < x_n$ in $K$ and a sign $\sigma \in \{1, -1\}$ with
$$ f(x_i) - p(x_i) = \sigma \, (-1)^i \, \lVert f - p \rVert \qquad (0 \le i \le n) . $$ {#eq:chba-alternation}
:::

::: proof
If the points exist, then @prop:chba-lower-bound with $q = p$ gives $\lVert f - p \rVert \le \operatorname{dist}(f, V)$. So $p$ is best. Now let $p$ be best. By @prop:chba-certificate there are $n + 1$ points with $|e(x_i)| = \lVert e \rVert$ for $e = f - p$, and numbers $\lambda_i > 0$, such that $c_i = \lambda_i \operatorname{sgn} e(x_i)$ solves @eq:chba-weights. We number the points in order. By @lem:chba-weights the signs of the $c_i$ alternate, so the signs of $e(x_i)$ do.
:::

This is the **alternation theorem for Haar spaces**. For $V = \mathcal{P}_n$ it has $n + 2$ points and is the theorem of N3. Points as in @eq:chba-alternation are called an *alternation* of $p$. For the trigonometric polynomials of degree at most $m$ an alternation has $2m + 2$ points. @fig:chba-alternation shows an alternation for $V = \mathcal{P}_5$.

::: figure fig:chba-alternation {fig=n23-chba-alternation width=0.9}
The error of the best polynomial of degree 5 for $e^x$ on $[-1, 1]$. It takes the values $\pm 4.5206 \cdot 10^{-5}$ with alternate signs at seven points: $-1$, $-0.8602$, $-0.4824$, $0.0237$, $0.5179$, $0.8720$ and $1$.
:::

For polynomials there is a direct picture of the theorem. Suppose that the extreme values of the error change their sign only $m \le n$ times, with the changes at $z_1 < \dots < z_m$. Then $q(x) = \pm (z_1 - x) \cdots (z_m - x)$ is in $\mathcal{P}_n$ and has the sign of the error at all extreme points. So the error is not yet the smallest. Only with $n + 1$ changes of sign the degree of $q$ is too large.

::: example ex:chba-exponential-space (A best approximation that is no polynomial)
Let $V$ be the span of $1$ and $e^x$ on $[0, 1]$, a Haar space of dimension 2, and let $f(x) = x$. The error $g(x) = x - \alpha - \beta e^x$ with $\beta > 0$ is concave. We look for three points $0$, $t$, $1$ with the signs $-$, $+$, $-$. From $g(0) = g(1)$ we get $\beta = \frac{1}{e - 1}$, and $g'(t) = 0$ gives $t = \ln(e - 1) = 0.541325$. The condition $g(t) = -g(0)$ then gives $\alpha = \frac12 (t - 1 - \beta) = -0.520326$ and
$$ \operatorname{dist}(x, V) = \tfrac12 \Big( \ln (e - 1) - 1 + \frac{1}{e - 1} \Big) = 0.0616508 . $$
By @thm:chba-alternation this is the best approximation, and by @thm:chba-haar it is the only one.
:::

::: check chk:chba-alternation
1. The error of a polynomial of degree 3 has its largest absolute value $0.1$ at five points, with the signs $+$, $-$, $-$, $+$, $-$. Is the polynomial the best one of degree 3?
2. Let $f(\theta) = \cos 3\theta$ on the circle. What is its best approximation by trigonometric polynomials of degree at most 2, and what is the alternation?
3. Which points and numbers $\lambda_i$ certify that $\lambda x$ with $0 < \lambda < 2$ is a best approximation of 1 on $[0, 1]$?
:::
