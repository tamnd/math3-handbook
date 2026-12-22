---
title: Analytic functions
---

N1 called a real function [[analytic-function]] at a point when it is the sum of a power series near the point (@def:analytic-at). The same definition for a complex variable gives the class of functions that the rest of this volume studies.

::: definition def:cps-analytic (Analytic functions)
Let $U \subseteq \mathbb{C}$ be open. A function $f : U \to \mathbb{C}$ is **analytic** at $c \in U$ when there are $r > 0$ and complex numbers $a_n$ with
$$ f(z) = \sum_{n=0}^{\infty} a_n (z - c)^n \qquad \text{for } |z - c| < r . $$
It is an **analytic function of a complex variable** on $U$ when it is analytic at each point of $U$.
:::

::: lean def:cps-analytic
:::

By @prop:cps-coefficients the coefficients at $c$ are $a_n = f^{(n)}(c)/n!$, so the series at each point is the Taylor series of $f$ there.

## Moving the centre

The proof of the next theorem expands each power $(z - c)^n$ about the new centre and adds the terms in another order.

::: lemma lem:cps-double-series (Double series)
Let $u_{n,k}$ be complex numbers for $n, k \ge 0$ with $\sum_n \sum_k |u_{n,k}| < \infty$. Then all the inner sums below converge absolutely, and
$$ \sum_{n=0}^{\infty} \sum_{k=0}^{\infty} u_{n,k} = \sum_{k=0}^{\infty} \sum_{n=0}^{\infty} u_{n,k} . $$
:::

::: proof
For terms $|u_{n,k}| \ge 0$ each iterated sum equals the supremum $S$ of the finite sums $\sum_{(n,k) \in F} |u_{n,k}|$ over finite sets $F$. Let $A$ and $B$ be the left and the right side, and let $\varepsilon > 0$. Choose a finite set $F$ with $\sum_{F} |u_{n,k}| > S - \varepsilon$. Then $A - \sum_F u_{n,k}$ is the iterated sum of the terms outside $F$, so its modulus is at most $S - \sum_F |u_{n,k}| < \varepsilon$. The same holds for $B$, so $|A - B| < 2\varepsilon$, and $A = B$.
:::

::: lean lem:cps-double-series
:::

