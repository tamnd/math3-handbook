---
title: Solutions
---

## Check yourself

::: answer chk:vspc-opening
1. Yes. Since $\operatorname{char} k \ne 2$, we can use the coordinate $s' = s/2$ on the second page. Then $s' = 1/t$, and this is the gluing of $\mathbb{P}^1$.
2. The pairs with $f(t) = g(t)$ for all $t \ne 0$. Then $f$ and $g$ are the same polynomial.
3. The function $1/(1 + t)$ has the value $1$ at $t = 0$. On the second page it is $s/(s + 1)$, with the value $0$ at $s = 0$.
:::

::: answer chk:vspc-spaces
1. Yes, there is nothing to test. Every map between two such spaces is a morphism.
2. This is part 1 of @prop:vspc-to-affine for $Y = \mathbb{A}^1$, where $n = 1$.
3. All functions $Z \to k$. Each point of $Z$ is open in $Z$, and on one point every function is the restriction of a constant.
:::

::: answer chk:vspc-affine
1. Two points, for example $V(x^2 - x) \subseteq \mathbb{A}^1$. The maximal ideals are $k \times 0$ and $0 \times k$.
2. The hyperbola $xy = 1$. The map $(x, y) \mapsto x$ is an isomorphism to $D(x) = \mathbb{A}^1 \setminus \{ 0 \}$.
3. The class of $x$ is not $0$, but its square is $0$. A function with $f^2 = 0$ has only the value $0$, so $f = 0$.
:::

::: answer chk:vspc-gluing
1. $\varphi_{20}(u'', v'') = (v''/u'', 1/u'')$ for $u'' \ne 0$. Then $\varphi_{20}(1/v, u/v) = (u, v)$.
2. The set $\Gamma_{12}$ is empty, so it is closed, and the result is separated. It is isomorphic to the two lines $y(y - 1) = 0$ in $\mathbb{A}^2$, so it is affine.
3. In the step about the pieces. The set $\varphi_{ij}(V \cap U_{ij})$ is open in $U_{ji}$, and we need that it is open in $X_j$. Without this, $\psi_i(X_i)$ need not be open in $X$.
:::

::: answer chk:vspc-complete
1. Let $X \subseteq \mathbb{A}^n$. The $n$ coordinates are regular functions, so they are constant by @prop:vspc-complete.
2. The product is a variety by @prop:vspc-separated. The projection $X \times Y \times T \to T$ is the composite of $X \times (Y \times T) \to Y \times T$ and $Y \times T \to T$. Both send closed sets to closed sets.
3. By @prop:vspc-curves we may assume that $C$ is projective. Then $C \setminus \{ p \}$ is affine by @cor:cdiv-affine. It has infinitely many points, so one of its coordinates is not constant.
:::

::: answer chk:vspc-normal
1. The curve $xy = 0$ is reducible, so it is not a normal variety. The curve $y = x^2$ is isomorphic to $\mathbb{A}^1$, so it is normal.
2. Let $t = y/x^2$. Then $t^2 = x$ and $y = t^5$ on the curve, so $t$ is integral, and the ring is $k[t^2, t^5]$ with the field $k(t)$. The normalization is $\mathbb{A}^1$ with $\nu(t) = (t^2, t^5)$.
3. The curve $\tilde{C}$ is normal, so it is smooth by @prop:vspc-codimension-two. Hence it is isomorphic to a smooth projective curve with the function field $k(C)$.
:::

::: answer chk:vspc-quotients
1. The invariants are $k[t^2]$, so the quotient is $\mathbb{A}^1$ with the map $t \mapsto t^2$.
2. The monomials $x^3$, $x^2y$, $xy^2$, $y^3$.
3. A monomial of degree $d$ is multiplied by a power of $c$ with the exponent $\pm d$. Since $k$ is infinite, only the constants are invariant. They do not separate any two orbits.
:::

::: answer chk:vspc-line-bundles
1. $s_1(s) = s^3 s_0(1/s) = s - s^2$. The zeros are the points $t = 0$, $t = 1$ and $s = 0$.
2. The product of the transition functions $(x_j/x_i)^d$ and $(x_j/x_i)^e$ is $(x_j/x_i)^{d + e}$.
3. Let $(s_i)$ be the section. Then $g_{ij} = s_i \cdot 1 \cdot s_j^{-1}$ with regular functions $s_i$ without zeros. So the bundle is trivial by part 2 of @prop:vspc-transition.
:::

## Exercises

