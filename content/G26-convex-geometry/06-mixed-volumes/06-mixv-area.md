---
title: Mixed area measures
---

In @prop:mixv-facet-formula the last polytope $Q$ enters only through the numbers $h_Q(u)$ at finitely many unit vectors $u$. So $nV(P_1, \dots, P_{n-1}, Q)$ is the integral of $h_Q$ for a measure with finitely many point masses. This section shows that every list of $n - 1$ convex bodies has such a measure, and that the measure depends continuously on the bodies.

## A measure for each list of bodies

::: example ex:mixv-triangle-measure (The measure of a triangle)
Let $n = 2$ and $T = \operatorname{conv}\{0, (2, 0), (0, 1)\}$. The edges of $T$ have the outer unit normals $(0, -1)$, $(-1, 0)$ and $(1, 2)/\sqrt{5}$, and the lengths $2$, $1$ and $\sqrt{5}$. In the plane $v(F)$ is the length of $F$, so @eq:mixv-facet-formula says that $2V(T, Q) = \int h_Q \, d\mu$ for every polygon $Q$, with
$$ \mu = 2 \delta_{(0, -1)} + \delta_{(-1, 0)} + \sqrt{5} \, \delta_{(1, 2)/\sqrt{5}} . $$
For $Q = T$ the values of $h_T$ are $0$, $0$ and $2/\sqrt{5}$, and the integral is $2 = 2\operatorname{vol}(T)$. For the segment $Q = [0, (1, 0)]$ the values are $0$, $0$ and $1/\sqrt{5}$, and the integral is $1$. The alternating sum gives the same number: $T + Q$ has the area $1 + 1$, so $2V(T, Q) = 2 - 1 - 0 = 1$. Finally $\int u \, d\mu(u) = (0, -2) + (-1, 0) + (1, 2) = 0$, as @prop:mixv-closed says.
:::

::: theorem thm:mixv-area-measure (Mixed area measures) {lean="none: Mathlib has no mixed volumes"}
Let $K_1, \dots, K_{n-1}$ be convex bodies in $\mathbb{R}^n$, $n \ge 2$.

