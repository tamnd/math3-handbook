---
title: Haar spaces and uniqueness
---

## Existence, and many best approximations

Let $V$ be a linear subspace of $C(K)$ of finite dimension, and let $f \in C(K)$. A [[best-uniform-approximation|best approximation]] of $f$ in $V$ is a $p \in V$ with $\lVert f - p \rVert = \operatorname{dist}(f, V)$.

::: proposition prop:chba-existence (Existence) {lean="none: Mathlib has the distance to a set as Metric.infDist and compact closed balls in finite dimension; the statement comes with the Lean file of the volume"}
Each $f \in C(K)$ has a best approximation in $V$.
:::

::: proof
The ball $B = \{ v \in V : \lVert v \rVert \le 2 \lVert f \rVert \}$ is closed and bounded in $V$, so it is compact (@cor:nsp-finite-dim). The continuous function $v \mapsto \lVert f - v \rVert$ has a least value on $B$ (@thm:mcont-extreme-value). If $v \in V$ is not in $B$, then $\lVert f - v \rVert \ge \lVert v \rVert - \lVert f \rVert > \lVert f \rVert = \lVert f - 0 \rVert$, so $v$ is worse than $0 \in B$.
:::

::: example ex:chba-many (The multiples of $x$)
Let $K = [0, 1]$, let $V = \{ \lambda x : \lambda \in \mathbb{R} \}$ and $f = 1$. At $x = 0$ each function of $V$ is 0, so $\lVert 1 - \lambda x \rVert \ge 1$ for all $\lambda$. For $0 \le \lambda \le 2$ we have $|1 - \lambda x| \le 1$ on $[0, 1]$. So the distance is 1, and all functions $\lambda x$ with $0 \le \lambda \le 2$ are best approximations. The left part of @fig:chba-haar shows four of them.
:::

The space has dimension 1, and its functions have a zero. This is the reason, as we will see. A nonzero constant has no zero, and the best constant is unique: it is the mean of the largest and the least value of $f$.

::: definition def:chba-haar-space (Haar space) {lean="none: Mathlib has no Haar spaces of functions; the definition comes with the Lean file of the volume"}
Let $V \subseteq C(K)$ be a linear space of dimension $n \ge 1$, and let $K$ have at least $n$ points. $V$ is a **Haar space** if each $v \in V$ with $v \ne 0$ has at most $n - 1$ zeros in $K$.
:::

::: example ex:chba-haar-spaces (Three Haar spaces)
1. The space $\mathcal{P}_{n-1}$ on an interval $[a, b]$, or on a compact set $K \subseteq \mathbb{R}$ with at least $n$ points. A nonzero polynomial of degree at most $n - 1$ has at most $n - 1$ zeros.
2. The real [[trigonometric-polynomial|trigonometric polynomials]] of degree at most $m$ on the circle, that is, for $\theta$ modulo $2\pi$. The dimension is $2m + 1$, and @exr:chba-trigonometric shows that there are at most $2m$ zeros.
3. The sums $\sum_{i=1}^n a_i e^{\lambda_i x}$ on $[a, b]$ with fixed different real numbers $\lambda_1, \dots, \lambda_n$ (@exr:chba-exponentials).
:::

A Haar space is a space in which interpolation always works.

::: lemma lem:chba-interpolation (Interpolation) {lean="none: Mathlib has Lagrange interpolation for polynomials as Lagrange.interpolate, but not for Haar spaces"}
Let $V$ be a Haar space of dimension $n$ on $K$. Let $x_1, \dots, x_k$ be $k \le n$ different points of $K$, and let $y_1, \dots, y_k$ be real numbers. Then there is a $v \in V$ with $v(x_i) = y_i$ for all $i$. For $k = n$ there is exactly one.
:::

::: proof
Add points so that $k = n$. The linear map $V \to \mathbb{R}^n$, $v \mapsto (v(x_1), \dots, v(x_n))$, is injective, since a function in its kernel has $n$ zeros. The two spaces have the same dimension, so the map is bijective.
:::

## Haar's theorem