::: solution exr:vspc-two-origins
A regular function on $X$ is a pair of polynomials $f(t)$ and $g(s)$ with $f(t) = g(t)$ for all $t \ne 0$, so $f = g$. Hence $\mathcal{O}_X(X) = k[t]$. The variety with this ring is $\mathbb{A}^1$, and $\varepsilon : X \to \mathbb{A}^1$ is given by the function $t$. It sends both origins to $0$. So $\varepsilon$ is not injective, and $X$ is not affine by @prop:vspc-affine-test.
:::

::: solution exr:vspc-o-two
We have $g_{01} = t^2$ and $g_{10} = s^2$. The forms $x_0^2$, $x_0x_1$, $x_1^2$ give the basis $(1, s^2)$, $(t, s)$, $(t^2, 1)$ of pairs $(s_0, s_1)$. Let $s_0 = a + bt + ct^2$ and $s_1 = as^2 + bs + c$. The section is $0$ at $t = 0$ if and only if $a = 0$, and at $t = \infty$ if and only if $c = 0$. So it is $b \, (t, s)$ with $b \ne 0$, and this section has no other zero.
:::

::: solution exr:vspc-swap
Let $e_1 = x + y$ and $e_2 = xy$. A polynomial is invariant if and only if the coefficients of $x^ay^b$ and $x^by^a$ are always equal. So the invariants are the linear combinations of $(xy)^b$ and of $(xy)^b(x^m + y^m)$ with $m \ge 1$. Put $p_m = x^m + y^m$. Then $p_1 = e_1$, $p_2 = e_1^2 - 2e_2$ and $p_m = e_1p_{m - 1} - e_2p_{m - 2}$ for $m \ge 3$. So all invariants are in $k[e_1, e_2]$.

The elements $x$ and $y$ are zeros of $T^2 - e_1T + e_2$. So $k(x, y)$ is algebraic over $k(e_1, e_2)$, and $e_1, e_2$ are algebraically independent. The ring of invariants is a polynomial ring in two variables, and the quotient is $\mathbb{A}^2$ with the map $(x, y) \mapsto (x + y, xy)$.
:::

::: solution exr:vspc-not-prevariety
All sets are open and all functions are regular, so the three conditions hold. If $p_1, p_2, \dots$ are different points of $X$, then the sets $X \setminus \{ p_1, \dots, p_m \}$ are closed, and they form a strictly decreasing infinite chain. By part 3 of @lem:vspc-prevariety $X$ is not a prevariety.

For the second example let $X$ be infinite with the given open sets, and call the constant functions regular. The first condition is clear. For the second one, any two nonempty open sets meet, so a function that is constant on each $U_i$ is constant on the union. For the third one, $D(f)$ is empty or the whole set. Suppose that $X$ is a prevariety, and let $U$ be a nonempty affine open subset. Its ring is $k$, so $U$ is one point by @thm:vspc-affine. Then $X$ is a finite union of points, a contradiction.
:::

::: solution exr:vspc-affine-intersection
By @prop:vspc-products $U \times V$ is an affine open subset of $X \times X$, and its ring is generated by the products $f(p)g(q)$ with $f \in k[U]$ and $g \in k[V]$. The map $\delta : U \cap V \to U \times V$, $p \mapsto (p, p)$, is a morphism. Its image $Z = \Delta_X \cap (U \times V)$ is closed, because $X$ is separated. The first projection is a morphism $Z \to U \cap V$ and the inverse of $\delta$. So $U \cap V$ is isomorphic to a closed subset of an affine variety, and it is affine.

A regular function on the closed subset $Z$ of the affine variety $U \times V$ is the restriction of an element of $k[U \times V]$. This element is a finite sum of products $f(p)g(q)$. On $U \cap V$ it becomes the sum of the products $f|_{U \cap V} \cdot g|_{U \cap V}$.
:::

::: solution exr:vspc-plane-two-origins
The two pages $X_1$ and $X_2$ are affine open sets. Their intersection is isomorphic to $\mathbb{A}^2 \setminus \{ (0, 0) \}$, which is not affine by @prop:mrat-punctured. So the result is not a variety, and the condition that fails is separation. We see this directly too: $\Gamma_{12}$ is the set of the pairs $(p, p)$ with $p \ne (0, 0)$, and its closure contains the pair of the two origins.
:::

::: solution exr:vspc-same-morphisms
*1 and 2.* Both conditions say that $\varphi$ is continuous and that $f \circ \varphi$ is regular on $\varphi^{-1}(V)$ for each regular function $f$ on an open set $V$. So they are the same.

*2 implies 3.* Let $p \in X$. By @prop:mrat-affine-basis there is an affine open neighbourhood $V$ of $\varphi(p)$. Let $\iota : V \to \mathbb{A}^m$ be an isomorphism onto a closed subset, and let $U = \varphi^{-1}(V)$. The coordinates of $\iota$ are regular functions on $V$. So their composites with $\varphi$ are regular on $U$.

