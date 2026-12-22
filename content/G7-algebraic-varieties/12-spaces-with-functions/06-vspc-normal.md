---
title: Normalization
---

## Normal varieties

The cusp $y^2 = x^3$ has the function $t = y/x$, which is not regular at the origin. But $t^2 = x$, so $t$ satisfies an equation with the leading coefficient $1$ over the ring of the curve. A function of this kind is bounded near each point, over $\mathbb{C}$ in the usual sense, and so it should have been regular. Varieties on which this happens for all such functions are called normal.

::: definition def:vspc-normal (Normal variety)
An irreducible variety $X$ is a **normal variety** if for each $p \in X$ the local ring $\mathcal{O}_{X,p}$ is [[integrally-closed-domain|integrally closed]] in its field of fractions $k(X)$.
:::

By @prop:intx-normal-local an irreducible affine variety $X$ is normal if and only if $k[X]$ is integrally closed in $k(X)$. So $\mathbb{A}^n$ and $\mathbb{P}^n$ are normal, since polynomial rings are unique factorization domains (@prop:intx-ufd-normal).

::: example ex:vspc-cone-normal (The cone is normal)
The cone $X = V(xz - y^2)$ has the ring $A = k[s^2, st, t^2]$, whose elements are the sums of forms of even degree in $s$ and $t$. Let $f = a/b$ with $a, b \in A$ be integral over $A$. Then $f$ is integral over $k[s, t]$, so $f \in k[s, t]$. Write $f = f_0 + f_1$ with the parts $f_0$ of even degree and $f_1$ of odd degree. From $a = bf_0 + bf_1$ we get $bf_1 = 0$, so $f_1 = 0$ and $f \in A$. So the cone is normal in every characteristic, although it is singular at the vertex.
:::

## The integral closure is finite

Let $A$ be an affine domain with the field of fractions $K$. We want to use the integral closure of $A$ in $K$ as a ring of functions, so it must be finitely generated. A7 proves this for separable extensions (@thm:intx-finite-closure). The next lemma supplies the separability in characteristic $p$.

::: lemma lem:vspc-separable (A separable Noether normalization)
Let $A = k[a_1, \dots, a_n]$ be an affine domain with field of fractions $K$. There are algebraically independent $y_1, \dots, y_d \in A$ such that $A$ is a finite algebra over $k[y_1, \dots, y_d]$ and $K$ is a finite separable extension of $k(y_1, \dots, y_d)$.
:::

::: proof
Induction on $n$. If $a_1, \dots, a_n$ are algebraically independent, take them. This includes the case $n = 0$. Otherwise let $G \in k[T_1, \dots, T_n]$ be a nonzero polynomial of smallest total degree with $G(a_1, \dots, a_n) = 0$. The proof of @lem:vdim-separating shows that some partial derivative of $G$ is not zero. After a renumbering it is $\partial_nG = \partial G/\partial T_n$. It has a smaller degree than $G$, so $(\partial_nG)(a_1, \dots, a_n) \ne 0$.

For $c = (c_1, \dots, c_{n - 1}) \in k^{n - 1}$ put $a_i' = a_i - c_ia_n$ for $i < n$, and let $A' = k[a_1', \dots, a_{n - 1}']$. Then $A = A'[a_n]$, and $a_n$ is a zero of the polynomial
$$ g(T) = G(a_1' + c_1T, \dots, a_{n - 1}' + c_{n - 1}T, T) \in A'[T] . $$ {#eq:vspc-noether}
Let $e$ be the degree of $G$ and $G_e$ its part of degree $e$. The coefficient of $T^e$ in $g$ is $G_e(c_1, \dots, c_{n - 1}, 1) \in k$. The derivative of $g$ at $a_n$ is $\sum_{i < n} c_i \, (\partial_iG)(a_1, \dots, a_n) + (\partial_nG)(a_1, \dots, a_n)$. As a polynomial in $c$ it has a constant term that is not $0$. So both expressions are nonzero polynomials in $c$ with coefficients in $K$. Since $k$ is infinite, there is $c \in k^{n - 1}$ at which both are nonzero.

For this $c$ the element $a_n$ is integral over $A'$, and it is a simple zero of $g$. So $A$ is finite over $A'$, and $K$ is finite and separable over the field of fractions of $A'$. By induction the lemma holds for $A'$, and the $y_j$ for $A'$ work for $A$. Finite algebras can be composed (@prop:intx-tower), and so can separable extensions (A5, @cor:sepn-separable-tower).
:::

::: proposition prop:vspc-finite (The integral closure of an affine domain)
Let $A$ be an affine domain over $k$ with field of fractions $K$. The integral closure $\overline{A}$ of $A$ in $K$ is a finitely generated $A$-module. So $\overline{A}$ is an affine domain.
:::

::: proof
Choose $P = k[y_1, \dots, y_d]$ as in @lem:vspc-separable. The ring $P$ is Noetherian and integrally closed, and $K$ is finite and separable over its field of fractions. By @thm:intx-finite-closure the integral closure of $P$ in $K$ is a finitely generated $P$-module. It contains $A$ and is integral over $A$, and it contains everything in $K$ that is integral over $A$. So it is $\overline{A}$. A finite set of generators over $P$ also generates $\overline{A}$ over $A$, and together with generators of $A$ it generates the $k$-algebra $\overline{A}$.
:::

