---
title: A larger sector and loops
---

## Turned rays

The integral $\int_0^\infty e^{-zt} f(t) \, dt$ needs $\operatorname{Re} z > c$. But the function that it defines can have a continuation, and then the expansion may hold in a larger sector. If $f$ is holomorphic in a sector around the positive axis, we can turn the path of integration by an angle $\varphi$. On the ray $t = e^{i\varphi} s$ the exponential is $e^{-z e^{i\varphi} s}$, and it decays for $\operatorname{Re}(z e^{i\varphi}) > 0$. This is another half-plane of $z$. @fig:asxp-turn shows the rays and the sectors.

::: figure fig:asxp-turn {fig=n23-asxp-turn width=1}
Left: the plane of $t$. The integrand is holomorphic in the sector $|\arg t| < \beta$ with $\beta = 60^\circ$ (light). The path of integration can be the positive axis, or the rays with the angles $\pm \beta'$, here with $\beta' = 50^\circ$. Right: the plane of $z$. The integral over the ray with the angle $\varphi$ converges in the half-plane $\operatorname{Re}(z e^{i\varphi}) > 0$. The three half-planes cover the sector $|\arg z| < \frac\pi2 + \beta'$, that is $140^\circ$. The arrows show $\arg z = 0$ and $\arg z = \pm \beta'$, the middle directions of the half-planes for $\varphi = 0$ and $\varphi = \mp \beta'$.
:::

