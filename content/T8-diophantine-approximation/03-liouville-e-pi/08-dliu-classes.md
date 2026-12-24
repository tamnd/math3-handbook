---
title: Mahler's classes
---

Fractions are the roots of integer polynomials of degree $1$. Mahler sorted the real numbers by the values of integer polynomials of all degrees. If $\lvert P(\xi)\rvert$ is small and not $0$, how large must the coefficients of $P$ be?

The height $H(P)$ of an integer polynomial $P$ is the largest absolute value of its coefficients. For a real number $\xi$ and $n \geq 1$ let $w_n(\xi) \in [0, \infty]$ be the least upper bound of the $w \geq 0$ for which
$$ 0 < \lvert P(\xi)\rvert < H(P)^{-w} $$ {#eq:dliu-mahler}
holds for infinitely many integer polynomials $P$ of degree at most $n$, and $0$ if there is no such $w$. Let $w(\xi) = \limsup_{n \to \infty}w_n(\xi)/n$.

::: definition def:dliu-mahler-classes (Mahler's classes)
A real number $\xi$ is

- an A-number if $w(\xi) = 0$;
- an S-number if $0 < w(\xi) < \infty$;
- a T-number if $w(\xi) = \infty$ and $w_n(\xi) < \infty$ for every $n$;
- a U-number if $w_n(\xi) = \infty$ for some $n$.
:::

A real number is in exactly one class, since $w_n(\xi) = \infty$ gives $w_{n'}(\xi) = \infty$ for all $n' \geq n$. The A-numbers are the real algebraic numbers [@ooto2019]. The Liouville numbers belong to the last class.

::: proposition prop:dliu-u-numbers (Degree one) {lean="none: Mathlib has no classes of Mahler"}
Let $\xi$ be irrational. Then $w_1(\xi) = \mu(\xi) - 1$. In particular each Liouville number is a U-number.
:::

::: proof
Let $P = qx - p$ with $q \geq 1$ and $\lvert P(\xi)\rvert < 1$. Then $\lvert P(\xi)\rvert = q\lvert\xi - p/q\rvert$, and $q \leq H(P) \leq (\lvert\xi\rvert + 1)q$. So up to a constant factor $H(P)$ is $q$. The constant does not change an exponent, because $H(P)$ is unbounded in both problems.

If $\nu < \mu(\xi)$ and $\nu > 1$, then infinitely many $p/q$ in lowest terms satisfy $q\lvert\xi - p/q\rvert < q^{-(\nu-1)}$. So $w_1(\xi) \geq \mu(\xi) - 1$.

Conversely let $w > 0$, and let infinitely many $P$ of degree at most $1$ satisfy @eq:dliu-mahler. Constants do not satisfy it, because their absolute value is at least $1$. With $-P$ in place of $P$ we may take $q \geq 1$. Write $P = kP_0$ with $k \geq 1$ and coprime coefficients of $P_0$. Then $P_0$ also satisfies @eq:dliu-mahler. If only finitely many $P_0$ occurred, then one of them would occur with infinitely many $k$. But $\lvert P_0(\xi)\rvert < k^{-1-w}H(P_0)^{-w}$ for all these $k$ is false, because $P_0(\xi) \neq 0$. So there are infinitely many fractions in lowest terms, and $\mu(\xi) \geq w + 1$.

For a Liouville number $\mu(\xi) = \infty$ by @prop:dliu-measure-exponent, so $w_1(\xi) = \infty$.
:::

Which class is the typical one? By @thm:dliu-residual-null almost no number is a Liouville number. Much more is true.

::: theorem thm:dliu-almost-s (Almost every number is an S-number, stated) {lean="none: not in Mathlib"}
Almost every real number, in the sense of Lebesgue measure, is an S-number.
:::

::: theorem thm:dliu-e-s (Popken, stated) {lean="none: not in Mathlib"}
The number $e$ is an S-number.
:::

Both are in the introduction of [@ooto2019], with the sources. The first belongs to Mahler's theory [@mahler1932], and the second is from Popken's work [@popken1929]. The class is stable: two transcendental real numbers that are roots of one polynomial equation $P(x, y) = 0$ with integer coefficients, $P \neq 0$, are in the same class [@ooto2019]. As $L$ is a U-number and $e$ is an S-number, there is no such equation between $e$ and Liouville's constant. The first T-numbers were found by Schmidt, more than thirty years after Mahler's definition.

::: remark rem:dliu-transcendence-measure (Measures of transcendence)
Let $\xi$ be transcendental. A **measure of transcendence** of $\xi$ is a lower bound $\lvert P(\xi)\rvert \geq \Phi(n, H)$ with a function $\Phi > 0$ that holds for all integer polynomials $P \neq 0$ with degree at most $n$ and height at most $H$. For $n = 1$ it contains a measure of irrationality. The inequality @eq:dliu-eta gives such a function for $\xi = e$: divide each of the finitely many $P$ by a power of $x$, choose the prime for it as before @eq:dliu-eta, and take the least bound. Mahler also gave explicit bounds for the approximation of $\pi$ [@mahler1953].
:::

::: check chk:dliu-classes
1. Let $\xi$ be a real algebraic number of degree $2$. Which class contains it, and what is $w_1(\xi)$?
2. Is $\pi$ a U-number because of a polynomial of degree $1$? Use @cor:dliu-pi-measure.
3. Can $L + e$ be algebraic?
:::
