---
title: Solutions
---

## Check yourself

::: answer chk:swhc-opening

1. Along no loop. The section $x \mapsto (x, 1)$ carries the unit vector $1$ round each loop, and the vector comes back as $1$.
2. No. The vector changes its sign once on each turn, so after two turns it is back at the start. In $\mathbb{Z}/2$ this is the sum $1 + 1 = 0$.
3. The rule gives $w(M \oplus M) = (1 + u)^2 = 1 + 2u + u^2 = 1$, since $2u = 0$ and $u^2 \in H^2(S^1) = 0$. A trivial bundle has $w = 1$, so the answer agrees.
:::

::: answer chk:swhc-leray-hirsch

1. Take $c_1 = 1$ and $c_2 = \mathrm{pr}_2^* \sigma$, where $\sigma$ generates $H^1(S^1; \mathbb{Z})$. On each fibre $\{ b \} \times S^1$ they restrict to $1$ and $\sigma$, a basis of $H^*(S^1; \mathbb{Z})$. The theorem gives $H^1(E; \mathbb{Z}) \cong H^1(S^1; \mathbb{Z}) \oplus H^0(S^1; \mathbb{Z}) = \mathbb{Z}^2$, with the basis $\mathrm{pr}_1^* \sigma$ and $c_2$. In the same way $H^2(E; \mathbb{Z}) \cong \mathbb{Z}$.
2. The space $E$ is path-connected. Indeed, each point $(z, v)$ moves inside its fibre to a unit vector, and the unit vectors of the band form one circle. So $H^0(E; \mathbb{Z}/2)$ contains only the constants $0$ and $1$, and they restrict to constants on the fibre. The theorem needs two classes that restrict to a basis of $H^0$ of the fibre, which has dimension $2$. No such classes exist here, so the hypothesis fails, and the theorem says nothing.
3. In step 2. There the cohomology of a disjoint union is a product, and the proof uses that a product of modules commutes with the sum over $j$. A product does not commute with an infinite sum in general.
:::

::: answer chk:swhc-classes

1. Each fibre of $\varepsilon^k = X \times \mathbb{R}^k$ is $\mathbb{R}^k$, so $P(\varepsilon^k) = X \times \mathbb{R}P^{k-1}$, and $\ell_E$ is the pullback of the tautological bundle by the second projection. So $x_E = \mathrm{pr}_2^* \alpha$, and $x_E^k = \mathrm{pr}_2^* \alpha^k = 0$. Since $w_i(\varepsilon^k) = 0$ for $i \geq 1$, the relation is $x_E^k = 0$.
2. By the Whitney formula and @ex:swhc-mobius, $w = (1 + \alpha)^3 = 1 + 3 \alpha + 3 \alpha^2 + \alpha^3 = 1 + \alpha + \alpha^2$, since $\alpha^3 = 0$ in $H^*(\mathbb{R}P^2)$.
3. The relative product of @eq:cup-relative needs subsets $A$ and $B$ that are open, and its values lie in $H^*(P, A \cup B)$. The proof needs this group to be $0$, so it needs $A \cup B = P$. The closed sets $P(E)$ and $P(F)$ do not cover $P$: a line through $(e, f)$ with $e \neq 0$ and $f \neq 0$ lies in neither. The open sets $U_1$ and $U_2$ cover $P$, and they deform onto $P(E)$ and $P(F)$.
:::

::: answer chk:swhc-splitting

1. The monomials $x_1^{m_1} x_2^{m_2}$ with $m_1 \leq 1$ and $m_2 \leq 0$ are $1$ and $x_1$. A flag $(L_1, L_2)$ in $\mathbb{R}^2$ has $L_2 = L_1^\perp$, so $\operatorname{Fl}(\mathbb{R}^2) \cong \mathbb{R}P^1$, a circle. This agrees with the basis $1, \alpha$ of $H^*(S^1)$.
2. $t_1^2 + t_2^2 + t_3^2 = e_1^2 - 2 e_2$, since $e_1^2 = \sum_i t_i^2 + 2 \sum_{i < j} t_i t_j$.
3. Let $\gamma = \gamma^1_n$. First, the metric gives $\gamma \otimes \gamma \cong \gamma^* \otimes \gamma \cong \operatorname{Hom}(\gamma, \gamma)$, and $L \mapsto \mathrm{id}_L$ is a section without zero. So the bundle is trivial, and $w = 1$. Second, @prop:swhc-tensor with $k = 1$ gives $w = (1 + a) + a = 1$.
:::

::: answer chk:swhc-projective

1. The coefficients $\binom{5}{i}$ for $i = 0, \dots, 4$ are $1, 5, 10, 10, 5$, so $w(T\mathbb{R}P^4) = (1 + a)^5 = 1 + a + a^4$. Since $(1 + a)^8 = 1 + a^8 = 1$, we get $\bar w(\mathbb{R}P^4) = (1 + a)^{-5} = (1 + a)^3 = 1 + a + a^2 + a^3$.
2. The proposition gives a necessary condition only: if a product exists, then $n$ is a power of $2$. It says nothing about the converse. For $n = 4$ the quaternions give a product, and this is a separate construction.
3. The normal bundle $\nu$ of $S^n$ in $\mathbb{R}^{n+1}$ has rank $1$, so the proposition gives $\bar w_i(S^n) = 0$ for $i \geq 2$. More is true: $x \mapsto (x, x)$ is a section of $\nu$ without zero, so $\nu$ is trivial. Hence $\bar w(S^n) = w(\nu) = 1$, and $w(TS^n) = 1$.
:::

::: answer chk:swhc-grassmannian

1. The partitions are $5$, $4 + 1$, $3 + 2$, $3 + 1 + 1$ and $2 + 2 + 1$. The monomials are $w_1^5$, $w_1^3 w_2$, $w_1 w_2^2$, $w_1^2 w_3$ and $w_2 w_3$. Both numbers are $5$, as @lem:swhc-partitions says.
2. $g^*(w_1^2 + w_2) = (a_1 + a_2)^2 + a_1 a_2 = a_1^2 + a_1 a_2 + a_2^2$.
3. By @thm:swhc-grassmannian, $H^3(\operatorname{Gr}_2)$ has the basis $w_1^3$, $w_1 w_2$. By @prop:clsp-classes-yoneda each characteristic class of degree $3$ of bundles of rank $2$ comes from exactly one class of this group. So there are four: $0$, $w_1^3$, $w_1 w_2$ and $w_1^3 + w_1 w_2$.
:::

::: answer chk:swhc-low

