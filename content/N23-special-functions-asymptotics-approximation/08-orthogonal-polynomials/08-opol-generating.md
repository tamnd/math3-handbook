---
title: Generating functions
---

## Three generating functions

The potential of a point charge at distance 1 from the center is $\frac{1}{\sqrt{1 - 2xr + r^2}}$ at the distance $r$ from the center, where $x$ is the cosine of the angle between the two directions. Expand it in powers of $r$. The coefficients are the Legendre polynomials in $x$. The other families have generating functions too.

In this section $\lambda$ is the index of the Gegenbauer polynomials. The Christoffel function does not occur.

::: theorem thm:opol-generating (Generating functions) {lean="none: Mathlib has no generating functions of these families"}
1. Let $\lambda > -\frac12$, $\lambda \ne 0$, $-1 \le x \le 1$, and let $r$ be complex with $|r| < 1$. Then
$$ \sum_{n=0}^\infty C_n^{(\lambda)}(x) \, r^n = (1 - 2xr + r^2)^{-\lambda} . $$ {#eq:opol-gen-gegenbauer}
With $x = \cos\theta$ the right side means $(1 - r e^{i\theta})^{-\lambda} (1 - r e^{-i\theta})^{-\lambda}$ with principal powers. For real $r$ it is the usual power of a positive number.
2. Let $\alpha > -1$, $x \in \mathbb{C}$, and let $r$ be complex with $|r| < 1$. Then, with the principal power,
$$ \sum_{n=0}^\infty L_n^{(\alpha)}(x) \, r^n = (1 - r)^{-\alpha-1} \, e^{-xr/(1-r)} . $$ {#eq:opol-gen-laguerre}
3. For all complex $x$ and $r$
$$ \sum_{n=0}^\infty H_n(x) \, \frac{r^n}{n!} = e^{2xr - r^2} . $$ {#eq:opol-gen-hermite}
:::

::: proof
*Part 1.* Let $g(r)$ be the product of the two powers. For $|r| < 1$ the numbers $1 - r e^{\pm i\theta}$ have a positive real part, so $g$ is holomorphic in the unit disc. For real $r$ the two factors are complex conjugates, so $g(r) = |1 - r e^{i\theta}|^{-2\lambda} = (1 - 2xr + r^2)^{-\lambda}$. Let $g(r) = \sum c_n r^n$. The logarithmic derivative gives
$$ (1 - 2xr + r^2) \, g'(r) = 2\lambda \, (x - r) \, g(r) , $$
and the coefficients of $r^n$ give, with $c_0 = 1$ and $c_{-1} = 0$,
$$ (n + 1) \, c_{n+1} = 2(n + \lambda) \, x \, c_n - (n + 2\lambda - 1) \, c_{n-1} . $$ {#eq:opol-gegenbauer-recurrence}
So $c_n$ is a polynomial in $x$ of degree $n$ with the first coefficient $k_n = 2^n \frac{(\lambda)_n}{n!} \ne 0$. We divide by $k_{n+1}$. For $\pi_n = c_n/k_n$ we get
$$ \pi_{n+1} = x \, \pi_n - \frac{(n + 2\lambda - 1) \, k_{n-1}}{(n + 1) \, k_{n+1}} \, \pi_{n-1} = x \, \pi_n - \frac{n (n + 2\lambda - 1)}{4 (n + \lambda)(n + \lambda - 1)} \, \pi_{n-1} \qquad (n \ge 1) . $$
This is @eq:opol-monic for the weight $(1 - x^2)^{\lambda - 1/2}$, with the numbers of the table in @sec:opol-classical, and $\pi_0 = 1$, $\pi_1 = x$. So $c_n$ is a multiple of $C_n^{(\lambda)}$. For $x = 1$ we have $g(r) = (1 - r)^{-2\lambda}$, so $c_n(1) = \frac{(2\lambda)_n}{n!}$ (@prop:cps-binomial). This is $C_n^{(\lambda)}(1)$, and it is not 0. So $c_n = C_n^{(\lambda)}$.

*Part 2.* We use @eq:opol-laguerre-sum and sum over $m = n - k$ first:
$$ \sum_{n=0}^\infty r^n \sum_{k=0}^n \frac{(-x)^k}{k!} \cdot \frac{(\alpha + k + 1)_{n-k}}{(n - k)!} = \sum_{k=0}^\infty \frac{(-xr)^k}{k!} \sum_{m=0}^\infty \frac{(\alpha + k + 1)_m}{m!} \, r^m . $$
The inner sum is $(1 - r)^{-\alpha - k - 1}$ (@prop:cps-binomial), and the sum over $k$ is then the right side of @eq:opol-gen-laguerre. The numbers $(\alpha + k + 1)_m$ are positive. So the same computation with $|x|$ and $|r|$ in place of $-x$ and $r$ shows that the double series converges absolutely. This allows the change of the order (@cor:mct-series-signed).

*Part 3.* The function $r \mapsto e^{-(x - r)^2}$ is entire. Its derivative of order $n$ at $r = 0$ is $(-1)^n \frac{d^n}{dx^n} e^{-x^2} = e^{-x^2} H_n(x)$ by @eq:opol-rodrigues, and this holds for complex $x$ too. So the power series is $e^{-(x-r)^2} = e^{-x^2} \sum H_n(x) \frac{r^n}{n!}$. We multiply by $e^{x^2}$.
:::

For $\lambda = \frac12$ part 1 is the expansion of the potential:
$$ \frac{1}{\sqrt{1 - 2xr + r^2}} = \sum_{n=0}^\infty P_n(x) \, r^n . $$ {#eq:opol-gen-legendre}

The product in part 1 also gives a bound. By the binomial series of the two factors
$$ C_n^{(\lambda)}(\cos\theta) = \sum_{j+k=n} \frac{(\lambda)_j \, (\lambda)_k}{j! \, k!} \, e^{i(j-k)\theta} . $$ {#eq:opol-gegenbauer-cosines}
For $\lambda > 0$ all the coefficients are positive, so the absolute value is largest at $\theta = 0$. So $|C_n^{(\lambda)}(x)| \le C_n^{(\lambda)}(1)$ on $[-1, 1]$, and in particular $|P_n(x)| \le 1$.

::: example ex:opol-potential (A dipole and a quadrupole)
Put a charge $+1$ at the height $h$ and a charge $-1$ at the height $-h$ on an axis. At a point with the distance $R > h$ from the origin and the angle $\theta$ to the axis the potential is
$$ \frac1R \sum_{n=0}^\infty \big( P_n(\cos\theta) - P_n(-\cos\theta) \big) \Big( \frac hR \Big)^n = \frac{2h \cos\theta}{R^2} + \frac{2h^3 P_3(\cos\theta)}{R^4} + \cdots . $$
The first term is the potential of a dipole. The even terms cancel. Two charges $+1$ at $\pm h$ and a charge $-2$ at 0 leave the term $\frac{2h^2 P_2(\cos\theta)}{R^3}$ as the largest one, and this is a quadrupole. For $h = 1$, $R = 5$ and $\theta = 60°$ the two terms of the dipole give $0.04 - 0.0014 = 0.0386$, and the exact potential is $0.03861$.
:::

## Mehler's formula

We now take the product of two Hermite polynomials. The answer is a Gaussian function in two variables. We need an integral for $H_n$.

::: lemma lem:opol-hermite-integral (An integral for the Hermite polynomials) {lean="none: Mathlib has the Hermite polynomials but not this integral"}
For all complex $x$ and all $n \ge 0$
$$ H_n(x) = \frac{2^n}{\sqrt\pi} \int_{-\infty}^\infty (x + it)^n \, e^{-t^2} \, dt . $$ {#eq:opol-hermite-integral}
For $s \ge 0$ we have $\sum_{n=0}^\infty |H_n(x)| \, \frac{s^n}{n!} \le e^{2|x|s + s^2}$.
:::

::: proof
We multiply the right side by $\frac{r^n}{n!}$ and sum. The sum of the absolute values is at most $\frac{1}{\sqrt\pi} \int e^{2|r|(|x| + |t|)} e^{-t^2} \, dt < \infty$. So we may exchange the sum and the integral (@cor:mct-series-signed) and get
$$ \frac{1}{\sqrt\pi} \int_{-\infty}^\infty e^{2r(x + it) - t^2} \, dt = e^{2rx} \cdot \frac{1}{\sqrt\pi} \int_{-\infty}^\infty e^{2irt - t^2} \, dt = e^{2rx - r^2} , $$
where we use @eq:opol-gauss-shift below with $A = 1$ and $B = r$. By @eq:opol-gen-hermite the coefficients of $\frac{r^n}{n!}$ are $H_n(x)$. For the bound we expand $e^{2xr} e^{-r^2}$ in powers of $r$. The coefficients of $\frac{r^n}{n!}$ are sums, and with $|x|$ in place of $x$ and $e^{r^2}$ in place of $e^{-r^2}$ all terms of these sums become their absolute values.
:::

We used the Gaussian integral
$$ \int_{-\infty}^\infty e^{-A t^2 + 2iBt} \, dt = \sqrt{\frac\pi A} \; e^{-B^2/A} \qquad (\operatorname{Re} A > 0, \; B \in \mathbb{C}) $$ {#eq:opol-gauss-shift}
with the principal root. For $A > 0$ and real $B$ it is @thm:ftr-gaussian. The right side is holomorphic in $A$ and in $B$, and by @lem:gmfn-parameter, used on both half-lines, the left side is too. So the formula holds in general by the [[identity-theorem|identity theorem]].

::: theorem thm:opol-mehler (Mehler's formula) {lean="none: Mathlib has no Mehler kernel"}
Let $r$ be complex with $|r| < 1$. For all complex $x$ and $y$
$$ \sum_{n=0}^\infty \frac{H_n(x) \, H_n(y)}{2^n \, n!} \, r^n = \frac{1}{\sqrt{1 - r^2}} \, \exp \Big( \frac{2xyr - (x^2 + y^2) r^2}{1 - r^2} \Big) . $$ {#eq:opol-mehler}
The series converges absolutely, and the root is the principal root.
:::

::: proof
We put @eq:opol-hermite-integral for $H_n(x)$ into the series. The term with the index $n$ becomes
$$ \frac{1}{\sqrt\pi} \int_{-\infty}^\infty H_n(y) \, \frac{(r(x + it))^n}{n!} \, e^{-t^2} \, dt . $$
By the bound of @lem:opol-hermite-integral with $s = |r| (|x| + |t|)$ the sum of the absolute values of the integrands is at most
$$ \exp \big( 2|y||r| (|x| + |t|) + |r|^2 (|x| + |t|)^2 - t^2 \big) . $$
This function of $t$ is integrable, because $|r|^2 < 1$. So the series converges absolutely, and we may exchange the sum and the integral (@cor:mct-series-signed). By @eq:opol-gen-hermite the sum is
$$ \frac{1}{\sqrt\pi} \int_{-\infty}^\infty e^{2yr(x + it) - r^2 (x + it)^2 - t^2} \, dt . $$
The exponent is $2xyr - r^2 x^2 + 2i r (y - rx) t - (1 - r^2) t^2$. We use @eq:opol-gauss-shift with $A = 1 - r^2$ and $B = r(y - rx)$. The integral is $(1 - r^2)^{-1/2}$ times the exponential function of
$$ 2xyr - r^2 x^2 - \frac{r^2 (y - rx)^2}{1 - r^2} = \frac{2xyr - r^2 x^2 - r^2 y^2}{1 - r^2} . $$
For the last step we multiply by $1 - r^2$. The terms with $r^3$ and $r^4$ cancel.
:::

At $x = y = 0$ the formula says $\sum \binom{2k}{k} \frac{r^{2k}}{4^k} = (1 - r^2)^{-1/2}$, since $H_{2k}(0) = (-1)^k \frac{(2k)!}{k!}$. This is a binomial series, and it is a good check.

The formula is about an operator. Let $\varphi_n(x) = (2^n n! \sqrt\pi)^{-1/2} H_n(x) \, e^{-x^2/2}$. These functions are orthonormal in $L^2(\mathbb{R})$ by @prop:opol-norms, and complete by @thm:opol-complete. For $-1 < r < 1$ the operator that multiplies the coefficient of $\varphi_n$ by $r^n$ has the kernel
$$ \sum_{n=0}^\infty r^n \, \varphi_n(x) \, \varphi_n(y) = \frac{1}{\sqrt{\pi (1 - r^2)}} \, \exp \Big( {-\frac{1 - r}{1 + r}} \cdot \frac{(x + y)^2}{4} - \frac{1 + r}{1 - r} \cdot \frac{(x - y)^2}{4} \Big) . $$ {#eq:opol-mehler-kernel}
We get it from @eq:opol-mehler when we multiply by $e^{-(x^2 + y^2)/2}$ and write $x^2 + y^2$ and $2xy$ with $x + y$ and $x - y$. For $r \ne 0$ the level lines are ellipses with the axes $y = x$ and $y = -x$. @fig:opol-mehler shows them for two values of $r$. As $r \to 1$ the kernel concentrates near the line $y = x$, because the operator approaches the identity.

::: figure fig:opol-mehler {fig=n23-opol-mehler width=0.9}
Level lines of Mehler's kernel @eq:opol-mehler-kernel for $r = 0.3$ (left) and $r = 0.8$ (right). The lines show the levels $0.8$, $0.6$, $0.4$, $0.2$ and $0.05$ of the largest value.
:::

::: check chk:opol-generating
1. Find $C_2^{(\lambda)}(x)$ from @eq:opol-gegenbauer-recurrence.
2. What are $H_n(-x)$ and $L_n^{(\alpha)}(0)$ according to the generating functions?
3. Which value does @eq:opol-mehler give for $\sum_{n} \frac{H_n(x)^2}{2^n n!} r^n$ with real $x$ and $0 < r < 1$? What happens for $r \to 1$?
:::
