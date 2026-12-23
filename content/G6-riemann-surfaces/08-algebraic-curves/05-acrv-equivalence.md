---
title: Surfaces and function fields
---

A holomorphic map between surfaces carries functions back. This turns questions about surfaces into questions about fields. In this section homomorphisms between function fields are *over $\mathbb{C}$*: they take each constant to itself. They are injective, as all homomorphisms of fields are.

::: proposition prop:acrv-field-maps (Maps of surfaces and maps of fields) {lean="none: the proof uses that the function field is a finite extension, which rests on the degree of a holomorphic map that Mathlib does not have"}
Let $X$ and $Y$ be compact Riemann surfaces.

1. A holomorphic map $F \colon X \to Y$ that is not constant gives a homomorphism $F^* \colon \mathcal{M}(Y) \to \mathcal{M}(X)$, $F^* h = h \circ F$, over $\mathbb{C}$. If $E \colon Y \to Z$ is another such map, then $(E \circ F)^* = F^* E^*$.
2. The degree of the extension $\mathcal{M}(X)$ of $F^* \mathcal{M}(Y)$ is $\deg F$.
3. Every homomorphism $\alpha \colon \mathcal{M}(Y) \to \mathcal{M}(X)$ over $\mathbb{C}$ is $F^*$ for exactly one holomorphic map $F$ that is not constant.
:::

::: proof
*Part 1.* $F$ is onto, so $h \circ F$ is not the constant $\infty$, and it is meromorphic. The rules for sums, products and compositions are clear.

*Part 2.* Let $f \in \mathcal{M}(Y)$ have degree $m \geq 1$. Then $F^* f = f \circ F$ has degree $m \deg F$. By @thm:acrv-finite-extension $\mathcal{M}(X)$ has degree $m \deg F$ over $\mathbb{C}(F^* f)$, and $F^* \mathcal{M}(Y)$ has degree $m$ over it. The tower law (@thm:fld-tower) gives the quotient $\deg F$.

*Part 3, existence.* Let $g$ be the genus of $Y$, and let $D = (2g + 1) q$ for a point $q \in Y$. Since $1 \in L(D)$, there is a basis $f_0 = 1, f_1, \dots, f_n$ of $L(D)$, with $n \geq 1$. By @thm:acrv-very-ample $\varphi_D = (1 : f_1 : \dots : f_n)$ embeds $Y$ in $\mathbb{P}^n$ with an image $C$. Let $u_j = \alpha(f_j)$. These are meromorphic functions on $X$, and $\psi = (1 : u_1 : \dots : u_n)$ extends to a holomorphic map $X \to \mathbb{P}^n$, as in part 1 of @thm:divl-linear-system-map. If a homogeneous polynomial $G$ vanishes on $C$, then $G(1, f_1, \dots, f_n) = 0$ in $\mathcal{M}(Y)$. Apply $\alpha$: $G(1, u_1, \dots, u_n) = 0$ in $\mathcal{M}(X)$, so $G$ vanishes on $\psi(X)$. By part 1 of @thm:acrv-algebraic, $\psi(X) \subseteq C$. So $F = \varphi_D^{-1} \circ \psi$ is a holomorphic map $X \to Y$, with $f_j \circ F = u_j$ for each $j$. Here $f_1$ is not constant, so $u_1$ is not constant, since $\alpha$ is injective and fixes the constants. Hence $F$ is not constant. By @cor:acrv-rational-functions every $h \in \mathcal{M}(Y)$ is a rational expression in $f_1, \dots, f_n$. The homomorphisms $F^*$ and $\alpha$ agree on the $f_j$ and on $\mathbb{C}$, so they are equal.

*Part 3, uniqueness.* Let $F^* = E^*$ and suppose that $F(p) \neq E(p)$ for some $p \in X$. By @lem:acrv-values there is an $h \in \mathcal{M}(Y)$ with different finite values at these two points. Then $h \circ F \neq h \circ E$, a contradiction.
:::

::: example ex:acrv-subfield (A map of degree 2)
On $X$: $y^2 = x^6 - 1$, of genus $2$, and $Y$: $v^2 = u^3 - 1$, of genus $1$, take $\alpha(u) = x^2$ and $\alpha(v) = y$. The equation of $Y$ goes to the equation of $X$, so $\alpha$ is a homomorphism of the fields. It belongs to the map $F(x, y) = (x^2, y)$. The elements $1, x$ form a basis of $\mathcal{M}(X)$ over $\mathbb{C}(x^2, y)$, so $\deg F = 2$. By @eq:brc-riemann-hurwitz $F$ has $2$ ramification points, since $2 = 2 \cdot 0 + 2$. They are the points $(0, \pm i)$.
:::

::: theorem thm:acrv-equivalence (Surfaces and their fields) {lean="none: the proof uses the maps of surfaces and of fields and the construction of a surface from a field of transcendence degree 1, which Mathlib does not have"}
1. Two compact Riemann surfaces $X$ and $Y$ are biholomorphic if and only if $\mathcal{M}(X)$ and $\mathcal{M}(Y)$ are isomorphic over $\mathbb{C}$. The map $F \mapsto F^*$ is a bijection from the biholomorphic maps $X \to Y$ to the isomorphisms $\mathcal{M}(Y) \to \mathcal{M}(X)$ over $\mathbb{C}$.
2. Let $P \in \mathbb{C}[x, y]$ be irreducible of degree $n \geq 1$ in $y$, and let $X_P$ be its surface from @thm:brc-algebraic-function. Then $\mathcal{M}(X_P) \cong \mathbb{C}(x)[y]/(P)$.
3. Every compact Riemann surface is biholomorphic to a surface $X_P$.
:::

