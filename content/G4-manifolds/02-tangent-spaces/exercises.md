---
title: Exercises
---

::: exercise exr:tgt-height-south {level=1}
Let $h(x, y, z) = z$ on $S^2$. Write $h$ in the stereographic chart $\varphi_S$, compute the matrix of $dh_p$ in the basis $\partial/\partial u^1|_p, \partial/\partial u^2|_p$, and show that it vanishes only at the north pole. At which point of the chart is $\lvert dh_p(\partial/\partial u^1|_p) \rvert$ largest along the $u^1$-axis?
:::

::: exercise exr:tgt-spherical {level=1}
Spherical coordinates on an open set of $\mathbb{R}^3$ are $(\rho, \theta, \phi)$ with $x = \rho\cos\phi\cos\theta$, $y = \rho\cos\phi\sin\theta$ and $z = \rho\sin\phi$. Express $\partial/\partial\rho$, $\partial/\partial\theta$ and $\partial/\partial\phi$ in terms of $\partial/\partial x$, $\partial/\partial y$ and $\partial/\partial z$. Show that the three vectors are orthogonal, with the lengths $1$, $\rho\cos\phi$ and $\rho$.
:::

::: exercise exr:tgt-powers {level=1}
Let $v \in T_pM$ and $f \in C^\infty(M)$. Show that $v(f^k) = k f(p)^{k-1} v(f)$ for each $k \ge 1$. If $f(p) \ne 0$, show that $v(1/f) = -v(f)/f(p)^2$, where $1/f$ is defined near $p$.
:::

::: exercise exr:tgt-equator {level=1}
Let $\gamma(t) = (\cos t, \sin t, 0)$, the equator of $S^2$. Write $\gamma$ in the chart $\varphi_N$, and find the components of $\gamma'(t)$ in the basis $\partial/\partial u^1, \partial/\partial u^2$. Check with @prop:tgt-level-set that $d\iota\big( \gamma'(t) \big) = (-\sin t, \cos t, 0)$.
:::

::: exercise exr:tgt-antipodal {level=1}
Let $a(\mathbf{x}) = -\mathbf{x}$ be the antipodal map of $S^2$. Show that $\varphi_S \circ a \circ \varphi_N^{-1}(\mathbf{u}) = -\mathbf{u}$. Find the matrix of $da_p$ in these charts, and its determinant. What is $da_{\mathbf{p}}$ as a map $\mathbf{p}^\perp \to (-\mathbf{p})^\perp$?
:::

::: exercise exr:tgt-odd-powers {level=2}
For odd $k \ge 1$ let $\mathbb{R}_k$ be the set $\mathbb{R}$ with the smooth structure of the one chart $\psi_k(t) = t^k$. So $\mathbb{R}_1 = \mathbb{R}$ and $\mathbb{R}_3 = \mathbb{R}_\psi$ of @sec:tgt-smooth-maps. Show that $\mathbb{R}_k$ and $\mathbb{R}_l$ are diffeomorphic for all odd $k$ and $l$, and find a diffeomorphism. Is the identity map $\mathbb{R}_k \to \mathbb{R}_l$ smooth when $k$ divides $l$? When $l$ divides $k$?
:::

::: exercise exr:tgt-rp1 {level=2}
Let $\pi \colon S^1 \to \mathbb{R}P^1$ be the quotient map. Use the angle chart $\theta$ of $S^1$ on $(-\pi/2, \pi/2)$ and the affine chart $[x : y] \mapsto y/x$ of $\mathbb{R}P^1$. Show that the local representative of $\pi$ is $\tan$, and conclude that $\pi$ is a local diffeomorphism. Which map $S^1 \to S^1$ does $\pi$ become under the diffeomorphism $\mathbb{R}P^1 \cong S^1$ of Chapter 1?
:::