*3 implies 2.* By part 1 of @prop:vspc-to-affine the map $\varphi : U \to V$ is a morphism, and so it is a morphism to $Y$. The sets $U$ for all points $p$ are an open cover of $X$. So $\varphi$ is a morphism.
:::

::: solution exr:vspc-ufd
1. By @prop:intx-ufd-normal the ring $k[X]$ is integrally closed. By @prop:intx-normal-local its localizations at the maximal ideals are integrally closed, and these are the local rings of $X$.
2. The ring is $A = k[s^2, st, t^2]$, and the variety is normal by @ex:vspc-cone-normal. Every element of $A$ has only terms of even degree. Let $st = fg$ with $f, g \in A$. The degrees of $f$ and $g$ are even with the sum $2$, so one of them is constant. So $st$ is irreducible in $A$, and in the same way $s^2$ and $t^2$ are irreducible. The equation $(st)^2 = s^2 \cdot t^2$ gives two factorizations, and $st$ is not a constant multiple of $s^2$ or $t^2$. So $A$ is not a unique factorization domain.
:::

::: solution exr:vspc-quartic
The polynomial $x^3(x + 1)$ is not a square in $k[x]$, so $y^2 - x^3(x + 1)$ is irreducible. Let $A$ be the ring of the curve and $w = y/x$. Then $w^2 = x^2 + x$, so $w$ is integral over $A$. Put $z = w - x$. Then $z^2 + 2zx = x$, and so
$$ x = \frac{z^2}{1 - 2z} , \qquad w = z + x , \qquad y = xw . $$
So the field is $k(z)$. We show that $k[x, w] = k[x, z]$ is the ring $R$ of the fractions $f/(1 - 2z)^m$ with $f \in k[z]$. The inclusion $k[x, z] \subseteq R$ is clear. If $\operatorname{char} k = 2$, then $R = k[z]$. If $\operatorname{char} k \ne 2$, put $e = 1 - 2z$. Then $4z^2 = 1 - 2e + e^2$ and $4x = 1/e - 2 + e$, so $1/e \in k[x, z]$.

The ring $R$ is a localization of $k[z]$, so it is integrally closed. It is generated over $A$ by the integral element $w$. So $R = \overline{A}$. The normalization is the line with the coordinate $z$, without the point $z = 1/2$ if $\operatorname{char} k \ne 2$, and $\nu$ is given by these formulas.

In characteristic $2$ it is $\mathbb{A}^1$, with $\nu(z) = (z^2, z^3 + z^4)$. In all other characteristics it is not isomorphic to $\mathbb{A}^1$, because $1 - 2z$ is a unit that is not constant. The point $x = y = 0$ has $z = 0$ as its only preimage.
:::

::: solution exr:vspc-products
*A remark.* Let $P$ be a prevariety on the set $X' \times Y'$ with the property of the proposition, and let $U \subseteq X'$ and $V \subseteq Y'$ be open. The set $U \times V$ is open in $P$, since it is the intersection of the preimages of $U$ and $V$ under the projections. A map $T \to U \times V$ is a morphism if and only if it is a morphism to $P$. So $U \times V$ as an open subset of $P$ has the property for $U$ and $V$.

*Construction.* Let $X = \bigcup_i X_i$ and $Y = \bigcup_j Y_j$ be finite affine open covers, and let $P_{ij} = X_i \times Y_j$ be the affine products. The set $(X_i \cap X_l) \times (Y_j \cap Y_m)$ is open in $P_{ij}$ and in $P_{lm}$. By the remark both structures on it have the property, so they are equal by uniqueness. So we can glue the $P_{ij}$ by the identity maps of these sets. The conditions @eq:vspc-inverse and @eq:vspc-triple are clear. By @thm:vspc-gluing we get a prevariety on the set $X \times Y$ in which each $P_{ij}$ is an open subset with its structure.

*The property.* The projections are morphisms on each $P_{ij}$, so they are morphisms. Let $\alpha : T \to X$ and $\beta : T \to Y$ be morphisms. The sets $\alpha^{-1}(X_i) \cap \beta^{-1}(Y_j)$ are an open cover of $T$. On each of them $(\alpha, \beta)$ is a morphism to $P_{ij}$. So $(\alpha, \beta)$ is a morphism.

*Affine open sets.* Let $U \subseteq X$ and $V \subseteq Y$ be affine and open. By the remark the open subset $U \times V$ of $X \times Y$ has the property for $U$ and $V$. By uniqueness it is the affine product, with the ring $k[U] \otimes_k k[V]$.

