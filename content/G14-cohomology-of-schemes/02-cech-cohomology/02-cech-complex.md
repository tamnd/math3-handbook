---
title: The Čech complex
---

## The ordered complex

Let $X$ be a topological space and $\mathfrak{U} = (U_i)_{i \in I}$ an open cover with a totally ordered index set $I$. We write $U_{i_0 \dots i_p} = U_{i_0} \cap \dots \cap U_{i_p}$. A10 defined the Čech complex $\check{C}^\bullet(\mathfrak{U}, \mathcal{G})$ of a presheaf $\mathcal{G}$ of abelian groups. A cochain $c \in \check{C}^p(\mathfrak{U}, \mathcal{G})$ is a family of elements $c_{i_0 \dots i_p} \in \mathcal{G}(U_{i_0 \dots i_p})$, one for each increasing sequence $i_0 < \dots < i_p$, and
$$ (dc)_{i_0 \dots i_{p+1}} = \sum_{k=0}^{p+1} (-1)^k \, c_{i_0 \dots \widehat{i_k} \dots i_{p+1}} , $$ {#eq:cech-d}
where each term is restricted to $U_{i_0 \dots i_{p+1}}$. If $\mathfrak{U}$ is infinite, the family is any element of the product. The empty space has the cover with $I = \varnothing$, and its complex is $0$.

::: definition def:cech-cohomology (Čech cohomology) {lean="none: Mathlib has the complex as CategoryTheory.cechComplexFunctor, and the definition is left to a later pass"}
The **Čech cohomology** of $\mathfrak{U}$ with values in $\mathcal{G}$ is $\check{H}^p(\mathfrak{U}, \mathcal{G}) = H^p(\check{C}^\bullet(\mathfrak{U}, \mathcal{G}))$.
:::

For three sets $U_1, U_2, U_3$ the complex has a term for each set, for each pair and for the triple (@fig:cech-nerve):
$$ \prod_i \mathcal{G}(U_i) \to \mathcal{G}(U_{12}) \times \mathcal{G}(U_{13}) \times \mathcal{G}(U_{23}) \to \mathcal{G}(U_{123}) , \qquad (dc)_{ij} = c_j - c_i , \qquad (dc)_{123} = c_{23} - c_{13} + c_{12} . $$ {#eq:cech-three}

::: figure fig:cech-nerve {fig=g14-cech-nerve width=0.95}
Left: three open sets with their intersections. Right: the triangle that belongs to them. A corner is a set $U_i$, an edge is an intersection $U_{ij}$, and the triangle is $U_{123}$. A cochain of degree $0$, $1$ or $2$ puts a section on each corner, each edge or the triangle.
:::

::: example ex:cech-three-pieces (Space without the origin)
Let $X = \mathbb{A}^3_k \setminus \{0\}$ with the coordinates $x_1, x_2, x_3$ and the cover by $U_i = D(x_i)$. The functions on $U_{i_0 \dots i_p}$ are the combinations of the monomials $x_1^{a_1}x_2^{a_2}x_3^{a_3}$ in which a negative exponent occurs only at the places $i_0, \dots, i_p$. The maps $d$ keep the monomial. So the complex is a direct sum of one small complex for each $(a_1, a_2, a_3) \in \mathbb{Z}^3$. It depends only on the set $N$ of the places with a negative exponent, since the term of $i_0 < \dots < i_p$ is $k$ for $N \subseteq \{i_0, \dots, i_p\}$ and $0$ otherwise.

| $N$ | dimensions in degree $0, 1, 2$ | cohomology |
| --- | --- | --- |
| no place | $3 \to 3 \to 1$ | $k$ in degree $0$ |
| one place | $1 \to 2 \to 1$ | $0$ |
| two places | $0 \to 1 \to 1$ | $0$ |
| all three | $0 \to 0 \to 1$ | $k$ in degree $2$ |

For $N = \{1\}$ the maps are $c_1 \mapsto (c_{12}, c_{13}) = (-c_1, -c_1)$ and $(c_{12}, c_{13}) \mapsto c_{12} - c_{13}$, which is exact. The other rows are similar. So $\check{H}^0 = k[x_1, x_2, x_3]$ and $\check{H}^1 = 0$, and $\check{H}^2$ has the basis $x_1^{-a}x_2^{-b}x_3^{-c}$ with $a, b, c \geq 1$.
:::

## Every order at once

The order of $I$ is a choice, and a map between index sets need not keep it. So we also use sequences that are not increasing.

::: definition def:cech-alternating (Full and alternating cochains) {lean="none: the definition is left to a later pass, with the results that use it"}
The *full Čech complex* $\check{C}_{\mathrm{full}}^\bullet(\mathfrak{U}, \mathcal{G})$ has the terms $\prod \mathcal{G}(U_{i_0 \dots i_p})$ over all sequences $(i_0, \dots, i_p) \in I^{p+1}$, and the differential @eq:cech-d. A cochain $c$ of the full complex is an **alternating cochain** if

1. $c_{i_0 \dots i_p} = 0$ whenever two of the indices are equal, and
2. $c$ changes its sign when we exchange two neighbouring indices.

The alternating cochains of degree $p$ form the group $\check{C}_{\mathrm{alt}}^p(\mathfrak{U}, \mathcal{G})$.
:::

If $2$ is invertible, condition 2 implies condition 1. In characteristic $2$ it does not, so we need both.

The three complexes have different sizes. For three sets and $\mathcal{G}$ with the value $k$ everywhere, the full complex has the dimensions $3, 9, 27, \dots$ and never ends. We compare them with one lemma on sequences, and we use this lemma again for refinements and for products.

Let $L_p(I)$ be the free abelian group on $I^{p+1}$. Let $\partial(i_0, \dots, i_p) = \sum_k (-1)^k (i_0, \dots, \widehat{i_k}, \dots, i_p)$ for $p \geq 1$, and let $\varepsilon : L_0(I) \to \mathbb{Z}$ be the sum of the coefficients. Then $\partial\partial = 0$ and $\varepsilon\partial = 0$. Let $\mathfrak{V} = (V_j)_{j \in J}$ be a second open cover of $X$, and suppose that for each $j \in J$ we have a nonempty set $S(j) \subseteq I$ with $V_j \subseteq U_i$ for all $i \in S(j)$. A homomorphism $\varphi : L_p(J) \to L_q(I)$ is *carried by $S$* if $\varphi(j_0, \dots, j_p)$ contains only sequences with entries in $S(j_0) \cup \dots \cup S(j_p)$. Then we define $\varphi^\ast : \check{C}_{\mathrm{full}}^q(\mathfrak{U}, \mathcal{G}) \to \check{C}_{\mathrm{full}}^p(\mathfrak{V}, \mathcal{G})$ by
$$ (\varphi^\ast c)_{j_0 \dots j_p} = \sum_s n_s \, c_s |_{V_{j_0 \dots j_p}} \qquad \text{for } \varphi(j_0, \dots, j_p) = \sum_s n_s \, s . $$ {#eq:cech-carried}
The restriction makes sense, since $V_{j_0 \dots j_p} \subseteq U_s$ for each sequence $s$ that occurs. For $\mathfrak{V} = \mathfrak{U}$ and $S(i) = \{i\}$ we have $\partial^\ast = d$.

::: lemma lem:cech-carried (Two carried maps are homotopic) {lean="none: the statement is left to a later pass, with the results that use it"}
Let $\varphi, \psi : L_p(J) \to L_p(I)$, for all $p \geq 0$, be carried by $S$ and commute with $\partial$. Let $\varepsilon\varphi = \varepsilon\psi$ on $L_0(J)$. Then $\varphi^\ast$ and $\psi^\ast$ are maps of complexes $\check{C}_{\mathrm{full}}^\bullet(\mathfrak{U}, \mathcal{G}) \to \check{C}_{\mathrm{full}}^\bullet(\mathfrak{V}, \mathcal{G})$, they are homotopic, and the homotopy is natural in $\mathcal{G}$.
:::

::: proof
The rule $\varphi \mapsto \varphi^\ast$ is additive and reverses compositions. So $\varphi^\ast d = d\varphi^\ast$ follows from $\varphi\partial = \partial\varphi$. We construct homomorphisms $h_p : L_p(J) \to L_{p+1}(I)$ that are carried by $S$ with $\partial h_p + h_{p-1}\partial = \varphi - \psi$, where $h_{-1} = 0$. Then $dh^\ast + h^\ast d = \varphi^\ast - \psi^\ast$.

For $a \in I$ let $a \cdot (i_0, \dots, i_p) = (a, i_0, \dots, i_p)$, extended to a homomorphism $L_p(I) \to L_{p+1}(I)$. From the definition of $\partial$ we get
$$ \partial(a \cdot z) = z - a \cdot \partial z \ \text{ for } z \in L_p(I), \ p \geq 1 , \qquad \partial(a \cdot z) = z - \varepsilon(z)(a) \ \text{ for } z \in L_0(I) . $$ {#eq:cech-cone}
Choose $a(j) \in S(j)$ for each $j$, and suppose that $h_0, \dots, h_{p-1}$ exist. For a basis element $\mathbf{j} = (j_0, \dots, j_p)$ put $z = (\varphi - \psi - h_{p-1}\partial)(\mathbf{j})$ and $h_p(\mathbf{j}) = a(j_0) \cdot z$. It is carried by $S$. For $p = 0$ we have $\varepsilon(z) = 0$, so $\partial h_0(\mathbf{j}) = z$. For $p \geq 1$ the condition on $h_{p-1}$ gives
$$ \partial z = (\varphi - \psi)(\partial\mathbf{j}) - \partial h_{p-1}(\partial\mathbf{j}) = h_{p-2}(\partial\partial\mathbf{j}) = 0 . $$
So $\partial h_p(\mathbf{j}) = z$ by @eq:cech-cone, which is the condition on $h_p$.
:::

::: proposition prop:cech-alternating (Three complexes, one cohomology) {lean="none: the statement uses alternating cochains, which this library has not stated yet"}
1. The alternating cochains form a subcomplex of the full complex. The restriction to increasing sequences is an isomorphism $\check{C}_{\mathrm{alt}}^\bullet(\mathfrak{U}, \mathcal{G}) \to \check{C}^\bullet(\mathfrak{U}, \mathcal{G})$ of complexes.
2. The inclusion $\check{C}_{\mathrm{alt}}^\bullet(\mathfrak{U}, \mathcal{G}) \to \check{C}_{\mathrm{full}}^\bullet(\mathfrak{U}, \mathcal{G})$ is a homotopy equivalence. So is the restriction to increasing sequences $\check{C}_{\mathrm{full}}^\bullet(\mathfrak{U}, \mathcal{G}) \to \check{C}^\bullet(\mathfrak{U}, \mathcal{G})$.

In particular the groups $\check{H}^p(\mathfrak{U}, \mathcal{G})$ do not depend on the order of $I$.
:::

::: proof
*Part 1.* Let $c$ be alternating, and let two indices of $(i_0, \dots, i_{p+1})$ be equal, $i_a = i_b$ with $a < b$. In @eq:cech-d the terms with $k \neq a, b$ are $0$. The two sequences without $i_a$ and without $i_b$ differ by moving one entry over $b - a - 1$ neighbours. So the two terms together are $(-1)^a(-1)^{b-a-1}u + (-1)^bu = 0$ with $u = c_{i_0 \dots \widehat{i_b} \dots i_{p+1}}$. Now exchange the neighbours at the places $m$ and $m + 1$. The terms with $k \neq m, m + 1$ change the sign. The terms with $k = m$ and $k = m + 1$ change places, and their signs $(-1)^m$ and $(-1)^{m+1}$ are opposite. So $dc$ is alternating. An alternating cochain is determined by its values on increasing sequences. These values can be any, since we sort a sequence without equal entries by exactly one permutation and use its sign.

*Part 2.* Let $\sigma : L_p(I) \to L_p(I)$ send a sequence with two equal entries to $0$, and any other sequence to the sorted sequence times the sign of the sorting permutation. It is carried by $S(i) = \{i\}$, and $\varepsilon\sigma = \varepsilon$. By definition $\sigma^\ast$ is the restriction to increasing sequences, followed by the inverse of the isomorphism in part 1. Hence $\sigma^\ast d = d\sigma^\ast$ for all covers and presheaves. Take all $U_i$ equal to one point and $\mathcal{G}$ with the value $\mathbb{Z}$. Then the cochains are all homomorphisms $L_p(I) \to \mathbb{Z}$, so $\partial\sigma = \sigma\partial$. By @lem:cech-carried the map $\sigma^\ast$ is homotopic to the identity. It has its image in the alternating cochains and is the identity on them. So the inclusion and $\sigma^\ast$ are inverse to each other up to homotopy. The last claim follows with part 1.
:::

From now on a class in $\check{H}^p(\mathfrak{U}, \mathcal{G})$ can be given by a cocycle of any of the three complexes.

## Finer covers

A cover $\mathfrak{V} = (V_j)_{j \in J}$ is a *refinement* of $\mathfrak{U}$ if there is a map $\lambda : J \to I$ with $V_j \subseteq U_{\lambda(j)}$ for all $j$. It gives the map of complexes
$$ \lambda^\ast : \check{C}_{\mathrm{full}}^\bullet(\mathfrak{U}, \mathcal{G}) \to \check{C}_{\mathrm{full}}^\bullet(\mathfrak{V}, \mathcal{G}) , \qquad (\lambda^\ast c)_{j_0 \dots j_p} = c_{\lambda(j_0) \dots \lambda(j_p)} |_{V_{j_0 \dots j_p}} , $$ {#eq:cech-refine}
which sends alternating cochains to alternating ones.

::: proposition prop:cech-refinement (Refinement) {lean="none: the statement is left to a later pass, with the results that use it"}
The map $\check{H}^p(\mathfrak{U}, \mathcal{G}) \to \check{H}^p(\mathfrak{V}, \mathcal{G})$ that is induced by $\lambda$ does not depend on the choice of $\lambda$. If each of the two covers is a refinement of the other, then it is an isomorphism.
:::

::: proof
Let $\mu$ be a second choice, and put $S(j) = \{\lambda(j), \mu(j)\}$. The homomorphisms $(j_0, \dots, j_p) \mapsto (\lambda(j_0), \dots, \lambda(j_p))$, and the same with $\mu$, satisfy the hypotheses of @lem:cech-carried. So $\lambda^\ast$ and $\mu^\ast$ are homotopic. If $\mathfrak{U}$ is also a refinement of $\mathfrak{V}$, the composites of the two maps belong to refinements of $\mathfrak{U}$ by $\mathfrak{U}$ and of $\mathfrak{V}$ by $\mathfrak{V}$. There we may choose the identity.
:::

## The complex of sheaves

Now let $\mathcal{F}$ be a sheaf of abelian groups on $X$. For $V \subseteq X$ open, $\mathfrak{U} \cap V$ is the cover of $V$ by the sets $U_i \cap V$. The groups $\check{C}^p(\mathfrak{U} \cap V, \mathcal{F})$ are the sections over $V$ of a sheaf $\check{\mathcal{C}}^p(\mathfrak{U}, \mathcal{F})$. It is the product of the direct images $j_\ast(\mathcal{F}|_{U_{i_0 \dots i_p}})$ under the inclusions $j : U_{i_0 \dots i_p} \to X$.

::: lemma lem:cech-resolution (The Čech resolution) {lean="none: the statement uses the complex of sheaves of a cover, which this library has not stated yet"}
The sequence of sheaves
$$ 0 \to \mathcal{F} \to \check{\mathcal{C}}^0(\mathfrak{U}, \mathcal{F}) \to \check{\mathcal{C}}^1(\mathfrak{U}, \mathcal{F}) \to \cdots $$ {#eq:cech-resolution}
is exact. More precisely, let $V$ be an open set that lies in one $U_j$. Then the complex of the sections over $V$ is homotopic to $0$. If $\mathcal{F}$ is flasque, then so are all $\check{\mathcal{C}}^p(\mathfrak{U}, \mathcal{F})$.
:::

::: proof
We use alternating cochains. For $p \geq 1$ and a cochain $c$ of degree $p$ on $V$ put $(hc)_{i_0 \dots i_{p-1}} = c_{j i_0 \dots i_{p-1}}$. This is a section over $V \cap U_{i_0 \dots i_{p-1}}$, since $V \subseteq U_j$. For $p = 0$ let $hc = c_j \in \mathcal{F}(V)$. The cochain $hc$ is alternating, and
$$ (hdc)_{i_0 \dots i_p} = (dc)_{j i_0 \dots i_p} = c_{i_0 \dots i_p} - \sum_{k=0}^{p} (-1)^k c_{j i_0 \dots \widehat{i_k} \dots i_p} = c_{i_0 \dots i_p} - (dhc)_{i_0 \dots i_p} . $$ {#eq:cech-homotopy}
For $p = 0$ the sum is $c_j$, the image of $hc$ in $\check{C}^0$. So $hd + dh = 1$ in all degrees $p \geq 0$, and for $s \in \mathcal{F}(V)$ the family $(s|_{V \cap U_i})_i$ has the image $s$ under $h$. The sets $V$ that lie in some $U_j$ are a basis of the topology, so the sequence of sheaves is exact. Restrictions to open sets, direct images and products of flasque sheaves are flasque. This gives the last claim.
:::

The homotopy uses the index $j$, so it exists over $V \subseteq U_j$ and not over $X$. Over $X$ the complex has the cohomology $\check{H}^p(\mathfrak{U}, \mathcal{F})$, which need not be $0$.

## From Čech classes to cohomology classes

Let $\mathcal{F} \to \mathcal{C}^\bullet(\mathcal{F})$ be the Godement resolution. The groups $H^i(\Gamma(X, \mathcal{C}^\bullet(\mathcal{F})))$ are an exact delta functor by @prop:shfc-godement, and they are $0$ for $i > 0$ and $\mathcal{F}$ injective. So by @cor:drvf-universal they are the groups $H^i(X, \mathcal{F})$, together with the connecting maps. In this chapter we always compute with this resolution. Consider the double complex $K^{p,q} = \check{C}^p(\mathfrak{U}, \mathcal{C}^q(\mathcal{F}))$ and the two maps of complexes
$$ \check{C}^\bullet(\mathfrak{U}, \mathcal{F}) \xrightarrow{\ \alpha\ } \operatorname{Tot}(K) \xleftarrow{\ \beta\ } \Gamma(X, \mathcal{C}^\bullet(\mathcal{F})) . $$ {#eq:cech-map}
The map $\alpha$ comes from $\mathcal{F} \to \mathcal{C}^0(\mathcal{F})$. The map $\beta$ sends a section to the family of its restrictions in $K^{0,q}$. Each $\mathcal{C}^q(\mathcal{F})$ is flasque, so by part 1 of @thm:grss-cech the row $K^{\bullet,q}$ has only the cohomology $\Gamma(X, \mathcal{C}^q(\mathcal{F}))$, in degree $0$. By @cor:chcx-rows-qis $\beta$ is a quasi-isomorphism. So we get the *comparison map*
$$ \kappa^i = H^i(\beta)^{-1} H^i(\alpha) : \check{H}^i(\mathfrak{U}, \mathcal{F}) \to H^i(X, \mathcal{F}) . $$ {#eq:cech-kappa}
In the spectral sequence of @thm:grss-cech it is the map $E_2^{i,0} \to H^i(X, \mathcal{F})$ at the edge.

::: proposition prop:cech-map (Rules for the comparison map) {lean="none: the statement uses the comparison of Čech cohomology with sheaf cohomology, which Mathlib does not have"}
1. The map $\kappa^0$ is the identity of $\Gamma(X, \mathcal{F})$. All $\kappa^i$ are natural in $\mathcal{F}$. If $\mathcal{F}$ is a module over a sheaf of rings $\mathcal{O}_X$, they are linear over $\Gamma(X, \mathcal{O}_X)$.
2. The full complex gives the same map. If $\mathfrak{V}$ is a refinement of $\mathfrak{U}$ by $\lambda$, then $\kappa_{\mathfrak{V}}\lambda^\ast = \kappa_{\mathfrak{U}}$. The maps $\kappa$ for $X$ and for an open subset $W$, with the cover $\mathfrak{U} \cap W$, commute with the restrictions to $W$.
3. Let $0 \to \mathcal{F}' \to \mathcal{F} \to \mathcal{F}'' \to 0$ be an exact sequence of sheaves such that the sections over all $U_{i_0 \dots i_p}$ form exact sequences too. Then $0 \to \check{C}^\bullet(\mathfrak{U}, \mathcal{F}') \to \check{C}^\bullet(\mathfrak{U}, \mathcal{F}) \to \check{C}^\bullet(\mathfrak{U}, \mathcal{F}'') \to 0$ is exact, and $\kappa$ commutes with the connecting maps.
:::

::: proof
All constructions in @eq:cech-map are functors of $\mathcal{F}$, and they are linear for modules (@thm:shfc-compare). For the full complex the rows still have the right cohomology by @prop:cech-alternating, and the restriction to increasing sequences commutes with $\alpha$ and $\beta$. The map $\lambda^\ast$ on the full complexes with values in $\mathcal{F}$ and in all $\mathcal{C}^q(\mathcal{F})$ commutes with $\alpha$ and $\beta$ too. So do the restrictions to $W$, since $\mathcal{C}^q(\mathcal{F})|_W = \mathcal{C}^q(\mathcal{F}|_W)$. In part 3 a product of exact sequences is exact, and the functors $\mathcal{C}^q$ are exact on the sections over each open set. So $\alpha$ and $\beta$ are maps of short exact sequences of complexes, and these commute with the connecting maps.
:::

In degree $1$ the comparison map is always injective, and its cokernel lies in $\prod_j H^1(U_j, \mathcal{F})$ (@eq:grss-cech-h1). The next lemma says this for every degree $i$ in which the lower groups of the intersections are $0$.

::: lemma lem:cech-low (Classes that vanish on the pieces) {lean="none: the statement uses the comparison of Čech cohomology with sheaf cohomology, which Mathlib does not have"}
Let $i \geq 1$, and let $H^q(U_{i_0 \dots i_p}, \mathcal{F}) = 0$ for all $q$ with $0 < q < i$ and all $i_0 < \dots < i_p$. Then $\kappa^q$ is an isomorphism for $q < i$, and the sequence
$$ 0 \to \check{H}^i(\mathfrak{U}, \mathcal{F}) \xrightarrow{\ \kappa\ } H^i(X, \mathcal{F}) \to \prod_{j \in I} H^i(U_j, \mathcal{F}) $$ {#eq:cech-low}
is exact, where the last map is the restriction to the sets $U_j$.
:::

::: proof
Take the first spectral sequence of $K$ (@thm:dbcx-double). It belongs to the filtration $F^m$ of $\operatorname{Tot}(K)$ by the parts with $p \geq m$. The columns give $E_1^{p,q} = \prod H^q(U_{i_0 \dots i_p}, \mathcal{F})$ and $E_2^{p,0} = \check{H}^p(\mathfrak{U}, \mathcal{F})$, and $E_r^{p,q} = 0$ for $0 < q < i$. Let $n \leq i$. A differential into $E_r^{n,0}$ with $r \geq 2$ starts at $E_r^{n-r,r-1}$. This is $0$, since either $n - r < 0$ or $0 < r - 1 < i$. So $E_\infty^{n,0} = \check{H}^n(\mathfrak{U}, \mathcal{F})$. It is the subgroup $F^nH^n$ of $H^n = H^n(\operatorname{Tot}(K))$, and the inclusion is induced by $\alpha$. Hence $\kappa^n$ is injective.

The other layers of the filtration of $H^n$ are the groups $E_\infty^{p,n-p}$ with $p < n$. They are $0$ if $0 < n - p < i$. For $n < i$ this holds for all $p < n$, so $\kappa^n$ is onto. For $n = i$ it holds for $0 < p < i$, so $F^1H^i = F^iH^i$ is the image of $\kappa^i$. And $F^1H^i$ is the kernel of $H^i \to E_\infty^{0,i} \subseteq E_1^{0,i} = \prod_j H^i(U_j, \mathcal{F})$. This map is induced by the projection of $\operatorname{Tot}(K)$ to its column $p = 0$. The composite of $\beta$ with this projection restricts a section of $\mathcal{C}^q(\mathcal{F})$ to the sets $U_j$. So the map is the restriction of classes.
:::

::: check chk:cech-complex

1. For a cover with four sets, how many terms does $\check{C}^p$ have for $p = 0, 1, 2, 3$? How many has the full complex in these degrees?
2. A cochain $c$ of degree $1$ is a cocycle of the full complex. Show that $c_{ii} = 0$ and $c_{ij} = -c_{ji}$. So each such cocycle is alternating.
3. The sets $U_1$ and $U_2$ cover $X$. Which sequence is @eq:cech-low for $i = 1$? Compare with the sequence of Mayer and Vietoris.
:::