::: exercise exr:tgt-circle-bundle {level=2}
Let $E = \{ (\mathbf{p}, \mathbf{v}) \in \mathbb{R}^2 \times \mathbb{R}^2 : \lVert \mathbf{p} \rVert = 1, \ \mathbf{p} \cdot \mathbf{v} = 0 \}$. For an angle chart $\theta$ on an open set $W$ of $S^1$, let $\chi(\mathbf{p}, \mathbf{v}) = \big( \theta(\mathbf{p}), \, -p^2 v^1 + p^1 v^2 \big)$ on the points of $E$ with $\mathbf{p} \in W$.

1. Show that these charts make $E$ a smooth $2$-manifold, and that they satisfy the conditions of @lem:smf-ambient-charts.
2. Show that the maps $TS^1 \to E$, $(p, v) \mapsto \big( p, d\iota_p(v) \big)$, and $S^1 \times \mathbb{R} \to E$, $(\mathbf{p}, t) \mapsto \big( \mathbf{p}, t(-p^2, p^1) \big)$, are diffeomorphisms.
:::

::: exercise exr:tgt-column-e1 {level=2}
Let $G \colon SO(3) \to S^2$, $G(A) = A\mathbf{e}_1$. Use the Cayley chart $c$ at $I$ and the graph chart $(x, y, z) \mapsto (y, z)$ of $S^2$ on $x > 0$. Find the matrix of $dG_I$, its rank and its kernel. Which rotations have the velocities in the kernel?
:::

::: exercise exr:tgt-integral {level=2}
Let $L(f) = \int_0^1 f'(t) \, dt$ on $C^\infty(\mathbb{R})$. Show that $L$ is linear, and that $L$ is not a derivation at any point $p$. Then show that each linear map $C^\infty(\mathbb{R}) \to \mathbb{R}$ that is a derivation at two points $p \ne q$ is $0$.
:::

::: exercise exr:tgt-dtheta {level=2}
Let $\omega = -y \, dx + x \, dy$ on $\mathbb{R}^2$. Show that $\omega$ restricts to a covector $\omega_p = \omega|_{T_pS^1}$ at each point of $S^1$, and that $\omega_p(\partial_\theta|_p) = 1$, with $\partial_\theta$ of @ex:tgt-circle-bundle. Conclude that $T^*S^1$ is diffeomorphic to $S^1 \times \mathbb{R}$. Is $\omega_p = d\theta_p$ for an angle chart $\theta$?
:::

::: exercise exr:tgt-hadamard-star {level=3}
1. Prove @prop:tgt-hadamard for an open set $U$ that is star-shaped about $\mathbf{a}$: each segment from $\mathbf{a}$ to a point of $U$ lies in $U$.
2. For $n = 1$ show that the function $g$ is unique. For $n = 2$, $\mathbf{a} = \mathbf{0}$ and $f(x, y) = xy$, find two different pairs $(g_1, g_2)$.
3. Show that Hadamard's lemma fails for $f(x) = x \lvert x \rvert$ at $a = 0$: there is no continuous $g$ with $f(x) = x g(x)$ and $g$ differentiable at $0$.
:::

::: exercise exr:tgt-curve-classes {level=3}
Let $p \in M$. Call two smooth curves $\gamma, \sigma$ through $p$, with $\gamma(0) = \sigma(0) = p$, equivalent when $(\varphi \circ \gamma)'(0) = (\varphi \circ \sigma)'(0)$ for one chart $\varphi$ at $p$.

1. Show that the relation does not depend on the chart.
2. Show that $[\gamma] \mapsto \gamma'(0)$ is a well defined bijection from the set of classes onto $T_pM$.
3. The classes form a vector space through this bijection. Describe the sum $[\gamma] + [\sigma]$ by a curve in a chart.
:::

::: exercise exr:tgt-product {level=3}
Let $M$ and $N$ be smooth manifolds, with the projections $\pi_1 \colon M \times N \to M$ and $\pi_2 \colon M \times N \to N$. Show that the map
$$ T_{(p, q)}(M \times N) \to T_pM \oplus T_qN , \qquad v \mapsto \big( d(\pi_1)_{(p, q)}(v), \, d(\pi_2)_{(p, q)}(v) \big) $$
is an isomorphism. Describe the tangent spaces of the torus $S^1 \times S^1$ in this way, and show that $T(S^1 \times S^1)$ is diffeomorphic to $S^1 \times S^1 \times \mathbb{R}^2$.
:::

