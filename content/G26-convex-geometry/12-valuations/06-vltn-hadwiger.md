---
title: Hadwiger's theorem
---

The intrinsic volumes $V_0, \dots, V_n$ are continuous valuations, invariant under rigid motions, by @prop:vltn-intrinsic. **Hadwiger's characterization theorem** says that there are no others: each such valuation is a linear combination of them. The proof restricts the valuation to a hyperplane, subtracts the combination found there by induction, and applies @thm:vltn-volume to the rest.

::: theorem thm:vltn-hadwiger (Hadwiger's characterization theorem) {lean="none: Mathlib has no valuations on convex bodies"}
Let $\mu$ be a continuous valuation on $\mathcal{K}^n$ that is invariant under proper rigid motions. Then there are unique real numbers $c_0, \dots, c_n$ with
$$ \mu(K) = \sum_{j=0}^n c_j V_j(K) \quad \text{for all } K \in \mathcal{K}^n . $$ {#eq:vltn-hadwiger}
:::

::: proof
We use induction on $n$. For $n = 0$ there is one body, a point, and $V_0 = 1$ on it. Let $n \ge 1$ and $H = \{x : x_n = 0\}$, which we identify with $\mathbb{R}^{n-1}$. The restriction of $\mu$ to the convex bodies in $H$ is a continuous valuation. A proper rigid motion $x' \mapsto \rho' x' + t'$ of $H$ extends to the proper rigid motion of $\mathbb{R}^n$ with the matrix $\rho' \oplus 1$ and the translation $(t', 0)$. So the restriction is invariant under proper rigid motions of $H$. By induction there are $c_0, \dots, c_{n-1}$ such that $\mu(K) = \sum_{j < n} c_j V_j(K)$ for $K \subseteq H$, where the $V_j$ are taken in $H$. By @prop:mixv-intrinsic they agree with the $V_j$ taken in $\mathbb{R}^n$.

Let $\psi = \mu - \sum_{j < n} c_j V_j$. It is a continuous valuation, invariant under proper rigid motions, and $\psi(K) = 0$ for each $K \subseteq H$. A body without interior points lies in a hyperplane $\{x : \langle x, u \rangle = a\}$. For $n = 1$ a translation moves it into $H$. For $n \ge 2$, complete $u$ to an orthonormal basis $b_1, \dots, b_{n-1}, u$, and replace $b_1$ by $-b_1$ if needed. The rotation that maps this basis to $e_1, \dots, e_n$ has determinant $1$, and after a translation it moves the hyperplane onto $H$. So $\psi$ is simple. By @thm:vltn-volume, $\psi = c_n V_n$, and @eq:vltn-hadwiger holds.

For the uniqueness, let $\sum_j c_j V_j = 0$, and let $B$ be the unit ball. By @thm:mixv-steiner, $V_j$ is homogeneous of degree $j$, so $\sum_j c_j V_j(B) s^j = 0$ for all $s > 0$. Since $V_j(B) > 0$ for all $j$, all $c_j$ vanish.
:::

Hadwiger's theorem gives the intrinsic volumes a second definition, which does not use the Steiner formula. Up to a factor, $V_j$ is the only continuous motion invariant valuation that is homogeneous of degree $j$, that is, $\mu(sK) = s^j \mu(K)$ for $s > 0$. For example, the mean width is a multiple of $V_1$, as @eq:mixv-first-intrinsic shows.

::: corollary cor:vltn-homogeneous (Homogeneous valuations) {lean="none: Mathlib has no valuations on convex bodies"}
Let $\mu$ be a continuous valuation on $\mathcal{K}^n$, invariant under proper rigid motions and homogeneous of degree $j$. Then $\mu = \mu(B^{(j)}) V_j / V_j(B^{(j)})$, where $B^{(j)}$ is a unit ball of dimension $j$.
:::

::: proof
By @thm:vltn-hadwiger, $\mu(sK) = \sum_k c_k s^k V_k(K)$. Comparing with $s^j \mu(K)$ for all $s > 0$ gives $c_k V_k(K) = 0$ for $k \ne j$ and all $K$, so $c_k = 0$ for $k \ne j$. Put $K = B^{(j)}$ to find $c_j$.
:::

::: check chk:vltn-hadwiger

1. Write the Euler characteristic of a convex body in $\mathbb{R}^1$, that is, the constant $1$, as a combination of $V_0$ and $V_1$, and do the same for the length.
2. Which combination of $V_0, V_1, V_2$ is $\operatorname{area}(K + B)$ for $K \subseteq \mathbb{R}^2$?
3. Is $\mu(K) = V_1(K)^2$ a valuation? Use @thm:vltn-hadwiger and the degree of homogeneity.
:::
