---
title: Extreme polynomials
---

## Growth outside the interval

A polynomial of degree at most $n$ is between $-1$ and $1$ on $[-1, 1]$. How large can it be at the point $1.5$? The [[chebyshev-polynomial|Chebyshev polynomial]] $T_n$ satisfies the condition, and it takes the values $\pm 1$ with alternate signs at the $n + 1$ points $\cos \frac{i\pi}{n}$. No polynomial of the same degree grows faster, and the same is true for each derivative.

::: theorem thm:chba-growth (Growth outside the interval) {lean="none: Mathlib has the case of real polynomials that are bounded on the whole interval and x ≥ 1, as Polynomial.Chebyshev.eval_iterate_derivative_le_of_forall_abs_le_one; the form here comes with the Lean file of the volume"}
Let $n \ge 1$, and let $p$ be a polynomial of degree at most $n$ with real or complex coefficients and $|p(\xi_i)| \le 1$ at the points $\xi_i = \cos \frac{i\pi}{n}$, $0 \le i \le n$. Then
$$ |p^{(k)}(x)| \le |T_n^{(k)}(x)| \qquad \text{for all real } x \text{ with } |x| \ge 1 \text{ and all } k \ge 0 . $$
:::

::: proof
Let $x \ge 1$ and $k \le n$. By @prop:dual-lagrange we have $p = \sum_i p(\xi_i) \, \ell_i$ with
$$ \ell_i(x) = \prod_{j \ne i} \frac{x - \xi_j}{\xi_i - \xi_j} . $$
The $n$ zeros of $\ell_i$ are different points of $[-1, 1]$. By Rolle's theorem (@thm:rolle) the $n - 1$ zeros of $\ell_i'$ are different points there too, and so on for each derivative. So $\ell_i^{(k)}$ has no zero to the right of 1. It has the sign of the leading coefficient of $\ell_i$ there, or it is 0 at 1. This sign is $(-1)^i$, because $\xi_i - \xi_j < 0$ exactly for the $i$ indices $j < i$. Since $T_n(\xi_i) = \cos i\pi = (-1)^i$, we get
$$ |p^{(k)}(x)| \le \sum_{i=0}^n |\ell_i^{(k)}(x)| = \sum_{i=0}^n (-1)^i \ell_i^{(k)}(x) = \sum_{i=0}^n T_n(\xi_i) \, \ell_i^{(k)}(x) = T_n^{(k)}(x) . $$
For $x \le -1$ we use this for the polynomial $p(-x)$ and $T_n(-x) = (-1)^n T_n(x)$. For $k > n$ both sides are 0.
:::

@fig:chba-growth compares $T_5$ with three other polynomials.

::: figure fig:chba-growth {fig=n23-chba-growth width=0.9}
Four polynomials with values in $[-1, 1]$ for $|x| \le 1$: $T_5$ (thick), $T_4$ (dashed), $T_3$ (dotted) and $x^5$ (thin). Outside the interval they all stay in the shaded region between $-|T_5|$ and $|T_5|$. At $x = 1.1$ the four values are $4.65$, $3.03$, $2.02$ and $1.61$.
:::