1. By @prop:swhc-line-bundles there are $|H^1(T^2)| = 4$ line bundles. Write a loop as $(p, q) \in \mathbb{Z}^2 = \pi_1(T^2)$, with $p$ turns round the first circle and $q$ round the second. Let $M$ be the Möbius band over $S^1$. The trivial bundle turns over along no loop. By part 2 of @lem:swhc-monodromy, $\mathrm{pr}_1^* M$ turns over along the loops with $p$ odd, and $\mathrm{pr}_2^* M$ along those with $q$ odd. By part 3, $\mathrm{pr}_1^* M \otimes \mathrm{pr}_2^* M$ turns over along the loops with $p + q$ odd.
2. The Klein bottle is not orientable, so the bundle $TK$ is not orientable, and $w_1(K) \neq 0$ by @prop:swhc-orientable. The Whitney formula gives $w_1(TK \oplus TK) = 2 w_1(K) = 0$, so $TK \oplus TK$ is orientable.
3. Yes. Here $w_1(\gamma_{\mathbb{R}}) \in H^1(S^2) = 0$, so $w(\gamma_{\mathbb{R}}) = 1 + w_2(\gamma_{\mathbb{R}})$. The sum has $w = (1 + w_2(\gamma_{\mathbb{R}}))^2 = 1 + w_2(\gamma_{\mathbb{R}})^2 = 1$, since $H^4(S^2) = 0$. So its class $w_2$ is $0$, and its rank $5$ is at least $3$. By @lem:swhc-test-bundle it is trivial.
:::

::: answer chk:swhc-numbers

1. The normal line of $S^n$ in $\mathbb{R}^{n+1}$ has the section $x \mapsto (x, x)$, so $TS^n \oplus \varepsilon^1$ is trivial and $w(S^n) = 1$. Each monomial of degree $n \geq 1$ contains some $w_i$ with $i \geq 1$, so all numbers are $0$. This agrees with @prop:swhc-boundary, since $S^n = \partial D^{n+1}$.
2. By @prop:swhc-projective, $w(\mathbb{R}P^5) = (1 + a)^6 = (1 + a^2)^3 = 1 + a^2 + a^4$, since $a^6 = 0$. So $w_1 = w_3 = w_5 = 0$. A monomial that contains only $w_2$ and $w_4$ has even degree. So each monomial of degree $5$ contains $w_1$, $w_3$ or $w_5$, and it is $0$.
3. No. The numbers add over disjoint unions. With the lists of @prop:swhc-n4 the sum is $(1, 0, 0, 0, 1) + (0, 0, 0, 1, 1) = (1, 0, 0, 1, 0)$. This list is not $0$, so the union does not bound, by @prop:swhc-boundary.
:::

::: answer chk:swhc-computing

