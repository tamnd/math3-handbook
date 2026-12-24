---
title: The algebra and its limits
---

## Linear combinations modulo the chain rule

We want to compute with flags as with numbers. If a flag $F$ stands for its density in a huge graph, then the chain rule says that $F$ and $\sum_M p(F; M)\, M$ stand for the same number. So we declare them to be equal.

::: definition def:flga-algebra (Flag algebra)
Let $\sigma$ be a type of size $k$. Let $\mathbb{R}\mathcal{F}^\sigma$ be the real vector space whose basis is the set of all $\sigma$-flags of all sizes, up to isomorphism. Its elements are finite linear combinations of flags. Let $\mathcal{K}^\sigma$ be the subspace spanned by all elements
$$ F - \sum_{M \in \mathcal{F}^\sigma_m} p(F; M)\, M , \qquad F \in \mathcal{F}^\sigma_\ell , \quad k \le \ell \le m . $$ {#eq:flga-relations}
The **flag algebra** of $\sigma$ is the quotient space $\mathcal{A}^\sigma = \mathbb{R}\mathcal{F}^\sigma / \mathcal{K}^\sigma$ with the bilinear product that is given for flags $F_1, F_2$ of sizes $\ell_1, \ell_2$ by
$$ F_1 \cdot F_2 = \sum_{M \in \mathcal{F}^\sigma_m} p(F_1, F_2; M)\, M , \qquad m \ge \ell_1 + \ell_2 - k . $$ {#eq:flga-product}
:::

We write a flag and its class in $\mathcal{A}^\sigma$ with the same letter. The product does not name the size $m$, and it is defined through representatives. So there is something to prove.

::: proposition prop:flga-well-defined (The product is well defined)
The product of @def:flga-algebra does not depend on $m$ and not on the representatives. With it $\mathcal{A}^\sigma$ is a commutative and associative algebra, and the flag $1_\sigma$ is its unit.
:::

::: proof
*The size $m$.* Let $\ell_1 + \ell_2 - k \le m \le m'$. We replace each $M \in \mathcal{F}^\sigma_m$ in @eq:flga-product by $\sum_{M'} p(M; M')\, M'$ with $M' \in \mathcal{F}^\sigma_{m'}$. This changes the sum by an element of $\mathcal{K}^\sigma$. The coefficient of $M'$ becomes $\sum_M p(F_1, F_2; M)\, p(M; M')$, and by @eq:flga-chain-pairs this is $p(F_1, F_2; M')$. So the sums for $m$ and $m'$ are equal in $\mathcal{A}^\sigma$.

*The representatives.* The product is bilinear on $\mathbb{R}\mathcal{F}^\sigma$ and symmetric. So it is enough to show that an element @eq:flga-relations with $F = F_1$ and $m = m_1$ times a flag $F_2$ gives 0 in $\mathcal{A}^\sigma$. Take $m \ge m_1 + \ell_2 - k$. We need, for each $M \in \mathcal{F}^\sigma_m$,
$$ p(F_1, F_2; M) = \sum_{N \in \mathcal{F}^\sigma_{m_1}} p(F_1; N)\, p(N, F_2; M) . $$
Choose a random pair $(T, S_2)$ of disjoint sets of nonroots of $M$ with $m_1 - k$ and $\ell_2 - k$ elements, and then a random set $S_1 \subseteq T$ with $\ell_1 - k$ elements. The pair $(S_1, S_2)$ is a random pair of disjoint sets. The right side sorts the choices by the flag $N$ that $T$ spans with the roots, and the left side does not.

*The laws of an algebra.* The product is commutative, since $p(F_1, F_2; M) = p(F_2, F_1; M)$. For the associative law let $p(F_1, F_2, F_3; M)$ be the probability that three random disjoint sets of nonroots give the three flags. Let $M$ have size $m \ge \ell_1 + \ell_2 + \ell_3 - 2k$. As in the last step, $(F_1 \cdot F_2) \cdot F_3$ has the coefficient
$$ \sum_{N} p(F_1, F_2; N)\, p(N, F_3; M) = p(F_1, F_2, F_3; M) $$
at $M$, where $N$ runs over $\mathcal{F}^\sigma_{\ell_1 + \ell_2 - k}$. The right side does not depend on the order of the three flags.

*The unit.* The set that belongs to $1_\sigma$ is empty, so $p(1_\sigma, F; M) = p(F; M)$. So $1_\sigma \cdot F = \sum_M p(F; M)\, M = F$ in $\mathcal{A}^\sigma$.
:::

For $F = 1_\sigma$ the relation @eq:flga-relations says that

$$ 1_\sigma = \sum_{M \in \mathcal{F}^\sigma_m} M \qquad \text{for each } m \ge k . $$ {#eq:flga-unit-sum}

This is the rule that the densities of all flags of one size add up to 1. In the class of all graphs and for $\sigma = 1$ we get $e + \bar e = 1_\sigma$. @ex:flga-products gives the products

$$ e^2 = \alpha_3 + \alpha_5 , \qquad e \bar e = \tfrac12 (\alpha_1 + \alpha_4) , \qquad \bar e^2 = \alpha_0 + \alpha_2 . $$ {#eq:flga-edge-products}

As a test, $e^2 + 2 e \bar e + \bar e^2$ is the sum of all six flags of size 3, and this is $1_\sigma = (e + \bar e)^2$.

@fig:flga-product shows a larger product, which we need in @sec:flga-pentagons.

::: figure fig:flga-product {fig=d7-flga-product width=1}
The product $\alpha_1 \cdot \alpha_2$ in the class of triangle-free graphs. The two flags share only the root, the square. In $\alpha_1$ the root has one neighbor, and in $\alpha_2$ the edge avoids the root. The product is a sum over the five flags of size 5 that contain both on disjoint sets. Three of them have the coefficient $\frac16$, and two have $\frac13$.
:::

::: example ex:flga-five-terms (The five terms of the figure)
Let the edge of $\alpha_2$ be $xy$, and let $z, w$ be the other vertices of $\alpha_1$, with the edge $rz$. In a triangle-free graph $z$ is adjacent to at most one of $x$ and $y$, and so is $w$. If we do not name $x$ and $y$, there are five cases: no new edge; $zx$; $wx$; $zx$ and $wx$; $zx$ and $wy$. These are the five flags $M$ of size 5 with $p(\alpha_1, \alpha_2; M) > 0$.

There are $\binom42 = 6$ choices of the set $S_2$ for $\alpha_2$, and $S_1$ is the rest. The set $S_2$ must be an edge between two vertices that are not neighbors of $r$. In the cases $wx$ and $zx, wx$ both edges $xy$ and $xw$ are possible, and the rest is $\alpha_1$ each time. So the coefficient is $\frac26$. In the case $zx, wy$ the edge $yw$ is possible for $\alpha_2$, but the rest is $\{z, x\}$, which spans $\alpha_4$. So this coefficient is $\frac16$, as in the first two cases.
:::

For a small class $\mathcal{G}$ there may be no $\sigma$-flag of some size $m$. For example, let $\mathcal{G}$ contain no graph with an edge and a third vertex. The type with one edge then has only the flag $1_\sigma$. The sum in @eq:flga-unit-sum is empty for $m \ge 3$, so $1_\sigma = 0$ and $\mathcal{A}^\sigma = 0$. Such types cause no trouble. They carry no information either.

## Limits of graphs

A *sequence of $\sigma$-flags* in this chapter is a sequence $G_1, G_2, \dots$ whose sizes tend to infinity. The densities $p(F; G_i)$ are defined as soon as $G_i$ is large enough.

::: definition def:flga-homomorphism (Positive homomorphism)
A **positive homomorphism** is a linear map $\varphi \colon \mathcal{A}^\sigma \to \mathbb{R}$ with $\varphi(fg) = \varphi(f)\varphi(g)$ for all $f, g$, with $\varphi(1_\sigma) = 1$, and with $\varphi(F) \ge 0$ for each $\sigma$-flag $F$.
:::

By @eq:flga-unit-sum the values $\varphi(M)$ for $M \in \mathcal{F}^\sigma_m$ add up to 1. So $0 \le \varphi(F) \le 1$ for each flag. We can read $\varphi$ as an ideal infinite graph in which $F$ has the density $\varphi(F)$.

::: proposition prop:flga-limit-homomorphism (Limits are positive homomorphisms)
Let $G_1, G_2, \dots$ be a sequence of $\sigma$-flags whose sizes tend to infinity.

1. There is a subsequence for which $p(F; G_i)$ converges for every $\sigma$-flag $F$.
2. If $p(F; G_i)$ converges for every $\sigma$-flag $F$, then $\varphi(F) = \lim_{i \to \infty} p(F; G_i)$ defines a positive homomorphism $\varphi \colon \mathcal{A}^\sigma \to \mathbb{R}$.
:::

::: proof
*Part 1.* For each size there are finitely many $\sigma$-flags, so all flags form a countable list $F_1, F_2, \dots$. All densities are in $[0, 1]$. So there is a subsequence of $(G_i)$ for which the densities of $F_1$ converge. It has a subsequence for which the densities of $F_2$ converge too, and we go on in this way. Now take the first member of the first subsequence, then a later member of the second one, then a still later member of the third one, and so on. From its $j$-th member on, this diagonal sequence is a subsequence of the $j$-th one. So the densities of each $F_j$ converge along it.

*Part 2.* The numbers $\varphi(F)$ extend to a linear map on $\mathbb{R}\mathcal{F}^\sigma$. Take one of the elements in @eq:flga-relations. By @lem:flga-chain we have $p(F; G_i) = \sum_M p(F; M)\, p(M; G_i)$ as soon as $G_i$ has at least $m$ vertices. The sum is finite, so we can pass to the limit, and $\varphi$ is 0 on this element. So $\varphi$ is 0 on $\mathcal{K}^\sigma$, and it gives a linear map on $\mathcal{A}^\sigma$.

Let $F_1, F_2$ be flags of sizes $\ell_1, \ell_2$, let $k$ be the size of $\sigma$, and let $m = \ell_1 + \ell_2 - k$. By @lem:flga-product the numbers $p(F_1; G_i)\, p(F_2; G_i)$ and $p(F_1, F_2; G_i)$ have the same limit. The first limit is $\varphi(F_1) \varphi(F_2)$. By @eq:flga-chain-pairs the second is $\sum_M p(F_1, F_2; M)\, \varphi(M) = \varphi(F_1 \cdot F_2)$. Since both sides are bilinear, $\varphi(fg) = \varphi(f)\varphi(g)$ holds for all $f, g$. Finally $p(1_\sigma; G_i) = 1$ for all $i$, and all densities are at least 0.
:::

We call $\varphi$ the *limit* of the sequence. The converse is true too: each positive homomorphism $\mathcal{A}^\sigma \to \mathbb{R}$ is the limit of a sequence of $\sigma$-flags [@razborov2007]. We state this without proof, and we do not use it. All limits in this chapter come from sequences of graphs.

::: example ex:flga-blowup-limit (The limit of a blow-up)
Let $H$ be a triangle-free graph on $[h]$, and let $G_t = H(t)$ be the blow-up with parts of size $t$ (@def:esst-blowup). Choose $\ell$ random vertices of $G_t$. For $t \to \infty$ their parts become independent random elements $x_1, \dots, x_\ell$ of $[h]$, since two of the vertices are equal only with a probability that tends to 0. So all densities converge, and $\varphi(F)$ is the probability that the graph with $i \sim j$ for $x_i x_j \in E(H)$ is isomorphic to $F$.

Take for $H$ the pentagon $C_5$, and $F = C_5$. The sample is a pentagon only if the five elements are different. (Two vertices in the same part have the same neighbors, and in a pentagon no two vertices do.) So
$$ \varphi(C_5) = \frac{5!}{5^5} = \frac{24}{625} = 0.0384 . $$ {#eq:flga-pentagon-density}
:::

A warning belongs to types that are not empty. Let $(G_i)$ be a sequence of graphs with no marked vertices, and let $\sigma$ have $k \ge 1$ vertices. A single $G_i$ may contain no copy of $\sigma$ at all. Then there is no $\sigma$-flag with the graph $G_i$, and there is no limit on $\mathcal{A}^\sigma$ to speak of. So we never start with a limit on $\mathcal{A}^\sigma$. We start with a limit $\varphi$ on $\mathcal{A}^\emptyset$, which exists for a subsequence of each sequence of graphs. The next section brings the elements of $\mathcal{A}^\sigma$ down to $\mathcal{A}^\emptyset$, and random roots that do not span $\sigma$ will count as 0.

::: check chk:flga-algebra
1. Write $e$ as a combination of the flags $\alpha_0, \dots, \alpha_5$ in the class of all graphs.
2. Let $\varphi$ be a positive homomorphism on $\mathcal{A}^1$ with $\varphi(e) = \frac13$. What are $\varphi(\bar e)$ and $\varphi(\alpha_3 + \alpha_5)$?
3. In @ex:flga-blowup-limit let $H = K_2$. Find $\varphi(F)$ for the four graphs on three vertices.
:::
