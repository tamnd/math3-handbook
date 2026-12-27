---
title: Confluent functions
---

## One parameter less

In $F(a, b; c; \frac zb)$ we let $b \to \infty$. The singular point $z = b$ of the equation moves to infinity, where another singular point already is. In the series $\frac{(b)_n}{b^n} \to 1$, and one parameter disappears.

::: definition def:hygf-confluent (Confluent hypergeometric functions) {lean="none: Mathlib has the series of M, divided by a gamma factor, as a case of Complex.regularizedHGFun, but not U"}
For $a \in \mathbb{C}$, $c \in \mathbb{C} \setminus \{0, -1, -2, \dots\}$ and $z \in \mathbb{C}$ the **confluent hypergeometric function** $M$ is
$$ M(a, c, z) = \sum_{n=0}^{\infty} \frac{(a)_n}{(c)_n \, n!} \, z^n . $$ {#eq:hygf-kummer-m}
For $\operatorname{Re} a > 0$, $c \in \mathbb{C}$ and $\operatorname{Re} z > 0$ let
$$ U(a, c, z) = \frac{1}{\Gamma(a)} \int_0^\infty e^{-zt} t^{a-1} (1 + t)^{c-a-1} \, dt . $$ {#eq:hygf-kummer-u}
:::

The quotient of two terms of $M$ is $\frac{(n + a) \, z}{(n + c)(n + 1)}$. It tends to 0, so $M$ is entire in $z$. The names are Kummer's function for $M$ and Tricomi's function for $U$. Some functions that we know are cases of $M$:
$$ M(a, a, z) = e^z , \qquad \operatorname{erf} x = \frac{2x}{\sqrt\pi} \, M \big( \tfrac12, \tfrac32, -x^2 \big) , \qquad \gamma(a, x) = \frac{x^a}{a} \, M(a, a + 1, -x) . $$ {#eq:hygf-confluent-members}
The last two are @exr:hygf-erf and @exr:hygf-incomplete.

*The equation.* The coefficients $u_n$ of $M$ satisfy $(n + 1)(n + c) u_{n+1} = (n + a) u_n$. As in @prop:hygf-ode this means $\theta (\theta + c - 1) w = z (\theta + a) w$, that is
$$ z w'' + (c - z) w' - a w = 0 . $$ {#eq:hygf-kummer-equation}
The function $U$ satisfies it too. Let $\varphi(t) = e^{-zt} t^{a-1} (1 + t)^{c-a-1}$. For $w = \int_0^\infty \varphi(t) \, dt$, @lem:gmfn-parameter allows us to differentiate under the integral, and the left side of @eq:hygf-kummer-equation is
$$ \int_0^\infty \varphi(t) \, \big( z t^2 - (c - z) t - a \big) \, dt = -\int_0^\infty \frac{d}{dt} \Big( e^{-zt} t^a (1 + t)^{c-a} \Big) \, dt = 0 . $$

::: proposition prop:hygf-kummer (Kummer's transformation) {lean="none: Mathlib has the series as a case of Complex.regularizedHGFun, but no transformation"}
For $c \notin \{0, -1, -2, \dots\}$, $\; M(a, c, z) = e^z M(c - a, c, -z)$.
:::

::: proof
By the product of the two series, the coefficient of $z^n$ on the right is
$$ \sum_{k=0}^{n} \frac{(-1)^k (c - a)_k}{(c)_k \, k! \, (n - k)!} = \frac{1}{n!} \sum_{k=0}^{n} \frac{(-n)_k (c - a)_k}{(c)_k \, k!} = \frac{1}{n!} \cdot \frac{(a)_n}{(c)_n} . $$
Here we used $\frac{n!}{(n - k)!} = (-1)^k (-n)_k$ and then Vandermonde's sum (@cor:hygf-vandermonde) with $b = c - a$.
:::

For $a = -n$ with an integer $n \ge 0$, $M(a, c, z)$ is a polynomial. For $c = 1$ these are the polynomials of Laguerre, which Chapter 8 studies. @fig:hygf-confluent shows three of them, and one function that is not a polynomial.

::: figure fig:hygf-confluent {fig=n23-hygf-confluent width=0.8}
The functions $M(a, 1, x)$ for $a = -1, -2, -3$ and $a = \frac12$. For $a = -n$ the function is a polynomial of degree $n$ with $n$ positive zeros. For $a = \frac12$ it grows like $e^x/\sqrt{\pi x}$.
:::

## Large arguments

Watson's lemma is the tool for $U$. The exponents in @thm:asxp-watson are real. Here $a$ is complex, so we first prove a version with complex exponents. The proof is the same.

::: lemma lem:hygf-watson (Watson's lemma with a complex exponent) {lean="none: Mathlib has the gamma integral but no expansion of a Laplace integral"}
Let $\operatorname{Re} \alpha > 0$. Let $f \colon (0, \infty) \to \mathbb{C}$ be piecewise continuous, with $|f(t)| \le C e^{\kappa t}$ for $t \ge 1$. Suppose that $f(t) = \sum_{n < N} h_n t^{\alpha + n - 1} + O(t^{\operatorname{Re} \alpha + N - 1})$ as $t \to 0$, for each $N \ge 1$. Let $0 < \delta < \frac\pi2$. Then, uniformly for $|\operatorname{Arg} \zeta| \le \frac\pi2 - \delta$,
$$ \int_0^\infty e^{-\zeta t} f(t) \, dt \sim \zeta^{-\alpha} \sum_{n=0}^{\infty} h_n \, \Gamma(\alpha + n) \, \zeta^{-n} \qquad (\zeta \to \infty) . $$
:::

::: proof
Let $N \ge 1$, and let $f_N$ be $f$ minus the first $N$ terms. For $t \ge 1$ each term is at most $|h_n| \, t^{\operatorname{Re} \alpha + N - 1}$. So there is a constant $B$ with $|f_N(t)| \le B \, t^{\operatorname{Re} \alpha + N - 1} e^{\kappa_1 t}$ for all $t > 0$, where $\kappa_1 = \max(\kappa, 0)$. For $|\operatorname{Arg} \zeta| \le \frac\pi2 - \delta$ we have $\operatorname{Re} \zeta \ge |\zeta| \sin \delta$. If $|\zeta| \sin \delta \ge 2 \kappa_1$, then
$$ \bigg| \int_0^\infty e^{-\zeta t} f_N(t) \, dt \bigg| \le B \, \frac{\Gamma(\operatorname{Re} \alpha + N)}{(\operatorname{Re} \zeta - \kappa_1)^{\operatorname{Re} \alpha + N}} \le B \, \Gamma(\operatorname{Re} \alpha + N) \Big( \frac{2}{|\zeta| \sin \delta} \Big)^{\operatorname{Re} \alpha + N} . $$
This is $O(|\zeta^{-\alpha - N}|)$, because $|\zeta^{-\alpha}|$ and $|\zeta|^{-\operatorname{Re} \alpha}$ differ by a bounded factor. The first $N$ terms give $h_n \Gamma(\alpha + n) \zeta^{-\alpha - n}$. This formula is the gamma integral for $\zeta > 0$, and both sides are holomorphic for $\operatorname{Re} \zeta > 0$.
:::

::: theorem thm:hygf-confluent-asymptotic (Confluent functions at infinity) {lean="none: Mathlib has the series of M as a case of Complex.regularizedHGFun, but no expansion at infinity"}
Let $0 < \delta < \frac\pi2$.

1. Let $\operatorname{Re} a > 0$ and $c \in \mathbb{C}$. The function $U(a, c, z)$ has a holomorphic continuation from $\operatorname{Re} z > 0$ to the sector $|\arg z| < \frac{3\pi}{2}$, and uniformly for $|\arg z| \le \frac{3\pi}{2} - \delta$
$$ U(a, c, z) \sim z^{-a} \sum_{n=0}^{\infty} \frac{(a)_n (a - c + 1)_n}{n!} \, (-z)^{-n} \qquad (z \to \infty) . $$ {#eq:hygf-u-asymptotic}
2. Let $a$ and $c$ not be in $\{0, -1, -2, \dots\}$. Uniformly for $|\operatorname{Arg} z| \le \frac\pi2 - \delta$
$$ M(a, c, z) \sim \frac{\Gamma(c)}{\Gamma(a)} \, e^z z^{a - c} \sum_{n=0}^{\infty} \frac{(1 - a)_n (c - a)_n}{n!} \, z^{-n} \qquad (z \to \infty) . $$ {#eq:hygf-m-asymptotic}
:::

In part 1 the sector is wider than a full turn. So points $z$ with $\arg z$ and $\arg z - 2\pi$ are different here. The sector lies on the surface of the logarithm, and $z^s = e^{s (\ln |z| + i \arg z)}$ with the given argument.

::: proof
*Part 1, the continuation.* The function $f(t) = t^{a-1} (1 + t)^{c-a-1}$ is holomorphic in the slit plane, that is for $|\arg t| < \pi$. The plan is to turn the path of integration. For $|\gamma| < \pi$ let
$$ U_\gamma(z) = \frac{1}{\Gamma(a)} \int_0^\infty e^{-z e^{i\gamma} r} f(e^{i\gamma} r) \, e^{i\gamma} \, dr , \qquad |\arg z + \gamma| < \frac\pi2 . $$
This is the integral of $e^{-zt} f(t)$ along the ray $\arg t = \gamma$. It converges, because $\operatorname{Re}(z e^{i\gamma}) > 0$ and $f$ grows at most like a power. By @lem:gmfn-parameter, $U_\gamma$ is holomorphic in its sector, and $U_0 = U$.

Let $\gamma_1 < \gamma_2$, and let $z$ be in the sectors of both. For all $\gamma$ between them $\cos(\arg z + \gamma) \ge \eta$ with some $\eta > 0$. By Cauchy's theorem (@thm:cint-simply-connected) the integrals of $e^{-zt} f(t)$ along the two rays from $|t| = r$ to $|t| = R$ differ by the integrals along two arcs. The large arc gives at most $C R^{K} e^{-\eta |z| R}$ with constants $C$ and $K$, and the small arc gives $O(r^{\operatorname{Re} a})$. Both tend to 0 as $R \to \infty$ and $r \to 0$. So $U_{\gamma_1}(z) = U_{\gamma_2}(z)$. The sectors for $|\gamma| < \pi$ cover $|\arg z| < \frac{3\pi}{2}$, and together the functions $U_\gamma$ are one holomorphic function there.

*Part 1, the expansion.* Near $t = 0$ we have $f(t) = \sum_n \frac{(-1)^n (a - c + 1)_n}{n!} t^{a + n - 1}$. We use @lem:hygf-watson for the function $f(e^{i\gamma} r) e^{i\gamma}$ of $r$, with $\alpha = a$ and $\zeta = z e^{i\gamma}$. Its coefficients contain the factor $e^{i\gamma(a + n)}$, and $\zeta^{-a-n} = e^{-i\gamma(a + n)} z^{-a-n}$. So for each $\gamma$ the lemma gives the same terms
$$ \frac{\Gamma(a + n)}{\Gamma(a)} \cdot \frac{(-1)^n (a - c + 1)_n}{n!} \, z^{-a-n} = \frac{(a)_n (a - c + 1)_n}{n!} \, z^{-a} (-z)^{-n} , $$
uniformly for $|\arg z + \gamma| \le \frac\pi2 - \frac\delta2$. The five values $\gamma = 0$, $\pm \frac\pi2$, $\pm (\pi - \frac\delta2)$ together cover $|\arg z| \le \frac{3\pi}{2} - \delta$.

*Part 2 for $\operatorname{Re} c > \operatorname{Re} a > 0$.* As in the proof of @thm:hygf-euler-integral, but with the series of $e^{zt}$, we get
$$ M(a, c, z) = \frac{\Gamma(c)}{\Gamma(a) \Gamma(c - a)} \int_0^1 e^{zt} t^{a-1} (1 - t)^{c-a-1} \, dt = \frac{\Gamma(c) \, e^z}{\Gamma(a) \Gamma(c - a)} \int_0^1 e^{-zt} t^{c-a-1} (1 - t)^{a-1} \, dt . $$ {#eq:hygf-m-integral}
The part of the last integral over $[\frac12, 1]$ is $O(e^{-\operatorname{Re} z/2})$, which is smaller than each power of $\frac1z$ in the sector. For the part over $(0, \frac12]$ we use @lem:hygf-watson with $\alpha = c - a$ and $h_n = \frac{(1 - a)_n}{n!}$. This gives @eq:hygf-m-asymptotic.

*Part 2 in general.* As in @eq:hygf-raise-c and @eq:hygf-raise-b, a comparison of coefficients shows
$$ \begin{aligned} M(a, c, z) &= M(a, c + 1, z) + \tfrac{a}{c (c + 1)} \, z \, M(a + 1, c + 2, z) , \\ M(a, c, z) &= M(a + 1, c + 1, z) - \tfrac{c - a}{c (c + 1)} \, z \, M(a + 1, c + 2, z) . \end{aligned} $$ {#eq:hygf-confluent-raise}
We suppose that @eq:hygf-m-asymptotic holds for the two functions on the right of the first line. Then the left side has an expansion $\frac{\Gamma(c)}{\Gamma(a)} e^z z^{a-c} \sum_n p_n z^{-n}$ in which $p_n$ is a polynomial in $a$ and $c$. For $\operatorname{Re} c > \operatorname{Re} a > 0$ we know that $p_n = \frac{(1 - a)_n (c - a)_n}{n!}$, because the coefficients of an expansion are unique. Two polynomials that agree on an open set are equal, so this holds for all $a$ and $c$. For the second line $p_n$ is a rational function of $a$ and $c$ with the denominator $a$, and the same argument works. Now we proceed as in the proof of @thm:hygf-continuation. The first line raises $c - a$ and proves the claim for $\operatorname{Re} a > 0$ and all $c$. Then the second line raises $a$ and proves it for all $a \notin \{0, -1, -2, \dots\}$.
:::

In the left half-plane the expansion of $M$ follows from Kummer's transformation. There $M$ has the size of $z^{-a}$, if $c - a$ is not in $\{0, -1, -2, \dots\}$. So $M$ grows like $e^z$ on one side and like a power on the other side, and @sec:asxp-stokes explains such a change. The function $U$ is the solution of @eq:hygf-kummer-equation that does not contain $e^z$ as $z \to +\infty$. This property determines it up to a factor, because $M$ and $U$ are independent (@exr:hygf-wronskian).

::: example ex:hygf-u-ten (A value of U)
For $a = c = 1$ we have $U(1, 1, z) = \int_0^\infty \frac{e^{-zt}}{1 + t} \, dt$, and by @eq:asxp-integral-laplace this is $\frac1z S(\frac1z)$ with the function $S$ of Chapter 5. The expansion is $\frac1z \big( 1 - \frac1z + \frac{2}{z^2} - \frac{6}{z^3} + \cdots \big)$. At $z = 10$ four terms give $0.0914$, and $U(1, 1, 10) = 0.0915633$. The error $-0.00016$ is smaller than the first omitted term $0.00024$.

For $M(\frac12, 1, 10)$ three terms of @eq:hygf-m-asymptotic give $\frac{e^{10}}{\sqrt{10 \pi}} \big( 1 + \frac{1}{40} + \frac{9}{3200} \big) = 4039.09$, and the value is $4042.75$.
:::

## Bessel functions

Bessel's functions belong to the confluent family, with an imaginary argument. Let $\nu$ be real with $2\nu \notin \{-1, -2, -3, \dots\}$. For $x > 0$ and the function $J_\nu$ of @def:frob-bessel,
$$ J_\nu(x) = \frac{(x/2)^\nu}{\Gamma(\nu + 1)} \, e^{-ix} \, M \big( \nu + \tfrac12, 2\nu + 1, 2ix \big) . $$ {#eq:hygf-bessel}
For the proof let $w(z) = M(\nu + \frac12, 2\nu + 1, z)$ and $f(x) = e^{-ix} w(2ix)$. We put $w = e^{ix} f$ into @eq:hygf-kummer-equation with $z = 2ix$, multiply by $2i e^{-ix}$, and get
$$ x f'' + (2\nu + 1) f' + x f = 0 , \qquad f(0) = 1 . $$
For a power series $f = \sum f_n x^n$ this says $n (n + 2\nu) f_n = -f_{n-2}$ for $n \ge 1$, with $f_{-1} = 0$. The factor $n (n + 2\nu)$ is not 0. So $f_n = 0$ for odd $n$, and $f_{2m} = \frac{(-1)^m}{4^m \, m! \, (\nu + 1)_m}$. This is the series @eq:frob-bessel-series without the factor $\frac{(x/2)^\nu}{\Gamma(\nu + 1)}$.

::: check chk:hygf-confluent
1. Use Kummer's transformation to write $\operatorname{erf} x$ as $e^{-x^2}$ times a series with positive terms.
2. What is the leading term of $M(2, 5, -x)$ as $x \to \infty$?
3. For which $a$ and $c$ does the series in @eq:hygf-u-asymptotic end, and why is it then the exact value of $U$? Try $a - c + 1 = 0$ first.
:::
