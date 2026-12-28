---
title: Solutions
---

## Check yourself

::: answer chk:sfin-opening

1. For $m = 1$ the exponents $2$ and $3$, for $m = 2$ the exponents $3$ and $7$, and for $m = 3$ none. The formula gives $m(3 - m) = 2, 2, 0$.
2. The products with $x_0, x_1, x_2, x_3$ are $s^6t^2 = x_1^2$, $s^5t^3 = x_0x_2$, $s^3t^5 = x_1x_3$ and $s^2t^6 = x_2^2$ on $C$. So each coordinate kills the class of $s^2t^2$ in $\bigoplus_m H^1(\mathcal{I}(m))$.
3. For $d = 3$ the space between two blocks has $d - 2 - m = 1 - m$ integers, if this is positive. For $m \geq 1$ there is no space. For $m = 0$ there is only one block, $\{0\}$. So all exponents from $0$ to $3m$ occur.
:::

::: answer chk:sfin-serre

1. For $\mathcal{O}(3) \oplus \mathcal{O}(-5)$ it is $m_0 = 3$: the group $H^2(\mathcal{O}(m - 5))$ is $0$ exactly if $m - 5 \geq -2$, and the other groups with $i > 0$ are $0$ for $m \geq 3$. For $\kappa(x)$ all groups with $i > 0$ are $0$ for each $m$. So each $m_0$ works, and there is no least one.
2. The kernel $\mathcal{K}$ of the map from $\mathcal{O}(-q)^r$ to $\mathcal{G}$ is coherent. And a submodule of a finite module is finite.
3. Each summand has finite dimension, and only finitely many summands with $m \geq 0$ are not $0$. For all $m \in \mathbb{Z}$ it is false: $H^n(\mathbb{P}^n_k, \mathcal{O}(m)) \neq 0$ for all $m \leq -n - 1$.
:::

::: answer chk:sfin-graded

1. The dimensions are $1, 2, 1, 1, 1$ for $m = 0, \dots, 4$ and $0$ for all other $m$. The sheaf is $0$, because $M$ is $0$ in all large degrees.
2. The target has dimension $2$ for each $m$. For $m \geq 1$ the map is onto, since for each of the points a form of degree $m$ is $0$ there and not at the other one. For $m \leq 0$ the dimension of $S_m$ is at most $1$, so it is not onto. $X$ is not projectively normal: a product of two linear forms can be in the ideal without its factors, so the ring is no domain.
3. It is $\mathbb{P}^1$ and so integral and normal. By the third part of @chk:sfin-opening the map $S_m \to H^0(\mathcal{O}(m))$ is onto for all $m \geq 0$. So part 2 of @prop:sfin-projectively-normal holds.
:::

::: answer chk:sfin-ample

1. It is used for $\mathcal{I}' = \mathcal{I}_Y \cap \mathcal{I}_P$ and for one $m \geq 1$, separately for each closed point $P$.
2. All of them. Such a scheme is finite over $k$ and therefore affine. So each quasi-coherent sheaf has $H^i = 0$ for $i > 0$, and the vanishing condition holds for each $\mathcal{L}$.
3. The two sheaves are $\mathcal{O}(ma, mb - 2)$ and $\mathcal{O}(ma - 2, mb)$. Let $a \geq 0$ and $b \leq 0$. Then the first one has $h^1 = (ma + 1)(1 - mb) > 0$ for all $m \geq 1$. In the same way $a \leq 0$ and $b \geq 0$ is impossible by the second one. If $a, b < 0$, then $h^2$ of both is positive for all $m \geq 2$. So $a, b > 0$.
:::

::: answer chk:sfin-proper