*Irreducible factors.* Let $X$ and $Y$ be irreducible, and take all $X_i$ and $Y_j$ nonempty. They are irreducible, so $P_{ij}$ is irreducible by @thm:avar-product. Two sets $P_{ij}$ and $P_{lm}$ meet, because $X_i \cap X_l$ and $Y_j \cap Y_m$ are nonempty. Let $W$ and $W'$ be nonempty open subsets of $X \times Y$. Then $W$ meets some $P = P_{ij}$, and $W'$ meets some $P' = P_{lm}$. In the irreducible set $P$ the open sets $W \cap P$ and $P \cap P'$ meet, so $W$ meets $P'$. In the irreducible set $P'$ the open sets $W \cap P'$ and $W' \cap P'$ meet. So $W \cap W' \ne \emptyset$.
:::

::: solution exr:vspc-cyclic-three
*The ring.* Since $\omega^2 = \omega^{-1}$, a monomial $x^ay^b$ is invariant if and only if $a \equiv b \pmod 3$. Then it is a power of $xy$ times a power of $x^3$ or of $y^3$. So the invariants are $k[x^3, y^3, xy]$.

Let $\alpha : k[u, v, w] \to k[x, y]$ be the homomorphism with $u \mapsto x^3$, $v \mapsto y^3$, $w \mapsto xy$. The polynomial $uv - w^3$ is in the kernel. Modulo $uv - w^3$ each polynomial is a linear combination of the monomials $u^aw^c$ with $a \ge 0$ and $v^bw^c$ with $b \ge 1$. Their images $x^{3a + c}y^c$ and $x^cy^{3b + c}$ are different monomials, so they are linearly independent. So the kernel is generated by $uv - w^3$, and the quotient is the surface $uv = w^3$.

*Singular points.* The kernel is the ideal of the surface, so we use the derivatives of $uv - w^3$. They are $v$, $u$ and $-3w^2$. Since $\operatorname{char} k \ne 3$, all three are $0$ only at the origin, which lies on the surface. So the origin is the only singular point.

*Normal.* The plane is normal, and we showed after @thm:vspc-quotient that the quotient of a normal affine variety is normal.
:::

::: solution exr:vspc-picard-pn
The map is a homomorphism, because the product of the transition functions of $\mathcal{O}(d)$ and $\mathcal{O}(e)$ gives $\mathcal{O}(d + e)$.

*Injective.* Let $\mathcal{O}(d)$ be trivial. Then $\mathcal{O}(-d)$ is trivial too. The constant $1$ is a section of the trivial bundle, so both bundles have a section that is not $0$. By @prop:vspc-sections $d \ge 0$ and $-d \ge 0$, so $d = 0$.

*Orders along a form.* Let $P$ be an irreducible form. A nonzero $g \in k(\mathbb{P}^n)$ is a quotient $a/b$ of two forms of the same degree without a common factor. Let $v_P(g)$ be the exponent of $P$ in $a$ minus the exponent of $P$ in $b$. Then $v_P(gg') = v_P(g) + v_P(g')$. If $g$ is regular without zeros on an open set that meets $V(P)$, then $v_P(g) = 0$, since neither $a$ nor $b$ vanishes at a point of this set. Conversely, if $v_P(g) = 0$ for all $P$ for which $V(P)$ meets the open set $U$, then $a$ and $b$ have no zeros on $U$. So $g$ is regular without zeros on $U$.

*Surjective.* Let $\mathcal{L}$ have the transition functions $g_{ij}$ for the cover $U_1, \dots, U_r$. They are nonzero elements of $k(\mathbb{P}^n)$. Let $P$ be an irreducible form, and let $U_i$ and $U_j$ meet $V(P)$. Since $V(P)$ is irreducible, $U_i \cap U_j$ meets $V(P)$ too. So $v_P(g_{ij}) = 0$, and from $g_{i1} = g_{ij}g_{j1}$ we get $v_P(g_{i1}) = v_P(g_{j1})$. Let $n_P$ be this common number for all $i$ for which $U_i$ meets $V(P)$. Only finitely many $n_P$ are not $0$. Put
$$ F = \prod_P P^{n_P} , \qquad d = \sum_P n_P \deg P . $$
Now use the cover by the sets $U_i \cap \{ x_a \ne 0 \}$, with $a = 0, \dots, n$, and the functions $h_{ia} = g_{i1} \, x_a^d/F$. They have degree $0$. If $V(P)$ meets $U_i \cap \{ x_a \ne 0 \}$, then $P$ is not a multiple of $x_a$, and $v_P(h_{ia}) = v_P(g_{i1}) - n_P = 0$. So $h_{ia}$ is regular without zeros on this set. On the overlaps
$$ g_{ij} = \frac{g_{i1}}{g_{j1}} = h_{ia} \Bigl( \frac{x_b}{x_a} \Bigr)^d h_{jb}^{-1} . $$
The middle factors are the transition functions of $\mathcal{O}(d)$. So $\mathcal{L} \cong \mathcal{O}(d)$ by @prop:vspc-transition.
:::

