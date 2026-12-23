---
title: Exercises
---

::: exercise exr:boch-divergence {level=1}
Let $\omega$ be a $1$-form and $X = \omega^\sharp$. Show that $\delta\omega = -\operatorname{div} X$, and write $\delta\omega$ in a chart.
:::

::: exercise exr:boch-circle-sphere {level=1}
Find all harmonic $1$-forms of $S^1 \times S^2$ with the product metric. Do not use the theorem of Hodge.
:::

::: exercise exr:boch-sphere-radius {level=1}
Find $\operatorname{Ric}$, the bound of @thm:boch-lichnerowicz and $\lambda_1$ for the sphere $S^n(r)$, $n \ge 2$.
:::

::: exercise exr:boch-flat-killing {level=1}
Find all Killing fields of a flat torus $\mathbb{R}^n/\Lambda$. For which $n$ is the bound of @prop:boch-killing-number reached?
:::

::: exercise exr:boch-star {level=2}
Let $M$ be oriented. Use @eq:boch-star to show $\star\Delta_H = \Delta_H\star$. So the star of a harmonic form is harmonic. What follows for the dimensions of $\mathcal{H}^k(M)$?
:::

::: exercise exr:boch-product-tori {level=2}
Let $S$ and $T$ be flat tori. Show that each harmonic $k$-form on $S \times T$ is a sum of forms $\alpha \wedge \beta$, where $\alpha$ is harmonic on $S$ and $\beta$ on $T$. Write $b_k(S \times T)$ by the Betti numbers of $S$ and $T$.
:::

::: exercise exr:boch-normal {level=2}
Prove @cor:boch-functions in coordinates with $g_{ij} = \delta_{ij}$ and $\partial_l g_{ij} = 0$ at $p$, for example in normal coordinates.
:::

::: exercise exr:boch-bi-invariant {level=2}
Let $G$ be a compact Lie group with a bi-invariant metric. A form is bi-invariant if all left and right translations keep it. Show that each bi-invariant form is harmonic. Use the map $\nu(x) = x^{-1}$.
:::

::: exercise exr:boch-parallel {level=2}
Show that a parallel form on any Riemannian manifold is harmonic. Find a harmonic $1$-form that is not parallel, once on $\mathbb{R}^2$ and once on a compact surface.
:::

::: exercise exr:boch-low-dimension {level=3}
Let $M$ be compact and connected with $\operatorname{Ric} \ge 0$.

1. Let $b_1(M) = n - 1$, $n \ge 2$. Show that $M$ is flat and not orientable. Which surface is it for $n = 2$? Give an example for $n = 3$.
2. Which surfaces occur for $n = 2$ and $b_1 = 0$?
3. Let $n = 3$, $b_1 = 1$. Show that $M$ is a quotient of $\mathbb{R} \times F$ by a map $(t, x) \mapsto (t + c, \varphi(x))$, where $F$ is a compact connected surface with $K \ge 0$ and $\varphi$ an isometry of $F$. Which $F$ occur? Which $M$ occur up to diffeomorphism if $F$ is a round $S^2$ or $\mathbb{R}P^2$?
:::

::: exercise exr:boch-torus-group {level=3}
Let $M$ be compact and connected with $\operatorname{Ric} \le 0$. Show that the identity component of $\operatorname{Iso}(M)$ is a torus of dimension at most $n$.
:::

::: exercise exr:boch-gradient-sum {level=3}
Let $f$ be an eigenfunction with $\lambda > 0$ on a compact connected surface $M$, and let $C = |\nabla f|^2 + f^2$.

1. Show that $C$ is constant for the first eigenfunctions of the unit sphere $S^2$.
2. Suppose that $C$ is constant. Compute $\operatorname{Hess} f$ where $\nabla f \ne 0$, and use @eq:boch-functions to show that $\lambda = 2$ and $K = 1$, or $\lambda = 1$ and $K = 0$.
3. Conclude that $C$ is not constant for a spheroid with $c \ne 1$.
:::

