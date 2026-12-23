---
title: Canonical curves and plane curves
---

The embeddings so far depend on a divisor. The holomorphic differentials of a surface of genus $g \geq 2$ give a map to projective space without any choice.

## The canonical map

::: definition def:acrv-canonical-map (Canonical map) {lean="none: the definition needs that the canonical system has no base points, which rests on the Riemann-Roch theorem, and maps to projective space, and Mathlib has neither"}
Let $X$ be a compact Riemann surface of genus $g \geq 2$, and let $\omega_1, \dots, \omega_g$ be a basis of $\Omega(X)$. The **canonical map of a Riemann surface** $X$ is the holomorphic map
$$ \varphi_K \colon X \to \mathbb{P}^{g - 1} , \qquad \varphi_K(p) = (\omega_1(p) : \dots : \omega_g(p)) , $$ {#eq:acrv-canonical-map}
where in a chart $z$ near $p$ the differential $\omega_j = F_j \, dz$ is replaced by $F_j$. If $\varphi_K$ is an embedding, its image is a *canonical curve*.
:::

Another chart multiplies all $F_j$ by the same factor, and by @prop:rroc-canonical the $F_j$ have no common zero. Let $K = \operatorname{div} \omega$ for a nonzero $\omega \in \Omega(X)$. Then $f \mapsto f \omega$ is an isomorphism from $L(K)$ to $\Omega(X)$, so $\varphi_K$ is the map of the system $|K|$ in the sense of Section 5.6. The system is base point free. Another basis changes $\varphi_K$ by a linear map.

::: theorem thm:acrv-canonical (The canonical map) {lean="none: the proof uses the canonical map and the Riemann-Roch theorem, which Mathlib does not have"}
Let $X$ be a compact Riemann surface of genus $g \geq 2$. The canonical map is an embedding if and only if $X$ is not hyperelliptic.
:::

::: proof
Since $|K|$ is base point free, $\varphi_K$ is an embedding if and only if $l(K - p - q) = g - 2$ for all $p, q \in X$ (@prop:acrv-separate). By @thm:rroc-riemann-roch, $l(p + q) - l(K - p - q) = 3 - g$. So the condition says $l(p + q) = 1$ for all $p, q$. If it fails, there is a function $f$ that is not constant in $L(p + q)$. Its degree is $1$ or $2$, and it is not $1$ by @cor:brc-simple-pole, since $g \neq 0$. So $X$ is hyperelliptic. Conversely, if $f$ has degree $2$ and the poles $p, q$, then $1, f \in L(p + q)$ and $l(p + q) \geq 2$.
:::

::: proposition prop:acrv-hyperelliptic-canonical (The hyperelliptic case) {lean="none: the proof uses the theorem on the canonical map, which rests on the Riemann-Roch theorem that Mathlib does not have"}
Let $X$ be hyperelliptic of genus $g \geq 2$, and let $f$ be a function of degree $2$ on $X$. In a suitable basis of $\Omega(X)$,
$$ \varphi_K = (1 : f : f^2 : \dots : f^{g - 1}) . $$ {#eq:acrv-hyperelliptic-canonical}
So $\varphi_K$ is $f$ followed by the embedding of $\mathbb{P}^1$ as the rational normal curve of degree $g - 1$. Every other function of degree $2$ on $X$ is $(af + b)/(cf + e)$ with $ae - bc \neq 0$.
:::

::: proof
Let $E$ be the divisor of the poles of $f$, of degree $2$. The functions $1, f, \dots, f^{g - 1}$ lie in $L((g - 1) E)$ and are independent, so $l((g - 1) E) \geq g$. By @thm:rroc-riemann-roch, $l(K - (g - 1) E) = l((g - 1) E) - 2(g - 1) - 1 + g \geq 1$. The divisor $K - (g - 1) E$ has degree $0$, and a nonzero function in its space $L$ shows that it is equivalent to an effective divisor of degree $0$. So $K \sim (g - 1) E$, and $l((g - 1) E) = l(K) = g$. The $g$ functions are a basis of $L((g - 1) E)$. Equivalent divisors have the same map up to a linear map, since $L(D') = u L(D)$ for a function $u$. This gives @eq:acrv-hyperelliptic-canonical, and the second claim is @ex:divl-rational-normal-curve.

Let $f'$ be another function of degree $2$. The fibres of $f$ and of $f'$ are both the fibres of $\varphi_K$, so $f' = m \circ f$ with a bijection $m$ of $\mathbb{P}^1$. Near a point of $\mathbb{P}^1$ that is no branch point of $f$, $m$ is $f'$ composed with a local inverse of $f$, so it is holomorphic. It is a homeomorphism, since $f$ and $f'$ are open and continuous. So its remaining singularities are removable, and $m$ is an automorphism of $\mathbb{P}^1$ (@thm:rsurf-automorphisms).
:::

For $g = 2$ the target is $\mathbb{P}^1$, and $\varphi_K$ is a function of degree $2$. So every surface of genus $2$ is hyperelliptic, as in @prop:rroc-genus-two. For $y^2 = h(x)$ the basis is $x^j \, dx/y$ with $0 \leq j \leq g - 1$ (@prop:sdf-hyperelliptic-differentials). For $g = 3$ the image is a conic, covered twice (@fig:acrv-canonical-hyperelliptic).

::: figure fig:acrv-canonical-hyperelliptic {fig=g6-acrv-canonical-hyperelliptic width=0.8}
The canonical map of $y^2 = - (x^2 - 1)(x^2 - 4)(x^2 - 9)(x^2 - 16)$, of genus $3$, drawn for real points. Above, the real curve with its four ovals; the $y$-axis is compressed. Below, the image $(1 : x : x^2)$, a conic. The two points with the same $x$ go to one point of the conic. The thick arcs are the images of the ovals.
:::

::: proposition prop:acrv-genus-three (Genus 3) {lean="none: the proof uses the theorem on the canonical map, which rests on the Riemann-Roch theorem that Mathlib does not have"}
Let $X$ be a compact Riemann surface of genus $3$ that is not hyperelliptic. Its canonical map is a biholomorphic map onto a smooth projective plane curve of degree $4$.
:::

::: proof
By @thm:acrv-canonical, $\varphi_K \colon X \to \mathbb{P}^2$ is an embedding. Let $L_0, L_1$ be linear forms without a common zero on $\varphi_K(X)$. By part 3 of @thm:divl-linear-system-map they come from $f_0, f_1 \in L(K)$ such that the effective divisors $D_j = \operatorname{div} f_j + K$ have no common point. So $D_0$ is the divisor of the poles of $L_1/L_0 = f_1/f_0$, and the degree of this function is $\deg K = 4$. The claim is @lem:acrv-plane-image.
:::

## Smooth plane curves

Chapter 2 found the genus of a smooth plane curve by counting branch points. The canonical divisor gives a second view. Let $C$ be a smooth projective plane curve $F = 0$ of degree $d$ with homogeneous coordinates $(x : y : z)$. Let $L = 0$ be a line, with $L$ not $0$ on all of $C$. Its divisor $H$ on $C$ has at each point the order of the zero of $L/L'$, where $L'$ is a linear form that is not $0$ there.

::: proposition prop:acrv-plane-genus (The canonical divisor of a plane curve) {lean="none: the proof uses the differentials on a plane curve and the normalization of a plane curve, which Mathlib does not have"}
Let $C$ be a smooth projective plane curve of degree $d$, and let $H$ be the divisor of a line. Then $\deg H = d$, and $(d - 3) H$ is a canonical divisor. So the genus $g$ of $C$ satisfies $2g - 2 = d(d - 3)$, that is,
$$ g = \frac{(d - 1)(d - 2)}{2} . $$ {#eq:acrv-plane-genus}
:::

::: proof
The divisors of two lines differ by the divisor of $L_1/L_2$, so we may take any line. Choose the coordinates such that $(0 : 1 : 0) \notin C$, and let $H$ be the divisor of $z = 0$. Then $f(x, y) = F(x, y, 1)$ has the degree $d$ in $y$, with a constant leading coefficient. The function $x$ on $C$ has degree $d$. Where $z = 0$ we have $x \neq 0$, so $H$ is the divisor of the poles of $x$, and $\deg H = d$. Let $\omega = dx/f_y$. The function $f_y$ is not $0$ on all of $C$, since the $d$ values of $y$ over a general $x$ are different. So $\omega$ is defined and not $0$.

*Points with $z \neq 0$.* From $f_x \, dx + f_y \, dy = 0$ we get $\omega = - dy/f_x$ too. Where $f_y \neq 0$, $x$ is a chart. Where $f_x \neq 0$, $y$ is a chart. So $\omega$ has no zeros and no poles here.

*Points with $z = 0$.* Here $x \neq 0$, and we use $u = 1/x$, $v = y/x$ and $\hat{f}(u, v) = F(1, v, u)$. From $f(x, y) = x^d \hat{f}(u, v)$ we get $f_y = x^{d - 1} \hat{f}_v$, and $dx = - du/u^2$. So $\omega = - u^{d - 3} \, du/\hat{f}_v$. As before $du/\hat{f}_v$ has no zeros and no poles. The function $u = z/x$ has the order $H(p)$ at each such point $p$. So $\operatorname{div} \omega = (d - 3) H$. Its degree is $2g - 2$ by @thm:sdf-degree.
:::

This is the **genus formula for plane curves**. The values for $d = 1, 2, 3, 4, 5, 6$ are $0, 0, 1, 3, 6, 10$.

::: proposition prop:acrv-not-plane (Genus 2 is not plane) {lean="none: the proof uses the genus of a smooth plane curve, which Mathlib does not have"}
No compact Riemann surface of genus $2$ is biholomorphic to a smooth projective plane curve.
:::

::: proof
For $d = 1$ the genus is $0$. For $d \geq 2$ the number $(d - 1)(d - 2)/2$ increases with $d$, and it jumps from $1$ at $d = 3$ to $3$ at $d = 4$.
:::

For $d = 4$ the divisor $H$ is canonical. The functions $x, y, 1$ in $L(H)$ are independent, since $C$ lies in no line, and $l(H) = 3$. So the inclusion $C \to \mathbb{P}^2$ is the canonical map in a suitable basis: every smooth plane quartic is its own canonical curve. By @thm:acrv-canonical it is not hyperelliptic. So the surfaces of genus $3$ that are not hyperelliptic are the smooth plane quartics.

::: example ex:acrv-klein-canonical (The differentials of the Klein quartic)
For $f = x^3 y + y^3 + x$ the holomorphic differentials are $P \, dx/f_y$ with $\deg P \leq 1$ (@prop:rroc-plane-differentials). With $f_y = x^3 + 3 y^2$ the basis $\omega_1 = x \, dx/f_y$, $\omega_2 = y \, dx/f_y$, $\omega_3 = dx/f_y$ gives $\varphi_K = (x : y : 1)$. So the homogeneous coordinates are the three differentials, up to a common factor. The line $x = 0$ meets the curve where $y^3 z = 0$. Near $(0 : 0 : 1)$ we have $x = - y^3 + \cdots$, and near $(0 : 1 : 0)$ the coordinate $x$ is a chart. So $\operatorname{div} \omega_1 = 3 (0 : 0 : 1) + (0 : 1 : 0)$, of degree $4 = 2g - 2$. An automorphism of the surface acts on $\Omega(X)$ by an invertible linear map. So each automorphism of the Klein quartic is the restriction of a linear map of $\mathbb{P}^2$.
:::

## Plane curves with singular points

Let $F$ be an irreducible homogeneous polynomial in $x, y, z$ of degree $d$, and let $C$ be its zero set in $\mathbb{P}^2$. A point of $C$ is singular if $\nabla F = 0$ there. We suppose that $f(x, y) = F(x, y, 1)$ has positive degree in $y$; this holds after a linear change of coordinates. Let $X$ be the compact surface of $f$ from @thm:brc-algebraic-function, and let $\nu = (x : y : 1) \colon X \to \mathbb{P}^2$. The pair of $X$ and $\nu$ is the *normalization* of $C$.

::: lemma lem:acrv-normalization (Normalization) {lean="none: the proof uses the theorem that a compact Riemann surface is an algebraic curve, which Mathlib does not have"}
The image of $\nu$ is $C$, and $\nu$ is injective outside a finite set. Over a point $q \in C$ that is not singular there is one point of $X$, and $\nu$ maps a neighbourhood of it biholomorphically onto a neighbourhood of $q$ in $C$.
:::

::: proof
$F(x, y, 1) = 0$ on $X$, so $\nu(X) \subseteq C$. Let $G$ be a homogeneous polynomial that vanishes on $\nu(X)$. By @thm:acrv-primitive, $f$ divides $G(x, y, 1)$. Since $z$ does not divide $F$, $F$ divides $G$. So $G$ vanishes on $C$. By part 1 of @thm:acrv-algebraic, $C \subseteq \nu(X)$. Outside finitely many points of $X$, a point is determined by its values $(x, y)$.

Near a point $q$ that is not singular, $C$ is a Riemann surface by @thm:rsurf-affine-curve, applied in an affine chart. Near a point $p$ over $q$ the map $\nu$ is holomorphic into it and not constant, so its image contains a neighbourhood of $q$. If there were two points over $q$, or if $\nu$ had multiplicity at least $2$ at $p$, then infinitely many points of $C$ would have two preimages.
:::

The field $\mathcal{M}(X)$ is generated by the quotients of the coordinates, so other coordinates give a biholomorphic surface by @thm:acrv-equivalence. The closure of a curve $y^2 = h(x)$ shows that singular points can lower the genus below $(d - 1)(d - 2)/2$. To measure the loss we compare two rings of functions near a singular point.

::: definition def:acrv-delta (The number δ of a point) {lean="none: the definition counts the points of the normalization over a singular point, and Mathlib has no normalization of a plane curve as a Riemann surface"}
Let $q \in C$, let $p_1, \dots, p_r$ be the points of $X$ over $q$, and let $a, b$ be affine coordinates of $\mathbb{P}^2$ centred at $q$. Let $\tilde{\mathcal{O}}$ be the ring of the $r$-tuples $(h_1, \dots, h_r)$, where $h_i$ is a germ at $p_i$ of a holomorphic function on $X$. Let $\mathcal{O} \subseteq \tilde{\mathcal{O}}$ be the subring of the tuples of germs of $H(a, b) \circ \nu$ at the $p_i$, for all convergent power series $H$ in two variables. Then
$$ \delta_q = \dim_{\mathbb{C}} \tilde{\mathcal{O}}/\mathcal{O} . $$ {#eq:acrv-delta}
:::

At a point that is not singular, $a$ or $b$ is a chart at the one point $p_1$, so $\delta_q = 0$. A *node* is a point $q$ with two points $p_1, p_2$ of $X$ over it, such that $\nu$ is an immersion at both and the two tangent lines are different.

::: proposition prop:acrv-nodes (Nodes) {lean="none: the proof uses the number delta of a point and the genus of a plane curve, which Mathlib does not have"}
A node has $\delta_q = 1$. If all singular points of $C$ are nodes, and there are $k$ of them, then $X$ has the genus $(d - 1)(d - 2)/2 - k$.
:::

::: proof
*The number $\delta$.* Choose $a, b$ such that the tangent line at $p_1$ is $b = 0$ and that at $p_2$ is $a = 0$. The image near $p_1$ is a graph $b = \beta(a)$ with $\beta'(0) = 0$, and near $p_2$ it is $a = \alpha(b)$ with $\alpha'(0) = 0$. By the inverse function theorem $a_1 = a - \alpha(b)$ and $b_1 = b - \beta(a)$ are holomorphic coordinates of $\mathbb{C}^2$ near $0$. The power series in $a, b$ are the power series in $a_1, b_1$. Near $p_1$ we have $b_1 = 0$, and $a_1$ is a chart. Near $p_2$ we have $a_1 = 0$, and $b_1$ is a chart. So a pair $(h_1, h_2)$ with $h_1(p_1) = h_2(p_2) = c$ is the pair of $H = h_1(a_1) + h_2(b_1) - c$. Every pair in $\mathcal{O}$ has equal values at $p_1$ and $p_2$. So $\mathcal{O}$ is given by one linear condition, and $\delta_q = 1$.

*The genus.* Choose the coordinates such that $(0 : 1 : 0) \notin C$, no node lies on $z = 0$, and no tangent line of a branch at a node passes through $(0 : 1 : 0)$. Let $\omega = dx/f_y$ on $X$. By @lem:acrv-normalization the proof of @prop:acrv-plane-genus holds at the points of $X$ that do not lie over nodes. The function $x$ has degree $d$ on $X$, so these points contribute $d(d - 3)$ to the degree of $\operatorname{div} \omega$. Let $p_1, p_2$ lie over the node $(x_0, y_0)$. There $x$ is a chart at both, and near them $y = y_1(x)$ and $y = y_2(x)$ with $y_1'(x_0) \neq y_2'(x_0)$. For $t$ near $x_0$ let $p_1(t), \dots, p_d(t)$ be the points over $t$. Then
$$ f(t, T) = A \prod_{i = 1}^d (T - y(p_i(t))) $$ {#eq:acrv-node-product}
with a constant $A \neq 0$, for general $t$ by the definition of $X$ and for all $t$ by continuity. So at $T = y_1(t)$ we have $f_y = A (y_1(t) - y_2(t)) \prod_{i \geq 3} (y_1(t) - y(p_i(t)))$. The first factor has a simple zero at $x_0$. The others are not $0$ there, since only $p_1$ and $p_2$ lie over the node. So $\omega$ has a simple pole at $p_1$, and in the same way at $p_2$. Hence $2g - 2 = d(d - 3) - 2k$.
:::

For example, the cubic $y^2 = x^3 + x^2$ of @fig:acrv-projection has one node, and its normalization is $\mathbb{P}^1$, of genus $1 - 1 = 0$.

For every irreducible plane curve $C$ of degree $d$ the numbers $\delta_q$ are finite, and
$$ g = \frac{(d - 1)(d - 2)}{2} - \sum_{q} \delta_q , $$ {#eq:acrv-delta-genus}
where the sum is over the singular points. We state this general formula without proof; it is often called Noether's formula [@kirwan1992]. @alg:acrv-genus uses it. In the next example $\delta$ is computed and the genus is known, so the formula can be tested.

::: proposition prop:acrv-hyperelliptic-closure (The closure of a surface of genus 2)
The projective closure $C$: $y^2 z^3 = x^5 - z^5$ of the curve $y^2 = x^5 - 1$ has one singular point, $q = (0 : 1 : 0)$. There is one point of $X$ over it, and $\delta_q = 4$.
:::

::: proof
Let $F = y^2 z^3 - x^5 + z^5$. Then $F_x = -5 x^4$, $F_y = 2 y z^3$ and $F_z = 3 y^2 z^2 + 5 z^4$. At a common zero $x = 0$. If $z \neq 0$, then $y = 0$ and $F_z = 5 z^4 \neq 0$. So $z = 0$, and the point is $q$, which lies on $C$. The normalization $X$ is the surface of $y^2 = x^5 - 1$, and only $\infty$ lies over $q$.

The affine coordinates at $q$ are $a = x/y$ and $b = z/y = 1/y$. At $\infty$ they have the orders $-2 + 5 = 3$ and $5$. The monomial $a^i b^j$ has the order $3i + 5j$. These orders are
$$ 0, \ 3, \ 5, \ 6, \ 8, \ 9, \ 10, \ 11, \dots , $$ {#eq:acrv-semigroup}
all integers $m \geq 0$ except $1, 2, 4, 7$. Let $\tilde{\mathcal{O}}_8$ be the space of the germs at $\infty$ of order at least $8$.

*$\tilde{\mathcal{O}}_8 \subseteq \mathcal{O}$.* Let $s$ be a chart at $\infty$ with $s^3 = a$. Sorting the exponents of a power series in $s$ by their remainders modulo $3$, we see that each germ in $\tilde{\mathcal{O}}_8$ is $A_1(a) s^8 + A_2(a) s^9 + A_3(a) s^{10}$ with convergent power series $A_i$. The germs $e_1 = ab$, $e_2 = a^3$, $e_3 = b^2$ in $\mathcal{O}$ have the orders $8, 9, 10$. Write them in this form. The matrix of the nine coefficients is triangular at $a = 0$, with nonzero diagonal. So it has an inverse whose entries are convergent power series in $a$. Hence $s^8, s^9, s^{10}$ are combinations of $e_1, e_2, e_3$ with such coefficients, and they lie in $\mathcal{O}$.

*The dimension.* The space $\tilde{\mathcal{O}}/\tilde{\mathcal{O}}_8$ has dimension $8$. The image of $\mathcal{O}$ in it is spanned by the monomials of order less than $8$, which are $1, a, b, a^2$. Their orders $0, 3, 5, 6$ are different, so they are independent. So $\delta_q = 8 - 4 = 4$.
:::

::: lean prop:acrv-hyperelliptic-closure
:::

The degree is $5$, and @eq:acrv-delta-genus gives $6 - 4 = 2$, the known genus of $X$. Here $\delta$ is the number of the *gaps* $1, 2, 4, 7$ in @eq:acrv-semigroup. The equation near $q$ is $b^3 = a^5 - b^5$, and the cusp $b^3 = a^5$ has the same $\delta$ (@exr:acrv-cusp).

::: algorithm alg:acrv-genus (The genus of a plane curve)
Input: the degree $d \geq 1$ of an irreducible plane curve $C$, and the numbers $\delta_q$ of its singular points.

Output: the genus of the normalization of $C$, or an error.

1. Let $g = (d - 1)(d - 2)/2$.
2. Subtract $\delta_q$ from $g$ for each singular point $q$.
3. If $g < 0$, report an error: no irreducible curve has these data. Otherwise output $g$.
:::

::: lean alg:acrv-genus
:::

*Correctness.* This is @eq:acrv-delta-genus, which is proved here for curves whose singular points are nodes and quoted in general. The function `Genus` in the package `curves` is this algorithm.

::: check chk:acrv-canonical
1. For $y^2 = x^7 - 1$, write the canonical map, and find the points where it is not an immersion.
2. A plane curve of degree $4$ has three nodes and no other singular points, and its polynomial is irreducible. What is the genus of its normalization?
3. Find $\operatorname{div} \omega_2$ for the Klein quartic.
:::
