---
title: Exercises
---

::: exercise exr:mnkp-three-bodies {level=2}
Find $S_K$ for the box $[0, a] \times [0, b] \times [0, c]$, for the cylinder $\{x : x_1^2 + x_2^2 \le r^2, \; 0 \le x_3 \le t\}$ and for the half ball $B \cap \{x_3 \ge 0\}$ in $\mathbb{R}^3$. Check part 2 of @prop:mnkp-area-measure in each case. Hint: for the half ball, show first that $S_K$ has no mass on the open lower half of the sphere outside $-e_3$. Then use the shadows and @thm:mnkp-cosine.
:::

::: exercise exr:mnkp-six-vectors {level=1}
The six vectors $(4, 0)$, $(1, 3)$, $(-2, 2)$, $(-3, -1)$, $(-1, -2)$, $(1, -2)$ have the sum $0$. Find the corners of the hexagon whose edges have these vectors as outer normals, each vector as long as its edge. Find its area.
:::

::: exercise exr:mnkp-cube-diagonal {level=1}
Find the area of the shadow of the cube $[0, 1]^3$ on the plane orthogonal to $(1, 1, 1)$ by Cauchy's formula (@thm:mixv-cauchy). Check it by the shape of the shadow.
:::

::: exercise exr:mnkp-blaschke-plane {level=1}
Show that for two bodies $K$ and $L$ in the plane with interior points, $K \# L$ is a translate of $K + L$. Why does the statement need the words "a translate of"?
:::

::: exercise exr:mnkp-why-balance {level=2}
Let $P$ be a polytope with interior points, with facets $F_i$, outer normals $u_i$ and areas $a_i$. Let $v$ be a unit vector. Show without mixed volumes that
$$ \sum_{\langle u_i, v \rangle > 0} a_i \langle u_i, v \rangle = \operatorname{vol}_{n-1}(P | v^\perp) = \sum_{\langle u_i, v \rangle < 0} a_i |\langle u_i, v \rangle| , $$
and deduce that $\sum_i a_i u_i = 0$. Then explain why no polytope has the measure $\delta_{e_1} + \delta_{e_2} + \delta_{-e_1}$ in the plane.
:::

::: exercise exr:mnkp-gradient {level=2 compute=true}
Let $u_1, \dots, u_6$ be $e_1$, $-e_1$, $e_2$, $-e_2$, $e_3$ and $(0, -0.6, -0.8)$ in $\mathbb{R}^3$, and let the areas be $2, 2, 4, 1, 4, 5$. Check @eq:mnkp-balance. Run `Solve` of `examples/G26/minkowski` to find the polytope, and find it exactly: it is a prism. Compare the volumes.
:::

::: exercise exr:mnkp-plane-sum {level=2}
(a) Show $S_{K + L} = S_K + S_L$ for convex bodies in the plane. Prove it first for polygons, from their edges, and then by a limit. (b) Let $C = [0, 1]^3$, and let $\lambda_i$ be the length measure on the great circle $S^2 \cap e_i^\perp$. Show that $S_{C + tB} = S_C + t(\lambda_1 + \lambda_2 + \lambda_3) + t^2 \sigma$ for $t \ge 0$, so that $S_{C + tB} \ne S_C + S_{tB}$ for $t > 0$.
:::

::: exercise exr:mnkp-two-tetrahedra {level=2}
Let $T$ have the corners $(p, q, r)$, $(p, -q, -r)$, $(-p, q, -r)$, $(-p, -q, r)$. Show that $p = q = r = 1$ and $p = q = \sqrt{3/2}$, $r = 1/2$ give two tetrahedra whose four facets all have the area $2\sqrt{3}$, but whose volumes differ. Why does this not contradict @thm:mnkp-polytopes?
:::

::: exercise exr:mnkp-lean-triangle {level=2 lean=true}
Let $\rho(p) = (p_2, -p_1)$, the quarter turn in the negative sense. For a triangle with corners $a, b, c$ in the positive sense, $\rho(b - a)$ is the outer normal of the edge $[a, b]$, as long as the edge. In Lean, prove $\rho(b - a) + \rho(c - b) + \rho(a - c) = 0$ and $\langle p, \rho(p) \rangle = 0$. This is @eq:mnkp-balance for a triangle.
:::

