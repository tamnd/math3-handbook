---
title: Solutions
---

## Check yourself

::: answer chk:tspc-opening
1. For $v = (a, b)$ we have $(1 + tb)^2 - (1 + ta)^3 = t(2b - 3a) + t^2(\dots)$. So the line touches exactly when $2b = 3a$. In characteristic $2$ this is $a = 0$, and in characteristic $3$ it is $b = 0$.
2. We get $-2ta + t^2(a^2 + b^2)$. If $\operatorname{char} k \ne 2$, the zero is at least double exactly for $a = 0$, the line $x = 0$. In characteristic $2$ the polynomial is $(x + y)^2$, and every line has at least a double zero.
3. $F$ vanishes on the whole line, so the zero at $t = 0$ has order greater than every number. At $(0, 0, 1)$ we get $ta(1 + tc) - t^2b^2$, so the tangent directions are those with $a = 0$. The direction $(0, 0, 1)$ is one of them.
:::

::: answer chk:tspc-tangent
1. The ideal is $(xy)$, with the derivatives $(y, x)$. At $(0, 0)$ they vanish, so $T_pX = k^2$. At $(1, 0)$ they are $(0, 1)$, so $T_pX = k \times \{ 0 \}$.
2. To $e_i$ belongs $f \mapsto \partial f/\partial x_i(p)$. The classes of $x_1 - p_1, \dots, x_n - p_n$ are the dual basis, so the class of $x_i - p_i$ is dual to $e_i$.
3. Let $f$ vanish on the three axes. Then $f(t, 0, 0) = 0$, so $f$ has no term $cx$, and in the same way no terms $cy$ and $cz$. So the tangent space at the origin is $k^3$. For a closed subset of $\mathbb{A}^2$ all tangent spaces have dimension at most $2$. An isomorphism preserves these dimensions.
:::

::: answer chk:tspc-differential
1. The matrix has the rows $(1, 0)$ and $(y, x)$. For $x \ne 0$ it is invertible, the kernel is $0$, and the fibre is a point. For $x = 0$ the kernel is $\{ 0 \} \times k$. The fibre is the line $x = 0$, and it has the same tangent space.
2. No. Such a $\varphi$ is an isomorphism $X \to Z$ followed by the inclusion of a closed subset $Z$. The differential of the first map is an isomorphism, and that of the second is an inclusion. So $d_p\varphi$ would be injective.
3. We have $(E + tA)^2 = E + 2tA + t^2A^2$. So the differential is $A \mapsto 2A$ on the matrices with trace $0$. In characteristic $2$ it is $0$.
:::

::: answer chk:tspc-smooth
1. The derivatives of $y^2 - x^3 - x$ are $-3x^2 - 1$ and $2y$. If $\operatorname{char} k \ne 2$, a singular point has $y = 0$, so $x = 0$ or $x^2 = -1$. The first derivative is then $-1$ or $2$, and it is not $0$. So the curve is smooth. In characteristic $2$ we get $x^2 = 1$, so $x = 1$ and $y^2 = 0$. The only singular point is $(1, 0)$.
2. The planes are smooth and meet only in the origin, so $\operatorname{Sing} X = \{ 0 \}$ by @eq:tspc-sing-union. A polynomial that vanishes on $X$ vanishes on the four axes, so it has no linear terms. Hence $\dim T_0X = 4$, although $\dim_0 X = 2$.
3. Tangent spaces and dimensions both add: $\dim T_{(p,q)}(X \times Y) = \dim T_pX + \dim T_qY$, and $\dim_{(p,q)}(X \times Y) = \dim_p X + \dim_q Y$ by @prop:vdim-product for the components. Neither of the differences $\dim T_pX - \dim_p X$ and $\dim T_qY - \dim_q Y$ is negative. So their sum is $0$ exactly when both are $0$.
:::

::: answer chk:tspc-parameters
1. The tangent line is $p_1v_1 + p_2v_2 = 0$. The linear form $v_1$ is not $0$ on it exactly when $p_2 \ne 0$. So $x - p_1$ is a local parameter at every point except $(1, 0)$ and $(-1, 0)$.
2. We start with $y = u + \dots$ and put this into $y = u + y^3$. This gives $y = u + u^3 + \dots$, and then $y^3 = u^3 + 3u^5 + \dots$. So $T(y) = u + u^3 + 3u^5 + \dots$.
3. The dimension is $2 + 2 - 3 = 1$, and the tangent space is the line in which the two tangent planes meet.
:::

