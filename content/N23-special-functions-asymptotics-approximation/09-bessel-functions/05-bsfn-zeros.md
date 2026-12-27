---
title: The zeros
---

In the opening the zeros of $J_n$ were the tones of the drum and the dark rings of a star. N4 showed for $\nu \ge 0$ that $J_\nu$ has infinitely many positive zeros at distances that go to $\pi$. Now we look for all zeros, the complex ones too, and we say where zero number $k$ is. In this section $\nu$ is real and $\nu > -1$.

## Real and simple

By @eq:bsfn-series we have $z^{-\nu} J_\nu(z) = 2^{-\nu} G_\nu(z^2)$, and $G_\nu$ is entire with $G_\nu(0) = 1/\Gamma(\nu + 1) \ne 0$. So the zeros of $J_\nu$ are the square roots of the zeros of $G_\nu$.

::: theorem thm:bsfn-zeros (The zeros of $J_\nu$) {lean="none: Mathlib has no theorem on the zeros of Complex.besselJ"}
Let $\nu > -1$. All zeros of the entire function $z^{-\nu} J_\nu(z)$ are real and simple, and there are infinitely many. They are the numbers $\pm j_{\nu,k}$, where
$$ 0 < j_{\nu,1} < j_{\nu,2} < \cdots , \qquad j_{\nu,k} \to \infty . $$
:::

The plan: the function $J_\nu(ar)$ is an eigenfunction on $0 < r < 1$ with the eigenvalue $a^2$, if $a$ is a zero. As for a symmetric matrix, an identity for two eigenfunctions shows that the eigenvalues are real.

