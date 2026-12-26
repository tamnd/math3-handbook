---
title: Solutions
---

## Check yourself

::: answer chk:shea-opening
1. $\sqrt{5 \cdot 5 \cdot 5} = 11.18$, so the set has at most 11 points.
2. Take $(0, 0, 0)$ and the six points $(\pm 1, 0, 0)$, $(0, \pm 1, 0)$, $(0, 0, \pm 1)$. Each shadow is a flat cross with 5 points.
3. All points of $A$ have the same $x$ and $y$. So a point is determined by its height $z$, and both other shadows have $|A|$ points. The bound is $\sqrt{1 \cdot |A| \cdot |A|} = |A|$, which is exact.
:::

::: answer chk:shea-submodular
1. $H(X_\emptyset) = 0$, the three sets with one element have the entropy 1, and the pairs and the triple have the entropy 2. For two different pairs the difference is $2 + 2 - 2 - 1 = 1$. For $\{i\}$ and the pair of the two others it is $1 + 2 - 2 - 0 = 1$. For two different sets with one element it is $1 + 1 - 2 - 0 = 0$. In all other cases one set contains the other, and the difference is 0.
2. Use part 2 for $S = \{1, 2\}$ and $T = \{2, 3\}$.
3. Yes, if the variables with the index in $T \setminus S$ are functions of $X_S$. An example is $X_1 = X_2$ with $S = \{1\}$ and $T = \{1, 2\}$.
:::

::: answer chk:shea-han
1. $3 H(X_1, \ldots, X_4) \le 4 \cdot 3$, so the entropy is at most 4. Four independent fair bits have this entropy.
2. Each variable has the entropy 1. The pairs have 1, 2 and 2, and the triple has 2. So $h_1 = 1$, $h_2 = \frac12 \cdot \frac53 = \frac56$ and $h_3 = \frac23$. From the other side, $H(X_1 \mid X_2, X_3) = H(X_2 \mid X_1, X_3) = 0$ and $H(X_3 \mid X_1, X_2) = 1$, so $g_1 = \frac13$. A pair given the third variable has the entropy $2 - 1 = 1$ in all three cases, so $g_2 = \frac12$. Last, $g_3 = \frac23$.
3. $h_1 = h_n$ says that $\sum_i H(X_i) = H(X_1, \ldots, X_n)$. By @cor:entr-subadditivity the variables are independent.
:::

::: answer chk:shea-shearer
1. It is used if an index lies in more than $t$ of the sets. For $\{1, 2\}$, $\{1\}$ and $t = 1$ the index 1 occurs twice. The bound is $H(X_1, X_2) + H(X_1)$, and it is too large by $H(X_1)$.
2. Each index lies in 2 sets. So $|A|^2 \le 4^5$ and $|A| \le 32$. The set $\{0, 1\}^5$ has 32 points, and each projection on two coordinates has 4 points.
3. The index 3 has the total weight $w_{13} + w_{23} = 0 < 1$. The pair $(X_1, X_2)$ says nothing about $X_3$.
:::

::: answer chk:shea-triangles
1. Let 1 be the vertex of the triangle on the extra edge. The other end of the extra edge lies on this edge only, so the edge needs the weight 1. The vertices 2 and 3 of the triangle need at least the total 1 from the edges of the triangle, because their conditions add to $2 w_{23} + w_{12} + w_{13} \ge 2$, and so $w_{12} + w_{13} + w_{23} \ge 1$. The weight 1 on the edge between them is enough. Hence $\rho = 2$, and the bound is $(2m)^2$.
2. A vertex on no edge can go to each vertex of $G$. The number of homomorphisms then depends on the number of vertices of $G$, and $m$ does not bound that number. Also, no cover exists.
3. There are 2. The image of the first vertex can be chosen in 2 ways, and then the others alternate. The bound is $(2 \cdot 1)^2 = 4$.
:::

::: answer chk:shea-kahn
1. For $d = 1$ the graph consists of $\frac N2$ separate edges. Each edge has 3 independent sets, so $i(G) = 3^{N/2}$, and this is the bound.
2. $N(v) = A$ for each $v \in B$. The set $I \cap A$ is empty for $2^d$ of the $2^{d+1} - 1$ independent sets, so $q_v = \frac{2^d}{2^{d+1} - 1}$. This is the belief in Gibbs' inequality. All sets $N(v)$ are equal to $A$, so Shearer's inequality is an equality. If $I \cap A$ is not empty, it is uniform on the $2^d - 1$ other subsets. If it is empty, the $d$ bits of $I \cap B$ are fair and independent.
3. It would give $H(I \cap A) \le \sum_{a \in A} H(\text{the bit } a \in I) \le \frac N2$. With $H(I \cap B \mid I \cap A) \le \frac N2$ we only get $i(G) \le 2^N$, which is no news.
:::