::: answer chk:tspc-bertini
1. The derivatives at $[1 : 1 : 1]$ are $(1, -2, 1)$, so $\mathbb{T}_pX$ is the line $x - 2y + z = 0$. The points of $X$ are $[s^2 : st : t^2]$. The line $ax + by + cz = 0$ meets $X$ in the zeros of $as^2 + bst + ct^2$. There is only one zero exactly when $b^2 = 4ac$. These lines are the tangent lines.
2. The derivatives are $dx^{d - 1}, dy^{d - 1}, dz^{d - 1}$. If $d \ne 0$ in $k$, they have no common zero, and the form is smooth. If the characteristic $p$ divides $d$, then the form is a $p$-th power, and it is singular.
3. Let $o$ be the vertex. For $p \ne o$ the tangent plane $\mathbb{T}_pX$ contains $o$. So a plane $H$ with $o \notin H$ contains no $\mathbb{T}_pX$ with $p \in H$, and $X \cap H$ is smooth by @prop:tspc-transversal. In the proof the rank of $J(a)$ must be $n - r$ at every point. At $o$ it is $0$. So the minors vanish at the pairs $(o, H)$ with *all* planes $H$, and they define a closed set of dimension $3$. The set $Z$ itself contains no pair $(o, H)$, since $\mathbb{T}_oX = \mathbb{P}^3$ lies in no plane. Its dimension is $2$, but it is not closed. The proof needs a closed set of dimension at most $n - 1 = 2$.
:::

::: answer chk:tspc-dual
1. Up to a factor the form has the matrix $A$ with $a_{13} = a_{31} = 1$, $a_{22} = -2$ and zeros elsewhere. In $A^{-1}$ the entry $-2$ becomes $-1/2$. So $C^*$ is $2uw - v^2/2 = 0$, that is, $v^2 = 4uw$. The tangent line at $[1 : 1 : 1]$ is $[1 : -2 : 1]$, and $4 = 4$.
2. For $X = \{ p \}$ we have $\mathbb{T}_pX = \{ p \}$, and $X^*$ is the set of all hyperplanes through $p$, a hyperplane in $\check{\mathbb{P}}^n$. For a line $X$ in $\mathbb{P}^2$ each tangent space is $X$, so $X^*$ is one point.
3. The differential is $(y, x)$, and $W$ is the origin, in every characteristic. The fibres over $q \ne 0$ are smooth. The fibre over $0$ is the union of the axes, and it is singular. So the largest $V$ is $\mathbb{A}^1 \setminus \{ 0 \}$.
:::

::: answer chk:tspc-link-g4
1. The functions $x_i - p_i$ for $i \le n$. If they vanish on a vector of $T_pX$, then the other coordinates of the vector vanish too, since $B$ is invertible. So their linear parts are a basis of $(T_pX)^*$.
2. At a real point $p$ we can choose the $f_j$ among the real generators. The implicit function theorem for real variables gives a chart with $n$ real coordinates. So the set of the real points is empty or a manifold of dimension $n$. For $x^2 + y^2 + 1 = 0$ it is empty.
:::

## Exercises

::: solution exr:tspc-cone
The polynomial $xy - z^3$ has degree $1$ in $x$, and $y$ and $z^3$ have no common factor. So it is irreducible, and it generates $I(X)$. Its derivatives are $(y, x, -3z^2)$. At the origin they vanish, and $T_0X = k^3$. At $(1, 1, 1)$ we get $T_pX = \{ v : v_1 + v_2 = 3v_3 \}$. In characteristic $3$ this is $v_1 + v_2 = 0$.

The tangent space at $(x, y, z)$ is the same exactly when $(y, x, -3z^2) = s(1, 1, -3)$ with $s \ne 0$. So $x = y = s$, and the equation of $X$ gives $z^3 = s^2$.

- If $\operatorname{char} k \ne 3$, also $z^2 = s$. Then $z^3 = z^4$ with $z \ne 0$, so $z = 1$ and $s = 1$. Only the point $(1, 1, 1)$ itself has this tangent space.
- In characteristic $3$ the third coordinate gives no condition. Write $s = t^3$. Then $z^3 = t^6$, so $z = t^2$. The points are $(t^3, t^3, t^2)$ with $t \ne 0$, a whole curve on $X$.
:::

