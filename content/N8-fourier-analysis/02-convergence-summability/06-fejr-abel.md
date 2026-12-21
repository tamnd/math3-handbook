---
title: Abel means and the Poisson kernel
---

A second way to sum a series damps its terms by powers of a number $r < 1$ and lets $r$ tend to $1$. If $\sum a_n$ converges, then $\sum a_n r^n \to \sum a_n$ as $r \to 1-$ by Abel's theorem (@thm:abel), so the new sums agree with the old ones.

::: definition def:fejr-abel-mean (Abel mean)
Let $\sum_{n \ge 0} a_n$ be a series of complex numbers with $\sum_n a_n r^n$ convergent for $0 \le r < 1$. Its **Abel mean** at $r$ is $A(r) = \sum_{n \ge 0} a_n r^n$, and the series is Abel summable to $s$ if $A(r) \to s$ as $r \to 1-$. For an integrable $f$ on the circle, the Abel means of its Fourier series are
$$ A_r f(\theta) = \sum_{n \in \mathbb{Z}} r^{|n|} \hat f(n) e^{in\theta} . $$ {#eq:fejr-abel-mean}
:::

Here the Fourier series is read as the series $\sum_{n \ge 0} a_n$ with $a_0 = \hat f(0)$ and $a_n = \hat f(n) e^{in\theta} + \hat f(-n) e^{-in\theta}$ for $n \ge 1$. Its partial sums are the $S_N f(\theta)$, and its Cesàro means are the Fejér means. Since $|\hat f(n)| \le \lVert f \rVert_1$, the series @eq:fejr-abel-mean converges absolutely for $r < 1$.

For Grandi's series $1 - 1 + 1 - \dots$ the Abel mean is $\sum (-1)^n r^n = \frac{1}{1 + r}$, which tends to $\frac12$, the Cesàro sum. For $\sum (-1)^n n$ the Abel mean is $-\frac{r}{(1 + r)^2}$, with the limit $-\frac14$; this series has no Cesàro sum (@exr:fejr-abel-not-cesaro).

## The Poisson kernel is a good kernel

::: proposition prop:fejr-poisson-good (Abel means are Poisson integrals)
Let $f$ be integrable on the circle and $0 \le r < 1$.

1. $A_r f = P_r * f$, with the Poisson kernel $P_r(t) = \sum_{n} r^{|n|} e^{int} = \dfrac{1 - r^2}{1 - 2r \cos t + r^2}$ of @def:harm-poisson-kernel.
2. The family $(P_r)_{0 \le r < 1}$ is a family of good kernels as $r \to 1$. More precisely, $P_r > 0$, $P_r$ has mean $1$, and for $0 < \delta \le |t| \le \pi$ and $0 < r < 1$,
$$ P_r(t) \le \frac{1 - r^2}{2r (1 - \cos \delta)} . $$ {#eq:fejr-poisson-bound}
:::

::: proof
Part 1. For fixed $\theta$ and $r$, the series $\sum_n r^{|n|} e^{in(\theta - s)}$ converges uniformly in $s$, by the Weierstrass test with the bounds $r^{|n|}$. So the sum may be taken out of the integral:
$$ A_r f(\theta) = \sum_n r^{|n|} \frac{1}{2\pi} \int_{-\pi}^{\pi} f(s) e^{in(\theta - s)} \, ds = \frac{1}{2\pi} \int_{-\pi}^{\pi} f(s) P_r(\theta - s) \, ds . $$
The closed form is @eq:harm-kernel.

Part 2. Positivity and the mean are parts 1 and 2 of @prop:harm-kernel-properties. For the bound, write the denominator as $(1 - r)^2 + 2r (1 - \cos t)$. It is at least $2r (1 - \cos \delta)$ when $\delta \le |t| \le \pi$. So $\int_{\delta \le |t| \le \pi} P_r \le \frac{2\pi (1 - r^2)}{2r(1 - \cos \delta)} \to 0$ as $r \to 1$.
:::

@thm:fejr-good-kernel was stated for sequences, and its proof uses only the three properties, so it holds for $r \to 1$ with the same words. This gives the following corollary.

::: corollary cor:fejr-dirichlet-problem (Abel means and the Dirichlet problem)
1. If $f$ is continuous on the circle, then $A_r f \to f$ uniformly as $r \to 1$. The function $u$ with $u(re^{i\theta}) = A_r f(\theta)$ for $r < 1$ and $u(e^{i\theta}) = f(\theta)$ is harmonic in the open unit disc and continuous on the closed disc.
2. If $f \in L^p(\mathbb{T})$ with $1 \le p < \infty$, then $\lVert A_r f - f \rVert_p \to 0$.
3. If $f$ is bounded with one-sided limits at $\theta$, then $A_r f(\theta) \to \frac12 \big( f(\theta+) + f(\theta-) \big)$.
:::

::: proof
The limits are parts 2, 3 and 4 of @thm:fejr-good-kernel, since $P_r$ is even. For the harmonicity, write $z = re^{i\theta}$. Then $u(z) = \sum_{n \ge 0} \hat f(n) z^n + \sum_{n \ge 1} \hat f(-n) \bar z^n$. Both power series have bounded coefficients, so they converge on the open disc; the first is holomorphic and the second is the conjugate of a holomorphic function. So $u$ is harmonic. For the continuity at a boundary point $e^{i\varphi}$,
$$ |u(re^{i\theta}) - f(\varphi)| \le \sup_{\theta'} |A_r f(\theta') - f(\theta')| + |f(\theta) - f(\varphi)| , $$
and both terms are small when $r$ is near $1$ and $\theta$ is near $\varphi$.
:::

So the Abel means of a continuous $f$ are the solution $P[f]$ of the Dirichlet problem from @thm:harm-dirichlet-disc. N5 Chapter 8 wrote it as the series @eq:harm-poisson-series and promised that the Poisson kernel would become a tool to sum Fourier series. Part 1 is that promise: the boundary values are reached because the Abel means converge. @fig:fejr-poisson shows the kernels and the Abel means of the square wave.

::: example ex:fejr-square-abel (The Abel means of the square wave)
By @eq:fejr-square-sum, with $z = re^{i\theta}$,
$$ A_r w(\theta) = \frac{4}{\pi} \sum_{k \text{ odd}} \frac{r^k \sin k\theta}{k} = \frac{4}{\pi} \operatorname{Im} \sum_{k \text{ odd}} \frac{z^k}{k} = \frac{2}{\pi} \operatorname{Im} \log \frac{1 + z}{1 - z} , $$
using $\sum_{k \text{ odd}} z^k / k = \frac12 \log \frac{1 + z}{1 - z}$ for $|z| < 1$, with the principal logarithm. As in N5, $\frac{1 + z}{1 - z} = \frac{1 - r^2 + 2ir \sin \theta}{|1 - z|^2}$, which has a positive real part. So
$$ A_r w(\theta) = \frac{2}{\pi} \arctan \frac{2r \sin \theta}{1 - r^2} . $$ {#eq:fejr-square-abel}
For $0 < \theta < \pi$ the value lies strictly between $0$ and $1$, so the Abel means never overshoot. As $r \to 1$ the fraction tends to $+\infty$ and $A_r w(\theta) \to 1$; at $\theta = 0$ and $\theta = \pi$ the value is $0$, the mean of the two sides.
:::

::: figure fig:fejr-poisson {fig=n8-fejr-poisson width=0.95}
(a) The Poisson kernels $P_r$ for $r = 0.8$ and $r = 0.95$, with the peaks $P_r(0) = \frac{1 + r}{1 - r} = 9$ and $39$. (b) The Abel means $A_r w$ of the square wave from @eq:fejr-square-abel, for the same two values of $r$. They stay between $-1$ and $1$.
:::

## Cesàro and Abel

::: proposition prop:fejr-cesaro-abel (Cesàro summable series are Abel summable)
If $\sum a_n$ is Cesàro summable to $s$, then it is Abel summable to $s$.
:::

::: proof
The Cesàro means converge, so $|\sigma_n| \le C$ for some $C$. Then $s_n = (n + 1) \sigma_n - n \sigma_{n-1}$ gives $|s_n| \le (2n + 1) C$, and $a_n = s_n - s_{n-1}$ gives $|a_n| \le 4(n + 1) C$. So $\sum a_n r^n$, $\sum s_n r^n$ and $\sum (n + 1) \sigma_n r^n$ converge absolutely for $0 \le r < 1$. Multiplying by $\frac{1}{1 - r} = \sum r^n$ forms partial sums, as a Cauchy product of absolutely convergent series:
$$ \sum_n a_n r^n = (1 - r) \sum_n s_n r^n = (1 - r)^2 \sum_n (n + 1) \sigma_n r^n . $$
Since $(1 - r)^2 \sum_n (n + 1) r^n = 1$,
$$ \sum_n a_n r^n - s = (1 - r)^2 \sum_n (n + 1) (\sigma_n - s) r^n . $$
Let $\varepsilon > 0$ and choose $K$ with $|\sigma_n - s| < \varepsilon$ for $n > K$. The terms with $n > K$ contribute at most $\varepsilon (1 - r)^2 \sum (n + 1) r^n = \varepsilon$. The terms with $n \le K$ are a polynomial in $r$ times $(1 - r)^2$, which tends to $0$ as $r \to 1$.
:::

So convergent series are Cesàro summable, and Cesàro summable series are Abel summable, with the same sums. The series $\sum (-1)^n n$ shows that the second inclusion is strict. Conditions under which a summable series converges are called Tauberian, after Tauber's theorem of 1897 [@tauber1897], which @exr:fejr-tauber proves.

The next algorithm computes both kinds of means of a series from its terms. The Cesàro means need one pass with two running sums, and the Abel mean at a given $r$ is a polynomial in $r$ evaluated by Horner's rule.

::: algorithm alg:fejr-means (Cesàro and Abel means)
1. given the terms $a_0, \dots, a_{M-1}$ and a number $r \in [0, 1)$
2. set $s = 0$ and $t = 0$
3. for $n = 0, \dots, M - 1$: add $a_n$ to $s$, add $s$ to $t$, and set $\sigma_n = t / (n + 1)$
4. set $v = 0$; for $n = M - 1$ down to $0$ set $v = vr + a_n$
5. return $\sigma_0, \dots, \sigma_{M-1}$ and the truncated Abel mean $v$
:::

```go file=examples/N8/kernels/kernels.go region=means
sigma := make([]float64, len(a))
s, sum := 0.0, 0.0 // s is s_N, sum is s_0 + ... + s_N
for n, an := range a {
    s += an
    sum += s
    sigma[n] = sum / float64(n+1)
}
return sigma
```

For Grandi's series the tests find $\sigma_0 = 1$, $\sigma_1 = \frac12$, $\sigma_2 = \frac23$ and $\sigma_{100000}$ within $10^{-5}$ of $\frac12$. For $\sum (-1)^n n$ the Abel mean at $r = 0.999$ is within $10^{-6}$ of $-\frac14$, while the Cesàro means $\sigma_{9999}$ and $\sigma_{10000}$ are near $-\frac12$ and $0$.

::: check chk:fejr-abel
1. Compute the Abel mean of $f(\theta) = \cos 2\theta$, and compare it with N5's harmonic function $x^2 - y^2$.
2. Compute $P_r(\pi)$ for $r = 0.8$, and check it against @eq:fejr-poisson-bound with $\delta = \pi$.
3. The Abel mean of Grandi's series is $\frac{1}{1 + r}$. Find the Abel mean of $1 + 0 - 1 + 1 + 0 - 1 + \dots$ and its limit.
:::