::: theorem thm:asxp-watson-sector (Watson's lemma in a larger sector) {lean="none: Mathlib has no expansion of a Laplace integral"}
Let $0 < \beta \le \frac\pi2$, and let $f$ be holomorphic in the sector $|\operatorname{Arg} t| < \beta$. Let $0 < \lambda_0 < \lambda_1 < \cdots$ with $\lambda_n \to \infty$. Suppose that for each $\beta' \in (0, \beta)$

1. $f(t) \sim \sum_{n \ge 0} a_n t^{\lambda_n - 1}$ as $t \to 0$, uniformly for $|\operatorname{Arg} t| \le \beta'$;
2. there are constants $C, c \ge 0$ with $|f(t)| \le C e^{c |t|}$ for $|\operatorname{Arg} t| \le \beta'$ and $|t| \ge 1$.

Let $0 < \delta < \beta$. Then there are an $R > 0$ and a holomorphic function $F$ on the sector $W = \{ |z| > R, \ |\operatorname{Arg} z| < \frac\pi2 + \beta - \delta \}$ with $F(z) = \int_0^\infty e^{-zt} f(t) \, dt$ for real $z > R$, and
$$ F(z) \sim \sum_{n=0}^{\infty} a_n \Gamma(\lambda_n) \, z^{-\lambda_n} \qquad (z \to \infty) , \ \text{uniformly in } W . $$ {#eq:asxp-watson-sector}
:::

By the identity theorem, $F$ is the only continuation of the integral to $W$. The proof has four steps. We define an integral for each ray. We show that two rays give the same function where both integrals converge. We choose a good ray for each $z$. Finally we apply Watson's lemma on this ray.

::: proof
Let $\beta' = \beta - \frac\delta2$, and take $C$ and $c$ for this $\beta'$. By the first condition with $N = 0$, and because $f$ is continuous, there is a $K$ with $|f(t)| \le K |t|^{\lambda_0 - 1}$ for $|\operatorname{Arg} t| \le \beta'$ and $|t| \le 1$.

*One ray.* For $|\varphi| \le \beta'$ let
$$ I_\varphi(z) = e^{i\varphi} \int_0^\infty e^{-z e^{i\varphi} s} f(e^{i\varphi} s) \, ds . $$ {#eq:asxp-ray}
This is the integral of $e^{-zt} f(t)$ over the ray with the angle $\varphi$. It converges absolutely for $\operatorname{Re}(z e^{i\varphi}) > c$, and it is holomorphic there by @lem:gmfn-parameter.

*Two rays agree.* Let $\varphi_1 < \varphi_2$ be in $[-\beta', \beta']$, and let $\operatorname{Re}(z e^{i\varphi_j}) > c$ for $j = 1, 2$. We claim that $I_{\varphi_1}(z) = I_{\varphi_2}(z)$. The function $\varphi \mapsto \operatorname{Re}(z e^{i\varphi}) = |z| \cos(\arg z + \varphi)$ is larger than $c \ge 0$ only on open intervals of length at most $\pi$, with gaps of length at least $\pi$ between them. Since $\varphi_2 - \varphi_1 \le 2\beta' < \pi$, both numbers lie in one such interval. So there is an $m > c$ with $\operatorname{Re}(z e^{i\varphi}) \ge m$ for $\varphi_1 \le \varphi \le \varphi_2$. We integrate $e^{-zt} f(t)$ over the boundary of the region $\rho \le |t| \le \rho'$, $\varphi_1 \le \operatorname{Arg} t \le \varphi_2$. The result is 0 by @thm:cint-simply-connected. The arc $|t| = \rho'$ contributes at most $\pi \rho' C e^{(c - m) \rho'}$, which tends to 0 as $\rho' \to \infty$. The arc $|t| = \rho$ contributes at most a constant times $\rho \cdot \rho^{\lambda_0 - 1}$, which tends to 0 as $\rho \to 0$. So the two rays give the same integral.

*A good ray.* Let $R > c / \sin \frac\delta2$ and let $z \in W$ with $\theta = \operatorname{Arg} z$. Then $|\theta| < \frac\pi2 - \frac\delta2 + \beta'$. We take $\varphi = 0$ if $|\theta| \le \frac\pi2 - \frac\delta2$, $\varphi = -\beta'$ if $\theta > \frac\pi2 - \frac\delta2$, and $\varphi = \beta'$ if $\theta < -(\frac\pi2 - \frac\delta2)$. Since $\beta' \le \frac\pi2 - \frac\delta2$, in each case
$$ |\theta + \varphi| \le \frac\pi2 - \frac\delta2 , \qquad \operatorname{Re}(z e^{i\varphi}) \ge |z| \sin \frac\delta2 > c . $$
So the three open sets $W_\varphi = \{ z \in W : \operatorname{Re}(z e^{i\varphi}) > c \}$ with $\varphi \in \{ -\beta', 0, \beta' \}$ cover $W$. We put $F = I_\varphi$ on $W_\varphi$. By the second step this is well defined, and $F$ is holomorphic on $W$.

*The expansion.* For these three angles let $g(s) = f(e^{i\varphi} s)$. Then $g(s) \sim \sum a_n e^{i\varphi(\lambda_n - 1)} s^{\lambda_n - 1}$ as $s \to 0+$, and $\int_0^\infty |g(s)| e^{-(c+1)s} \, ds < \infty$. We apply @thm:asxp-watson to $g$ at the point $\zeta = z e^{i\varphi}$ with $|\operatorname{Arg} \zeta| \le \frac\pi2 - \frac\delta2$. Since $\operatorname{Arg} \zeta = \theta + \varphi$, we have $\zeta^{-\lambda_n} = z^{-\lambda_n} e^{-i\varphi \lambda_n}$. So the term number $n$ of $I_\varphi(z)$ is
$$ e^{i\varphi} \, a_n e^{i\varphi(\lambda_n - 1)} \, \Gamma(\lambda_n) \, z^{-\lambda_n} e^{-i\varphi \lambda_n} = a_n \Gamma(\lambda_n) z^{-\lambda_n} . $$
All three rays give the same terms, and there are only three constants for each $N$. This is @eq:asxp-watson-sector.
:::

::: example ex:asxp-sector (Binet's function)
Let $f(t) = \frac1t \big( \frac{1}{e^t - 1} - \frac1t + \frac12 \big)$, as at the end of @sec:asxp-watson. Its poles are the points $2\pi i k$ with $k \ne 0$, and in each sector $|\operatorname{Arg} t| \le \beta' < \frac\pi2$ it is bounded for $|t| \ge 1$. So we can take $\beta = \frac\pi2$. The theorem gives Stirling's series for $\mu(z)$, uniformly for $|\operatorname{Arg} z| \le \pi - \delta$. This is the whole slit plane, up to a small sector around the negative axis. It cannot be more, because $\Gamma$ has poles on this axis.
:::

The restriction $\beta \le \frac\pi2$ is there only to keep $|\arg z| < \pi$. If $f$ is holomorphic for $|\arg t| < \beta$ with $\beta > \frac\pi2$, the same proof with more rays gives a function of $|z| > R$ and $\arg z$ in $(-\frac\pi2 - \beta + \delta, \, \frac\pi2 + \beta - \delta)$. For $\arg z$ and $\arg z + 2\pi$ it can have different values, so it lives on the surface of the logarithm. @sec:asxp-stokes does this for $S$, with explicit bounds.

## Loop integrals

The powers $t^{\lambda - 1}$ with $\lambda \le 0$ are not integrable at 0, so Watson's lemma excludes them. A path that goes around 0 has no such problem. It must also keep $e^{xt}$ small at infinity, so both ends lie in the left half-plane. For $0 < \eta < \frac\pi2$ and $r > 0$ let $H_{r,\eta}$ be the [[hankel-contour]] of @sec:gmfn-hankel. It comes from infinity on the ray $\operatorname{Arg} t = -\pi + \eta$, goes around 0 on the circle $|t| = r$, and leaves on the ray $\operatorname{Arg} t = \pi - \eta$.

::: theorem thm:asxp-loop (Watson's lemma for loops) {lean="none: Mathlib has no loop integrals of this kind"}
Let $0 < \eta < \frac\pi2$, and let $f$ be holomorphic for $|\operatorname{Arg} t| < \pi$. Suppose that in the closed sector $|\operatorname{Arg} t| \le \pi - \eta$ there are constants $C, c \ge 0$ with $|f(t)| \le C e^{c|t|}$ for $|t| \ge 1$, and that
$$ f(t) \sim \sum_{n=0}^{\infty} a_n t^{\lambda_n - 1} \qquad (t \to 0) , \ \text{uniformly for } |\operatorname{Arg} t| \le \pi - \eta , $$
with real numbers $\lambda_0 < \lambda_1 < \cdots$ and $\lambda_n \to \infty$. Then for $x > c / \cos \eta$ the integral
$$ J(x) = \frac{1}{2\pi i} \int_{H_{r,\eta}} e^{xt} f(t) \, dt $$ {#eq:asxp-loop}
converges absolutely and does not depend on $r > 0$, and
$$ J(x) \sim \sum_{n=0}^{\infty} \frac{a_n}{\Gamma(1 - \lambda_n)} \, x^{-\lambda_n} \qquad (x \to +\infty) . $$ {#eq:asxp-loop-expansion}
The terms with $\lambda_n \in \{1, 2, 3, \dots\}$ are 0.
:::

The best radius is $r = \frac1x$. Then the circle has the size on which $e^{xt}$ changes.

::: proof
On the rays $|e^{xt}| = e^{-x |t| \cos \eta}$, so the integral converges absolutely if $x \cos \eta > c$. For two radii the difference of the integrals is an integral over a closed curve in the slit plane, so it is 0 (@thm:cint-simply-connected).

*One power.* For real $\lambda$ and $x > 0$ we take $r = \frac1x$ and substitute $\tau = xt$. This maps $H_{1/x,\eta}$ to $H_{1,\eta}$ and keeps $\operatorname{Arg}$, so
$$ \frac{1}{2\pi i} \int_{H_{1/x,\eta}} e^{xt} t^{\lambda - 1} \, dt = \frac{x^{-\lambda}}{2\pi i} \int_{H_{1,\eta}} e^\tau \tau^{\lambda - 1} \, d\tau = \frac{x^{-\lambda}}{\Gamma(1 - \lambda)} , $$
by Hankel's integral (@thm:gmfn-hankel) with $z = 1 - \lambda$. For $\lambda = 1, 2, 3, \dots$ this is 0.

*The remainder.* Fix $N \ge 0$ and let $r_N(t) = f(t) - \sum_{n<N} a_n t^{\lambda_n - 1}$. There are $K$ and $T \in (0, 1]$ with $|r_N(t)| \le K |t|^{\lambda_N - 1}$ for $|\operatorname{Arg} t| \le \pi - \eta$ and $|t| \le T$. For $|t| \ge T$ in this sector we have $|r_N(t)| \le C' e^{c' |t|}$ with $c' = c + 1$ and some $C'$, because $f$ and the powers have such a bound. Let $x > \frac1T$ and $x \cos \eta > c'$, and take $r = \frac1x$. The integral $\frac{1}{2\pi i} \int e^{xt} r_N(t) \, dt$ has three parts.

- On the circle $|e^{xt}| \le e$, and its length is at most $\frac{2\pi}{x}$. So this part is at most $\frac{1}{2\pi} \cdot \frac{2\pi}{x} \cdot e K x^{1 - \lambda_N} = e K x^{-\lambda_N}$.
- On the two rays for $\frac1x \le |t| \le T$ we substitute $u = x |t|$. This part is at most $\frac{K}{\pi} \, x^{-\lambda_N} \int_1^\infty u^{\lambda_N - 1} e^{-u \cos \eta} \, du$, and the integral is a finite number.
- On the two rays for $|t| \ge T$ the bound is $\frac{C'}{\pi} \int_T^\infty e^{-(x \cos \eta - c') \rho} \, d\rho = \frac{C'}{\pi} \cdot \frac{e^{-(x \cos \eta - c') T}}{x \cos \eta - c'}$. This is exponentially small.

So the error after $N$ terms is $O(x^{-\lambda_N})$.
:::

Only the values of $f$ near 0 give the terms. If $f$ has other singularities in the left half-plane, the contour must go around them too, and the parts near them are exponentially small against the powers of $x$. In Chapter 10 the inverse of the Laplace transform is an integral of this kind, and a singularity of the transform at 0 gives the behavior of the original function for large times.

::: example ex:asxp-loop (Dawson's integral)
Let $f(t) = \frac{t^{-1/2}}{1 + t}$. It is holomorphic in the slit plane, and $f(t) = \sum (-1)^n t^{n - 1/2}$ near 0. So $\lambda_n = n + \frac12$. By the reflection formula (@thm:gz-reflection), $\frac{1}{\Gamma(\frac12 - n)} = \frac{(-1)^n}{\pi} \Gamma(n + \frac12) = \frac{(-1)^n}{\sqrt\pi} (\frac12)_n$. The signs cancel, and the theorem gives for $J(x) = \frac{1}{2\pi i} \int_{H_{r,\eta}} e^{xt} f(t) \, dt$
$$ J(x) \sim \frac{1}{\sqrt{\pi x}} \sum_{n=0}^{\infty} \Big( \frac12 \Big)_n x^{-n} = \frac{1}{\sqrt{\pi x}} \Big( 1 + \frac{1}{2x} + \frac{3}{4x^2} + \frac{15}{8x^3} + \cdots \Big) . $$ {#eq:asxp-dawson}

What is $J$? By $(1 + t) f(t) = t^{-1/2}$, differentiation under the integral sign gives $J'(x) + J(x) = \frac{1}{2\pi i} \int_{H_{r,\eta}} e^{xt} t^{-1/2} \, dt = \frac{1}{\sqrt{\pi x}}$. With $r = \frac1x$ and $x \to 0+$ the circle contributes at most $e r \cdot \frac{r^{-1/2}}{r - 1} \to 0$, and the rays at most $\frac1\pi \int_r^\infty \frac{\rho^{-1/2}}{\rho - 1} \, d\rho \to 0$. So $J(x) \to 0$ as $x \to 0+$, and
$$ J(x) = e^{-x} \int_0^x \frac{e^s}{\sqrt{\pi s}} \, ds = \frac{2}{\sqrt\pi} \, e^{-x} \int_0^{\sqrt x} e^{u^2} \, du . $$
At $x = 10$, $\sqrt{10 \pi} \, J(10) = 1.0607516$, and the partial sums are $1$, $1.05$, $1.0575$, $1.059375$, $1.0600313$.
:::

All terms in @eq:asxp-dawson are positive, so here the error does not change its sign with each step. The next two sections show where such series come from, and why they are harder to sum than series with alternating signs.

::: check chk:asxp-loop
1. Let $f(t) = \frac{1}{1 + t^2}$. For which $\beta$ does @thm:asxp-watson-sector apply? In which sector does the expansion hold?
2. Find the expansion of $J(x)$ in @eq:asxp-loop for $f(t) = \frac{1}{t^2 (1 + t)}$ from @eq:asxp-loop-expansion. Then compute $J(x)$ with residues, and explain the difference.
3. Why is the theorem false for the real integral $\int_0^\infty$ in place of the loop if $\lambda_0 = -\frac12$?
:::
