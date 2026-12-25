---
title: Exercises
---

::: exercise exr:fuch-types-examples {level=1}
Find the type and the fixed points in $H \cup \mathbb{R} \cup \{ \infty \}$ of $z \mapsto 2z$, $z \mapsto z + 1$, $z \mapsto - \frac{1}{z}$ and $z \mapsto \frac{z}{3z + 1}$.
:::

::: exercise exr:fuch-area-examples {level=1}
Find the areas of the triangle with the angles $\frac{\pi}{2}$, $\frac{\pi}{3}$, $\frac{\pi}{7}$, of a hexagon with six right angles, and of a quadrilateral with all vertices at infinity.
:::

::: exercise exr:fuch-gamma-zero-two {level=1}
Find the index of $\Gamma_0(2)$ in $\operatorname{PSL}(2, \mathbb{Z})$, representatives of its cosets, the numbers $\nu_2, \nu_3, \nu_\infty$, and the genus of $X_0(2)$.
:::

::: exercise exr:fuch-signature-examples {level=1}
1. The surface $y^2 = x^5 - 1$ has the automorphism $(x, y) \mapsto (\zeta x, - y)$ of order $10$, with $\zeta = e^{2 \pi i/5}$. It fixes only the point at infinity. Show that the quotient has the signature $(0; 2, 5, 10)$, and compare the areas.
2. The Fermat curve of degree $d \geq 4$ has a group of $6d^2$ automorphisms with the signature $(0; 2, 3, 2d)$. Check the areas.
:::

::: exercise exr:fuch-abelian {level=2}
Show that each abelian Fuchsian group is cyclic. Deduce again that the torus is not hyperbolic.
:::

::: exercise exr:fuch-reduce-hand {level=2}
1. Reduce $z = 0.3 + 0.1i$ to $F$ with $S$ and $T$, and find a matrix $M$ with $Mz = i$.
2. Find the element of order $2$ in $\operatorname{PSL}(2, \mathbb{Z})$ that fixes $z$.
:::

::: exercise exr:fuch-regular-polygon {level=2}
1. Show that a regular $n$-gon with the angle $\alpha$ exists in $\mathbb{D}$ exactly for $0 < \alpha < \frac{(n - 2) \pi}{n}$.
2. For $n = 4g$ and $\alpha = \frac{2 \pi}{n}$ find the centres of the circles as in @ex:fuch-octagon, and the area.
:::

::: exercise exr:fuch-prime-level {level=2}
Let $p \geq 5$ be prime, $p = 12k + r$ with $r \in \{ 1, 5, 7, 11 \}$. Find the genus of $X_0(p)$, and all primes $p$ for which it is $0$. Compute it for $p = 11$.
:::

::: exercise exr:fuch-level-two {level=2}
Show that $X(2)$ has genus $0$ and three cusps, and that $\Gamma(2)$ has no elliptic elements. Deduce that $H$ is the universal covering space of $\mathbb{C} \setminus \{ 0, 1 \}$, as in the proof of Picard's theorem.
:::

::: exercise exr:fuch-compact-quotient {level=2}
Let $H/\Gamma$ be compact.

1. Show that $\Gamma$ has no parabolic elements.
2. Let $\Gamma$ have no elliptic elements. Show that there is $\delta > 0$ with $d(z, gz) \geq \delta$ for all $z \in H$ and $g \neq 1$ in $\Gamma$.
:::

::: exercise exr:fuch-prove-dirichlet {level=3}
Prove this form of @thm:fuch-dirichlet for a centre $p$ with a stabilizer of order $m > 1$. The set $D_p$ is closed and convex, its images cover $H$, and an interior point of $D_p$ lies in $gD_p$ exactly for $g \in \Gamma_p$. How do you get a fundamental domain from $D_p$?
:::

::: exercise exr:fuch-finite-index {level=3}
Let $H/\Gamma$ be compact with the signature $(h; m_1, \dots, m_r)$. Let $\Gamma'$ be a subgroup of index $n$ in $\Gamma$ without elliptic elements.

