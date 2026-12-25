---
title: Dirichlet series
---

The zeta function $\zeta(s) = \sum m^{-s}$ of N5 has a pole at $s = 1$ with residue $1$. The sum of its first $m$ coefficients is $m$. We show that this is no accident: when the coefficients add up to about $cm$, the series has a pole at $1$ with residue $c$.

## Half planes

::: definition def:dzet-dirichlet-series (Dirichlet series)
A **Dirichlet series** is a series of the form
$$ f(s) = \sum_{m=1}^{\infty} \frac{a_m}{m^s}, \qquad m^s = e^{s\log m} , $$
with complex coefficients $a_m$ and a complex variable $s$.
:::

::: lean def:dzet-dirichlet-series
:::

We write $\operatorname{Re} s$ for the real part of $s$. The absolute value of $m^{-s}$ is $m^{-\operatorname{Re} s}$. A power series converges in a disc. For a Dirichlet series the disc becomes a half plane, and convergence at one point gives convergence in the whole half plane to its right.

::: proposition prop:dzet-half-plane (Convergence in a half plane) {lean="none: convergence from bounds on the signed partial sums is not in Mathlib, whose test for L-series bounds the sums of the absolute values"}
Let $A(m) = a_1 + \dots + a_m$.

1. Suppose that there are real numbers $C$ and $b \geq 0$ with $\lvert A(m) \rvert \leq Cm^b$ for all $m \geq 1$. Then the series $\sum a_mm^{-s}$ converges for all $s$ with $\operatorname{Re} s > b$. The convergence is uniform on compact subsets of this half plane, and the sum is holomorphic there.
2. Suppose that the series converges at one point $s_0$. Then it converges for all $s$ with $\operatorname{Re} s > \operatorname{Re} s_0$, uniformly on compact subsets of this half plane.
:::

@exr:dzet-half-plane asks for the proof. It uses summation by parts and the theorem of Weierstrass (N5, @thm:cif-weierstrass).

The half plane can be empty, as for $\sum m!\,m^{-s}$, and it can be the whole plane, as for $\sum m^{-s}/m!$. Convergence need not be absolute. For $a_m = (-1)^{m-1}$ the sums $A(m)$ are $1$ and $0$, so $\sum (-1)^{m-1}m^{-s}$ converges for $\operatorname{Re} s > 0$. It converges absolutely only for $\operatorname{Re} s > 1$. If all $a_m$ are real and $a_m \geq 0$, then convergence at a real point $s_0$ gives absolute convergence for $\operatorname{Re} s \geq s_0$.

Two series that converge absolutely can be multiplied. Since $m^{-s}m'^{-s} = (mm')^{-s}$, we get
$$ \sum_{m=1}^{\infty}\frac{a_m}{m^s} \cdot \sum_{m=1}^{\infty}\frac{b_m}{m^s} = \sum_{m=1}^{\infty}\frac{c_m}{m^s}, \qquad c_m = \sum_{d \mid m} a_db_{m/d} . $$ {#eq:dzet-product}
So @eq:dzet-gauss-coefficients says that $\sum a_mm^{-s}$ is the product of $\zeta(s)$ and $\sum \chi_{-4}(m)m^{-s}$ for $\operatorname{Re} s > 1$.

## From a count to a pole

::: theorem thm:dzet-tauberian-easy (The mean of the coefficients is the residue) {lean="none: Mathlib has the limit only along the real axis, but not the holomorphic continuation"}
Let $\sum a_mm^{-s}$ be a Dirichlet series and $A(m) = a_1 + \dots + a_m$. Suppose that there are a complex number $c$ and real numbers $C$ and $b$ with $0 \leq b < 1$ and
$$ \lvert A(m) - cm \rvert \leq Cm^b \qquad \text{for all } m \geq 1 . $$
Then the series converges for $\operatorname{Re} s > 1$ to a holomorphic function $f$, and
$$ f(s) - \frac{c}{s - 1} $$
extends to a holomorphic function on the half plane $\operatorname{Re} s > b$. So for $c \neq 0$ the function $f$ has a simple pole at $s = 1$ with residue $c$, and for $c = 0$ it is holomorphic at $s = 1$.
:::

::: proof
We have $\lvert A(m) \rvert \leq (\lvert c \rvert + C)m$ for $m \geq 1$, because $m^b \leq m$. So the series converges for $\operatorname{Re} s > 1$ by part 1 of @prop:dzet-half-plane. In this half plane the series of $\zeta(s)$ converges too, and
$$ f(s) = c\,\zeta(s) + \sum_{m=1}^{\infty}\frac{a_m - c}{m^s} . $$ {#eq:dzet-split}
The first $m$ coefficients of the last series have the sum $A(m) - cm$. By part 1 of @prop:dzet-half-plane this series converges for $\operatorname{Re} s > b$, and its sum is holomorphic there. The function $\zeta(s) - \frac{1}{s-1}$ extends to a holomorphic function on $\operatorname{Re} s > 0$ (N5, @thm:gz-zeta-continuation). Since $b \geq 0$, it is holomorphic on $\operatorname{Re} s > b$. By @eq:dzet-split the function $f(s) - \frac{c}{s-1}$ is $c$ times this extension plus the last series.
:::

The bound must hold with an exponent $b$ below $1$. From $A(m)/m \to c$ we do not get a half plane larger than $\operatorname{Re} s > 1$. The way back, from a pole to the sums $A(m)$, is harder. Theorems of that kind are called *Tauberian*.

::: example ex:dzet-three-series (Three residues)
1. For $a_m = 1$ we have $c = 1$ and $b = 0$. This is the zeta function.
2. Let $a_m = 1$ when $m$ is a square and $0$ otherwise. Then $A(m) = \lfloor\sqrt m\rfloor$, so $c = 0$ and $b = \frac12$. The series is $\zeta(2s)$, and it has a pole at $s = \frac12$. So the half plane $\operatorname{Re} s > b$ of the theorem can be the best possible.
3. Let $a_m$ be the number of ideals of norm $m$ in $\mathbb{Z}[i]$. By @sec:dzet-opening the theorem holds with $c = \pi/4$ and $b = \frac12$. The function $f(s) = \zeta(s)\sum\chi_{-4}(m)m^{-s}$ has the residue $\pi/4$ at $s = 1$. The residue of $\zeta(s)$ is $1$. So the value of the second factor at $s = 1$ is $\pi/4$, and this is the series of Leibniz once more.
:::

The third example is the pattern of the whole chapter. Geometry counts ideals and gives a residue. The primes factor the same function and give another expression for the same residue.

::: check chk:dzet-series
1. For which real $s$ does $\sum \chi_{-4}(m)m^{-s}$ converge, and for which does it converge absolutely?
2. Let $a_m = 2$ for even $m$ and $a_m = 0$ for odd $m$. Find $c$ and $b$ in @thm:dzet-tauberian-easy, and write $f(s)$ with $\zeta(s)$.
3. Let $b_m = 1$ for all $m$. Which coefficients has the product of $\sum b_mm^{-s}$ with itself?
:::
