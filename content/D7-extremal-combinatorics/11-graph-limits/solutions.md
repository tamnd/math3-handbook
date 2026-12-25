---
title: Solutions
---

## Check yourself

::: answer chk:glim-opening
1. The rows are $0001$, $0011$, $0101$ and $1110$. There are 4 edges: $14$, $23$, $24$ and $34$. This agrees with $\frac{n^2}{4}$ for $n = 4$.
2. The edges $12$, $13$ and $23$ have the probabilities $\frac{1}{2}$, $\frac{1}{3}$ and $\frac{2}{3}$. They are independent, so the answer is $\frac{1}{9}$.
3. Each entry of the matrix is 0 or 1 and differs from $\frac{1}{2}$ by $\frac{1}{2}$. So the $L^1$ distance is $\frac{1}{2}$ for every graph.
:::

::: answer chk:glim-graphons
1. The graph has one triangle, which gives 6 maps, so $t(K_3, G) = \frac{6}{125}$. The degrees are $2, 2, 3, 2, 1$. A map of $P$ is the choice of a middle vertex and of two of its neighbors, with repetition. So $t(P, G) = \frac{4 + 4 + 9 + 4 + 1}{125} = \frac{22}{125}$.
2. The star: by @eq:glim-product-density it has the density $\frac{1}{5} \cdot \left( \frac{1}{2} \right)^4 = \frac{1}{80}$, and the 4-cycle has $\frac{1}{81}$.
3. The new graph has $m n$ vertices. A map of $H$ to it is a map of $H$ to $G$ together with one of $m$ choices for each vertex of $H$. So $\hom$ grows by the factor $m^{v(H)}$, and so does the number of all maps. (If the groups are intervals, the new graph also has the same graphon $W_G$.)
:::