::: solution exr:tspc-singular-cubic
We have $x^3 - 3x + 2 = (x - 1)^2(x + 2)$. This is not a square in $k[x]$, since its degree is odd. So $f = y^2 - x^3 + 3x - 2$ is irreducible, and it generates the ideal of the curve. Its derivatives are $-3x^2 + 3$ and $2y$.

*Characteristic not $2$ or $3$.* Here $y = 0$ and $x = \pm 1$. For $x = -1$ the right side is $4 \ne 0$. So $(1, 0)$ is the only singular point.

*Characteristic $3$.* The first derivative is $0$, and $y = 0$. Since $2 = -1$, the right side is $(x - 1)^3$. So $x = 1$.

*Characteristic $2$.* The second derivative is $0$. The first one gives $x^2 = 1$, so $x = 1$, and then $y^2 = 0$. In all cases the singular point is $(1, 0)$.

With $x = 1 + u$ the equation is $y^2 = u^2(u + 3)$. If $\operatorname{char} k \ne 2, 3$, the terms of lowest degree are $y^2 - 3u^2$, a product of two different linear forms. This is a node. In characteristic $3$ we get the cusp $y^2 = u^3$. In characteristic $2$ we get $y^2 = u^3 + u^2$, or $(y - u)^2 = u^3$, a cusp too.
:::

::: solution exr:tspc-umbrella
Let $F = x^2w - y^2z$. It has degree $1$ in $w$, and $x^2$ and $y^2z$ have no common factor. So $F$ is irreducible, and the singular points of the surface are the common zeros of $F$ and its derivatives. The derivatives by $x, y, z, w$ are
$$ 2xw , \quad -2yz , \quad -y^2 , \quad x^2 . $$
The last two give $x = y = 0$. Then the others vanish too, and $F = 0$. So the singular locus is the line $x = y = 0$, in every characteristic.
:::

::: solution exr:tspc-cusp-map
By @eq:tspc-jacobian, $d_t\varphi$ is the column $(2t, 3t^2)$. Let $t \ne 0$. In characteristic $2$ the second entry is not $0$, and in all others the first is not $0$. So $d_t\varphi$ is injective. The derivatives $(-3x^2, 2y)$ of the equation $y^2 - x^3$ at $(t^2, t^3)$ are not both $0$, for the same reason. So $T_{\varphi(t)}C$ has dimension $1$, and $d_t\varphi$ is an isomorphism.

For $t = 0$ the differential is $0$, so it is not injective. Since $T_{(0,0)}C = k^2$, it is not surjective.
:::

::: solution exr:tspc-product
Tangent spaces depend only on affine neighbourhoods. So let $X \subseteq \mathbb{A}^m$ and $Y \subseteq \mathbb{A}^n$ be affine. By @eq:tspc-jacobian the differentials of the projections are the coordinate projections of $k^{m + n}$ to $k^m$ and $k^n$. So the map of the proposition is $(v, w) \mapsto (v, w)$. It is injective, and we must show that every pair $(v, w)$ with $v \in T_pX$ and $w \in T_qY$ lies in $T = T_{(p,q)}(X \times Y)$.

The morphism $X \to X \times Y$, $x \mapsto (x, q)$, has the differential $v \mapsto (v, 0)$. So $(v, 0) \in T$. In the same way $y \mapsto (p, y)$ gives $(0, w) \in T$. Since $T$ is a vector space, $(v, w) \in T$.
:::

::: solution exr:tspc-chain
Let $q = \varphi(p)$ and $u = \psi(q)$. For functions we have $(\psi \circ \varphi)^* = \varphi^* \circ \psi^*$. So the induced maps satisfy the same rule on
$$ \mathfrak{m}_u/\mathfrak{m}_u^2 \to \mathfrak{m}_q/\mathfrak{m}_q^2 \to \mathfrak{m}_p/\mathfrak{m}_p^2 . $$
Dual maps reverse the order of a composition, and this gives the chain rule. In terms of derivations, $D \circ (\psi \circ \varphi)^* = (D \circ \varphi^*) \circ \psi^*$.