## The normalization

We call a morphism $\nu : X' \to X$ of varieties *finite* if each point of $X$ has an affine open neighbourhood $V$ for which $\nu^{-1}(V)$ is affine and $k[\nu^{-1}(V)]$ is a finite algebra over $k[V]$, as in Chapter 4. A morphism is *dominant* if its image is dense.

::: theorem thm:vspc-normalization (Normalization)
Let $X$ be an irreducible variety. There are a normal variety $\tilde{X}$ and a finite morphism $\nu : \tilde{X} \to X$, which is an isomorphism over a nonempty open subset of $X$, with this property: for each dominant morphism $\varphi : Z \to X$ from a normal variety $Z$ there is exactly one morphism $\psi : Z \to \tilde{X}$ with $\varphi = \nu \circ \psi$. The pair $(\tilde{X}, \nu)$ is unique up to exactly one isomorphism over $X$.
:::

The variety $\tilde{X}$ with the map $\nu$ is the **normalization of a variety** $X$.

::: proof
The uniqueness follows from the property. If $\nu'$ has it too, then $\nu' = \nu \circ \psi$ and $\nu = \nu' \circ \psi'$, and $\psi \circ \psi'$ and $\psi' \circ \psi$ are identity maps, by the word "one".

*Affine $X$.* Let $A = k[X]$, and let $\tilde{X}$ be the affine variety with the ring $\overline{A}$ of @prop:vspc-finite. The inclusion $A \subseteq \overline{A}$ gives a finite morphism $\nu$, and $\tilde{X}$ is normal. The module $\overline{A}$ has finitely many generators, which are fractions of elements of $A$. For a common denominator $h$ we get $\overline{A}_h = A_h$, so $\nu$ is an isomorphism over $D(h)$.

Let $\varphi : Z \to X$ be dominant with $Z$ normal. Then $\varphi^* : A \to \mathcal{O}_Z(Z)$ is injective, and it extends to $\varphi^* : k(X) \to k(Z)$. Let $b \in \overline{A}$. For each $z \in Z$ the element $\varphi^*(b)$ is integral over $\mathcal{O}_{Z,z}$, so it lies in this ring. Hence $\varphi^*(b)$ is regular at every point, and $\varphi^*(b) \in \mathcal{O}_Z(Z)$. So $\varphi^*$ gives a homomorphism $\overline{A} \to \mathcal{O}_Z(Z)$, and by @prop:vspc-to-affine it belongs to a morphism $\psi : Z \to \tilde{X}$. We have $\nu \circ \psi = \varphi$, since both sides give the same homomorphism on $A$. If $\psi'$ is another solution and $b = a/h$ with $a, h \in A$, then $\psi'^*(b) \, \varphi^*(h) = \varphi^*(a)$ in $k(Z)$ with $\varphi^*(h) \ne 0$. So $\psi'^*(b) = \varphi^*(b)$, and $\psi' = \psi$.

*Restriction.* Suppose that $\nu : \tilde{X} \to X$ has the property, and let $V \subseteq X$ be open and nonempty. Then $\nu^{-1}(V) \to V$ has it too. Indeed, a dominant morphism $Z \to V$ is also a dominant morphism to $X$, and the image of $\psi$ lies in $\nu^{-1}(V)$.

*Gluing.* Let $X$ be the union of the nonempty affine open sets $X_1, \dots, X_r$ with the normalizations $\nu_i : \tilde{X}_i \to X_i$. Let $U_{ij} = \nu_i^{-1}(X_i \cap X_j)$. Both $U_{ij}$ and $U_{ji}$ have the property over $X_i \cap X_j$. So there is exactly one isomorphism $\varphi_{ij} : U_{ij} \to U_{ji}$ over $X_i \cap X_j$. The conditions @eq:vspc-inverse and @eq:vspc-triple hold, because on both sides there are isomorphisms over the same open set, and there is only one. By @thm:vspc-gluing we get a prevariety $\tilde{X}$ and a morphism $\nu : \tilde{X} \to X$ with $\nu^{-1}(X_i) = \tilde{X}_i$. It is finite, and it is an isomorphism over a nonempty open set. $\tilde{X}$ is irreducible, since the $\tilde{X}_i$ are irreducible and meet each other, and its local rings are integrally closed.

*Separation.* The set $E = \{ (z, z') : \nu(z) = \nu(z') \}$ is closed in $\tilde{X} \times \tilde{X}$, because $X$ is separated. It is covered by the open sets $\tilde{X}_i \times \tilde{X}_i$, and in each of them the diagonal is closed, since $\tilde{X}_i$ is affine. So the diagonal of $\tilde{X}$ is closed in $E$, and $\tilde{X}$ is a variety.

*The property.* Let $\varphi : Z \to X$ be dominant with $Z$ normal. Over each $X_i$ there is exactly one lift $\varphi^{-1}(X_i) \to \tilde{X}_i$. On the overlaps the lifts agree by uniqueness, so they are the pieces of one morphism $\psi$.
:::