::: solution exr:vspc-line-quotient
Let $\pi : \mathbb{P}^1 \to Y = \mathbb{P}^1/G$ be the quotient of @exr:vspc-orbit-space. The variety $Y$ is the image of $\mathbb{P}^1$. So it is irreducible, and it is complete by @prop:vspc-complete. It is covered by affine quotients $W/G$ with open sets $W \subseteq \mathbb{P}^1$. The ring $k[W]$ is finite over $k[W]^G$, so $\dim Y = 1$. Since $W$ is normal, $W/G$ is normal, and by @prop:vspc-codimension-two $Y$ is smooth. By @prop:vspc-curves $Y$ is isomorphic to a smooth projective curve.

The morphism $\pi$ is dominant, and $Y$ is not a point. By @cor:mrat-luroth $Y$ is birational to $\mathbb{P}^1$, so $k(Y) \cong k(\mathbb{P}^1)$. By part 3 of @cor:cdiv-fields $Y \cong \mathbb{P}^1$.

For $t \mapsto \omega t$ the group maps both pages of $\mathbb{P}^1$ to themselves. The invariants on them are $k[t^n]$ and $k[s^n]$ with $s = 1/t$. So $Y$ is glued from two lines with the coordinates $T = t^n$ and $S = s^n$ by $S = 1/T$. The quotient map is $[x_0 : x_1] \mapsto [x_0^n : x_1^n]$.
:::

::: solution exr:vspc-bijective
Let $V \subseteq Y$ be a nonempty affine open set for which $U = \varphi^{-1}(V)$ is affine and $B = k[U]$ is finite over $A = k[V]$. It is enough to show that $U \to V$ is an isomorphism, since such sets $V$ cover $Y$. The map $A \to B$ is injective, because $\varphi$ is surjective. Let $K \subseteq L$ be the fields of fractions. The extension is finite, and it is separable since $\operatorname{char} k = 0$.

By the primitive element theorem (A5, @thm:sepn-primitive-element) $L = K(b)$, and after multiplication by an element of $A$ we can take $b \in B$. The minimal polynomial $f$ of $b$ over $K$ has coefficients in $A$, because $A$ is integrally closed (@lem:intx-minpoly). Let $m$ be its degree and $c \in A$ its discriminant, which is not $0$. The finitely many generators of $B$ over $A$ are polynomials in $b$ with coefficients in $K$. So there is $h \in A$, $h \ne 0$, with $B_h = A_h[b] \cong A_h[T]/(f)$.

Choose $q \in V$ with $c(q)h(q) \ne 0$. The points of $U$ over $q$ are the homomorphisms $B_h \to k$ that extend the evaluation $A_h \to k$ at $q$. They correspond to the zeros of the polynomial $f_q \in k[T]$ whose coefficients are the values at $q$. The discriminant of $f_q$ is $c(q) \ne 0$, so there are $m$ points. Since $\varphi$ is bijective, $m = 1$ and $L = K$. So $B$ is integral over $A$ and contained in $K$. Since $A$ is integrally closed, $B = A$, and $U \to V$ is an isomorphism.

*Examples.* The normalization $\mathbb{A}^1 \to V(y^2 - x^3)$, $t \mapsto (t^2, t^3)$, is finite and bijective with a normal source, but it is not an isomorphism. In characteristic $p$ the map $\mathbb{A}^1 \to \mathbb{A}^1$, $t \mapsto t^p$, is finite and bijective between normal varieties. It is not an isomorphism, since $k[t^p] \ne k[t]$.
:::

::: solution exr:vspc-hironaka
1. On the page $u_1 = 1$ put $b = u_2$. The equation is $a_2 = a_1b$, so the page is a graph over the space with the coordinates $(a_1, b, a_3)$. On the page $u_2 = 1$ put $c = u_1$. Then $a_1 = a_2c$, and the coordinates are $(a_2, c, a_3)$. The pages are glued by $c = 1/b$, $a_2 = a_1b$. Outside the line $[u_1 : u_2] = [a_1 : a_2]$, so $\beta$ has the inverse $a \mapsto (a, [a_1 : a_2])$ there. Over a point of the line every $[u_1 : u_2]$ is allowed.