The pullback of the identity is the identity, so its differential is the identity. If $\varphi$ has the inverse morphism $\psi$, then $d_q\psi \circ d_p\varphi$ and $d_p\varphi \circ d_q\psi$ are identities. If $\varphi$ is constant, a function that vanishes at $q$ has the pullback $0$. So $\varphi^*$ is $0$ on $\mathfrak{m}_q$, and $d_p\varphi = 0$.
:::

::: solution exr:tspc-orthogonal
1. We have $(E + tA)^{\mathsf{T}}(E + tA) - E = t(A^{\mathsf{T}} + A) + t^2A^{\mathsf{T}}A$. So the linear parts of the $n^2$ equations at $E$ are the entries of $A^{\mathsf{T}} + A$. Hence $T_E\mathrm{O}_n(k)$ is contained in the space of the matrices with $A^{\mathsf{T}} = -A$. As $2 \ne 0$, their diagonal is $0$, and the entries above the diagonal are free. So the dimension of this space is $n(n - 1)/2$.

   The matrix $A^{\mathsf{T}}A - E$ is symmetric. So $\mathrm{O}_n(k)$ is given by $n(n + 1)/2$ equations in $\mathbb{A}^{n^2}$, and by @cor:vdim-many-equations each component has dimension at least $n^2 - n(n + 1)/2 = n(n - 1)/2$. With @eq:tspc-dim-bound we get
   $$ \frac{n(n - 1)}{2} \le \dim_E \mathrm{O}_n(k) \le \dim T_E\mathrm{O}_n(k) \le \frac{n(n - 1)}{2} . $$
   So all are equal, and $E$ is a smooth point.
2. Here $\mathrm{O}_1(k) = \{ a : a^2 = 1 \} = \{ 1 \}$, since $a^2 - 1 = (a - 1)^2$. Its tangent space is $0$. But every $1 \times 1$ matrix satisfies $A^{\mathsf{T}} = -A$. The equation $a^2 - 1$ does not generate the ideal $(a - 1)$.
:::

::: solution exr:tspc-linear-space
We choose the coordinates such that the linear subspace $\Lambda$ is given by $x_{m + 1} = \dots = x_n = 0$. As $F \ne 0$, we have $m < n$. Every monomial of $F$ contains one of the variables $x_{m + 1}, \dots, x_n$, since $F$ vanishes on $\Lambda$. So $F = \sum_{i > m} x_iG_i$ with polynomials $G_i$ that are $0$ or forms of degree $d - 1 \ge 1$. At the points of $\Lambda$ we have $F = 0$, and
$$ \frac{\partial F}{\partial x_j} = 0 \ \text{ for } j \le m , \qquad \frac{\partial F}{\partial x_i} = G_i \ \text{ for } i > m . $$
On $\Lambda \cong \mathbb{P}^m$ the $n - m$ polynomials $G_i$ have a common zero by @cor:vdim-many-equations, since $n - m \le m$. At this point $F$ and all its derivatives vanish.

Let $X \subseteq \mathbb{P}^3$ be a smooth surface with all components of dimension $2$. Then $I(X) = (F)$ for one form $F$ (@exr:vdim-codimension-one). This $F$ has no multiple factor, so it is a smooth form (@prop:tspc-smooth-form). Here $n = 3$. A plane has $m = 2 \ge 3/2$. So if $X$ contains a plane, then $\deg F = 1$, and $X$ is this plane.
:::

::: solution exr:tspc-euler
1. At a common zero $a$ of the derivatives, @eq:tspc-euler gives $d \cdot F(a) = 0$. Since $d \ne 0$ in $k$, $F(a) = 0$. So $F$ is singular at $[a]$. The converse is the definition.
2. As $d = 0$ in $k$, the derivatives are $z^{d - 1}$, $-y^{d - 2}z$ and $y^{d - 1} - z^{d - 2}x$. The first gives $z = 0$. As $d \ge 3$, the third gives $y = 0$. So $[1 : 0 : 0]$ is the only common zero, and the form has the value $1$ there. So it is a smooth form.
3. Let $q = [a]$ and $e = d/p$. The derivatives of $G^p$ are $pG^{p - 1} \, \partial G/\partial x_j = 0$. So $F + G^p$ and $F$ have the same derivatives, and we need only $G(a)^p = -F(a)$. If $F(a) = 0$, take $G = \ell^e$ with a linear form $\ell \ne 0$ that vanishes at $a$. Otherwise take a linear form $\ell$ with $\ell(a) = 1$ and $c \in k$ with $c^p = -F(a)$, and put $G = c\ell^e$.
:::

