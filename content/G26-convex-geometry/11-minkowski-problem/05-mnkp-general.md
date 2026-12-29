---
title: The general existence theorem
---

## Approximation by finite measures

The measures of polytopes are finite sums of point masses, and every finite measure on the sphere is a weak limit of such sums. The next lemma makes the sums keep the two conditions of the Minkowski problem.

::: lemma lem:mnkp-discrete (Finite measures with the same conditions) {lean="none: Mathlib does not have this statement"}
Let $n \ge 2$ and let $\mu$ be a finite Borel measure on $S^{n-1}$ with $\int u \, d\mu(u) = 0$ that is not concentrated on a great subsphere. Then there are measures $\mu_k = \sum_j b_{kj} \delta_{w_{kj}}$ with finitely many terms, $b_{kj} > 0$ and distinct unit vectors $w_{kj}$, such that:

1. $\int u \, d\mu_k(u) = 0$ and $\mu_k(S^{n-1}) \le \mu(S^{n-1})$;
2. $\mu_k \to \mu$ weakly;
3. $c = \min_{|v| = 1} \int \langle u, v \rangle_+ \, d\mu(u) > 0$, and for large $k$, $\int \langle u, v \rangle_+ \, d\mu_k(u) \ge c/2$ for every unit vector $v$. In particular the vectors $w_{kj}$ span $\mathbb{R}^n$.
:::

::: proof
Fix $k$. Cover the compact sphere by finitely many open balls $D_1, \dots, D_N$ of radius $1/(3k)$, and put $A_j = D_j \setminus (D_1 \cup \dots \cup D_{j-1})$. These are disjoint Borel sets of diameter less than $1/k$ that cover the sphere. Keep the $j$ with $\mu(A_j) > 0$, choose $a_j \in A_j$, and put $c_j = \int_{A_j} u \, d\mu(u)$.

For $u \in A_j$ we have $|u - a_j| < 1/k$, so $\langle u, a_j \rangle = 1 - \frac12 |u - a_j|^2 > 1 - 1/(2k^2)$. So $\langle c_j, a_j \rangle \ge (1 - 1/(2k^2)) \mu(A_j)$, while $|c_j| \le \mu(A_j)$. In particular $c_j \ne 0$. Put $b_j = |c_j|$ and $w_j = c_j / |c_j|$. Then
$$ \Big(1 - \frac{1}{2k^2}\Big) \mu(A_j) \le b_j \le \mu(A_j), \qquad \langle w_j, a_j \rangle \ge 1 - \frac{1}{2k^2} , $$
so $|w_j - a_j|^2 = 2 - 2\langle w_j, a_j \rangle \le 1/k^2$, and $|u - w_j| < 2/k$ for $u \in A_j$. If two of the $w_j$ coincide, add their masses. Let $\mu_k = \sum_j b_j \delta_{w_j}$. Then $\int u \, d\mu_k = \sum_j c_j = \int u \, d\mu = 0$, and $\mu_k(S^{n-1}) \le \mu(S^{n-1})$.