1. If $\mathbb{R}P^n$ does not immerse in $\mathbb{R}^N$, it does not immerse in a smaller $\mathbb{R}^{N'}$ either. So the table rules out $\mathbb{R}^{n+1}$ exactly if its last column is $\mathbb{R}^N$ with $N \geq n + 1$. This holds for $n = 4, 5, 8, 9, 10, 11, 12, 13, 16$. For $n = 1, 2, 3, 6, 7, 14, 15$ it does not hold.
2. From $v_1 = w_1$, $v_2 = w_1^2 + w_2$, $v_3 = w_1^3$ and $v_4 = w_1^4 + w_1^2 w_2 + w_2^2$ we get
$$ v_5 = w_1 v_4 + w_2 v_3 = w_1^5 + w_1 w_2^2 , \qquad v_6 = w_1 v_5 + w_2 v_4 = w_1^6 + w_1^4 w_2 + w_2^3 . $$

3. Let $I$ be the ideal of $v_{N-1}$ and $v_N$. If $v_{j-1}$ and $v_{j-2}$ lie in $I$, then so does $v_j = w_1 v_{j-1} + w_2 v_{j-2}$. By induction over $j \geq N + 1$, each $v_j$ with $j \geq N - 1$ lies in $I$. So all the relations $v_j = 0$ for $j \geq N - 1$ generate the same ideal $I$.
:::

## Exercises

::: solution exr:swhc-rp-complement
The bundle $\gamma \oplus \gamma^\perp$ is the trivial bundle $\varepsilon^{n+1}$, so $w(\gamma) \, w(\gamma^\perp) = 1$ by @thm:swhc-axioms. Here $w(\gamma) = 1 + a$, and $a^{n+1} = 0$. Since $(1 + a)(1 + a + \cdots + a^n) = 1 + a^{n+1} = 1$,
$$ w(\gamma^\perp) = (1 + a)^{-1} = 1 + a + a^2 + \cdots + a^n . $$
The bundle $\gamma^\perp$ has rank $n$, and $w_n(\gamma^\perp) = a^n \neq 0$. A section without zero would give $w_n(\gamma^\perp) = 0$, by @cor:swhc-sections with $m = 1$. So each section of $\gamma^\perp$ has a zero.
:::

::: solution exr:swhc-sphere
(a) Let $\nu \subseteq S^n \times \mathbb{R}^{n+1}$ be the line bundle with the fibre $\mathbb{R} x$ at $x$. The section $x \mapsto (x, x)$ has no zero, so $\nu \cong \varepsilon^1$ by @thm:vbd-frame-trivial. The fibre of $TS^n$ at $x$ is $x^\perp$, so $TS^n$ is the complement of $\nu$, and $TS^n \oplus \nu \cong \varepsilon^{n+1}$ by @prop:clsp-metric. Hence $TS^n \oplus \varepsilon^1$ is trivial, and $w(TS^n) = w(\varepsilon^{n+1}) = 1$.

(b) By @eq:swhc-product-classes, $w(S^m \times S^n) = \mathrm{pr}_1^* w(S^m) \smile \mathrm{pr}_2^* w(S^n) = 1$.

(c) The field $z \mapsto i z$ has no zero on $S^1$, so $TS^1 \cong \varepsilon^1$. As before @eq:swhc-product-classes,
$$ T(S^1 \times S^2) \cong \mathrm{pr}_1^* TS^1 \oplus \mathrm{pr}_2^* TS^2 \cong \mathrm{pr}_2^* (\varepsilon^1 \oplus TS^2) \cong \mathrm{pr}_2^* \varepsilon^3 = \varepsilon^3 , $$
by @prop:clsp-functors and (a). By part 3 of @prop:clsp-smooth there is a smooth isomorphism, so three smooth fields form a basis at each point. Hence $S^1 \times S^2$ is parallelizable. The sphere $S^2$ is not, by @thm:vbd-ts2-nontrivial. The classes cannot see this difference, since both manifolds have $w = 1$.
:::

::: solution exr:swhc-line-sum
(a) Let $u = w_1(L)$ and $u' = w_1(L')$. By the Whitney formula, $(1 + u)(1 + u') = w(\varepsilon^2) = 1$, and the part of degree $1$ gives $u + u' = 0$. With coefficients in $\mathbb{Z}/2$ this says $u = u'$. So $L \cong L'$ by @prop:swhc-line-bundles.

(b) Let $L = \gamma^1_2$ over $\mathbb{R}P^2$. By @ex:swhc-mobius, $w(L \oplus L) = 1 + \alpha^2 \neq 1$, so $L \oplus L$ is not trivial. So the converse of (a) fails.
:::

::: solution exr:swhc-klein
(a) The Klein bottle bounds the solid Klein bottle of @ex:cobd-klein. So its numbers $w_1^2[K]$ and $w_2[K]$ are $0$, by @prop:swhc-boundary.

(b) By @ex:swhc-small-rp, $w(\mathbb{R}P^2) = 1 + a + a^2$. So $w_1^2 = a^2$ and $w_2 = a^2$, and both numbers are $1$, as in @ex:swhc-rp-numbers. Cobordant manifolds have the same numbers by @prop:swhc-boundary. So $\mathbb{R}P^2$ and $K$ are not cobordant.

(c) The numbers add over disjoint unions, so both numbers of $\mathbb{R}P^2 \sqcup \mathbb{R}P^2$ are $1 + 1 = 0$. The compact manifold $\mathbb{R}P^2 \times [0, 1]$ has the boundary $\mathbb{R}P^2 \times \{ 0, 1 \}$, which is $\mathbb{R}P^2 \sqcup \mathbb{R}P^2$.
:::

::: solution exr:swhc-exterior
Let $X$ be the base, take a metric on $E$, and let $q \colon \operatorname{Fl}(E) \to X$ be the flag bundle. For vector spaces $V_1, \dots, V_k$ of dimension $1$ there is a natural isomorphism
$$ \Lambda^j (V_1 \oplus \cdots \oplus V_k) \cong \bigoplus_{|S| = j} \ \bigotimes_{i \in S} V_i , $$
where $S$ runs through the subsets of $\{ 1, \dots, k \}$ with $j$ elements. By @prop:clsp-functors it gives an isomorphism of bundles. With @eq:swhc-split, $q^* \Lambda^j E \cong \Lambda^j q^* E$ is the sum of the line bundles $\ell_S = \bigotimes_{i \in S} \ell_i$. By @prop:swhc-tensor-lines, $w_1(\ell_S) = \sum_{i \in S} x_i$. Each index $i$ lies in $\binom{k-1}{j-1}$ of the sets $S$. So the Whitney formula gives
$$ q^* w_1(\Lambda^j E) = \sum_{|S| = j} \ \sum_{i \in S} x_i = \binom{k-1}{j-1} (x_1 + \cdots + x_k) . $$
By @eq:swhc-split-classes the right side is $q^*$ of $\binom{k-1}{j-1} w_1(E)$, and $q^*$ is injective by @thm:swhc-splitting. This proves the formula. For $k = 3$ and $j = 2$ the coefficient is $\binom{2}{1} = 2 = 0$. So $w_1(\Lambda^2 E) = 0$, and $\Lambda^2 E$ is orientable by @prop:swhc-orientable.
:::

::: solution exr:swhc-rp10
Write $11 = 8 + 2 + 1$. Squaring is additive modulo $2$, so
$$ w(T\mathbb{R}P^{10}) = (1 + a)^{11} = (1 + a^8)(1 + a^2)(1 + a) = (1 + a^8)(1 + a + a^2 + a^3) . $$
With $a^{11} = 0$ this is $1 + a + a^2 + a^3 + a^8 + a^9 + a^{10}$. Next, $(1 + a)^{16} = 1 + a^{16} = 1$, so
$$ \bar w(\mathbb{R}P^{10}) = (1 + a)^{-11} = (1 + a)^5 = (1 + a^4)(1 + a) = 1 + a + a^4 + a^5 . $$
The top degree is $5$. By @prop:swhc-dual-classes an immersion in $\mathbb{R}^{10 + k}$ needs $k \geq 5$. So the classes rule out $\mathbb{R}^{14}$ and each smaller $\mathbb{R}^N$, and $N = 14$ is the largest such $N$. The row $n = 10$ of the table in Section 2.9 has the same degrees $0, 1, 2, 3, 8, 9, 10$ and $0, 1, 4, 5$, and the same bound $\mathbb{R}^{14}$.
:::

::: solution exr:swhc-tensor-rank2
(a) By @prop:swhc-tensor with $k = 2$, and with $(1 + u)^2 = 1 + u^2$,
$$ w(E \otimes L) = (1 + u)^2 + w_1(E) \, (1 + u) + w_2(E) = 1 + w_1(E) + \big( w_2(E) + w_1(E) \, u + u^2 \big) . $$
The parts of degree $1$ and $2$ are the two formulas.

(b) Here $E \otimes L \cong L \oplus L$, so $w(E \otimes L) = (1 + a)^2 = 1 + a^2$ by @ex:swhc-mobius. Since $w(\varepsilon^2) = 1$, the formula gives $w_1 = 0$ and $w_2 = 0 + 0 + a^2$. The two answers agree.

(c) Write $w_i = w_i(E)$, and put $E' = E \otimes L$. Then $w_1(E') = w_1$ and $w_2(E') = w_2 + w_1 u + u^2$. Now (a) for $E'$ gives $w_1(E' \otimes L) = w_1$ and
$$ w_2(E' \otimes L) = (w_2 + w_1 u + u^2) + w_1 u + u^2 = w_2 . $$
This must hold, since $L \otimes L$ is trivial. Indeed, a metric gives $L \cong L^*$, and $L^* \otimes L \cong \operatorname{Hom}(L, L)$ has the section $\mathrm{id}$ without zero. So $E \otimes L \otimes L \cong E \otimes \varepsilon^1 \cong E$.
:::

::: solution exr:swhc-rp-orientable
A manifold $M$ is orientable exactly if the bundle $TM$ is orientable. Each manifold is a base by @prop:clsp-bases, so @prop:swhc-orientable applies to $TM$.

(a) By @prop:swhc-projective, $w_1(\mathbb{R}P^n) = (n + 1) a$. Since $a \neq 0$, this is $0$ exactly if $n$ is odd.

(b) Let $a$ and $b$ be the pullbacks of the generators from the two factors. By @eq:swhc-product-classes, $w(\mathbb{R}P^m \times \mathbb{R}P^n) = (1 + a)^{m+1} (1 + b)^{n+1}$, so $w_1 = (m + 1) a + (n + 1) b$. By @cor:swhc-kunneth the classes $a$ and $b$ are independent in $H^1$. So $w_1 = 0$ exactly if $m + 1$ and $n + 1$ are both even.

(c) By @prop:swhc-projective, $w_2(\mathbb{R}P^n) = \binom{n+1}{2} a^2$, and $a^2 \neq 0$ for $n \geq 2$. So $w_1 = w_2 = 0$ exactly if $n$ is odd and $\binom{n+1}{2} = n (n + 1) / 2$ is even. Write $n = 4m + r$ with $r \in \{ 1, 3 \}$. For $r = 1$ the number $n (n + 1) / 2 = (4m + 1)(2m + 1)$ is odd. For $r = 3$ the number $(4m + 3)(2m + 2)$ is even. So the condition is $n \equiv 3$ modulo $4$.
:::

::: solution exr:swhc-product-bounds
Let $m$ and $n$ be the dimensions of $M$ and $N$.

(a) The space $W \times N$ is compact. A chart of $W$ maps into $\mathbb{R}^{m+1}$ or into the half-space of dimension $m + 1$, and a chart of $N$ maps into $\mathbb{R}^n$. The product of a half-space and $\mathbb{R}^n$ is a half-space of dimension $m + n + 1$, after a permutation of the coordinates. So the product charts form a smooth atlas of a manifold with boundary. A point $(x, y)$ lies on the boundary exactly if $x$ lies on the boundary of $W$, that is, if $x \in M$. So $\partial (W \times N) = M \times N$.

(b) Let $M$ and $M'$ be cobordant, so $M \sqcup M' = \partial W$ for a compact manifold $W$. By (a), $(M \times N) \sqcup (M' \times N) = (M \sqcup M') \times N$ is the boundary of $W \times N$. So $M \times N$ and $M' \times N$ are cobordant. The map $(x, y) \mapsto (y, x)$ is a diffeomorphism $M \times N \to N \times M$, and diffeomorphic manifolds are cobordant. So the same holds in the second factor. Hence $[M][N] = [M \times N]$ depends only on the two classes. This is the product of part 3 of @thm:cobd-group.

(c) By @ex:cobd-rp3, $\mathbb{R}P^3$ is the boundary of $D(TS^2)$. By (a), $\mathbb{R}P^3 \times \mathbb{R}P^2$ is the boundary of $D(TS^2) \times \mathbb{R}P^2$. For the numbers, $w(\mathbb{R}P^3) = (1 + a)^4 = 1$ and $w(\mathbb{R}P^2) = 1 + b + b^2$. Let $b$ also denote the pullback from the second factor, so $b^3 = 0$. By @eq:swhc-product-classes, $w = 1 + b + b^2$. So $w_1 = b$, $w_2 = b^2$ and $w_3 = w_4 = w_5 = 0$. The monomials of degree $5$ in $w_1$ and $w_2$ are $w_1^5$, $w_1^3 w_2$ and $w_1 w_2^2$, and each is $b^5 = 0$. The other monomials contain $w_3$, $w_4$ or $w_5$. So all numbers are $0$, as @prop:swhc-boundary requires.
:::

::: solution exr:swhc-three-lines
(a) By the Whitney formula, $w(E) = (1 + a_1)(1 + a_2)(1 + a_3)$. So $w_1 = a_1 + a_2 + a_3$, $w_2 = a_1 a_2 + a_1 a_3 + a_2 a_3$ and $w_3 = a_1 a_2 a_3$.

(b) By @lem:swhc-rp-products, $H^1$ has the basis $a_1, a_2, a_3$, and the monomials of degree $2$ form a basis of $H^2$. Let $u = \sum_{i \in S} a_i$ and $v = \sum_{j \in T} a_j$ for subsets $S$ and $T$ of $\{ 1, 2, 3 \}$, and suppose that $u v = w_2$. In $u v$ the coefficient of $a_i^2$ is $1$ exactly if $i \in S \cap T$. The class $w_2$ contains no square, so $S \cap T$ is empty. Then the coefficient of $a_i a_j$, with $i \neq j$, is $1$ exactly if one of $i, j$ lies in $S$ and the other in $T$. In $w_2$ this coefficient is $1$ for all three pairs. So each index lies in $S$ or in $T$. Two of the three indices then lie in the same set, and their pair has the coefficient $0$. This is a contradiction.

(c) Suppose that $E \cong L \oplus L' \oplus \varepsilon^1$. By the Whitney formula, $w(E) = (1 + w_1(L))(1 + w_1(L'))$, so $w_2(E) = w_1(L) \, w_1(L')$. This is a product of two classes of degree $1$, and (b) excludes it.
:::

::: solution exr:swhc-lean
One proof uses induction over $r$.

```lean
import Mathlib.Algebra.CharP.Lemmas

theorem one_add_pow_two_pow {R : Type*} [CommRing R] [CharP R 2] (a : R) (r : ℕ) :
    (1 + a) ^ 2 ^ r = 1 + a ^ 2 ^ r := by
  induction r with
  | zero => simp
  | succ r ih =>
    have h2 : (2 : R) = 0 := CharP.cast_eq_zero R 2
    rw [pow_succ, pow_mul, ih, add_sq, one_pow, mul_one, ← pow_mul, h2, zero_mul, add_zero]
```

For $r = 0$ both sides are $1 + a$, and `simp` closes the goal. In the step, `pow_succ` writes $2^{r+1}$ as $2^r \cdot 2$, and `pow_mul` turns the left side into the square of $(1 + a)^{2^r}$. The hypothesis `ih` replaces this power by $1 + a^{2^r}$. Then `add_sq` expands the square into $1^2 + 2 \cdot 1 \cdot a^{2^r} + (a^{2^r})^2$. The rewrite `← pow_mul` makes the last term $a^{2^r \cdot 2}$, as on the right side. The fact `h2` comes from the characteristic, and with `zero_mul` and `add_zero` it removes the middle term.

Mathlib also has this rule for each prime $p$ in place of $2$, as `add_pow_char_pow`. With it the proof has one line:

```lean
theorem one_add_pow_two_pow' {R : Type*} [CommRing R] [CharP R 2] (a : R) (r : ℕ) :
    (1 + a) ^ 2 ^ r = 1 + a ^ 2 ^ r := by
  rw [add_pow_char_pow, one_pow]
```

Lean 4 with Mathlib accepts both proofs.
:::

::: solution exr:swhc-gr-tangent
(a) By @exr:clsp-tangent-gr, $T\operatorname{Gr}_2(\mathbb{R}^N) \cong \operatorname{Hom}(\gamma, \gamma^\perp)$. As in part 2 of @prop:swhc-projective,
$$ T\operatorname{Gr}_2(\mathbb{R}^N) \oplus \operatorname{Hom}(\gamma, \gamma) \cong \operatorname{Hom}(\gamma, \gamma^\perp \oplus \gamma) \cong \operatorname{Hom}(\gamma, \varepsilon^N) \cong N \gamma^* , $$
and the metric gives $\gamma^* \cong \gamma$.

(b) The Grassmannian is a finite CW complex, so it is a base, and @thm:swhc-splitting applies to $\gamma$, with the flag bundle $q$. The metric gives $\operatorname{Hom}(\gamma, \gamma) \cong \gamma^* \otimes \gamma \cong \gamma \otimes \gamma$. So $q^* \operatorname{Hom}(\gamma, \gamma)$ is the sum of the four bundles $\ell_i \otimes \ell_j$ with $i, j \in \{ 1, 2 \}$. By @prop:swhc-tensor-lines and the Whitney formula,
$$ q^* w(\operatorname{Hom}(\gamma, \gamma)) = (1 + 2 x_1)(1 + x_1 + x_2)^2 (1 + 2 x_2) = 1 + (x_1 + x_2)^2 . $$
This is $q^*(1 + w_1^2)$, and $q^*$ is injective, so $w(\operatorname{Hom}(\gamma, \gamma)) = 1 + w_1^2$. Let $T = T\operatorname{Gr}_2(\mathbb{R}^N)$. Now (a) and the Whitney formula give $w(T) \, (1 + w_1^2) = (1 + w_1 + w_2)^N$. The class $1 + w_1^2$ is invertible, as in Section 2.5, and this gives the formula.

The part of degree $1$ of $(1 + w_1 + w_2)^N$ is $N w_1$, and the part of degree $2$ is $\binom{N}{2} w_1^2 + N w_2$. The inverse of $1 + w_1^2$ is $1 + w_1^2 + w_1^4 + \cdots$. So
$$ w_1(T) = N w_1 , \qquad w_2(T) = \Big( \binom{N}{2} + 1 \Big) w_1^2 + N w_2 . $$
For $N = 3$ this gives $w_1(T) = w_1$ and $w_2(T) = w_2$. This agrees with $\operatorname{Gr}_2(\mathbb{R}^3) \cong \mathbb{R}P^2$, where the map $P \mapsto P^\perp$ turns $\gamma$ into the complement of the tautological line.

(c) Let $N = 4$. By @eq:swhc-dual-recursion, $v_3 = w_1^3$ and $v_4 = w_1^4 + w_1^2 w_2 + w_2^2$, and both are $0$. So $w_1^3 = 0$ and $w_2^2 = w_1^2 w_2$. Squaring is additive, so $(1 + w_1 + w_2)^4 = 1 + w_1^4 + w_2^4$. Here $w_1^4 = w_1 \, w_1^3 = 0$, and $w_2^4 = (w_1^2 w_2)^2 = w_1^4 w_2^2 = 0$. Hence $w(T) = (1 + w_1^2)^{-1} = 1 + w_1^2 + w_1^4 = 1 + w_1^2$. In particular $w_1(T) = 0$, so $\operatorname{Gr}_2(\mathbb{R}^4)$ is orientable.

The program below computes in the ring of @eq:swhc-gr2-map for $N = 4$. It stores a polynomial as the set of its monomials $w_1^i w_2^j$. It reduces with the rules $w_1^3 = 0$ and $w_2^2 = w_1^2 w_2 + w_1^4$, which hold in the ring since $v_3 = v_4 = 0$.

```python
def mul(p, q):
    r = set()
    for (a, b) in p:
        for (c, d) in q:
            r ^= {(a + c, b + d)}
    return r

def normal(p):
    out, todo = set(), list(p)
    while todo:
        i, j = todo.pop()
        if i >= 3:
            continue
        if j >= 2:
            todo += [(i + 2, j - 1), (i + 4, j - 2)]
        else:
            out ^= {(i, j)}
    return out

w = {(0, 0), (1, 0), (0, 1)}
p = {(0, 0)}
for _ in range(4):
    p = normal(mul(p, w))
inverse = {(0, 0), (2, 0), (4, 0)}
print(sorted(p), sorted(normal(mul(p, inverse))))
```

Each rule lowers $j$ or removes the monomial, so the loop ends. The terms of the inverse of degree above $4$ are $0$, since $H^i(\operatorname{Gr}_2(\mathbb{R}^4)) = 0$ for $i > 4$. The program prints `[(0, 0)] [(0, 0), (2, 0)]`. So $(1 + w_1 + w_2)^4 = 1$ and $w(T) = 1 + w_1^2$.
:::

::: solution exr:swhc-immersion
(a) Since $2^s > n$, we have $(1 + a)^{2^s} = 1 + a^{2^s} = 1$ in $H^*(\mathbb{R}P^n)$. So $\bar w(\mathbb{R}P^n) = (1 + a)^{-(n+1)} = (1 + a)^m$ with $m = 2^s - n - 1 \geq 0$. By the choice of $s$ we have $2^{s-1} \leq n$, so $m \leq 2^{s-1} - 1 < n$. The top term of $(1 + a)^m$ is $a^m$, with the coefficient $1$, and $a^m \neq 0$ since $m \leq n$. So the top degree of $\bar w$ is $d = m$. The last column of the table is $\mathbb{R}^{n + d - 1} = \mathbb{R}^{2^s - 2}$.

(b) Suppose that $\mathbb{R}P^n$ immerses in $\mathbb{R}^{n+1}$. By @prop:swhc-dual-classes with $k = 1$, $\bar w_i(\mathbb{R}P^n) = 0$ for $i > 1$. So $m \leq 1$ by (a), and $2^s = n + 1 + m$ is $n + 1$ or $n + 2$.
:::

::: solution exr:swhc-sphere-bundle
(a) The function $f(v) = |v|^2$ is smooth on the manifold $E$, since the metric is smooth. Let $v \neq 0$ in $E_b$. The curve $t \mapsto (1 + t) v$ in the fibre has $f = (1 + t)^2 |v|^2$, with the derivative $2 |v|^2 \neq 0$ at $t = 0$. So $df_v \neq 0$, and $1$ is a regular value of $f$. The manifold $E$ has the dimension $n + k \geq 1$. By @prop:msrd-sublevel, $D(E) = \{ f \leq 1 \}$ is a smooth manifold with the boundary $f^{-1}(1) = S(E)$.

For compactness, let $E_U \cong U \times \mathbb{R}^k$ be an isometric trivialization, by part 2 of @prop:clsp-metric. For a compact set $K \subseteq U$ it maps the part of $D(E)$ over $K$ onto $K \times D^k$, which is compact. Finitely many such sets $K$ cover $M$, so $D(E)$ is compact. Hence $S(E)$ bounds, and all its numbers are $0$ by @prop:swhc-boundary.

(b) Let $p_E \colon E \to M$ be the projection. Its differential maps $TE$ onto $p_E^* TM$, since in a smooth trivialization $p_E$ is the projection $U \times \mathbb{R}^k \to U$. At $v \in E_b$ its kernel is the tangent space of the fibre $E_b$, which is $E_b$ itself. In a smooth trivialization $E_U \cong U \times \mathbb{R}^k$ this kernel is $0 \times \mathbb{R}^k$. So the kernel is a subbundle $V \cong p_E^* E$. A metric on $TE$ (@prop:clsp-metric) gives $TE \cong V \oplus V^\perp$. The differential maps $V^\perp$ to $p_E^* TM$ by an isomorphism on each fibre, so $V^\perp \cong p_E^* TM$ by @lem:vbd-fibrewise-iso. Hence $TE \cong p_E^*(E \oplus TM)$.

Now restrict to $S(E)$. The radial field $r(v) = \frac{d}{dt} \big|_{t = 0} (1 + t) v$ has $df(r(v)) = 2 \neq 0$ on $S(E)$. The tangent space of $S(E)$ at $v$ is the kernel of $df_v$. So $r$ spans a trivial line bundle that meets $TS(E)$ only in $0$. By a count of dimensions, the restriction of $TE$ to $S(E)$ is $TS(E) \oplus \varepsilon^1$. With $p = p_E$ on $S(E)$ this gives $TS(E) \oplus \varepsilon^1 \cong p^*(TM \oplus E)$. By @thm:swhc-axioms, $w(S(E)) = p^*(w(M) \, w(E))$.

(c) Here $w(S^2) = 1$ by @exr:swhc-sphere, and $E = TS^2$ has $w(E) = w(S^2) = 1$ too. So (b) gives $w(S(E)) = 1$. The diffeomorphism $S(E) \cong \mathbb{R}P^3$ of @ex:cobd-rp3 maps the tangent bundles to each other by its differential, so $w(\mathbb{R}P^3) = 1$. By @prop:swhc-projective, $w(\mathbb{R}P^3) = (1 + a)^4 = 1 + a^4 = 1$, and the two results agree. By (a) all numbers of $\mathbb{R}P^3$ are $0$, as @ex:swhc-rp-numbers shows too.
:::

::: solution exr:swhc-flags-rank2
(a) Let $(L_1, L_2) \in \operatorname{Fl}(E)$ lie over $b$. Then $L_2 = L_1^\perp$ in the plane $E_b$. So the map $(L_1, L_2) \mapsto L_1$ is a bijection onto $P(E)$, with the inverse $L \mapsto (L, L^\perp)$. The map $L \mapsto L^\perp$ of $P(E)$ is continuous, since in an isometric trivialization it is $(x, [y_1 : y_2]) \mapsto (x, [-y_2 : y_1])$. So the inverse is continuous into $P(E) \times P(E)$, and the map is a homeomorphism over $X$. Under it $\ell_1$ becomes $\ell_E$. The fibre of $\ell_2$ at $L$ is $L^\perp$, so $\ell_2$ becomes the complement $\ell_E^\perp$ of $\ell_E$ in $\pi^* E$.

(b) By @eq:swhc-split and the Whitney formula,
$$ (1 + x_1)(1 + x_2) = w(\ell_1 \oplus \ell_2) = w(\pi^* E) = \pi^* w(E) . $$
The parts of degree $1$ and $2$ give $x_1 + x_2 = \pi^* w_1(E)$ and $x_1 x_2 = \pi^* w_2(E)$. This uses only @thm:swhc-axioms over the paracompact Hausdorff space $P(E)$.

(c) By (a), $x_1 = w_1(\ell_E) = x_E$, and (b) gives $x_2 = x_E + \pi^* w_1(E)$. So
$$ \pi^* w_2(E) = x_1 x_2 = x_E^2 + \pi^* w_1(E) \, x_E , $$
that is, $x_E^2 + \pi^* w_1(E) \, x_E + \pi^* w_2(E) = 0$. This is the relation of @prop:swhc-relation for $k = 2$.

(d) By the proof of @lem:swhc-test-bundle, $P(E) = \mathbb{R}P^3$ and $x_E = \alpha$, the generator of $H^1(\mathbb{R}P^3)$. So $x_1 = \alpha$. Since $w_1(E) \in H^1(S^2) = 0$, (b) gives $x_2 = x_1 = \alpha$. Then $\pi^* w_2(E) = x_1 x_2 = \alpha^2 \neq 0$. So the line bundles $\ell_E$ and $\ell_E^\perp$ are isomorphic, by @prop:swhc-line-bundles. The map $v \mapsto i v$ is such an isomorphism, since $\mathbb{C} v$ is the plane of $\mathbb{R} v$ and $\mathbb{R} i v$.
:::

::: solution exr:swhc-projective-ring
(a) The ring $H^*(P(E))$ is commutative by @thm:cup-commutative, since the coefficients are in $\mathbb{Z}/2$. So there is a ring map $\phi \colon H^*(X)[t] \to H^*(P(E))$ with $\phi(b) = \pi^* b$ and $\phi(t) = x_E$. Let $r(t) = t^k + w_1(E) \, t^{k-1} + \cdots + w_k(E)$. Then $\phi(r) = 0$ by @prop:swhc-relation, so $\phi$ gives a map $\bar\phi$ on the quotient by $(r)$. The polynomial $r$ is monic. So division by $r$ writes each polynomial as $g r + h$, with a unique $h$ of degree less than $k$ in $t$. Hence the quotient is a free $H^*(X)$-module with the basis $1, t, \dots, t^{k-1}$. By @thm:swhc-leray-hirsch, $H^*(P(E))$ is a free $H^*(X)$-module with the basis $1, x_E, \dots, x_E^{k-1}$. The map $\bar\phi$ is $H^*(X)$-linear, and it sends the first basis to the second. So it is an isomorphism.

(b) The space $\mathbb{R}P^n$ is a base, and $w(E) = w(\gamma) \, w(\varepsilon^1) = 1 + a$. So $r(t) = t^2 + a t$, and (a) gives the ring $\mathbb{Z}/2[a] / (a^{n+1}) \, [x] / (x^2 + a x)$, which is the stated ring.

(c) Let $n = 1$. By (a) the ring has the basis $1, a, x, a x$ over $\mathbb{Z}/2$. The relation gives $x^2 = a x$, a basis element, so $x^2 \neq 0$.

On the torus, let $s$ and $t$ be the pullbacks of the generator of $H^1(S^1)$ by the two projections. By @cor:swhc-kunneth, $H^1(S^1 \times S^1)$ has the basis $s, t$. Also $s^2 = t^2 = 0$, since $H^2(S^1) = 0$. With $t s = s t$ by @thm:cup-commutative we get $(\lambda s + \mu t)^2 = \lambda^2 s^2 + \mu^2 t^2 + 2 \lambda \mu \, s t = 0$. So each class of degree $1$ on the torus has the square $0$. A homotopy equivalence induces an isomorphism of the cohomology rings, by part 1 of @thm:coh-cohomology-axioms and the naturality of the cup product. So $P(E)$ is not homotopy equivalent to the torus, although the two groups agree in each degree. In fact $P(E)$ is the Klein bottle.
:::

::: solution exr:swhc-dold
Write $P = P(1, 2)$, and let $q \colon Y \to P$ be the quotient map. We use the model of $\mathbb{C}P^2 = \operatorname{Gr}_1(\mathbb{C}^3)$ as the manifold $\mathcal{P}$ of the projections, as in part 1 of @prop:clsp-smooth. There the conjugation is $Q \mapsto \bar Q$, the restriction of a real linear map of the space $H$ of the self-adjoint matrices. So $\tau$ is smooth, and $\tau^2 = \mathrm{id}$.

(a) The map $\tau$ has no fixed point, since $-t \neq t$. Let $y \in Y$, and take disjoint open sets $O \ni y$ and $O' \ni \tau y$. Then $U = O \cap \tau^{-1}(O')$ is an open neighbourhood of $y$ with $U \cap \tau U = \emptyset$. The map $q$ is open, since $q^{-1}(q(O)) = O \cup \tau O$. So $q$ maps each such $U$ homeomorphically onto an open set. The inverses of these maps, followed by the charts of $Y$ on $U$, form an atlas of $P$. Its transition maps are smooth, since they come from $\mathrm{id}$ and $\tau$. Two different orbits consist of four different points. Disjoint neighbourhoods of these points give, as above, disjoint open sets $O \cup \tau O$ around the two orbits. So $P$ is Hausdorff. It is compact, and it has a countable base, since $q$ is open. Hence $P$ is a closed smooth manifold of dimension $1 + 4 = 5$, and $q$ is a local diffeomorphism.

The map $\pi[t, z] = [t]$ to $S^1 / \pm 1$ is well defined. Let $A \subseteq S^1$ be an open half circle, so $A \cap (-A) = \emptyset$. Each point of $P$ over the image of $A$ has exactly one representative $(t, z)$ with $t \in A$. So $q$ maps $A \times \mathbb{C}P^2$ homeomorphically onto the part of $P$ over the image of $A$, and this is a trivialization. Two half circles cover $S^1 / \pm 1$. The map $t \mapsto t^2$ is a homeomorphism $S^1 / \pm 1 \to S^1$.

(b) We use a descent argument, as in the solution of @exr:clsp-rp2-bundles. Let $\tilde F \to Y$ be a bundle, and let $\tilde\tau \colon \tilde F \to \tilde F$ be a map over $\tau$ that is linear on the fibres, with $\tilde\tau^2 = \mathrm{id}$. Let $F$ be the quotient of $\tilde F$ by $\tilde\tau$, over $P$. Take $U$ as in (a), so small that $\tilde F$ is trivial over $U$. Each point of $F$ over $q(U)$ has exactly one representative over $U$. So a trivialization of $\tilde F$ over $U$ gives one of $F$ over $q(U)$. Hence $F$ is a bundle, and the map $\tilde F \to F$ is an isomorphism on each fibre. The quotient of a sum is the sum of the quotients. An isomorphism that commutes with the two involutions gives an isomorphism of the quotients.

The map $(y, r) \mapsto (\tau y, -r)$ is such an involution of $Y \times \mathbb{R}$, so $\xi$ is a line bundle. For $\eta$, a vector $v$ of the line $z$ gives the vector $\bar v$ of the line $\bar z$. So $(t, z, v) \mapsto (-t, \bar z, \bar v)$ is such an involution of $S^1 \times H$, real linear on the fibres. So $\eta$ is a bundle of rank $2$.

(c) First, $c$ comes from the base. Let $\mu$ be the quotient of $S^1 \times \mathbb{R}$ by $(t, r) \sim (-t, -r)$, a line bundle over $S^1 / \pm 1 = \mathbb{R}P^1$. View $t \in S^1$ as a unit vector of $\mathbb{R}^2$. The map $[t, r] \mapsto (\mathbb{R} t, r t)$ is well defined, since $(-r)(-t) = r t$. It is an isomorphism from $\mu$ onto the tautological bundle $\gamma^1_1$. The map $((t, z), r) \mapsto (t, r)$ commutes with the involutions. So it gives a map $\xi \to \mu$ over $\pi$ that is an isomorphism on each fibre, and $\xi \cong \pi^* \mu$. By @ex:swhc-mobius, $c = \pi^* \beta$, where $\beta$ is the generator of $H^1(\mathbb{R}P^1)$.

Next, the fibre. For $t \in S^1$ let $j_t \colon \mathbb{C}P^2 \to P$, $z \mapsto [t, z]$, be the inclusion of a fibre. Then $j_t^* \eta \cong H$, so $j_t^* d = w_2(H)$, where $H$ is a real bundle of rank $2$. Over the subspace $\mathbb{C}P^1$ the bundle $H$ restricts to $\gamma_{\mathbb{R}}$. By @lem:swhc-test-bundle the bundle $\gamma_{\mathbb{R}} \oplus \varepsilon^1$ is not trivial, so its class $w_2 = w_2(\gamma_{\mathbb{R}})$ is not $0$. The reduction modulo $2$ of @thm:cup-projective, with @thm:coh-uct, gives $H^*(\mathbb{C}P^2) = \mathbb{Z}/2[u] / (u^3)$, with $u$ of degree $2$. Also $u$ restricts to the generator of $H^2(\mathbb{C}P^1)$. So $w_2(H) = u$, and $j_t^* d^i = u^i$ for $i = 0, 1, 2$. These classes form a basis of $H^*(\mathbb{C}P^2)$.

Now @thm:swhc-leray-hirsch applies to $\pi$ over the CW complex $\mathbb{R}P^1$, with the classes $1, d, d^2$. So $H^*(P)$ is free over $H^*(\mathbb{R}P^1) = \mathbb{Z}/2[\beta] / (\beta^2)$, with the basis $1, d, d^2$. Since $c = \pi^* \beta$, the classes $1, c, d, c d, d^2, c d^2$ form a basis of $H^*(P)$, in the degrees $0$ to $5$. Also $c^2 = \pi^* \beta^2 = 0$. The class $d^3$ has degree $6$, and no basis element has degree $6$, so $d^3 = 0$. Hence there is a ring map $\mathbb{Z}/2[c, d] / (c^2, d^3) \to H^*(P)$. It is onto, since the basis consists of monomials in $c$ and $d$. The left side is spanned by the six monomials $c^i d^j$ with $i \leq 1$ and $j \leq 2$. So the map is an isomorphism.

(d) By (c), $H^1(P)$ has the basis $c$, so $w_1(\eta) = \lambda c$ for some $\lambda \in \mathbb{Z}/2$. The point $e = [1 : 0 : 0]$ is fixed by the conjugation, so $s[t] = [t, e]$ is a section of $\pi$. Over its image the fibre of $H$ is $\mathbb{C} e_1 = \mathbb{C}$, and the involution is $(t, v) \mapsto (-t, \bar v)$. On $\mathbb{C} = \mathbb{R} \oplus i \mathbb{R}$ the conjugation is $1$ on the first summand and $-1$ on the second. So $s^* \eta \cong \varepsilon^1 \oplus \mu$, and $s^* w_1(\eta) = \beta$. Also $s^* c = s^* \pi^* \beta = \beta$. Hence $\lambda = 1$, and $w(\eta) = 1 + c + d$.

Now the tangent bundle. The map $q$ is a local diffeomorphism with $q \tau = q$, so $dq \circ d\tau = dq$. So $dq$ gives a map from the quotient of $TY$ by $d\tau$ to $TP$, and it is an isomorphism on each fibre. Also $TY = \mathrm{pr}_1^* TS^1 \oplus \mathrm{pr}_2^* T\mathbb{C}P^2$, and $d\tau$ respects this sum.

The field $t \mapsto i t$ on $S^1$ has no zero. The map $t \mapsto -t$ sends its value at $t$ to $-i t = i (-t)$, its value at $-t$. So the first summand gives a trivial line bundle $\varepsilon^1$ over $P$.

For the second summand we use the solution of @exr:clsp-tangent-gr, whose argument holds for $\mathbb{F} = \mathbb{C}$ without change. It gives $T_Q \mathcal{P} \cong \operatorname{Hom}_{\mathbb{C}}(L, L^\perp)$ by $X \mapsto X|_L$, where $L$ is the image of $Q$. Let $\kappa$ be the conjugation of $\mathbb{C}^3$, so $\bar Q = \kappa Q \kappa$. The differential of $Q \mapsto \kappa Q \kappa$ is $X \mapsto \kappa X \kappa$. So on $\operatorname{Hom}_{\mathbb{C}}(L, L^\perp)$ it is $\varphi \mapsto \kappa \varphi \kappa$. As in part 2 of @prop:swhc-projective, this gives an isomorphism
$$ T\mathbb{C}P^2 \oplus \operatorname{Hom}_{\mathbb{C}}(H, H) \cong \operatorname{Hom}_{\mathbb{C}}(H, \mathbb{C}^3) = \bigoplus_{m=1}^3 \operatorname{Hom}_{\mathbb{C}}(H, \mathbb{C} e_m) . $$
It commutes with the maps $\varphi \mapsto \kappa \varphi \kappa$ on all terms, since $\kappa$ maps $L^\perp$ to $\bar L^\perp$ and $\kappa e_m = e_m$.

We find the quotients of the terms. On $\operatorname{Hom}_{\mathbb{C}}(L, L)$ the map sends $\mathrm{id}$ to $\mathrm{id}$ and $i \, \mathrm{id}$ to $\kappa \, i \, \kappa = -i \, \mathrm{id}$. So the quotient of $\mathrm{pr}_2^* \operatorname{Hom}_{\mathbb{C}}(H, H)$ is $\varepsilon^1 \oplus \xi$. On $\operatorname{Hom}_{\mathbb{C}}(L, \mathbb{C})$ write $\varphi = \langle \cdot, v \rangle$ with $v \in L$, where $\langle u, v \rangle = \sum_m u_m \bar v_m$. Then
$$ (\kappa \varphi \kappa)(u) = \overline{\langle \bar u, v \rangle} = \langle u, \bar v \rangle . $$
So $v \mapsto \langle \cdot, v \rangle$ is a real linear isomorphism $H \to \operatorname{Hom}_{\mathbb{C}}(H, \mathbb{C})$, and it turns $v \mapsto \bar v$ into $\varphi \mapsto \kappa \varphi \kappa$. Hence the quotient of each $\mathrm{pr}_2^* \operatorname{Hom}_{\mathbb{C}}(H, \mathbb{C} e_m)$ is $\eta$. Let $V$ be the quotient of $\mathrm{pr}_2^* T\mathbb{C}P^2$. Then $TP \cong \varepsilon^1 \oplus V$ and $V \oplus \varepsilon^1 \oplus \xi \cong 3 \eta$. So $TP \oplus \varepsilon^1 \oplus \xi \cong \varepsilon^1 \oplus 3 \eta$.

(e) The Whitney formula and (d) give $w(P) \, (1 + c) = (1 + c + d)^3$. Since $(1 + c)^2 = 1 + c^2 = 1$, the class $1 + c$ is its own inverse, and $w(P) = (1 + c)(1 + c + d)^3$. Squaring is additive, so $(1 + c + d)^2 = 1 + c^2 + d^2 = 1 + d^2$. With $d^3 = 0$,
$$ (1 + c + d)^3 = (1 + d^2)(1 + c + d) = 1 + c + d + d^2 + c d^2 . $$
The product with $c$ is $c + c d + c d^2$, since $c^2 = 0$. So $w(P) = 1 + d + c d + d^2$. In particular $w_2 = d$ and $w_3 = c d$, so $w_2 w_3 = c d^2$, the basis element of degree $5$. The manifold $P$ is connected, since $H^0(P)$ has the basis $1$. So $\langle c d^2, [P] \rangle = 1$, as in Section 2.8, and $w_2 w_3 [P] = 1$. By @prop:swhc-boundary, $P$ does not bound, so $[P] \neq 0$ in $\mathfrak{N}_5$. Since $w_1(P) = 0$, the manifold $P$ is also orientable.
:::

::: solution exr:swhc-gr24
Write $G = \operatorname{Gr}_2(\mathbb{R}^4)$, and let $Q$ be the left side of @eq:swhc-gr2-map for $N = 4$.

*The size of $Q$.* Here $v_3 = w_1^3$ and $v_4 = w_1^4 + w_1^2 w_2 + w_2^2$. So in $Q$ we have $w_1^3 = 0$ and $w_2^2 = w_1^2 w_2 + w_1^4 = w_1^2 w_2$. The second rule lowers the power of $w_2$. So each monomial is equal in $Q$ to $0$ or to one of $1$, $w_1$, $w_1^2$, $w_2$, $w_1 w_2$ and $w_1^2 w_2$. Hence the dimensions of $Q$ in the degrees $0, \dots, 4$ are at most $1, 1, 2, 1, 1$, and $Q$ is $0$ above degree $4$.

*The size of $H^*(G)$.* The six Schubert symbols for $G$ give cells of the dimensions $0, 1, 2, 2, 3, 4$, by @thm:clsp-schubert. By @prop:coh-cellular, the dimensions of $H^*(G)$ are at most $1, 1, 2, 1, 1$, and $0$ above degree $4$.

*Independence in degree $2$.* Let $g_1 \colon \mathbb{R}P^1 \times \mathbb{R}P^1 \to G$ send $(L, L')$ to $L \oplus L'$, with $L \subseteq \mathbb{R}^2 \times 0$ and $L' \subseteq 0 \times \mathbb{R}^2$. Let $g_2 \colon \mathbb{R}P^2 \to G$ send $L \subseteq \mathbb{R}^3 \times 0$ to $L \oplus \mathbb{R} e_4$. Part 1 of @prop:clsp-tautological identifies $G$ with the space of the projections. There the maps are $(x x^T, y y^T) \mapsto \operatorname{diag}(x x^T, y y^T)$ and $x x^T \mapsto \operatorname{diag}(x x^T, 1)$, for unit vectors $x$ and $y$. So they are continuous. Their pullbacks of $\gamma$ are $\mathrm{pr}_1^* \gamma^1_1 \oplus \mathrm{pr}_2^* \gamma^1_1$ and $\gamma^1_2 \oplus \varepsilon^1$. By the Whitney formula, $g_1^* w = (1 + a)(1 + b)$ and $g_2^* w = 1 + \alpha$. Hence:

- $g_1^* w_1^2 = (a + b)^2 = a^2 + b^2 = 0$, and $g_1^* w_2 = a b \neq 0$ by @cor:swhc-kunneth;
- $g_2^* w_1^2 = \alpha^2 \neq 0$, and $g_2^* w_2 = 0$.

If $\lambda w_1^2 + \mu w_2 = 0$, then $g_1^*$ gives $\mu = 0$, and $g_2^*$ gives $\lambda = 0$. So $w_1^2$ and $w_2$ form a basis of $H^2(G)$. Also $w_1 \neq 0$, since $g_2^* w_1 = \alpha$.

*Duality.* The space $G$ is a compact smooth $4$-manifold without boundary, by part 1 of @prop:clsp-smooth. It is connected, since it has one cell of dimension $0$. By @prop:pdual-z2-orientable it has a $\mathbb{Z}/2$-orientation, so @thm:pdual-pairing applies with $R = \mathbb{Z}/2$. The relations $w_1^3 = 0$ and $w_2^2 = w_1^2 w_2$ hold in $H^*(G)$ too. So the matrix of the pairing on $H^2(G)$, in the basis $w_1^2, w_2$, is
$$ \begin{pmatrix} 0 & s \\ s & s \end{pmatrix} , \qquad s = \langle w_1^2 w_2, [G] \rangle . $$
The pairing is nondegenerate, so $s \neq 0$. Hence $w_1^2 w_2 \neq 0$, and it spans $H^4(G)$. Then $w_1 \cdot w_1 w_2 \neq 0$, so $w_1 w_2 \neq 0$, and it spans $H^3(G)$.

*Conclusion.* The image of $Q \to H^*(G)$ contains $1$, $w_1$, $w_1^2$, $w_2$, $w_1 w_2$ and $w_1^2 w_2$, so the map is onto in each degree. By the two bounds, $H^*(G)$ has the dimensions $1, 1, 2, 1, 1$. The space $Q$ has at most these dimensions, and it maps onto $H^*(G)$. So the map is an isomorphism in each degree.
:::