::: exercise exr:mnkp-ellipsoids {level=2}
(a) Show that $h_{\Pi K}(x) = n V(K[n-1], [-x/2, x/2])$ for all $x \in \mathbb{R}^n$. (b) Let $A$ be an invertible linear map. Show $\Pi(AK) = |\det A| \, A^{-\mathsf T} \Pi K$ and $\operatorname{vol}(\Pi(AK)) = |\det A|^{n-1} \operatorname{vol}(\Pi K)$. (c) Find $\Pi E$ and the areas of the shadows of the ellipsoid $E = AB$.
:::

::: exercise exr:mnkp-plane-projection {level=2}
Let $J$ be the quarter turn of the plane. Show that $\Pi K = J(K - K)$ for every convex body $K$ in the plane. Find $\Pi T$ and its area for the triangle $T = \operatorname{conv}\{0, e_1, e_2\}$.
:::

::: exercise exr:mnkp-simplex-projection {level=2}
Show that every simplex $T$ in $\mathbb{R}^n$ with interior points has
$$ \frac{\operatorname{vol}(\Pi T)}{\operatorname{vol}(T)^{n-1}} = \frac{(n + 1) \, n^{n-1}}{(n - 1)!} , $$
which is $6$ in the plane and $18$ in $\mathbb{R}^3$.
:::

::: exercise exr:mnkp-uniform-cosine {level=2}
(a) Let $\lambda$ be the length measure on the great circle $S^2 \cap e_3^\perp$. Find $C\lambda$, and show that a flat disc is a zonoid. (b) Prove $\int_{S^{n-1}} |\langle u, v \rangle| \, d\sigma(v) = 2\kappa_{n-1}$ for unit vectors $u$ by the Gaussian integral, without Cauchy's formula.
:::

::: exercise exr:mnkp-zonotopes {level=3}
Let $P$ be a polytope that is a zonoid. Show that $P$ is a zonotope. Hint: where $h_P$ is linear, $C\rho$ is linear, and this keeps $\rho$ off many great subspheres.
:::

::: exercise exr:mnkp-cauchy-projection {level=3}
Show that $V(K[n-1], \Pi L) = V(L[n-1], \Pi K)$ for all convex bodies $K$ and $L$. Deduce the mean shadow formula @eq:mixv-mean-shadow with $L = B$.
:::

::: exercise exr:mnkp-continuity {level=3}
Let $K$ and $K_1, K_2, \dots$ be convex bodies with interior points, with $S_{K_i} \to S_K$ weakly. Show that there are points $x_i$ with $K_i + x_i \to K$ in the Hausdorff metric.
:::

::: exercise exr:mnkp-simplex-sum {level=3}
Let $u_1, \dots, u_m$ be unit vectors in $\mathbb{R}^n$ in general position: each $n$ of them are linearly independent. Show that each polytope with these facet normals is a Blaschke sum of simplices whose normals are among the $u_i$.
:::

::: exercise exr:mnkp-lp {level=4 source=huglutwakyangzhang2005}
Let $p > n$, and for a convex body $K$ with $0 \in \operatorname{int} K$ let $S_p(K, \cdot)$ have the density $h_K^{1-p}$ with respect to $S_K$, as in @sec:mnkp-smooth. Show: if $S_p(K, \cdot) = S_p(L, \cdot)$, then $K = L$. Follow the method of Lemma 2.1 of [@huglutwakyangzhang2005], which treats a normalized form of the problem: compare $\frac1n \int h_L^p \, dS_p(K, \cdot)$ with $V(K[n-1], L)$ by Hölder's inequality. Where does the proof use $p \ne n$?
:::

## Talk about it

1. The Minkowski problem fixes a body by its facet areas. Which other data of a body would you try to prescribe, and which of them could fix the body?
2. The proof of @thm:mnkp-general takes a limit of polytopes. What does such a proof not tell you about the solution?
3. Even measures appear in the projection body and in the logarithmic problem. Why is the even case easier in both?