We need one more tool. If a function $v$ has the sign of the error wherever the error is extreme, then a small multiple of $v$ makes the error smaller.

::: lemma lem:chba-descent (A step down) {lean="none: Mathlib has the extreme value theorem as IsCompact.exists_isMaxOn; the lemma comes with the Lean file of the volume"}
Let $e \in C(K)$ with $\lVert e \rVert = d > 0$, and let $E = \{ x \in K : |e(x)| = d \}$. If $v \in C(K)$ and $e(x) v(x) > 0$ for all $x \in E$, then $\lVert e - tv \rVert < d$ for all small $t > 0$.
:::

::: proof
$E$ is compact and nonempty, so $e v \ge 2\eta$ on $E$ for some $\eta > 0$. The set $K' = \{ x \in K : e(x) v(x) \le \eta \}$ is compact and does not meet $E$. If $K'$ is nonempty, let $d'$ be the maximum of $|e|$ on $K'$. Then $d' < d$, and for $0 < t < (d - d')/(\lVert v \rVert + 1)$ we have $|e - tv| \le d' + t \lVert v \rVert < d$ on $K'$. For $x \notin K'$ and $0 < t < \eta/\lVert v \rVert^2$,
$$ (e - tv)^2 = e^2 - 2t \, ev + t^2 v^2 \le d^2 - 2t\eta + t^2 \lVert v \rVert^2 < d^2 . $$
So $|e - tv| < d$ at each point of $K$, and the maximum is less than $d$.
:::

::: theorem thm:chba-haar (Haar) {lean="none: Mathlib has no theorem on the uniqueness of best uniform approximations; the proof comes with the Lean file of the volume"}
Let $V \subseteq C(K)$ be a linear space of dimension $n \ge 1$, and let $K$ have at least $n$ points. Then $V$ is a Haar space if and only if every $f \in C(K)$ has exactly one best approximation in $V$.
:::

*Plan of the proof.* If a Haar space had two best approximations $p$ and $q$, then their mean would be a best one too, and $p = q$ would hold where its error is extreme. By interpolation there are at least $n + 1$ such points, too many zeros for $p - q$. In the other direction, a function $v$ with $n$ zeros gives a linear relation between the values of the functions of $V$ at these zeros. We build an $f$ that this relation keeps at the distance 1 from $V$, and that leaves room for small multiples of $v$.

::: proof
*A Haar space gives uniqueness.* Let $p$ and $q$ be best approximations of $f$, and let $d = \operatorname{dist}(f, V)$. If $d = 0$, then $p = f = q$. Let $d > 0$, let $m = \frac12 (p + q)$ and $e = f - m$. Then $|e| \le \frac12 |f - p| + \frac12 |f - q| \le d$, so $m$ is a best approximation. Let $E = \{ |e| = d \}$. For $x \in E$ the two inequalities are equalities. So $f(x) - p(x)$ and $f(x) - q(x)$ both have the absolute value $d$ and the same sign, and $p(x) = q(x)$.

The set $E$ has at least $n + 1$ points. Suppose that it has only $k \le n$ points. By @lem:chba-interpolation there is a $v \in V$ with $v = e$ on $E$. Then $ev = d^2 > 0$ on $E$, and by @lem:chba-descent some function $m + tv \in V$ is closer to $f$ than $m$. This is a contradiction.

So $p - q$ has at least $n + 1$ zeros, and $p = q$.