2. *The blow-up on $V_3$.* Take $z = 1$ and the coordinates $x, y, w$. The first blow-up has the pages
   - page I with the coordinates $(x, y, w_1)$ and $w = xw_1$,
   - page II with the coordinates $(w, y, x_1)$ and $x = wx_1$, where $x_1 = 1/w_1$.

   The points of $c_2$ have $y = w = 0$. For $x \ne 0$ the preimage lies on page I and is given by $y = w_1 = 0$. The closure is the line $y = w_1 = 0$ of page I, and it does not meet page II. The second blow-up replaces page I by the pages
   - page $\mathrm{I}'$ with the coordinates $(x, y, w_2)$ and $w_1 = yw_2$,
   - page $\mathrm{I}''$ with the coordinates $(x, w_1, y_1)$ and $y = w_1y_1$, where $y_1 = 1/w_2$.

   Let $X_3$ be the result, with the pages II, $\mathrm{I}'$ and $\mathrm{I}''$, and let $X_1$ and $X_2$ be the results over $V_1$ and $V_2$. Let $X_4$ be the page $V_4 = \{ w \ne 0 \}$, which meets no line.

   *Gluing.* We compare $X_3$ and $X_1$ over $V_3 \cap V_1$, where $x \ne 0$ and $z \ne 0$. Of the three lines, only $c_2$ has points there. Over this set $X_3$ is the set of the pairs $(p, [v_1 : v_2])$ with $yv_2 = w_1v_1$. Here $w = xw_1$ with $x \ne 0$, so with $[v_1' : v_2'] = [v_1 : xv_2]$ this is the equation $yv_2' = wv_1'$. For $X_1$ we find the same equation up to such a change. So there is an isomorphism over $V_3 \cap V_1$, and it is the identity outside $c_2$. It is the only one, because the two sides are varieties and the part outside $c_2$ is dense. The other overlaps are the same, and over $V_i \cap V_4$ nothing was changed. The condition @eq:vspc-triple holds, since the isomorphisms are unique. By @thm:vspc-gluing we get a prevariety $X$ with a morphism $\psi : X \to \mathbb{P}^3$. All its pages are copies of $\mathbb{A}^3$ that meet each other, so $X$ is irreducible and smooth of dimension $3$.

   *Separated.* $B$ is a closed subset of $\mathbb{A}^3 \times \mathbb{P}^1$, so it is a variety. We use the argument of @thm:vspc-normalization: a prevariety with a morphism to a variety is separated if the parts over an open cover are separated. So $X_1$, $X_2$, $X_3$ are varieties, and then $X$ is one.

   *Complete.* Call a morphism $M \to N$ of varieties *good* if $M \times T \to N \times T$ sends closed sets to closed sets for each variety $T$. Since $\mathbb{P}^1$ is complete, the projection $\mathbb{A}^3 \times \mathbb{P}^1 \to \mathbb{A}^3$ is good, and so is $\beta$, because $B$ is closed. Composites of good morphisms are good, and the property can be tested on an open cover of $N$. So $\psi$ is good. Since $\mathbb{P}^3$ is complete, $X$ is complete.

3. We describe the parts of the fibres on $X_3$. The point $q_3$ is $x = y = w = 0$. On page II its fibre is $w = y = 0$, with the coordinate $x_1$. On page $\mathrm{I}'$ it is $x = y = 0$, with the coordinate $w_2$. On page $\mathrm{I}''$ it is $x = 0$ and $w_1y_1 = 0$, two lines that cross. So the fibre consists of two curves.
   - $l_1^0$ is $x = y_1 = 0$ on page $\mathrm{I}''$ and $w = y = 0$ on page II, with $x_1 = 1/w_1$.
   - $m$ is $x = w_1 = 0$ on page $\mathrm{I}''$ and $x = y = 0$ on page $\mathrm{I}'$, with $w_2 = 1/y_1$.

   Each is a copy of $\mathbb{P}^1$. The fibre over the point $x = e$ of $c_2$, with $e \ne 0$, is $x = e$, $w_1 = 0$ on page $\mathrm{I}''$ and $x = e$, $y = 0$ on page $\mathrm{I}'$. This is a curve $l_2$, and for $e = 0$ the same equations give $m$. The fibre over the point $y = e$ of $c_1$, with $e \ne 0$, is $x = 0$, $w_1y_1 = e$ on page $\mathrm{I}''$. This is a curve $l_1$, and for $e = 0$ the equations give $l_1^0 \cup m$.

