---
title: Exercises
---

::: exercise exr:drc-two-circles {level=1}
Let $M$ be the disjoint union of two circles. Find $H^0(M)$ and $H^1(M)$, and give a basis of each as classes of explicit forms.
:::

::: exercise exr:drc-winding-twice {level=1}
Let $\gamma(t) = (\cos 2t, \sin 2t)$ for $t \in [0, 2\pi]$, a loop in $\mathbb{R}^2 \setminus \{0\}$ that goes twice around the origin. Compute $\int_\gamma d\theta$ from the definition. Then let $\omega$ be a closed $1$-form on $\mathbb{R}^2 \setminus \{0\}$ with $\int_{S^1} \omega = 1$. Find $\int_\gamma \omega$ without computing.
:::

::: exercise exr:drc-circle-cube {level=1}
Let $F(z) = z^3$ on the unit circle. Find $\deg F$ in two ways: by @eq:drc-degree with $\omega = d\theta$, and by counting the preimages of $1$ with their signs.
:::

::: exercise exr:drc-punctured-plane {level=2}
Prove $H^1(\mathbb{R}^2 \setminus \{0\}) \cong \mathbb{R}$ without @ex:drc-punctured, using the primitive @eq:drc-ray-primitive on a half-plane.

1. Let $\omega$ be a closed $1$-form on $\mathbb{R}^2 \setminus \{0\}$ with $\int_{S^1} \omega = 0$. Let $P(r, t) = (r\cos t, r\sin t)$ on $(0, \infty) \times \mathbb{R}$. Show that $P^*\omega = dg$ for a function $g$, with @thm:drc-poincare-lemma.
2. Show that $g(r, t + 2\pi) = g(r, t)$, so that $g$ is the pullback of a function $f$ with $df = \omega$.
3. Conclude that $[\omega] \mapsto \int_{S^1} \omega$ is an isomorphism.
:::

::: exercise exr:drc-antipodal-s2 {level=2}
Let $a$ be the antipodal map of $S^2$ and $\sigma = x \, dy \wedge dz + y \, dz \wedge dx + z \, dx \wedge dy$ restricted to $S^2$.

1. Show that $a^*\sigma = -\sigma$, and conclude that $\deg a = -1$ with @eq:drc-degree.
2. Find $\deg a$ again with @prop:drc-degree-count at the regular value $(0, 0, 1)$.
:::

::: exercise exr:drc-torus-mv {level=2}
Compute $H^1(T^2)$ with the Mayer-Vietoris sequence of the cover of part 4 of the proof of @prop:drc-torus. Find the rank of each map in the part $0 \to H^0(T^2) \to \mathbb{R}^2 \to \mathbb{R}^2 \to H^1(T^2) \to \mathbb{R}^2 \to \mathbb{R}^2$, and show that $\dim H^1(T^2) = 2$.
:::

::: exercise exr:drc-poincare-one {level=2}
Let $U \subseteq \mathbb{R}^n$ be open and star-shaped with respect to $0$, and $\omega = \sum_i a_i \, dx^i$ a closed $1$-form on $U$. Let $f(x) = \int_0^1 \sum_i a_i(tx) \, x^i \, dt$, as in @eq:drc-ray-primitive.

1. Differentiate under the integral sign, and use $\partial_j a_i = \partial_i a_j$ to show $\partial_j f(x) = \int_0^1 \frac{d}{dt} \big( t \, a_j(tx) \big) \, dt = a_j(x)$.
2. Compute $f$ for $\omega = 2xy \, dx + x^2 \, dy$ on $\mathbb{R}^2$.
3. Show that the formula fails for $d\theta$ on the plane without the ray $\{(x, 0) : x \le 0\}$, which is star-shaped with respect to $(1, 0)$ but not $0$. Give a correct primitive there.
:::

::: exercise exr:drc-klein {level=3}
The Klein bottle $K$ is the quotient of $T^2$ by the map $g(\theta, \varphi) = (\theta + \pi, -\varphi)$, which has no fixed points and satisfies $g \circ g = \mathrm{id}$.

1. Prove the analog of @lem:drc-invariant for the quotient map $T^2 \to K$.
2. Find $g^*$ on $H^1(T^2)$ and $H^2(T^2)$ in the bases of @prop:drc-torus.
3. Conclude that the Betti numbers of $K$ are $1, 1, 0$, and that $K$ is not orientable.
:::

::: exercise exr:drc-points-removed {level=3}
Let $p_1, \dots, p_m$ be distinct points of $\mathbb{R}^n$, with $n \ge 2$.

1. Prove by induction on $m$, with Mayer-Vietoris, that $H^{n-1}(\mathbb{R}^n \setminus \{p_1, \dots, p_m\}) \cong \mathbb{R}^m$ and that the other groups of positive degree are $0$.
2. For $n = 2$, show that a closed $1$-form on the plane without the $m$ points is exact if and only if its integrals around $m$ small circles, one about each point, are $0$.
:::