::: answer chk:shea-bregman
1. The bound is $6^{1/3} \cdot 2^{1/2} \cdot 1 = 2.57$. Row 3 must take column 3, and the rows 1 and 2 share the columns 1 and 2 in two ways. So there are 2 perfect matchings.
2. The column $\sigma(i)$ is adjacent to row $i$, and no row before $i$ has taken it.
3. For a fixed $\tau$ the first row always has $N_i = r_i$. So $N_i$ is not uniform in general. The uniform law comes from the random order, for a fixed $\sigma$.
:::

::: answer chk:shea-sums
1. The set $\{0, 4\}$ is a subgroup modulo 8, so $d(X, X) = 0$. In the whole numbers the difference has the values $-4, 0, 4$ with the chances $\frac14, \frac12, \frac14$. So $d(X, X) = 1.5 - 1 = 0.5$.
2. $X - Y$ has the entropy of $X$, and $H(Y) = 0$. So $d(X, Y) = \frac12 H(X)$.
3. The step $H(U, V) = H(X, Z) + H(Y)$. If $Y$ depends on $(X, Z)$, the triple has less entropy.
:::

::: answer chk:shea-beyond
1. $a = 1$, $b = 2$, $c = 2.5$. So $H(U) = c - b = 0.5$, $H(V) = c - a = 1.5$ and $H(W) = a + b - c = 0.5$. Take a coin with $h(p) = 0.5$ for $U$ and another one for $W$, and for $V$ a fair bit together with a third such coin.
2. Yes. Both sides are sums of values of $f$ with fixed factors, so both are divided by 2, and $1 \le \frac12$ is false.
3. The inequality holds for $f$, since $f$ is submodular. So it cannot be the inequality of Zhang and Yeung or anything that is violated by $f$.
:::

## Exercises

::: solution exr:shea-ball
*Part 1.* For $R^2 = 2$ the points have at most two coordinates different from 0, with values $\pm 1$. There are $1 + 6 + 12 = 19$ points. A shadow consists of the points $(x, y)$ with $x^2 + y^2 \le 2$, and these are 9. The bound is $\sqrt{9^3} = 27$. For $R^2 = 3$ the 8 points $(\pm 1, \pm 1, \pm 1)$ come in, and $A$ has 27 points. The shadows still have 9 points. Now $A$ is the box $\{-1, 0, 1\}^3$, and the bound is exact.

*Part 2.* Put a cube with side 1 around each point of $A$, with the point as its centre. A point of the cube has a distance of at most $\frac{\sqrt3}2 < 1$ from the centre. So the cubes lie in the ball with the radius $R + 1$, and they cover the ball with the radius $R - 1$. Their total volume is $|A|$. Hence
$$ \tfrac43 \pi (R - 1)^3 \le |A| \le \tfrac43 \pi (R + 1)^3 , $$
and $|A| / R^3 \to \frac43 \pi$. In the same way each shadow, a disc of points in the plane, has $|A_{12}| / R^2 \to \pi$. The bound divided by $R^3$ tends to $\pi^{3/2}$. The quotient tends to $\frac43 \pi / \pi^{3/2} = \frac4{3 \sqrt \pi} = 0.752$.
:::

::: solution exr:shea-equal-bits
*Part 1.* All lists that are not empty have the entropy 1. The left side of Han's inequality is $2 \cdot 1 = 2$, and the right side is 3. So $h_k = \frac1k$, that is $1, \frac12, \frac13$. If at least one of the bits is known, nothing is left, so $g_1 = g_2 = 0$, and $g_3 = \frac13$.

*Part 2.* Equality holds exactly for independent variables. If they are independent, all entropies are sums of the single ones, and both sides are $2(H(X_1) + H(X_2) + H(X_3))$. Now let equality hold. The proof of @thm:shea-han adds one inequality for each $i$, so each of them is an equality. For $i = 1$ this is $H(X_1, X_2, X_3) = H(X_1) + H(X_2, X_3)$, and $X_1$ is independent of the pair $(X_2, X_3)$. Han's inequality does not change if we number the variables in another way. So $X_2$ is independent of $(X_1, X_3)$ too. In particular $H(X_2, X_3) = H(X_2) + H(X_3)$, and the entropy of the triple is the sum of the three single entropies. By @cor:entr-subadditivity the variables are independent.
:::

