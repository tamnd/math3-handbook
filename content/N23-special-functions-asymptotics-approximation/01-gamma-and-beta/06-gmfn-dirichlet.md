---
title: Integrals over a simplex
---

## Dirichlet's integral

The beta function is an integral over the interval $0 < x < 1$ with a power of $x$ and a power of $1 - x$. Dirichlet replaced the interval by the simplex
$$ S_d = \{ x \in \mathbb{R}^d : x_1 > 0, \dots, x_d > 0 , \; x_1 + \dots + x_d < 1 \} . $$ {#eq:gmfn-simplex}
@fig:gmfn-simplex shows $S_3$. The cut at the height $x_3 = y$ is a triangle that is similar to $S_2$, with the ratio $1 - y$. The proof uses this fact.

::: figure fig:gmfn-simplex {fig=n23-gmfn-simplex width=0.6}
The simplex $S_3$ with the vertices $0$, $(1, 0, 0)$, $(0, 1, 0)$ and $(0, 0, 1)$, and the cut at the height $x_3 = y$ with $y = 0.4$ (filled). The cut is the set $(1 - y) S_2$. Its sides on the coordinate planes have the length $1 - y = 0.6$.
:::

::: theorem thm:gmfn-dirichlet (Dirichlet's integral) {lean="none: Mathlib has the beta integral as Complex.Gamma_mul_Gamma_eq_betaIntegral and no integral over a simplex"}
Let $d \ge 1$, and let $a_0, a_1, \dots, a_d$ be complex numbers with $\operatorname{Re} a_i > 0$. Then
$$ \int_{S_d} x_1^{a_1 - 1} \cdots x_d^{a_d - 1} \, (1 - x_1 - \dots - x_d)^{a_0 - 1} \, dx = \frac{\Gamma(a_0) \, \Gamma(a_1) \cdots \Gamma(a_d)}{\Gamma(a_0 + a_1 + \dots + a_d)} , $$ {#eq:gmfn-dirichlet}
and the integral converges absolutely.
:::

This is **Dirichlet's simplex integral**. The right side does not change when we permute $a_0, \dots, a_d$. The number $x_0 = 1 - x_1 - \dots - x_d$ has the same role as the other coordinates.

::: proof
We use induction on $d$. For $d = 1$ the formula is $B(a_1, a_0) = \Gamma(a_1) \Gamma(a_0) / \Gamma(a_1 + a_0)$, and this is @prop:gz-beta-gamma.

Let $d \ge 2$, and let the theorem be true for $d - 1$. First let all $a_i$ be real. The integrand is positive, so Tonelli's theorem (@thm:fub-tonelli) allows us to integrate first over $x_1, \dots, x_{d-1}$ and then over $x_d = y$. For $0 < y < 1$ the point $(x_1, \dots, x_{d-1}, y)$ is in $S_d$ exactly when $(x_1, \dots, x_{d-1}) = (1 - y) u$ with $u \in S_{d-1}$. We substitute this (@prop:lint-translation). Then $1 - x_1 - \dots - x_{d-1} - y = (1 - y)(1 - u_1 - \dots - u_{d-1})$, and $dx_1 \cdots dx_{d-1} = (1 - y)^{d-1} du$. The powers of $1 - y$ have the exponents $a_1 - 1, \dots, a_{d-1} - 1$, $a_0 - 1$ and $d - 1$, and their sum is $s - 1$ with $s = a_0 + a_1 + \dots + a_{d-1}$. So the integral is
$$ \int_0^1 y^{a_d - 1} (1 - y)^{s - 1} \, dy \; \int_{S_{d-1}} u_1^{a_1 - 1} \cdots u_{d-1}^{a_{d-1} - 1} \, (1 - u_1 - \dots - u_{d-1})^{a_0 - 1} \, du . $$
The first integral is $B(a_d, s) = \Gamma(a_d) \Gamma(s) / \Gamma(s + a_d)$. The second one is $\Gamma(a_0) \cdots \Gamma(a_{d-1}) / \Gamma(s)$ by the hypothesis of the induction. The factor $\Gamma(s)$ cancels, and the formula for $d$ follows. In particular, the integral is finite.

Now let the $a_i$ be complex. The modulus of the integrand is the integrand with $\operatorname{Re} a_i$ in place of $a_i$, and by the first case its integral is finite. So Fubini's theorem (@thm:fub-fubini) replaces Tonelli's theorem, and the same computation holds.
:::

::: example ex:gmfn-triangle-moments (Moments of a triangle)
Let $d = 2$ and $a_0 = 1$. For integers $j, k \ge 0$, @eq:gmfn-dirichlet gives
$$ \int_{S_2} x^j y^k \, dx \, dy = \frac{j! \, k!}{(j + k + 2)!} . $$
For $j = k = 0$ this is the area $\frac12$. For $j = 1$ and $k = 0$ it is $\frac16$, so the mean value of $x$ on the triangle is $\frac13$. For $j = k = 1$ it is $\frac{1}{24}$. A direct computation agrees: $\int_0^1 x \, \frac{(1 - x)^2}{2} \, dx = \frac12 B(2, 3) = \frac{1}{24}$.
:::

## Volumes

Dirichlet used his integral to find volumes. For $p > 0$ let
$$ B_p^d = \{ x \in \mathbb{R}^d : |x_1|^p + \dots + |x_d|^p \le 1 \} . $$ {#eq:gmfn-p-ball}
@fig:gmfn-p-balls shows four of these sets in the plane. For $p \ge 1$ the set is convex. For $p < 1$ and $d \ge 2$ it is not.

::: figure fig:gmfn-p-balls {fig=n23-gmfn-p-balls width=0.55}
The curves $|x|^p + |y|^p = 1$ for $p = \frac12$, $1$, $2$ and $4$, from the inside to the outside. The areas inside are $\frac23$, $2$, $\pi$ and $3.7081$. As $p \to \infty$ the sets fill the square $|x| \le 1$, $|y| \le 1$ with the area $4$.
:::

::: corollary cor:gmfn-p-balls (Volumes) {lean="none: Mathlib has these volumes as MeasureTheory.volume_sum_rpow_le for exponents p of at least 1, and the case p < 1 is new"}
For $p > 0$ and each integer $d \ge 1$, the volume of $B_p^d$ is
$$ \frac{\big( 2 \, \Gamma(1 + \frac1p) \big)^d}{\Gamma(1 + \frac dp)} . $$ {#eq:gmfn-p-volume}
:::

::: proof
The coordinate planes have the volume 0. The set of all $x$ with $\sum |x_i|^p = 1$ has the volume 0 as well: for fixed $x_1, \dots, x_{d-1}$ there are at most two values of $x_d$, so Tonelli's theorem gives the integral 0. By symmetry, the volume is $2^d$ times the volume of the set of all $x$ with $x_i > 0$ and $\sum x_i^p < 1$.

We write this last volume as an iterated integral over $x_1, \dots, x_d \in (0, \infty)$ of a function with the values 0 and 1. In each variable, one after another, we substitute $x_i = u_i^{1/p}$ with $dx_i = \frac1p u_i^{1/p - 1} \, du_i$ (@thm:cvar-change-of-variables in one variable). Tonelli's theorem allows each order of integration, because everything is positive. The result is
$$ \frac{1}{p^d} \int_{S_d} u_1^{\frac1p - 1} \cdots u_d^{\frac1p - 1} \, du = \frac{1}{p^d} \cdot \frac{\Gamma(\frac1p)^d \, \Gamma(1)}{\Gamma(1 + \frac dp)} , $$
by @thm:gmfn-dirichlet with $a_0 = 1$ and $a_1 = \dots = a_d = \frac1p$. We multiply by $2^d$ and use $\frac1p \Gamma(\frac1p) = \Gamma(1 + \frac1p)$.
:::

For $p = 2$ we have $2 \Gamma(\frac32) = \sqrt\pi$, and the volume is $\pi^{d/2} / \Gamma(1 + \frac d2)$. This agrees with @thm:volume-ball: for $d = 2k$ it is $\pi^k / k!$. For $d = 2k + 1$ it is the second formula there, because $\Gamma(k + \frac32) = \frac{1 \cdot 3 \cdots (2k + 1)}{2^{k+1}} \sqrt\pi$. For $p = 1$ the volume is $2^d / d!$. For fixed $d$ and $p \to \infty$ it tends to $2^d$, the volume of the cube.

::: example ex:gmfn-cubic-ball (A ball for the third power)
The set $|x|^3 + |y|^3 + |z|^3 \le 1$ has $d = p = 3$. Its volume is
$$ \frac{\big( 2 \, \Gamma(\frac43) \big)^3}{\Gamma(2)} = 8 \cdot 0.8929795116^3 = 5.6965835415 . $$
It lies between the ball ($\frac{4\pi}{3} = 4.1888$) and the cube ($8$).
:::

::: check chk:gmfn-dirichlet
1. Which formula does @thm:gmfn-dirichlet give for the volume of $S_d$?
2. Compute $\int_{S_3} x_1 x_2 x_3 \, dx$.
3. Compute the area of the set $\sqrt{|x|} + \sqrt{|y|} \le 1$ from @cor:gmfn-p-balls and check it with an integral of one variable.
:::
