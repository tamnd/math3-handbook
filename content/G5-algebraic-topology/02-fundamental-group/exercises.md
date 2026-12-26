---
title: Exercises
---

::: exercise exr:fgrp-star-shaped {level=1}
A set $A \subseteq \mathbb{R}^n$ is star-shaped about $a \in A$ when the segment from $a$ to each point of $A$ lies in $A$. Show that $A$ is simply connected. Write the path homotopy from a loop at $a$ to the constant loop. Then treat a loop at another point $x_0$ by @thm:fgrp-basepoint.
:::

::: exercise exr:fgrp-power-degree {level=1}
Let $n \ge 1$. Show that $\omega_n \simeq_p \omega_1 \cdot \omega_1 \cdots \omega_1$, with $n$ factors, so that $[\omega_1]^n = [\omega_n]$. Let $g \colon S^1 \to S^1$ be $g(z) = z^n$ in complex notation, for $n \in \mathbb{Z}$. Show that $g \circ \omega_1 = \omega_n$, and that $g_*$ is multiplication by $n$ on $\pi_1(S^1, (1, 0)) \cong \mathbb{Z}$. For which $n$ is $g_*$ an isomorphism?
:::

::: exercise exr:fgrp-torus-meridian {level=1}
Let $a$ be the meridian of @ex:fgrp-torus-loops. For which integers $m$ and $n$ is the loop $(\omega_m, \omega_n)$ path homotopic to $a$? Show that the loop $s \mapsto (\omega_1(s), \omega_1(2s(1 - s)))$ is path homotopic to $a$, and that the loop that runs $a \cdot b$ and then $\bar{b}$ is too.
:::

::: exercise exr:fgrp-punctured-plane {level=1}
Compute the degree round $0$ of the ellipse $\gamma(s) = (3 \cos 2\pi s, \sin 2\pi s)$, and the degree round $0$ of the loop $\gamma - (5, 0)$. Show that two loops in $\mathbb{R}^2 \setminus \{ 0 \}$ at the point $(1, 0)$ are path homotopic exactly when they have the same degree round $0$.
:::

::: exercise exr:fgrp-lean-circle {level=1 lean=true}
Prove in Lean that the fundamental group of the circle is $\mathbb{Z}$. In Mathlib the circle is `AddCircle (1 : ℝ)`, the line modulo $1$, and the fundamental group at `x` is `FundamentalGroup (AddCircle (1 : ℝ)) x`. It is a multiplicative group, so $\mathbb{Z}$ appears as `Multiplicative ℤ`.

```lean
import Mathlib.Topology.Covering.FundamentalGroupCircle

example (x : AddCircle (1 : ℝ)) :
    Nonempty (FundamentalGroup (AddCircle (1 : ℝ)) x ≃* Multiplicative ℤ) := by
  sorry
```
:::

::: lean exr:fgrp-lean-circle
:::

::: exercise exr:fgrp-basepoint-iso {level=2}
Let $h$ be a path from $x_0$ to $x_1$ and $k$ a path from $x_1$ to $x_2$. Show that $\beta_{h \cdot k} = \beta_k \circ \beta_h$, and that $\beta_h$ is the identity when $h$ is a loop with $[h] = 1$. Deduce once more that $\beta_h$ is an isomorphism, with the inverse $\beta_{\bar{h}}$. Write out the path homotopies that you use in each step.
:::

::: exercise exr:fgrp-product-group {level=2}
Write out the proof of @prop:fgrp-product with all path homotopies. Then compute $\pi_1$ of the torus $(S^1)^n$ of dimension $n$, of $S^1 \times S^2$, of $S^1 \times D^2$ and of the cylinder $S^1 \times I$. Which of these spaces are simply connected?
:::