1. There is exactly one finite Borel measure $S(K_1, \dots, K_{n-1}, \cdot)$ on $S^{n-1}$ such that every convex body $L$ satisfies
   $$ n V(K_1, \dots, K_{n-1}, L) = \int_{S^{n-1}} h_L(u) \, dS(K_1, \dots, K_{n-1}, u) . $$ {#eq:mixv-area-measure}
2. For polytopes $P_1, \dots, P_{n-1}$,
   $$ S(P_1, \dots, P_{n-1}, \cdot) = \sum_{u \in U(P_1 + \dots + P_{n-1})} v(F(P_1, u), \dots, F(P_{n-1}, u)) \, \delta_u . $$ {#eq:mixv-polytope-measure}
3. The total mass is $nV(K_1, \dots, K_{n-1}, B)$, and $\int u \, dS(K_1, \dots, K_{n-1}, u) = 0$.
4. The measure does not change under a permutation of $K_1, \dots, K_{n-1}$. It is linear in each body: $S(\alpha K_1 + \beta K_1', K_2, \dots) = \alpha S(K_1, K_2, \dots) + \beta S(K_1', K_2, \dots)$ for $\alpha, \beta \ge 0$.
5. If $K_i^{(k)} \to K_i$ for each $i$, then $S(K_1^{(k)}, \dots, K_{n-1}^{(k)}, \cdot)$ converges weakly to $S(K_1, \dots, K_{n-1}, \cdot)$.
:::

::: definition def:mixv-area-measure (Mixed area measure) {lean="none: Mathlib has no mixed volumes"}
The measure $S(K_1, \dots, K_{n-1}, \cdot)$ of @thm:mixv-area-measure is the **mixed area measure** of $K_1, \dots, K_{n-1}$. For one body we write $S_K = S(K, \dots, K, \cdot)$.
:::

For $n = 2$ there is one body, and $S(K, \cdot) = S_K$. Chapter 11 studies $S_K$ and the problem of finding $K$ from it.

The plan of the proof has four steps.

1. Define a functional $T$ on the differences of support functions by mixed volumes.
2. Show that $T$ is linear, positive and bounded by $T(1)$.
3. The differences are dense in $C(S^{n-1})$, so $T$ extends to a positive functional on $C(S^{n-1})$.
4. Riesz's theorem gives the measure, and density gives the other parts.

::: proof
Write $\bar K = (K_1, \dots, K_{n-1})$ and $V(\bar K, L) = V(K_1, \dots, K_{n-1}, L)$.

*Step 1.* Let $D$ be the set of the functions $h_L - h_M$ on $S^{n-1}$, for convex bodies $L$ and $M$. By @prop:cbod-support-rules, $h_L + h_{L'} = h_{L + L'}$ and $\lambda h_L = h_{\lambda L}$ for $\lambda \ge 0$. Also $-(h_L - h_M) = h_M - h_L$, so $D$ is a vector space. It contains $1 = h_B$. If $h_L - h_M = h_{L'} - h_{M'}$, then $h_{L + M'} = h_{L' + M}$, so $L + M' = L' + M$ by the uniqueness in @thm:cbod-support. Then parts 1 and 2 of @thm:mixv-rules give $V(\bar K, L) + V(\bar K, M') = V(\bar K, L') + V(\bar K, M)$. Thus
$$ T(h_L - h_M) = n V(\bar K, L) - n V(\bar K, M) $$
is well defined on $D$, and the same rules show that $T$ is linear.

*Step 2.* Let $h_L - h_M \ge 0$ on $S^{n-1}$. Both functions are positively homogeneous, so $h_M \le h_L$ on $\mathbb{R}^n$, and $M \subseteq L$ by part 4 of @prop:cbod-support-rules. Part 6 of @thm:mixv-rules gives $T(h_L - h_M) \ge 0$. Let $f \in D$ and $c = \lVert f \rVert_\infty$. The functions $c \pm f$ lie in $D$ and are not negative, so $|T f| \le c \, T(1)$, with $T(1) = nV(\bar K, B)$.

*Step 3.* The restrictions of the polynomials in $x_1, \dots, x_n$ to $S^{n-1}$ form a subalgebra of $C(S^{n-1})$. It contains $1$ and the coordinates, so it separates points and vanishes at no point. By @thm:sw-stone-weierstrass it is dense. For a polynomial $p$, the function $x \mapsto |x| p(x/|x|)$ is smooth off $0$, so @prop:cbod-differences puts $p$ on $S^{n-1}$ in $D$. Thus $D$ is dense in $C(S^{n-1})$.

Let $f \in C(S^{n-1})$, and let $f_k \in D$ with $\lVert f - f_k \rVert_\infty \to 0$. By Step 2, $|T f_k - T f_l| \le T(1) \lVert f_k - f_l \rVert_\infty$, so $T f_k$ is a Cauchy sequence. Its limit $\bar T f$ does not depend on the sequence, $\bar T$ is linear, and $|\bar T f| \le T(1) \lVert f \rVert_\infty$. If $f \ge 0$, then $f_k + \lVert f - f_k \rVert_\infty$ lies in $D$ and is not negative. So $T f_k + T(1) \lVert f - f_k \rVert_\infty \ge 0$, and in the limit $\bar T f \ge 0$.

*Step 4.* The sphere is a compact metric space, so $C_c(S^{n-1}) = C(S^{n-1})$. By @thm:rmk-riesz there is a Radon measure $S$ with $\bar T f = \int f \, dS$ for all $f \in C(S^{n-1})$. For $f = h_L$ this is @eq:mixv-area-measure. Its mass is $\bar T(1) = nV(\bar K, B)$.

Uniqueness: let $\mu$ be a finite Borel measure with @eq:mixv-area-measure. Each open set of $S^{n-1}$ is a countable union of compact sets, so $\mu$ is a Radon measure by @thm:rmk-regular. The integrals of $\mu$ and $S$ agree on $D$. Since $|\int f \, d\mu - \int g \, d\mu| \le \mu(S^{n-1}) \lVert f - g \rVert_\infty$, they agree on $C(S^{n-1})$, and the uniqueness in @thm:rmk-riesz gives $\mu = S$.

Part 2: let $\mu$ be the sum in @eq:mixv-polytope-measure. By @prop:mixv-facet-formula, $\int h_Q \, d\mu = nV(P_1, \dots, P_{n-1}, Q)$ for every polytope $Q$. For a body $L$, @thm:cbod-polytopes gives polytopes $Q_k \to L$. Then $h_{Q_k} \to h_L$ uniformly on $S^{n-1}$ by @prop:cbod-metric, and the mixed volumes converge by part 5 of @thm:mixv-rules. So $\mu$ has the property of part 1, and $\mu = S(P_1, \dots, P_{n-1}, \cdot)$.

Part 3: the mass is found in Step 4. For $x \in \mathbb{R}^n$ the body $\{x\}$ has $h_{\{x\}}(u) = \langle x, u \rangle$. By parts 3 and 2 of @thm:mixv-rules, $V(\bar K, \{x\}) = V(\bar K, 0 \cdot \{0\}) = 0$. So $\langle x, \int u \, dS(\bar K, u) \rangle = 0$ for every $x$.

Part 4: by parts 1 and 2 of @thm:mixv-rules, the measures on the right sides satisfy @eq:mixv-area-measure for the bodies on the left sides. The uniqueness in part 1 gives the equalities.

Part 5: write $S_k$ and $S$ for the measures. For $f \in D$, $\int f \, dS_k \to \int f \, dS$ by part 5 of @thm:mixv-rules. The masses $S_k(S^{n-1}) = nV(K_1^{(k)}, \dots, K_{n-1}^{(k)}, B)$ converge, so they are at most some $M$. Let $f \in C(S^{n-1})$, $\varepsilon > 0$, and $g \in D$ with $\lVert f - g \rVert_\infty < \varepsilon$. Then
$$ \Big| \int f \, dS_k - \int f \, dS \Big| \le \big( M + S(S^{n-1}) \big) \varepsilon + \Big| \int g \, dS_k - \int g \, dS \Big| , $$
and the last term goes to $0$. Each continuous function on $S^{n-1}$ is bounded, so this is weak convergence as in @def:rmk-weak-convergence.
:::

Part 3 contains @prop:mixv-closed again: for a polytope $P$ with interior points, @eq:mixv-polytope-measure gives $S_P = \sum_{u \in U(P)} |F(P, u)|_{n-1} \, \delta_u$.

## The measure of the ball

The ball needs one more fact: a measure on the sphere that does not change under rotations is a multiple of $\sigma$. Here $O(n)$ is the group of the linear maps $g$ of $\mathbb{R}^n$ with $|gx| = |x|$ for all $x$. As a set of matrices it is closed and bounded, so it is a compact group. For $g \in O(n)$ and $E \subseteq O(n)$ we write $gE$ and $Eg$ for the sets of the products $gk$ and $kg$ with $k \in E$. Multiplication by $g$ is a homeomorphism of $O(n)$, so $gE$ and $Eg$ are Borel sets when $E$ is one. N6 states the existence of Haar measure without a proof, so we build the measure on $O(n)$ that we need.

::: lemma lem:mixv-rotation-measure (The invariant measure on the rotations) {lean="none: Mathlib has haarMeasure, but not this construction"}
Let $n \ge 1$ and $G = O(n)$. There is exactly one Borel probability measure $\nu$ on $G$ with $\nu(gE) = \nu(E)$ for every $g \in G$ and every Borel set $E \subseteq G$. It also satisfies $\nu(Eg) = \nu(E)$.
:::

::: proof
*Existence.* Identify the real $n \times n$ matrices with $\mathbb{R}^{n^2}$, with the Euclidean norm $|X|_F$, the square root of the sum of the squares of the entries. Let $D$ be the closed unit ball of this norm, and put $\gamma(A) = \operatorname{vol}(A \cap D) / \operatorname{vol}(D)$ for each Borel set $A \subseteq \mathbb{R}^{n^2}$. Then $\gamma$ is a Borel probability measure.

Let $g \in G$. The map $X \mapsto gX$ acts on each column, so it is a linear map of $\mathbb{R}^{n^2}$ with the determinant $(\det g)^n = \pm 1$. It keeps $|X|_F$, since $|gx| = |x|$ for each column $x$, so it maps $D$ onto $D$. By @thm:cvar-linear, $\gamma(gA) = \operatorname{vol}(g(A \cap D)) / \operatorname{vol}(D) = \gamma(A)$ for each Borel set $A$.

Let $Z$ be the set of the $X$ with $\det X = 0$. For $k = 1, \dots, n$ let $Z_k$ be the set of the $X$ whose first $k - 1$ columns are independent and whose first $k$ columns are dependent. For $k = 1$ the first condition is empty. Each $Z_k$ is a Borel set, since the first $m$ columns are independent if and only if their Gram determinant is not $0$, and this determinant is a continuous function of $X$. If the columns of $X$ are dependent, let $k$ be the smallest number for which the first $k$ columns are dependent. Then $X \in Z_k$. So $Z$ is the union of $Z_1, \dots, Z_n$.

Fix $k$ and all columns except column $k$. If the first $k - 1$ columns are dependent, then no column $k$ gives a point of $Z_k$. Otherwise column $k$ must lie in the span of the first $k - 1$ columns, a linear subspace of dimension $k - 1 < n$. This subspace lies in a hyperplane, and a rotation carries the hyperplane onto $\{x_n = 0\}$, so it is a null set of $\mathbb{R}^n$ by @thm:cvar-linear. Now @thm:fub-tonelli, with column $k$ as one factor and the other columns as the second factor, gives $\operatorname{vol}(Z_k) = 0$. Thus $\operatorname{vol}(Z) = 0$ and $\gamma(Z) = 0$.

For $X \notin Z$ the columns are a basis. The Gram-Schmidt process gives $X = Q(X) R(X)$ with $Q(X) \in G$ and $R(X)$ upper triangular with a positive diagonal. This factorization is unique. Indeed, if $QR = Q'R'$, then $Q'^{-1} Q = R' R^{-1}$ is orthogonal and upper triangular with a positive diagonal. Its columns are orthonormal, and induction on $j$ shows that column $j$ is $e_j$. So $Q = Q'$ and $R = R'$. The formulas of the process show that $Q$ is continuous on the open set $\mathbb{R}^{n^2} \setminus Z$. Put $Q(X) = I$ for $X \in Z$. Then $Q$ is a Borel map.

For $X \notin Z$ we have $gX \notin Z$ and $gX = (g Q(X)) R(X)$, so $Q(gX) = g Q(X)$ by the uniqueness. Put $\nu(E) = \gamma(Q^{-1}(E))$ for each Borel set $E \subseteq G$. This is a Borel probability measure on $G$. For $X \notin Z$ we have $Q(X) \in gE$ if and only if $Q(g^{-1} X) = g^{-1} Q(X) \in E$, that is, $X \in g Q^{-1}(E)$. So $Q^{-1}(gE)$ and $g Q^{-1}(E)$ differ only inside $Z$, and $\nu(gE) = \gamma(g Q^{-1}(E)) = \gamma(Q^{-1}(E)) = \nu(E)$.

*A comparison.* Let $\mu$ and $\lambda$ be Borel probability measures on $G$ with $\mu(gE) = \mu(E)$ and $\lambda(Eg) = \lambda(E)$ for all $g$ and $E$. We show that $\mu = \lambda$. Fix $f \in C(G)$. The map $(g, h) \mapsto f(gh)$ is continuous and bounded on $G \times G$. Since $G$ is a compact metric space, the Borel sets of $G \times G$ are generated by the products of Borel sets, and @thm:fub-fubini applies. The image of $\mu$ under $h \mapsto gh$ is $\mu$, so $\int f(gh) \, d\mu(h) = \int f \, d\mu$ for each $g$. In the same way $\int f(gh) \, d\lambda(g) = \int f \, d\lambda$ for each $h$. So
$$ \int f \, d\mu = \int_G \int_G f(gh) \, d\mu(h) \, d\lambda(g) = \int_G \int_G f(gh) \, d\lambda(g) \, d\mu(h) = \int f \, d\lambda . $$
Both measures are Radon measures by @thm:rmk-regular, so $\mu = \lambda$ by the uniqueness in @thm:rmk-riesz.

*Right invariance.* For a Borel set $E$ let $E^{-1}$ be the set of the inverses of its elements, and put $\tilde\nu(E) = \nu(E^{-1})$. Inversion is a homeomorphism of $G$, so $\tilde\nu$ is a Borel probability measure. It satisfies $\tilde\nu(Eg) = \nu(g^{-1} E^{-1}) = \nu(E^{-1}) = \tilde\nu(E)$. The comparison with $\mu = \nu$ and $\lambda = \tilde\nu$ gives $\nu = \tilde\nu$. So $\nu(Eg) = \tilde\nu(Eg) = \tilde\nu(E) = \nu(E)$.

*Uniqueness.* Let $\mu$ be a Borel probability measure on $G$ with $\mu(gE) = \mu(E)$ for all $g$ and $E$. The comparison with $\lambda = \nu$ gives $\mu = \nu$.
:::

::: lemma lem:mixv-invariant-measure (Invariant measures on the sphere) {lean="none: Mathlib does not have this statement"}
Let $n \ge 2$, and let $\mu$ be a finite Borel measure on $S^{n-1}$ with $\mu(gA) = \mu(A)$ for every $g \in O(n)$ and every Borel set $A$. Then $\mu = \dfrac{\mu(S^{n-1})}{n \kappa_n} \, \sigma$.
:::

::: proof
Let $\nu$ be the measure of @lem:mixv-rotation-measure on $G = O(n)$. Fix $f \in C(S^{n-1})$. For each $g \in G$ the invariance of $\mu$ gives $\int f(g^{-1} u) \, d\mu(u) = \int f \, d\mu$.

The map $(g, u) \mapsto f(g^{-1} u)$ is continuous and bounded on $G \times S^{n-1}$. Both factors are compact metric spaces, so the Borel sets of the product are generated by the products of Borel sets, and @thm:fub-fubini applies:
$$ \int f \, d\mu = \int_{S^{n-1}} F \, d\mu , \qquad F(u) = \int_G f(g^{-1} u) \, d\nu(g) . $$
The function $F$ is constant. Indeed, for $k \in G$ we have $F(ku) = \int f((k^{-1} g)^{-1} u) \, d\nu(g) = F(u)$, since $\nu$ does not change under $g \mapsto k^{-1} g$. Each unit vector is $k e_1$ for some $k \in G$: complete it to an orthonormal basis. So $\int f \, d\mu = F(e_1) \mu(S^{n-1})$.

By @thm:cvar-polar the measure $\sigma$ satisfies the same hypothesis, and $\sigma(S^{n-1}) = n\kappa_n$ by @prop:cvar-sphere-area. That proposition writes $\omega_n$ for the volume $\kappa_n$ of $B$, while Chapter 2 writes $\omega_n$ for $n\kappa_n$. So $\int f \, d\mu = \frac{\mu(S^{n-1})}{n \kappa_n} \int f \, d\sigma$ for every $f \in C(S^{n-1})$. Both measures are Radon measures by @thm:rmk-regular, and the uniqueness in @thm:rmk-riesz gives the claim.
:::

::: proposition prop:mixv-ball-measure (The measure of the ball) {lean="none: Mathlib has no mixed volumes"}
$S_B = \sigma$. So, for every convex body $L$,
$$ n V(B, \dots, B, L) = \int_{S^{n-1}} h_L \, d\sigma = \frac{n \kappa_n}{2} \, w(L) . $$ {#eq:mixv-ball-measure}
:::

::: proof
Let $g \in O(n)$ and let $L$ be a convex body. Since $\langle gx, u \rangle = \langle x, g^{-1} u \rangle$, we have $h_{gL}(u) = h_L(g^{-1} u)$. Part 4 of @thm:mixv-rules and $gB = B$ give $nV(B, \dots, B, gL) = nV(B, \dots, B, L)$. Let $\mu(A) = S_B(gA)$. Then
$$ \int h_L \, d\mu = \int h_L(g^{-1} u) \, dS_B(u) = \int h_{gL} \, dS_B = nV(B, \dots, B, L) , $$
so $\mu = S_B$ by the uniqueness in @thm:mixv-area-measure. By @lem:mixv-invariant-measure, $S_B$ is a multiple of $\sigma$. Its mass is $nV(B, \dots, B) = n \operatorname{vol}(B) = n \kappa_n$ by part 3 of @prop:mixv-alternating, and this is also the mass of $\sigma$. So $S_B = \sigma$. The last equality in @eq:mixv-ball-measure is @eq:cbod-mean-width with $\omega_n = n\kappa_n$.
:::

For $n = 2$ and the triangle $T$ of @ex:mixv-triangle-measure, @eq:mixv-ball-measure says that $\pi w(T) = 2V(B, T) = 2V(T, B) = \int h_B \, d\mu = 2 + 1 + \sqrt{5}$. So the mean width of $T$ is its perimeter divided by $\pi$, as in @sec:cbod-width.

::: check chk:mixv-area

1. Find $S_Q$ for the square $Q = [0, 1]^2$, and check part 3 of @thm:mixv-area-measure.
2. Use the measure $\mu$ of @ex:mixv-triangle-measure to find $2V(T, [0, (0, 1)])$. Check the number by an alternating sum.
3. Let $n = 2$ and $K = [0, (1, 0)]$. Find $S_K$, and explain why $2V(K, L)$ is the width of $L$ in the direction $(0, 1)$.
:::