1. Find the genus of $H/\Gamma'$ from the areas.
2. Show that each $m_i$ divides $n$. Find the genus again from the map $H/\Gamma' \to H/\Gamma$. Which formula of Chapter 2 is this for a normal subgroup $\Gamma'$?
:::

::: exercise exr:fuch-prime-principal {level=3}
Let $p \geq 5$ be prime. Show that $\Gamma(p)$ has no elliptic elements, and that $X(p)$ has the genus $1 + \frac{(p^2 - 1)(p - 6)}{24}$. Compute it for $p = 5, 7, 11$.
:::

::: exercise exr:fuch-second-area {level=3}
1. Show that $\frac{\pi}{21}$ and $\frac{\pi}{12}$ are the two least areas of Fuchsian groups with compact quotient. Which signatures have them?
2. A compact surface of genus $g \geq 2$ has more than $48(g - 1)$ automorphisms. Show that it has $84(g - 1)$.
:::

::: exercise exr:fuch-klein-modular {level=4 source=elkies1999}
Show that $X(7)$ is the Klein quartic. You may use that $G = \operatorname{PSL}(2, \mathbb{F}_7)$ is simple. You also need Chapter 8.

1. Show that $G$ acts on $X(7)$, and that $X(7)$ is not hyperelliptic. So by @prop:acrv-genus-three it is a smooth plane quartic $F = 0$, and $G$ acts by linear maps of the three coordinates.
2. Let $A$ and $B$ be the maps of the elements $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ and $\begin{pmatrix} 3 & 0 \\ 0 & 5 \end{pmatrix}$. Show that $BAB^{-1} = A^2$. Find coordinates $x, y, z$ with $B \colon x \mapsto y \mapsto z \mapsto x$ in which $A$ is diagonal.
3. Find all possible $F$.
:::

::: exercise exr:fuch-pants {level=4 source=teichmuller1940}
We build the surfaces of @fig:fuch-pants.

1. Let $a, b, c > 0$. Take a segment of length $t$ on a geodesic. On the perpendiculars at its ends go the distances $a$ and $b$ to the same side, and draw there the perpendiculars $L$ and $M$ to these. Show that for all large $t$ the geodesics $L$ and $M$ have a common perpendicular, and that it has the length $c$ for some $t$. So there is a hexagon with six right angles and three alternate sides $a, b, c$.
2. Glue two such hexagons to a pair of pants, and two pairs of pants to a surface of genus $2$. Why is it a Riemann surface with a hyperbolic metric?
3. Show that there are uncountably many surfaces of genus $2$ that are pairwise not biholomorphic.
:::

::: exercise exr:fuch-compute {level=2 compute=true}
Use the function `Genus` of the package `fuchsian`.

1. List the $N \leq 50$ for which $X_0(N)$ has genus $0$, $1$, $2$, $3$, $4$ and $5$.
2. Write a function that computes $\mu$, $\nu_2$, $\nu_3$ and $\nu_\infty$ from the prime factors of $N$, by $\mu = N \prod (1 + \frac{1}{p})$, the number of solutions of $x^2 + 1 = 0$ and of $x^2 - x + 1 = 0$ in $\mathbb{Z}/N$, and $\nu_\infty = \sum_{d \mid N} \varphi(\gcd(d, N/d))$. Compare it with `Genus`.
:::

::: exercise exr:fuch-lean {level=2 lean=true}
Prove in Lean that each point of $H$ has an image in the modular domain, and that all points of this domain have an imaginary part of at least $\frac{\sqrt{3}}{2}$. The first statement is in Mathlib.

```lean
import Mathlib.NumberTheory.Modular

open scoped MatrixGroups
open UpperHalfPlane

example (z : ℍ) : ∃ g : SL(2, ℤ), g • z ∈ ModularGroup.fd := by
  sorry

example (z : ℍ) (hz : z ∈ ModularGroup.fd) : 3 / 4 ≤ z.im ^ 2 := by
  sorry
```
:::
