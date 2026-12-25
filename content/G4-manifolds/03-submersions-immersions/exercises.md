---
title: Exercises
---

::: exercise exr:sie-rank-square {level=1}
Let $F \colon \mathbb{C} \to \mathbb{C}$, $F(z) = z^2$, as a map of $\mathbb{R}^2$. Find the Jacobian matrix of $F$ at $z = x + iy$ and the rank of $F$ at each point. Show that $F$ is a local diffeomorphism on $\mathbb{C} \setminus \{0\}$, and that $0$ is its only critical value. How many points does each level set $F^{-1}(w)$ have?
:::

::: exercise exr:sie-torus-critical {level=1}
Let $h$ be the height on the upright torus of @ex:sie-torus-height. Show that $h^{-1}(0)$ is the union of two circles and that $h^{-1}(2)$ is one circle, by solving $(2 + \cos v)\sin u = c$ in the square of angles. Which values $c$ have a level set that is not an embedded submanifold?
:::

::: exercise exr:sie-sl2 {level=1}
Write a $2 \times 2$ matrix as $(a, b, c, d) \in \mathbb{R}^4$. Show that $SL(2, \mathbb{R}) = \{ ad - bc = 1 \}$ is a closed embedded submanifold of $\mathbb{R}^4$ of dimension $3$ by computing the gradient of $ad - bc$. Find its tangent space at $I$ and at $\begin{pmatrix} 2 & 0 \\ 0 & 1/2 \end{pmatrix}$. Is $SL(2, \mathbb{R})$ compact?
:::

::: exercise exr:sie-curve-immersion {level=1}
Let $c(t) = (t^3 - t, t^2)$. Decide, with reasons, whether $c$ is an immersion, an injective immersion or a smooth embedding on each of the intervals $\mathbb{R}$, $(-1, \infty)$ and $(-1, 1)$. Do the same for $t \mapsto (t^3, t^2)$ on $\mathbb{R}$.
:::

::: exercise exr:sie-eight-not-submanifold {level=2}
Show that the figure eight $E$ of @prop:sie-figure-eight is not an embedded submanifold of $\mathbb{R}^2$ of any dimension. Use the curves $\beta$ and $\tilde\beta$ of @sec:sie-immersed and @prop:sie-tangent-subspace, as in the proof for the cone in @sec:sie-level-sets. Show that $E \setminus \{(0, 0)\}$ is an embedded submanifold.
:::

::: exercise exr:sie-tangent-on {level=2}
Let $A \in O(n)$. Show that $T_A O(n) = \{ AB : B^{\mathsf{T}} = -B \}$, in two ways: from the kernel of $dF_A$ in @prop:sie-orthogonal-group, and from the curves $t \mapsto A\,\gamma(t)$ for curves $\gamma$ in $O(n)$ through $I$. Find $T_A O(2)$ for the reflection $A = \operatorname{diag}(1, -1)$.
:::

::: exercise exr:sie-graph-saddle {level=2}
Let $S = \{ (x, y, z) : z = xy \}$. Give a slice chart for $S$ that covers all of $S$. Show also that $S$ is a regular level set of $F(x, y, z) = z - xy$. Find $T_pS$ at $p = (1, 2, 2)$ in both ways, by @prop:sie-tangent-subspace and by @eq:sie-kernel, and check that the answers agree.
:::

::: exercise exr:sie-cone {level=2}
Let $C = \{ x^2 + y^2 = z^2 \}$ and $C_+ = C \cap \{ z \ge 0 \}$.

1. Show that $C \setminus \{\mathbf{0}\}$ is an embedded submanifold of $\mathbb{R}^3$ of dimension $2$.
2. Show that the projection $(x, y, z) \mapsto (x, y)$ is a homeomorphism of $C_+$ onto $\mathbb{R}^2$, so $C_+$ is a topological manifold.
3. Show that $C_+$ is not an embedded submanifold. Assume that it is, take its tangent plane $P$ at $\mathbf{0}$, and project $C_+$ to a coordinate plane on which the projection of $P$ is one to one.
:::

::: exercise exr:sie-hopf-fibre {level=2}
Show that $H(1/\sqrt{2}, 1/\sqrt{2}) = (1, 0, 0)$. Find the fibre of the Hopf map over $(1, 0, 0)$, and its image under the stereographic projection $(x_1, x_2, x_3, x_4) \mapsto (x_1, x_2, x_3)/(1 - x_4)$. Show that this image lies in the plane $x_1 = x_3$ and meets the axis $x_3$ nowhere.
:::

::: exercise exr:sie-rank-normal-form {level=3}
Let $F(x, y) = \big( x + y, (x + y)^2 \big)$ on $\mathbb{R}^2$. Show that $F$ has constant rank $1$. Follow the proof of @thm:sie-rank-theorem to find explicit charts $\varphi$ and $\psi$ of $\mathbb{R}^2$, each defined on all of $\mathbb{R}^2$, with $\psi \circ F \circ \varphi^{-1}(u, v) = (u, 0)$. Describe the image of $F$ and its level sets.
:::