::: exercise exr:boch-dual-lattice {level=3}
Let $T = \mathbb{R}^n/\Lambda$, and let $\Lambda^*$ be the dual lattice of all $\xi$ with $\langle \xi, x \rangle \in \mathbb{Z}$ for all $x \in \Lambda$. Show that the eigenvalues of $-\Delta$ are the numbers $4\pi^2|\xi|^2$ with $\xi \in \Lambda^*$. So $\lambda_1 = 4\pi^2 \min_{\xi \ne 0} |\xi|^2$. Show that for $n \ge 2$ there is no positive lower bound of $\lambda_1$ for all $M$ with $\operatorname{Ric} \ge 0$ and volume $1$.
:::

::: exercise exr:boch-einstein-three {level=3}
Let $M$ be a compact manifold of dimension $3$ with $\operatorname{Ric} = 2g$, and let $\omega$ be a $1$-form with $\delta\omega = 0$ and $X = \omega^\sharp$.

1. Show that $\frac12 \int_M |\mathcal{L}_X g|^2 \, dV_g = (\Delta_H\omega, \omega) - 2\int_M \operatorname{Ric}(X, X) \, dV_g$, where the norm of a symmetric form is the sum over all pairs of indices.
2. Conclude that $\Delta_H\omega = 4\omega$ if and only if $X$ is a Killing field.
3. How large is the space of these forms on the unit sphere $S^3$?
:::

::: exercise exr:boch-maximum {level=4 source=bochner1946}
Bochner's paper is about vector fields and Ricci curvature. Here is another proof for a strict sign, with a maximum in place of an integral. Let $M$ be compact.

1. Let $\operatorname{Ric} > 0$ everywhere, and let $X$ be a field with $\operatorname{div} X = 0$ whose $\nabla X$ is symmetric. Study $|X|^2$ at a maximum, and show $X = 0$.
2. Let $\operatorname{Ric} < 0$ everywhere, and let $\nabla X$ be skew. Show $X = 0$.
3. Which cases of @thm:boch-bochner and @thm:boch-killing does this argument not give? Then read the paper and compare its fields and its proofs with these.
:::

::: exercise exr:boch-lowest {level=4 source=petersenwink2021}
Let $M$ be compact and connected, let $1 \le k \le \frac{n}{2}$, and let $\lambda_1 \le \lambda_2 \le \dots$ be the eigenvalues of $\hat{R}$ at a point, with multiplicity. This is a theorem of Petersen and Wink: if $\lambda_1 + \dots + \lambda_{n-k} > 0$ at every point, then $b_k(M) = 0$.

1. Let $\Xi \in \Lambda^2 T_pM$ with $|\Xi| = 1$. Show that $|\Xi\omega|^2 \le k|\omega|^2$ for each $k$-form $\omega$. Use a basis in which $\Xi = \sum \mu_j \, e_{2j-1} \wedge e_{2j}$.
2. Show that $\langle \mathcal{R}(\omega), \omega \rangle \ge k(\lambda_1 + \dots + \lambda_{n-k}) |\omega|^2$, and prove the theorem.
3. Check the theorem on $\mathbb{C}P^2$ for $k = 1$ and $k = 2$.
:::

::: exercise exr:boch-spheroids {level=2 compute=true}
1. Compute $\lambda_1$ and $nk$ for the spheroids with $c = 0.5$, $1$ and $2$, and then for $c = 0.9$ and $1.1$. For which frequency is $\lambda_1$ reached?
2. Compute $\lambda_1$ for $c = 0.2$, $0.1$ and $0.05$. The spheroid becomes a flat disc with two sides. Compare with $3.38996$, the least positive eigenvalue of the unit disc for functions whose normal derivative is $0$ on the boundary.
:::

::: exercise exr:boch-lean {level=2 lean=true}
Prove in Lean the step of @prop:boch-shortest: a vector $h$ that is orthogonal to $e$ is not longer than $h + e$.

```lean
example {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V] (h e : V)
    (he : inner ℝ h e = 0) : ‖h‖ ≤ ‖h + e‖ := by
  sorry
```
:::
