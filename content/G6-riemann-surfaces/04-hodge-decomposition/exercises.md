---
title: Exercises
---

::: exercise exr:hodg-torus-forms {level=1}
Let $X = \mathbb{C}/\Lambda$ be a torus of area $A$, and let $\omega = a \, dx + b \, dy$ with $a, b \in \mathbb{C}$.

1. Show from @def:hodg-harmonic-differential that $dx$ and $dy$ are harmonic differentials on $X$.
2. Find $\omega^{1, 0}$, $\omega^{0, 1}$ and $\| \omega \|^2$.
:::

::: exercise exr:hodg-star-harmonic {level=1}
Let $\omega$ be a harmonic differential on a Riemann surface $X$.

1. Show from @def:hodg-harmonic-differential that $\star \omega$ is harmonic.
2. Show that $\star \omega = - i \omega$ if and only if $\omega \in \Omega(X)$.
:::

::: exercise exr:hodg-exact-coexact {level=1}
1. Let $f$ and $g$ be smooth functions on a compact Riemann surface. Show that $df$ and $\star dg$ are orthogonal.
2. Compute $\langle df, \star dg \rangle$ on $\mathbb{D}$ for $f = x$ and $g = y$. Why does this not contradict @prop:hodg-orthogonal?
:::

::: exercise exr:hodg-l-cover {level=2}
Let $X_{a, b}$ be the surface of @ex:hodg-l-shape.

1. Find $\| dz \|^2$ on $X_{a, b}$.
2. Let $a$ and $b$ be positive integers. Show that $z \mapsto z + \mathbb{Z} + i \mathbb{Z}$ defines a holomorphic map $f \colon X_{a, b} \to \mathbb{C}/(\mathbb{Z} + i \mathbb{Z})$. Find its degree and its ramification points, and check the Riemann-Hurwitz formula.
3. Find a nonconstant meromorphic function on $X_{a, b}$ for these $a$ and $b$.
:::

::: exercise exr:hodg-split {level=2}
Let $\omega$ be a real harmonic differential on a Riemann surface $X$.

1. Show that $\alpha = \omega + i \star \omega$ is the only holomorphic differential with $\operatorname{Re} \alpha = \omega$.
2. Let $u$ be a real harmonic function on a disc $D$ and $\omega = du$. Use part 1 to find a holomorphic function on $D$ with the real part $u$.
:::

::: exercise exr:hodg-parallelogram {level=2}
1. Prove the parallelogram law @eq:hodg-parallelogram in an inner product space over $\mathbb{C}$.
2. Show that the norm $\max(|x|, |y|)$ on $\mathbb{R}^2$ does not satisfy it, and that the point $(0, 1)$ has more than one nearest point on the line $y = 0$ in this norm.
:::

::: exercise exr:hodg-sphere {level=2}
Show without using $\Omega(\mathbb{P}^1) = 0$ that a harmonic differential on $\mathbb{P}^1$ is $0$. Deduce that $\Omega(\mathbb{P}^1) = 0$.
:::

::: exercise exr:hodg-zero-periods {level=2}
Let $X$ be a compact Riemann surface and $\alpha \in \Omega(X)$.

1. Show that $\alpha = 0$ if all periods of $\alpha$ are $0$.
2. Show that $\alpha = 0$ if the real parts of all periods of $\alpha$ are $0$.
:::

::: exercise exr:hodg-torus-parts {level=2}
On the square torus $\mathbb{C}/(\mathbb{Z} + i \mathbb{Z})$ let $\omega = \cos(2 \pi (x + y)) \, dx$. Find the decomposition $\omega = h + df + \star dg$ of @thm:hodg-decomposition, and check the formula for $\| \omega \|^2$.
:::

::: exercise exr:hodg-disc {level=2}
1. Show that the forms $z^n \, dz$, $n \ge 0$, are orthogonal in $L^2(\mathbb{D})$ with $\| z^n \, dz \|^2 = 2 \pi / (n + 1)$. Deduce that $\mathcal{H}(\mathbb{D})$ has infinite dimension.
2. Show that $\mathcal{H}(\mathbb{C}) = 0$. Bound $|f(w)|$ for a holomorphic $f$ by its mean over a large disc with centre $w$.
:::

::: exercise exr:hodg-convex {level=3}
Let $V$ be a complete inner product space over $\mathbb{R}$ or $\mathbb{C}$, let $C \subseteq V$ be closed, convex and not empty, and let $x \in V$.

1. Show that $C$ has exactly one point $k$ nearest to $x$.
2. Show that $\operatorname{Re} \langle x - k, c - k \rangle \le 0$ for all $c \in C$, and that $k$ is the only point of $C$ with this property.
3. Deduce @thm:hodg-projection.
:::

