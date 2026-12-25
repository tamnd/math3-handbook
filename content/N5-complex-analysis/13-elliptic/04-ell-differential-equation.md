---
title: The differential equation
---

The functions $\wp$ and $\wp'$ are not independent. The square of $\wp'$ is a cubic polynomial in $\wp$, and every elliptic function is a rational expression in the two. They turn the analysis of elliptic functions into the algebra of one cubic equation.

## The equation

We write $g_2 = 60 G_4$ and $g_3 = 140 G_6$, with the Eisenstein series of @def:ell-eisenstein. These two numbers are the *invariants* of the lattice, and we write $g_2(\Lambda)$ and $g_3(\Lambda)$ when the lattice matters.

::: theorem thm:ell-differential-equation (The differential equation of ℘)
For all $z \notin \Lambda$,
$$ \wp'(z)^2 = 4 \wp(z)^3 - g_2 \wp(z) - g_3 . $$ {#eq:ell-differential-equation}
:::

::: proof
By @eq:ell-wp-laurent, near $0$,
$$ \wp(z) = z^{-2} + 3 G_4 z^2 + 5 G_6 z^4 + O(z^6) , \qquad \wp'(z) = -2 z^{-3} + 6 G_4 z + 20 G_6 z^3 + O(z^5) . $$
We square and cube these series and keep the terms up to $z^0$:
$$ \wp'(z)^2 = 4 z^{-6} - 24 G_4 z^{-2} - 80 G_6 + O(z^2) , \qquad \wp(z)^3 = z^{-6} + 9 G_4 z^{-2} + 15 G_6 + O(z^2) . $$
So
$$ \wp'(z)^2 - 4 \wp(z)^3 = -60 G_4 z^{-2} - 140 G_6 + O(z^2) = -g_2 \wp(z) - g_3 + O(z^2) , $$
since $g_2 \wp(z) = 60 G_4 z^{-2} + O(z^2)$. The function $F = \wp'^2 - 4\wp^3 + g_2 \wp + g_3$ is elliptic, and its only possible poles are the lattice points. At $0$ it is $O(z^2)$, so the singularity is removable and $F(0) = 0$. By periodicity the same holds at every lattice point. By @thm:ell-liouville-constant $F$ is constant, and the constant is $F(0) = 0$.
:::

::: lean thm:ell-differential-equation
:::