::: exercise exr:sie-level-set-chart {level=3}
Let $f(x, y, z) = x^2 + y^2 + z^2$. Show that $\varphi(x, y, z) = (x, y, f(x, y, z) - 1)$ is a diffeomorphism of the half space $\{ z > 0 \}$ onto an open set of $\mathbb{R}^3$, and that it is a slice chart for $S^2$ after the coordinates are reordered. Find $\varphi^{-1}$. Which chart of $S^2$ does it give, and how does it compare with the graph chart of @prop:sie-graph?
:::

::: exercise exr:sie-dense-not-embedded {level=3}
Let $L = \gamma(\mathbb{R})$ be the dense line of @prop:sie-dense-line. Show that $L$ is not an embedded submanifold of $T^2$ of any dimension. First show that an embedded submanifold is locally closed: each point has a neighbourhood $U$ in which $U \cap S$ is closed in $U$. Then show that a dense locally closed set is open, and that $T^2 \setminus L$ is dense.
:::

::: exercise exr:sie-hopf-cpn {level=3}
The complex projective space $\mathbb{C}P^n$ is the set of complex lines through $0$ in $\mathbb{C}^{n+1}$, with the charts $[z] \mapsto (z_0/z_j, \dots, \widehat{z_j/z_j}, \dots, z_n/z_j)$ on $\{ z_j \ne 0 \}$, in the same way as $\mathbb{R}P^n$ in Chapter 1. Show that $\pi \colon S^{2n+1} \to \mathbb{C}P^n$, $\pi(z) = [z]$, is a surjective submersion whose fibres are the circles $\{ \lambda z : |\lambda| = 1 \}$. For $n = 1$, relate $\pi$ to the Hopf map by @eq:sie-hopf-chart.
:::

::: exercise exr:sie-compact-no-submersion {level=3}
Let $M$ be compact and not empty and $N$ connected, with $\dim M = \dim N$, and let $F \colon M \to N$ be an immersion. Show that $F$ is onto, that $N$ is compact, and that each fibre $F^{-1}(q)$ is finite. Conclude that there is no immersion of $S^2$ into $\mathbb{R}^2$, and no immersion of $T^2$ into $S^1 \times \mathbb{R}$.
:::

::: exercise exr:sie-hopf {level=4 source=hopf1931}
Hopf showed that each two fibres of $H$ are linked. Work in the stereographic picture of @fig:sie-hopf. Let $D$ be the open unit disc of the plane $x_3 = 0$, bounded by the fibre over $N$.

1. Show that the fibre over the south pole meets $D$ once, at the origin.
2. Let $q$ be neither $N$ nor the south pole, and let $\varphi_N(q) = a$. The fibre over $q$ is $t \mapsto e^{it}(a, 1)/\sqrt{1 + |a|^2}$. Show that it meets the plane $x_3 = 0$ at $t = \pm\pi/2$, and that exactly one of these two points lies in $D$.
3. The linking number of two disjoint circles in $\mathbb{R}^3$ counts, with signs, the points where one of them crosses a surface bounded by the other. Show that the crossing in part 2 is transversal, and conclude that the fibre over $q$ and the fibre over $N$ have the linking number $\pm 1$.
:::

::: exercise exr:sie-whitney {level=4 source=whitney1944b}
The Whitney umbrella is $W(x, y) = (x^2, xy, y)$ from $\mathbb{R}^2$ to $\mathbb{R}^3$.

1. Show that $W$ is an immersion at each point except the origin.
2. Show that the image of $W$ is the set $\{ (X, Y, Z) : Y^2 = XZ^2, X \ge 0 \}$.
3. Show that $W(p) = W(p')$ with $p \ne p'$ only for $p = (x, 0)$ and $p' = (-x, 0)$, so the image crosses itself along the half axis $X > 0$.
4. Whitney showed that a map of a surface into $\mathbb{R}^3$ can be changed by a small amount so that, near each point where it is not an immersion, it has this form in suitable charts. Why can no small change remove such a point? Consider the number of double points near it.
:::

::: exercise exr:sie-compute {level=2 compute=true}
Use the package `examples/G4/rank`.

1. Use `RankAt` on the parametrization $X$ of @eq:sie-upright-torus at $1000$ random points of the square of angles, with $h = 10^{-5}$ and $\tau = 10^{-6}$. Show by hand that the singular values of $dX$ are $2 + \cos v$ and $1$, and compare with `SingularValues`.
2. Run `Critical` on `TorusHeight` with grids of $n = 20$, $50$ and $200$ points on each side. Does the list of critical points depend on $n$?
3. Add the term $0.3\cos u$ to the height, $\hat{h}(u, v) = (2 + \cos v)\sin u + 0.3\cos u$. How many critical points does `Critical` find, and what are the critical values?
:::

::: exercise exr:sie-lean {level=2 lean=true}
Mathlib proves that the unit sphere of a real inner product space $E$ of dimension $n + 1$ is a smooth manifold of dimension $n$, with the stereographic charts. Show that the inclusion of the sphere into $E$ is smooth.

```lean
open Metric Module in
open scoped Manifold ContDiff in
example {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E] {n : ℕ}
    [Fact (finrank ℝ E = n + 1)] :
    ContMDiff (𝓡 n) 𝓘(ℝ, E) ∞ ((↑) : sphere (0 : E) 1 → E) := by
  sorry
```
:::

::: lean exr:sie-lean
:::
