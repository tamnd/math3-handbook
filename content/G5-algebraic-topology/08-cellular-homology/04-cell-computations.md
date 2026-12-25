---
title: Computations
---

The boundary formula turns each computation into a count of preimages with signs. One device does most of the work. Let $f \colon S^n \to S^n$, and let $g$ be a homeomorphism of $S^n$ with $f \circ g = f$. If $x$ is an isolated preimage of a point, so is $g(x)$. Near $g(x)$ the map $f$ equals $f \circ g^{-1}$, and $g^{-1}$ maps the local group at $g(x)$ to the local group at $x$ by its local degree. This local degree is $\deg g^{-1} = \deg g$, by @lem:cell-local-sum, since a homeomorphism covers each point once. So
$$ \deg f |_{g(x)} = \deg g \cdot \deg f |_{x} . $$ {#eq:cell-symmetric}
In words, a symmetry of degree $1$ copies the local degree, and a symmetry of degree $-1$ reverses it.

## Projective spaces

By @prop:cw-projective, $\mathbb{R}P^n$ has one cell $e_k$ in each dimension $0 \le k \le n$, and the attaching map of $e_k$ is the quotient map $\varphi \colon S^{k-1} \to \mathbb{R}P^{k-1}$. So $C^{\mathrm{CW}}_k(\mathbb{R}P^n) = \mathbb{Z}$ for $0 \le k \le n$, and each $d_k$ is multiplication by one integer.

::: proposition prop:cell-rpn (Real projective spaces) {lean="none: the statement uses the cellular chain complex, which this library has not defined yet"}
The cellular boundary $d_k \colon C^{\mathrm{CW}}_k(\mathbb{R}P^n) \to C^{\mathrm{CW}}_{k-1}(\mathbb{R}P^n)$ is multiplication by $\pm (1 + (-1)^k)$, that is, by $0$ for $k$ odd and by $\pm 2$ for $k$ even. Hence
$$ H_k(\mathbb{R}P^n) \cong \begin{cases} \mathbb{Z} & k = 0, \text{ or } k = n \text{ odd}, \\ \mathbb{Z}/2 & k \text{ odd}, \ 0 < k < n, \\ 0 & \text{otherwise}. \end{cases} $$
:::

::: proof
For $k = 1$, the $1$-cell is a loop at the one vertex, so $d_1 = 0$ by part 2 of @thm:cell-boundary-formula. Let $k \ge 2$, and let $f = q \circ \varphi \colon S^{k-1} \to \mathbb{R}P^{k-1} / \mathbb{R}P^{k-2} \cong S^{k-1}$. The map $\varphi$ sends $x$ and $-x$ to the same line, so $f \circ a = f$ for the antipodal map $a$ of $S^{k-1}$. A point $y$ of the open cell $e_{k-1}$ has two preimages $x$ and $-x$, one in each open hemisphere $x_{k-1} > 0$ and $x_{k-1} < 0$.

On the open upper hemisphere, $\varphi$ is a homeomorphism onto the open cell $e_{k-1}$, by the proof of @prop:cw-projective. And $q$ maps the open cell homeomorphically onto the sphere minus the collapsed point. So $f$ maps a neighbourhood of $x$ homeomorphically onto a neighbourhood of $y$, and $\deg f |_x = \varepsilon = \pm 1$. By @eq:cell-symmetric and part 1 of @prop:cell-antipodal, $\deg f |_{-x} = \deg a \cdot \varepsilon = (-1)^k \varepsilon$. So $d_k = \deg f = \varepsilon (1 + (-1)^k)$ by @lem:cell-local-sum and @thm:cell-boundary-formula. For odd $k \ge 3$ there is a shorter way: $d_{k-1} d_k = 0$ and $d_{k-1} = \pm 2$ is injective, so $d_k = 0$.

The cellular complex is
$$ 0 \to \mathbb{Z} \xrightarrow{d_n} \cdots \xrightarrow{0} \mathbb{Z} \xrightarrow{\pm 2} \mathbb{Z} \xrightarrow{0} \mathbb{Z} \xrightarrow{\pm 2} \mathbb{Z} \xrightarrow{0} \mathbb{Z} \to 0 , $$
with $d_k = 0$ for $k$ odd. For $0 < k < n$ odd, $\ker d_k = \mathbb{Z}$ and $\operatorname{im} d_{k+1} = 2 \mathbb{Z}$, which gives $\mathbb{Z}/2$. For $0 < k \le n$ even, $\ker d_k = 0$. For $k = n$ odd, $\ker d_n = \mathbb{Z}$ and nothing comes from above. And $H_0 = \mathbb{Z}$, since $d_1 = 0$. @thm:cell-cellular-singular gives the singular groups.
:::

@fig:cell-rpn-boundary shows the two preimages for $k = 2$ and $k = 3$. For $k = 3$ the antipodal map of $S^2$ has degree $-1$, so the two hemispheres cover the cell $e_2$ with opposite signs and cancel. For $k = 2$ the antipodal map of $S^1$ is a rotation, and the boundary circle of the disc runs twice round $\mathbb{R}P^1$ in the same direction. This is the word $a a$ of @fig:cw-rp2.

::: figure fig:cell-rpn-boundary {fig=g5-cell-rpn-boundary width=0.9}
The attaching map of the $k$-cell of $\mathbb{R}P^n$ seen through two hemispheres. (a) For $k = 2$, both halves of the circle $S^1$ go once round $\mathbb{R}P^1$ in the same direction, and $d_2 = 2$. (b) For $k = 3$, the two hemispheres of $S^2$ map onto the $2$-cell, and the antipodal map, of degree $-1$, matches them with opposite orientations, so $d_3 = 1 - 1 = 0$.
:::

So $\mathbb{R}P^5$ has the homology $\mathbb{Z}$, $\mathbb{Z}/2$, $0$, $\mathbb{Z}/2$, $0$, $\mathbb{Z}$, and $\mathbb{R}P^4$ has $\mathbb{Z}$, $\mathbb{Z}/2$, $0$, $\mathbb{Z}/2$, $0$. The top group $H_n(\mathbb{R}P^n)$ is $\mathbb{Z}$ for $n$ odd and $0$ for $n$ even. Chapter 11 reads this as orientability: $\mathbb{R}P^n$ is orientable exactly when $n$ is odd.

::: proposition prop:cell-cpn (Complex projective spaces) {lean="none: the statement uses the cellular chain complex, which this library has not defined yet"}
$H_k(\mathbb{C}P^n) \cong \mathbb{Z}$ for $k = 0, 2, \ldots, 2n$, and $H_k(\mathbb{C}P^n) = 0$ for all other $k$.
:::

::: proof
By @prop:cw-projective, $\mathbb{C}P^n$ has one cell in each even dimension $0, 2, \ldots, 2n$ and none in odd dimensions. Each $d_k$ starts or ends at a zero group, so all boundaries are $0$, and $H^{\mathrm{CW}}_k = C^{\mathrm{CW}}_k$. Then use @thm:cell-cellular-singular.
:::

No attaching map is examined in this proof. Singular chains could not give $H_k(\mathbb{C}P^n)$ so quickly, and even the simplicial complex of $\mathbb{C}P^2$ with the fewest vertices has $9$ of them and $36$ four-simplices. The package `cellular` builds both families of complexes.

::: algorithm alg:cell-projective (The cellular complexes of projective spaces)
1. input: $n \ge 1$ and the field $\mathbb{R}$ or $\mathbb{C}$
2. for $\mathbb{R}$: put $c_k = 1$ for $0 \le k \le n$, and let $D_k$ be the $1 \times 1$ matrix $(1 + (-1)^k)$ for $1 \le k \le n$
3. for $\mathbb{C}$: put $c_k = 1$ for $k$ even with $0 \le k \le 2n$ and $c_k = 0$ for $k$ odd, and let each $D_k$ be the empty or zero matrix of size $c_{k-1} \times c_k$
4. return the homology of the complex $(c, D)$ by @alg:shom-homology
:::

The functions `RPn` and `CPn` of `examples/G5/cellular/cellular.go` follow @alg:cell-projective, and `Homology` calls the Smith normal form of Chapter 6. The tests check the homology of $\mathbb{R}P^3$, $\mathbb{R}P^4$, $\mathbb{R}P^5$ and $\mathbb{C}P^3$ against @prop:cell-rpn and @prop:cell-cpn. They also check that $\chi$ from the cells of $\mathbb{R}P^n$ and $\mathbb{C}P^n$ is right for $n \le 10$.

## Lens spaces

Let $L$ be the lens space of @prop:cw-lens, the orbit space of the action of $\mathbb{Z}/m$ on $S^{2n-1} \subseteq \mathbb{C}^n$ by $g(z) = (\zeta^{r_1} z_1, \ldots, \zeta^{r_n} z_n)$, with $\zeta = e^{2 \pi i / m}$ and each $r_i$ prime to $m$. It has one cell in each dimension $0, 1, \ldots, 2n - 1$, and $L(m, r)$ is the case $n = 2$, $r_1 = 1$, $r_2 = r$. The $(2k - 2)$-cell is the set of the orbits $\pi(z)$ with $z_j = 0$ for $j > k$ and $z_k$ real and positive. The orbit of a positive real number $z_k$ under $g$ consists of $m$ rays, since $r_k$ is prime to $m$.

So the open $(2k - 1)$-cell is $\pi(W)$, where $W$ is the set of points of $S^{2k-1}$ with $0 < \arg z_k < 2 \pi / m$. Two points of $W$ in one orbit differ by $g^j$ with $j r_k \equiv 0 \pmod m$, so $g^j$ is the identity. Thus $\pi$ maps $W$ homeomorphically onto the open cell, and $g^0 W, \ldots, g^{m-1} W$ are disjoint.

The $2k$-cell is attached by the orbit map $\pi \colon S^{2k-1} \to \pi(S^{2k-1})$ (@prop:cw-lens). Collapse the complement of the open $(2k - 1)$-cell, and call the composite $f$. A point $y$ of the open cell has $m$ preimages, one in each set $g^j W$. Each map $g^j$ is homotopic to the identity, by $t \mapsto (e^{2 \pi i t j r_1 / m} z_1, \ldots, e^{2 \pi i t j r_k / m} z_k)$, so $\deg g^j = 1$. The map $f$ sends $W$ homeomorphically onto the sphere minus the collapsed point, so its local degree at the preimage in $W$ is some $\varepsilon = \pm 1$. Since $f \circ g = f$, @eq:cell-symmetric shows that all $m$ local degrees equal $\varepsilon$. So $d_{2k} = \pm m$ for $1 \le k \le n - 1$.

The odd boundaries $d_{2k-1}$ are $0$. For $k = 1$ this is part 2 of @thm:cell-boundary-formula, since $L$ has one vertex. For $k \ge 2$, $d_{2k-2} d_{2k-1} = 0$ and $d_{2k-2} = \pm m$ is injective, so $d_{2k-1} = 0$. @exr:cell-lens finds the same from the two hemispheres of part 3 of @prop:cw-lens. So the cellular complex of $L$ is
$$ 0 \to \mathbb{Z} \xrightarrow{0} \mathbb{Z} \xrightarrow{\pm m} \mathbb{Z} \xrightarrow{0} \cdots \xrightarrow{\pm m} \mathbb{Z} \xrightarrow{0} \mathbb{Z} \to 0 , $$
and $H_k(L)$ is $\mathbb{Z}$ for $k = 0$ and $k = 2n - 1$, $\mathbb{Z}/m$ for $k$ odd with $0 < k < 2n - 1$, and $0$ otherwise. For $L(m, r)$ this is $\mathbb{Z}$, $\mathbb{Z}/m$, $0$, $\mathbb{Z}$, whatever $r$ is. Homology does not tell $L(5, 1)$ from $L(5, 2)$, although they do not even have the same homotopy type. For $m = 2$ the list is that of $\mathbb{R}P^{2n-1}$. The function `Lens` builds this complex from $m$ and $n$ only, since the boundaries do not depend on the $r_i$. The tests check the cases $m = 5$, $n = 2$, which covers every $L(5, r)$, and $m = 3$, $n = 3$.

## Closed surfaces

Let $w$ be a word of a polygon (@def:cw-polygon-word), with $E$ letters, and let $X_w$ be its surface. By @prop:cw-word-surface, $X_w$ is a CW complex with $V$ vertices, the $E$ edges and one $2$-cell. Call a letter $x$ *twisted* in $w$ if it occurs twice with the same exponent, so that $w$ is orientable when no letter is twisted.

::: proposition prop:cell-surfaces (Closed surfaces) {lean="none: the statement uses the cellular chain complex, which this library has not defined yet"}
Let $w$ be a word of a polygon with $E$ letters, whose surface $X_w$ has $V$ vertices, and let $e$ be the $2$-cell.

1. $d_2(e) = \sum \pm 2 x$, the sum over the twisted letters $x$ of $w$, with the sign $+$ when $x$ occurs as $x \ldots x$ and $-$ when it occurs as $x^{-1} \ldots x^{-1}$.
2. If $w$ is orientable, then $H_2(X_w) \cong \mathbb{Z}$, and the class $[X_w]$ with $j_2 [X_w] = e$ generates it. Also $H_1(X_w) \cong \mathbb{Z}^{E - V + 1}$.
3. If $w$ is not orientable, then $H_2(X_w) = 0$ and $H_1(X_w) \cong \mathbb{Z}^{E - V} \oplus \mathbb{Z}/2$.

In particular $H_*(S^2) = (\mathbb{Z}, 0, \mathbb{Z})$, $H_*(M_g) = (\mathbb{Z}, \mathbb{Z}^{2g}, \mathbb{Z})$ and $H_*(N_h) = (\mathbb{Z}, \mathbb{Z}^{h-1} \oplus \mathbb{Z}/2, 0)$.
:::

::: proof
For part 1, apply @thm:cell-boundary-formula with the local degrees of @sec:cell-cellular. A point inside the edge $x$ has one preimage on each of the two sides of the polygon labelled $x$. Near each, the attaching map runs along the edge, forwards for the letter $x$ and backwards for $x^{-1}$. This gives the local degrees $+1$ and $-1$, so the coefficient of $x$ is the sum of the two exponents. It is $2$ for a letter that occurs as $x \ldots x$, $-2$ for one that occurs as $x^{-1} \ldots x^{-1}$, and $0$ for an untwisted letter.

The $1$-skeleton is a connected graph, since the boundary of the polygon is one closed path through all vertices and edges. So $H_0 \cong \mathbb{Z}$, and $d_1$ has the rank $V - 1$. Its kernel $K$ has the rank $E - V + 1$. It is a direct summand of $\mathbb{Z}^E$, since $\mathbb{Z}^E / K$ embeds in the free abelian group $\mathbb{Z}^V$.

If $w$ is orientable, then $d_2 = 0$. So $H_2 = \ker d_2 = \mathbb{Z} e$, and the injective map $j_2$ of the proof of @thm:cell-cellular-singular sends a generator to $e$. Also $H_1 = K \cong \mathbb{Z}^{E - V + 1}$.

If $w$ is not orientable, let $u = \sum \pm x$ be the sum of its twisted letters, with the signs of part 1. Then $d_2(e) = 2 u \neq 0$, so $\ker d_2 = 0$ and $H_2 = 0$. Since $d_1(2 u) = 0$, also $u \in K$. The vector $u$ has an entry $\pm 1$, so $\mathbb{Z}^E / \mathbb{Z} u$ is free, and so is its subgroup $K / \mathbb{Z} u$. So $\mathbb{Z} u$ is a direct summand of $K$, with a free complement of the rank $E - V$, and $H_1 = K / 2 \mathbb{Z} u \cong \mathbb{Z}^{E - V} \oplus \mathbb{Z}/2$.

For the list, $S^2$ is the word $a a^{-1}$ with $V = 2$ and $E = 1$, and $M_g$ and $N_h$ have $V = 1$ (@sec:svk-surfaces), with $E = 2 g$ and $E = h$.
:::

@fig:cell-genus-two shows the octagon of $M_2$. Its eight sides read $a_1 b_1 a_1^{-1} b_1^{-1} a_2 b_2 a_2^{-1} b_2^{-1}$, and each letter appears once forwards and once backwards, so $d_2 = 0$. The surfaces $M_g$ are the closed orientable surfaces of the list of @sec:svk-surfaces. On each of them $[M_g]$ is the generator of $H_2$ that we use for degrees.

::: figure fig:cell-genus-two {fig=g5-cell-genus-two width=0.9}
The surface $M_2$ of genus $2$ as a CW complex. (a) The octagon with the word $a_1 b_1 a_1^{-1} b_1^{-1} a_2 b_2 a_2^{-1} b_2^{-1}$; all eight corners are one vertex. (b) The cells: one vertex, four loops $a_1, b_1, a_2, b_2$ and one $2$-cell. Each loop is passed once in each direction, so $d_2 = 0$, and $H_1 \cong \mathbb{Z}^4$.
:::

Now the promise of @sec:cell-degree can be kept. Let $X = M_g$, and let $c \colon X \to X / X^1$ collapse the $1$-skeleton. The quotient is the disc with its boundary collapsed, a sphere with the generator given by $\iota_2$. By @prop:exc-good-pair-quotient and the naturality of the sequence of the pair, $c_*$ is the composite
$$ H_2(X) \xrightarrow{j_2} H_2(X, X^1) \cong \tilde{H}_2(X / X^1) , $$
which sends $[X]$ to $e$ and then to the generator. So $c$ has degree $1$. In the same way, let $1 \le h < g$, and pinch the last $g - h$ handles of $M_g$: collapse the loops $a_{h+1}, b_{h+1}, \ldots, a_g, b_g$ to the vertex. The quotient has one vertex, $2 h$ edges and one $2$-cell, attached along the word of $M_h$, so it is $M_h$. The quotient map sends $e$ to $e$, so this pinch map $M_g \to M_h$ has degree $1$.

## Products of spheres and tori

For finite CW complexes $X$ and $Y$, the products $e_\alpha \times e_\beta$ of cells are the cells of a CW structure on $X \times Y$ [@hatcher2002, Theorem A.6]. Its characteristic maps are $\Phi_\alpha \times \Phi_\beta$ on $D^p \times D^q \cong D^{p+q}$. The sphere $S^n$ has the cells $e^0$ and $e^n$, so $S^n \times S^m$ has the four cells $e^0$, $e^n \times e^0$, $e^0 \times e^m$ and $e^n \times e^m$.

For $n, m \ge 1$ all cellular boundaries of $S^n \times S^m$ are $0$. The cell $e^n \times e^0$ is attached by a constant map to the vertex, which gives degree $0$, or $d_1 = 0$ for $n = 1$. The same holds for $e^0 \times e^m$. The top cell can meet a cell of one dimension lower only for $m = 1$ or $n = 1$. Let $m = 1$, and let $f$ be its attaching map on $\partial (D^n \times D^1)$, followed by the collapse onto the sphere $e^n \times e^0$. A point of this open cell has the two preimages $(x, -1)$ and $(x, 1)$. The reflection $r(x, t) = (x, -t)$ of the boundary sphere swaps them, has degree $-1$ and satisfies $f \circ r = f$. So the two local degrees cancel by @eq:cell-symmetric. Thus
$$ H_k(S^n \times S^m) \cong \mathbb{Z}^{\#\{ i : k_i = k \}}, \qquad (k_1, k_2, k_3, k_4) = (0, n, m, n + m) , $$ {#eq:cell-sphere-product}
the free group on the cells of dimension $k$. For instance $S^2 \times S^2$ has $\mathbb{Z}$, $0$, $\mathbb{Z}^2$, $0$, $\mathbb{Z}$, and $S^2 \times S^1$ is @exr:cell-s2-s1.

The $n$-torus $T^n = S^1 \times \cdots \times S^1$ has one cell $e_I$ for each subset $I$ of $\{ 1, \ldots, n \}$, of dimension $|I|$. The cell $e_I$ can meet $e_{I \setminus i}$ for $i \in I$, and the same reflection in the coordinate $t_i$ shows that the local degrees cancel in pairs. So all boundaries are $0$, and
$$ H_k(T^n) \cong \mathbb{Z}^{\binom{n}{k}} . $$ {#eq:cell-torus}
Here $C^{\mathrm{CW}}_*(T^n)$ is the exterior algebra on $n$ generators of degree $1$, as a graded group; Chapter 10 finds the product too. The function `Product` builds the cells of a product with the boundary $d(e \times f) = d e \times f + (-1)^{\dim e} e \times d f$, which [@hatcher2002, Section 3.B] proves. The tests check $T^3$, $T^4$, $\mathbb{R}P^2 \times S^1$ and $\mathbb{R}P^2 \times \mathbb{R}P^2$.

::: check chk:cell-computations
1. Write the cellular complex of $\mathbb{R}P^6$ and read off its homology.
2. The Klein bottle is $N_2$, with the word $a a b b$. Find $d_2$ and $H_1$, and compare with the word $a b a b^{-1}$ of @sec:cell-examples.
3. Find the homology of $S^3 \times S^1 \times S^1$ from @eq:cell-sphere-product and the same reflection argument.
:::