::: theorem thm:cps-recentering (A power series is analytic in its disc)
Let $f(z) = \sum_{n=0}^{\infty} a_n (z - c)^n$ have the radius $R > 0$, and let $|b - c| = r < R$. Then
$$ f(z) = \sum_{k=0}^{\infty} b_k (z - b)^k \quad \text{for } |z - b| < R - r , \qquad b_k = \sum_{n=k}^{\infty} \binom{n}{k} a_n (b - c)^{n-k} = \frac{f^{(k)}(b)}{k!} . $$ {#eq:cps-recentering}
So $f$ is analytic on its disc of convergence.
:::

::: proof
Let $|z - b| = s < R - r$. The binomial formula gives
$$ a_n (z - c)^n = a_n \big( (z - b) + (b - c) \big)^n = \sum_{k=0}^{n} \binom{n}{k} a_n (b - c)^{n-k} (z - b)^k . $$
Put $u_{n,k} = \binom{n}{k} a_n (b - c)^{n-k} (z - b)^k$ for $k \le n$ and $u_{n,k} = 0$ for $k > n$. Then
$$ \sum_n \sum_k |u_{n,k}| = \sum_n |a_n| (r + s)^n < \infty , $$
since $r + s < R$ and the series converges absolutely inside its disc (@thm:cps-cauchy-hadamard). By @lem:cps-double-series we may sum over $n$ first, which gives $f(z) = \sum_k b_k (z - b)^k$. The series for $b_k$ converges absolutely, as part of the double series. The new series has a radius of at least $R - r$, so @prop:cps-coefficients gives $b_k = f^{(k)}(b)/k!$.
:::

::: lean thm:cps-recentering
:::

The true radius about $b$ can be larger than $R - r$. @fig:cps-recentering shows the case $f(z) = 1/(1 - z)$, with $c = 0$, $R = 1$ and $b = -1/2$. Here
$$ \frac{1}{1 - z} = \frac{1}{\frac32 - (z + \frac12)} = \sum_{k=0}^{\infty} \left( \frac23 \right)^{k+1} \left( z + \frac12 \right)^k , $$
with the radius $3/2$, while the theorem promises only $1/2$.

::: figure fig:cps-recentering {fig=n5-cps-recentering width=0.65}
The disc of convergence $|z| < 1$ of $\sum z^n = 1/(1 - z)$, the disc $|z + \frac12| < \frac12$ that @thm:cps-recentering promises about $b = -\frac12$, and the true disc $|z + \frac12| < \frac32$ of the series about $b$. The unit circle and the large circle pass through the pole $1$, and the small circle touches the unit circle at $-1$.
:::

## Sums, products and quotients

::: proposition prop:cps-analytic-operations (Operations on analytic functions)
Let $f$ and $g$ be analytic at $c$. Then $f + g$ and $f g$ are analytic at $c$. If $g(c) \ne 0$, then $1/g$ and $f/g$ are analytic at $c$.
:::

::: proof
Take series for $f$ and $g$ on a common disc $|z - c| < r$. Their sum is a series for $f + g$, and their Cauchy product is a series for $f g$ (@thm:cauchy-product).

For the quotient, let $g(z) = \sum b_n (z - c)^n$ with $b_0 = g(c) \ne 0$, and write $g = b_0 (1 - u)$, $u(z) = -\sum_{n \ge 1} (b_n / b_0) (z - c)^n$. Let $v(t) = \sum_{n \ge 1} |b_n / b_0| t^n$, and choose $\rho > 0$ with $v(\rho) < 1$. For $|z - c| < \rho$ we have $|u(z)| < 1$, and
$$ \frac{1}{g(z)} = \frac{1}{b_0} \sum_{m=0}^{\infty} u(z)^m . $$
Each $u^m$ is a power series whose coefficients have moduli at most those of $v^m$. Since $\sum_m v(|z - c|)^m < \infty$, @lem:cps-double-series lets us collect the powers of $z - c$, which gives a power series for $1/g$. Then $f/g = f \cdot (1/g)$.
:::

::: lean prop:cps-analytic-operations
:::

So rational functions are analytic where the denominator is not $0$, and $e^z$, $\sin z$ and $\cos z$ are analytic on $\mathbb{C}$ by @thm:cps-recentering.

::: example ex:cps-log-analytic (The principal logarithm is analytic)
Let $c$ lie in the slit plane $\mathbb{C}^-$. For $|z - c| < |c|$ put
$$ F(z) = \operatorname{Log} c + \sum_{n=1}^{\infty} \frac{(-1)^{n-1}}{n c^n} (z - c)^n . $$
By @thm:cps-holomorphic and the geometric series, $F'(z) = 1/z$. Let $D$ be the disc about $c$ whose radius is the distance from $c$ to the cut $(-\infty, 0]$. It is convex and lies in $\mathbb{C}^-$. On $D$ the function $F - \operatorname{Log}$ has the derivative $0$ and vanishes at $c$, so $F = \operatorname{Log}$ on $D$ (@thm:hol-zero-derivative). So $\operatorname{Log}$ is analytic on the slit plane.
:::

::: corollary cor:cps-analytic-holomorphic (Analytic functions are holomorphic)
An analytic function on an open set $U$ is holomorphic on $U$, and all its derivatives are analytic on $U$. At each $c \in U$ its power series is its Taylor series $\sum_n f^{(n)}(c) (z - c)^n / n!$.
:::

::: proof
By @thm:cps-holomorphic, $f$ is complex differentiable at each $c \in U$, and $f'$ is the derived series near $c$, again a power series about $c$. Induction and @prop:cps-coefficients give the rest.
:::

::: lean cor:cps-analytic-holomorphic
:::

Chapter 4 proves the converse. On the real line the converse fails (@pit:cps-real-series).

::: check chk:cps-analytic
1. Expand $1/(1 - z)$ about $b = i$ and find the radius of the new series.
2. Use @eq:cps-recentering to find the series of $e^z$ about a point $b$.
3. Is $1/(1 + z^2)$ analytic on $\mathbb{C} \setminus \{i, -i\}$? Why?
:::