::: answer chk:glim-cut-distance
1. One block has the integral $\frac{1}{4}$. For $I, J \subseteq \{1, 2\}$ the sum of the values over $I \times J$ is $\pm 1$ or $0$. So the cut norm is $\frac{1}{4}$.
2. By @thm:glim-counting the edge density lies between $0.49$ and $0.51$, and the density of the triangle differs from $\frac{1}{8}$ by at most $3 \cdot 0.01 = 0.03$.
3. The difference $W_{G'} - W_G$ is not negative, so the largest integral is that over the whole square. It is 1 on $2m$ blocks of the area $\frac{1}{n^2}$.
:::

::: answer chk:glim-compactness
1. The mean of $x$ on the two halves is $\frac{1}{4}$ and $\frac{3}{4}$. So the values of $W_{\mathcal{P}}$ are $\frac{1}{16}$, $\frac{3}{16}$, $\frac{3}{16}$ and $\frac{9}{16}$. Their mean is $\frac{1}{4} = t(K_2, W)$.
2. The map $\varphi$ that exchanges the digits with the numbers $1$ and $n$ is a rearrangement, and $W_1^\varphi = W_n$ almost everywhere. So $\delta_\square(W_n, W_1) = 0$. For $n \ne m$ let $S$ be the set of the $x$ whose digits $n$ and $m$ are $0$ and $0$, and let $T$ be the set of the $y$ whose digits are $0$ and $1$. On $S \times T$ we have $W_n = 1$ and $W_m = 0$, and the area is $\frac{1}{16}$. So no subsequence converges in the cut norm.
3. In the weak lemma, where the energy is at most 1. In step 3, where the values of the step functions need a convergent subsequence. In steps 3 and 4 for bounded convergence and for the convergence of the martingale.
:::

::: answer chk:glim-sampling
1. By @eq:glim-sample-density the probability is $t(K_3, W) = \frac{1}{27}$. The expected number of edges is $\binom{n}{2} \cdot \frac{1}{4}$.
2. Each vertex is on one of two sides, with probability $\frac{1}{2}$ each, independently. All edges between the sides are present and no others. So it is a complete bipartite graph whose sides have random sizes.
3. No. The edge densities tend to $\frac{1}{2}$ for both kinds. But the density of the triangle tends to $\frac{1}{4}$ for even $n$, and it is 0 for odd $n$.
:::

::: answer chk:glim-applications
1. Then a block with a small but positive share of $Z$ would keep its edges, and the step "a map $\theta$ to good blocks gives $t(H, W) > 0$" would fail. In such blocks the random points $x_u, x_v$ can miss $Z$ almost always, so the rest of $G_k$ could still contain $H$.
2. The graphon of $K_3$: three intervals of length $\frac{1}{3}$, with 0 on the diagonal blocks and 1 elsewhere. The edge density is $\frac{2}{3}$, and the density of the triangle is $\frac{6}{27} = \frac{2}{9}$.
3. By @prop:glim-quasirandom, applied to $p = \frac{1}{2}$, the graphs converge to the constant $\frac{1}{2}$. So the limit is $\frac{1}{8}$.
:::

::: answer chk:glim-sidorenko
1. The path is a tree, so it has the property. The 5-cycle is not bipartite, so it does not have it. In $K_{3,3}$ without one edge two vertices of each side are still adjacent to the whole other side, so @thm:glim-cfs applies. In the 6-cycle $1, \dots, 6$ with the diagonal $14$ the vertex 1 is adjacent to 2, 4 and 6, which is a whole side, so @thm:glim-cfs applies.
2. Integrate over the point of a leaf. This gives the factor $p$, and a tree with one edge less remains. After $e(T)$ steps the result is $p^{e(T)}$.
3. Here $p = \frac{2000}{10\,000} = \frac{1}{5}$, so $t(K_{2,3}, G) \ge \left( \frac{1}{5} \right)^6 = 0.000064$. There are $100^5 = 10^{10}$ maps, so at least $640\,000$ of them are homomorphisms.
:::

::: answer chk:glim-status
1. For a forest $F$ equality holds for each graphon whose degrees are all equal, for example for the graphon of $K_2$, which is not constant.
2. Integrate $W(x, y) W(y, z) W(z, x)$. The integrals of $r_1$, $r_2$ and $r_1 r_2$ are 0, and $r_1^2 = r_2^2 = 1$. So a product of three terms of $W$ has the integral 0 unless all three terms are of the same kind. This leaves $\frac{1}{8} + \frac{1}{64} - \frac{1}{64} = \frac{1}{8}$, and $t(K_2, W) = \frac{1}{2}$.
3. The variables $\xi_i$ are the points $x_i$, and $\lambda_{ij}$ decides whether $ij$ is an edge. The graph is symmetric, so rows and columns use the same points. The variable $\alpha$ does not occur, since $W$ is fixed.
:::

::: answer chk:glim-computing
1. In the order on the cycle $S_v = \{1, v - 1\}$ for $3 \le v \le 6$, so the sets have at most 2 elements. If the three vertices of one side come first, then $S_4$ contains all three of them.
2. For $J = \{1, 2\}$ both row sums are 0, so $I$ is empty and the search ends with 0. For $J = \{1\}$ it finds $I = \{1\}$ for the positive sign and $I = \{2\}$ for the negative sign, and the value $\frac{1}{4}$, which is the cut norm. This is why the search has several random starts.
3. $t(K_2, G) = \frac{2 e(G)}{400}$, and the mean of $e(G)$ is $\frac{190}{4}$. So the mean is $\frac{95}{400} = 0.2375$. The factor $1 - \frac{1}{20}$ comes from the diagonal.
:::

## Exercises

::: solution exr:glim-two-blocks
$t(K_2, W) = \frac{1}{4} \left( 1 + \frac{1}{2} + \frac{1}{2} + 0 \right) = \frac{1}{2}$. For the triangle there are 8 choices of the blocks. If all three points are in the first block, the product is 1. If exactly one point is in the second block, which happens in 3 ways, the product is $1 \cdot \frac{1}{2} \cdot \frac{1}{2}$. Otherwise at least two points are in the second block, and the product is 0. So $t(K_3, W) = \frac{1}{8} \left( 1 + \frac{3}{4} \right) = \frac{7}{32}$.
:::

::: solution exr:glim-constant
The integrand is the constant $p^{e(H)}$, so $t(H, W) = p^{e(H)}$. It is the same for all $p$ if and only if $H$ has no edge. Then it is 1.
:::

::: solution exr:glim-path-c5
Choose the middle vertex in 5 ways and each end in 2 ways. This gives $5 \cdot 2 \cdot 2 = 20$ maps. The ends are different in $5 \cdot 2 \cdot 1 = 10$ of them, and these are the injective maps. So $t(P, C_5) = \frac{20}{125} = \frac{4}{25}$.
:::

::: solution exr:glim-complete-bipartite
The graphon is 0 on $[0, \frac{1}{2})^2$ and on $[\frac{1}{2}, 1]^2$, and 1 elsewhere. It is the graphon of $K_2$. So $t(K_2, W) = \frac{2}{4} = \frac{1}{2}$. The 4-cycle has 2 homomorphisms to $K_2$ among 16 maps, so $t(C_4, W) = \frac{1}{8}$. The triangle has none, so $t(K_3, W) = 0$.
:::

::: solution exr:glim-cut-l1
1. For all $S$ and $T$ we have $\lvert \int_{S \times T} U \rvert \le \int_{S \times T} \lvert U \rvert \le \lVert U \rVert_1$. If $U \ge 0$, then $S = T = [0, 1]$ gives equality.
2. $\lvert U \rvert = 1$ everywhere, so $\lVert U \rVert_1 = 1$. For two different columns $j$ and $l$ we have $\sum_i u_{ij} u_{il} = \sum_i (-1)^{i \cdot (j + l)} = 0$, because $j$ and $l$ differ in some position, and a change of the digit of $i$ in this position changes the sign. For $j = l$ the sum is $n$. So for sets $I$ and $J$ of names
$$ \Big\lvert \sum_{i \in I} \sum_{j \in J} u_{ij} \Big\rvert \le \lvert I \rvert^{1/2} \Big( \sum_i \Big( \sum_{j \in J} u_{ij} \Big)^2 \Big)^{1/2} = \lvert I \rvert^{1/2} \big( n \lvert J \rvert \big)^{1/2} \le n^{3/2} . $$
By @eq:glim-cut-steps we divide by $n^2$ and get $\lVert U \rVert_\square \le \frac{1}{\sqrt{n}}$.
:::

::: solution exr:glim-cut-functions
1. Write $f = f^+ - f^-$ and $g = g^+ - g^-$ with the positive and the negative parts, which have values in $[0, 1]$. The integral is a sum of four integrals with signs, and by part 1 of @lem:glim-cut-functions each of them is at most $\lVert U \rVert_\square$ in absolute value.
2. Let $U$ be the step function with two blocks of length $\frac{1}{2}$ and the values $1$ on the diagonal blocks and $-1$ on the others. Let $f = g = 1$ on $[0, \frac{1}{2})$ and $f = g = -1$ elsewhere. Then $f(x) U(x, y) g(y) = 1$ everywhere, so the integral is 1. The cut norm is $\frac{1}{4}$, by the first question of @sec:glim-cut-distance.
:::

::: solution exr:glim-distance-zero
1. Let $\varphi$ exchange the intervals $[\frac{1}{4}, \frac{1}{2})$ and $[\frac{1}{2}, \frac{3}{4})$ by a shift. This exchanges the first two binary digits of $x$. $U(x, y) = 1$ means that the first digits are equal, up to a null set. So $U^\varphi = W$ almost everywhere, and $\delta_\square(U, W) = 0$. The functions $U$ and $W$ differ if exactly one of the two digits agrees for $x$ and $y$. This has the probability $\frac{1}{2}$, so $\lVert U - W \rVert_1 = \frac{1}{2}$.
2. Cut $[0, 1)$ into the intervals $K_l = [\frac{l-1}{2n}, \frac{l}{2n})$ for $1 \le l \le 2n$. Let $\varphi$ shift $K_{2l-1}$ to $K_l$ and $K_{2l}$ to $K_{n+l}$ for $1 \le l \le n$. For $x \in K_{2l-1} \cup K_{2l} = [\frac{l-1}{n}, \frac{l}{n})$ the number $\{2\varphi(x)\}$ lies in the same interval $[\frac{l-1}{n}, \frac{l}{n})$. So $\lvert \{2 \varphi(x)\} - x \rvert \le \frac{1}{n}$ and $\lvert W^\varphi(x, y) - xy \rvert \le \frac{2}{n}$. This gives $\delta_\square(U, W) \le \frac{2}{n}$ for every $n$.

   Now suppose that $\lVert U - W^\varphi \rVert_\square = 0$ for a rearrangement $\varphi$. Then $U = W^\varphi$ almost everywhere. We integrate over $y$. Since $\int_0^1 \{2 \varphi(y)\} \, dy = \int_0^1 \{2y\} \, dy = \frac{1}{2}$, we get $x = \{2\varphi(x)\}$ for almost every $x$. So $\varphi(x) = \frac{x}{2}$ or $\varphi(x) = \frac{x + 1}{2}$. Let $A$ be the set of the $x$ in the first case. Since $\varphi$ preserves the measure, $\lvert A \rvert = \lvert \varphi^{-1}([0, \frac{1}{2})) \rvert = \frac{1}{2}$. The set $S = \{ \frac{x}{2} : x \in A \}$ has the measure $\frac{1}{4}$. But $\varphi^{-1}(S)$ is $A$ up to a null set, with the measure $\frac{1}{2}$. This is a contradiction.
:::

::: solution exr:glim-stars
1. For a fixed point $x$ of the center the points of the $r$ leaves are independent, and each integral over a leaf gives $d_W(x)$.
2. Let $q = \int_0^1 d_W = t(K_2, W)$. By Jensen's inequality, for the function $u^{r/2}$ and for the function $u^2$, $\int d_W^r \ge \left( \int d_W^2 \right)^{r/2} \ge q^r$. If the two ends are equal, then $\int d_W^2 = q^2$, that is, $\int (d_W - q)^2 = 0$. So $d_W = q$ almost everywhere. If $d_W$ is constant, then both sides are $q^r$.
3. $d_W(x) = x$, so the density is $\int_0^1 x^r \, dx = \frac{1}{r+1}$.
:::

::: solution exr:glim-c4-equality
Both steps in @eq:glim-four-cycle are equalities. The second one gives $\int d_W^2 = p^2 = \left( \int d_W \right)^2$. So $\int (d_W - p)^2 = 0$, and $d_W = p$ almost everywhere. For $U = W - p$ this means $\int U(x, y) \, dy = 0$ for almost every $x$.

We put $W = p + U$ into $t(C_4, W)$ and multiply out. Each term belongs to a set $E$ of edges of the 4-cycle that carry the factor $U$, and the other edges carry $p$. If $E$ is neither empty nor the whole cycle, some vertex is on exactly one edge of $E$, and the integral over its point is 0. So $p^4 = t(C_4, W) = p^4 + t(C_4, U)$, and $t(C_4, U) = 0$.

Let $K(x, y) = \int_0^1 U(x, z) U(y, z) \, dz$. Then $\int K^2 = t(C_4, U) = 0$, so $K = 0$ almost everywhere. For a set $S$
$$ \int_0^1 \Big( \int_S U(x, z) \, dx \Big)^2 dz = \int_{S \times S} K = 0 . $$
So $\int_S U(x, z) \, dx = 0$ for almost every $z$, and $\int_{S \times T} U = 0$ for all sets $S$ and $T$. So $\lVert U \rVert_\square = 0$, and $U = 0$ almost everywhere, as we saw after @def:glim-cut-norm.
:::

::: solution exr:glim-triangle-fails
Of the 8 choices of blocks, 2 put all three points in one block, with the product $a^3$. In the other 6 choices two points are in one block and the third is in the other, with the product $a b^2$. So
$$ t(K_3, W) = \frac{2a^3 + 6ab^2}{8} = \frac{(a+b)^3 + (a-b)^3}{8} = p^3 + \Big( \frac{a-b}{2} \Big)^3 . $$
For each $p$ with $0 < p < 1$ take $a = p - \eta$ and $b = p + \eta$ with a small $\eta > 0$. Then the density of the triangle is $p^3 - \eta^3 < p^3$.
:::

::: solution exr:glim-bipartite
If $H$ is not bipartite, there is no homomorphism from $H$ to $K_2$. So $t(H, K_2) = 0$, and $H$ has at least one edge. But $t(K_2, K_2)^{e(H)} = 2^{-e(H)} > 0$. So $H$ does not have the property.

Now let $W(x, y) = \mathbf{1}_S(x) \mathbf{1}_S(y)$ and $s = \lvert S \rvert$. Let $r$ be the number of vertices of $H$ that are not isolated. The integrand is 1 if the points of all these vertices are in $S$ and 0 otherwise, so $t(H, W) = s^r$. The sum of the degrees is $2 e(H)$, so $r \le 2 e(H)$. Since $0 \le s \le 1$, we get $t(H, W) = s^r \ge s^{2 e(H)} = t(K_2, W)^{e(H)}$.
:::

::: solution exr:glim-c6
1. A homomorphism from $C_k$ to $G$ is a closed walk with $k$ steps. The number of these walks is the trace of $A^k$, where $A$ is the adjacency matrix, and the trace is $\sum_i \lambda_i^k$. Divide by $n^k$.
2. Let $\mathbf{1}$ be the vector with all entries 1. By the spectral theorem $\lambda_1 \ge \frac{\mathbf{1}^{\mathsf T} A \mathbf{1}}{n} = \frac{2 e(G)}{n} = n \, t(K_2, G) \ge 0$. All terms $\lambda_i^6$ are at least 0, so $t(C_6, G) \ge \left( \frac{\lambda_1}{n} \right)^6 \ge t(K_2, G)^6$. As we saw after @def:glim-sidorenko, the inequality for all graphs gives the inequality for all graphons.
3. Put $q_i = \lambda_i^2$. The largest $q_i$ is at most $\left( \sum_i q_i^2 \right)^{1/2}$. So $\sum_i q_i^3 \le \left( \sum_i q_i^2 \right)^{1/2} \sum_i q_i^2 = \left( \sum_i \lambda_i^4 \right)^{3/2}$. This is $t(C_6, G)^2 \le t(C_4, G)^3$. For a graphon $W$ take graphs $G_n$ with $\delta_\square(G_n, W) \to 0$ (@thm:glim-sampling). Both densities converge by @thm:glim-counting.
:::

::: solution exr:glim-weak
1. Let $R$ be a product of two parts of $\mathcal{P}$ with positive area. It is a union of blocks of $\mathcal{P}'$. So $\int_R W_{\mathcal{P}'} = \int_R W = \int_R W_{\mathcal{P}}$. Since $W_{\mathcal{P}}$ is constant on $R$, also $\int_R W_{\mathcal{P}'} W_{\mathcal{P}} = \int_R W_{\mathcal{P}}^2$. The sum over all $R$ gives $\int W_{\mathcal{P}'} W_{\mathcal{P}} = q(\mathcal{P})$, and so $\int (W_{\mathcal{P}'} - W_{\mathcal{P}})^2 = q(\mathcal{P}') - 2 q(\mathcal{P}) + q(\mathcal{P})$.
2. Let $\mathcal{P}'$ be the new partition. $S$ and $T$ are unions of its parts, so $\int_{S \times T} W = \int_{S \times T} W_{\mathcal{P}'}$. With the inequality of Cauchy and Schwarz
$$ \varepsilon^2 < \Big( \int_{S \times T} (W_{\mathcal{P}'} - W_{\mathcal{P}}) \Big)^2 \le \lvert S \rvert \lvert T \rvert \int (W_{\mathcal{P}'} - W_{\mathcal{P}})^2 \le q(\mathcal{P}') - q(\mathcal{P}) . $$
3. Start with $\mathcal{P}_0$. As long as $\lVert W - W_{\mathcal{P}} \rVert_\square > \varepsilon$, there are sets $S$ and $T$ as in part 2, and we cut each part into at most 4 parts. After $s$ steps $1 \ge q(\mathcal{P}) \ge s \varepsilon^2$, because $0 \le W_{\mathcal{P}} \le 1$. So the process stops after at most $\frac{1}{\varepsilon^2}$ steps, with at most $m_0 \, 4^{1/\varepsilon^2}$ parts. The proof uses only averages and the inequality of Cauchy and Schwarz, and no statement on limits. So there is no circle.
:::

::: solution exr:glim-not-l1-compact
Let $D_k$ be the function $U$ of part 2 of @exr:glim-cut-l1 for $n = 2^k$, and let $W_k = \frac{1}{2} (1 + D_k)$. This is a graphon with the values 0 and 1. For every rearrangement $\varphi$ we have $\lVert W_k^\varphi - \frac{1}{2} \rVert_\square = \frac{1}{2} \lVert D_k \rVert_\square \le \frac{1}{2} \cdot 2^{-k/2}$ and $\lVert W_k^\varphi - \frac{1}{2} \rVert_1 = \frac{1}{2}$.

Suppose that $\lVert W_{k_j}^{\varphi_j} - U \rVert_1 \to 0$ for a subsequence. Then the convergence also holds in the cut norm, and $\lVert U - \frac{1}{2} \rVert_\square \le \lVert U - W_{k_j}^{\varphi_j} \rVert_\square + \lVert W_{k_j}^{\varphi_j} - \frac{1}{2} \rVert_\square \to 0$. So $U = \frac{1}{2}$ almost everywhere. But then $\lVert W_{k_j}^{\varphi_j} - U \rVert_1 = \frac{1}{2}$ for all $j$, a contradiction.
:::

::: solution exr:glim-disjoint-copies
1. By @eq:glim-disjoint-union $t(kH, W) = t(H, W)^k$, and $e(kH) = k \, e(H)$. For numbers $u, v \ge 0$ we have $u^k \ge v^k$ if and only if $u \ge v$. Use this for $u = t(H, W)$ and $v = t(K_2, W)^{e(H)}$.
2. A map from $V(H)$ to $V(G) \times V(G')$ is a pair of maps, and it is a homomorphism to $G \times G'$ if and only if both maps are homomorphisms. So $t(H, G \times G') = t(H, G) \, t(H, G')$, and the same holds for $K_2$. Let $G^k$ be the product of $k$ copies of $G$. The hypothesis for $G^k$ says $t(H, G)^k \ge c \, t(K_2, G)^{k e(H)}$. We take the $k$-th root and let $k \to \infty$. As $c^{1/k} \to 1$, we get $t(H, G) \ge t(K_2, G)^{e(H)}$ for every graph $G$. As we saw after @def:glim-sidorenko, this gives the property.
:::

::: solution exr:glim-growing
1. Let $P_n$ be the step function on the blocks $I_i \times I_j$ with the value $\left( \frac{\min(i, j)}{\max(i, j)} \right)^s$ for $i \ne j$ and 0 for $i = j$. The entries of the matrix of $G_n$ for $i < j$ are independent, and their means are the values of $P_n$. So the bound @eq:glim-sample-tail holds with the same proof, and almost surely $\lVert W_{G_n} - P_n \rVert_\square \to 0$. Now let $0 < x < y \le 1$, and let $x \in I_i$ and $y \in I_j$, where $i$ and $j$ depend on $n$. Then $\frac{i}{n} \to x$ and $\frac{j}{n} \to y$. For large $n$ we have $i < j$, and $P_n(x, y) = \left( \frac{i}{j} \right)^s \to \left( \frac{x}{y} \right)^s = W(x, y)$. By symmetry $P_n \to W$ almost everywhere, and by @cor:mct-bounded $\lVert P_n - W \rVert_1 \to 0$. The claim follows, since $\lVert P_n - W \rVert_\square \le \lVert P_n - W \rVert_1$.
2. By @thm:glim-counting the limit is
$$ t(K_2, W) = 2 \int_0^1 \int_0^y \Big( \frac{x}{y} \Big)^s dx \, dy = 2 \int_0^1 \frac{y}{s+1} \, dy = \frac{1}{s+1} . $$
It is $\frac{1}{2}$ for $s = 1$, the growing graph of @sec:glim-opening. For $s \to 0$ it tends to 1: nearly all pairs are edges. For $s \to \infty$ it tends to 0: a new vertex is joined mostly to vertices that are not much older, and these are few.
:::

::: solution exr:glim-cube
1. The map exchanges $010$ with $100$ and $011$ with $101$. Let $x_1, x_2, x_3, x_4$ be the points of $000, 001, 110, 111$. Among these four vertices there are the edges from $000$ to $001$ and from $110$ to $111$. The vertices $100$ and $101$ are adjacent to each other, $100$ is adjacent to $000$ and $110$, and $101$ is adjacent to $001$ and $111$. The integral over the points $u$ and $v$ of $100$ and $101$ is
$$ k = \int W(u, x_1) W(u, x_3) W(u, v) W(v, x_2) W(v, x_4) \, du \, dv . $$
The points of $010$ and $011$ give the same integral, and no edge joins the two pairs. So there are $2 + 5 + 5 = 12$ edges, and the formula holds.
2. Let $w = W(x_1, x_2) W(x_3, x_4)$. Then $\int w = p^2$. The integral $\int w k$ belongs to the graph with the paths $x_1 u x_3$ and $x_2 v x_4$ and the edges $x_1 x_2$, $uv$ and $x_3 x_4$. This is $R$, with $a, b, c = x_1, u, x_3$ and $a', b', c' = x_2, v, x_4$. The inequality of Cauchy and Schwarz for $\sqrt{w}$ and $\sqrt{w} \, k$ gives $t(R, W)^2 = \left( \int w k \right)^2 \le \int w \cdot \int w k^2 = p^2 \, t(Q_3, W)$.
3. The map that exchanges $a$ with $c$ and $a'$ with $c'$ is a symmetry of $R$ and fixes $b$ and $b'$. Let $y$ and $y'$ be the points of $b$ and $b'$, and let $l(y, y') = \int W(y, u) W(u, v) W(v, y') \, du \, dv$. Then $t(R, W) = \int W(y, y') \, l(y, y')^2 \, dy \, dy'$ and $t(C_4, W) = \int W(y, y') \, l(y, y') \, dy \, dy'$. By Cauchy and Schwarz $t(C_4, W)^2 \le p \, t(R, W)$. With @eq:glim-four-cycle
$$ t(Q_3, W) \ge \frac{t(R, W)^2}{p^2} \ge \frac{t(C_4, W)^4}{p^4} \ge \frac{p^{16}}{p^4} = p^{12} . $$
For $p = 0$ the inequality is trivial. So $Q_3$ has the Sidorenko property.
4. Each side of $Q_3$ has 4 vertices, and each vertex has degree 3. So no vertex is adjacent to a whole side.
:::

::: solution exr:glim-ten-graphs
The first sample of a generator with the seed 1 gives the second row.

| graph | $K_2$ | $P_2$ | $P_3$ | $K_{1,3}$ | $K_3$ |
| --- | --- | --- | --- | --- | --- |
| sample | 0.2812 | 0.1047 | 0.0388 | 0.0429 | 0.0489 |
| limit | 0.2500 | 0.0833 | 0.0278 | 0.0313 | 0.0370 |

| graph | $C_4$ | $C_5$ | $C_6$ | $K_4$ | $K_{2,3}$ |
| --- | --- | --- | --- | --- | --- |
| sample | 0.0194 | 0.0070 | 0.0026 | 0.0057 | 0.0044 |
| limit | 0.0123 | 0.0041 | 0.0014 | 0.0039 | 0.0023 |

Here $P_e$ is the path with $e$ edges. In this sample the points are larger than usual, and all ten densities are too large together: the same 100 points occur in all of them.

The mean over many samples is not the limit, because maps that are not injective have another mean. For $K_2$ such maps give 0, so the mean is $0.99 \cdot \frac{1}{4} = 0.2475$. For $C_4$ the maps with four different vertices give $0.99 \cdot 0.98 \cdot 0.97 \cdot \frac{1}{81} \approx 0.01162$. The maps that identify one pair of opposite vertices give $2 \cdot \frac{0.99 \cdot 0.98}{100} \cdot \frac{1}{12} \approx 0.00162$, and those that identify both pairs give $\frac{0.99}{100^2} \cdot \frac{1}{4} \approx 0.00002$. The mean is about $0.0133$, more than $\frac{1}{81} \approx 0.0123$. The difference tends to 0 like $\frac{1}{n}$.
:::

::: solution exr:glim-lean-walks
The number of walks with one edge is the sum of all degrees, and the number of walks with two edges is the sum of the squares of the degrees. So the claim is the inequality of Cauchy and Schwarz for the degrees. It is also the case $r = 2$ of @exr:glim-stars for $W_G$: $t(K_{1,2}, G) \ge t(K_2, G)^2$ means $\frac{w_2}{n^3} \ge \frac{w_1^2}{n^4}$ for the numbers $w_1$ and $w_2$ of the walks.

```lean
import Mathlib.Algebra.Order.Chebyshev
import Mathlib.Combinatorics.SimpleGraph.Finite
import Mathlib.Tactic

open Finset

variable {V : Type*} [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj]

def walks1 : Finset (V × V) := univ.filter fun e => G.Adj e.1 e.2

def walks2 : Finset (V × V × V) :=
  univ.filter fun t => G.Adj t.2.1 t.1 ∧ G.Adj t.2.1 t.2.2

theorem degree_sum (v : V) : G.degree v = ∑ w, if G.Adj v w then 1 else 0 := by
  rw [← G.card_neighborFinset_eq_degree, G.neighborFinset_eq_filter, card_filter]

theorem card_walks1 : (walks1 G).card = ∑ v, G.degree v := by
  simp only [walks1, card_filter, Fintype.sum_prod_type, degree_sum]

theorem card_walks2 : (walks2 G).card = ∑ v, G.degree v ^ 2 := by
  simp only [walks2, card_filter, Fintype.sum_prod_type, degree_sum]
  rw [sum_comm]
  refine sum_congr rfl fun v _ => ?_
  rw [sq, sum_mul_sum]
  refine sum_congr rfl fun u _ => sum_congr rfl fun w _ => ?_
  split_ifs <;> simp_all

theorem walks (G : SimpleGraph V) [DecidableRel G.Adj] :
    (walks1 G).card ^ 2 ≤ Fintype.card V * (walks2 G).card := by
  rw [card_walks1, card_walks2]
  exact sq_sum_le_card_mul_sum_sq
```

In `walks2` the first entry of the triple is $u$, the second is $v$ and the third is $w$, and the condition $uv$ is written as `G.Adj v u`.
:::
