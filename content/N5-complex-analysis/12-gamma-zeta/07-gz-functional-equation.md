---
title: The functional equation
---

Riemann continued $\zeta$ to the whole plane in his memoir of 1859 [@riemann1859]. He gave two proofs, and this section follows the second. It uses a theta function and the gamma integral, and it gives the functional equation, which relates $\zeta(s)$ to $\zeta(1 - s)$.

## The theta function

::: definition def:gz-theta (Theta function)
For $t > 0$ the **theta function** is
$$ \theta(t) = \sum_{n = -\infty}^{\infty} e^{-\pi n^2 t} = 1 + 2 \sum_{n = 1}^{\infty} e^{-\pi n^2 t} . $$ {#eq:gz-theta}
:::

::: lean def:gz-theta
:::

The series converges fast, and the same series defines a holomorphic function of $t$ on the half plane $\operatorname{Re} t > 0$. Jacobi wrote it in the variable $\tau = it$, as $\sum e^{\pi i n^2 \tau}$ for $\operatorname{Im} \tau > 0$. As $t \to \infty$, $\theta(t) \to 1$. As $t \to 0^+$ it grows, and the next result tells how.

::: proposition prop:gz-theta (Transformation of theta)
For every $t > 0$,
$$ \theta\Big( \frac1t \Big) = \sqrt t \, \theta(t) . $$ {#eq:gz-theta-transform}
:::

::: lean prop:gz-theta
:::

The proof uses the Poisson summation formula of Fourier analysis, which N8 proves, and the fact that the Gaussian $e^{-\pi x^2}$ is its own Fourier transform. The second fact is a contour integral, and @exr:gz-theta-proof gives the details. @fig:gz-theta shows the identity.

::: figure fig:gz-theta {fig=n5-gz-theta width=0.5}
The theta function $\theta(t)$ for $0.2 \le t \le 3$ (accent), the function $\theta(1/t)$ (ink), and dots at the values $\sqrt t \, \theta(t)$, which lie on the second curve. The two curves cross at $t = 1$, where $\theta(1) = \pi^{1/4}/\Gamma(\frac34) = 1.0864$.
:::

## Riemann's integral and the functional equation

For $\operatorname{Re} s > 0$ and $n \ge 1$, the change of variable $u = \pi n^2 t$ in @eq:gz-euler-integral gives
$$ \pi^{-s/2} \, \Gamma\Big( \frac s2 \Big) \, \frac{1}{n^s} = \int_0^\infty e^{-\pi n^2 t} \, t^{s/2 - 1} \, dt . $$
Let $\psi(t) = \sum_{n \ge 1} e^{-\pi n^2 t} = \frac12 (\theta(t) - 1)$. For $\operatorname{Re} s > 1$ we add these identities over $n$. The sum of the integrals of the moduli is finite, so the sum and the integral change places, and
$$ \Lambda(s) = \pi^{-s/2} \, \Gamma\Big( \frac s2 \Big) \, \zeta(s) = \int_0^\infty \psi(t) \, t^{s/2 - 1} \, dt . $$ {#eq:gz-riemann-integral}
The function $\Lambda$ is the completed zeta function. @eq:gz-theta-transform gives $\psi(1/t) = \sqrt t \, \psi(t) + \frac12 (\sqrt t - 1)$. Put $t = 1/u$ in the part of the integral over $(0, 1)$, and then use this relation. The terms with $\frac12 (\sqrt u - 1)$ integrate to $\frac{1}{s - 1} - \frac1s$, and so
$$ \Lambda(s) = \frac{1}{s - 1} - \frac{1}{s} + \int_1^\infty \psi(t) \big( t^{s/2} + t^{(1 - s)/2} \big) \frac{dt}{t} . $$ {#eq:gz-lambda}
For $t \ge 1$, $0 < \psi(t) \le \sum_{n \ge 1} e^{-\pi n t} \le 2 e^{-\pi t}$. So the last integral converges for every $s$, uniformly on compact sets, and it is an entire function of $s$, as in the proof of @prop:gz-gamma-holomorphic.

::: theorem thm:gz-functional-equation (Functional equation)
The function $\Lambda$ extends to a meromorphic function on $\mathbb C$ with simple poles at $0$ and $1$ only, with the residues $-1$ and $1$, and
$$ \Lambda(s) = \Lambda(1 - s) . $$ {#eq:gz-functional-equation}
The zeta function extends to a meromorphic function on $\mathbb C$ whose only pole is the simple pole at $1$. For every $s \ne 0, 1$,
$$ \zeta(1 - s) = 2 \, (2\pi)^{-s} \cos\Big( \frac{\pi s}{2} \Big) \, \Gamma(s) \, \zeta(s) . $$ {#eq:gz-asymmetric}
:::

::: proof
The right side of @eq:gz-lambda is meromorphic on $\mathbb C$ with the poles stated. It does not change when $s$ is replaced by $1 - s$. It agrees with $\Lambda$ on $\operatorname{Re} s > 1$, so by the identity theorem (@thm:cif-identity) on the connected set $\mathbb C \setminus \{0, 1\}$ it is the only continuation of $\Lambda$.

Next, $1/\Gamma$ is entire by @cor:gz-gamma-no-zeros, so $\zeta(s) = \pi^{s/2} \Lambda(s) / \Gamma(\frac s2)$ is meromorphic on $\mathbb C$. At $s = 0$ the simple pole of $\Lambda$ meets the simple pole of $\Gamma(\frac s2)$, so $\zeta$ is holomorphic there. Its only pole is at $1$.

For @eq:gz-asymmetric, write @eq:gz-functional-equation as $\zeta(1 - s) = \pi^{1/2 - s} \, \Gamma(\frac s2) \, \zeta(s) / \Gamma(\frac{1 - s}{2})$. The reflection formula @eq:gz-reflection at $z = \frac{1 - s}{2}$ gives $1/\Gamma(\frac{1 - s}{2}) = \Gamma(\frac{1 + s}{2}) \cos(\frac{\pi s}{2}) / \pi$. Then @thm:gz-duplication at $z = \frac s2$ gives $\Gamma(\frac s2) \Gamma(\frac{s + 1}{2}) = 2^{1 - s} \sqrt\pi \, \Gamma(s)$, and the factors combine to @eq:gz-asymmetric.
:::

::: lean thm:gz-functional-equation
:::

## The values at the integers

At $s = 0$, $\Lambda(s) \sim -\frac1s$ and $\Gamma(\frac s2) \sim \frac2s$, so $\zeta(0) = -\frac12$. At $s = -2k$ with $k \ge 1$ the function $1/\Gamma(\frac s2)$ has a simple zero, and $\Lambda(-2k) = \Lambda(1 + 2k)$ is finite and not zero. So $\zeta$ has simple zeros at $-2, -4, -6$ and at all the negative even integers. These are the trivial zeros. @fig:gz-zeta-real shows them.

::: figure fig:gz-zeta-real {fig=n5-gz-zeta-real width=0.82}
(a) The zeta function on the real line from $-10$ to $10$, cut at $-3$ and $4$, with the pole at $1$, $\zeta(0) = -\frac12$ and $\zeta(2) = \frac{\pi^2}{6} = 1.645$. (b) The values $100 \, \zeta(x)$ for $-10 \le x \le 0$, with the trivial zeros at $-2, -4, -6, -8$ and $-10$. Between two of them the turning values are small: $0.0092$ near $-2.72$, $-0.0040$ near $-4.94$, $0.0042$ near $-7.08$ and $-0.0079$ near $-9.17$.
:::

At the even integers $2k \ge 2$, the Bernoulli numbers of @prop:laur-bernoulli give the values. For $|z| < 1$, expand each term of @eq:res-cot-series in a geometric series:
$$ \pi \cot \pi z = \frac1z - 2 \sum_{k = 1}^{\infty} \zeta(2k) \, z^{2k - 1} . $$
Compare the coefficients with @eq:laur-cot at $\pi z$. This gives
$$ \zeta(2k) = (-1)^{k + 1} \, \frac{2^{2k - 1} \pi^{2k}}{(2k)!} \, B_{2k} , $$ {#eq:gz-zeta-even}
so $\zeta(2) = \frac{\pi^2}{6}$, $\zeta(4) = \frac{\pi^4}{90}$ and $\zeta(6) = \frac{\pi^6}{945}$.

::: proposition prop:gz-zeta-bernoulli (Zeta at the negative integers)
For every integer $n \ge 0$, with $B_1 = -\frac12$,
$$ \zeta(-n) = (-1)^n \, \frac{B_{n + 1}}{n + 1} . $$
:::

::: proof
For $n = 0$ both sides are $-\frac12$. For even $n \ge 2$ both sides are $0$, since $B_{n + 1} = 0$ by @prop:laur-bernoulli. For odd $n = 2k - 1$, put $s = 2k$ in @eq:gz-asymmetric. Since $\cos \pi k = (-1)^k$ and $\Gamma(2k) = (2k - 1)!$, @eq:gz-zeta-even gives $\zeta(1 - 2k) = -\frac{B_{2k}}{2k}$.
:::

::: lean prop:gz-zeta-bernoulli
:::

## Where the other zeros lie

For $\operatorname{Re} s > 1$, $\zeta(s) \ne 0$ by @thm:gz-euler-product. For $\operatorname{Re} s < 0$, $\Lambda(s) = \Lambda(1 - s) \ne 0$, since $\Gamma$ and $\zeta$ have no zeros at $\frac{1 - s}{2}$ and $1 - s$. So the only zeros of $\zeta$ in $\operatorname{Re} s < 0$ are the trivial zeros. All the other zeros lie in the critical strip $0 \le \operatorname{Re} s \le 1$. They are the zeros of $\Lambda$, and $\Lambda(s) = \Lambda(1 - s)$ and $\Lambda(\bar s) = \overline{\Lambda(s)}$. So the zeros in the strip are symmetric about the real axis and about the critical line $\operatorname{Re} s = \frac12$.

::: check chk:gz-functional-equation
1. Use @eq:gz-zeta-even and $B_8 = -\frac{1}{30}$ to compute $\zeta(8)$.
2. Use @prop:gz-zeta-bernoulli to compute $\zeta(-7)$.
3. Why is $\Lambda(\frac12 + it)$ real for real $t$?
:::