Let $f$ be continuous on the sphere, with $\|f\| = \max |f|$ and $\omega_f(t) = \sup \{ |f(u) - f(u')| : |u - u'| \le t \}$. Then
$$ \begin{aligned} \Big| \int f \, d\mu - \int f \, d\mu_k \Big| &\le \sum_j \int_{A_j} |f(u) - f(w_j)| \, d\mu(u) + \sum_j |f(w_j)| \, (\mu(A_j) - b_j) \\ &\le \omega_f(2/k) \, \mu(S^{n-1}) + \frac{\|f\| \, \mu(S^{n-1})}{2k^2} . \end{aligned} $$
The function $f$ is uniformly continuous, so $\omega_f(2/k) \to 0$, and $\mu_k \to \mu$ weakly. The function $f_v(u) = \langle u, v \rangle_+$ with $|v| = 1$ has $\|f_v\| \le 1$ and $\omega_{f_v}(t) \le t$, so the error for $f_v$ is at most $3\mu(S^{n-1})/k$, for all $v$ at once.

The function $v \mapsto \int f_v \, d\mu$ is continuous on the sphere, so it attains its minimum $c$. If $c = 0$, then $\langle u, v \rangle \le 0$ for $\mu$-almost every $u$, for some $v$, and the centroid $0$ forces $\mu$ to be concentrated on $v^\perp$, as in Section 11.2. This is not the case, so $c > 0$. For $k > 6\mu(S^{n-1})/c$ the error bound gives $\int f_v \, d\mu_k \ge c/2$ for all $v$. If the $w_j$ lay in a hyperplane $v^\perp$, this integral would be $0$.
:::

## Minkowski's existence theorem

::: theorem thm:mnkp-general (Minkowski's existence theorem) {lean="none: Mathlib has no mixed volumes and no surface area measure"}
Let $n \ge 2$ and let $\mu$ be a finite Borel measure on $S^{n-1}$. There is a convex body $K$ with interior points and $S_K = \mu$ if and only if
$$ \int_{S^{n-1}} u \, d\mu(u) = 0 \quad \text{and} \quad \mu \text{ is not concentrated on a great subsphere.} $$
The body $K$ is unique up to a translation.
:::

We call this result **Minkowski's existence theorem**. The conditions are necessary by parts 2 and 7 of @prop:mnkp-area-measure, and uniqueness is @thm:mnkp-uniqueness. The proof of existence has four steps.

1. Approximate $\mu$ by the finite measures $\mu_k$ of @lem:mnkp-discrete.
2. Find polytopes $P_k$ with $S_{P_k} = \mu_k$ by @thm:mnkp-polytopes, and bound them.
3. Choose a convergent subsequence by the selection theorem of Blaschke.
4. Pass to the limit in the measures, and find the interior points.

::: proof
*Step 1.* Let $\mu_k$ and $c$ be as in @lem:mnkp-discrete, and keep only the $k$ with $\int f_v \, d\mu_k \ge c/2$ for all unit vectors $v$, where $f_v(u) = \langle u, v \rangle_+$.

*Step 2.* The measure $\mu_k$ satisfies the hypotheses of @thm:mnkp-polytopes, so there is a polytope $P_k$ with interior points and $S_{P_k} = \mu_k$. Translate it so that $0 \in P_k$. Minkowski's first inequality with $L = B$ (@thm:mixv-first) and part 1 of @prop:mnkp-area-measure give
$$ \operatorname{vol}(P_k)^{n-1} \kappa_n \le V(P_k[n-1], B)^n = \Big( \frac1n \mu_k(S^{n-1}) \Big)^n \le \Big( \frac1n \mu(S^{n-1}) \Big)^n . $$
So $\operatorname{vol}(P_k) \le M$ for a number $M$ that does not depend on $k$. Let $x \in P_k$, $x \ne 0$, and $v = x/|x|$. Since $0$ and $x$ lie in $P_k$, $h_{P_k}(u) \ge \max(0, \langle x, u \rangle) = |x| f_v(u)$. By part 1 of @prop:mnkp-area-measure,
$$ n M \ge n \operatorname{vol}(P_k) = \int h_{P_k} \, d\mu_k \ge |x| \int f_v \, d\mu_k \ge |x| \, \frac{c}{2} . $$
So $P_k \subseteq R B$ with $R = 2nM/c$ for all $k$.

*Step 3.* By the selection theorem of Blaschke (@thm:cbod-blaschke), a subsequence of $(P_k)$ converges in the Hausdorff metric to a convex body $K$.

*Step 4.* Along the subsequence, $S_{P_k} \to S_K$ weakly by part 5 of @thm:mixv-area-measure, and $S_{P_k} = \mu_k \to \mu$ weakly. So $\int f \, dS_K = \int f \, d\mu$ for every continuous $f$ on the sphere. Finite Borel measures on the sphere are regular (@thm:rmk-regular), and the uniqueness in @thm:rmk-riesz gives $S_K = \mu$. Since $\mu$ is not concentrated on a great subsphere, part 7 of @prop:mnkp-area-measure shows that $K$ has interior points.
:::

The theorem says nothing about bodies without interior points, and it does not need to. By part 6 of @prop:mnkp-area-measure their measures are $0$ or $a(\delta_v + \delta_{-v})$, and the bodies with these measures are known.

## Blaschke sums

Measures can be added, and the theorem turns the sum of measures into an operation on bodies.

::: definition def:mnkp-blaschke-sum (Blaschke sum) {lean="none: Mathlib has no surface area measure"}
Let $n \ge 2$ and let $K$ and $L$ be convex bodies in $\mathbb{R}^n$ with interior points. The **Blaschke sum** $K \# L$ is the convex body with interior points such that
$$ S_{K \# L} = S_K + S_L . $$
It is defined up to a translation.
:::

The measure $S_K + S_L$ has the centroid $0$, and it is not concentrated on a great subsphere, since $S_K$ is not. So @thm:mnkp-general gives the body $K \# L$, and @thm:mnkp-uniqueness shows that it is unique up to a translation. The operation is commutative and associative, and $K \# K = 2^{1/(n-1)} K$ by part 4 of @prop:mnkp-area-measure. In the plane, $K \# L$ is a translate of $K + L$ (@exr:mnkp-blaschke-plane). In space the two sums differ, as the next example shows.

::: theorem thm:mnkp-kneser-suss (The Kneser-Süss inequality) {lean="none: Mathlib has no surface area measure"}
Let $n \ge 2$ and let $K$ and $L$ be convex bodies in $\mathbb{R}^n$ with interior points. Then
$$ \operatorname{vol}(K \# L)^{(n-1)/n} \ge \operatorname{vol}(K)^{(n-1)/n} + \operatorname{vol}(L)^{(n-1)/n} , $$ {#eq:mnkp-kneser-suss}
with equality if and only if $K$ and $L$ are homothetic.
:::

We call @eq:mnkp-kneser-suss the **Kneser-Süss inequality**. It is the analogue of the Brunn-Minkowski inequality for the Blaschke sum, with the exponent $(n-1)/n$ in place of $1/n$.

::: proof
Let $M = K \# L$. By part 1 of @prop:mnkp-area-measure and @eq:mnkp-defining,
$$ \operatorname{vol}(M) = \frac1n \int h_M \, d(S_K + S_L) = V(K[n-1], M) + V(L[n-1], M) . $$
By @thm:mixv-first, $V(K[n-1], M) \ge \operatorname{vol}(K)^{(n-1)/n} \operatorname{vol}(M)^{1/n}$, and the same holds for $L$. Add the two inequalities and divide by $\operatorname{vol}(M)^{1/n} > 0$. If equality holds, then equality holds in both inequalities, so $M$ is homothetic to $K$ and to $L$ by the case of equality in @thm:mixv-first, and $K$ and $L$ are homothetic. Conversely, let $L = tK + x$ with $t > 0$. Then $S_K + S_L = (1 + t^{n-1}) S_K = S_{sK}$ with $s^{n-1} = 1 + t^{n-1}$, so $M$ is a translate of $sK$, and
$$ \operatorname{vol}(M)^{(n-1)/n} = s^{n-1} \operatorname{vol}(K)^{(n-1)/n} = \operatorname{vol}(K)^{(n-1)/n} + \operatorname{vol}(L)^{(n-1)/n} . $$
:::

::: example ex:mnkp-blaschke-cube (The Blaschke sum of a cube and an octahedron)
Let $C = [0, 1]^3$ and $O = \operatorname{conv}\{ \pm e_1, \pm e_2, \pm e_3 \}$. The cube has the six facets of area $1$ with the normals $\pm e_i$. The octahedron has the volume $\frac43$ and eight facets, equilateral triangles with the side $\sqrt2$ and the area $\frac{\sqrt3}{2}$, with the normals $\varepsilon / \sqrt3$ for $\varepsilon \in \{\pm 1\}^3$. The measure $\mu = S_C + S_O$ is invariant under the $48$ maps that permute the coordinates and change their signs. By @ex:mnkp-symmetric-measure, $M = C \# O$ with $c(M) = 0$ is invariant under these maps. So we look for $M$ in the form
$$ M = \{ x : |x_i| \le \alpha \text{ for all } i, \ |\langle \varepsilon, x \rangle| \le \gamma \text{ for all } \varepsilon \in \{\pm 1\}^3 \} \quad \text{with } \alpha < \gamma \le 2\alpha . $$
On the plane $x_1 = \alpha$ the conditions $\langle \varepsilon, x \rangle \le \gamma$ with $\varepsilon_1 = 1$ give $|x_2| + |x_3| \le \gamma - \alpha$, and the others follow. Since $\gamma - \alpha \le \alpha$, the facet is the square $|x_2| + |x_3| \le \gamma - \alpha$, of area $2(\gamma - \alpha)^2$. On the plane $x_1 + x_2 + x_3 = \gamma$ the other conditions reduce to $0 \le x_i \le \alpha$. This is the triangle $x_i \ge 0$ of side $\sqrt2 \gamma$ with three corners of side $\sqrt2(\gamma - \alpha)$ cut off. Since $2(\gamma - \alpha) \le \gamma$, the corners do not overlap, and the facet is a hexagon of area $\frac{\sqrt3}{2}(\gamma^2 - 3(\gamma - \alpha)^2)$. The areas must be $1$ and $\frac{\sqrt3}{2}$:
$$ 2(\gamma - \alpha)^2 = 1, \qquad \gamma^2 - 3(\gamma - \alpha)^2 = 1 . $$
So $\gamma = \sqrt{5/2} \approx 1.5811$ and $\alpha = \gamma - 1/\sqrt2 = (\sqrt5 - 1)/\sqrt2 \approx 0.8740$, and indeed $\alpha < \gamma \le 2\alpha$. The polytope has these $14$ facets and no others (@thm:pltp-facets), so $S_M = \mu$, and by @thm:mnkp-uniqueness this $M$ is the Blaschke sum. It has the $24$ vertices $(\pm\alpha, \pm 1/\sqrt2, 0)$ with the coordinates permuted. Its volume is
$$ \operatorname{vol}(M) = \frac13 \Big( 6 \alpha \cdot 1 + 8 \cdot \frac{\gamma}{\sqrt3} \cdot \frac{\sqrt3}{2} \Big) = 2\alpha + \frac43 \gamma = \frac53 \sqrt{10} - \sqrt2 \approx 3.8562 . $$
Then $\operatorname{vol}(M)^{2/3} \approx 2.4591$, larger than $1 + (4/3)^{2/3} \approx 2.2114$, as @thm:mnkp-kneser-suss says. The Minkowski sum $C + O$ is different: it has $26$ facets, with the $12$ more normals $(0, \pm1, \pm1)/\sqrt2$ and their permutations. @fig:mnkp-blaschke shows the four bodies.
:::

::: figure fig:mnkp-blaschke {fig=g26-mnkp-blaschke width=0.95}
(a) The cube $C$ and the octahedron $O$. (b) The Blaschke sum $C \# O$ of @ex:mnkp-blaschke-cube, with six square facets of area $1$ and eight hexagonal facets of area $\frac{\sqrt3}{2}$. (c) The Minkowski sum $C + O$, with $26$ facets.
:::

::: check chk:mnkp-general

1. Where does the proof of @thm:mnkp-general use the condition $\int u \, d\mu = 0$, and where the other condition?
2. Find $K \# K \# K$ for a body $K$ in $\mathbb{R}^3$.
3. Check that the square facet of @ex:mnkp-blaschke-cube has the side $1$ and the hexagon has the sides $1$ and $\sqrt5 - 2$.
:::
