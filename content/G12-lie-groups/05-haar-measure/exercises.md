---
title: Exercises
---

::: exercise exr:lhaa-real-complex {level=1}
Find a Haar measure of the multiplicative groups $\mathbb{R} \setminus \{0\}$ and $\mathbb{C} \setminus \{0\}$.
:::

::: exercise exr:lhaa-other-coordinates {level=1}
Write the maps $ax + b$ with $a \ne 0$ as $x \mapsto a(x + s)$. Find a left and a right Haar measure in the coordinates $(a, s)$.
:::

::: exercise exr:lhaa-gl {level=1}
Show for $n = 2$, with the $4 \times 4$ matrices of $x \mapsto gx$ and $x \mapsto xg$, that $|\det x|^{-2} \, dx$ is invariant from both sides. What is the exponent for $GL(n, \mathbb{C})$?
:::

::: exercise exr:lhaa-traces {level=1}
Find the means of $\operatorname{tr} g$ and $(\operatorname{tr} g)^2$ over $SO(3)$ from the density of the angle.
:::

::: exercise exr:lhaa-triangular {level=2}
Let $G$ be the group of the upper triangular $n \times n$ matrices with positive diagonal $t_1, \dots, t_n$. Find $\Delta_G$, and a left and a right Haar measure.
:::

::: exercise exr:lhaa-small-angle {level=2}
Find the probability that a random rotation has an angle of at most $t$. Show that it is about $t^3/(6\pi)$ for small $t$, and explain this number by @eq:lhaa-exp-density. Find the median of the angle.
:::

::: exercise exr:lhaa-line-measure {level=2}
Show that each invariant Radon measure on the set of the lines of $\mathbb{R}^2$ is a multiple of $dp \, d\varphi$. Is $|p| \, dp \, d\varphi$ invariant?
:::

::: exercise exr:lhaa-perfect {level=2}
Let the commutators generate the Lie group $G$. Show that $G$ is unimodular. Show the same for a connected $G$ with $\mathfrak{g} = [\mathfrak{g}, \mathfrak{g}]$.
:::

::: exercise exr:lhaa-unique-product {level=2}
Let $\mathfrak{g} \ne 0$ be a compact Lie algebra whose only ideals are $0$ and $\mathfrak{g}$. Show that the invariant scalar product is unique up to a factor. Find the factor between $-\kappa(X, Y)$ and $-\operatorname{tr}(XY)$ on $\mathfrak{su}(2)$.
:::

::: exercise exr:lhaa-su2-mass {level=2}
Find the total mass $2\pi^2$ of $SU(2)$, in the metric of $S^3$, from @prop:lhaa-exp-density. How does it fit with the number $8\pi^2$ of @ex:lhaa-so3-exp?
:::

::: exercise exr:lhaa-first-coordinate {level=2}
Let $u$ be a random unit vector in $\mathbb{R}^n$. Find the density of $u_1$ for $n = 2, 3, 4$. For which of them is $u_1$ uniform?
:::

::: exercise exr:lhaa-fixed-point {level=3}
Let a compact Lie group $G$ act continuously on a nonempty compact convex set $C \subseteq \mathbb{R}^N$, such that $g(sx + (1 - s)y) = s\,gx + (1 - s)\,gy$ for $0 \le s \le 1$. Show that $G$ has a fixed point in $C$. Conclude @thm:lhaa-averaging again.
:::

::: exercise exr:lhaa-spheres {level=3}
Show that $S^n$ has the structure of a Lie group only for $n = 0, 1, 3$. Let $n \ge 2$.

1. Show that $\mathfrak{g} = [\mathfrak{g}, \mathfrak{g}]$. Hint: a left-invariant $1$-form that is $0$ on all brackets is closed.
2. Show that $\langle [X, Y], Z \rangle$, with an invariant scalar product, gives a $3$-form $\varphi \ne 0$ that is invariant from both sides.
3. Show that a form that is invariant from both sides is closed. Hint: use $g \mapsto g^{-1}$.
4. Show that $\varphi$ is not exact, and conclude.
:::

::: exercise exr:lhaa-finite-quotient {level=3}
Let $H$ be a closed unimodular subgroup of $G$, such that $G/H$ has an invariant Radon measure $\lambda$ with $0 < \lambda(G/H) < \infty$. Show that $G$ is unimodular. What does this say about the discrete subgroups of the group of the maps $ax + b$?
:::

::: exercise exr:lhaa-crofton {level=4 source=crofton1868}
Let $c \colon [0, L] \to \mathbb{R}^2$ be a continuously differentiable curve with $|c'| = 1$, and let $n(p, \varphi)$ be the number of $s$ with $c(s) \in \ell(p, \varphi)$.

1. Show that $\int_0^\pi\int_{\mathbb{R}} n(p, \varphi) \, dp \, d\varphi = 2L$.
2. Let $B$ be a compact convex set with interior points whose boundary is such a closed curve, without double points. Show that the lines that meet $B$ have the measure $L$.
3. Let $B_1 \subseteq B_2$ be two such sets. Show that $L_1 \le L_2$.
:::

::: exercise exr:lhaa-unitary-moments {level=4 source=collinssniady2006}
Let $u$ be random in $U(n)$ with the law $\mu_{U(n)}$. Find the means of these products.

1. $u_{ij}$ and $u_{ij}\overline{u_{kl}}$.
2. $|u_{11}|^4$, and $|u_{11}|^2|u_{12}|^2$ for $n \ge 2$. Hint: turn the first two columns by $45^\circ$.
3. $|u_{11}|^2|u_{22}|^2$ and $u_{11}u_{22}\overline{u_{12}u_{21}}$ for $n \ge 2$.
:::

::: exercise exr:lhaa-two-laws {level=2 compute=true}
Take 100,000 random rotations by each of the two laws of Section 5.1, and find the mean angle. Then multiply each rotation by the turn $h$ by $90^\circ$ about the vertical axis, and find the mean angle again.
:::

::: exercise exr:lhaa-lean {level=1 lean=true}
Prove in Lean that $dx/x$ on the positive numbers is invariant under multiplication by $c > 0$.

```lean
import Mathlib.MeasureTheory.Integral.IntegralEqImproper

open MeasureTheory Set

example (f : ℝ → ℝ) {c : ℝ} (hc : 0 < c) :
    ∫ x in Ioi 0, f (c * x) * x⁻¹ = ∫ x in Ioi 0, f x * x⁻¹ := by
  sorry
```
:::

::: lean exr:lhaa-lean
:::