::: example ex:vspc-normalize (The cusp, the node and the umbrella)
1. The cusp $y^2 = x^3$ has the ring $A = k[t^2, t^3]$ (@ex:avar-cusp). Its field is $k(t)$, and $t$ is integral over $A$. Since $k[t]$ is integrally closed, $\overline{A} = k[t]$, and $\nu(t) = (t^2, t^3)$. This map is bijective, but it is not an isomorphism.
2. Let $\operatorname{char} k \ne 2$. The node $y^2 = x^2(x + 1)$ has the ring of the polynomials $g \in k[t]$ with $g(1) = g(-1)$ (@prop:avar-node-ring). Again $t = y/x$ is integral, since $t^2 = x + 1$. The normalization is $\nu(t) = (t^2 - 1, t^3 - t)$, and two points lie over the double point (@fig:vspc-normalize).
3. *Whitney's umbrella* is the surface $X = V(x^2 - y^2z)$. The map $\nu(u, v) = (uv, u, v^2)$ sends $\mathbb{A}^2$ to $X$. The polynomial $x^2 - y^2z$ has degree $1$ in $z$ and no common factor in its coefficients, so it is irreducible. The kernel of $\nu^* : k[x, y, z] \to k[u, v]$ is a prime ideal that contains it. The image $k[uv, u, v^2]$ has dimension $2$, because $k[u, v]$ is finite over it. So the kernel has height $1$, and it is generated by $x^2 - y^2z$. The fraction $x/y$ goes to $v$, and $v^2 = z$. So $k[u, v]$ is the integral closure of $k[X]$, and $\nu$ is the normalization, in every characteristic. The point $(0, 0, c)$ has the preimages $(0, v)$ with $v^2 = c$. For $c \ne 0$ these are two points if $\operatorname{char} k \ne 2$ and one point if $\operatorname{char} k = 2$ (@fig:vspc-umbrella).
:::

::: figure fig:vspc-normalize {fig=g7-vspc-normalize width=0.9}
The normalization of the node separates the two branches at the double point. The normalization of the cusp is bijective, and it makes the sharp point smooth. In both cases the line above is $\mathbb{A}^1$ with the coordinate $t$.
:::

::: figure fig:vspc-umbrella {fig=g7-vspc-umbrella width=0.95}
Whitney's umbrella $x^2 = y^2z$ with real points and the plane over it. The two marked points $(0, v)$ and $(0, -v)$ go to one point of the double line. The dashed part of this line, with $z < 0$, also belongs to $X$, and its points come from imaginary $v$.
:::

A normal variety can have singular points, but not too many.

::: proposition prop:vspc-codimension-two (Singular points of a normal variety)
Let $X$ be a normal variety of dimension $n$. Then $\dim \operatorname{Sing} X \le n - 2$ or $\operatorname{Sing} X = \emptyset$. In particular a normal curve is smooth.
:::

::: proof
The statement can be tested on an affine open cover, so let $X$ be affine with the ring $A$. Suppose that $\dim \operatorname{Sing} X \ge n - 1$. By @thm:tspc-smooth-dense the set $\operatorname{Sing} X$ is closed and not $X$. So it has an irreducible component $Z$ of dimension $n - 1$, and $n \ge 1$. Let $\mathfrak{p} \subseteq A$ be the prime ideal of $Z$. Its height is $1$ by @prop:nlst-catenary. The ring $A_{\mathfrak{p}}$ is an integrally closed Noetherian local domain of dimension $1$. By @thm:dede-dvr its maximal ideal is generated by one element $t$, and we may take $t \in \mathfrak{p}$. Let $g_1, \dots, g_m$ generate $\mathfrak{p}$. There is $h \in A \setminus \mathfrak{p}$ with $hg_i \in tA$ for all $i$. So $t$ generates the ideal of $Z$ in the ring $A_h$.

By @thm:tspc-smooth-dense there is a smooth point $z$ of $Z$ in the nonempty open subset $Z \cap D(h)$. The local ring of $Z$ at $z$ is $\mathcal{O}_{X,z}/(t)$. By @thm:tspc-cotangent its maximal ideal is generated modulo its square by $n - 1$ elements, and by Nakayama's lemma these generate it. Together with $t$ we get $n$ generators of the maximal ideal of $\mathcal{O}_{X,z}$. So $\dim T_zX \le n$, and $z$ is a smooth point of $X$. This contradicts $z \in \operatorname{Sing} X$.
:::

The umbrella is singular along the line $x = y = 0$, which has dimension $1$. So the proposition shows again that it is not normal. For an irreducible surface in $\mathbb{A}^3$ the converse holds too: if its singular set is finite, it is normal. We do not need this.

::: check chk:vspc-normal
1. Is the curve $xy = 0$ a normal variety? Is the curve $y = x^2$?
2. Find the normalization of $y^2 = x^5$.
3. Let $\nu : \tilde{C} \to C$ be the normalization of an irreducible projective curve. Why is $\tilde{C}$ smooth? It is also complete. What does @prop:vspc-curves then say?
:::