4. *Line bundles on $\mathbb{A}^2$ are trivial.* Let $g_{ij}$ be transition functions for a cover $U_1, \dots, U_r$ of $\mathbb{A}^2$. As in the solution of @exr:vspc-picard-pn, with irreducible polynomials $P$ in the place of forms, we get $F = \prod P^{n_P}$ such that $h_i = g_{i1}/F$ is regular without zeros on $U_i$. Then $g_{ij} = h_ih_j^{-1}$.

   *The curves $l_2$ and $m$.* Let $S_2 \subseteq X_3$ be the closed surface with $w_1 = 0$ on page $\mathrm{I}''$ and $y = 0$ on page $\mathrm{I}'$. It has two pages $\mathbb{A}^2$ with the coordinates $(x, y_1)$ and $(x, w_2)$, and $w_2 = 1/y_1$. On each page $\mathcal{L}$ is trivial. So $\mathcal{L}|_{S_2}$ is given by one function without zeros for $w_2 \ne 0$. The units of $k[x, w_2, w_2^{-1}]$ are the $\gamma w_2^b$ with $\gamma \in k$, $\gamma \ne 0$. Take $\mathrm{I}'$ as the first page and $\mathrm{I}''$ as the second one. The transition function is $\gamma w_2^b$, and the restriction to each curve $x = e$ is $\mathcal{O}(b)$. So all these $l_2$ and $m$ have the degree $b$.

   *The curves $l_1$ and $l_1^0$.* Let $S_1 \subseteq X_3$ be the closed surface with $w = 0$ on page II and $x = 0$ on the pages $\mathrm{I}'$ and $\mathrm{I}''$. Its three pages are copies of $\mathbb{A}^2$ with the coordinates $(y, x_1)$, $(y, w_2)$ and $(w_1, y_1)$, and $\mathcal{L}$ is trivial on each of them. The pages $\mathrm{I}''$ and II meet where $w_1 \ne 0$, so
   $$ g_{\mathrm{I}'',\mathrm{II}} = \gamma_1 w_1^a , \qquad g_{\mathrm{I}',\mathrm{I}''} = \gamma_2 w_2^{b'} $$
   with constants $\gamma_1, \gamma_2 \ne 0$. On $l_1^0$ the first function is the transition function from $x_1 = 1/w_1$ to $w_1$, so the degree is $a$. On $m$ the second one gives the degree $b'$, so $b' = b$. Now $w_1 = yw_2$, and @eq:vspc-cocycle gives
   $$ g_{\mathrm{I}',\mathrm{II}} = \gamma_1\gamma_2 \, y^a \, w_2^{a + b} . $$
   The curve $l_1$ with $y = e \ne 0$ lies on the pages $\mathrm{I}'$ and II, and $x_1 = 1/(ew_2)$. So the degree of $\mathcal{L}$ on it is $a + b$ for each $e$.

   So the formula holds for the points of $c_1$ in $V_3$. The curves $l_2$ over $c_2 \cap V_3$ include all $l_2$, because the points of $c_2$ on no other line have $x \ne 0$ and $z \ne 0$. The same is true for $c_1$, with $y \ne 0$ and $z \ne 0$.

5. The construction does not change if we permute the indices $1, 2, 3$ cyclically. So there are curves $l_2^0$ over the common point of $c_2$ and $c_3$, and $l_3^0$ over the common point of $c_3$ and $c_1$. With $d_i = \deg(\mathcal{L}|_{l_i})$ and $d_i^0 = \deg(\mathcal{L}|_{l_i^0})$ we have
   $$ d_1 = d_1^0 + d_2 , \qquad d_2 = d_2^0 + d_3 , \qquad d_3 = d_3^0 + d_1 . $$
   So $d_1^0 + d_2^0 + d_3^0 = 0$ for each line bundle $\mathcal{L}$ on $X$.

   Suppose that $X$ is a closed subvariety of some $\mathbb{P}^N$, and let $\mathcal{L}$ be the restriction of $\mathcal{O}(1)$. Let $l \subseteq X$ be a curve with $l \cong \mathbb{P}^1$. There is a linear form that vanishes at one point of $l$ and not at another one. It gives a section of $\mathcal{L}|_l$ that has a zero and is not $0$. For $d < 0$ the bundle $\mathcal{O}(d)$ has no such section, and for $d = 0$ the sections are constants. So $\deg(\mathcal{L}|_l) \ge 1$. Then $d_1^0 + d_2^0 + d_3^0 \ge 3$, a contradiction. So $X$ is not projective.
:::

::: solution exr:vspc-orbit-space
*Orbits in affine open sets.* Let $X \subseteq \mathbb{P}^n$ with the closure $\overline{X}$, let $Z = \overline{X} \setminus X$, and let $O = \{ p_1, \dots, p_r \}$ be an orbit. The set $Z$ is closed. For each $i$ the point $p_i$ is not in the closed set $Z \cup (O \setminus \{ p_i \})$. So there is a form $F_i$ that vanishes on this set and not at $p_i$. We multiply $F_i$ by a power of a linear form that is not $0$ at $p_i$, so that all $F_i$ get the same degree, at least $1$. Then $F = F_1 + \dots + F_r$ vanishes on $Z$ and at no point of $O$. By @prop:mrat-veronese we can treat $F$ as a linear form. So the complement of $V(F)$ in $\mathbb{P}^n$ is affine, and $U = \overline{X} \setminus V(F)$ is affine too. It is an open subset of $X$ that contains $O$.

The sets $gU$ with $g \in G$ are affine and open, and they contain $gO = O$. By @exr:vspc-affine-intersection $W = \bigcap_{g \in G} gU$ is affine. It contains $O$, and $G$ maps it to itself.

*A prevariety.* Let $\pi : X \to X/G$ be the map to the orbits. A set $V$ is open if $\pi^{-1}(V)$ is open, and $f : V \to k$ is regular if $f \circ \pi$ is regular. The three conditions of @def:vspc-space hold, since they hold on $X$. Every open cover of $X$ has a finite subcover, so finitely many sets $W_1, \dots, W_r$ as above cover $X$. Since $\pi^{-1}(\pi(W_i)) = W_i$, the set $\pi(W_i)$ is open. By part 3 of @thm:vspc-quotient it is the affine variety $W_i/G$. So $X/G$ is a prevariety.

*Separated.* Let $\Delta$ be the diagonal of $X/G$. Its preimage in $X \times X$ is the union of the graphs of the finitely many $g \in G$, so it is closed. The map $W_i \times W_j \to \pi(W_i) \times \pi(W_j)$ is surjective, and $k[W_i] \otimes_k k[W_j]$ is a finite algebra over $k[W_i]^G \otimes_k k[W_j]^G$. So the map is finite and sends closed sets to closed sets (@prop:vdim-finite). The part of $\Delta$ in $\pi(W_i) \times \pi(W_j)$ is the image of its preimage, so it is closed. These sets cover the product, and $\Delta$ is closed.

*Part 4.* The proof of part 4 of @thm:vspc-quotient used only that the fibres are the orbits and part 3, which is now the definition. So it holds here.
:::

::: solution exr:vspc-sign-invariants
The input is $n = (2, 2)$ with the rows $(1, 1, 0)$ and $(0, 1, 1)$. The program returns $(2, 0, 0)$, $(0, 2, 0)$, $(0, 0, 2)$ and $(1, 1, 1)$. With $u = x^2$, $v = y^2$, $w = z^2$ and $m = xyz$ we have $m^2 = uvw$. The ring $k[x, y, z]$ is finite over the invariants, so they have dimension $3$. The kernel of the map from the polynomial ring in $u, v, w, m$ is therefore a prime ideal of height $1$. It contains $m^2 - uvw$, which is irreducible because $uvw$ is not a square. So there is no other relation.

For all sign changes the generators are $x^2, y^2, z^2$, with no relation, and the quotient is $\mathbb{A}^3$.
:::

::: solution exr:vspc-lean
The polynomial $\prod_{g \in G} (T - gb)$ has the leading coefficient $1$, and $b$ is a zero, from the factor of $g = 1$. An element $h \in G$ permutes the factors, so it fixes the coefficients.

```lean
import Mathlib.RingTheory.Invariant.Basic

example {G B : Type*} [Group G] [Finite G] [CommRing B] [MulSemiringAction G B] (b : B) :
    ∃ f : Polynomial (FixedPoints.subring B G), f.Monic ∧ Polynomial.aeval b f = 0 := by
  have : Fintype G := Fintype.ofFinite G
  have hs : ((MulSemiringAction.charpoly G b).coeffs : Set B) ⊆ FixedPoints.subring B G := by
    intro c hc
    obtain ⟨n, -, rfl⟩ := Polynomial.mem_coeffs_iff.mp hc
    exact fun g => MulSemiringAction.smul_coeff_charpoly b n g
  refine ⟨(MulSemiringAction.charpoly G b).toSubring _ hs, ?_, ?_⟩
  · exact (Polynomial.monic_toSubring _ _ hs).mpr (MulSemiringAction.monic_charpoly G b)
  · have h : ((MulSemiringAction.charpoly G b).toSubring _ hs).map
        (algebraMap (FixedPoints.subring B G) B) = MulSemiringAction.charpoly G b :=
      Polynomial.map_toSubring _ _ hs
    rw [Polynomial.aeval_def, ← Polynomial.eval_map, h, MulSemiringAction.eval_charpoly]
```

In Mathlib the polynomial has the name `MulSemiringAction.charpoly`. The statement `hs` says that all its coefficients are fixed by $G$, so `toSubring` can move the polynomial to the subring.
:::