::: solution exr:shea-family
*Part 1.* The sets are $\{1, 2, 3\}$, $\{3, 4, 5\}$, $\{1, 4\}$ and $\{2, 5\}$. Each index lies in exactly two of them. So $2 H(X_1, \ldots, X_5) \le 3 + 3 + 2 + 2 = 10$, and the entropy is at most 5. Five independent fair bits attain it.

*Part 2.* Let $w_1, w_2, w_3$ be the weights of $\{1, 2, 3\}$, $\{3, 4, 5\}$ and $\{1, 4\}$. The index 2 lies only in the first set, so $w_1 \ge 1$. The index 5 lies only in the second one, so $w_2 \ge 1$. With $w_1 = w_2 = 1$ and $w_3 = 0$ all conditions hold. So the best bound is $H \le 3 + 3 = 6$. To attain it, let $X_3$ be constant, let $X_1$ and $X_4$ be fair bits, and let $X_2$ and $X_5$ be pairs of fair bits, all independent. Then the three conditions hold with equality, and the total is 6.
:::

::: solution exr:shea-hundred-edges
The bound is $\frac{\sqrt2}3 \cdot 1000 = 471.4$, so there are at most 471 triangles. The graph $K_{14}$ has $\binom{14}2 = 91$ edges and $\binom{14}3 = 364$ triangles. Add one vertex and join it to 9 vertices of $K_{14}$. Now there are 100 edges. Each pair of the 9 neighbours gives a new triangle, and these are $\binom92 = 36$. In total there are 400 triangles.
:::

::: solution exr:shea-loomis-whitney
*Part 1.* Let $\ell_i = |I_i|$. The projection without the coordinate $i$ has $\prod_{j \ne i} \ell_j$ points. In the product over all $i$ each $\ell_j$ occurs $d - 1$ times. So the right side is $(\ell_1 \cdots \ell_d)^{d-1} = |A|^{d-1}$.

*Part 2.* Let $A_i$ be the projection of $A$ without the coordinate $i$. Each point of $A_i$ belongs to a line in the direction $i$ that meets $A$. The highest and the lowest cell of $A$ on this line have a free face each in the direction $i$. So there are at least $2 \sum_i |A_i|$ free faces. The logarithm is concave, so by @prop:jensen-finite the logarithm of a mean is at least the mean of the logarithms:
$$ \frac1d \sum_{i=1}^d |A_i| \ge \left( \prod_{i=1}^d |A_i| \right)^{1/d} \ge |A|^{(d-1)/d} . $$
The second step is the inequality of Loomis and Whitney. Multiply by $2d$.

*Part 3.* The bound is $6 \cdot 27^{2/3} = 54$. The cube with the side 3 has $6 \cdot 9 = 54$ free faces. So the smallest number is 54.
:::

::: solution exr:shea-three-sums
*Part 1.* Let $T$ be the set of the chosen triples. Different sums have different triples, so $|T| = |A + B + C|$. We claim that $|T_{12}| \le |A + B|$, $|T_{13}| \le |A + C|$ and $|T_{23}| \le |B + C|$. Then @cor:shea-projections gives $|T|^2 \le |T_{12}| \, |T_{13}| \, |T_{23}|$ and the result.