::: solution exr:tspc-one-equation
Let $A = \mathcal{O}_{\mathbb{A}^n,p}$, with the maximal ideal $\mathfrak{m}$, and let $I = I(X)A$. Then $\mathcal{O}_{X,p} = A/I$, and $A$ is a regular local ring of dimension $n$ (A7, @prop:rlr-polynomial-local). For a polynomial $f$ with $f(p) = 0$ we have $f \in \mathfrak{m}^2$ exactly when $d_pf = 0$, by @thm:tspc-cotangent for $\mathbb{A}^n$.

*From 2 to 1.* We have $\mathcal{O}_{X,p} = A/(f)$ with $f \notin \mathfrak{m}^2$. By A7, @cor:rlr-hypersurface, it is regular. Its dimension is $n - 1$, since $A$ is a domain and $f \ne 0$. So $p$ is smooth and $\dim_p X = n - 1$.

*From 1 to 2.* The ring $A/I$ is regular of dimension $n - 1$. By A7, @prop:rlr-quotient, part 2, $I$ is generated by a part $u_1, \dots, u_i$ of a regular system of parameters. By part 1 the dimension of $A/I$ is $n - i$. So $i = 1$ and $I = (u_1)$ with $u_1 \notin \mathfrak{m}^2$. An element of $I$ has the form $f/h$ with $f \in I(X)$ and $h(p) \ne 0$. Let $u_1 = f/h$. Since $h$ is a unit of $A$, $f$ generates $I$ too, and $f \notin \mathfrak{m}^2$. So $d_pf \ne 0$.
:::

::: solution exr:tspc-determinantal
*Rank at most $r - 1$.* Let $A \in M_{r - 1}$. The matrix $A + tE_{ij}$ has rank at most $r$ for every $t$, since $tE_{ij}$ has rank at most $1$. So each $f \in I(M_r)$ satisfies $f(A + tE_{ij}) = 0$ for all $t$, and $d_Af(E_{ij}) = 0$. Hence $T_AM_r$ contains all $E_{ij}$, and it is the full space of dimension $mn$. But $mn - \dim M_r = (m - r)(n - r) > 0$ by @prop:vdim-determinantal. So $A$ is singular.

*Rank $r$.* The set $M_r \setminus M_{r - 1}$ is open in $M_r$ and not empty. By @thm:tspc-smooth-dense it contains a smooth point $A_0$ of $M_r$. For every other matrix $A$ of rank $r$ there are invertible matrices $g$ and $h$ with $A = gA_0h$. The map $B \mapsto gBh$ is an isomorphism $M_r \to M_r$ that takes $A_0$ to $A$. So $A$ is a smooth point.
:::

::: solution exr:tspc-finite-iso
The statement is local on $Y$. So let $Y$ be affine, $A = k[Y]$ and $B = k[X]$, a finite algebra over $A$. As $\varphi$ is surjective, $\varphi^* : A \to B$ is injective, and we regard $A$ as a subring of $B$. We show $A = B$. Let $q \in Y$ with maximal ideal $\mathfrak{n} \subseteq A$, and let $p$ be the point over $q$.

*The localization of $B$.* Let $B_{\mathfrak{n}}$ be the ring $B$ with the denominators in $A \setminus \mathfrak{n}$. It is a finite algebra over the local ring $A_{\mathfrak{n}} = \mathcal{O}_{Y,q}$. So each of its maximal ideals meets $A_{\mathfrak{n}}$ in the maximal ideal (A7, @prop:intx-field). These ideals belong to the points of $X$ over $q$, and there is only $p$. So $B_{\mathfrak{n}}$ is local, and it is $\mathcal{O}_{X,p}$.