::: exercise exr:drc-genus-two {level=3}
Let $\Sigma_2$ be the surface of genus $2$, the union of two open sets $U$ and $V$, each a torus without a closed disc, with $U \cap V$ an open annulus.

1. Show that the torus without a point has the Betti numbers $1, 2, 0$. Use Mayer-Vietoris for the torus as the union of the torus without a point and a small disc.
2. Show that the torus without a closed disc has the same groups as the torus without a point.
3. Use Mayer-Vietoris for $\Sigma_2 = U \cup V$ to prove $b_1(\Sigma_2) = 4$ and $b_2(\Sigma_2) = 1$. You may use $H^2(\Sigma_2) \ne 0$ (part 1 of @thm:drc-top-cohomology, since $\Sigma_2$ is orientable).
:::

::: exercise exr:drc-fixed-points {level=3}
Let $F \colon S^n \to S^n$ be smooth.

1. If $F(x) \ne x$ for all $x$, show that $F$ is homotopic to the antipodal map, with the homotopy along the great circle from $F(x)$ to $-x$. Conclude $\deg F = (-1)^{n+1}$.
2. If $F(x) \ne -x$ for all $x$, show that $\deg F = 1$.
3. Let $n$ be even. Show that $F$ has a point with $F(x) = x$ or a point with $F(x) = -x$.
:::

::: exercise exr:drc-derham1931 {level=4 source=derham1931}
De Rham's thesis proves two statements about a closed manifold [@derham1931]. First, a closed form whose integrals over all cycles are $0$ is exact. Second, for given numbers on a basis of the cycles of dimension $k$, there is a closed $k$-form with these integrals.

1. Show that the two statements say that the de Rham map @eq:drc-de-rham-map is one to one and onto.
2. On $T^2$, find a closed $1$-form with the integrals $c_1$ over $a$ and $c_2$ over $b$. Check the first statement with @prop:drc-torus.
3. On $S^2$, each closed curve bounds. What do the two statements say about the closed $1$-forms on $S^2$? Prove this directly with Mayer-Vietoris.
:::

::: exercise exr:drc-bott1982 {level=4 source=bott1982}
Bott and Tu prove finiteness, duality and the Künneth formula by one induction on a good cover [@bott1982, Section 5].

1. Let $M$ have a finite good cover. Prove that each $H^k(M)$ has finite dimension, by induction on the number of open sets. Use @eq:drc-mayer-vietoris for $U_1 \cup \dots \cup U_{m-1}$ and $U_m$, and show that the intersection has a good cover with $m - 1$ sets.
2. Let $H^1_c(\mathbb{R})$ be the closed $1$-forms with compact support on $\mathbb{R}$, modulo the forms $df$ with $f$ of compact support. Show that $\int_{\mathbb{R}}$ is an isomorphism $H^1_c(\mathbb{R}) \cong \mathbb{R}$.
3. Explain why $H^1_c(\mathbb{R}) \ne H^1(\mathbb{R})$, and which of the two pairs with $H^0(\mathbb{R})$ as in @eq:drc-poincare-pairing.
:::

::: exercise exr:drc-compute-betti {level=2 compute=true}
The package `examples/G4/cohomology` computes Betti numbers by @alg:drc-betti.

1. Build the torus and the Klein bottle with the test helper `grid` on $3 \times 4$ squares (the tests use $3 \times 3$ and $4 \times 4$), and compute their Betti numbers over both fields.
2. The octahedron has the $6$ vertices $\pm e_1, \pm e_2, \pm e_3$ and $8$ triangles. Compute its Betti numbers, and compare them with those of the tetrahedron.
3. Compute the Betti numbers of the boundary of the $4$-simplex, a triangulation of $S^3$.
:::

::: exercise exr:drc-compute-degree {level=2 compute=true}
Use `Degree` of @alg:drc-degree.

1. Compute the degree of $z \mapsto z^2 \bar{z}$ and of $z \mapsto (z^3 - 1)/(z^2 + 4)$ at two regular values, and list the preimages with their signs.
2. Let $F(z) = z + 0.1 / \bar{z}$, a smooth map of $S^2$ with $F(0) = \infty$. Compute the signed count at $w = 3$, $w = 1 + 2i$ and $w = 0.5i$. Explain the three results with the preimages of $\infty$.
:::

::: exercise exr:drc-lean {level=2 lean=true}
In degree $0$, @prop:drc-h0 says that a function with derivative $0$ on a connected open set is constant. In Mathlib this is `IsOpen.is_const_of_deriv_eq_zero`. Prove the statement below with it.

```lean
example (f : ℝ → ℝ) (s : Set ℝ) (hs : IsOpen s) (hc : IsPreconnected s)
    (hf : DifferentiableOn ℝ f s) (h0 : ∀ x ∈ s, deriv f x = 0) {x y : ℝ}
    (hx : x ∈ s) (hy : y ∈ s) : f x = f y := by
  sorry
```
:::

::: lean exr:drc-lean
:::
