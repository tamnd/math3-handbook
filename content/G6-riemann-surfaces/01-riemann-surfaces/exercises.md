---
title: Exercises
---

::: exercise exr:rsurf-sphere-transition {level=1}
On $\mathbb{P}^1$ take the charts $\varphi_0(z) = z$ on $\mathbb{C}$ and $\varphi_1(z) = 1/z$ on $\mathbb{P}^1 \setminus \{ 0 \}$, with $\varphi_1(\infty) = 0$.

1. Find the images of $\mathbb{C} \setminus \{ 0 \}$ under both charts and the transition map $\varphi_1 \circ \varphi_0^{-1}$.
2. Show that it is holomorphic with a holomorphic inverse.
3. Show that the chart $\bar{z}$ on $\mathbb{C}$ and the chart $1/z$ are not compatible.
:::

::: exercise exr:rsurf-liouville {level=1}
Let $f$ be a holomorphic function on $\mathbb{P}^1$.

1. Show that $f$ is bounded on $\mathbb{C}$, by the compactness of $\mathbb{P}^1$.
2. Deduce from Liouville's theorem (@thm:cif-liouville) that $f$ is constant, without @thm:rsurf-compact-constant.
:::

::: exercise exr:rsurf-order-rational {level=1}
Let $f(z) = (z^2 - 1)/z^3$ on $\mathbb{P}^1$.

1. Find $\operatorname{ord}_p f$ at each point $p \in \mathbb{C}$ where it is not $0$.
2. Find $\operatorname{ord}_\infty f$ in the chart $w = 1/z$.
3. Check that the orders add up to $0$, as @eq:rsurf-sphere-orders says.
:::

::: exercise exr:rsurf-torus-orders {level=1}
Let $\Lambda = \mathbb{Z} \omega_1 + \mathbb{Z} \omega_2$, and let $\wp$ be the Weierstrass function (@def:ell-wp), a meromorphic function on $\mathbb{C}/\Lambda$.

1. Find $\operatorname{ord}_{[0]} \wp$ and $\operatorname{ord}_{[0]} \wp'$.
2. Show that $\wp'$ is odd, and deduce that it vanishes at the three half periods. Find its orders there (@prop:ell-distinct-roots).
3. Check that the orders of $\wp'$ on $\mathbb{C}/\Lambda$ add up to $0$.
:::

::: exercise exr:rsurf-circle {level=2}
Let $C = \{ x^2 + y^2 = 1 \} \subset \mathbb{C}^2$.

1. Show that $C$ is a smooth affine plane curve.
2. Show that $(x, y) \mapsto x + i y$ maps $C$ bijectively onto $\mathbb{C} \setminus \{ 0 \}$, with inverse $t \mapsto ((t + t^{-1})/2, (t - t^{-1})/(2 i))$.
3. Deduce that $C$ is biholomorphic to $\mathbb{C} \setminus \{ 0 \}$.
:::

::: exercise exr:rsurf-fermat {level=2}
Let $C$ be the Fermat curve $x^d + y^d = z^d$ with $d \ge 2$, and $\zeta = e^{2 \pi i/d}$.

1. Find its singular points directly, and its $d$ points at infinity.
2. Show that over each $x$ with $x^d \neq 1$ the affine curve has $d$ points, $(x, \zeta^k y)$.
3. Continue $y$ along a small loop around $x = 1$, and show that it returns as $\zeta y$. Deduce that $C$ is connected.
:::

::: exercise exr:rsurf-infinity {level=2}
Let $h$ be a polynomial of degree $n \ge 1$ with distinct roots, and let $C$ be the affine curve $y^2 = h(x)$.

1. For $n = 2m - 1$ and $n = 2m$, put $u = 1/x$ and $v = y/x^m$. Find the curve in $(u, v)$ that extends $C$ over $x = \infty$.
2. Show that it adds one point for odd $n$ and two points for even $n$.
3. Show that the glued space is Hausdorff. Separate the added points from each other and from the points of $C$.
:::

::: exercise exr:rsurf-compact-onto {level=2}
Let $F \colon X \to Y$ be a holomorphic map, with $X$ compact.

1. Using @thm:rsurf-local-normal-form, without @thm:rsurf-open-mapping, show that $F(X)$ is open in $Y$ when $F$ is not constant.
2. Deduce that $F$ is onto or constant, and that $Y$ is then compact.
3. Show that a meromorphic function on a compact Riemann surface that is not constant has a zero and a pole.
:::

::: exercise exr:rsurf-klein-points {level=2}
Let $C$ be the Klein quartic $x^3 y + y^3 z + z^3 x = 0$.

1. Find its points on the line at infinity $z = 0$ and on the lines $x = 0$ and $y = 0$.
2. Count its points over $\mathbb{F}_2$ and $\mathbb{F}_3$ by hand, and compare with @alg:rsurf-singular.
3. Show that $(x : y : z) \mapsto (y : z : x)$ maps $C$ onto itself.
:::

::: exercise exr:rsurf-pole-orders {level=2}
Let $X$ be the compact surface $y^2 = x^5 - 1$ of Section 1.7, with the point $\infty$ over $x = \infty$.

1. At the point $(1, 0)$, use @eq:rsurf-branch-chart to find $\operatorname{ord}_{(1, 0)} (x - 1)$ and $\operatorname{ord}_{(1, 0)} y$.
2. At $\infty$, use the chart $v$ of @eq:rsurf-second-chart to show that $\operatorname{ord}_\infty x = -2$ and $\operatorname{ord}_\infty y = -5$.
3. Which pole orders at $\infty$ occur for the functions $x^i y^j$ with $j \le 1$?
:::

::: exercise exr:rsurf-irreducible {level=3}
This exercise completes @thm:rsurf-projective-curve. Let $C$ be a smooth projective plane curve given by $F$.

