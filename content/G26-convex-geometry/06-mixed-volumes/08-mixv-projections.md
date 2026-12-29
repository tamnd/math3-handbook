---
title: Projections
---

For a unit vector $u$ and a set $A$, let $A | u^\perp$ be the orthogonal projection of $A$ onto $u^\perp$, the shadow of $A$ in the direction $u$. More generally $A | E$ is the projection onto a linear subspace $E$. This section finds the surface area and all intrinsic volumes as means of the volumes of shadows.

## Cauchy's formula

The unit cube $Q$ in $\mathbb{R}^3$ has the shadow $1$ in the direction $e_3$, the shadow $\sqrt{2}$ in the direction $(1, 1, 0)/\sqrt{2}$, and a regular hexagon of area $\sqrt{3}$ in the direction $(1, 1, 1)/\sqrt{3}$ (@fig:mixv-shadow). In each case the area is $|u_1| + |u_2| + |u_3|$. The mean of $|u_i|$ over the sphere is $1/2$, so the mean shadow is $3/2$, a quarter of the surface area $6$.

::: figure fig:mixv-shadow {fig=g26-mixv-shadow width=0.95}
The unit cube and its shadows orthogonal to $e_3$, $(1, 1, 0)$ and $(1, 1, 1)$, with their areas, all at one scale. The arrow on the cube is the direction $u$ of the light for the last shadow.
:::