To see how large the bound is, put $w = x + \sqrt{x^2 - 1}$ for $x \ge 1$. Then
$$ T_n(x) = \tfrac12 \big( w^n + w^{-n} \big) . $$ {#eq:chba-growth-formula}
Both sides are 1 for $n = 0$ and $x$ for $n = 1$, and both satisfy $u_{n+1} = 2x u_n - u_{n-1}$, because $w + w^{-1} = 2x$. So outside $[-1, 1]$ the growth is exponential in $n$, with the base $w$.

::: example ex:chba-extrapolation (Extrapolation)
We know the values of a polynomial $p$ of degree 10 on $[-1, 1]$ with an error of at most $10^{-6}$. How well do we know $p(1.5)$? The difference of $p$ and our polynomial has a degree of at most 10 and is at most $10^{-6}$ on $[-1, 1]$. Here $w = 1.5 + \sqrt{1.25} = 2.618034$ and $T_{10}(1.5) = 7563.5$. So the error at $1.5$ is at most $0.0075635$, and this can happen. At $x = 3$ the factor is already $T_{10}(3) = 22619537$, and nothing remains of the six digits.
:::

At the end point the theorem gives $|p^{(k)}(1)| \le T_n^{(k)}(1)$, for example $|p'(1)| \le n^2$. For the derivative inside the interval see Section 13.5.

## An error in closed form

For almost no function does one know the best polynomials in closed form. The functions with one simple pole are an exception. Let $a > 1$ and
$$ \rho = a - \sqrt{a^2 - 1} , \qquad \text{so} \quad 0 < \rho < 1 , \quad a = \frac{1 + \rho^2}{2 \rho} , \quad a^2 - 1 = \frac{(1 - \rho^2)^2}{4 \rho^2} . $$ {#eq:chba-rho}

::: proposition prop:chba-pole (A simple pole) {lean="none: Mathlib has no theorem on best uniform approximation; the proof comes with the Lean file of the volume"}
For $a > 1$ and $n \ge 0$ and $f(x) = \frac{1}{x - a}$ on $[-1, 1]$,
$$ E_n(f) = \frac{\rho^n}{a^2 - 1} = \frac{\big( a - \sqrt{a^2 - 1} \big)^n}{a^2 - 1} . $$
:::

::: proof
For $|z| = 1$, $z = e^{i\theta}$ and $x = \cos \theta$ let
$$ g(z) = z^n \, \frac{z - \rho}{1 - \rho z} . $$
We have $|z - \rho| = |z| \, |1 - \rho \bar z| = |1 - \rho z|$, so $|g(z)| = 1$. We show that $\operatorname{Re} g$ is a multiple of the error of a polynomial.

*The real part.* By @eq:chba-rho, $(1 - \rho z)(1 - \rho \bar z) = 1 - 2 \rho x + \rho^2 = 2 \rho (a - x)$. Moreover $(z - \rho)(1 - \rho \bar z) = z - 2\rho + \rho^2 \bar z$. So with $T_{-1} = T_1$
$$ \operatorname{Re} g(z) = \frac{N(x)}{2 \rho (a - x)} , \qquad N = T_{n+1} - 2 \rho \, T_n + \rho^2 \, T_{n-1} . $$
For $w = a + \sqrt{a^2 - 1} = \rho^{-1}$ the formula @eq:chba-growth-formula gives $T_k(a) = \frac12 (\rho^k + \rho^{-k})$. So
$$ N(a) = \tfrac12 \rho^{-n-1} (1 - 2\rho^2 + \rho^4) + \tfrac12 \rho^{n+1} (1 - 2 + 1) = \tfrac12 \rho^{-n-1} (1 - \rho^2)^2 = 2 \rho \cdot \rho^{-n} (a^2 - 1) . $$
The polynomial $N(x) - N(a)$ has the factor $x - a$. So there is a real polynomial $P$ of degree at most $n$ with
$$ \operatorname{Re} g(z) = P(x) - \frac{\rho^{-n} (a^2 - 1)}{x - a} . $$
Let $d = \frac{\rho^n}{a^2 - 1}$ and $p = dP$. Then $f(x) - p(x) = - d \operatorname{Re} g(z)$, and $\lVert f - p \rVert \le d$.

*The alternation.* For $0 \le \theta \le \pi$ let $\alpha(\theta) \in (-\frac\pi2, \frac\pi2)$ be the argument of $1 - \rho e^{-i\theta}$. It is continuous, and $\alpha(0) = \alpha(\pi) = 0$. Since $z - \rho = z (1 - \rho \bar z)$, we have $g(e^{i\theta}) = e^{i\varphi(\theta)}$ with $\varphi(\theta) = (n + 1) \theta + 2 \alpha(\theta)$. The continuous function $\varphi$ is 0 at 0 and $(n + 1)\pi$ at $\pi$. Let $\theta_k$ be the least $\theta$ with $\varphi(\theta) = k\pi$, $0 \le k \le n + 1$. By the intermediate value theorem $\theta_0 < \theta_1 < \dots < \theta_{n+1}$. At these $n + 2$ points $\operatorname{Re} g = (-1)^k$. By @thm:chba-alternation $p$ is the best polynomial, and $E_n(f) = d$.
:::

::: example ex:chba-pole (Two functions)
1. For $a = \frac54$ we have $\sqrt{a^2 - 1} = \frac34$ and $\rho = \frac12$. So $E_n = \frac{16}{9} \cdot 2^{-n}$, for example $E_1 = 0.888889$, $E_2 = 0.444444$ and $E_4 = 0.111111$.
2. Let $f(x) = \frac{1}{1 + 25 x^2}$. With $s = 2x^2 - 1$ and $a = \frac{27}{25}$ we have $f(x) = \frac{2}{25} \cdot \frac{1}{s + a}$. The substitution of $-s$ for $s$ turns the second factor into the function of the proposition, up to the sign. Here $\rho = \big( \frac{\sqrt{26} - 1}{5} \big)^2$ and $a^2 - 1 = \frac{104}{625}$. Let $q$ be the best polynomial of degree $m$ in $s$. As $x$ runs from 0 to 1, $s$ runs from $-1$ to $1$, and the error of $q(2x^2 - 1)$ alternates at $m + 2$ points. One of them is $x = 0$, because $s = -1$ is one of the points of the proof. With the points $-x$ there are $2m + 3$ points with alternate signs. So $q(2x^2 - 1)$ is best for the degrees $2m$ and $2m + 1$, and
$$ E_{2m}(f) = E_{2m+1}(f) = \frac{25}{52} \Big( \frac{\sqrt{26} - 1}{5} \Big)^{2m} . $$
This gives $E_{10}(f) = 0.0659229$ and $E_{20}(f) = 0.00903933$. The base is $0.819804$. The degree must grow by about 23 for two more digits.
:::

The rate $\rho$ comes from the place of the pole and not from the size of $f$ on $[-1, 1]$. Section 13.7 shows this for all holomorphic functions.

::: check chk:chba-growth
1. A polynomial of degree at most 5 satisfies $|p| \le 0.01$ on $[0, 2]$. How large can $|p(2.5)|$ be?
2. What is $E_0$ of $\frac{1}{x - a}$ by the formula, and how do you see it at once?
3. In @thm:chba-growth, is the bound also true for $|x| < 1$ and $k = 0$?
:::
