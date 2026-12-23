---
title: The inverse function theorem on manifolds
---

N2 proved the inverse function theorem for maps between open sets of $\mathbb{R}^n$. Since manifolds look like open sets of $\mathbb{R}^n$ in charts, the theorem carries over with no new work. This section states it, uses it on the projective plane, and keeps two promises of Chapter 1.

## The theorem

::: theorem thm:tgt-inverse-function (Inverse function theorem for manifolds) {lean="none: Mathlib has the inverse function theorem only for maps of normed spaces"}
Let $F \colon M \to N$ be a smooth map between manifolds of the same dimension $n$, and let $p \in M$. If $dF_p \colon T_pM \to T_{F(p)}N$ is an isomorphism, then there are open sets $U \ni p$ and $V \ni F(p)$ such that $F|_U \colon U \to V$ is a diffeomorphism.
:::

::: proof
Take charts $(U_0, \varphi)$ at $p$ and $(V_0, \psi)$ at $F(p)$ with $F(U_0) \subseteq V_0$, and let $\hat{F} = \psi \circ F \circ \varphi^{-1}$. By @eq:tgt-differential-coordinates, the Jacobian matrix $D\hat{F}(\varphi(p))$ is the matrix of $dF_p$, so it is invertible. By the inverse function theorem of N2 (@thm:inverse-function), there are open sets $W \ni \varphi(p)$ and $W' \ni \psi(F(p))$ such that $\hat{F} \colon W \to W'$ is a bijection with a smooth inverse. Let $U = \varphi^{-1}(W)$ and $V = \psi^{-1}(W')$. Then $F|_U = \psi^{-1} \circ \hat{F} \circ \varphi$ is a composite of diffeomorphisms $U \to W \to W' \to V$.
:::

A smooth map $F$ is a [[local-diffeomorphism|local diffeomorphism]] when each point of $M$ has an open neighbourhood $U$ such that $F(U)$ is open and $F|_U \colon U \to F(U)$ is a diffeomorphism. This is the notion of N2, with manifolds in place of open sets. By @thm:tgt-inverse-function and the chain rule, $F$ is a local diffeomorphism exactly when $dF_p$ is an isomorphism at each point $p$. A local diffeomorphism is an open map, since it maps each small open set onto an open set.

A local diffeomorphism need not be one to one. The map $\theta \mapsto (\cos\theta, \sin\theta)$ from $\mathbb{R}$ to $S^1$ is a local diffeomorphism, and it wraps the line around the circle infinitely often. A bijective local diffeomorphism is a diffeomorphism, since its inverse is smooth near each point.

## The double cover of the projective plane

::: proposition prop:tgt-double-cover (The sphere covers the projective plane twice) {lean="none: the statement uses the smooth structure of the projective plane, which this library has not defined yet"}
The quotient map $\pi \colon S^2 \to \mathbb{R}P^2$ is a local diffeomorphism. Each point $[\mathbf{x}]$ has exactly two preimages $\pm\mathbf{x}/\lVert \mathbf{x} \rVert$. Each affine chart domain $U_i = \{ x^i \ne 0 \}$ has the preimage $\{ x^i > 0 \} \cup \{ x^i < 0 \}$, two open hemispheres, and $\pi$ maps each hemisphere diffeomorphically onto $U_i$.
:::

::: proof
The two preimages come from @def:smf-real-projective-space. Take $i = 3$, so $U_3 = \{ z \ne 0 \}$ with the chart $\varphi_3[x : y : z] = (x/z, y/z)$. On the open upper hemisphere $H_+ = \{ z > 0 \}$, the map $\varphi_3 \circ \pi$ is $(x, y, z) \mapsto (x/z, y/z)$, which is smooth. Its inverse is $\mathbf{a} \mapsto (\mathbf{a}, 1)/\sqrt{1 + \lVert \mathbf{a} \rVert^2}$, the point of $H_+$ on the line through $(\mathbf{a}, 1)$. This inverse is smooth into $\mathbb{R}^3$, hence smooth into $S^2$ in each stereographic chart. So $\pi|_{H_+} \colon H_+ \to U_3$ is a diffeomorphism. The same holds for $H_- = \{ z < 0 \}$, with the inverse $\mathbf{a} \mapsto -(\mathbf{a}, 1)/\sqrt{1 + \lVert \mathbf{a} \rVert^2}$. The other affine charts work the same way, and the six open hemispheres cover $S^2$.
:::

We can also see this in the local representative @eq:tgt-quotient-local, $\hat{\pi}(\mathbf{u}) = 2\mathbf{u}/(s - 1)$ with $s = \lVert \mathbf{u} \rVert^2$. Its Jacobian matrix is
$$ D\hat{\pi}(\mathbf{u}) = \frac{2}{s - 1} \, I - \frac{4}{(s - 1)^2} \, \mathbf{u}\mathbf{u}^{\mathsf T} . $$
The vector $\mathbf{u}$ is an eigenvector with the eigenvalue $2/(s - 1) - 4s/(s - 1)^2 = -2(s + 1)/(s - 1)^2$, and a vector orthogonal to $\mathbf{u}$ has the eigenvalue $2/(s - 1)$. So
$$ \det D\hat{\pi}(\mathbf{u}) = -\frac{4(s + 1)}{(s - 1)^3} , $$ {#eq:tgt-double-cover-det}
which never vanishes where $s \ne 1$. At $\mathbf{u} = (2, 0)$ it is $-20/27$, and at $\mathbf{u} = (0.5, 0)$ it is $320/27$. The package `examples/G4/tangent` computes the Jacobian matrix by @alg:tgt-pushforward and finds $-0.740741$ and $11.851852$, the same values to six places.

The sign of the determinant changes between the two hemispheres $s < 1$ and $s > 1$ of the chart $\varphi_N$, which are the southern and northern hemispheres. The antipodal map sends one to the other, and $\pi$ cannot tell them apart. Chapter 9 turns this into the proof that $\mathbb{R}P^2$ is not orientable. @fig:tgt-double-cover shows two small discs about $\mathbf{p}$ and $-\mathbf{p}$ that map onto one disc of $\mathbb{R}P^2$.

::: figure fig:tgt-double-cover {fig=g4-tgt-double-cover width=1.0}
The double cover $S^2 \to \mathbb{R}P^2$. (a) Two small discs on $S^2$ about the antipodal points $\mathbf{p}$ and $-\mathbf{p}$, each with a marked direction. (b) Their common image in the affine chart $\varphi_3$ of $\mathbb{R}P^2$. The two marked directions arrive turned in opposite senses, since the antipodal map reverses the orientation of the sphere.
:::

## Invariance of dimension and of the boundary

Chapter 1 used two facts that it did not prove. The first is that the dimension of a smooth manifold is well defined. The second is that no point of a manifold with boundary is both an interior point and a boundary point. Both follow from the linear algebra of the differential.

::: theorem thm:tgt-invariance (Invariance of dimension and of the boundary) {lean="none: this library has not stated it yet"}
1. If a nonempty open set of $\mathbb{R}^m$ is diffeomorphic to an open set of $\mathbb{R}^n$, then $m = n$. So a nonempty smooth manifold has one dimension.
2. Let $M$ be a smooth manifold with boundary. No point of $M$ is both an interior point and a boundary point. So $M$ is the disjoint union of $\operatorname{Int} M$ and $\partial M$.
:::

::: proof
1. Let $F \colon U \to V$ be a diffeomorphism and $\mathbf{a} \in U$. By @thm:tgt-chain-rule, $dF_{\mathbf{a}} \colon T_{\mathbf{a}}U \to T_{F(\mathbf{a})}V$ is an isomorphism. By @thm:tgt-basis the two spaces have the dimensions $m$ and $n$, so $m = n$. If a manifold had charts into $\mathbb{R}^m$ and $\mathbb{R}^n$ at one point, their transition map would be a diffeomorphism between nonempty open sets of $\mathbb{R}^m$ and $\mathbb{R}^n$.

2. Suppose $p$ has a chart $(U, \varphi)$ with $\varphi(p)$ in the open set $\{ x^n > 0 \}$, and a chart $(V, \psi)$ with $\psi(p) \in \partial\mathbb{H}^n$. Shrink $U$ so that $U \subseteq V$ and $\varphi(U) \subseteq \{ x^n > 0 \}$. Then $\varphi(U)$ is open in $\mathbb{R}^n$. The map $\tau = \psi \circ \varphi^{-1} \colon \varphi(U) \to \mathbb{H}^n$ is smooth, with values in $\mathbb{H}^n$. Its inverse $\sigma = \varphi \circ \psi^{-1}$ is smooth on $\psi(U)$ in the sense of Chapter 1: near $\psi(p)$ it extends to a smooth map $\tilde{\sigma}$ on an open set of $\mathbb{R}^n$. From $\tilde{\sigma} \circ \tau = \mathrm{id}$ near $\varphi(p)$ and the chain rule, $D\tilde{\sigma}(\psi(p)) \, D\tau(\varphi(p)) = I_n$. So the square matrix $D\tau(\varphi(p))$ is invertible. By @thm:inverse-function, $\tau$ maps a neighbourhood of $\varphi(p)$ onto an open set of $\mathbb{R}^n$ that contains $\psi(p)$. Each open set of $\mathbb{R}^n$ that contains a point with $x^n = 0$ contains points with $x^n < 0$. But $\tau$ takes values in $\mathbb{H}^n$, a contradiction.
:::

For topological manifolds both statements are true as well, but the differential is not available. G5 proves them with homology. The smooth proofs above show the typical use of the differential: a question about maps becomes a question about linear maps, and linear algebra answers it.

::: check chk:tgt-inverse
1. At which points is $F(x, y) = (e^x \cos y, e^x \sin y)$ a local diffeomorphism of $\mathbb{R}^2$? Is it a diffeomorphism onto its image?
2. Show that the map $S^1 \to S^1$, $z \mapsto z^2$ in complex notation, is a local diffeomorphism, and count the preimages of each point.
3. Part 1 of @thm:tgt-invariance is about diffeomorphisms. Why does its proof not work for homeomorphisms between open sets of $\mathbb{R}^m$ and $\mathbb{R}^n$?
:::
