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

The measure $S_K + S_L$ has the centroid $0$, and it is not concentrated on a great subsphere, since $S_K$ is not. So @thm:mnkp-general gives the body $K \# L$, and @thm:mnkp-uniqueness shows that it is unique up to a translation. The operation is commutative and associative, and $K \# K = 2^{1/(n-1)} K$ by part 4 of @prop:mnkp-area-measure. In the plane, $K \# L$ is a translate of $K + L$ (@exr:mnkp-blaschke-plane). In space the two sums differ. Let $K$ and $L$ be polytopes with interior points. The measure $S_K + S_L$ is a finite sum of positive point masses at the facet normals of $K$ and $L$. These normals span $\mathbb{R}^n$, and the centroid is $0$, so @thm:mnkp-polytopes gives a polytope $P$ with $S_P = S_K + S_L$, and $K \# L$ is a translate of $P$ by @thm:mnkp-uniqueness. So each facet normal of $K \# L$ is a facet normal of $K$ or of $L$.

Now let $C = [0, 1]^3$, $O = \operatorname{conv}\{ \pm e_1, \pm e_2, \pm e_3 \}$ and $u = (0, 1, 1)/\sqrt2$. By @cor:cbod-face-sum, $F(C + O, u) = F(C, u) + F(O, u)$, the sum of the segment $\{ (t, 1, 1) : 0 \le t \le 1 \}$ and the segment $[e_2, e_3]$. The two segments have the independent directions $e_1$ and $e_3 - e_2$, so the sum is a parallelogram, and $u$ is a facet normal of $C + O$. It is not a facet normal of $C$ or of $O$. So $S_{C + O}$ has an atom at $u$ and $S_{C \# O}$ has none, and $C \# O$ is not a translate of $C + O$.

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

::: check chk:mnkp-general

1. Where does the proof of @thm:mnkp-general use the condition $\int u \, d\mu = 0$, and where the other condition?
2. Find $K \# K \# K$ for a body $K$ in $\mathbb{R}^3$.
3. Let $Q = [0, 1]^3$ and $R = [0, 1]^2 \times [0, 2]$. Find $Q \# R$ and check @eq:mnkp-kneser-suss.
:::
