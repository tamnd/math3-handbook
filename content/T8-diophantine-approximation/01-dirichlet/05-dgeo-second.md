---
title: Minkowski's second theorem
---

Minkowski's first theorem bounds $\lambda_1^n$. The second theorem bounds the product $\lambda_1 \cdots \lambda_n$ from both sides. So if the first vector is much shorter than it must be, then another one is long.

::: theorem thm:dgeo-second-theorem (Minkowski's second theorem) {lean="none: Mathlib has Minkowski's first theorem but no successive minima"}
Let $K$ be a convex body and $\Lambda$ a lattice in $\mathbb{R}^n$, with the minima $\lambda_1, \dots, \lambda_n$.

1. $\displaystyle \frac{2^n}{n!}\operatorname{covol}(\Lambda) \leq \lambda_1 \cdots \lambda_n\operatorname{vol} K$.
2. If $K$ is an ellipsoid, then $\lambda_1 \cdots \lambda_n\operatorname{vol} K \leq 2^n\operatorname{covol}(\Lambda)$.
:::

This is **Minkowski's second theorem**. An ellipsoid is the image of the unit ball under an invertible linear map. The plan of part 2: the vectors that attain the minima give a chain of subspaces. We stretch the ball by $\lambda_i$ in the $i$-th direction of this chain, as @fig:dgeo-flag shows. The new ellipsoid still has no lattice point in its interior except $0$, so the first theorem applies.

::: proof
Let $v_1, \dots, v_n$ be the vectors of @prop:dgeo-minima-attained.

*Part 1.* The body $K$ contains the points $\pm v_i/\lambda_i$, so it contains all $\sum_i t_iv_i/\lambda_i$ with $\sum|t_i| \leq 1$. The set $\sum|t_i| \leq 1$ has the volume $\frac{2^n}{n!}$ (T2, @lem:geon-volume with $r_2 = 0$ and $t = 1$). So $\operatorname{vol} K \geq \frac{2^n}{n!} \cdot \frac{D}{\lambda_1 \cdots \lambda_n}$ with $D = |\det(v_1, \dots, v_n)|$. The number $D$ is the covolume of a sublattice of $\Lambda$, so $D \geq \operatorname{covol}(\Lambda)$ (T2, @prop:geon-index).

*Part 2.* An invertible linear map changes $\operatorname{vol} K$ and $\operatorname{covol}(\Lambda)$ by the same factor (N2, @thm:linear-change-volume), and it keeps the minima (@prop:dgeo-minima-rules). So we may assume that $K$ is the unit ball. Let $U_i$ be the span of $v_1, \dots, v_i$, and let $u_1, \dots, u_n$ be the orthonormal basis that the Gram-Schmidt process makes from $v_1, \dots, v_n$ (A1, @thm:gram-schmidt). Then $u_1, \dots, u_i$ is a basis of $U_i$. Let $S$ be the linear map with $Su_i = u_i/\lambda_i$ for all $i$, so $\det S = (\lambda_1 \cdots \lambda_n)^{-1}$.

We claim that $|Sx|_2 \geq 1$ for every $x \in \Lambda$ with $x \neq 0$. Let $i$ be the smallest index with $x \in U_i$, and write $x = t_1u_1 + \dots + t_iu_i$. As $x \notin U_{i-1}$, we have $|x|_2 \geq \lambda_i$ by @prop:dgeo-minima-attained. Since $\lambda_j \leq \lambda_i$ for $j \leq i$,
$$ |Sx|_2^2 = \sum_{j=1}^{i} \frac{t_j^2}{\lambda_j^2} \geq \frac{1}{\lambda_i^2}\sum_{j=1}^{i} t_j^2 = \frac{|x|_2^2}{\lambda_i^2} \geq 1 . $$
So the open unit ball contains no point of $S\Lambda$ except $0$. By the [[minkowski-convex-body-theorem]] (T2, @thm:geon-minkowski) its volume $V_n$ is at most $2^n\operatorname{covol}(S\Lambda) = 2^n\operatorname{covol}(\Lambda)/(\lambda_1 \cdots \lambda_n)$. This is part 2.
:::

::: figure fig:dgeo-flag {fig=t8-dgeo-flag width=0.85}
A plane lattice with $\lambda_1 = 1$ and $\lambda_2 = 2.02\ldots$ for the unit disc. The ellipse has the half axis $\lambda_1$ along $v_1$ and the half axis $\lambda_2$ at a right angle to it. No lattice point except $0$ is in its interior.
:::

For the ellipse of @ex:dgeo-minima-plane $\lambda_1\lambda_2\operatorname{vol} K = 16.0\ldots$, and the two bounds are $10$ and $20$.

## Every convex body

We put a general body between two ellipsoids, with a loss that depends only on $n$. The octahedron of largest volume in $K$ gives them (@fig:dgeo-octahedron).

::: lemma lem:dgeo-octahedron (Between two ellipsoids) {lean="none: Mathlib has no such approximation of a convex body by ellipsoids"}
For every convex body $K$ in $\mathbb{R}^n$ there are an ellipsoid $E$ and a parallelepiped $P$ with $E \subseteq K \subseteq P \subseteq nE$ and $\operatorname{vol} P = 2^nn^{n/2}\operatorname{vol} E/V_n$.
:::

::: proof
The function $|\det(x_1, \dots, x_n)|$ is continuous on the compact set $K^n$, so it has a maximum at some $(x_1, \dots, x_n)$ (N2, @thm:extreme-value-rn). The maximum is positive, because $K$ contains a ball around $0$. So $x_1, \dots, x_n$ is a basis of $\mathbb{R}^n$. By convexity and symmetry $K$ contains the octahedron $\{\sum t_ix_i : \sum|t_i| \leq 1\}$.

Let $x = \sum t_ix_i$ be a point of $K$. If we replace $x_i$ by $x$, the determinant is multiplied by $t_i$. As it was the largest one, $|t_i| \leq 1$. So $K$ is in the parallelepiped $P = \{\sum t_ix_i : |t_i| \leq 1 \text{ for all } i\}$.

Let $E = \{\sum t_ix_i : \sum t_i^2 \leq \frac1n\}$. For its points $\sum|t_i| \leq \sqrt n\,(\sum t_i^2)^{1/2} \leq 1$, so $E$ is in the octahedron. If all $|t_i| \leq 1$, then $\sum t_i^2 \leq n = \frac{n^2}n$, so $P \subseteq nE$. With $D = |\det(x_1, \dots, x_n)|$ we have $\operatorname{vol} P = 2^nD$ and $\operatorname{vol} E = V_nn^{-n/2}D$.
:::

::: figure fig:dgeo-octahedron {fig=t8-dgeo-octahedron width=0.62}
A convex body in the plane. Its octahedron of largest area is the parallelogram with the vertices $\pm x_1$ and $\pm x_2$. The outer parallelogram is $P$, and the dashed ellipse is $E$.
:::

::: corollary cor:dgeo-second-general (The second theorem for every body) {lean="none: Mathlib has no successive minima"}
For every convex body $K$ and every lattice $\Lambda$ in $\mathbb{R}^n$ we have $\lambda_1 \cdots \lambda_n\operatorname{vol} K \leq C_n\operatorname{covol}(\Lambda)$ with $C_n = 4^nn^{n/2}/V_n$.
:::

::: proof
Take $E$ and $P$ from @lem:dgeo-octahedron. Since $E \subseteq K$, we have $\lambda_i(K, \Lambda) \leq \lambda_i(E, \Lambda)$. Bound the product of the $\lambda_i(E, \Lambda)$ by part 2 of @thm:dgeo-second-theorem, and use $\operatorname{vol} K \leq \operatorname{vol} P$.
:::

We have $C_1 = 2$, $C_2 = 10.1\ldots$ and $C_3 = 79.3\ldots$. Later chapters need only that $C_n$ depends on $n$ and nothing else. Minkowski proved that $2^n$ is right for every convex body [@minkowski1896]. We state this without proof, and no later proof uses it. A proof is in [@cassels1997, Chapter VIII]. The constant $2^n$ is sharp: the cube $|x|_\infty \leq 1$ and $\mathbb{Z}^n$ have all $\lambda_i = 1$. The lower bound is also sharp (@exr:dgeo-equality).

::: pitfall pit:dgeo-product (The product is bounded, one minimum is not)
The volumes give no upper bound for $\lambda_n$. For the lattice $\mathbb{Z}(s, 0) + \mathbb{Z}(0, \frac1s)$ of covolume $1$ and the unit disc, $\lambda_2 = s$ is as large as we want. A bound for $\lambda_n$ needs a lower bound for $\lambda_1$.
:::

::: check chk:dgeo-second
1. Check both bounds for the unit disc and the lattice $\mathbb{Z}(s, 0) + \mathbb{Z}(0, \frac1s)$ with $s \geq 1$.
2. Let $\operatorname{covol}(\Lambda) = 1$, $\operatorname{vol} K = 2^n$ and $\lambda_1 \geq \delta$. Bound $\lambda_n$ from above with $C_n$.
3. In the proof of part 2, why do we take the smallest $i$ with $x \in U_i$, and not $i = n$ for all $x$?
:::