For the first claim we show that the map $(a, b) \mapsto a + b$ is injective on $T_{12}$. Let $(a, b, c)$ and $(a', b', c')$ be in $T$ with $a + b = a' + b'$. The triple $(a', b', c)$ has the same sum as $(a, b, c)$, and $(a, b, c)$ is the first triple with this sum. So $(a, b)$ does not come after $(a', b')$. If we exchange the roles of the triples, we see that $(a', b')$ does not come after $(a, b)$. Hence the pairs are equal.

The two other claims have the same proof. If $a + c = a' + c'$, compare $(a, b, c)$ with $(a', b, c')$. The first triple does not come after the second one, so $a$ does not come after $a'$. By symmetry $a = a'$, and then $c = c'$. If $b + c = b' + c'$, compare $(a, b, c)$ with $(a, b', c')$.

*Part 2.* Work in $\mathbb{Z}^3$. Let $A$, $B$ and $C$ have 2, 3 and 4 points, each on its own coordinate axis. Then $A + B + C$ is a box with 24 points, and the three other sums have 6, 8 and 12 points. This is @ex:shea-box, and $24^2 = 6 \cdot 8 \cdot 12$.
:::

::: solution exr:shea-dual
*Part 1.* Let $a_i = H(X_i \mid X_1, \ldots, X_{i-1})$. Expand $H(X_S \mid X_{[n] \setminus S})$ with the chain rule in the order of the indices. The term of $i \in S$ has the condition $X_{[n] \setminus S}$ together with $X_{S \cap [i-1]}$. This condition contains all of $X_{[i-1]}$, so the term is at most $a_i$. Therefore
$$ \sum_{j=1}^m H(X_{S_j} \mid X_{[n] \setminus S_j}) \le \sum_{j=1}^m \sum_{i \in S_j} a_i \le t \sum_{i=1}^n a_i = t \, H(X_1, \ldots, X_n) . $$
The second step uses $a_i \ge 0$ and that $i$ lies in at most $t$ sets.

*Part 2.* The triple has the entropy 2, and one variable has the entropy 1. So each pair given the third variable has the entropy 1, and the sum is 3. With $t = 2$ the right side is 4.

*Part 3.* Take all sets with $k$ elements. Each $i$ lies in $t = \binom{n-1}{k-1}$ of them. The left side is $k \binom nk g_k$. Since $k \binom nk = n \binom{n-1}{k-1}$, we get $g_k \le \frac1n H(X_1, \ldots, X_n) = g_n$.
:::

::: solution exr:shea-cube-boundary
*Part 1.* Let $X$ be uniform on $A$, so $H(X) = \log |A|$. Fix $i$. If $X_{\setminus i}$ is known, then one or two words of $A$ are possible. If two are possible, $X_i$ is a fair bit, and if one is possible, $X_i$ is sure. So $H(X_i \mid X_{\setminus i})$ is the chance that the word $X$ with the bit $i$ changed is again in $A$. The words of $A$ for which it is not in $A$ correspond to the edges of $\partial A$ in the direction $i$. Let there be $b_i$ of them. Then
$$ H(X_i \mid X_{\setminus i}) = 1 - \frac{b_i}{|A|} , \qquad \sum_{i=1}^n H(X_i \mid X_{\setminus i}) = n - \frac{|\partial A|}{|A|} . $$
The first number in @thm:shea-han-averages satisfies $g_1 \le g_n$. This says that the sum is at most $H(X) = \log |A|$. So $|\partial A| \ge |A| (n - \log |A|)$.

*Part 2.* If $r$ bits are fixed, then $|A| = 2^{n - r}$. A word of $A$ leaves $A$ exactly if one of the $r$ fixed bits changes. So $|\partial A| = r |A|$, and $\log \frac{2^n}{|A|} = r$.
:::

::: solution exr:shea-triangle-families
*Part 1.* Among the three vertices of a triangle two lie in the same part, so each triangle has an edge in $E_0$. Hence $G \cap E_0$ and $G' \cap E_0$ have a common element for all $G, G' \in \mathcal{F}$. So for a set $D \subseteq E_0$, the sets $D$ and $E_0 \setminus D$ do not both occur. The $2^{|E_0|}$ subsets of $E_0$ form $2^{|E_0| - 1}$ such pairs, and at most one of each pair occurs.

*Part 2.* See $G$ as a vector of $N = \binom n2$ bits, one for each pair of vertices. All splits have the same number $s = |E_0|$. Let there be $M$ splits. By symmetry each pair of vertices lies in the set $E_0$ of the same number $t$ of splits. Counting twice gives $t N = M s$. If $\mathcal{F}$ is not empty, @cor:shea-projections and part 1 give
$$ |\mathcal{F}|^t \le \left( 2^{s-1} \right)^M , \qquad \log |\mathcal{F}| \le \frac{M (s - 1)}t = \frac{N (s - 1)}s = N - \frac Ns . $$
We show $\frac Ns \ge 2$. For $n = 2k$ we have $N = k (2k - 1)$ and $s = 2 \binom k2 = k (k - 1)$ with $k \ge 2$, so $\frac Ns = 2 + \frac1{k-1}$. For $n = 2k + 1$ we have $N = k (2k + 1)$ and $s = \binom k2 + \binom{k+1}2 = k^2$, so $\frac Ns = 2 + \frac1k$.

*Part 3.* Take all graphs that contain the triangle with the vertices 1, 2 and 3. The other $\binom n2 - 3$ pairs are free. Ellis, Filmus and Friedgut proved that no family is larger [@galvin2014]. So the bound of part 2 is at most the factor 2 too large.
:::

::: solution exr:shea-derangements
*Part 1.* The perfect matchings of $K_{n,n}$ are all $n!$ bijections. All degrees are $n$, and the bound is $(n!)^{n/n} = n!$.

*Part 2.* Number the vertices so that the pairs $(i, i)$ are removed. The perfect matchings of the rest are the permutations without a fixed point. Their number is the number of derangements $D_n$ (@thm:derangement-count). All degrees are $n - 1$, so the bound is $((n-1)!)^{n/(n-1)}$. For $n = 4$ we have $D_4 = 9$, and the bound is $6^{4/3} = 10.90$.

*Part 3.* By @prop:ie-derangement-limit, $\frac{D_n}{n!} \to \frac1e$. The bound divided by $n!$ is
$$ \frac{(n-1)! \cdot ((n-1)!)^{1/(n-1)}}{n!} = \frac{((n-1)!)^{1/(n-1)}}n . $$
Let $k = n - 1$. Compare $\ln k! = \sum_{j \le k} \ln j$ with the integral of $\ln x$. Since $\ln$ increases, the sum lies between $k \ln k - k$ and $k \ln k - k + \ln k + 1$. So $\frac1k \ln k! - \ln k \to -1$, and $(k!)^{1/k} / k \to \frac1e$. Also $\frac k{k+1} \to 1$. Hence the bound divided by $n!$ tends to $\frac1e$ too, and the quotient tends to 1.
:::

::: solution exr:shea-four-cycles
*Part 1.* $C_4$ has four vertices of degree 2, so $\rho(C_4) = 2$ by @ex:shea-covers. It has 8 isomorphisms to itself: the first vertex can go to 4 places, and then there are 2 directions. So there are at most $\frac{(2m)^2}8 = \frac{m^2}2$ copies.

*Part 2.* In $K_n$ each set of 4 vertices carries 3 cycles, so there are $3 \binom n4 = \frac18 n (n-1)(n-2)(n-3)$ of them. With $m = \frac12 n (n - 1)$ the bound is $\frac18 n^2 (n-1)^2$. The quotient is $\frac{(n-2)(n-3)}{n (n-1)}$, and it tends to 1.

*Part 3.* A 4-cycle has two pairs of opposite edges. Two edges $\{a, b\}$ and $\{c, d\}$ without a common vertex are opposite in at most two 4-cycles: the other two edges are $bc$ and $da$, or $bd$ and $ca$. So twice the number of 4-cycles is at most $2 \binom m2$, and there are at most $\binom m2 = \frac{m (m - 1)}2$ of them.
:::

::: solution exr:shea-sum-entropy
*Part 1.* The sum is a function of the pair, so $H(X + Y) \le H(X, Y) \le H(X) + H(Y)$. The second step is an equality exactly if $X$ and $Y$ are independent. The first step is an equality exactly if the pair is a function of the sum (@prop:entr-functions). So equality holds exactly if $X$ and $Y$ are independent and all sums $x + y$ of values with positive chances are different. An example is $X \in \{0, 1\}$ and $Y \in \{0, 2\}$.

*Part 2.* Let $X$ be a fair bit in the whole numbers and $Y = -X$. Then $X + Y = 0$ is sure, and $H(X + Y) = 0 < 1 = H(X)$.

*Part 3.* If $Y = y$ is known, $X + Y$ has the entropy of $X$. So $H(X + Y \mid Y) = H(X)$, and $H(X + Y) = H(X)$ holds exactly if $X + Y$ is independent of $Y$, by part 1 of @thm:entr-conditioning. Under the condition $Y = y$ the sum has the value $s$ with the chance $p(s - y)$. Independence says that $p(s - y) = p(s - y')$ for all $s$ and all values $y, y'$ of $Y$. Write $x = s - y$. Then $s - y' = x + y - y'$, and this is the condition in the exercise.
:::

::: solution exr:shea-paths
*Part 1.* There are $2m$ ordered pairs of adjacent vertices. Let $(X_1, X_2)$ be uniform on them. Then $X_1$ has the value $v$ with the chance $\deg(v)/(2m)$, and so has $X_2$. Given $X_1$ and $X_2$, let $X_0$ be a uniform neighbour of $X_1$, and let $X_3$ be a uniform neighbour of $X_2$, such that $X_0$ depends only on $X_1$ and $X_3$ only on $X_2$. The pair $(X_1, X_0)$ has the value $(v, u)$ with the chance $\frac{\deg(v)}{2m} \cdot \frac1{\deg(v)} = \frac1{2m}$. So it is uniform on the $2m$ pairs, and so is $(X_2, X_3)$. Hence
$$ H(X_0 \mid X_1) = \log(2m) - H(X_1) , \qquad H(X_3 \mid X_2) = \log(2m) - H(X_2) . $$
The chain rule gives
$$ H(X_0, X_1, X_2, X_3) = H(X_1, X_2) + H(X_0 \mid X_1) + H(X_3 \mid X_2) = 3 \log(2m) - H(X_1) - H(X_2) . $$
Both $H(X_1)$ and $H(X_2)$ are at most $\log n$. The list $(X_0, \ldots, X_3)$ is a walk, so its entropy is at most the logarithm of the number of walks. This number is at least $\frac{(2m)^3}{n^2}$.

*Part 2.* Begin with a uniform adjacent pair $(X_0, X_1)$, and let each next vertex $X_{i+1}$ be a uniform neighbour of $X_i$, which depends only on $X_i$. By the calculation above each pair $(X_i, X_{i+1})$ is uniform on the $2m$ pairs. So the entropy of the walk is $k \log(2m) - H(X_1) - \cdots - H(X_{k-1})$, and there are at least $\frac{(2m)^k}{n^{k-1}}$ walks. If all degrees are $r$, then $2m = n r$, and the bound is $n r^k$. This is the number of walks: there are $n$ choices for $x_0$ and $r$ for each step.

*Part 3.* The vertices have the degrees $1, 2, 2, 1$. The number of walks with one step from each vertex is $1, 2, 2, 1$. With two steps it is $2, 3, 3, 2$, since we add the numbers of the neighbours, and with three steps $3, 5, 5, 3$. So there are 16 walks with 3 steps. The lower bound is $\frac{8 \cdot 27}{16} = 13.5$. A walk with 3 steps is a homomorphism from the path with three edges, and $\rho = 2$ by @ex:shea-covers. So the upper bound is $6^2 = 36$.
:::

::: solution exr:shea-kahn-weights
We use Gibbs' inequality in this form: if $r$ is a law and $w > 0$ are weights with the sum $W$, then $\sum_x r(x) \log \frac{w(x)}{r(x)} \le \log W$. It is @lem:entr-gibbs with the belief $\frac wW$. Equality holds exactly for $r = \frac wW$.

Let $Z = \sum_I \lambda^{|I|}$, and let $I$ have the law $\lambda^{|I|}/Z$. Then $H(I) = \log Z - \mathbb{E}|I| \log \lambda$. Let $A$, $B$, $N(v)$ and $q_v$ be as in the proof of @thm:shea-kahn. So
$$ \log Z = \left( H(I \cap A) + \mathbb{E}|I \cap A| \log \lambda \right) + \left( H(I \cap B \mid I \cap A) + \mathbb{E}|I \cap B| \log \lambda \right) . $$

*The second bracket.* It is at most a sum over $v \in B$, by subadditivity with a condition. If a neighbour of $v$ is in $I$, then $v$ adds 0. If not, let $p$ be the chance of $v \in I$ under the condition. Then $v$ adds $h(p) + p \log \lambda$, and this is at most $\log(1 + \lambda)$ by Gibbs' inequality with the weights $\lambda$ and 1. So the second bracket is at most $\sum_{v \in B} q_v \log(1 + \lambda)$.

*The first bracket.* Each $a \in A$ lies in exactly $d$ of the sets $N(v)$. So $\mathbb{E}|I \cap A| = \frac1d \sum_v \mathbb{E}|I \cap N(v)|$, and with Shearer's inequality the first bracket is at most
$$ \frac1d \sum_{v \in B} \left( H(I \cap N(v)) + \mathbb{E}|I \cap N(v)| \log \lambda \right) = \frac1d \sum_{v \in B} \sum_{T \subseteq N(v)} r_v(T) \log \frac{\lambda^{|T|}}{r_v(T)} , $$
where $r_v$ is the law of $I \cap N(v)$. Terms with $r_v(T) = 0$ are left out.

*Together.* We have $q_v = r_v(\emptyset)$. Move the term $q_v \log(1 + \lambda) = \frac1d q_v \log(1 + \lambda)^d$ into the sum over $T$. Then the empty set has the weight $(1 + \lambda)^d$ in place of $\lambda^0 = 1$, and the other sets keep $\lambda^{|T|}$. All $T \subseteq N(v)$ together have $\sum_T \lambda^{|T|} = (1 + \lambda)^d$. So the new weights have the sum $2 (1 + \lambda)^d - 1$. Gibbs' inequality gives
$$ \log Z \le \frac1d \cdot \frac N2 \log \left( 2 (1 + \lambda)^d - 1 \right) . $$

*Equality.* In $K_{d,d}$ an independent set is a subset of one side, so $Z = 2 (1 + \lambda)^d - 1$, which is the bound for $N = 2d$. Disjoint unions multiply both sides. So disjoint copies of $K_{d,d}$ give equality. For $\lambda = 1$ the inequality is @thm:shea-kahn.
:::

::: solution exr:shea-latin
*Part 1.* Suppose that the first $k$ rows are filled, with $0 \le k < n$. For the next row we need a bijection from the $n$ columns to the $n$ numbers, and a column may not get a number that it has already. In a column $k$ different numbers stand, so $n - k$ numbers are allowed. The bijections are the perfect matchings of a bipartite graph in which the $n$ vertices of one side have the degree $r = n - k$. By @thm:shea-bregman there are at most $(r!)^{n/r}$ of them, whatever the first rows are. Multiply over $k = 0, \ldots, n - 1$. For $n = 4$ the bound is $24 \cdot 6^{4/3} \cdot 2^2 \cdot 1 = 1047$, against 576.

*Part 2.* The integral of $\ln x$ gives $\ln r! \le r \ln r - r + \ln r + 1$, because $\ln 1 + \cdots + \ln (r-1) \le \int_1^r \ln x \, dx = r \ln r - r + 1$. So
$$ \frac{\ln L_n}{n^2} \le \frac1n \sum_{r=1}^n \frac{\ln r!}r \le \frac1n \sum_{r=1}^n \left( \ln r - 1 + \frac{\ln r + 1}r \right) . $$
The sum of $\ln r$ is $\ln n! \le n \ln n - n + \ln n + 1$. The sum of the fractions is at most $(1 + \ln n) \sum_r \frac1r \le (1 + \ln n)^2$. Together,
$$ \frac{\ln L_n}{n^2} \le \ln n - 2 + \delta_n , \qquad \delta_n = \frac{\ln n + 1 + (1 + \ln n)^2}n , $$
and $\delta_n \to 0$. In other words, $L_n \le \left( e^{\delta_n} \frac n{e^2} \right)^{n^2}$.
:::

::: solution exr:shea-zhao
*Part 1.* Every edge joins a copy $u_1$ and a copy $v_2$. So the graph is bipartite, and it has $2N$ vertices. The neighbours of $u_1$ are the $v_2$ with $uv$ an edge of $G$, and there are $d$ of them. The same holds for $u_2$.

*Part 2.* Take $P$ and $Q \setminus P$. Both are subsets of independent sets.

*Part 3.* Suppose that $u_1$ and $v_2$ are adjacent, with $u \in P'$ and $v \in Q'$. Then $uv$ is an edge of $G$, and $u, v \in W$. The sets $W_1$ and $W_2$ are independent, so $u$ and $v$ lie in different ones. If $u \in W_1$ and $v \in W_2$, the definitions give $u \in P$ and $v \in P$. If $u \in W_2$ and $v \in W_1$, they give $u \in Q$ and $v \in Q$. Both cases contradict the independence of $P$ or $Q$. So the copies form an independent set.

Now let this set be given. We know $P'$ and $Q'$, and $P' \cup Q' = P \cup Q = W$. So we know $W$, and with it the fixed split $W_1, W_2$. Then $P \cap W_1 = P' \cap W_1$ and $P \cap W_2 = Q' \cap W_2$ give $P$. In the same way $Q \cap W_1 = Q' \cap W_1$ and $Q \cap W_2 = P' \cap W_2$ give $Q$.

*Part 4.* By part 3 there is an injective map from the $i(G)^2$ pairs $(P, Q)$ to the independent sets of $G \times K_2$. With @thm:shea-kahn for the $2N$ vertices of $G \times K_2$,
$$ i(G)^2 \le i(G \times K_2) \le \left( 2^{d+1} - 1 \right)^{2N/(2d)} . $$
Take square roots. For example, $G = K_4$ has 5 independent sets, and $K_4 \times K_2$ is the cube with 35, and $25 \le 35$.
:::

::: solution exr:shea-cubic-list
Such a graph has $k$ vertices on each side with $k \le 6$, and $k \ge 3$. It is a table of $k \times k$ bits with three ones in each row and each column. Two tables belong to isomorphic graphs if one becomes the other by a new order of the rows and of the columns, and possibly an exchange of rows and columns. If the graph has several components, an exchange of the sides of one component is a further possibility. For $k \le 6$ only two copies of $K_{3,3}$ are not connected, and there the exchange changes nothing.

The function `Cubic` in `examples/P5/shearer` builds the tables row by row and keeps one table of each class. It finds

| vertices | classes | numbers of independent sets | bound |
| --- | --- | --- | --- |
| 6 | 1 | 15 | 15 |
| 8 | 1 | 35 | 36.99 |
| 10 | 2 | 84, 83 | 91.23 |
| 12 | 6 | 225, 207, 200, 199, 197, 196 | 225 |

The bound is $15^{N/6}$. It is attained for 6 vertices by $K_{3,3}$ and for 12 vertices by two copies of it. For 8 and 10 vertices no graph is a union of copies of $K_{3,3}$, and the largest numbers stay below the bound.
:::

::: solution exr:shea-lean-projections
Let `f` be the projection to the first two coordinates, and let `T` be the set of the pairs $(p, q)$ of points of $A$ with `f p = f q`. The steps `h1` and `h2` count $A$ and `T` by the fibres of `f`. The map in `h3` sends $((x, y, z), (x, y, z'))$ to $((x, z), (y, z'))$, and this determines all coordinates.

```lean
import Mathlib.Algebra.Order.Chebyshev
import Mathlib.Data.Finset.Prod
import Mathlib.Tactic

open Finset

theorem card_sq_le_projections {α β γ : Type*} [DecidableEq α] [DecidableEq β]
    [DecidableEq γ] (A : Finset (α × β × γ)) :
    A.card ^ 2 ≤ (A.image fun p => (p.1, p.2.1)).card *
      (A.image fun p => (p.1, p.2.2)).card *
      (A.image fun p => (p.2.1, p.2.2)).card := by
  let f : α × β × γ → α × β := fun p => (p.1, p.2.1)
  let T := (A ×ˢ A).filter fun t => f t.1 = f t.2
  have h1 : A.card = ∑ b ∈ A.image f, (A.filter fun p => f p = b).card :=
    card_eq_sum_card_image f A
  have h2 : ∑ b ∈ A.image f, (A.filter fun p => f p = b).card ^ 2 = T.card := by
    rw [card_eq_sum_card_fiberwise (f := fun t => f t.1) (t := A.image f)]
    · refine sum_congr rfl fun b _ => ?_
      rw [sq, ← card_product]
      congr 1
      ext ⟨p, q⟩
      simp only [T, mem_product, mem_filter]
      constructor
      · rintro ⟨⟨hp, h⟩, hq, h'⟩
        exact ⟨⟨⟨hp, hq⟩, h.trans h'.symm⟩, h⟩
      · rintro ⟨⟨⟨hp, hq⟩, h⟩, h'⟩
        exact ⟨⟨hp, h'⟩, hq, h.symm.trans h'⟩
    · intro t ht
      have ht' := mem_filter.1 (mem_coe.1 ht)
      exact mem_coe.2 (mem_image_of_mem f (mem_product.1 ht'.1).1)
  have h3 : T.card ≤ ((A.image fun p => (p.1, p.2.2)) ×ˢ
      (A.image fun p => (p.2.1, p.2.2))).card := by
    refine card_le_card_of_injOn
      (fun t => ((t.1.1, t.1.2.2), (t.2.2.1, t.2.2.2))) ?_ ?_
    · intro t ht
      have ht' := mem_product.1 (mem_filter.1 (mem_coe.1 ht)).1
      exact mem_coe.2 (mem_product.2
        ⟨mem_image_of_mem _ ht'.1, mem_image_of_mem _ ht'.2⟩)
    · rintro ⟨⟨x, y, z⟩, ⟨x₁, y₁, z₁⟩⟩ ht ⟨⟨u, v, w⟩, ⟨u₁, v₁, w₁⟩⟩ hs h
      have ht' := (mem_filter.1 (mem_coe.1 ht)).2
      have hs' := (mem_filter.1 (mem_coe.1 hs)).2
      simp only [f, Prod.mk.injEq] at ht' hs' h ⊢
      obtain ⟨⟨h1, h2⟩, h3, h4⟩ := h
      obtain ⟨a1, a2⟩ := ht'
      obtain ⟨b1, b2⟩ := hs'
      subst a1 a2 b1 b2 h1 h2 h3 h4
      simp
  calc A.card ^ 2
      = (∑ b ∈ A.image f, (A.filter fun p => f p = b).card) ^ 2 := by rw [← h1]
    _ ≤ (A.image f).card * ∑ b ∈ A.image f, (A.filter fun p => f p = b).card ^ 2 :=
        sq_sum_le_card_mul_sum_sq
    _ = (A.image f).card * T.card := by rw [h2]
    _ ≤ (A.image f).card * ((A.image fun p => (p.1, p.2.2)) ×ˢ
          (A.image fun p => (p.2.1, p.2.2))).card := Nat.mul_le_mul_left _ h3
    _ = _ := by rw [card_product, mul_assoc]
```
:::