*Nakayama twice.* Since $d_p\varphi$ is injective, the dual map $\mathfrak{m}_q/\mathfrak{m}_q^2 \to \mathfrak{m}_p/\mathfrak{m}_p^2$ is surjective. So $\mathfrak{m}_p = \mathfrak{m}_q\mathcal{O}_{X,p} + \mathfrak{m}_p^2$. By Nakayama's lemma (A6, @thm:jrad-nakayama) for the $\mathcal{O}_{X,p}$-module $\mathfrak{m}_p$ we get $\mathfrak{m}_p = \mathfrak{m}_q\mathcal{O}_{X,p}$. Since $\mathcal{O}_{X,p} = k + \mathfrak{m}_p$, this gives $\mathcal{O}_{X,p} = \mathcal{O}_{Y,q} + \mathfrak{m}_q\mathcal{O}_{X,p}$. Now $\mathcal{O}_{X,p}$ is a finitely generated module over $\mathcal{O}_{Y,q}$. A second use of Nakayama's lemma gives $\mathcal{O}_{X,p} = \mathcal{O}_{Y,q}$.

So the inclusion $A \to B$ becomes surjective after localization at each maximal ideal of $A$. By A7, @prop:lclz-exact-local, it is surjective. Hence $A = B$, and $\varphi$ is an isomorphism over $Y$.

The map onto the cusp is bijective and finite, but its differential at $t = 0$ is $0$.
:::

::: solution exr:tspc-group
Let $g, h \in G$ and $c = hg^{-1}$. The map $x \mapsto cx$ is a morphism, since it is $x \mapsto (c, x)$ followed by the multiplication. Its inverse is $x \mapsto c^{-1}x$. So it is an isomorphism $G \to G$, and it takes $g$ to $h$. By @thm:tspc-smooth-dense $G$ has a smooth point. So all points are smooth.

By @prop:tspc-one-component each point lies on only one component, so the components are disjoint. The isomorphism takes the component through $g$ to the component through $h$. So these two have the same dimension.
:::

::: solution exr:tspc-pencil
By @cor:vdim-many-equations $X$ is not empty, and each component has dimension at least $n - 2$. Let $p = [v] \in X$. The two rows of derivatives at $v$ are $(2v_i)$ and $(2a_iv_i)$. Suppose that they are linearly dependent. Then there are $\lambda$ and $\mu$, not both $0$, with $(\lambda + \mu a_i)v_i = 0$ for all $i$. If $\mu = 0$, then $v = 0$, which is false. If $\mu \ne 0$, then $\lambda + \mu a_i = 0$ for at most one $i$, since the $a_i$ are different. So exactly one $v_i$ is not $0$. This contradicts $\sum v_i^2 = 0$. Hence the rows are independent, and $\dim \mathbb{T}_pX \le n - 2$. By @eq:tspc-dim-bound and the lower bound, $\dim_p X = n - 2 = \dim \mathbb{T}_pX$. So $X$ is smooth of pure dimension $n - 2$.

Now let $n = 3$, $a_0 = a_1$ and $b_i = a_i - a_0 \ne 0$ for $i = 2, 3$. On $X$ we have $b_2x_2^2 + b_3x_3^2 = 0$. This is the union of two planes $x_2 = \pm cx_3$ with $c^2 = -b_3/b_2 \ne 0$. In each plane, with coordinates $x_0, x_1, x_3$, the first equation is $x_0^2 + x_1^2 + (c^2 + 1)x_3^2 = 0$. Here $c^2 + 1 \ne 0$, since $a_2 \ne a_3$. So $X$ is the union of two smooth conics in different planes. Both contain the points $[1 : \pm\mathrm{i} : 0 : 0]$, where $\mathrm{i}^2 = -1$. By @prop:tspc-one-component these points are singular on $X$.
:::

::: solution exr:tspc-biduality
Let $r = \dim X$, let $X_0$ be the set of the smooth points of $X$, and
$$ C = \{ (p, H) : p \in X_0 , \ \mathbb{T}_pX \subseteq H \} , \qquad C_X = \overline{C} . $$

