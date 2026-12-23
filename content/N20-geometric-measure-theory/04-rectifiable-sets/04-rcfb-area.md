---
title: Area and coarea on rectifiable sets
---

Sections 3.3 and 3.6 integrate over subsets of $\mathbb{R}^m$. Now the domain is a rectifiable set. On a surface, a derivative makes sense only in the directions of the tangent plane, and the same is enough here.

## The tangential derivative

Let $E \subset \mathbb{R}^n$ be $m$-rectifiable with finite measure on compact sets, and let $f \colon \mathbb{R}^n \to \mathbb{R}^k$ be Lipschitz. A Lipschitz map that is given only on $E$ extends to $\mathbb{R}^n$ by @thm:lipf-kirszbraun.

::: lemma lem:rcfb-tangential (Tangential derivative)
At $\mathcal{H}^m$-almost every $x \in E$ the restriction of $f$ to the affine plane $x + T_xE$ is differentiable at $x$. If $g = g_i$ is a graph map of @lem:rcfb-pieces, then its derivative satisfies
$$ D(f \circ g)(u) = d^E f(g(u)) \circ Dg(u) \qquad \text{for almost every } u \in g^{-1}(E) . $$ {#eq:rcfb-chain}
Two Lipschitz maps that are equal on $E$ have the same derivative at almost every $x \in E$.
:::

Here $d^E f(x) \colon T_xE \to \mathbb{R}^k$ denotes this derivative, the *tangential derivative* of $f$ at $x$. Its Jacobian $J^E f(x) = J_{d^E f(x)}$ is the one of @def:arco-jacobian, computed with an orthonormal basis of $T_xE$.

::: proof
Let $G$ be the graph and $g$ its graph map. The map $f \circ g$ is Lipschitz, so it is differentiable at almost every $u$ by @thm:lipf-rademacher. The map $g$ sends null sets to null sets. Its inverse has the Lipschitz constant $1$, so it sends null sets to null sets too. So at almost every $x = g(u) \in E \cap G$ this derivative exists and $T_xE = T_xG$. For $w \in \mathbb{R}^m$ let $v = Dg(u)w \in T_xG$. Since $g(u + w) = x + v + o(|w|)$ and $f$ is Lipschitz,
$$ f(x + v) = f(g(u + w)) + o(|w|) = f(x) + D(f \circ g)(u) w + o(|w|) . $$
The norms of $v$ and $w$ are comparable. So $f$ is differentiable at $x$ along $x + T_xG$, with @eq:rcfb-chain. For the last claim let $h$ be the difference of the two maps. Then $h \circ g = 0$ on $g^{-1}(E)$, and $D(h \circ g) = 0$ at almost every point of this set (@exr:lipf-level).
:::

The full derivative of $f$ may exist at no point of $E$: take the function $|x_2|$ on the axis $x_2 = 0$. The tangential derivative does not see the corner of this function.

::: theorem thm:rcfb-area (Area formula on rectifiable sets)
Let $E \subset \mathbb{R}^n$ be $m$-rectifiable with finite measure on compact sets, let $f \colon \mathbb{R}^n \to \mathbb{R}^N$ be Lipschitz with $N \ge m$, and let $h \ge 0$ be a measurable function on $E$. Then
$$ \int_E h \, J^E f \, d\mathcal{H}^m = \int_{\mathbb{R}^N} \sum_{x \in E, \, f(x) = y} h(x) \, d\mathcal{H}^m(y) . $$ {#eq:rcfb-area}
For $h = 1$ the integrand on the right is the number of points of $E$ that $f$ maps to $y$.
:::

::: proof
Take the pieces $K_i$ of @lem:rcfb-pieces with $\varepsilon = 1$, and let $A_i = g_i^{-1}(K_i)$. A null set $Z \subset E$ adds nothing on the left. On the right it adds nothing either, because $f(Z)$ is a null set. So it is enough to prove the formula for each $K_i$ and to add. We write $g$, $A$, $K$ for $g_i$, $A_i$, $K_i$. By @thm:lipf-kirszbraun we extend $g$ to a Lipschitz map on $\mathbb{R}^m$, which changes nothing near $A$.

The linear maps in @eq:rcfb-chain have the Jacobians $J(f \circ g)(u) = J^E f(g(u)) \, Jg(u)$, because $Dg(u)$ is an isomorphism onto $T_xE$. The map $g$ is injective. So @cor:arco-change, first for $g$ and then for $f \circ g$, gives
$$ \int_K h \, J^E f \, d\mathcal{H}^m = \int_A h(g(u)) \, J(f \circ g)(u) \, du = \int_{\mathbb{R}^N} \sum_{u \in A, \, f(g(u)) = y} h(g(u)) \, d\mathcal{H}^m(y) . $$
The last sum runs over the points $x = g(u) \in K$ with $f(x) = y$.
:::

::: example ex:rcfb-shadow (The shadow of a rectifiable set)
Let $E \subset \mathbb{R}^2$ be $1$-rectifiable with $0 < \mathcal{H}^1(E) < \infty$, and let $p_\theta(x) = x \cdot (\cos \theta, \sin \theta)$. If $T_xE$ has the angle $\alpha(x)$, then $J^E p_\theta(x) = |\cos(\theta - \alpha(x))|$. If the projection $p_\theta(E)$ is a null set, then the right side of @eq:rcfb-area is $0$. So $T_xE$ is orthogonal to the direction $\theta$ at almost every $x \in E$. This cannot hold for two different directions. Hence $p_\theta(E)$ has positive length for all $\theta \in [0, \pi)$ with at most one exception.
:::

## Slices

::: theorem thm:rcfb-coarea (Coarea formula on rectifiable sets)
Let $E \subset \mathbb{R}^n$ be $m$-rectifiable with finite measure on compact sets, let $1 \le k \le m$, and let $f \colon \mathbb{R}^n \to \mathbb{R}^k$ be Lipschitz. Then for every measurable $h \ge 0$ on $E$
$$ \int_E h \, J^E f \, d\mathcal{H}^m = \int_{\mathbb{R}^k} \Big( \int_{E \cap f^{-1}(y)} h \, d\mathcal{H}^{m-k} \Big) dy . $$ {#eq:rcfb-coarea}
Let $k < m$. Then for almost every $y \in \mathbb{R}^k$ the slice $E_y = E \cap f^{-1}(y)$ is $(m - k)$-rectifiable with finite measure on compact sets, and $T_xE_y = \ker d^E f(x)$ at $\mathcal{H}^{m-k}$-almost every $x \in E_y$.
:::

::: proof
*Null sets.* If $\mathcal{H}^m(Z) = 0$, then $\mathcal{H}^{m-k}(Z \cap f^{-1}(y)) = 0$ for almost every $y$, by Eilenberg's inequality (@thm:arco-eilenberg).

*The formula for $h = 1$.* Fix $\varepsilon > 0$ and take the pieces of @lem:rcfb-pieces. Let $A_i = g_i^{-1}(K_i)$. As before we extend $g_i$ to a Lipschitz map on $\mathbb{R}^m$ without a change near $A_i$. Let $\Phi_i = f \circ g_i$ and
$$ a_\varepsilon(y) = \sum_i \mathcal{H}^{m-k} \big( A_i \cap \Phi_i^{-1}(y) \big) , \qquad b(y) = \mathcal{H}^{m-k} \big( E \cap f^{-1}(y) \big) . $$
The coarea formula (@thm:arco-coarea) says that $a_\varepsilon$ is measurable with $\int a_\varepsilon \, dy = \sum_i \int_{A_i} J\Phi_i \, du$. Let $q = \sqrt{1 + \varepsilon^2}$. We compare up to powers of $q$.

- By @eq:rcfb-graph-map and @prop:haus-lipschitz, $a_\varepsilon \le b \le q^{m-k} a_\varepsilon$ at almost every $y$.
- Let $L = d^E f(x)$ and $S = Dg_i(u)$ with $x = g_i(u)$. Then $J_{LS}^2 = \det(L S S^{\mathsf T} L^{\mathsf T})$. The eigenvalues of $S S^{\mathsf T}$ on $T_xE$ lie between $1$ and $q^2$. So $J_L \le J_{LS} \le q^k J_L$.
- In the same way $1 \le Jg_i \le q^m$, and so $\mathcal{H}^m \llcorner K_i$ and the image of Lebesgue measure on $A_i$ under $g_i$ differ by at most the factor $q^m$.

Together, $\int a_\varepsilon \, dy$ lies between $q^{-m} \int_E J^E f \, d\mathcal{H}^m$ and $q^k \int_E J^E f \, d\mathcal{H}^m$. For $\varepsilon = \frac1j \to 0$ the first line shows that $b$ is the limit of measurable functions almost everywhere, so $b$ is measurable. It also gives $\int b \, dy = \int_E J^E f \, d\mathcal{H}^m$.

*General $h$.* Apply this to measurable subsets of $E$, which have the same tangent planes by @cor:rcfb-locality. This is the case of an indicator function. Sums and increasing limits give all $h \ge 0$.

*Slices.* Let $k < m$. The formula for $E \cap B(0, R)$, $R = 1, 2, \dots$, has a finite left side. So for almost every $y$ the slice has finite measure on compact sets.

The set $E \setminus \bigcup_i K_i$ is a null set, and so are almost all its slices. So we fix $i$ and write $g$, $A$, $K$ and $U$ for $g_i$, $A_i$, $K_i$ and $U_i$. Let $\Phi \colon \mathbb{R}^m \to \mathbb{R}^k$ be a Lipschitz map with $\Phi = f \circ g$ on $U$ (@thm:lipf-kirszbraun). By @thm:lipf-lusin there are maps $\Phi_j$ of class $C^1$ such that almost every point of $\mathbb{R}^m$ lies in one of the sets $\{\Phi = \Phi_j, \, D\Phi = D\Phi_j\}$. We leave out three subsets of $A$:

- the null set of the other points;
- the null set where @eq:rcfb-chain does not hold;
- the set $Z = A \cap \{J\Phi = 0\}$.

Almost all slices of the null sets are null sets, by @thm:arco-eilenberg. The same is true for $Z$, because $\int \mathcal{H}^{m-k}(Z \cap \Phi^{-1}(y)) \, dy = \int_Z J\Phi \, du = 0$. All other points of $A \cap \Phi^{-1}(y)$ lie in one of the sets
$$ N_j = \{ u \in U : \Phi_j(u) = y, \ J\Phi_j(u) \ne 0 \} . $$
By the implicit function theorem (@thm:bder-implicit-function) $N_j$ is a submanifold of class $C^1$ and of dimension $m - k$, with the tangent space $\ker D\Phi_j(u)$. The map $g$ is of class $C^1$, $Dg(u)$ is injective, and $g^{-1}$ is Lipschitz. So $g(N_j)$ is a submanifold of class $C^1$ too, and its tangent space at $x = g(u)$ is $Dg(u) \ker D\Phi_j(u)$. The map $g$ sends null sets of dimension $m - k$ to null sets. So for almost every $y$ the sets $g(N_j)$ cover almost all of $K \cap f^{-1}(y)$. By @thm:rcfb-c1 the slice is rectifiable.

*Tangent planes of the slices.* Let $u$ be one of the points that we did not leave out, with $D\Phi(u) = D\Phi_j(u)$. By @eq:rcfb-chain $D\Phi(u) = d^E f(x) \circ Dg(u)$, and $Dg(u)$ is an isomorphism onto $T_xE$. So $Dg(u) \ker D\Phi(u) = \ker d^E f(x)$. This is the tangent space of $g(N_j)$ at $x$. By part 2 of @thm:rcfb-tangent it is the approximate tangent plane of the slice at almost every such point.
:::

For $k = m$ the slices are finite in each compact set for almost every $y$, and the theorem agrees with the area formula. @fig:rcfb-coarea shows a surface that is cut by the levels of a function.

::: example ex:rcfb-sphere-height (The sphere and its height)
Let $E \subset \mathbb{R}^3$ be the unit sphere and $f(x) = x_3$. The tangential derivative is the projection of $e_3$ to the tangent plane, so $J^E f(x) = \sqrt{1 - x_3^2}$. The slice at the height $t$ is a circle with the length $2\pi \sqrt{1 - t^2}$. The theorem gives
$$ \int_E \sqrt{1 - x_3^2} \, d\mathcal{H}^2 = \int_{-1}^1 2\pi \sqrt{1 - t^2} \, dt = \pi^2 . $$
With $h = (1 - x_3^2)^{-1/2}$ the left side becomes the area of the sphere, and the right side is $\int_{-1}^1 2\pi \, dt = 4\pi$. This is the theorem of Archimedes on the areas of zones.
:::

::: figure fig:rcfb-coarea {fig=n20-rcfb-coarea width=0.9}
(a) A surface with the levels of its height. (b) The length of the level at the height $t$ for the unit sphere. The area under this curve is the integral of $J^E f$ over the sphere, which is $\pi^2$.
:::

## Sets in an open set

Later chapters work in an open set $\Omega \subset \mathbb{R}^n$. Let $E \subset \Omega$ be $m$-rectifiable with finite measure on each compact subset of $\Omega$, and let $f$ be a map on $\Omega$ that is Lipschitz on each compact subset of $\Omega$. Then @thm:rcfb-tangent, @lem:rcfb-tangential, @thm:rcfb-area and @thm:rcfb-coarea hold for $E$ and $f$, with finite measure of the slices on compact subsets of $\Omega$.

Indeed $\Omega$ is the union of countably many open balls $B_1, B_2, \dots$ with closures in $\Omega$. The set $E \cap B_j$ has finite measure, and by @thm:lipf-kirszbraun there is a Lipschitz map $f_j$ on $\mathbb{R}^n$ with $f_j = f$ on $B_j$. For $x \in B_j$ the tangent plane of $E$ at $x$ and the tangential derivative depend only on $E \cap B_j$ and $f_j$. So the first two results hold in each ball. For the formulas use the disjoint parts $E \cap B_j \setminus (B_1 \cup \dots \cup B_{j-1})$, which have the same tangent planes by @cor:rcfb-locality, and add. The slice in $B_j$ is a slice of $E \cap B_j$ by $f_j$. A compact subset of $\Omega$ lies in finitely many balls.

In the same way @thm:rcfb-measure in the next section holds for a Radon measure $\mu$ on $\Omega$: apply it to the measures $\mu \llcorner B_j$, and let $E$ be the union of the sets that it gives, each cut with $B_j$. On the overlaps the functions agree almost everywhere, since both are equal to $\Theta^m(\mu, x)$.

::: check chk:rcfb-area
1. Let $E$ be a segment in the plane with the angle $\alpha$ and $f(x, y) = x$. What is $J^E f$?
2. In @ex:rcfb-sphere-height, at which points is $J^E f = 0$?
3. Why does the proof of the coarea formula need $\varepsilon \to 0$, and the proof of the area formula not?
:::