::: proof
*An identity.* For $a \in \mathbb{C}$ and $r > 0$ let $u_a(r) = \big( \frac r2 \big)^\nu G_\nu(a^2 r^2)$. For $a > 0$ this is $a^{-\nu} J_\nu(ar)$. From Bessel's equation, or from the series,
$$ (r u_a')' + \Big( a^2 r - \frac{\nu^2}{r} \Big) u_a = 0 . $$
Let $b \in \mathbb{C}$ too. We multiply this equation by $u_b$ and subtract the same with $a$ and $b$ exchanged:
$$ \big( r (u_a' u_b - u_a u_b') \big)' = (b^2 - a^2) \, r \, u_a u_b . $$
As $r \to 0$ we have $u_a = c r^\nu + O(r^{\nu + 2})$ and $u_a' = c \nu r^{\nu-1} + O(r^{\nu + 1})$ with $c = 2^{-\nu} G_\nu(0)$, and $c$ does not depend on $a$. So in $r(u_a' u_b - u_a u_b')$ the terms with $r^{2\nu}$ cancel, and the rest is $O(r^{2\nu+2})$. This goes to 0 because $\nu > -1$. For the same reason $r u_a u_b = O(r^{2\nu + 1})$ is integrable. Hence
$$ (b^2 - a^2) \int_0^1 r \, u_a(r) \, u_b(r) \, dr = u_a'(1) \, u_b(1) - u_a(1) \, u_b'(1) . $$ {#eq:bsfn-lommel}

*The zeros of $G_\nu$ are positive.* Let $G_\nu(a^2) = 0$. The coefficients of $G_\nu$ are real. If $a^2$ is not real, put $b = \bar a$. Then $u_b = \overline{u_a}$, and $u_a(1) = u_b(1) = 0$. So @eq:bsfn-lommel gives $\int_0^1 r |u_a|^2 dr = 0$, but $u_a$ is not 0 near 0. This is a contradiction. If $a^2 \le 0$, then all terms of the series of $G_\nu(a^2)$ are $\ge 0$ and the first one is positive. So $G_\nu(a^2) > 0$, again a contradiction.

*They are simple.* Let $a > 0$ and $u_a(1) = 0$. We divide @eq:bsfn-lommel by $b^2 - a^2$ and let $b \to a$. Since $u_b(1) = 2^{-\nu} G_\nu(b^2)$,
$$ \int_0^1 r \, u_a(r)^2 \, dr = u_a'(1) \; 2^{-\nu} G_\nu'(a^2) . $$ {#eq:bsfn-simple}
The left side is positive, so $G_\nu'(a^2) \ne 0$. For $z \ne 0$ the derivative of $G_\nu(z^2)$ is $2z G_\nu'(z^2)$, so the zeros of $z^{-\nu} J_\nu$ are simple too.

*There are infinitely many.* At the points $x$ with $\omega = k\pi$ the cosine in @eq:bsfn-leading is $(-1)^k$. So $J_\nu$ changes its sign between two such points, if they are large enough. The zeros of an entire function that is not 0 have no limit point, so we can number them, and $j_{\nu,k} \to \infty$.
:::

The condition $\nu > -1$ is needed. For $-2 < \nu < -1$ two of the zeros are not real, and @exr:bsfn-hurwitz asks why.

::: proposition prop:bsfn-interlacing (Interlacing) {lean="none: Mathlib has no theorem on the zeros of Complex.besselJ"}
For $\nu > -1$ and $k \ge 1$
$$ j_{\nu,k} < j_{\nu+1,k} < j_{\nu,k+1} . $$
:::

::: proof
For $\nu \ge 0$ this is @ex:frob-interlace, and the argument works for $\nu > -1$. By @eq:bsfn-derivative
$$ (x^{-\nu} J_\nu)' = -x^{-\nu} J_{\nu+1} , \qquad (x^{\nu+1} J_{\nu+1})' = x^{\nu+1} J_\nu . $$ {#eq:bsfn-two-derivatives}
By the first formula, $J_\nu$ and $J_{\nu+1}$ have no common positive zero, because the zeros of $J_\nu$ are simple. By Rolle's theorem $J_{\nu+1}$ has a zero between two consecutive zeros of $J_\nu$. The function $x^{\nu+1} J_{\nu+1}(x)$ is $x^{2\nu+2}$ times a continuous function, so for $\nu > -1$ it is 0 at 0. By the second formula $J_\nu$ has a zero between 0 and $j_{\nu+1,1}$, and one between two consecutive zeros of $J_{\nu+1}$. Hence the zeros alternate, and $j_{\nu,1}$ is the first one.
:::

## Where is zero number $k$?

The leading term @eq:bsfn-leading is 0 for $\omega = k\pi - \frac\pi2$, that is, for
$$ x = \beta_{\nu,k} = \Big( k + \frac\nu2 - \frac14 \Big) \pi . $$ {#eq:bsfn-beta-k}
So there is a zero of $J_\nu$ near $\beta_{\nu,k}$ for large $k$. But is it number $k$? The asymptotic formula sees only large $x$, and it does not know how many zeros there are before. We need a count, and we get it by a deformation: we move $\nu$ to the value $\frac12$, where all zeros are known. @fig:bsfn-zeros shows the zeros as functions of $\nu$.

::: figure fig:bsfn-zeros {fig=n23-bsfn-zeros width=0.85}
The first four zeros $j_{\nu,k}$ as functions of $\nu$ on $-1 < \nu \le 5$. All of them increase. For $\nu > 0$ this is @prop:bsfn-zero-derivative, and for the rest see [@watson1922, Section 15.6]. As $\nu \to -1$ the first one goes to 0, and the others go to $j_{1,1}, j_{1,2}, j_{1,3}$. The dots are the zeros at $\nu = -\frac12$, which are $(k - \frac12)\pi$, and at $\nu = \frac12$, which are $k\pi$.
:::

::: theorem thm:bsfn-mcmahon (McMahon's expansion) {lean="none: Mathlib has no theorem on the zeros of Complex.besselJ"}
Let $\nu > -1$ and $\beta = \beta_{\nu,k}$. As $k \to \infty$,
$$ j_{\nu,k} = \beta - \frac{4\nu^2 - 1}{8\beta} + O(k^{-3}) , $$ {#eq:bsfn-mcmahon}
where the constant depends only on $\nu$.
:::

The plan: first we find an estimate for $J_\nu$ that is uniform in $\nu$. It gives exactly one zero in each interval $(\beta_{\nu,k} - \frac\pi2, \beta_{\nu,k} + \frac\pi2)$ from some $k$ on. Then we count the zeros before such an interval with Hurwitz's theorem. At the end we solve for the zero.

::: proof
*Step 1: a uniform estimate.* Let $N \subset (-1, \infty)$ be a compact interval that contains $\nu$ and $\frac12$. There is a constant $C$ such that for all $\mu \in N$ and $x \ge 1$, with $\omega = \omega_\mu(x)$,
$$ \Big| \sqrt{\tfrac{\pi x}{2}} \, J_\mu(x) - \cos \omega \Big| \le \frac Cx , \qquad \Big| \sqrt{\tfrac{\pi x}{2}} \, J_\mu'(x) + \sin \omega \Big| \le \frac Cx . $$ {#eq:bsfn-uniform}
For the first one take an $\ell \ge 1$ with $\ell \ge |\mu| - \frac12$ for all $\mu \in N$, and use @prop:bsfn-hankel-bound. The numbers $a_k(\mu)$ with $1 \le k \le \ell$ are bounded on $N$. The same holds for the orders $\mu + 1$. Now $J_\mu' = \frac\mu x J_\mu - J_{\mu+1}$ by @eq:bsfn-two-derivatives, and $\omega_{\mu+1} = \omega_\mu - \frac\pi2$, so $\cos \omega_{\mu+1} = \sin \omega_\mu$. This gives the second one.

*Step 2: one zero in each interval.* Let $I_k(\mu) = (\beta_{\mu,k} - \frac\pi2, \beta_{\mu,k} + \frac\pi2)$. For $x \in I_k(\mu)$ the number $\omega$ runs from $(k - 1)\pi$ to $k\pi$. Choose $K$ such that $x \ge 1$ and $\frac Cx < \frac12$ on $I_k(\mu)$ for all $k \ge K$ and $\mu \in N$. At the two ends $\cos \omega = \pm 1$ with opposite signs, so $J_\mu$ is not 0 there and has a zero in $I_k(\mu)$. At each zero $|\cos \omega| < \frac12$, hence $|\sin \omega| > \frac12$, and by @eq:bsfn-uniform $J_\mu'$ has the sign of $-\sin \omega$. This sign is the same in the whole interval. But at two consecutive zeros the derivatives have opposite signs. So there is exactly one zero in $I_k(\mu)$.

*Step 3: the number of the zero.* Let $k \ge K$ and $\rho_\mu = \beta_{\mu,k} + \frac\pi2$, and let $n(\mu)$ be the number of zeros of $J_\mu$ in $(0, \rho_\mu)$. This is the number of zeros of $w \mapsto G_\mu(\rho_\mu^2 w)$ in the unit disc. On the unit circle this function has no zero, because $J_\mu(\rho_\mu) \ne 0$ and all zeros of $G_\mu$ are positive. If $\mu_i \to \mu$ in $N$, these functions converge locally uniformly on $\mathbb{C}$, and by @thm:argp-hurwitz $n(\mu_i) = n(\mu)$ for large $i$. So $n$ is locally constant on the interval $N$, and hence constant. For $\mu = \frac12$ the zeros are $\pi, 2\pi, \dots$ by @eq:bsfn-half, and $\rho_{1/2} = (k + \frac12)\pi$. Therefore $n(\mu) = k$ for all $\mu \in N$. The interval $I_k(\nu)$ has one zero, and it is the last one before $\rho_\nu$. So it is $j_{\nu,k}$.

*Step 4: the expansion.* Let $x = j_{\nu,k}$ with $k \ge K$ and $x = \beta + \varepsilon$ with $|\varepsilon| < \frac\pi2$. Then $\omega = k\pi - \frac\pi2 + \varepsilon$, so $\cos \omega = (-1)^k \sin \varepsilon$ and $\sin \omega = -(-1)^k \cos \varepsilon$. By step 1, $\sin \varepsilon = O(\frac1x)$, so $\varepsilon = O(\frac1x)$. We put this into @eq:bsfn-j-expansion with $\ell = 3$. There $P_3 = 1 + O(x^{-2})$ and $Q_3 = \frac{a_1(\nu)}{x}$, so
$$ 0 = P_3 \sin \varepsilon + Q_3 \cos \varepsilon + O(x^{-3}) , \qquad \tan \varepsilon = - \frac{a_1(\nu)}{x} + O(x^{-3}) . $$
Hence $\varepsilon = -\frac{a_1(\nu)}{x} + O(x^{-3})$. Finally $\frac1x = \frac1\beta + O(\beta^{-3})$ and $a_1(\nu) = \frac{4\nu^2 - 1}{8}$.
:::

With more terms of $P$ and $Q$ the same computation gives as many terms as we want, with odd powers of $\frac1\beta$. This series is the **McMahon expansion** [@mcmahon1894]. Its next term is $-\frac{4 (4\nu^2 - 1)(28\nu^2 - 31)}{3 \, (8\beta)^3}$ [@olver2026, Section 10.21(vi)].

::: example ex:bsfn-mcmahon (Zeros of $J_0$)
For $\nu = 0$ we have $\beta = (k - \frac14)\pi$, and the first two terms are $\beta + \frac{1}{8\beta}$.

| $k$ | $j_{0,k}$ | $\beta + \frac{1}{8\beta}$ | error |
|---|---|---|---|
| 1 | 2.4048256 | 2.4092461 | $4.4 \cdot 10^{-3}$ |
| 2 | 5.5200781 | 5.5205236 | $4.5 \cdot 10^{-4}$ |
| 3 | 8.6537279 | 8.6538484 | $1.2 \cdot 10^{-4}$ |
| 1000 | 3140.8072952251 | 3140.8072952251 | $2.6 \cdot 10^{-12}$ |

The error is the approximation minus the zero. This answers the question of @sec:bsfn-opening: for $j_{0,1000}$ no list of zeros is needed, and two terms give 14 correct digits.
:::

## The product and the sums of powers

::: theorem thm:bsfn-product (The product for $J_\nu$) {lean="none: rests on the factorization theorem of Hadamard, which is not in Mathlib"}
Let $\nu > -1$. For $z$ in the slit plane
$$ J_\nu(z) = \frac{(z/2)^\nu}{\Gamma(\nu + 1)} \prod_{k=1}^{\infty} \Big( 1 - \frac{z^2}{j_{\nu,k}^2} \Big) . $$ {#eq:bsfn-product}
The sum $\sum_k j_{\nu,k}^{-2}$ is finite, and the product converges absolutely and locally uniformly on $\mathbb{C}$.
:::

::: proof
We find the order of $G_\nu$. By @eq:bsfn-gamma-bound the terms of its series are at most $C \, y^m/(m!)^2$ with $y = \frac{|w|}{2}$. Hence
$$ |G_\nu(w)| \le C \sum_{m=0}^{\infty} \frac{y^m}{(m!)^2} \le C \Big( \sum_{m=0}^{\infty} \frac{y^{m/2}}{m!} \Big)^2 = C e^{2\sqrt{y}} = C e^{\sqrt{2|w|}} . $$
So the order of $G_\nu$ is at most $\frac12$. The zeros of $G_\nu$ are the numbers $j_{\nu,k}^2$, all simple, and $G_\nu(0) \ne 0$. We apply @thm:ent-hadamard with $p = 0$. It says that $\sum j_{\nu,k}^{-2} < \infty$, that the polynomial in the exponent is a constant, and that the factors are $E_0(\frac{w}{a}) = 1 - \frac wa$. The constant factor is $G_\nu(0) = \frac{1}{\Gamma(\nu + 1)}$. With $w = z^2$ this is the claim.
:::

For $\nu = \frac12$ this is Euler's product for the sine. In the variable $z$ the order is 1, and a factor $e^{cz}$ would be possible. In the variable $z^2$ the order is less than 1, and this excludes it.

::: corollary cor:bsfn-rayleigh (Rayleigh's sums) {lean="none: rests on the product of the section, which is not in Mathlib"}
For $\nu > -1$
$$ \sum_{k=1}^{\infty} \frac{1}{j_{\nu,k}^2} = \frac{1}{4(\nu + 1)} , \qquad \sum_{k=1}^{\infty} \frac{1}{j_{\nu,k}^4} = \frac{1}{16 (\nu + 1)^2 (\nu + 2)} . $$ {#eq:bsfn-rayleigh}
:::

::: proof
Let $\lambda_k = j_{\nu,k}^{-2}$. The partial products of $\prod (1 - \lambda_k w)$ converge locally uniformly to $\Gamma(\nu + 1) \, G_\nu(w)$. So their coefficients converge to the coefficients of this function (@thm:cif-weierstrass):
$$ \prod_{k=1}^{\infty} (1 - \lambda_k w) = 1 - e_1 w + e_2 w^2 - \cdots , \qquad e_1 = \sum_k \lambda_k , \quad e_2 = \sum_{i < k} \lambda_i \lambda_k . $$
From the series of $G_\nu$ we read $e_1 = \frac{1}{4(\nu + 1)}$ and $e_2 = \frac{1}{32 (\nu + 1)(\nu + 2)}$. The first is the first sum. All terms are positive and $e_1$ is finite, so $e_1^2 = \sum_k \lambda_k^2 + 2 e_2$, and
$$ \sum_k \lambda_k^2 = \frac{1}{16 (\nu + 1)^2} - \frac{1}{16 (\nu + 1)(\nu + 2)} = \frac{1}{16 (\nu + 1)^2 (\nu + 2)} . $$
:::

::: example ex:bsfn-rayleigh (The lowest tone without a computer)
The sums enclose the first zero. For $\nu = 0$ they are $\frac14$ and $\frac{1}{32}$. The first term of the second sum is less than the sum, so $j_{0,1}^4 > 32$. Also $\sum \lambda_k^2 \le \lambda_1 \sum \lambda_k$, so $\lambda_1 > \frac18$ and $j_{0,1}^2 < 8$. Together
$$ 2.3784 < j_{0,1} < 2.8285 . $$
The lower bound is close to $2.4048$, because the first term dominates the second sum.
:::

## How the zeros move with the order

::: proposition prop:bsfn-zero-derivative (The derivative with respect to the order) {lean="none: Mathlib has no theorem on the zeros of Complex.besselJ"}
For each $k$ the function $\nu \mapsto j_{\nu,k}$ is of class $C^1$ on $(-1, \infty)$. For $\nu > 0$ and $j = j_{\nu,k}$
$$ \frac{dj}{d\nu} = \frac{2\nu}{j \, J_\nu'(j)^2} \int_0^j J_\nu(x)^2 \, \frac{dx}{x} > 0 . $$ {#eq:bsfn-zero-derivative}
:::

::: proof
*It is differentiable.* The function $F(\nu, x) = J_\nu(x)$ is of class $C^1$ on $(-1, \infty) \times (0, \infty)$: its series converges locally uniformly for complex $\nu$ and $x$, so the partial derivatives may be taken term by term. Fix $\nu_0$ and $k$. Since $F_x \ne 0$ at the simple zero $(\nu_0, j_{\nu_0,k})$, @thm:implicit-function-two-variables gives a $C^1$ function $\varphi$ near $\nu_0$ with $\varphi(\nu_0) = j_{\nu_0,k}$ and $J_\nu(\varphi(\nu)) = 0$, and near the point there are no other zeros. We must show that $\varphi(\nu)$ is again number $k$. Take $c < j_{\nu_0,k} < c'$ close to the zero. By @thm:argp-hurwitz, applied to $G_\nu$ and the discs of radius $c^2$ and $c'^2$, for $\nu$ near $\nu_0$ there are $k - 1$ zeros in $(0, c)$ and $k$ in $(0, c')$. So $\varphi(\nu) = j_{\nu,k}$.

*The formula.* Let $\mu, \nu > 0$. As for @eq:bsfn-lommel, Bessel's equations for $J_\nu$ and $J_\mu$ give
$$ \big( x (J_\nu' J_\mu - J_\nu J_\mu') \big)' = \frac{\nu^2 - \mu^2}{x} \, J_\nu J_\mu . $$
The expression in the brackets is $O(x^{\nu + \mu})$ at 0. We integrate from 0 to $j$, where $J_\nu(j) = 0$, and divide by $\mu - \nu$:
$$ j \, J_\nu'(j) \, \frac{J_\mu(j) - J_\nu(j)}{\mu - \nu} = - (\nu + \mu) \int_0^j J_\nu(x) \, J_\mu(x) \, \frac{dx}{x} . $$
Let $\mu \to \nu$. For $\mu \ge \frac\nu2$ the integrand is at most $C x^{3\nu/2 - 1}$ on $(0, j)$ by @eq:bsfn-bound, so the limit goes under the integral (@thm:mct-dominated). Hence $j J_\nu'(j) \, F_\nu(\nu, j) = -2\nu \int_0^j J_\nu(x)^2 \frac{dx}{x}$, and $\frac{dj}{d\nu} = -\frac{F_\nu}{F_x}$ with $F_x = J_\nu'(j)$.
:::

For $\nu = 1$ and $k = 1$ the formula gives $\frac{dj}{d\nu} = 1.347873$. So we expect $j_{1.1,1} \approx 3.831706 + 0.134787 = 3.966493$, and the true value is $3.965953$. For the drum it means that a mode with more nodal diameters has a higher tone, if the number of circles is the same.

::: check chk:bsfn-zeros
1. Why is $J_{-1/2}(x) = 0$ exactly at $x = (k - \frac12)\pi$, and why does @eq:bsfn-mcmahon have no error for $\nu = \pm \frac12$?
2. Find $\sum_k j_{1,k}^{-2}$ and use it to show that $j_{1,1} > 2.8$.
3. In step 3 of the proof of @thm:bsfn-mcmahon, where do we use that $J_\mu(\rho_\mu) \ne 0$ for all $\mu \in N$?
:::