::: proof
*Part 1.* If $F$ is biholomorphic with inverse $E$, then $F^* E^* = (E \circ F)^*$ and $E^* F^*$ are identity maps. Conversely, let $\alpha \colon \mathcal{M}(Y) \to \mathcal{M}(X)$ be an isomorphism. By @prop:acrv-field-maps, $\alpha = F^*$ and $\alpha^{-1} = E^*$. Then $(E \circ F)^* = F^* E^*$ is the identity, and so is $(F \circ E)^*$. By uniqueness $E \circ F$ and $F \circ E$ are the identity maps. So $F$ is biholomorphic, and it is the only map with $F^* = \alpha$.

*Part 2.* On $X_P$ the function $x$ has degree $n$. For all but finitely many $t$ its fibre over $t$ consists of the points $(t, y_i)$ for the $n$ different roots $y_i$ of $P(t, y)$. So $y$ has $n$ different values there, and @thm:acrv-primitive applies with $f = x$ and $w = y$. The irreducible polynomial that vanishes at $(x, y)$ is $P$ up to a constant factor, and @eq:acrv-field-quotient is the claim.

*Part 3.* Take $f$, $w$ and $P$ as in @thm:acrv-primitive for $X$. A function that is not constant exists by @thm:hodg-functions-exist. Then $\mathcal{M}(X) \cong \mathbb{C}(x)[y]/(P) \cong \mathcal{M}(X_P)$. Use part 1.
:::

This is the algebraic form of the existence theorem that Section 2.6 left open: every compact Riemann surface is the surface of an algebraic function. The correspondence reverses the direction of the maps (@fig:acrv-dictionary). For example, let $x, y$ be the affine coordinates on the Klein quartic with $z = 1$ and $\zeta = e^{2 \pi i/7}$. The automorphism $\alpha$ of @prop:brc-klein-automorphisms gives the automorphism $\alpha^*$ of the function field, with $x \mapsto \zeta^{-1} x$ and $y \mapsto \zeta^2 y$.

::: figure fig:acrv-dictionary {fig=g6-acrv-dictionary width=0.95}
Surfaces on the left and their function fields on the right. A map $F$ of degree $n$ from $X$ to $Y$ corresponds to a homomorphism $F^*$ in the other direction, and $\mathcal{M}(X)$ is an extension of its image of degree $n$. A function of degree $n$ on $X$ is a map to $\mathbb{P}^1$, and it corresponds to the inclusion of the field $\mathbb{C}(f)$.
:::

Chapter 2 also promised that each hyperelliptic surface has an equation of the known form.

::: proposition prop:acrv-hyperelliptic-equation (Surfaces with a function of degree 2) {lean="none: the proof uses the function field of a compact surface and the genus, which Mathlib does not have"}
Let $X$ be a compact Riemann surface of genus $g$ with a function $f$ of degree $2$. Then $X$ is biholomorphic to the surface $y^2 = h(x)$ of @prop:brc-hyperelliptic-genus for a polynomial $h$ with distinct roots, of degree $2g + 1$ or $2g + 2$. The biholomorphic map takes $f$ to $x$.
:::

::: proof
By @thm:acrv-finite-extension, $1, w$ is a basis of $\mathcal{M}(X)$ over $\mathbb{C}(f)$ for some $w$, and $w^2 + b(f) w + c(f) = 0$. Replace $w$ by $w + \frac{1}{2} b(f)$. Then $w^2 = r(f)$ with $r \in \mathbb{C}(t)$. Multiply $w$ by a rational function of $f$: the denominator of $r$ and all squares of linear factors can be removed. So $w^2 = h(f)$, where $h$ is a polynomial with distinct roots. It is not constant, since $w \notin \mathbb{C}(f)$. The polynomial $y^2 - h(x)$ is irreducible, since $h$ is not a square in $\mathbb{C}(x)$. So $\mathcal{M}(X) \cong \mathbb{C}(x)[y]/(y^2 - h(x))$. On the surface $X_h$ of $y^2 = h(x)$, $x$ has degree $2$ and $y$ takes two values $\pm \sqrt{h(t)}$ on a general fibre, so $\mathcal{M}(X_h)$ is the same field. The isomorphism takes $f$ to $x$, and it comes from a biholomorphic map $X_h \to X$. By @prop:brc-hyperelliptic-genus the genus of $X_h$ is $\lceil \deg h/2 \rceil - 1$, and it is $g$.
:::

::: check chk:acrv-equivalence
1. Which holomorphic map $\mathbb{P}^1 \to \mathbb{P}^1$ belongs to the homomorphism $\mathbb{C}(z) \to \mathbb{C}(z)$ over $\mathbb{C}$ with $z \mapsto z^3 + 1$, and what is its degree?
2. Let $Y$ be compact, and let $\mathcal{M}(Y) \cong \mathbb{C}(z)$ over $\mathbb{C}$. What is $Y$?
3. Complex conjugation of the coefficients is a homomorphism $\mathbb{C}(z) \to \mathbb{C}(z)$. Why does it not come from a holomorphic map?
:::