1. $\mathcal{G} = \mathcal{O}_Z$ satisfies (b): its support is $Z$, and its stalk at $\eta$ is $\kappa(\eta)$. So the lemma applies.
2. In a short exact sequence the numbers $h^0 - h^1$ are additive, by the long exact sequence and because $H^2 = 0$. So if two of them are $0$, then the third one is $0$. For $Z = \mathbb{P}^1_k$ the sheaf $\mathcal{O}(-1)$ satisfies (b). For a closed point $Z$ condition (b) fails: $\mathcal{G}$ would have support $Z$, so $h^0(\mathcal{G}) > 0$ and $h^1(\mathcal{G}) = 0$.
3. Chow's lemma. For $Z = X = \mathbb{A}^1_k$ it gives a scheme $Z'$ that is only quasi-projective over $k$. Then @thm:sfin-serre says nothing about $H^i(Z', \mathcal{L}^m)$. For example $Z' = \mathbb{A}^1_k$ has an infinite $H^0$.
:::

::: answer chk:sfin-euler

1. $\chi(\mathcal{I}(m)) = \binom{m+3}{3} - (4m + 1)$. For $m = 2$ it is $10 - 9 = 1$. Here $h^0(\mathcal{I}(2)) = 1$, and the other three numbers are $0$.
2. $\chi(\mathcal{O}) = (1 - g_1)(1 - g_2)$ by part 3 of @prop:sfin-euler. The product has dimension $2$, so $p_a = (1 - g_1)(1 - g_2) - 1 = g_1g_2 - g_1 - g_2$.
3. Let $p_d = \frac{(d-1)(d-2)}{2}$. If they do not meet, then $V_+(FG)$ is their disjoint union, and $p_a = p_d + p_e - 1$. But it is a plane curve of degree $d + e$, so $p_a = p_{d+e} = p_d + p_e + de - 1$. This is larger, since $de \geq 1$.
:::

::: answer chk:sfin-regularity

1. It is $3$. The sum is $m$-regular exactly if both summands are, and $\mathcal{O}(a)$ has the regularity $-a$.
2. $H^1(\mathcal{F}(-1))$, $H^2(\mathcal{F}(-2))$ and $H^3(\mathcal{F}(-3))$. By part 1 of the theorem $H^1(\mathcal{F}(r)) = 0$ for all $r \geq -1$.
3. It uses $H^2(\mathcal{I}(1)) = 0$ and $H^3(\mathcal{I}(0)) = 0$, the other two places of the diagonal $m = 3$.
:::

## Exercises

::: solution exr:sfin-not-finite
$H^0(\mathbb{A}^1_k, \mathcal{O}) = k[x]$ has infinite dimension. The scheme $U$ is the union of $D(x)$ and $D(y)$. By @thm:cech-compare $H^1(U, \mathcal{O}_U)$ is $k[x, y, x^{-1}, y^{-1}]$ modulo the sum of $k[x, y, x^{-1}]$ and $k[x, y, y^{-1}]$. The monomials $x^{-a}y^{-b}$ with $a, b \geq 1$ form a basis, so the dimension is infinite.

Finitely many elements of $H^1(U, \mathcal{O}_U)$ contain only finitely many monomials. So some power $x^N$ kills all of them, and then it kills the module that they generate. But $x^N \cdot x^{-N-1}y^{-1} = x^{-1}y^{-1} \neq 0$. So the module is not finite. The schemes $\mathbb{A}^1_k$ and $U$ are quasi-projective over $k$, but they are not closed in some $\mathbb{P}^n_k$.
:::

::: solution exr:sfin-skyscraper
*Part 1.* The higher groups are $0$ and $H^0 = \kappa(P)$. So $\chi = [\kappa(P) : k]$.

*Part 2.* The sequence $0 \to \mathcal{O}(-d) \to \mathcal{O} \to \mathcal{O}_Z \to 0$ gives $\chi(\mathcal{O}_Z) = 1 - (1 - d) = d$. For $d = 2$ we always get $2$. The form $x_0^2$ gives one point with the ring $k[u]/(u^2)$, and $x_0x_1$ gives two rational points. The form $x_0^2 + x_1^2$ over $\mathbb{R}$ gives one point with the residue field $\mathbb{C}$.
:::

::: solution exr:sfin-plane-curve
From $0 \to \mathcal{O}(m - d) \to \mathcal{O}(m) \to \mathcal{O}_C(m) \to 0$ and $H^1(\mathcal{O}(m)) = 0$ we get the exact sequence
$$ 0 \to H^1(\mathcal{O}_C(m)) \to H^2(\mathcal{O}(m - d)) \to H^2(\mathcal{O}(m)) \to 0 . $$
For $m \geq -2$ the last group is $0$. So $H^1(\mathcal{O}_C(m)) = 0$ exactly if $m - d \geq -2$. For $m \leq -3$ the dimensions $\binom{d-m-1}{2}$ and $\binom{-m-1}{2}$ are different, so $H^1(\mathcal{O}_C(m)) \neq 0$. Since $d - 2 \geq -1$, the condition is $m \geq d - 2$ in both cases.

The groups $H^2(\mathcal{O}_C(m))$ are $0$. So $\mathcal{O}_C$ is $m$-regular exactly if $H^1(\mathcal{O}_C(m - 1)) = 0$, which means $m \geq d - 1$.
:::

::: solution exr:sfin-disjoint-lines
$\chi(\mathcal{O}_X) = r\chi(\mathcal{O}_{\mathbb{P}^1}) = r$, and $X$ has dimension $1$. So $p_a(X) = 1 - r$. A plane curve of degree $r$ has $p_a = \frac{(r-1)(r-2)}{2}$. The two are equal if $(r - 1)(r - 2) + 2(r - 1) = r(r - 1) = 0$. So only $r = 1$ is possible.
:::

::: solution exr:sfin-regularity-basic
For $0 < i < n$ all $H^i(\mathcal{O}(a + m - i))$ are $0$. And $H^n(\mathcal{O}(a + m - n)) = 0$ exactly if $a + m - n \geq -n$. So $\operatorname{reg}\mathcal{O}(a) = -a$. For $\kappa(P)$ all higher groups are $0$, so the regularity is $-\infty$. For $\mathcal{O}_L$ only $H^1(L, \mathcal{O}(m - 1))$ matters, and it is $0$ exactly if $m \geq 0$. So the regularity is $0$. The sheaf $\mathcal{F}(a)$ is $m$-regular exactly if $\mathcal{F}$ is $(m + a)$-regular. So its regularity is $r - a$.
:::

::: solution exr:sfin-regularity-intersection
Let $X = V_+(F, G)$. Since $F, G$ is a regular sequence, we have the exact sequence
$$ 0 \to \mathcal{O}(-a - b) \to \mathcal{O}(-a) \oplus \mathcal{O}(-b) \to \mathcal{I}_X \to 0 . $$
The groups $H^1$ and $H^2$ of all $\mathcal{O}(t)$ are $0$. So $H^1(\mathcal{I}_X(t)) = 0$ for all $t$, and $H^2(\mathcal{I}_X(t))$ is the kernel of
$$ H^3(\mathcal{O}(t - a - b)) \to H^3(\mathcal{O}(t - a)) \oplus H^3(\mathcal{O}(t - b)) , $$
and $H^3(\mathcal{I}_X(t))$ is the cokernel. Let $m = a + b - 1$. For $t = m - 2$ the first group is $H^3(\mathcal{O}(-3)) = 0$. For $t = m - 3$ the target is $H^3(\mathcal{O}(b - 4)) \oplus H^3(\mathcal{O}(a - 4)) = 0$, since $a, b \geq 1$. So $\mathcal{I}_X$ is $m$-regular. For $t = a + b - 4$ the first group is $H^3(\mathcal{O}(-4)) \cong k$ and the target is $0$. So $H^2(\mathcal{I}_X(a + b - 4)) \neq 0$, and $\mathcal{I}_X$ is not $(a + b - 2)$-regular.

For $a = 1$ the scheme $X$ is a curve of degree $b$ in a plane, and the regularity is $b$. The ideal $(F, G)$ of $X$ is saturated by part 1 of @thm:cpsp-intersection, and its generators have the degrees $a$ and $b$. For $a, b \geq 2$ the regularity is larger than both degrees.
:::

::: solution exr:sfin-punctured-cone
*Part 1.* $U$ is separated, and it is covered by the affine sets $D(x_0), \dots, D(x_n)$. The ring of an intersection $D(x_J)$ is the graded ring $T_{x_J}$. Its part of degree $m$ is the space of the sections of $\mathcal{O}_X(m)$ over the set where all $x_j$ with $j \in J$ are not $0$. The restriction maps keep the degree. So the Čech complex of $\mathcal{O}_U$ is the direct sum of the Čech complexes of the sheaves $\mathcal{O}_X(m)$. Now use @thm:cech-compare for $U$ and for $X$.

*Part 2.* For $m < 0$ we have $H^0(\mathcal{O}_C(m)) = 0$. For $m \geq 0$ the part of degree $m$ of $H^0(U, \mathcal{O}_U)/T$ is the cokernel of $S_m \to H^0(\mathcal{O}_C(m))$. By Section 4.1 it is $0$ for $m \neq 1$ and has the basis $s^2t^2$ for $m = 1$. So the dimension is $1$, and $s^2t^2$ generates the module.

*Part 3.* No. In suitable coordinates $T = k[x_0]$ and $H^0(U, \mathcal{O}_U) = k[x_0, x_0^{-1}]$. Finitely many elements have a common bound for the negative exponents.
:::

::: solution exr:sfin-five-points
*Part 1.* Let $Q_1, \dots, Q_4$ be the other points and $\ell_{ij}$ a linear form of the line through $Q_i$ and $Q_j$. The products $\ell_{12}\ell_{34}$, $\ell_{13}\ell_{24}$ and $\ell_{14}\ell_{23}$ are $0$ at all $Q_i$. Assume that the first two are $0$ at $P$. Then $P$ lies on a line with an index pair from $\{12, 34\}$ and on a line with a pair from $\{13, 24\}$. The two pairs have one index in common, say $j$. Both lines contain $P$ and $Q_j$, so they are equal. This line contains $P$ and three of the points $Q_i$, which is excluded. So one of the first two products works.

*Part 2.* As in Section 4.1, $h^1(\mathcal{I}(m)) = 5 - \rho_m$ with the rank $\rho_m$ of the evaluation $S_m \to H^0(\mathcal{O}_\Gamma(m)) \cong k^5$. For $m = 2$ the rank is $5$ by part 1. For $m \geq 2$ it is $5$ too: multiply the product for $P$ by a power of a coordinate that is not $0$ at $P$. For $m = 1$ the rank is $3$, since the points do not lie on a line. So the values are
$$ h^1(\mathcal{I}(m)) = 5 \ (m < 0) , \quad 4 \ (m = 0) , \quad 2 \ (m = 1) , \quad 0 \ (m \geq 2) . $$
We have $H^2(\mathcal{I}(m)) \cong H^2(\mathcal{O}(m))$, because $\Gamma$ has dimension $0$. This is $0$ for $m \geq -2$. So $\operatorname{reg}\mathcal{I} = 3$.

*Part 3.* Among four of the points there are two of the first three. The lines through two of the first three points are $x_2 = 0$, $x_1 = 0$ and $x_0 = 0$. The line $x_2 = 0$ contains one more point, $(1 : 1 : 0)$. The other two contain no more points. So no line contains four of them.

*Part 4.* The restrictions of the forms of degree $2$ to a line form a space of dimension $3$. So the evaluation at four points of the line has rank at most $3$, and at all five points at most $4$.
:::

::: solution exr:sfin-projections
*Part 1.* Let $E = \{0, \dots, d\} \setminus \{a\}$ and $u = t/s$. The set $E$ contains $0, 1, d - 1, d$. On the chart where the coordinate with the exponent $0$ is not $0$, the ring map onto $k[u]$ hits $u$, by the exponent $1$. On the chart of the exponent $d$ it hits $u^{-1}$, by $d - 1$. For $e \in E$ with $0 < e < d$ the inverse image of the chart has the ring $k[u, u^{-1}]$. The image of the ring map is spanned by the $u^j$ with $j$ in the set of all sums of the numbers $e' - e$, $e' \in E$. This set contains positive and negative numbers, so it is a subgroup of $\mathbb{Z}$. It contains $-e$ and $1 - e$, so it is $\mathbb{Z}$. Hence the map is a closed immersion.

*Part 2.* We have $\mathcal{O}_C(m) \cong \mathcal{O}_{\mathbb{P}^1}(dm)$. For $m < 0$ it has no sections, and for $m = 0$ only the constants, so $h^1(\mathcal{I}_C(m)) = 0$. For $m = 1$ the monomial $s^{d-a}t^a$ is missing, and nothing else. Let $m = 2$ and $0 \leq e \leq 2d$. By the symmetry $e \mapsto 2d - e$ we may assume $e \leq d$. We have $0 = 0 + 0$ and $1 = 0 + 1$. For $2 \leq e \leq d$ there are at least two unordered pairs in $\{0, \dots, d\}$ with the sum $e$, and only one of them can contain $a$. So all $e$ occur. If $m$ numbers of $E$ give all sums up to $dm$, then one more number $0$ or $d$ gives all sums up to $d(m + 1)$. So $h^1(\mathcal{I}_C(m)) = 0$ for all $m \geq 2$. By @prop:sfin-projectively-normal $C$ is not projectively normal.

*Part 3.* Since $h^1(\mathcal{I}_C(1)) \neq 0$, the sheaf $\mathcal{I}_C$ is not $2$-regular. It is $3$-regular: $H^1(\mathcal{I}_C(2)) = 0$, and $H^2(\mathcal{I}_C(1)) \cong H^1(\mathbb{P}^1, \mathcal{O}(d)) = 0$. For $i \geq 3$ the group $H^i(\mathcal{I}_C(3 - i)) \cong H^i(\mathcal{O}(3 - i))$ is $0$, since $3 - i \geq 3 - (d - 1) > -d$. So $\operatorname{reg}\mathcal{I}_C = 3$ for all $d$. The curve $C_d$ has the same degree, but it is a projection to $\mathbb{P}^3$, and its regularity $d - 1$ grows with $d$.
:::

::: solution exr:sfin-euler-tensor
*Part 1.* The support is a finite set of closed points. So $\mathcal{F}$ is the direct sum of its stalks at these points, as skyscraper sheaves. Near each of the points $\mathcal{E} \cong \mathcal{O}^r$. So $\mathcal{F} \otimes \mathcal{E} \cong \mathcal{F}^r$. The higher groups of $\mathcal{F}$ are $0$, and $\chi(\mathcal{F}^r) = r \cdot h^0(\mathcal{F})$.

*Part 2.* In local coordinates the morphism is multiplication by a function. At the generic point the function is not $0$, because the morphism is not $0$ and $X$ is integral. So it is not $0$ in any local ring, and these are domains. Hence the morphism is injective, and its cokernel $\mathcal{T}$ is $0$ at the generic point. So $\mathcal{T}$ has finite support. The sequence $0 \to \mathcal{L} \otimes \mathcal{E} \to \mathcal{M} \otimes \mathcal{E} \to \mathcal{T} \otimes \mathcal{E} \to 0$ is exact. So the difference is $\chi(\mathcal{T} \otimes \mathcal{E}) = r\chi(\mathcal{T}) = r(\chi(\mathcal{M}) - \chi(\mathcal{L}))$.

*Part 3.* No. Let $P$ be a rational point, $\mathcal{F} = \kappa(P)$ and $\mathcal{E} = \mathcal{O}^r \oplus \kappa(P)$. Then $\mathcal{F} \otimes \mathcal{E} = \kappa(P)^{r+1}$ has $\chi = r + 1$.
:::

::: solution exr:sfin-global-functions
*Part 1.* By @cor:sfin-functions $B$ has finite dimension over $k$, and $B \neq 0$. So $B$ is a product of finitely many local rings. A local ring has only the idempotents $0$ and $1$, and a product of two or more nonzero rings has others. The idempotents of $B$ correspond to the open and closed subsets of $X$: a set $W$ gives the function that is $1$ on $W$ and $0$ outside. So $B$ is local exactly if $X$ is connected.

*Part 2.* Let $r = [B : k]$. By @thm:cech-flat-base-change $H^0(X_{\bar{k}}, \mathcal{O}) \cong B \otimes_k \bar{k}$. This is $\bar{k}^r$, because $B$ is separable over $k$. Let $Y_1, \dots, Y_q$ be the connected components of $X_{\bar{k}}$. Then $\bar{k}^r$ is the product of the $q$ rings $H^0(Y_j, \mathcal{O})$. Each of them is local by part 1. A product of $r$ fields is a product of $q$ local rings only for $q = r$.

*Part 3.* For $\mathbb{P}^1_{\mathbb{C}}$ we get $B = \mathbb{C}$. Over $\mathbb{C}$ it becomes the disjoint union of two copies of $\mathbb{P}^1_{\mathbb{C}}$. The curve $X$ is a plane curve, so $B = \mathbb{R}$ by @prop:cpsp-hypersurface. It is integral, because $x_0^2 + x_1^2$ is irreducible over $\mathbb{R}$. Over $\mathbb{C}$ it is the union of the two lines $x_0 = \pm ix_1$. They meet in $(0 : 0 : 1)$, so $X_{\mathbb{C}}$ is connected but not irreducible. The function $x_0/x_1$ on $X$ has the square $-1$, but it is not defined at this point.
:::

::: solution exr:sfin-monomial-curves
*Part 1.* Let $N_0$ be the set of all sums of numbers from $\{a, b, d\}$ and $N_1$ the same for $\{d - b, d - a, d\}$, with $0$ in both. The charts $x_0 \neq 0$ and $x_3 \neq 0$ cover $C$. On their intersection the ring is spanned by all $u^e$ with $e \in \mathbb{Z}$, because $a, b, d$ have no common divisor. On the first chart $x_0^m$ generates $\mathcal{O}_C(m)$, and on the second one $x_3^m$. So $s^{md-e}t^e$ is a section on the first chart exactly if $e \in N_0$, and on the second one exactly if $md - e \in N_1$. By the Čech complex $h^0(\mathcal{O}_C(m))$ is the number of the $e$ with both conditions, and $h^1(\mathcal{O}_C(m))$ is the number of the $e$ with neither condition.

*Part 2.* The rank of $S_m \to H^0(\mathcal{O}_C(m))$ is the number of the sums of $m$ numbers from $\{0, a, b, d\}$. So $h^1(\mathcal{I}_C(m))$ is a difference of two counts. For $m = 0$ only $e = 0$ satisfies both conditions, so $p_a = h^1(\mathcal{O}_C)$. This is the number of the positive integers that are not in $N_0$, plus the number of those not in $N_1$. The exchange of $s$ and $t$ replaces $(a, b)$ by $(d - b, d - a)$. The program `examples/G14/regularity` gives this table, with one curve from each such pair. For $m \leq 0$ and $m \geq 4$ all $h^1(\mathcal{I}_C(m))$ are $0$.

| exponents | $p_a$ | $h^1(\mathcal{I}_C(m))$ for $m = 1, 2, 3$ | $h^1(\mathcal{O}_C(1))$ | $\operatorname{reg}\mathcal{I}_C$ |
| --- | --- | --- | --- | --- |
| $0, 1, 2, 5$ | $2$ | $0, 0, 0$ | $0$ | $3$ |
| $0, 1, 3, 5$ | $2$ | $0, 0, 0$ | $0$ | $3$ |
| $0, 1, 4, 5$ | $0$ | $2, 2, 0$ | $0$ | $4$ |
| $0, 2, 3, 5$ | $2$ | $0, 0, 0$ | $0$ | $3$ |
| $0, 1, 2, 6$ | $4$ | $0, 0, 0$ | $1$ | $4$ |
| $0, 1, 3, 6$ | $4$ | $0, 0, 0$ | $1$ | $4$ |
| $0, 1, 4, 6$ | $2$ | $1, 1, 0$ | $0$ | $4$ |
| $0, 1, 5, 6$ | $0$ | $3, 4, 3$ | $0$ | $5$ |
| $0, 2, 3, 6$ | $4$ | $0, 0, 0$ | $1$ | $4$ |

We check one row by hand. For $0, 1, 4, 6$ all $e \geq 0$ are in $N_0$, and $N_1 = \{0, 2, 4, 5, 6, \dots\}$. For $m = 2$ the sections are the $e \leq 12$ with $12 - e \in N_1$, which are $11$ numbers. The sums of two exponents are $0, 1, 2, 4, 5, 6, 7, 8, 10, 12$. So one class is missing, with $e = 3$.

*Part 3.* The six curves with $p_a = 2$ and $d = 5$ or $p_a = 4$ and $d = 6$ in the table have no gaps. For them $H^2(\mathcal{I}_C(m - 2)) \cong H^1(\mathcal{O}_C(m - 2))$ decides. For $d = 5$ it is not $0$ for $m = 2$, and for $d = 6$ it is not $0$ for $m = 3$. For the other three curves the last gap in $H^1(\mathcal{I}_C(m))$ decides. If $m$ is the last degree with a gap, then the regularity is $m + 2$.
:::

::: solution exr:sfin-ample-descends
*Part 1.* Assume that $\mathcal{L}$ is not ample. By @cor:sfin-ample-reduced $\mathcal{L}|_{X_{\mathrm{red}}}$ is not ample. So among the closed subsets $W$ of $X$ for which $\mathcal{L}|_W$ is not ample, with the reduced structure on $W$, there is a minimal one. We replace $X$ by $W$ and $X'$ by $X' \times_X W$. This is a closed subscheme of $X'$, so the pullback of $\mathcal{L}$ to it is ample (@lem:lbd-ample-rules), and it is finite and surjective over $W$. Now let $Z$ be a closed subscheme of $X$ whose underlying set is smaller. Then $\mathcal{L}|_{Z_{\mathrm{red}}}$ is ample, and $\mathcal{L}|_Z$ is ample by @cor:sfin-ample-reduced. By the same corollary $X$ has only one component, so it is integral.

Let $\eta$ be the generic point of $X$ and $x' \in X'$ a point over $\eta$. Let $X''$ be the closure of $x'$ with the reduced structure. The image of $X''$ in $X$ is closed and contains $\eta$, so it is $X$. We replace $X'$ by the integral scheme $X''$.

*Part 2.* Let $\mathcal{M} = f_\ast\mathcal{O}_{X'}$. It is coherent, and $\mathcal{M}_\eta = K(X')$, as in @exr:cech-chevalley. So $\mathcal{M}_\eta$ and $\mathcal{I}^{\oplus r}_\eta = K(X)^r$ are isomorphic vector spaces over $K(X)$. An isomorphism between them is the stalk of an isomorphism $\varphi_V : \mathcal{M}|_V \to \mathcal{I}^{\oplus r}|_V$ on some open $V \ni \eta$. Its graph is a coherent submodule of $(\mathcal{M} \oplus \mathcal{I}^{\oplus r})|_V$. By @prop:qcoh-extend-coherent it extends to a coherent $\mathcal{H} \subseteq \mathcal{M} \oplus \mathcal{I}^{\oplus r}$.

The kernel of the projection $\mathcal{H} \to \mathcal{M}$ is a submodule of $\mathcal{I}^{\oplus r} \subseteq \mathcal{O}_X^r$, and its stalk at $\eta$ is $0$. Since $X$ is integral, the kernel is $0$. So $\mathcal{H}$ is isomorphic to a coherent $\mathcal{M}_1 \subseteq \mathcal{M}$ with $\mathcal{M}_1|_V = \mathcal{M}|_V$, and the other projection gives a morphism $\psi : \mathcal{M}_1 \to \mathcal{I}^{\oplus r}$ with $\psi|_V = \varphi_V$. Let $\mathcal{J}$ be the ideal sheaf of $X \setminus V$. The support of $\mathcal{M}/\mathcal{M}_1$ is contained in $X \setminus V$, so $\mathcal{J}^N$ kills this quotient for some $N$. Hence $\mathcal{J}^N\mathcal{M} \subseteq \mathcal{M}_1$. Now $\mathcal{J}^N\mathcal{M}$ is an ideal of the sheaf of rings $f_\ast\mathcal{O}_{X'}$. So it is $f_\ast\mathcal{G}$ for the ideal sheaf $\mathcal{G} = \mathcal{J}^N\mathcal{O}_{X'}$ on $X'$. Let $\varphi$ be the restriction of $\psi$ to $f_\ast\mathcal{G}$. At $\eta$ it is $\varphi_V$, since $\mathcal{J}_\eta = \mathcal{O}_{X, \eta}$.

*Part 3.* Let $\mathcal{K}$, $\mathcal{B}$ and $\mathcal{Q}$ be the kernel, the image and the cokernel of $\varphi$. The coherent sheaves $\mathcal{K}$ and $\mathcal{Q}$ are $0$ at $\eta$. So each of them is the direct image of a coherent sheaf on a closed subscheme $Z$ whose underlying set is not $X$. By part 1 $\mathcal{L}|_Z$ is ample. As in the proof of @cor:sfin-ample-reduced we get $H^i(X, \mathcal{K} \otimes \mathcal{L}^m) = H^i(X, \mathcal{Q} \otimes \mathcal{L}^m) = 0$ for $i > 0$ and all large $m$. By @prop:cech-projection and @cor:cech-affine-morphism
$$ H^i(X, f_\ast\mathcal{G} \otimes \mathcal{L}^m) \cong H^i(X', \mathcal{G} \otimes f^\ast\mathcal{L}^m) , $$
and this is $0$ for $i > 0$ and large $m$ by @thm:sfin-ample. The sequence $0 \to \mathcal{K} \to f_\ast\mathcal{G} \to \mathcal{B} \to 0$ shows $H^1(X, \mathcal{B} \otimes \mathcal{L}^m) = 0$, because this group stands between $H^1$ of the second sheaf and $H^2$ of the first one. The sequence $0 \to \mathcal{B} \to \mathcal{I}^{\oplus r} \to \mathcal{Q} \to 0$ then shows $H^1(X, \mathcal{I}^{\oplus r} \otimes \mathcal{L}^m) = 0$. Since $r \geq 1$, also $H^1(X, \mathcal{I} \otimes \mathcal{L}^m) = 0$ for all large $m$. For $\mathcal{I} = 0$ this is trivial. So $\mathcal{L}$ is ample by part 3 of @thm:sfin-ample. This contradicts the choice of $X$, and the original $\mathcal{L}$ is ample.
:::

::: solution exr:sfin-quasi-coherent
*Part 1.* On an affine open set $\mathcal{F}$ is given by a direct sum of modules, so it is quasi-coherent. The Čech complex of $\mathcal{F}(m)$ for the standard cover is the direct sum of the complexes of the $\mathcal{O}(m - a)$. So $H^n(\mathcal{F}(m)) = \bigoplus_{a \geq 0}H^n(\mathcal{O}(m - a))$. The summands with $a \geq m + n + 1$ are not $0$. The proof of @thm:sfin-serre uses a surjective map from a finite sum $\mathcal{O}(-q)^r$ to the sheaf. Such a map does not exist here. Otherwise the stalk of $\mathcal{F}$ at the generic point of $\mathbb{P}^n_k$ has finite dimension over the function field of $\mathbb{P}^n_k$. But each summand $\mathcal{O}(-a)$ has a stalk of dimension $1$ there, so the stalk of $\mathcal{F}$ has infinite dimension.

*Part 2.* Let $\eta$ be the generic point and $V$ a nonempty affine open set. There are finitely many sections $s_1, \dots, s_r \in \mathcal{F}(V)$ that span $\mathcal{F}_\eta$. By @prop:qcoh-extend-coherent there is a coherent $\mathcal{E} \subseteq \mathcal{F}$ for which $\mathcal{E}|_V$ is the submodule generated by $s_1, \dots, s_r$. Let $\mathcal{T} = \mathcal{F}/\mathcal{E}$, so $\mathcal{T}_\eta = 0$. By @thm:sfin-serre $H^1(\mathcal{E}(m)) = 0$ for all large $m$. It is enough to show $H^1(\mathcal{T}(m)) = 0$ for all $m$.

A class in $H^1(\mathcal{T}(m))$ is given by a section $c$ of $\mathcal{T}(m)$ over $U_0 \cap U_1$. By @prop:qcoh-extend-coherent there is a coherent $\mathcal{T}' \subseteq \mathcal{T}(m)$ whose restriction to $U_0 \cap U_1$ is the submodule generated by $c$. The stalk of $\mathcal{T}'$ at $\eta$ is $0$, so $\mathcal{T}'$ has finite support and $H^1(\mathcal{T}') = 0$. So $c$ is a difference of sections of $\mathcal{T}'$ over $U_1$ and $U_0$, and its class is $0$.

*Part 3.* Let $L \subset \mathbb{P}^2_k$ be a line and $\mathcal{F} = \bigoplus_{a \geq 0}\mathcal{O}_L(-a)$. The stalk at the generic point of $\mathbb{P}^2_k$ is $0$. By part 1 for $L \cong \mathbb{P}^1_k$ we have $H^1(\mathcal{F}(m)) \neq 0$ for all $m$.
:::

::: solution exr:sfin-general-line
*Part 1.* For each $t$ the sequence $0 \to \mathcal{F}(t - 1) \to \mathcal{F}(t) \to \mathcal{F}|_H(t) \to 0$ is exact. For $i > 0$ the group $H^i(\mathcal{F}|_H(m - i))$ stands between $H^i(\mathcal{F}(m - i))$ and $H^{i+1}(\mathcal{F}(m - (i + 1)))$. Both are $0$. So $\mathcal{F}|_H$ is $m$-regular.

On each piece $x_j \neq 0$ the sheaf $\mathcal{F}$ is given by a finite module over a Noetherian ring. This module has finitely many associated primes (@prop:pdec-ass-finite), and an element outside all of them is no zero divisor on the module. So there are finitely many points of $\mathbb{P}^n_k$ such that each $h$ that is not $0$ at these points works. The linear forms that are $0$ at one given point form a proper subspace of $S_1$. Over an infinite field $S_1$ is not the union of finitely many proper subspaces.

*Part 2.* $H^1(\mathcal{I}(-1))$ is the cokernel of $0 = S_{-1} \to H^0(\mathcal{O}_\Gamma(-1))$, so its dimension is $r \geq 1$. Hence $\mathcal{I}$ is not $0$-regular. For $P \in \Gamma$ choose for each other point of $\Gamma$ a linear form that is $0$ there and not at $P$. The product of these $r - 1$ forms shows that $S_{r-1} \to H^0(\mathcal{O}_\Gamma(r - 1))$ is onto. So $H^1(\mathcal{I}(r - 1)) = 0$. And $H^2(\mathcal{I}(r - 2)) \cong H^2(\mathcal{O}(r - 2)) = 0$. So $\mathcal{I}$ is $r$-regular. If $L$ does not meet $\Gamma$, then $\mathcal{I} = \mathcal{O}$ near $L$ and $\mathcal{I}|_L = \mathcal{O}_L$. This has regularity $0$ by @exr:sfin-regularity-basic.

*Part 3.* The local rings of $\mathbb{P}^2_k$ are domains, and $\mathcal{I} \subseteq \mathcal{O}$. So multiplication by a nonzero form is injective on $\mathcal{I}$, and part 1 applies to each line. Let $m = \operatorname{reg}\mathcal{I}$. The sheaf $\mathcal{I}|_L$ is $m$-regular. Its image in $\mathcal{O}_L$ is the ideal sheaf of the $c$ points of $\Gamma \cap L$, which is $\mathcal{O}_L(-c)$. On $L$ all groups $H^2$ are $0$, so $H^1(\mathcal{I}|_L(m - 1)) \to H^1(\mathcal{O}_L(m - 1 - c))$ is onto. Hence the last group is $0$, and $m \geq c$. If all points lie on one line, then $c = r$, and $\operatorname{reg}\mathcal{I} = r$ by part 2.
:::

::: solution exr:sfin-class-group
*Part 1.* Let $G'$ be the subgroup that the classes $[\mathcal{O}_Z]$ generate, and let $\mathcal{C}$ be the class of all $\mathcal{F}$ with $[\mathcal{F}] \in G'$. The sequence of three zero sheaves gives $[0] = 0$. If two of the classes in $[\mathcal{F}] = [\mathcal{F}'] + [\mathcal{F}'']$ lie in $G'$, then so does the third. So $\mathcal{C}$ satisfies (a) of @lem:sfin-devissage, and (b) holds with $\mathcal{G} = \mathcal{O}_Z$. So $\mathcal{C}$ contains all coherent sheaves.

*Part 2.* The stalk at the generic point $\eta$ is an exact functor, and dimensions of vector spaces are additive. So $\dim\mathcal{F}_\eta$ defines a homomorphism, and $[\mathcal{O}_X]$ goes to $1$. For $Z \neq X$ the stalk of $\mathcal{O}_Z$ at $\eta$ is $0$. By part 1 each element is $a[\mathcal{O}_X] + \sum a_Z[\mathcal{O}_Z]$ with $Z \neq X$ in the sum. Its image is $a$. So it lies in the kernel exactly if $a = 0$.

*Part 3.* The integral closed subschemes other than $\operatorname{Spec}\mathbb{Z}$ are the $\operatorname{Spec}\mathbb{F}_p$. The sequence $0 \to \mathbb{Z} \xrightarrow{p} \mathbb{Z} \to \mathbb{F}_p \to 0$ gives $[\mathbb{F}_p] = [\mathbb{Z}] - [\mathbb{Z}] = 0$. So the kernel of the rank is $0$.

*Part 4.* The ideal sheaf of $Q$ is $\mathcal{O}(-1)$, and $\kappa(Q) \otimes \mathcal{O}(j) \cong \kappa(Q)$. So $[\mathcal{O}(j)] - [\mathcal{O}(j - 1)] = [\kappa(Q)]$ for all $j \in \mathbb{Z}$, and $[\mathcal{O}(m)] = [\mathcal{O}] + m[\kappa(Q)]$. A closed point $P$ is $V_+(F)$ for a form $F$ of some degree $e$. So $[\kappa(P)] = [\mathcal{O}] - [\mathcal{O}(-e)] = e[\kappa(Q)]$. By part 1 the classes $[\mathcal{O}]$ and $[\kappa(Q)]$ generate the group. The homomorphism (rank, $\chi$) sends them to $(1, 1)$ and $(0, 1)$, which is a basis of $\mathbb{Z}^2$. So it is an isomorphism.
:::

::: solution exr:sfin-low-degree
This exercise is ours. Let $h$ be a linear form of $H$, and let $\mathcal{I}_\Gamma$ be the ideal sheaf of $\Gamma$ in $H \cong \mathbb{P}^2_k$. The form $h$ is no zero divisor on $\mathcal{O}_C$, since $C$ is integral and not in $H$. So
$$ 0 \to \mathcal{I}(m - 1) \xrightarrow{h} \mathcal{I}(m) \to \mathcal{I}_\Gamma(m) \to 0 $$
is exact for all $m$.

*The points.* We have $h^1(\mathcal{I}_\Gamma(0)) = d - 1$ and $h^1(\mathcal{I}_\Gamma(1)) = d - 3$, because the points do not lie on a line. For $m \geq 2$ we have $h^1(\mathcal{I}_\Gamma(m)) = 0$. For $d = 5$ this is @exr:sfin-five-points. For $d = 4$ and $P \in \Gamma$ a line through two of the other points and a line through the third one, not through $P$, give a conic that avoids $P$. For $d = 3$ take the line through the two other points and any line that does not contain $P$. And $H^2(\mathcal{I}_\Gamma(m)) \cong H^2(\mathcal{O}_H(m)) = 0$ for $m \geq -2$. So $\mathcal{I}_\Gamma$ is $3$-regular.

*Part 1.* For $i = 3$ the group $H^3(\mathcal{I}(d - 4)) \cong H^3(\mathcal{O}(d - 4))$ is $0$. For $i = 2$ the map $H^2(\mathcal{I}(t)) \to H^2(\mathcal{I}(t + 1))$ is injective if $H^1(\mathcal{I}_\Gamma(t + 1)) = 0$. This holds for all $t \geq 1$, and for $d = 3$ also for $t = 0$. So it holds for all $t \geq d - 3$. For large $t$ the groups are $0$, so $H^2(\mathcal{I}(d - 3)) = 0$. Only the group for $i = 1$ is left, and its dimension is $a_{d-2}$.

By @cor:sfin-functions $H^0(\mathcal{O}_C) = k$, so $a_0 = 0$. The sequence gives $a_1 \leq a_0 + h^1(\mathcal{I}_\Gamma(1)) = d - 3$. For $m \geq 2$ it shows that $H^1(\mathcal{I}(m - 1)) \to H^1(\mathcal{I}(m))$ is onto. So $a_{m-1} \geq a_m$. If they are equal, then this map is injective too, and $H^0(\mathcal{I}(m)) \to H^0(\mathcal{I}_\Gamma(m))$ is onto.

*Part 2.* For $d = 3$ we have $a_1 = 0$. Let $d = 4$. Then $a_1 \leq 1$. Assume $a_2 = 1$, so $a_1 = 1$, and $H^0(\mathcal{I}(2)) \to H^0(\mathcal{I}_\Gamma(2))$ is onto. Let $\ell_{ij}$ be the linear forms of the lines through two points of $\Gamma$, and $q_1 = \ell_{12}\ell_{34}$, $q_2 = \ell_{13}\ell_{24}$. No three of the points lie on a line, so these four lines are different, and $q_1, q_2$ have no common factor. The scheme $V_+(q_1, q_2)$ has length $4$ and contains $\Gamma$, so it is $\Gamma$. This gives the exact sequence $0 \to \mathcal{O}_H(-4) \to \mathcal{O}_H(-2)^2 \to \mathcal{I}_\Gamma \to 0$. The groups $H^1(\mathcal{O}_H(m - 4))$ are $0$. So for each $m \geq 2$ the space $H^0(\mathcal{I}_\Gamma(m))$ is spanned by products of $q_1$ and $q_2$ with forms of degree $m - 2$. All these products lift to $H^0(\mathcal{I}(m))$. So all maps $H^1(\mathcal{I}(m - 1)) \to H^1(\mathcal{I}(m))$ with $m \geq 2$ are isomorphisms, and $a_m = 1$ for all $m \geq 1$. This contradicts @thm:sfin-serre. So $a_2 = 0$.

*Part 3, the complete intersection.* Let $d = 5$, so $a_1 \leq 2$. Let $m \geq 3$ and $a_{m-1} = a_m$. Then $H^0(\mathcal{I}(m)) \to H^0(\mathcal{I}_\Gamma(m))$ is onto. Since $\mathcal{I}_\Gamma$ is $3$-regular, part 2 of @thm:sfin-mumford shows that the sections of $\mathcal{I}_\Gamma(q)$ for $q \geq m$ are sums of products of those of $\mathcal{I}_\Gamma(m)$ with forms. As before all maps from degree $m - 1$ on are isomorphisms, and $a_{m-1} = 0$. So for $m \geq 3$ either $a_{m-1} = 0$ or $a_m < a_{m-1}$. Now let $a_3 \neq 0$. Then $a_1 = a_2 = 2$ and $a_3 = 1$.

From $a_1 = a_2$ the map $H^0(\mathcal{I}(2)) \to H^0(\mathcal{I}_\Gamma(2))$ is onto. Its kernel $H^0(\mathcal{I}(1))$ is $0$, since $C$ is not in a plane. The target has dimension $6 - 5 = 1$. So there is one quadric $Q$ that contains $C$, up to a factor. Its restriction $D = Q|_H$ is not $0$, for otherwise $Q$ is a product of linear forms and $C$ is in a plane. If $D$ is a product of two linear forms, then three of the five points lie on a line. So $D$ is irreducible, and $Q$ is irreducible too. In the sequence for $m = 3$ we have $h^1(\mathcal{I}_\Gamma(3)) = 0$ and $h^0(\mathcal{I}_\Gamma(3)) = 10 - 5 = 5$. So
$$ h^0(\mathcal{I}(3)) = h^0(\mathcal{I}(2)) + h^0(\mathcal{I}_\Gamma(3)) - a_2 + a_3 = 1 + 5 - 2 + 1 = 5 . $$
The products of $Q$ with linear forms have dimension $4$. So there is a cubic $F \supset C$ that is no multiple of $Q$, and $X = V_+(Q, F)$ is a complete intersection of type $(2, 3)$ that contains $C$.

*The scheme $X \cap H$ is finite of length $6$.* It is $V_+(D, F|_H)$ in $H$, and $D$ is irreducible. So we need that $F|_H$ is no multiple of $D$. Assume $F|_H = D\ell$. Lift $\ell$ to a linear form on $\mathbb{P}^3$. Then $F - Q\ell = hq$ for a quadric $q$. The curve $C$ is integral and not in $H$, so $q$ is $0$ on $C$, and $q$ is a multiple of $Q$. Then $F$ is a multiple of $Q$, a contradiction. The length is $2 \cdot 3 = 6$.

*The ideal sheaf of $C$ in $X$.* Let $\mathcal{J}$ be the kernel of $\mathcal{O}_X \to \mathcal{O}_C$. By @thm:cpsp-intersection $H^0(\mathcal{O}_X(m)) = 0$ for $m < 0$. A nonzero sheaf with finite support has $H^0 \neq 0$ after each twist. So $\mathcal{O}_X$ has no nonzero subsheaf with finite support, and neither has $\mathcal{J}$. The kernel of $h : \mathcal{O}_X(-1) \to \mathcal{O}_X$ has its support in the finite set $X \cap H$, so it is $0$. So $h$ is injective on $\mathcal{O}_X$, on $\mathcal{J}$ and on $\mathcal{O}_C$, and $\mathcal{J}/h\mathcal{J}$ is the kernel of $\mathcal{O}_{X \cap H} \to \mathcal{O}_\Gamma$. Its length is $6 - 5 = 1$.

*The support is a line.* So $\mathcal{J} \neq 0$, and its support contains an integral curve $Z$. Let $\mathcal{J}_Z$ be the quotient of $\mathcal{J}|_Z$ by its subsheaf of torsion sections. It is not $0$, and $h$ is injective on it, since $X \cap H$ is finite. The curve $Z$ meets $H$. By Nakayama's lemma $\mathcal{J}_Z/h\mathcal{J}_Z \neq 0$. It is a quotient of $\mathcal{J}/h\mathcal{J}$, so they are equal. Let $\mathcal{N}$ be the kernel of $\mathcal{J} \to \mathcal{J}_Z$. Since $h$ is injective on $\mathcal{J}_Z$, the sequence of the quotients by $h$ is exact, and $\mathcal{N}/h\mathcal{N} = 0$. So the support of $\mathcal{N}$ does not meet $H$. Then it is finite, and $\mathcal{N} = 0$. So $\mathcal{J} = \mathcal{J}_Z$ is a torsion-free $\mathcal{O}_Z$-module, and its stalk at each point of $Z \cap H$ is not $0$. Hence $Z \cap H$ is one point $P$. By Nakayama's lemma one element generates $\mathcal{J}_P$, so $\mathcal{J}_P \cong \mathcal{O}_{Z,P}$, and $\mathcal{O}_{Z,P}/h$ has length $1$. So $Z \cap H$ has length $1$.

For each plane $\Pi$ that does not contain $Z$ the length of $Z \cap \Pi$ is $\chi(\mathcal{O}_Z(m)) - \chi(\mathcal{O}_Z(m - 1))$. So it is the same number for all of them, and it is $1$. Take two closed points of $Z$. Each plane through both of them contains $Z$. So $Z$ is the line $L$ through the two points. On $L \cong \mathbb{P}^1_k$ the torsion-free sheaf $\mathcal{J}$ is locally free, of rank $1$. So $\mathcal{J} \cong \mathcal{O}_L(-c)$ for some $c$ by @thm:cpsp-splitting.

*The number $c$.* By @exr:sfin-regularity-intersection the ideal sheaf $\mathcal{I}_X$ of $X$ in $\mathbb{P}^3$ is $4$-regular. So $H^1(\mathcal{I}_X(3)) = 0$, and part 1 of @thm:sfin-mumford gives $H^2(\mathcal{I}_X(3)) = 0$. The sequence $0 \to \mathcal{I}_X \to \mathcal{I} \to \mathcal{J} \to 0$ then gives
$$ a_3 = h^1(\mathcal{J}(3)) = h^1(\mathbb{P}^1, \mathcal{O}(3 - c)) . $$
From $a_3 = 1$ we get $3 - c = -2$ and $c = 5$. The line $L$ lies in $X$. So the image of $\mathcal{J} \to \mathcal{O}_L$ is the ideal sheaf of $C \cap L$ in $L$. It is not $0$, because $C$ is not a line. So $\mathcal{J}$ is isomorphic to it, and $C \cap L$ has length $c = 5$.

*The contradiction.* Let $\Pi$ be a plane that contains $L$. As for $Z$, the length of $C \cap \Pi$ is the length of $C \cap H$, which is $5$. It contains $C \cap L$, which has length $5$ too. So $C \cap \Pi = C \cap L$. Each closed point of $C$ lies in a plane that contains $L$. So each of them lies on $L$, and $C = L$ is in a plane. This is a contradiction, and $a_3 = 0$.

*Part 4.* By @ex:sfin-regularities the curve $C_d$ has $\operatorname{reg}\mathcal{I}_d = d - 1$. It is integral, and it is not in a plane. A theorem of Gruson, Lazarsfeld and Peskine gives the bound $d - 1$ in $\mathbb{P}^3$ for all $d$ and with no hypothesis on $H$. We do not prove it here. The introduction of [@giaimo2006] states it for integral curves in $\mathbb{P}^n$ that are not in a hyperplane, with the bound $d + 2 - n$.
:::

::: solution exr:sfin-lean
The proof is by induction on $n$. For $n = 0$ the map $d_0$ is injective, so its image has the dimension of $V_0$. In the step the dimension of $V_{n+1}$ is the sum of the dimensions of the image and of the kernel of $d_{n+1}$. The kernel is the image of $d_n$, and it cancels with the sum before.

```lean
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Algebra.Exact.Basic
import Mathlib.Algebra.BigOperators.Intervals

open Module

variable {K : Type*} [Field K] (V : ℕ → Type*) [∀ i, AddCommGroup (V i)]
  [∀ i, Module K (V i)] [∀ i, FiniteDimensional K (V i)]

theorem alternating_partial_sum (d : ∀ i, V i →ₗ[K] V (i + 1))
    (h0 : Function.Injective (d 0)) (hd : ∀ i, Function.Exact (d i) (d (i + 1))) (n : ℕ) :
    ∑ i ∈ Finset.range (n + 1), (-1 : ℤ) ^ i * finrank K (V i) =
      (-1) ^ n * finrank K (LinearMap.range (d n)) := by
  induction n with
  | zero => simp [LinearMap.finrank_range_of_inj h0]
  | succ n ih =>
    have hker : LinearMap.ker (d (n + 1)) = LinearMap.range (d n) :=
      LinearMap.exact_iff.mp (hd n)
    have hdim := LinearMap.finrank_range_add_finrank_ker (d (n + 1))
    rw [hker] at hdim
    rw [Finset.sum_range_succ, ih, ← hdim]
    push_cast
    ring

theorem alternating_sum_eq_zero (d : ∀ i, V i →ₗ[K] V (i + 1))
    (h0 : Function.Injective (d 0)) (hd : ∀ i, Function.Exact (d i) (d (i + 1))) (n : ℕ)
    (hn : Subsingleton (V (n + 1))) :
    ∑ i ∈ Finset.range (n + 1), (-1 : ℤ) ^ i * finrank K (V i) = 0 := by
  rw [alternating_partial_sum V d h0 hd n, finrank_zero_of_subsingleton]
  simp
```

For the cohomology of an exact sequence of sheaves this is the additivity of $\chi$.
:::