1. Show that the transition map from the chart $x/z$ of $C \cap U_z$ to the chart $z/x$ of $C \cap U_x$ is $t \mapsto 1/t$ where both are charts.
2. Let $F = G H$ with $G$ and $H$ homogeneous of positive degree. Show that $F$ and its partial derivatives vanish at each common zero of $G$ and $H$.
3. Show that two homogeneous polynomials of positive degree in $x, y, z$ have a common zero in $\mathbb{P}^2$, by the resultant in $z$ after a linear change of coordinates. Deduce that $F$ is irreducible.
:::

::: exercise exr:rsurf-klein-mod-p {level=3}
Let $F = x^3 y + y^3 z + z^3 x$, and let $p$ be a prime.

1. Repeat the proof of @prop:rsurf-fermat-klein-smooth over an algebraically closed field of characteristic $p$, and show that $F_x$, $F_y$ and $F_z$ have no common zero other than $0$ when $p \neq 2, 7$.
2. Check that $(1 : 2 : 4)$ is a common zero of $F$ and its partial derivatives modulo $7$.
3. Show that $(x : y : z) \mapsto (y : z : x)$ fixes $(1 : 2 : 4)$ modulo $7$.
:::

::: exercise exr:rsurf-aut-c {level=3}
This exercise finds $\operatorname{Aut}(\mathbb{C})$ a second way. Let $F$ be an automorphism of $\mathbb{C}$.

1. Show that $|F(z)| \to \infty$ as $|z| \to \infty$. Use the compactness of $F^{-1}$ of a closed disc.
2. Deduce with @thm:laur-riemann-removable, applied to $1/F(1/w)$, that $F$ extends to a holomorphic map $\mathbb{P}^1 \to \mathbb{P}^1$ with $F(\infty) = \infty$.
3. Show that $F$ is a polynomial, by @prop:rsurf-meromorphic-maps and @prop:rsurf-sphere-functions. Conclude with @thm:rsurf-local-normal-form that $F(z) = a z + b$ with $a \neq 0$.
:::

::: exercise exr:rsurf-triangulable {level=3}
Let $X$ be a compact Riemann surface.

1. Show that the atlas of $X$ is a smooth atlas, and that the inverse of a holomorphic chart is a smooth parametrization.
2. Use @thm:pou-triangulation to give $X$ a triangulation with finitely many triangles.
3. Show that each triangle can be oriented by the orientation of @prop:rsurf-orientable, consistently with its neighbours. Deduce that the word of $X$ from @lem:cw-one-polygon is orientable.
:::

::: exercise exr:rsurf-rado {level=4 source=rado1925}
This exercise outlines Radó's theorem: each Riemann surface $X$ has a countable base.

1. Let $Y$ be a connected Hausdorff space that is locally homeomorphic to $\mathbb{R}^2$, and $f \colon Y \to \mathbb{C}$ a continuous map whose fibres are discrete. Show that $Y$ has a countable base. Take the family of those components of preimages of rational discs that have a countable base, and show that it is countable.
2. Let $D \subset X$ be a closed coordinate disc. Grant a harmonic function $u$ on $X \setminus D$ that is not constant, from Perron's method of Chapter 9.
3. The form $\partial u$ is a holomorphic differential. Integrate it on the universal cover of $X \setminus D$ to get a holomorphic function, and apply part 1. Deduce that $X$ has a countable base.
:::

::: exercise exr:rsurf-polynomial-inverse {level=4 source=forster1981}
Let $P$ be a polynomial of degree $n \ge 2$, and let $X$ be the curve $P(w) = z$ in $\mathbb{C}^2$.

1. Show that $X$ is smooth and that $(z, w) \mapsto w$ is a biholomorphic map $X \to \mathbb{C}$. On $X$, the inverse of $P$ is the function $w$.
2. Show that the map $(z, w) \mapsto z$ has $n$ preimages over each $z$ that is not a critical value $P(w_0)$ with $P'(w_0) = 0$.
3. Let $P'$ have a zero of order $k - 1$ at $w_0$. Show that $w - w_0$ is a power series in $(z - P(w_0))^{1/k}$ near $(P(w_0), w_0)$.
4. For $P(w) = w^3 - 3 w$, find the critical values, and show that a loop around one of them swaps two of the three values of $w$.
:::

::: exercise exr:rsurf-compute {level=2 compute=true}
Use the Go package `continuation`, or a program of your own after @alg:rsurf-continue, on $F = y^2 - x^5 + 1$.

1. Start at $x = 1/2$ with $y_0 = i \sqrt{31/32}$. Follow $y$ once around the circle $|x - 1| = 1/2$, and report whether it returns to $y_0$ or to $- y_0$.
2. Start at $x = 2$ with $y_0 = \sqrt{31}$, and follow $y$ once around the circle $|x| = 2$, which goes around all five roots.
3. Explain both answers by the branch points of Section 1.6 and the point at infinity of Section 1.7.
:::

::: exercise exr:rsurf-lean {level=2 lean=true}
A holomorphic function on a compact connected complex manifold of dimension $1$ is constant, as @thm:rsurf-compact-constant says. Prove it in Lean with `MDifferentiable.exists_eq_const_of_compactSpace`.

```lean
import Mathlib.Geometry.Manifold.Complex

open scoped Manifold

example {M : Type*} [TopologicalSpace M] [ChartedSpace ℂ M] [IsManifold 𝓘(ℂ) 1 M]
    [CompactSpace M] [ConnectedSpace M] (f : M → ℂ) (hf : MDifferentiable 𝓘(ℂ) 𝓘(ℂ) f) :
    ∃ c : ℂ, ∀ x, f x = c := by
  sorry
```
:::
