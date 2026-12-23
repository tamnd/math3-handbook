---
title: Exercises
---

::: exercise exr:rsym-cylinder {level=1}
Find the symmetry of $S^1 \times \mathbb{R}$ at the point $(e^{ia}, b)$, and all its fixed points.
:::

::: exercise exr:rsym-diagonal {level=1}
Compute $d(\operatorname{diag}(1, 2, 4), \operatorname{diag}(2, 2, 1))$ in $\mathcal{P}_3$, and the middle of the geodesic between them.
:::

::: exercise exr:rsym-rank-products {level=1}
Find the rank of $S^2 \times S^2$ and of $T^2$. Name a maximal flat in each.
:::

::: exercise exr:rsym-h2-brackets {level=1}
Let $E_1 = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}$, $E_2 = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ and $U = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$. Compute the three brackets, and check @eq:rsym-brackets for the pair of $\mathbb{H}^2$.
:::

::: exercise exr:rsym-product {level=2}
Let $M$ and $N$ be connected Riemannian manifolds. Show that $M \times N$ is symmetric exactly if $M$ and $N$ are.
:::

::: exercise exr:rsym-transport {level=2}
Let $M$ be a symmetric space, and $c$ a broken geodesic from $p$ to $q$. Show that the parallel transport along $c$ is the derivative at $p$ of an isometry of $M$. So for $q = p$ it is the derivative of an isometry that fixes $p$. Which one is it on $S^2$, for a triangle with three right angles?
:::

::: exercise exr:rsym-invariance {level=2}
Show that $d(A, B) = d(A^{-1}, B^{-1}) = d(CAC^{\mathsf{T}}, CBC^{\mathsf{T}})$ for $A, B \in \mathcal{P}_n$ and $C \in \mathrm{GL}(n, \mathbb{R})$. Find an isometry of $\mathcal{P}_n$ that exchanges $A$ and $B$.
:::

::: exercise exr:rsym-closed-geodesics {level=2}
Let $M$ be a compact symmetric space of rank $1$. Show that all its geodesics are closed, and that all have the same least period at unit speed. Consider the closure of $\{\exp(tX)\}$ in $G$.
:::

::: exercise exr:rsym-determinant {level=2}
Let $\gamma$ be the geodesic of $\mathcal{P}_n$ from $A$ to $B$. Show that $\det \gamma(t) = (\det A)^{1 - t}(\det B)^t$. Show that $\det((1 - t)A + tB)$ is at least as large for $0 \le t \le 1$. When are they equal?
:::

::: exercise exr:rsym-abelian {level=3}
Show that the fundamental group of a symmetric space is abelian. Find first what the symmetry at $p$ does with a geodesic loop at $p$.
:::

::: exercise exr:rsym-cpn-dual {level=3}
Let $n \ge 2$, and let $\mathfrak{p}$ be the space of the matrices $X_v = \begin{pmatrix} 0 & -v^* \\ v & 0 \end{pmatrix}$ with $v \in \mathbb{C}^n$ and $|X_v| = |v|$, for the pair $(\mathrm{SU}(n + 1), \mathrm{S}(\mathrm{U}(1) \times \mathrm{U}(n)))$.

1. Compute $K(X_v, X_w)$ by brackets for orthonormal $v, w$, and compare it with @eq:rcur-cpn.
2. Which curvatures does the dual space have? Which totally geodesic surfaces have the extreme curvatures?
:::

::: exercise exr:rsym-conjugate {level=3}
Let $X \in \mathfrak{p}$ be a unit vector, and $\gamma(t) = \exp(tX)o$. Show that $(\operatorname{ad} X)^2$ is a symmetric map of $\mathfrak{p}$, and that the conjugate points of $o$ along $\gamma$ are the $\gamma(\frac{\pi m}{\lambda})$ with $m = 1, 2, \dots$ for its eigenvalues $-\lambda^2 < 0$. Which multiplicity do they have? Check $S^n$, $\mathbb{C}P^n$ and the noncompact type.
:::

::: exercise exr:rsym-polar {level=3}
Let $g \in \mathrm{GL}(n, \mathbb{R})$. Use the geodesic of $\mathcal{P}_n$ from $1$ to $gg^{\mathsf{T}}$ to show that $g = pk$ with exactly one $p \in \mathcal{P}_n$ and $k \in \mathrm{O}(n)$. Show that $(p, k) \mapsto pk$ is a diffeomorphism from $\mathcal{P}_n \times \mathrm{O}(n)$ onto $\mathrm{GL}(n, \mathbb{R})$.
:::

::: exercise exr:rsym-sl3 {level=3}
Let $V, W$ be orthonormal tangent vectors of $\mathcal{P}_3^1$ at $1$. Show that $-\frac{1}{2} \le K(V, W) \le 0$. For which planes is $K = 0$? How many maximal flats contain the geodesic $e^{tV}$?
:::

::: exercise exr:rsym-tori {level=4 source=hunt1956b}
Let $U$ be a compact connected group of matrices, with the Lie algebra $\mathfrak{u}$ and a bi-invariant metric.

1. Let $\mathfrak{t} \subseteq \mathfrak{u}$ be a maximal abelian subspace. Show that some $H \in \mathfrak{t}$ commutes only with the elements of $\mathfrak{t}$.
2. Show that for each $X \in \mathfrak{u}$ there is a $u \in U$ with $\mathrm{Ad}(u)X \in \mathfrak{t}$.
3. Show that all maximal tori of $U$ are conjugate, and that each element of $U$ lies in one of them.
:::

::: exercise exr:rsym-negative {level=4 source=helgason2001}
Let $M$ be compact and locally symmetric with $K < 0$ and $\dim M \ge 2$. Show that its universal cover $\tilde{M}$ is a symmetric space of noncompact type and rank $1$, and that the isometries of $\tilde{M}$ are transitive on the unit tangent vectors. Then find the list of these spaces in the source.
:::

::: exercise exr:rsym-newton {level=2 compute=true}
Take ten random positive definite $3 \times 3$ matrices, and compute their centre of mass with steps of Newton. The Hessian of $\frac{1}{2}d(\cdot, A)^2$ at $X$ multiplies the entry $(a, b)$ of $S$ in an eigenbasis of $L = \log(X^{-1/2}AX^{-1/2})$ by $\kappa\coth\kappa$, where $\kappa = \frac{1}{2}|\mu_a - \mu_b|$ for the eigenvalues $\mu_a, \mu_b$ of $L$ (the factor is $1$ for $\kappa = 0$). Compare the number of steps with @alg:rsym-mean, and check the invariance under $A \mapsto CAC^{\mathsf{T}}$.
:::

::: exercise exr:rsym-lean {level=2 lean=true}
Prove the third rule of @eq:rsym-brackets in Lean.

```lean
example {L : Type*} [LieRing L] [LieAlgebra ℝ L] (θ : L →ₗ⁅ℝ⁆ L) {X Y : L}
    (hX : θ X = -X) (hY : θ Y = -Y) : θ ⁅X, Y⁆ = ⁅X, Y⁆ := by
  sorry
```
:::
