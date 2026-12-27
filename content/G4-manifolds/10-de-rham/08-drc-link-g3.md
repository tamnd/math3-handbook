---
title: The Euler characteristic and Gauss-Bonnet
---

G3 defined the Euler characteristic of a compact surface as $V - E + F$ for a triangulation, proved that it does not depend on the triangulation, and computed the total curvature $\int K \, dA = 2\pi\chi$. This section shows that $V - E + F$ is the alternating sum of the Betti numbers, and reads the Gauss-Bonnet theorem as a statement about a class in $H^2$.

## Two Euler characteristics {#sec:drc-link-g3-euler link=G3}

::: proposition prop:drc-euler (The two Euler characteristics agree) {lean="none: the statement uses de Rham cohomology, which Mathlib does not have"}
Let $S$ be a compact surface with a triangulation $\mathcal{T}$ that has $V$ vertices, $E$ edges and $F$ faces. Then
$$ V - E + F = b_0(S) - b_1(S) + b_2(S) = \chi(S) . $$ {#eq:drc-euler}
:::

::: proof
1. Let $n_0 = V$, $n_1 = E$, $n_2 = F$, let $\partial_k$ be the boundary matrices of $\mathcal{T}$ over $\mathbb{R}$, and let $r_k$ be their ranks, with $r_0 = r_3 = 0$. The simplicial Betti numbers are $\beta_k = n_k - r_k - r_{k+1}$, as in @alg:drc-betti. Then
$$ \beta_0 - \beta_1 + \beta_2 = (n_0 - r_1) - (n_1 - r_1 - r_2) + (n_2 - r_2) = n_0 - n_1 + n_2 , $$
since the ranks cancel in pairs.
2. The simplicial homology of $\mathcal{T}$ over $\mathbb{R}$ is the singular homology of $S$ [@hatcher2002, Theorem 2.27]. By @thm:drc-de-rham, $H^k(S) \cong \operatorname{Hom}(H_k(S; \mathbb{R}), \mathbb{R})$, so $\beta_k = b_k(S)$.
:::

Part 1 is linear algebra and holds for each finite complex. Part 2 rests on two theorems that we stated. The result gives a new proof that $V - E + F$ does not depend on the triangulation (@thm:ggb-chi-invariant), since the right side of @eq:drc-euler does not mention $\mathcal{T}$. It also extends the Euler characteristic of @def:ggb-euler-characteristic to nonorientable surfaces, which G3 does not treat, with $\chi(\mathbb{R}P^2) = 1$ and $\chi = 0$ for the Klein bottle.

## Gauss-Bonnet as a statement about a class {#sec:drc-link-g3-class link=G3}

Let $S$ be a compact connected oriented surface with a Riemannian metric, and let $dA$ be its area form. The form $K \, dA$ is a $2$-form, so it is closed. By the injectivity in part 1 of @thm:drc-top-cohomology, which we stated without proof, its class is determined by its integral. For $S = T^2$, @prop:drc-torus proves this. Let $\mu$ be any $2$-form with $\int_S \mu = 1$. Then the Gauss-Bonnet theorem (@thm:ggb-gauss-bonnet) says
$$ [K \, dA] = 2\pi\chi(S) \, [\mu] \quad \text{in } H^2(S) . $$ {#eq:drc-gauss-bonnet-class}
Change the metric. Then $K$ and $dA$ change, but the class does not, since the integral is still $2\pi\chi(S)$. Chapter 9 showed more: locally, $K \, dA = -d\theta$ for the connection form $\theta$ of a frame (@eq:stk-connection-curvature). So $K \, dA$ is exact on each set that has a frame, and its class is an obstruction to a frame on all of $S$. The class of $K \, dA / 2\pi$ is the Euler class of the tangent bundle, and its integral is $\chi(S)$. The planned volume G11 builds such classes for vector bundles, from the curvature of a connection.

For a surface $S \subset \mathbb{R}^3$, the Gauss map $N \colon S \to S^2$ pulls the area form of $S^2$ back to $K \, dA$. So @eq:drc-gauss-map gives $\deg N \cdot 4\pi = 2\pi\chi(S)$, and
$$ \deg N = \tfrac{1}{2}\chi(S) = 1 - g $$ {#eq:drc-gauss-map-degree}
for the surface of genus $g$. The sphere has $\deg N = 1$, the torus $0$, and the surface of genus $2$ has $-1$. The Gauss map of the torus is onto, but the outer and inner parts cancel in the count @eq:drc-degree-count.

## The hairy ball, twice {#sec:drc-link-g3-hairy link=G3}

G3 proved that each vector field on a compact oriented surface with $\chi \ne 0$ has a zero (@thm:ggb-hairy-ball). The proof summed the indices of the zeros and used the Poincaré-Hopf theorem (@thm:ggb-poincare-hopf). @prop:drc-hairy-ball proves the case $S^2$ in another way. A field without zeros would make the antipodal map homotopic to the identity, against $\deg a = -1$. The degree proof works on all the even spheres $S^{2k}$, and the case $k = 1$ is the sphere of G3. The index proof works on all the surfaces with $\chi \ne 0$. Hopf joined the two ideas: on each compact manifold the sum of the indices of a field with isolated zeros is $\chi(M)$ of @eq:drc-euler-characteristic [@hopf1927]. G9 proves this with intersection numbers (@thm:oint-poincare-hopf).

::: check chk:drc-link-g3
1. A triangulation of the Klein bottle has $V = 16$ and $E = 48$. Find $F$ from @prop:drc-euler and the Betti numbers $1, 1, 0$.
2. Find $\deg N$ for the surface of genus $3$ in $\mathbb{R}^3$.
3. Why is the class @eq:drc-gauss-bonnet-class $0$ for the torus, although $K \, dA$ is not $0$ there?
:::