::: exercise exr:fgrp-abelian-basepoint {level=2}
Let $X$ be path-connected. Show that $\pi_1(X, x_0)$ is abelian exactly when $\beta_h = \beta_{h'}$ for any two paths $h$ and $h'$ from $x_0$ to $x_1$, for each point $x_1$.
:::

::: exercise exr:fgrp-topological-group {level=2}
Let $G$ be a topological group (@def:spq-topological-group) with identity $e$. For loops $f$ and $g$ at $e$ let $(f \ast g)(s) = f(s) g(s)$, the product in $G$. Show that $f \cdot g \simeq_p f \ast g \simeq_p g \cdot f$. Write $f \cdot g$ as $(f \cdot c_e) \ast (c_e \cdot g)$. Conclude that $\pi_1(G, e)$ is abelian, and check it for $S^1 \subseteq \mathbb{C}$ and for the torus.
:::

::: exercise exr:fgrp-simply-connected-paths {level=2}
Show that a path-connected space $X$ is simply connected exactly when any two paths in $X$ with the same ends are path homotopic.
:::

::: exercise exr:fgrp-mobius-boundary {level=2}
Let $M$ be the Möbius band of @ex:htpy-mobius, with its core circle $C$ and its boundary $E$, the image of the two edges $y = \pm 1$. Show that $E$ is a circle, and that a loop that runs once along $E$ is homotopic in $M$ to a loop that runs twice along $C$. Deduce that the inclusion $E \to M$ induces multiplication by $2$ on $\mathbb{Z}$, and that there is no retraction of $M$ onto $E$.
:::

::: exercise exr:fgrp-compute-polygons {level=2 compute=true}
Use the functions `Steps`, `Crossings` and `Signs` of the Go package `winding` on these polygon loops. The first is the square with the vertices $(-0.8, -1.1)$, $(-0.8, 0.9)$, $(1.2, 0.9)$ and $(1.2, -1.1)$, in this order. Then take the pentagram of @ex:fgrp-pentagram, and the same pentagram turned so that a vertex lies at $(1, 0)$. Then take the polygon of $\omega_3$ with $12$ vertices and that of $\omega_{-2}$ with $9$ vertices. The last is the square with the vertices $(2, -1)$, $(2, 1)$, $(3, 1)$ and $(3, -1)$. Give the degrees, the angle sums and the numbers of upward and downward crossings. Then explain why the polygon of $\omega_n$ with $m$ vertices has degree $n$ only when $m > 2|n|$.
:::

::: exercise exr:fgrp-homotopy-lifting {level=3}
Give a second proof of the existence part of @prop:fgrp-homotopy-lifting, by a formula that needs no grid. Choose $\delta > 0$ such that $|F(z) - F(z')| < 2$ when $|z - z'| < \delta$, and an integer $N > \sqrt{2} / \delta$. For $z \in I \times I$ let $z_k = (k/N) z$. Put
$$ \tilde{F}(z) = \tilde{x}_0 + \frac{1}{2\pi} \sum_{k=0}^{N-1} \sigma(F(z_k), F(z_{k+1})) , $$
with the signed angle $\sigma$ of @eq:fgrp-step. Show that $\tilde{F}$ is continuous and that $p \circ \tilde{F} = F$.
:::

::: exercise exr:fgrp-borsuk-ulam {level=3}
1. A map $h \colon S^1 \to S^1$ is even when $h(-z) = h(z)$ for all $z$. Show, as in the proof of @lem:fgrp-odd-degree, that an even map has even degree. Give an even map of degree $2$.
2. Check one step of the proof of @thm:fgrp-borsuk-ulam-two. Show that the projection $(x_1, x_2, x_3) \mapsto (x_1, x_2)$ maps the closed upper hemisphere homeomorphically onto $D^2$, and deduce that the restriction $h$ of the proof has degree $0$.
3. Deduce that if $S^2$ is the union of three closed sets $F_1$, $F_2$, $F_3$, one of them contains two antipodal points. Use the map $x \mapsto (d(x, F_1), d(x, F_2))$.
:::

::: exercise exr:fgrp-sphere {level=3}
Prove @prop:fgrp-sphere. Show first that $S^n$ is path-connected for $n \ge 1$. Then carry out the plan after the statement. Show that the central projection $x \mapsto x / (x \cdot v)$ maps the open hemisphere $\{ x : x \cdot v > 0 \}$ homeomorphically onto the plane $\{ y : y \cdot v = 1 \}$ and maps arcs of great circles to segments. Show that a finite union of great circles does not cover $S^n$ when $n \ge 2$.
:::

::: exercise exr:fgrp-no-fixed-point {level=3}
Let $g \colon S^1 \to S^1$ be a map with no fixed point. Show that $g$ is homotopic to the antipodal map $z \mapsto -z$, by a homotopy that moves $g(z)$ along the arc from $g(z)$ to $-z$ that avoids $z$. Deduce that $\deg g = 1$. Show also that a map $S^1 \to S^1$ of degree different from $1$ has a fixed point.
:::

::: exercise exr:fgrp-poincare {level=4 source=poincare1895}
In Section 12 of *Analysis situs*, Poincaré follows the values of several functions of the points of a manifold that have more than one value. When the point runs round a closed contour and comes back, the values are permuted or changed, and these changes form a group. Write this in the language of this chapter for $X = \mathbb{C} \setminus \{ 0 \}$. Continue $\log z$ along a loop $\gamma$ at $1$, starting from the value $0$, and show that it comes back with the value $2\pi i \deg \gamma$. Continue $\sqrt{z}$ in the same way, and show that it comes back multiplied by $(-1)^{\deg \gamma}$. Deduce two homomorphisms from $\pi_1(X, 1)$, onto $\mathbb{Z}$ and onto $\{ \pm 1 \}$, and explain why such a group of changes is always a quotient of $\pi_1$.
:::

::: exercise exr:fgrp-borsuk-antipodes {level=4 source=borsuk1933}
Borsuk proved in 1933 that if $S^n$ is the union of $n + 1$ closed sets, one of them contains two antipodal points. Part 3 of @exr:fgrp-borsuk-ulam proves the case $n = 2$. Show that the number $n + 1$ is the best possible for $n = 2$: project the four faces of a regular tetrahedron centred at $0$ onto $S^2$ from the centre. Show that none of the four closed sets contains two antipodal points. Then show that each map $S^2 \to \mathbb{R}^2$ with $f(-x) = -f(x)$ has a zero.
:::