The same method gives more relations. Differentiate @eq:ell-differential-equation and divide by $2\wp'$, which is not the zero function:
$$ \wp'' = 6 \wp^2 - \frac{g_2}{2} . $$ {#eq:ell-wp-second}
Comparing coefficients in @eq:ell-wp-second gives all $G_{2k}$ for $k \ge 4$ as polynomials in $G_4$ and $G_6$. @exr:ell-g8 finds $G_8 = \frac37 G_4^2$.

The equation is a check for numerical work. @alg:ell-wp computes $\wp$, $\wp'$, $g_2$ and $g_3$ by truncated sums, and @exr:ell-wp-compute tests @eq:ell-differential-equation with them.

## The three roots

::: proposition prop:ell-distinct-roots (The half periods) {lean="none: this library has only that the derivative is zero at the half periods, not that the three values are distinct"}
Let $e_1 = \wp(\frac{\omega_1}{2})$, $e_2 = \wp(\frac{\omega_1 + \omega_2}{2})$ and $e_3 = \wp(\frac{\omega_2}{2})$. Then $\wp'$ has simple zeros at the three half periods and no other zeros in a fundamental parallelogram. The numbers $e_1, e_2, e_3$ are distinct, and
$$ 4x^3 - g_2 x - g_3 = 4 (x - e_1)(x - e_2)(x - e_3) . $$ {#eq:ell-roots}
So $e_1 + e_2 + e_3 = 0$, and the discriminant $\Delta = g_2^3 - 27 g_3^2$ is not $0$.
:::

::: proof
Let $u$ be a half period, so $2u \in \Lambda$ and $u \notin \Lambda$. Then $-u \equiv u$, and since $\wp'$ is odd and elliptic, $\wp'(u) = \wp'(-u) = -\wp'(u)$. So $\wp'(u) = 0$. The three half periods are not congruent to each other. By @thm:ell-zeros-poles $\wp'$ has exactly three zeros in a fundamental parallelogram, since its order is $3$. So these are all its zeros, and each is simple.

The function $\wp - e_1$ vanishes at $\frac{\omega_1}{2}$, and so does its derivative $\wp'$. So $\frac{\omega_1}{2}$ is a zero of order at least $2$. The order of $\wp - e_1$ is $2$, so by @thm:ell-zeros-poles it has no other zero in a fundamental parallelogram. In particular $\wp(\frac{\omega_1 + \omega_2}{2}) \ne e_1$ and $\wp(\frac{\omega_2}{2}) \ne e_1$. The same argument for $e_2$ shows $e_2 \ne e_3$.

By @eq:ell-differential-equation each $e_j$ is a root of $4x^3 - g_2 x - g_3$, since $\wp'$ vanishes at the half periods. A cubic with three distinct roots $e_1, e_2, e_3$ and leading coefficient $4$ is @eq:ell-roots. The coefficient of $x^2$ is $0$, so $e_1 + e_2 + e_3 = 0$. Up to a positive factor, the discriminant of the cubic is $\Delta$, and it is not $0$ since the roots are distinct.
:::

For a lattice with $\bar\Lambda = \Lambda$, such as a rectangular lattice $\mathbb{Z} \omega_1 + \mathbb{Z} \omega_2$ with $\omega_1 > 0$ and $\omega_2 \in i \mathbb{R}$, the invariants $g_2$ and $g_3$ are real. In @fig:ell-wp-real the three roots are $e_1 > e_2 > e_3$, with $e_1$ the least value of $\wp$ on the real axis.

## Every elliptic function comes from ℘

::: theorem thm:ell-rational-in-wp (Elliptic functions are rational in ℘ and ℘′) {lean="none: needs the zeros and poles of the Weierstrass function with their orders; the proof is long"}
Every elliptic function $f$ for $\Lambda$ can be written as
$$ f = R_1(\wp) + \wp' \, R_2(\wp) $$ {#eq:ell-rational-in-wp}
with rational functions $R_1$ and $R_2$. If $f$ is even, then $f = R_1(\wp)$.
:::

::: proof
Write $f(z) = \frac{f(z) + f(-z)}{2} + \frac{f(z) - f(-z)}{2}$. The first part is even. The second part is odd, and its quotient by the odd function $\wp'$ is even. So it is enough to show that an even elliptic function $f \ne 0$ is a rational function of $\wp$.

Look at the zeros and poles of $f$ that are not lattice points. Write $\operatorname{ord}_a f$ for the order of a zero at $a$, or minus the order of a pole. Since $f$ is even, $\operatorname{ord}_{-a} f = \operatorname{ord}_a f$. If $a$ is a half period, then $f(a + u) = f(-a - u) = f(a - u)$, so $u \mapsto f(a + u)$ is even, and $\operatorname{ord}_a f$ is even.

Now collect the factors. Take one point $a$ from each pair $\{ a, -a \}$ of non-congruent zeros or poles in a fundamental parallelogram that are not half periods. Give it the factor $(\wp - \wp(a))^{\operatorname{ord}_a f}$. For each half period $u$ with $\operatorname{ord}_u f \ne 0$, take the factor $(\wp - \wp(u))^{\operatorname{ord}_u f / 2}$. Let $g$ be the product of all these factors. For $a$ not a half period, $\wp - \wp(a)$ has simple zeros at $a$ and $-a$, which are not congruent. For a half period $u$ it has a double zero at $u$. In both cases its only poles are the lattice points.

So $f/g$ is elliptic, and its zeros and poles can only be lattice points. If it were not constant, it would have a pole at $0$ and, by @thm:ell-zeros-poles, a zero in the fundamental parallelogram as well. That zero would have to be at $0$ too, which is impossible. So $f/g$ is a constant $c$, and $f = c \, g$ is a rational function of $\wp$.
:::

The proof is constructive: it needs only the zeros and the poles of $f$. For example, $\wp(2z)$ is even and elliptic, so it is a rational function of $\wp(z)$; @exr:ell-duplication finds it. The odd function $\wp'(z)^{-1}$ equals $\wp' \cdot \frac{1}{\wp'^2} = \wp' \cdot \frac{1}{4\wp^3 - g_2\wp - g_3}$, a form @eq:ell-rational-in-wp with $R_1 = 0$.

::: check chk:ell-differential-equation
For the square lattice $\mathbb{Z} + \mathbb{Z} i$ we found $e_2 = 0$ and $e_3 = -e_1$. (a) Express $g_2$ and $g_3$ in terms of $e_1$. (b) With $e_1 \approx 6.8752$ from @fig:ell-wp-real, compute $g_2$. (c) What is $\wp''$ at the half period $\frac12$?
:::