::: theorem thm:mixv-cauchy (Cauchy's formula) {lean="none: Mathlib has no mixed volumes"}
Let $K$ be a convex body in $\mathbb{R}^n$, $n \ge 2$.

1. For each unit vector $u$,
   $$ |K | u^\perp|_{n-1} = n V(K, \dots, K, [0, u]) = \frac{1}{2} \int_{S^{n-1}} |\langle u, v \rangle| \, dS_K(v) . $$ {#eq:mixv-cauchy}
2. For each unit vector $v$, $\int_{S^{n-1}} |\langle u, v \rangle| \, d\sigma(u) = 2\kappa_{n-1}$.
3. The mean shadow is
   $$ \frac{1}{n \kappa_n} \int_{S^{n-1}} |K | u^\perp|_{n-1} \, d\sigma(u) = \frac{\kappa_{n-1}}{n \kappa_n} \, S(K) . $$ {#eq:mixv-mean-shadow}
:::

::: proof
Part 1. After a rotation (@prop:cvar-rotation) let $u = e_n$. For $x' \in K | u^\perp$ the line $x' + \mathbb{R} u$ meets $K$ in a segment $\{x' + su : a \le s \le b\}$, and it meets $K + t[0, u]$ in the segment with $a \le s \le b + t$. By @thm:fub-tonelli,
$$ \operatorname{vol}(K + t[0, u]) = \operatorname{vol}(K) + t \, |K | u^\perp|_{n-1} . $$
By @eq:mixv-binomial the left side is $\sum_j \binom{n}{j} t^j V(K[n - j], [0, u][j])$. The terms with $j \ge 2$ contain two parallel segments, so they are $0$ by @prop:mixv-positive. The coefficients of $t$ give the first equality. For the second, $h_{[0, u]}(v) = \max(0, \langle u, v \rangle) = \frac{1}{2}(\langle u, v \rangle + |\langle u, v \rangle|)$. Integrate with @eq:mixv-area-measure, and use $\int v \, dS_K(v) = 0$ from part 3 of @thm:mixv-area-measure.

Part 2. Put $K = B$ in part 1. The shadow of $B$ is the unit ball of $u^\perp$, and $S_B = \sigma$ by @prop:mixv-ball-measure. So $\kappa_{n-1} = \frac{1}{2} \int |\langle v, w \rangle| \, d\sigma(w)$.

Part 3. The function $(u, v) \mapsto |\langle u, v \rangle|$ is continuous and not negative. Integrate part 1 over $u$, and use @thm:fub-tonelli and part 2. The result is $\kappa_{n-1} S_K(S^{n-1}) = \kappa_{n-1} S(K)$.
:::

For $n = 3$ the factor is $\kappa_2/(3\kappa_3) = 1/4$. For the cube, @eq:mixv-cauchy has $S_Q$ with mass $1$ at each of $\pm e_i$, and it gives the area $|u_1| + |u_2| + |u_3|$ found above. The program of @fig:mixv-shadow checks the three shadows and the mean $3/2$ by a quadrature on the sphere. The function `MeanShadow` in `examples/G26/mixed` takes the facets of a polytope, computes its shadows by @eq:mixv-cauchy, and finds their mean by a quadrature. For the regular tetrahedron with edge $1$ the mean is $\sqrt{3}/4$ to three decimal places, a quarter of its surface area $\sqrt{3}$.

## Means over subspaces

Let $G = O(n)$ and let $\nu$ be the measure of @lem:mixv-rotation-measure. It is a probability measure, and it is left and right invariant. The image of $\nu$ under $g \mapsto g e_n$ does not change under $O(n)$, by the left invariance. By @lem:mixv-invariant-measure it is $\sigma/(n\kappa_n)$.

Fix $j$ with $1 \le j \le n - 1$ and let $E_0 = \mathbb{R}^j \times \{0\}$. The subspaces $g E_0$, $g \in G$, are all subspaces of dimension $j$. The projection onto $gE_0$ is the matrix $g P_0 g^{-1}$, where $P_0$ is the projection onto $E_0$, so it depends continuously on $g$. If $K \subseteq RB$, then $d_H(AK, A'K) \le R \lVert A - A' \rVert$ for matrices $A$ and $A'$. By @prop:mixv-intrinsic, $|K | gE_0|_j = V_j(K | gE_0)$, and $V_j$ is continuous by part 5 of @thm:mixv-rules. So $g \mapsto |K | gE_0|_j$ is continuous, and the mean
$$ M_j(K) = \int_G |K | gE_0|_j \, d\nu(g) $$
exists. The uniqueness in @lem:mixv-rotation-measure shows that $M_j(K)$ does not depend on a choice of the measure. In the same way $u \mapsto V_i(K | u^\perp)$ is continuous on $S^{n-1}$.

::: lemma lem:mixv-hyperplane-mean (Means over hyperplanes) {lean="none: Mathlib has no intrinsic volumes"}
Let $K$ be a convex body in $\mathbb{R}^n$, $n \ge 2$, and $0 \le i \le n - 1$. Then
$$ \frac{1}{n \kappa_n} \int_{S^{n-1}} V_i(K | u^\perp) \, d\sigma(u) = \frac{(n - i) \, \kappa_{n-1} \kappa_{n-i}}{n \kappa_n \kappa_{n-1-i}} \, V_i(K) . $$
:::

::: proof
Let $t \ge 0$. The projection is linear, so $(K + tB) | u^\perp = K | u^\perp + t (B \cap u^\perp)$. By @thm:mixv-steiner in $u^\perp$ and @prop:mixv-intrinsic,
$$ |(K + tB) | u^\perp|_{n-1} = \sum_{i=0}^{n-1} \kappa_{n-1-i} V_i(K | u^\perp) \, t^{n-1-i} . $$
By @thm:mixv-steiner, $\operatorname{vol}(L + sB) = \operatorname{vol}(L) + s S(L) + O(s^2)$. With $L = K + tB$ this gives $S(K + tB) = p'(t)$ for $p(t) = \operatorname{vol}(K + tB) = \sum_i \kappa_{n-i} V_i(K) t^{n-i}$. Now @eq:mixv-mean-shadow for $K + tB$ reads
$$ \frac{1}{n \kappa_n} \sum_{i=0}^{n-1} \kappa_{n-1-i} \, t^{n-1-i} \int V_i(K | u^\perp) \, d\sigma(u) = \frac{\kappa_{n-1}}{n \kappa_n} \sum_{i=0}^{n-1} (n - i) \kappa_{n-i} V_i(K) \, t^{n-1-i} . $$
Both sides are polynomials in $t \ge 0$, and their coefficients agree.
:::

::: theorem thm:mixv-kubota (Kubota's formula) {lean="none: Mathlib has no intrinsic volumes"}
Let $K$ be a convex body in $\mathbb{R}^n$ and $1 \le j \le n - 1$. Then
$$ V_j(K) = \binom{n}{j} \frac{\kappa_n}{\kappa_j \kappa_{n-j}} \, M_j(K) . $$ {#eq:mixv-kubota}
:::

The formula is **Kubota's formula**. For $j = n - 1$ it is @eq:mixv-mean-shadow, since $g E_0 = (g e_n)^\perp$. For $j = 1$ the shadow on the line $\mathbb{R} u$ has the length $w_K(u)$, so $M_1(K) = w(K)$, and @eq:mixv-kubota is @eq:mixv-first-intrinsic.

::: proof
Write $c_{n,j}$ for the factor in @eq:mixv-kubota, and use induction on $n \ge j$. For $n = j$ every $g$ maps $E_0$ onto itself, so $M_j(K) = \operatorname{vol}(K) = V_j(K)$, and $c_{j,j} = 1$.

Let $n > j$. Let $H$ be the set of the $h \in G$ with $h e_n = e_n$. It is a closed subgroup. Let $\varphi(h') = h' \oplus 1$ for $h' \in O(n - 1)$, the map that acts as $h'$ on $e_n^\perp = \mathbb{R}^{n-1} \times \{0\}$ and keeps $e_n$. Then $\varphi$ is an isomorphism of groups and a homeomorphism from $O(n - 1)$ onto $H$. Let $\nu'$ be the measure of @lem:mixv-rotation-measure on $O(n - 1)$, and let $\nu_H(E) = \nu'(\varphi^{-1}(E))$ be its image on $H$. It is a probability measure on $H$. It is left invariant: for $k \in H$ we have $\varphi^{-1}(kE) = \varphi^{-1}(k) \varphi^{-1}(E)$, so $\nu_H(kE) = \nu_H(E)$. Let $f(g) = |K | gE_0|_j$. By @thm:fub-fubini and the right invariance of $\nu$,
$$ M_j(K) = \int_H \int_G f(gh) \, d\nu(g) \, d\nu_H(h) = \int_G F(g) \, d\nu(g) , \qquad F(g) = \int_H f(gh) \, d\nu_H(h) . $$
Since $hE_0 \subseteq e_n^\perp$ and $g$ keeps volumes, $f(gh) = |L_g | hE_0|_j$ with $L_g = (g^{-1} K) | e_n^\perp$. With $h = \varphi(h')$ and the definition of $\nu_H$, $F(g) = \int_{O(n-1)} |L_g | h'E_0|_j \, d\nu'(h')$. This is the mean $M_j(L_g)$ in the space $e_n^\perp$ of dimension $n - 1$, with the measure $\nu'$ that defines it there. By the hypothesis of induction and the invariance of $V_j$ under $O(n)$,
$$ F(g) = \frac{V_j(L_g)}{c_{n-1,j}} = \frac{V_j(K | (g e_n)^\perp)}{c_{n-1,j}} . $$
The image of $\nu$ under $g \mapsto g e_n$ is $\sigma/(n\kappa_n)$, so @lem:mixv-hyperplane-mean with $i = j$ gives
$$ M_j(K) = \frac{1}{c_{n-1,j}} \cdot \frac{(n - j) \kappa_{n-1} \kappa_{n-j}}{n \kappa_n \kappa_{n-1-j}} \, V_j(K) . $$
Finally $c_{n-1,j} \cdot \frac{n \kappa_n \kappa_{n-1-j}}{(n - j) \kappa_{n-1} \kappa_{n-j}} = \binom{n-1}{j} \frac{n}{n - j} \cdot \frac{\kappa_n}{\kappa_j \kappa_{n-j}} = c_{n,j}$.
:::

The proof shows why two random steps give the invariant mean. Take a random hyperplane $(g e_n)^\perp$, and then a random subspace $ghE_0$ of dimension $j$ in it. Since $\nu$ is also right invariant, this is the same as one random $g$.

::: check chk:mixv-projections

1. Find the shadow area of the box $[0, a] \times [0, b] \times [0, c]$ in the direction of a unit vector $u$, and its mean over the sphere.
2. Check @eq:mixv-kubota for $j = 1$ and the unit cube in $\mathbb{R}^3$ with @ex:mixv-cube.
3. For a disc $D$ of radius $1$ in a plane of $\mathbb{R}^3$, find the mean area of its shadows with @eq:mixv-mean-shadow and @prop:mixv-flat.
:::