*Without the Haar condition uniqueness fails.* Suppose that some $v \in V$ with $v \ne 0$ has $n$ different zeros $x_1, \dots, x_n$, and let $\lVert v \rVert = 1$. The $n$ linear maps $u \mapsto u(x_i)$ on $V$ all vanish at $v \ne 0$, so they do not span the dual space of $V$, which has dimension $n$. So they are linearly dependent: there are real numbers $c_1, \dots, c_n$, not all 0, with
$$ \sum_{i=1}^n c_i \, u(x_i) = 0 \qquad \text{for all } u \in V . $$ {#eq:chba-dependence}
Choose $g \in C(K)$ with $\lVert g \rVert \le 1$ and $g(x_i) = \operatorname{sgn} c_i$ for all $i$. For example, let $\delta$ be the smallest distance between two of the points $x_i$, or $\delta = 1$ for $n = 1$. With the metric $\rho$ of $K$, take $g(x) = \sum_i \operatorname{sgn}(c_i) \max\big( 0, 1 - 2\rho(x, x_i)/\delta \big)$. At each $x$ at most one term is not 0. Now let
$$ f = g \, (1 - |v|) , \qquad \text{so} \quad f(x_i) = \operatorname{sgn} c_i . $$

The distance from $f$ to $V$ is at least 1. If $\lVert f - u \rVert < 1$ for a $u \in V$, then $|\operatorname{sgn} c_i - u(x_i)| < 1$, so $c_i u(x_i) > 0$ for each $i$ with $c_i \ne 0$. This contradicts @eq:chba-dependence. On the other hand, for $-1 \le \lambda \le 1$,
$$ |f - \lambda v| \le |g| \, (1 - |v|) + |\lambda| \, |v| \le 1 - |v| + |v| = 1 . $$
So all functions $\lambda v$ with $|\lambda| \le 1$ are best approximations of $f$.
:::

::: figure fig:chba-haar {fig=n23-chba-haar width=1}
Two spaces with more than one best approximation. (a) The function 1 (solid) and the multiples $\lambda x$ for $\lambda = 0.5, 1, 1.5, 2$ (dashed). Each has the error 1 at $x = 0$ and no larger one. (b) The function $f = \sin \pi x \, (1 - |\cos \pi x|)$ (solid) and its best approximations $\pm \cos \pi x$ from the span of 1 and $\cos \pi x$ (dashed). The errors at the marked points $\pm\frac12$ are $\pm 1$ for each function of the span between them.
:::

::: example ex:chba-cosine (A space of dimension 2)
Let $K = [-1, 1]$ and let $V$ be the span of $1$ and $\cos \pi x$. The function $v = \cos \pi x$ has the two zeros $\pm \frac12$, so $V$ is not a Haar space. Each $u \in V$ is even, so @eq:chba-dependence is $u(\frac12) - u(-\frac12) = 0$. With $g = \sin \pi x$ the proof gives $f = \sin \pi x \, (1 - |\cos \pi x|)$. All functions $\lambda \cos \pi x$ with $|\lambda| \le 1$ are best approximations of $f$, with the distance 1. The right part of @fig:chba-haar shows two of them.
:::

::: pitfall pit:chba-one-function (One function is not enough)
Haar's theorem is about all $f \in C(K)$. A space that is not a Haar space can still have exactly one best approximation for many $f$. In @ex:chba-many take $f(x) = x^2$. Then $|x^2 - \lambda x|$ has the values $\frac{\lambda^2}{4}$ at $\frac\lambda2$ and $1 - \lambda$ at 1, and exactly one $\lambda$, namely $2(\sqrt2 - 1)$, makes the larger one as small as possible.
:::

## Where Haar spaces live

The three examples live on an interval or on a circle. This is no accident. If $n \ge 2$ and $C(K)$ has a Haar space of dimension $n$, then $K$ is homeomorphic to a subset of a circle. If $n$ is even, the subset is not the whole circle. Mairhuber proved this for compact subsets of $\mathbb{R}^m$ [@mairhuber1956], and Curtis for all compact Hausdorff spaces [@curtis1959, Section 6]. We state the theorem and do not use it. So on a square or on a disc there is no Haar space of dimension 2 or more, and best approximation by polynomials in two variables is not unique for some $f$. @exr:chba-disc proves this for the disc and dimension 2.

So from now on $K$ is an interval $[a, b]$ or a circle when we speak about signs that alternate.

::: check chk:chba-haar
1. Is the span of $x$ and $x^2$ a Haar space on $[0, 1]$? And on $[1, 2]$?
2. Let $K$ have exactly $n$ points. Which subspaces of $C(K)$ of dimension $n$ are Haar spaces, and what is the distance from $f$ to them?
3. Where does the proof of uniqueness use that $V$ is a linear space?
:::
