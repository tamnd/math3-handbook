---
title: The general form
---

Many integrals run over several curves at once, such as the two circles that bound an annulus. This section states Cauchy's theorem for such sums of curves, with a condition on indices that can be checked by counting.

## Cycles

A cycle is a formal sum $\Gamma = \gamma_1 + \dots + \gamma_m$ of closed piecewise smooth curves, where a curve may appear more than once and $-\gamma$ means the reversed curve. Its trace is $\Gamma^* = \gamma_1^* \cup \dots \cup \gamma_m^*$, and
$$ \oint_\Gamma f(z) \, dz = \sum_{k = 1}^{m} \oint_{\gamma_k} f(z) \, dz , \qquad n(\Gamma, a) = \sum_{k = 1}^{m} n(\gamma_k, a) \quad (a \notin \Gamma^*) . $$ {#eq:cint-cycle}
A cycle lies in $U$ if its trace does. By @thm:cint-index-integer, the index $n(\Gamma, a)$ is an integer, constant on each component of $\mathbb{C} \setminus \Gamma^*$, and $0$ on the unbounded one.

::: theorem thm:cint-general (Cauchy's theorem, general form) {lean="none: Mathlib has no cycles and no winding numbers in the plane, and no homology form of the theorem of Cauchy"}
Let $U$ be open and $f$ holomorphic on $U$. Let $\Gamma$ be a cycle in $U$ with $n(\Gamma, a) = 0$ for every point $a \notin U$. Then
$$ \oint_\Gamma f(z) \, dz = 0 . $$ {#eq:cint-general}
:::

Chapter 4 proves this theorem (@thm:cif-general-formula), after Cauchy's integral formula for a disc. The proof there follows Dixon [@dixon1971], and @exr:cint-dixon goes through it. The condition says that $\Gamma$ does not wind around any point where $f$ may fail to be holomorphic. A closed curve that is null-homotopic in $U$ satisfies it: for $a \notin U$ the function $1/(z - a)$ is holomorphic on $U$, so $n(\gamma, a) = 0$ by @thm:cint-homotopy. So @thm:cint-general contains @thm:cint-simply-connected.

## The annulus

Let $A = \{ r < |z - c| < R \}$ be an annulus with $0 \le r < R \le \infty$. Let $r < \rho_1 < \rho_2 < R$, and let $\Gamma = C(c, \rho_2) - C(c, \rho_1)$. For a point $a$ with $|a - c| \le r$ both circles have the index $1$ about $a$, so $n(\Gamma, a) = 0$. For $|a - c| \ge R$ both indices are $0$. So @thm:cint-general applies to each $f$ holomorphic on $A$:
$$ \oint_{C(c, \rho_1)} f(z) \, dz = \oint_{C(c, \rho_2)} f(z) \, dz . $$ {#eq:cint-annulus}
On the annulus between the two circles, $n(\Gamma, a) = 1$. @fig:cint-annulus shows the two circles and the indices of the cycle.

::: figure fig:cint-annulus {fig=n5-cint-annulus width=0.45}
The annulus $0.5 < |z| < 2.5$ and the circles $C(0, 1)$ and $C(0, 2)$. The cycle $C(0, 2) - C(0, 1)$ has the index $1$ on the shaded ring between the circles and $0$ on the disc $|z| < 1$ and outside $|z| > 2$. So its index is $0$ at each point off the annulus, and the integrals of a holomorphic function along the two circles agree.
:::

Here @eq:cint-annulus also follows from @thm:cint-homotopy. The general form shows its use when the region has several holes. Let $U = \mathbb{C} \setminus \{ -1, 1 \}$ and $\Gamma = C(0, 3) - C(-1, \frac12) - C(1, \frac12)$. The index of $\Gamma$ is $1 - 1 - 0 = 0$ at $-1$ and $1 - 0 - 1 = 0$ at $1$. So the integral of a function holomorphic on $U$ along the large circle is the sum of the integrals along the two small ones.

## Keyholes

A cycle can often be made into one closed curve. Cut the annulus along a radius. Run along the outer circle counterclockwise, inward along the cut, along the inner circle clockwise, and back out along the cut. The two runs along the cut cancel. The integral along this keyhole curve is the integral along the cycle $C(c, \rho_2) - C(c, \rho_1)$. @fig:cint-keyhole-general shows the two pictures side by side.

::: figure fig:cint-keyhole-general {fig=n5-cint-keyhole-general width=0.85 panels=2}
(a) The cycle $\Gamma = C(0, 2) - C(0, 0.8)$ in the region $0.4 < |z| < 2.6$, with $n(\Gamma, a) = 1$ on the shaded ring and $0$ elsewhere off $\Gamma^*$. (b) A keyhole curve that follows the two circles and joins them by two segments along the positive real axis, drawn apart by a gap of $0.12$. As the gap shrinks to $0$, the integrals along the two segments cancel, and the integral along the keyhole curve tends to the integral along $\Gamma$.
:::

A keyhole curve with a positive gap lies in a slit annulus, which is simply connected (@chk:cint-homotopy), so the integral along it is $0$ by @thm:cint-simply-connected. Chapter 6 uses keyhole curves around branch cuts, where the integrals along the two sides of the cut do not cancel.

The condition of @thm:cint-general is weaker than null-homotopy. In $\mathbb{C} \setminus \{ -1, 1 \}$ a curve that goes around $-1$, then around $1$, then around $-1$ backwards and last around $1$ backwards has the index $0$ about each hole, but topology shows that it is not null-homotopic.

::: check chk:cint-general
1. For $\Gamma = C(0, 2) + C(0, 1)$, find $n(\Gamma, a)$ for $|a| < 1$, $1 < |a| < 2$ and $|a| > 2$.
2. Let $f$ be holomorphic on $0 < |z| < 1$. Show that $\oint_{C(0, \rho)} f(z) \, dz$ is the same for all $\rho \in (0, 1)$.
3. Compute $\oint_{C(0, 3)} \frac{z \, dz}{z^2 - 1}$ with the two small circles $C(\pm 1, \frac12)$.
:::
