---
title: Stirling's formula in the plane
---

## The logarithm of the gamma function

The product $n! = 1 \cdot 2 \cdots n$ becomes a sum if we take logarithms, and we can apply the formula to $\ln x$. We want more: the value of $\Gamma$ at each complex $z$ outside $(-\infty, 0]$, with an error bound. For this we need a logarithm of $\Gamma$ that is holomorphic. For $z$ in the slit plane let
$$ \operatorname{Log} \Gamma(z) = -\gamma z - \operatorname{Log} z + \sum_{k=1}^{\infty} \Big( \frac zk - \operatorname{Log} \Big( 1 + \frac zk \Big) \Big) . $$ {#eq:eums-log-gamma}
For $|w| \le \frac12$ the series of the logarithm (@prop:cps-log-series) gives $|w - \operatorname{Log}(1 + w)| \le |w|^2$. So for $|z| \le R$ and $k \ge 2R$ the term number $k$ is at most $R^2/k^2$, and the series converges locally uniformly. Its sum is holomorphic on the slit plane (@thm:cif-weierstrass) and real for $z > 0$. By @eq:gz-weierstrass its exponential is $\Gamma(z)$. For $z > 0$ it is therefore $\ln \Gamma(z)$.

This function is not the principal logarithm of the number $\Gamma(z)$. The imaginary part of $\operatorname{Log} \Gamma$ is continuous, and it leaves the interval $(-\pi, \pi]$. @ex:eums-critical-line has numbers.

The formula needs finite sums. By $\operatorname{Log}(1 + \frac zk) = \operatorname{Log}(z + k) - \ln k$ the two terms before the series in @eq:eums-log-gamma and the first $n$ terms of the series have together the sum
$$ -\gamma z - \operatorname{Log} z + z H_n + \ln n! - \sum_{k=1}^{n} \operatorname{Log}(z + k) . $$
Since $H_n - \gamma - \ln n \to 0$,
$$ \operatorname{Log} \Gamma(z) = \lim_{n \to \infty} \Big( z \ln n + \ln n! - \sum_{k=0}^{n} \operatorname{Log}(z + k) \Big) . $$ {#eq:eums-log-gamma-limit}

## The formula and its error

::: theorem thm:eums-stirling (Stirling's formula in the slit plane) {lean="none: Mathlib has Stirling's formula only for factorials"}
Let $z \in \mathbb{C} \setminus (-\infty, 0]$, let $\theta = \operatorname{Arg} z \in (-\pi, \pi)$, and let $m \ge 1$. Then
$$ \operatorname{Log} \Gamma(z) = \Big( z - \frac12 \Big) \operatorname{Log} z - z + \frac12 \ln 2\pi + \sum_{j=1}^{m-1} \frac{B_{2j}}{2j (2j - 1) z^{2j-1}} + R_m(z) , $$ {#eq:eums-stirling}
with
$$ R_m(z) = \frac{1}{2m} \int_0^\infty \frac{B_{2m} - \tilde B_{2m}(x)}{(z + x)^{2m}} \, dx , \qquad |R_m(z)| \le \frac{|B_{2m}|}{2m (2m - 1)} \cdot \frac{\sec^{2m}(\theta/2)}{|z|^{2m-1}} . $$ {#eq:eums-stirling-remainder}
For real $z > 0$, $R_m(z)$ lies between 0 and the first omitted term $\frac{B_{2m}}{2m(2m-1) z^{2m-1}}$.
:::

::: proof
The plan has three steps. We apply Euler-Maclaurin summation to the sum in @eq:eums-log-gamma-limit and let $n \to \infty$. Then we bound the remainder for real $z$ by its sign. Last we compare the remainder at $z$ with the one at $|z|$.

*Step 1: the formula.* Let $f(x) = \operatorname{Log}(z + x)$ for $x \ge 0$. The path $z + x$ stays in the slit plane. We have $f^{(j)}(x) = (-1)^{j-1} (j - 1)! \, (z + x)^{-j}$ for $j \ge 1$, and $w \operatorname{Log} w - w$ is a primitive of $\operatorname{Log} w$. So @eq:eums-even-form on $[0, n]$ gives
$$ \sum_{k=0}^{n} \operatorname{Log}(z + k) = I + \frac{\operatorname{Log} z + \operatorname{Log}(z + n)}{2} + S + \frac{1}{2m} \int_0^n \frac{\tilde B_{2m}(x)}{(z + x)^{2m}} \, dx $$
with
$$ I = (z + n) \operatorname{Log}(z + n) - n - z \operatorname{Log} z , \qquad S = \sum_{j=1}^{m} \frac{B_{2j}}{2j (2j - 1)} \Big( \frac{1}{(z + n)^{2j-1}} - \frac{1}{z^{2j-1}} \Big) . $$
We subtract this from $z \ln n + \ln n!$. By @thm:stirling, $\ln n! = (n + \frac12) \ln n - n + \frac12 \ln 2\pi + o(1)$. The parts with $n$ are
$$ \Big( z + n + \frac12 \Big) \big( \ln n - \operatorname{Log}(z + n) \big) + \frac12 \ln 2\pi + o(1) . $$
For $n > |z|$ we have $\operatorname{Log}(z + n) - \ln n = \operatorname{Log}(1 + \frac zn) = \frac zn + O(n^{-2})$. So these parts tend to $-z + \frac12 \ln 2\pi$. The integral over $[0, \infty)$ converges absolutely, since $2m \ge 2$. In the limit
$$ \operatorname{Log} \Gamma(z) = \Big( z - \frac12 \Big) \operatorname{Log} z - z + \frac12 \ln 2\pi + \sum_{j=1}^{m} \frac{B_{2j}}{2j (2j - 1) z^{2j-1}} - \frac{1}{2m} \int_0^\infty \frac{\tilde B_{2m}(x)}{(z + x)^{2m}} \, dx . $$ {#eq:eums-stirling-exact}
The integral of $(z + x)^{-2m}$ over $[0, \infty)$ is $\frac{1}{(2m - 1) z^{2m-1}}$. So the term with $j = m$ is $\frac{1}{2m} \int_0^\infty B_{2m} (z + x)^{-2m} dx$, and together with the last integral it is $R_m(z)$.

*Step 2: real $z = r > 0$.* Let $T_m = \frac{B_{2m}}{2m(2m-1) r^{2m-1}}$. By @lem:eums-sign the numerator $B_{2m} - \tilde B_{2m}(x)$ has the sign $(-1)^{m-1}$ or is 0, and $T_m$ has the same sign. So $R_m(r)$ has the sign of $T_m$, and $R_{m+1}(r)$ has the opposite sign. From $R_m(r) = T_m + R_{m+1}(r)$ we see that $R_m(r)$ lies between 0 and $T_m$.

*Step 3: complex $z$.* Let $r = |z|$. For $x \ge 0$,
$$ |z + x|^2 = r^2 + 2 r x \cos \theta + x^2 = (r + x)^2 - 4 r x \sin^2 \frac\theta2 \ge (r + x)^2 \cos^2 \frac\theta2 , $$ {#eq:eums-sector-inequality}
because $4 r x \le (r + x)^2$. Here $\cos \frac\theta2 > 0$. The numerator in $R_m$ has a constant sign, so
$$ |R_m(z)| \le \frac{\sec^{2m}(\theta/2)}{2m} \int_0^\infty \frac{|B_{2m} - \tilde B_{2m}(x)|}{(r + x)^{2m}} \, dx = \sec^{2m} \Big( \frac\theta2 \Big) \, |R_m(r)| \le \sec^{2m} \Big( \frac\theta2 \Big) \, |T_m| . $$
:::

The series $\sum_{j \ge 1} \frac{B_{2j}}{2j(2j-1) z^{2j-1}}$ is the **Stirling series**. It begins with
$$ \frac{1}{12 z} - \frac{1}{360 z^3} + \frac{1}{1260 z^5} - \frac{1}{1680 z^7} + \cdots . $$ {#eq:eums-stirling-series}
We say *the first $n$ terms* for the terms with $1 \le j \le n$. The remainder after them is $R_{n+1}(z)$.

The factor $\sec^{2m}(\theta/2)$ is 1 on the positive axis and $2^m$ on the imaginary axis. @fig:eums-sector shows that it grows without bound near the negative axis. This cannot be otherwise, since $\Gamma$ has its poles there. In a sector $|\operatorname{Arg} z| \le \pi - \delta$ with $0 < \delta < \pi$ the factor is at most $\sin^{-2m}(\delta/2)$, and so $R_m(z) = O(|z|^{1-2m})$ with a constant that depends only on $m$ and $\delta$.

::: figure fig:eums-sector {fig=n23-eums-sector width=0.8}
The factor $\sec^{2m}(\theta/2)$ in the bound for the error of Stirling's formula, for $m = 1$ (solid), $m = 2$ (dashed) and $m = 4$ (dotted). The angle $\theta = \operatorname{Arg} z$ goes from $0$ to $0.9 \pi$, and the vertical scale is logarithmic. At $\theta = \frac\pi2$ the values are 2, 4 and 16.
:::

::: example ex:eums-critical-line (The size of the gamma function on the critical line)
Let $z = \frac12 + 20i$. Then $|z| = 20.00625$ and $\theta = 1.5458015$, so $\sec^2(\theta/2) = 1.9512$. The table has $m - 1$ terms of the series, for $m = 1, 2, 3$.

| Terms | Approximation of $\operatorname{Log} \Gamma(z)$ | Absolute error | Bound |
| --- | --- | --- | --- |
| 0 | $-30.4970921303 + 39.9208935188 \, i$ | $4.2 \cdot 10^{-3}$ | $8.1 \cdot 10^{-3}$ |
| 1 | $-30.4969880287 + 39.9167294546 \, i$ | $3.5 \cdot 10^{-7}$ | $1.3 \cdot 10^{-6}$ |
| 2 | $-30.4969880027 + 39.9167291087 \, i$ | $2.5 \cdot 10^{-10}$ | $1.8 \cdot 10^{-9}$ |

So $\ln |\Gamma(\frac12 + 20i)| = -30.496988$, and $|\Gamma(\frac12 + 20i)| = 5.69 \cdot 10^{-14}$. The imaginary part $39.9167$ is the value of a continuous argument of $\Gamma$. The principal logarithm of the number $\Gamma(z)$ has the imaginary part $39.9167 - 12 \pi = 2.2176$.
:::

## Binet's function

The remainder without any term of the series has a name. **Binet's function** is
$$ \mu(z) = R_1(z) = \operatorname{Log} \Gamma(z) - \Big( z - \frac12 \Big) \operatorname{Log} z + z - \frac12 \ln 2\pi , \qquad z \in \mathbb{C} \setminus (-\infty, 0] . $$ {#eq:eums-binet-definition}
It is holomorphic, and $|\mu(z)| \le \frac{\sec^2(\theta/2)}{12 |z|}$. In the right half-plane it is a Laplace transform.

::: proposition prop:eums-binet (Binet's first formula) {lean="none: Mathlib has Stirling's formula only for factorials"}
For $\operatorname{Re} z > 0$,
$$ \mu(z) = \int_0^\infty \Big( \frac{1}{e^t - 1} - \frac1t + \frac12 \Big) \frac{e^{-zt}}{t} \, dt . $$ {#eq:eums-binet}
:::

::: proof
By @eq:eums-stirling-remainder with $m = 1$, $\mu(z) = \frac12 \int_0^\infty (B_2 - \tilde B_2(x)) (z + x)^{-2} \, dx$. We write $(z + x)^{-2} = \int_0^\infty t \, e^{-(z + x) t} \, dt$. The function $B_2 - \tilde B_2$ has values in $[0, \frac14]$, since $B_2 - B_2(u) = u - u^2$. So the double integral of the absolute value is at most $\frac14 \int_0^\infty (\operatorname{Re} z + x)^{-2} \, dx < \infty$. By @thm:fub-fubini,
$$ \mu(z) = \frac12 \int_0^\infty t \, e^{-zt} \, G(t) \, dt , \qquad G(t) = \int_0^\infty (B_2 - \tilde B_2(x)) \, e^{-xt} \, dx . $$
The integrand of $G$ is a periodic function times an exponential. The intervals $[k, k + 1]$ give a geometric series, so
$$ G(t) = \frac{1}{1 - e^{-t}} \int_0^1 (u - u^2) \, e^{-ut} \, du = \frac{t (1 + e^{-t}) - 2 (1 - e^{-t})}{t^3 (1 - e^{-t})} = \frac{1}{t^2} \Big( 1 + \frac{2}{e^t - 1} \Big) - \frac{2}{t^3} . $$
The factor $\frac t2 G(t)$ is $\frac1t$ times the bracket in @eq:eums-binet.
:::

The bracket divided by $t$ is continuous on $[0, \infty)$ with the value $\frac{B_2}{2} = \frac1{12}$ at 0. Its power series at 0 has the coefficients $\frac{B_{2j}}{(2j)!}$ at $t^{2j-2}$. If we integrate this series term by term against $e^{-zt}$, we get the Stirling series again. But the power series converges only for $|t| < 2\pi$, and the integral goes to infinity. This is the reason why the Stirling series diverges, as the next section shows.

## Quotients and vertical lines

::: corollary cor:eums-ratio (Quotients of gamma functions) {lean="none: Mathlib has Stirling's formula only for factorials"}
Let $a, b \in \mathbb{C}$ and $0 < \delta < \pi$. There are numbers $r_0$ and $K$ that depend only on $a$, $b$ and $\delta$ such that for $|z| \ge r_0$ and $|\operatorname{Arg} z| \le \pi - \delta$
$$ \frac{\Gamma(z + a)}{\Gamma(z + b)} = z^{a-b} \Big( 1 + \frac{(a - b)(a + b - 1)}{2z} + \rho(z) \Big) , \qquad |\rho(z)| \le \frac{K}{|z|^2} . $$ {#eq:eums-ratio}
:::

::: proof
First we expand $\operatorname{Log} \Gamma(z + a)$. All constants of an $O$ in this proof depend only on $a$, $b$ and $\delta$.

*The logarithm of $z + a$.* Let $|z| \ge 2 |a|$ and $|z| \sin \frac\delta2 \ge |a|$. Then $|\operatorname{Arg}(1 + \frac az)| \le \frac\delta2$, because $1 + \frac az$ lies in the disc with center 1 and radius $\sin \frac\delta2$. So $\operatorname{Arg} z + \operatorname{Arg}(1 + \frac az)$ is in $(-\pi, \pi)$. Therefore it is $\operatorname{Arg}(z + a)$, and $\operatorname{Log}(z + a) = \operatorname{Log} z + \operatorname{Log}(1 + \frac az)$. Also $|\operatorname{Arg}(z + a)| \le \pi - \frac\delta2$ and $|z + a| \ge \frac12 |z|$.

*The expansion.* We use @thm:eums-stirling at $z + a$ with $m = 2$. There $R_2(z + a) = O(|z|^{-3})$, and $\frac{1}{12(z + a)} = \frac{1}{12z} + O(|z|^{-2})$. By @prop:cps-log-series, $\operatorname{Log}(1 + \frac az) = \frac az - \frac{a^2}{2z^2} + O(|z|^{-3})$, so
$$ \Big( z + a - \frac12 \Big) \operatorname{Log} \Big( 1 + \frac az \Big) = a + \frac{a^2 - a}{2z} + O(|z|^{-2}) . $$
We add the parts. With $B_2(a) = a^2 - a + \frac16$ the result is
$$ \operatorname{Log} \Gamma(z + a) = \Big( z + a - \frac12 \Big) \operatorname{Log} z - z + \frac12 \ln 2\pi + \frac{B_2(a)}{2z} + O(|z|^{-2}) . $$ {#eq:eums-shifted-stirling}

*The quotient.* We subtract the same equation for $b$. Since $B_2(a) - B_2(b) = (a - b)(a + b - 1)$,
$$ \operatorname{Log} \Gamma(z + a) - \operatorname{Log} \Gamma(z + b) = (a - b) \operatorname{Log} z + \frac{(a - b)(a + b - 1)}{2z} + O(|z|^{-2}) . $$
The exponential of this is @eq:eums-ratio, because $e^w = 1 + w + O(|w|^2)$ for bounded $w$.
:::

For example, $\frac{\Gamma(x + \frac12)}{\Gamma(x)} = \sqrt x \, (1 - \frac{1}{8x} + O(x^{-2}))$ as $x \to \infty$. A factorial grows faster than any power, but a quotient of two gamma functions with a fixed difference of the arguments behaves like a power.

::: corollary cor:eums-vertical (The size on vertical lines) {lean="none: Mathlib has Stirling's formula only for factorials"}
Let $\sigma_1 \le \sigma_2$ be real. There is a constant $K$ that depends only on $\sigma_1$ and $\sigma_2$ such that for $\sigma_1 \le \sigma \le \sigma_2$ and real $t$ with $|t| \ge 1$
$$ |\Gamma(\sigma + it)| = \sqrt{2\pi} \, |t|^{\sigma - 1/2} \, e^{-\pi |t|/2} \, (1 + \rho) , \qquad |\rho| \le \frac{K}{|t|} . $$ {#eq:eums-vertical}
:::

::: proof
Since $\Gamma(\bar z) = \overline{\Gamma(z)}$, it is enough to take $t \ge 1$. Let $z = \sigma + it$ and $\theta = \operatorname{Arg} z = \frac\pi2 - \arctan \frac\sigma t$. For $t \ge 1$ this angle is at most $\pi - \delta$ with a $\delta > 0$ that depends only on $\sigma_1$. So @thm:eums-stirling with $m = 1$ gives
$$ \ln |\Gamma(z)| = \Big( \sigma - \frac12 \Big) \ln |z| - t \theta - \sigma + \frac12 \ln 2\pi + O \Big( \frac1t \Big) , $$
because the real part of $(z - \frac12) \operatorname{Log} z$ is $(\sigma - \frac12) \ln |z| - t \theta$. All constants depend only on $\sigma_1$ and $\sigma_2$. Here $\ln |z| = \ln t + \frac12 \ln(1 + \sigma^2/t^2) = \ln t + O(t^{-2})$. From $|\arctan u - u| \le \frac13 |u|^3$ we get $t \theta = \frac{\pi t}{2} - \sigma + O(t^{-2})$. So
$$ \ln |\Gamma(\sigma + it)| = \Big( \sigma - \frac12 \Big) \ln t - \frac{\pi t}{2} + \frac12 \ln 2\pi + O \Big( \frac1t \Big) , $$
and the exponential of a term $O(1/t)$ is $1 + O(1/t)$ for $t \ge 1$.
:::

So $\Gamma$ decreases exponentially on each vertical line, and the real part of the argument changes only the power of $|t|$. Many integrals along vertical lines converge for this reason. For $\sigma = \frac12$ and $t = 20$ the main part of the formula is $\sqrt{2\pi} \, e^{-10\pi}$, and its logarithm is $-30.496988$. The agreement with @ex:eums-critical-line to all these digits is special to the critical line: there $|\Gamma(\frac12 + it)|^2 = \frac{\pi}{\cosh \pi t}$ by the reflection formula (@thm:gz-reflection), so $\rho$ is about $-\frac12 e^{-2\pi t}$.

::: remark rem:eums-digamma (The derivative)
The derivative of $\operatorname{Log} \Gamma$ is the digamma function $\psi = \Gamma'/\Gamma$ of @sec:gmfn-digamma. In a slightly smaller sector the derivative of $R_m$ is $O(|z|^{-2m})$, by Cauchy's formula on a disc with center $z$ and a radius proportional to $|z|$. So we can differentiate @eq:eums-stirling term by term: $\psi(z) = \operatorname{Log} z - \frac{1}{2z} - \sum_{j=1}^{m-1} \frac{B_{2j}}{2j z^{2j}} + O(|z|^{-2m})$. At $z = n$ this is @eq:eums-gamma, since $\psi(n) = H_{n-1} - \gamma$.
:::

::: check chk:eums-stirling
1. How large is the bound for the error of @eq:eums-stirling with $m = 2$ at $z = 10i$?
2. Use @cor:eums-ratio to find the limit of $\sqrt n \, \binom{2n}{n} 4^{-n}$ as $n \to \infty$.
3. Which of the two functions $\Gamma(2 + it)$ and $\Gamma(-1 + it)$ is larger in absolute value for large $t$, and by which factor approximately?
:::