1. As in the proof of @thm:tspc-bertini, $C$ is closed in $X_0 \times \check{\mathbb{P}}^n$, since $J(a)$ has rank $n - r$ on $X_0$. By @thm:mrat-complete the projection $C \to X_0$ maps closed sets to closed sets. Its fibres are linear spaces of dimension $n - r - 1 \ge 0$. By @thm:vdim-irreducible $C$ is irreducible, and $\dim C = r + (n - r - 1) = n - 1$. The same holds for its closure. The image of $C_X$ in $\check{\mathbb{P}}^n$ is closed, and the image of $C$ is dense in it. So it is $X^*$.
2. By @lem:tspc-generic-surjective for the dominant morphism $C \to X^*$ there is a nonempty open set $C' \subseteq C$ with three properties at each point $c = (p, H) \in C'$. The point $c$ is smooth on $C$, $H$ is smooth on $X^*$, and $T_cC \to T_HX^*$ is surjective.

   Let $p = [a]$, and let $h$ be the coefficient vector of $H$. Choose $i$ and $j$ with $a_i \ne 0$ and $h_j \ne 0$. We may assume $a_i = 1$ and $h_j = 1$, and we work in the charts $x_i = 1$ and $y_j = 1$. There $C$ consists of pairs $(x, y)$ of vectors in $k^{n + 1}$, and the function $\sum_l x_ly_l$ vanishes on $C$. So a tangent vector $(v, w)$ of $C$ at $c$ satisfies
   $$ \sum_l h_lv_l + \sum_l a_lw_l = 0 . $$
   Here $v$ is a tangent vector of $X$ at $p$ in the chart. By @lem:tspc-chart the point $[a + v]$ lies in $\mathbb{T}_pX \subseteq H$. As $p \in H$ too, $\sum_l h_lv_l = 0$. So $\sum_l a_lw_l = 0$. By surjectivity this holds for every $w \in T_HX^*$. Since also $\sum_l a_lh_l = 0$, @lem:tspc-chart shows that $\mathbb{T}_HX^*$ lies in the hyperplane $\sum_l a_ly_l = 0$ of $\check{\mathbb{P}}^n$. This is the set of all $H'$ with $p \in H'$.
3. The variety $X^*$ is irreducible as the image of $C_X$, and its dimension is at most $n - 1$. So part 1 holds for $X^*$, and $C_{X^*}$ is irreducible of dimension $n - 1$. By part 2, $(H, p) \in C_{X^*}$ for all $(p, H) \in C'$. The set $C'$ is dense in $C_X$. So after the exchange of the factors $C_X \subseteq C_{X^*}$. Both are irreducible and closed of the same dimension, so they are equal (@exr:vdim-proper-subset). The image of $C_X$ in $\mathbb{P}^n$ is closed and contains $X_0$, so it is $X$. The image of $C_{X^*}$ in $\mathbb{P}^n$ is $X^{**}$ by part 1. Hence $X^{**} = X$.
:::

::: solution exr:tspc-kleiman
Let $r = \dim X$, $s = \dim Y$ and $m = \dim G = (n + 1)^2$. Consider $\mu : G \times X \to \mathbb{P}^n$, $\mu(g, x) = gx$, and $W = \mu^{-1}(Y)$.

*The differential of $\mu$.* Fix $x = [a]$. The map $\omega : G \to \mathbb{P}^n$, $g \mapsto gx$, is $g \mapsto ga \in k^{n + 1} \setminus \{ 0 \}$ followed by $b \mapsto [b]$. The differential of the first is $A \mapsto Aa$, and it is surjective onto $k^{n + 1}$. The second has a right inverse near each point: on $U_i$ take the vector whose $i$-th coordinate has a fixed value $c \ne 0$. By the chain rule its differential is surjective. So $d_g\omega$ is surjective. By @prop:tspc-product and linearity,
$$ d_{(g,x)}\mu(\alpha, v) = d_g\omega(\alpha) + d_xg(v) \qquad (\alpha \in T_gG , \ v \in T_xX) , $$
where $g$ also denotes the map $x \mapsto gx$ of $\mathbb{P}^n$.

*$W$ is smooth.* Let $(g, x) \in W$ and $y = gx$. As $\dim T_yY = s$, there are near $y$ regular functions $f_1, \dots, f_{n - s}$ that vanish on $Y$ and have independent linear parts at $y$. Their zero set contains $Y$, and its tangent space at $y$ has dimension at most $s$. By @eq:tspc-dim-bound it is smooth of dimension $s$ at $y$, and by @prop:tspc-one-component it is equal to $Y$ near $y$. So near $(g, x)$ the set $W$ is the zero set of the $n - s$ functions $\mu^*f_j$ on $G \times X$. By @cor:vdim-many-equations its components have dimension at least $m + r - n + s$. The linear parts $d_yf_j \circ d\mu$ are independent, since $d\mu$ is surjective. Their common kernel is $K = d\mu^{-1}(T_yY)$, of dimension $m + r - n + s$. It contains $T_{(g,x)}W$. So $W$ is smooth at $(g, x)$, and $T_{(g,x)}W = K$.

