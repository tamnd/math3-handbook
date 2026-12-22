---
title: The z-transform
---

The two series of Section 5.1 converge on different parts of the plane. We now give each signal its own part.

## Definition

::: definition def:ztrf-z-transform (z-transform, region of convergence)
Let $x$ be a signal. Its **z-transform** is
$$ X(z) = \sum_{n \in \mathbb{Z}} x[n]\, z^{-n} , $$ {#eq:ztrf-transform}
defined at each $z \in \mathbb{C} \setminus \{0\}$ at which the sum converges absolutely. The **region of convergence** of $x$ is the largest open subset of $\mathbb{C} \setminus \{0\}$ on which it converges absolutely.
:::

For the finite signal $x = (3, 0, 1)$ at the times $-1, 0, 1$ the transform is $X(z) = 3z + \frac1z$, and the region is $\mathbb{C} \setminus \{0\}$. Every finite signal has this region. Delays give the powers of $\frac1z$, and samples before the time $0$ give the powers of $z$.

On the unit circle, $X(e^{i\omega}) = \sum_n x[n] e^{-in\omega} = \hat x(\omega)$. So the transform $\hat x$ of @def:ltis-frequency-response is the z-transform on the unit circle. Put $z = \rho e^{i\omega}$ to see the rest: $X(\rho e^{i\omega})$ is the transform $\hat x$ of the signal $x[n] \rho^{-n}$. The factor $\rho^{-n}$ damps the future for $\rho > 1$ and the past for $\rho < 1$.

Absolute convergence at $z$ depends only on $\lvert z \rvert$. So the region is a union of circles around $0$. Two numbers describe it:
$$ r = \limsup_{n \to \infty} \lvert x[n] \rvert^{1/n} , \qquad \frac1R = \limsup_{n \to \infty} \lvert x[-n] \rvert^{1/n} , $$ {#eq:ztrf-radii}
with $r, R \in [0, \infty]$. The first number measures the growth of the future, and the second the growth of the past.

::: proposition prop:ztrf-region (The region is an annulus)
Let $x$ be a signal, and let $r$ and $R$ be the numbers of @eq:ztrf-radii.

(a) The sum @eq:ztrf-transform converges absolutely for $r < \lvert z \rvert < R$. It does not converge absolutely for $0 < \lvert z \rvert < r$, and not for $\lvert z \rvert > R$.

(b) If $r < R$, the region of convergence is the annulus $r < \lvert z \rvert < R$. On it $X$ is holomorphic, and @eq:ztrf-transform is its Laurent series around $0$. If $r \ge R$, the region is empty.

(c) If two signals have the same z-transform on a common annulus $r' < \lvert z \rvert < R'$ inside both regions, they are equal.
:::

::: proof
(a) The sum over $n \ge 0$ is a power series in $\frac1z$ with the coefficients $x[n]$. By the Cauchy-Hadamard formula (@thm:cps-cauchy-hadamard) it converges absolutely for $\lvert \frac1z \rvert < \frac1r$, and its terms do not tend to $0$ for $\lvert \frac1z \rvert > \frac1r$. The sum over $n < 0$ is a power series in $z$ with the coefficients $x[-n]$. It converges absolutely for $\lvert z \rvert < R$, and its terms do not tend to $0$ for $\lvert z \rvert > R$.

(b) For $r < R$ the region contains the open annulus by (a). By (a) again, any other point of it has $\lvert z \rvert = r$ or $\lvert z \rvert = R$. An open set with such a point also contains points with a smaller and with a larger modulus, and one of them is excluded by (a). The two power series are holomorphic, so $X$ is. For $r \ge R$ the sum converges absolutely at most for $\lvert z \rvert = r = R$, and a subset of a circle has no open part.

(c) The Laurent series of a function on an annulus is unique (@prop:laur-uniqueness).
:::

The proposition says nothing about the circles $\lvert z \rvert = r$ and $\lvert z \rvert = R$ of the boundary, and nothing is true in general. The signals $x[n] = 1$ and $x[n] = \frac{1}{(n+1)^2}$ for $n \ge 0$, with $x[n] = 0$ for $n < 0$, both have the region $\lvert z \rvert > 1$. On the circle $\lvert z \rvert = 1$ the first sum never converges, and the second converges absolutely everywhere.

An empty region is possible too. The constant signal $x[n] = 1$ for all $n$ has $r = R = 1$, and its sum converges for no $z$. The signal $\frac{1}{1 + n^2}$ also has $r = R = 1$. Its sum converges absolutely on the unit circle and nowhere else, so it has a transform $\hat x$, but no annulus. And for $x[n] = 2^{n^2}$ both conditions fail, since $r = \infty$ and $R = 0$. The z-transform is a tool for signals that grow at most like a power $\rho^n$ into the future, and that decay at least like the same kind of power into the past.

## One formula, two signals

::: example ex:ztrf-two-sequences (Two sequences with one formula)
Let $a \ne 0$. The signal $u[n] = a^n$ for $n \ge 0$ and $u[n] = 0$ for $n < 0$ has
$$ U(z) = \sum_{n \ge 0} \Big( \frac az \Big)^n = \frac{1}{1 - a/z} \qquad (\lvert z \rvert > \lvert a \rvert) . $$
The signal $v[n] = -a^n$ for $n < 0$ and $v[n] = 0$ for $n \ge 0$ has
$$ V(z) = -\sum_{m \ge 1} \Big( \frac za \Big)^m = -\frac{z/a}{1 - z/a} = \frac{1}{1 - a/z} \qquad (\lvert z \rvert < \lvert a \rvert) . $$
The formula is the same, and the regions are the outside and the inside of the circle through $a$. For $a = 0.7$ the signal $u$ decays and lies in $\ell^1$, and $v$ grows toward the past. For $a = 1.5$ the two change roles.
:::

So a z-transform is a formula together with an annulus. When only the formula is given, look for the poles. The function $X$ is holomorphic on the region, so no pole lies there. A rational function therefore has one signal for each annulus between two neighboring circles through its poles. See @fig:ztrf-regions for the sum of two such signals.

::: figure fig:ztrf-regions {fig=c6-ztrf-regions width=1}
Three signals (top) and their regions of convergence (bottom, gray), with the unit circle dashed and the poles as crosses. (a) $0.7^n$ for $n \ge 0$ has the region outside the circle through $0.7$. (b) $-1.5^n$ for $n < 0$ has the region inside the circle through $1.5$. (c) The sum of the two has the annulus between the circles. All three regions contain the unit circle, and all three signals lie in $\ell^1$.
:::

If the region contains the unit circle, then $x \in \ell^1$. The converse needs care, because $\frac{1}{1+n^2}$ is in $\ell^1$ and has an empty region. For the rational transforms of Section 5.3 the two properties are the same.

## Rules

::: proposition prop:ztrf-rules (Rules for the z-transform)
Let $x$ and $y$ have the transforms $X$ and $Y$ with nonempty regions $A_x$ and $A_y$, and let $c \in \mathbb{C} \setminus \{0\}$.

(a) For $k \in \mathbb{Z}$ the shifted signal $S^k x$ has the transform $z^{-k} X(z)$ and the region $A_x$.

(b) The signal $c^n x[n]$ has the transform $X(z/c)$ and the region $\lvert c \rvert A_x$.

(c) The signal $n\, x[n]$ has the transform $-z X'(z)$ and the region $A_x$.

(d) The signal $\overline{x[-n]}$ has the transform $\overline{X(1/\bar z)}$, and its region is the set of the $z$ with $1/\bar z \in A_x$.

(e) If $A_x \cap A_y$ is not empty, then for $\alpha, \beta \in \mathbb{C}$ the signal $\alpha x + \beta y$ has the transform $\alpha X + \beta Y$, and its region contains $A_x \cap A_y$.

(f) If $A_x \cap A_y$ is not empty, then the sum $\sum_k x[k]\, y[n-k]$ converges absolutely for every $n$. The transform of $x * y$ is $X(z)\, Y(z)$, and its region contains $A_x \cap A_y$.
:::

::: proof
Part (a) is @exr:ztrf-shift. For (b), $\sum_n c^n x[n] z^{-n} = \sum_n x[n] (z/c)^{-n}$. For (d), put $m = -n$ in $\sum_n \overline{x[-n]} z^{-n} = \sum_m \overline{x[m] (1/\bar z)^{-m}}$. Part (e) adds two absolutely convergent sums.

(c) A Laurent series can be differentiated term by term on its annulus, so $-zX'(z) = \sum_n n\, x[n] z^{-n}$. Since $n^{1/n} \to 1$, the factor $n$ does not change the numbers $r$ and $R$ of @eq:ztrf-radii.

(f) Let $z \in A_x \cap A_y$. All terms being nonnegative, we may sum in any order:
$$ \sum_n \sum_k \lvert x[k]\, y[n-k] \rvert\, \lvert z \rvert^{-n} = \Big( \sum_k \lvert x[k] \rvert \lvert z \rvert^{-k} \Big) \Big( \sum_m \lvert y[m] \rvert \lvert z \rvert^{-m} \Big) < \infty . $$
So the inner sum is finite for each $n$, and the double sum $\sum_n \sum_k x[k]\, y[n-k]\, z^{-n}$ converges absolutely. Its value is $X(z) Y(z)$ by the same change of order without the bars.
:::

Part (a) explains the letter: a delay by one step is the multiplication by $z^{-1}$. Part (f) is the reason for the whole construction. It turns a convolution into a product, as @eq:ltis-transform does on the circle, but it also works for signals that grow.

The regions in (e) and (f) can be larger than the intersection. Let $x[n] = 2^n$ for $n \ge 0$, with the region $\lvert z \rvert > 2$, and let $y = \delta - 2S\delta$. Then $X(z) Y(z) = \frac{1}{1 - 2/z} \cdot \big( 1 - \frac2z \big) = 1$, so $x * y = \delta$, and its region is all of $\mathbb{C} \setminus \{0\}$. The zero of $Y$ has removed the pole of $X$. In the same way $x - x = 0$ has a larger region than $x$. The condition of a nonempty intersection is needed. For $x[n] = 1$ for $n \ge 0$ and $y[n] = 1$ for $n \le 0$ the sum $\sum_k x[k]\, y[n-k]$ is infinite.

## Back to the signal

::: theorem thm:ztrf-inversion (Inversion of the z-transform)
Let $x$ have a nonempty region of convergence $A$. Let $\rho$ be a radius with $\{ \lvert z \rvert = \rho \} \subset A$, and let the circle $\lvert z \rvert = \rho$ run once counterclockwise. Then for every $n \in \mathbb{Z}$
$$ x[n] = \frac{1}{2\pi i} \oint_{\lvert z \rvert = \rho} X(z)\, z^{n-1}\, dz . $$ {#eq:ztrf-inversion}
If $X$ extends to a function on an open set that contains the disc $\lvert z \rvert \le \rho$, holomorphic except at finitely many points, then
$$ x[n] = \sum_{\lvert p \rvert < \rho} \operatorname{Res}\big( X(z)\, z^{n-1},\, p \big) , $$ {#eq:ztrf-residues}
where the sum runs over the singular points $p$ of $X(z) z^{n-1}$ in the disc $\lvert z \rvert < \rho$, including $p = 0$ if it is one of them.
:::

::: proof
By @prop:ztrf-region, $X(z) = \sum_m x[-m]\, z^m$ is the Laurent series of $X$ on $A$. By @thm:laur-laurent its coefficient of $z^m$ is $\frac{1}{2\pi i} \oint X(z)\, z^{-m-1}\, dz$, and the circle may have any radius inside the region. Put $m = -n$. This is @eq:ztrf-inversion. The second formula is the residue theorem (@thm:res-residue-theorem) for the function $X(z)\, z^{n-1}$. The circle lies in $A$, so no singular point is on it.
:::

The circle must lie in the region. For $\frac{1}{1 - a/z}$ a circle outside $a$ gives the signal $u$ of @ex:ztrf-two-sequences, and a circle inside $a$ gives $v$. For $\rho = 1$ and $z = e^{i\omega}$ we have $dz = iz\, d\omega$, and @eq:ztrf-inversion is the inversion formula @eq:ltis-inversion of Chapter 1.

::: example ex:ztrf-inversion (A double pole)
Let $X(z) = \frac{1}{(1 - 0.5/z)^2} = \frac{z^2}{(z - 0.5)^2}$ on the region $\lvert z \rvert > 0.5$. For $n \ge -1$ the function $X(z) z^{n-1} = \frac{z^{n+1}}{(z - 0.5)^2}$ has one singular point in the disc $\lvert z \rvert < \rho$, a pole of order $2$ at $0.5$. By @prop:res-higher-pole its residue is the derivative of $z^{n+1}$ at $0.5$:
$$ x[n] = (n+1)\, 0.5^n \qquad (n \ge -1) . $$
For $n \le -2$ there is also a pole at $0$. Here it is easier to let $\rho \to \infty$ in @eq:ztrf-inversion. The integrand has the size at most $C \rho^{n-1}$ on a circle of length $2\pi\rho$, so the integral is at most $C' \rho^n$, which tends to $0$. So $x[n] = 0$ for $n < 0$. The first samples are $1, 1, 0.75, 0.5, 0.3125$.
:::

The last argument works for every signal whose region is the outside of a circle and whose transform stays bounded as $\lvert z \rvert \to \infty$. Such signals are causal. In the other direction, a signal with $x[n] = 0$ for $n < 0$ has $R = \infty$, and $X(z) \to x[0]$ as $\lvert z \rvert \to \infty$.

::: check chk:ztrf-transform
1. Find the transform and the region of $x[n] = 0.5^{\lvert n \rvert}$. Which two poles does it have?
2. The formula $\frac{1}{1 - 0.5/z} + \frac{1}{1 - 3/z}$ belongs to three signals. Name their regions. Which of them is in $\ell^1$?
3. Use @prop:ztrf-rules[(c)] to find the transform of $n\, a^n$ for $n \ge 0$.
:::