::: exercise exr:hodg-weyl-functions {level=3}
Let $U \subseteq \mathbb{C}$ be open, and let $V$ be the completion of $C^\infty_c(U)$ for the inner product $\langle f, g \rangle = \int_U f \bar g \, dA$. Let $\xi \in V$ with $\langle \xi, \Delta f \rangle = 0$ for all $f \in C^\infty_c(U)$. Show that there is a harmonic function $u$ on $U$ with $\langle \xi, \varphi \rangle = \int_U u \bar\varphi \, dA$ for all $\varphi \in C^\infty_c(U)$.
:::

::: exercise exr:hodg-real-dimension {level=3}
Let $X$ be a compact Riemann surface of genus $g$.

1. Show with @prop:hodg-closed-split and @exr:hodg-split that $\dim_{\mathbb{R}} \Omega(X) = 2g$. This is a second proof that $\dim_{\mathbb{C}} \Omega(X) = g$.
2. Let $c_1, \dots, c_{2g}$ be a basis of $H_1(X, \mathbb{Z})$, and let $r_1, \dots, r_{2g}$ be real numbers. Show that there is exactly one $\alpha \in \Omega(X)$ with $\operatorname{Re} \int_{c_j} \alpha = r_j$ for all $j$.
:::

::: exercise exr:hodg-genus-zero {level=3}
Let $X$ be a compact Riemann surface of genus $0$, and let $p \in X$.

1. Use @thm:hodg-singularities, but not @thm:hodg-functions-exist, to find a meromorphic function on $X$ with a simple pole at $p$ and no other pole.
2. Deduce that $X$ is biholomorphic to $\mathbb{P}^1$.
:::

::: exercise exr:hodg-weyl1940 {level=4 source=weyl1940}
Weyl worked with vector fields on open sets of $\mathbb{R}^3$. Let $G \subseteq \mathbb{R}^3$ be open, and let $V$ be the completion of the smooth real vector fields with compact support in $G$, with $\langle \xi, \eta \rangle = \int_G \xi \cdot \eta$. Let $E$ be the closure of the gradients $\nabla f$ and $S$ the closure of the curls $\nabla \times v$, for $f$ and $v$ smooth with compact support in $G$.

1. Show that $V = E \oplus S \oplus H$ with orthogonal closed subspaces.
2. Show that each element of $H$ is a smooth field on $G$ with divergence $0$ and curl $0$. Grant the mean value theorem for harmonic functions on balls in $\mathbb{R}^3$.
3. Show that $H = 0$ for $G = \mathbb{R}^3$.
:::

::: exercise exr:hodg-hilbert1900 {level=4 source=hilbert1900}
Hilbert proved existence by following a sequence whose energies tend to the infimum.

1. Among the $C^1$ functions on $[0, 1]$ with $f(0) = a$ and $f(1) = b$ let $f_n$ be a sequence whose energies $\int_0^1 f_n'(x)^2 \, dx$ tend to the infimum. Show with @eq:hodg-parallelogram that $(f_n)$ converges uniformly, and find the limit.
2. Show that the functions $\varphi_\varepsilon$ of @ex:hodg-weierstrass do not converge uniformly as $\varepsilon \to 0$.
3. Consider the continuous, piecewise smooth functions $u$ on $\bar{\mathbb{D}}$ with $u = 0$ on the circle and $u(0) = 1$. Show with $u_\varepsilon = \min(1, \log |z| / \log \varepsilon)$ that the infimum of the energy is $0$, and that it is not attained.
:::

::: exercise exr:hodg-compute-dirichlet {level=2 compute=true}
On the unit square let $u = e^x \cos y$. Use the Go package `harmonic`, or a program of your own after @alg:hodg-relax, with the boundary values of $u$ on the grids with $n = 4, 8, 16, 32$ squares on a side.

1. Report the largest error at a grid point and the number of sweeps for the tolerance $10^{-13}$.
2. By which factors do they change when $n$ is doubled?
3. Explain why the boundary values of $x^2 - y^2$ give the exact function on each grid.
:::

::: exercise exr:hodg-lean-projection {level=2 lean=true}
Prove in Lean that $K + K^\perp = V$ for a closed subspace $K$ of a complete real inner product space $V$, with `Submodule.sup_orthogonal_of_hasOrthogonalProjection`.

```lean
import Mathlib.Analysis.InnerProductSpace.Projection.Submodule

example {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V] [CompleteSpace V]
    (K : Submodule ℝ V) (hK : IsClosed (K : Set V)) : K ⊔ Kᗮ = ⊤ := by
  sorry
```
:::