*General $g$.* If $W = \emptyset$, take $V = G$. Otherwise let $W_1, \dots, W_l$ be the components of $W$. By @prop:tspc-one-component they are disjoint, so each is open in $W$ and smooth. If $W_i \to G$ is not dominant, let $V_i$ be the complement of the closure of its image. If it is dominant, let $V_i$ be the open set of @thm:tspc-generic-smooth. Put $V = V_1 \cap \dots \cap V_l$.

Let $g \in V$, and let $y = gx$ be a common point of $gX$ and $Y$. Then $(g, x)$ lies on a component $W_i$ that dominates $G$, and $T_{(g,x)}W \to T_gG$ is surjective. So for each $\alpha \in T_gG$ there is a vector $v \in T_xX$ with $(\alpha, v) \in K$, that is, $d_g\omega(\alpha) + d_xg(v) \in T_yY$. Since $d_xg(v) \in T_y(gX)$, we get $d_g\omega(\alpha) \in T_y(gX) + T_yY$. The left side runs through all of $T_y\mathbb{P}^n$. So $T_y(gX) + T_yY = T_y\mathbb{P}^n$. The variety $gX$ is smooth, since it is isomorphic to $X$. So $gX$ and $Y$ meet transversally at $y$.
:::

::: solution exr:tspc-cubic-count
1. *$F$ has a multiple factor.* Then $F = L^2M$ with linear forms $L$ and $M$ over the algebraic closure. The Frobenius map $a \mapsto a^q$ on the coefficients keeps $F$. By unique factorization it keeps $L$ up to a constant factor. If one coefficient of $L$ is $1$, then it keeps $L$, so $L$ has coefficients in $\mathbb{F}_q$. The line $V(L)$ has points over $\mathbb{F}_q$, and $F$ is singular there.

   *$F$ has no multiple factor.* If $F$ is irreducible, it has at most one singular point. The line through two of them would meet the curve of degree $3$ in two double zeros, so it would be a component. If $F$ is a product of a linear form and an irreducible quadratic form, the singular points are common points of a line and a smooth conic, and there are at most two. If $F$ is a product of three linear forms, the singular points are the common points of two of the lines, and there are at most three. So the number of singular points is $1$, $2$ or $3$. The Frobenius map $[x : y : z] \mapsto [x^q : y^q : z^q]$ permutes them. So for some $e \le 3$ its $e$-th power fixes one of them. This point has coordinates in $\mathbb{F}_{q^e}$.
2. By part 1 it is enough to test the points over three fields. The program (`Cubics` in the file of this chapter) does this for every form.

| $q$ | forms | smooth | singular | share of the singular ones |
| --- | --- | --- | --- | --- |
| $2$ | $1023$ | $336$ | $687$ | $0.672$ |
| $3$ | $29524$ | $16848$ | $12676$ | $0.429$ |

By @prop:tspc-general-hypersurface the singular forms are an irreducible hypersurface in $\mathbb{P}^9$, so for large $q$ the share is close to $1/q$ (@sec:vdim-computing). For $q = 2$ and $q = 3$ it is still larger than $1/q$ by $0.17$ and $0.10$. The numbers of the smooth forms are $2 \cdot 168$ and $3 \cdot 5616$. Here $168$ and $5616$ are the orders of the groups $\mathrm{PGL}_3(\mathbb{F}_q)$ for $q = 2$ and $q = 3$.
:::

::: solution exr:tspc-fermat-lean
By `key` the derivative by $x_i$ has the value $3v_i^2$ at $v$. Since $3 \ne 0$, it is $0$ exactly when $v_i = 0$.

```lean
import Mathlib.Algebra.MvPolynomial.PDeriv

open MvPolynomial in
example {K : Type*} [Field K] (h3 : (3 : K) ≠ 0) (v : Fin 3 → K) :
    (∀ i, eval v (pderiv i (∑ j, X j ^ 3 : MvPolynomial (Fin 3) K)) = 0) ↔ v = 0 := by
  have key : ∀ i, eval v (pderiv i (∑ j, X j ^ 3 : MvPolynomial (Fin 3) K)) = 3 * v i ^ 2 := by
    intro i
    simp [Derivation.leibniz_pow, pderiv_X, Pi.single_apply]
  simp only [key]
  simp [h3, funext_iff]
```
:::