::: exercise exr:tgt-boundary-diffeo {level=3}
Let $F \colon M \to N$ be a diffeomorphism of smooth manifolds with boundary: a bijection such that $F$ and $F^{-1}$ are smooth in charts, in the sense of @sec:smf-boundary. Use @thm:tgt-invariance to show that $F(\partial M) = \partial N$ and $F(\operatorname{Int} M) = \operatorname{Int} N$. Deduce that each diffeomorphism of the closed ball $\bar B^n$ of @ex:smf-closed-ball maps the sphere $S^{n-1}$ onto itself.
:::

::: exercise exr:tgt-sphere-bundle {level=3}
Let $E = \{ (\mathbf{p}, \mathbf{v}) \in \mathbb{R}^3 \times \mathbb{R}^3 : \lVert \mathbf{p} \rVert = 1, \ \mathbf{p} \cdot \mathbf{v} = 0 \}$, and let $\Phi(p, v) = \big( p, d\iota_p(v) \big)$ for $(p, v) \in TS^2$.

1. Show that $\Phi$ is a bijection of $TS^2$ onto $E$.
2. Show that the natural charts of $\varphi_N$ and $\varphi_S$, moved to $E$ by $\Phi$, satisfy the conditions of @lem:smf-ambient-charts.
3. Compute the transition map @eq:tgt-bundle-transition of the two natural charts, using the Jacobian matrix of $\mathbf{u} \mapsto \mathbf{u}/\lVert \mathbf{u} \rVert^2$.
:::

::: exercise exr:tgt-milnor {level=4 source=milnor1956}
Read Milnor's paper of 1956 on manifolds homeomorphic to the $7$-sphere [@milnor1956]. Which $7$-manifolds does he build, and from which bundles over $S^4$? Which invariant $\lambda$ does he define, and why does it show that some of these manifolds are not diffeomorphic to $S^7$? How does he prove that they are homeomorphic to $S^7$?
:::

::: exercise exr:tgt-kervaire {level=4 source=kervaire1960}
Read Kervaire's paper of 1960 [@kervaire1960]. What is the dimension of his manifold, and how is it built? State the theorem of the paper in your own words: what does it say about smooth structures? Which invariant does he use, and which step of the proof needs the smooth structure?
:::

::: exercise exr:tgt-compute {level=2 compute=true}
The package `examples/G4/tangent` has the local representative `QuotientLocal` of the quotient map $S^2 \to \mathbb{R}P^2$, from the chart $\varphi_N$ to the affine chart $\varphi_3$.

1. Show that the Jacobian matrix of $\hat{\pi}(\mathbf{u}) = 2\mathbf{u}/(s - 1)$ is $\frac{2}{s - 1} \big( I - \frac{2\mathbf{u}\mathbf{u}^{\mathsf T}}{s - 1} \big)$, with $s = \lVert \mathbf{u} \rVert^2$.
2. Compare this matrix and the determinant @eq:tgt-double-cover-det with `Jacobian` at $1000$ random points of $[-3, 3]^2$ with $\lvert s - 1 \rvert \ge 0.2$. What are the determinants at $\mathbf{u} = (2, 0)$ and $(0.5, 0)$?
3. Use `Pushforward` to find $d\pi$ of the coordinate vector $\partial/\partial u^1$ at $\mathbf{u} = (2, 0)$. Why does the answer have only a first component?
:::

::: exercise exr:tgt-lean {level=2 lean=true}
In Mathlib the differential of a map between manifolds at a point is `mfderiv`, a continuous linear map between tangent spaces. Show that the differential of the identity of $\mathbb{R}$ at $0$ is the identity.

```lean
open Manifold in
example : mfderiv 𝓘(ℝ, ℝ) 𝓘(ℝ, ℝ) (id : ℝ → ℝ) 0 = ContinuousLinearMap.id ℝ ℝ := by
  sorry
```
:::

::: lean exr:tgt-lean
:::
