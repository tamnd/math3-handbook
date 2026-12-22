---
title: Solutions
---

## Check yourself

::: answer chk:mrat-opening
1. The point is $(\tfrac{7}{25}, \tfrac{24}{25})$, and the triple is $(7, 24, 25)$.
2. $\varphi(1, 0) = [2 : 0] = [1 : 0]$ by the first expression, and the second one is $[0 : 0]$. $\varphi(0, 1) = [1 : 1]$ by both.
3. For $t = \pm i$. Then $1 + t^2 = 0$, and the second factor is the constant $-(1 - t^2) = -2$.
:::

::: answer chk:mrat-regular
1. By @eq:mrat-two-formulas, $f = y/(x + 1)$ where both are defined. The denominator is $2 \ne 0$ at $(1, 0)$, and $f(1, 0) = 0$.
2. The set is $D(t(t - 1))$. By @thm:mrat-affine-regular the functions are $g(t)/(t(t - 1))^m$ with $g \in k[t]$ and $m \ge 0$.
3. The set $D(x)$ is an open neighbourhood of $p$ in $X$. On it $xy = 0$ gives $y = 0$.
:::

::: answer chk:mrat-morphisms
1. No, both forms are $0$ at $[0 : 1]$. For $x \ne 0$ the map is $[x^2 : xy] = [x : y]$, the restriction of the identity of $\mathbb{P}^1$.
2. The forms $y$ and $x$ have the same degree, and their only common zero is $[0 : 0 : 1]$. Use part 1 of @prop:mrat-forms.
3. The map $t \mapsto (t, 1/t)$. Its inverse is the projection $(x, y) \mapsto x$, a morphism.
:::

::: answer chk:mrat-products
1. In $\mathbb{P}^5$. The $3 \times 2$ matrix has three $2 \times 2$ minors, so there are three equations.
2. The point is $\sigma([1 : 1], [1 : 1])$. The lines are $z = x$, $w = y$ and $y = x$, $w = z$.
3. Yes, since the polynomial $x_0y_0^2 - x_1y_1^2$ is bihomogeneous of degree $(1, 2)$. For $y_1 = 0$ we get $y_0 \ne 0$ and $x_0 = 0$, so the only point is $([0 : 1], [1 : 0])$.
:::

::: answer chk:mrat-complete
1. All of $\mathbb{A}^1$, since $([y : 1], y)$ is in the set for each $y$.
2. For $ae - bc = 0$. The matrix $A_1$ has the rows $(a, b)$ and $(c, e)$, and its determinant is $ae - bc$. The degree $d = 1$ is enough here.
3. The function with the value $0$ at $[1 : 0]$ and $1$ at $[0 : 1]$. Each of the two points is open in the set, and the function is constant near each point. The variety is not connected.
:::

::: answer chk:mrat-veronese
1. $N = \binom{5}{2} - 1 = 9$, and the curves of degree $3$ become hyperplane sections.
2. The hyperplane where the coordinate of $x^2$ is $0$, because $x^2 = 0$ and $x = 0$ have the same points.
3. Three, since $s^3 = t^3$ has three solutions $[s : t]$.
:::

::: answer chk:mrat-rational
1. The domain of $x/y$ is $D(y)$. At $(a, 0)$ with $a \ne 0$ the function $y/x$ is regular with the value $0$, so $x/y$ is not regular. The origin is in the closure of these points. The domain of $[x : y]$ is $\mathbb{A}^2 \setminus \{ (0, 0) \}$. On each line through the origin the map is constant, and different lines give different values, so no value at the origin is possible.
2. The map $t \mapsto t + 1/t$.
3. The image is the line $y = 0$, which lies outside the domain $D(y)$ of $x/y$. The map is not dominant.
:::

::: answer chk:mrat-rational-varieties
1. $[x : y : z : w] \mapsto [y : z : w]$ with the inverse $[u : v : w] \mapsto [u^2 : uv : v^2 : vw]$. They are inverse to each other where $z \ne 0$ and $v \ne 0$.
2. $\kappa([1 : 2 : 3]) = [6 : 3 : 2]$ and $\kappa([0 : 1 : 1]) = [1 : 0 : 0]$.
3. The equation @eq:mrat-descent becomes $r^2q^3 = s^2p^2(p + q)$. It gives that $q$ and $p + q$ are squares, but nothing about $p$ and $p - q$. The lemma needs four squares.
:::

## Exercises

::: solution exr:mrat-conic
The three forms $s^2, st, t^2$ have no common zero, so the map $\psi$ is a morphism, and $s^2 \cdot t^2 = (st)^2$. The inverse is
$$ \varphi([x : y : z]) = [x : y] = [y : z] . $$
On the conic $xz = y^2$, so the two expressions agree where both make sense. If $x = y = 0$ and $y = z = 0$, there is no point left. So $\varphi$ is a morphism. We have $\varphi(\psi([s : t])) = [s^2 : st] = [st : t^2] = [s : t]$. If $x \ne 0$, then $\psi([x : y]) = [x^2 : xy : y^2] = [x^2 : xy : xz] = [x : y : z]$, and in the same way for $z \ne 0$. If $x = z = 0$, then $y = 0$, so these cases are all.

The first expression fails at $[0 : 0 : 1]$ and the second one at $[1 : 0 : 0]$. So neither defines the inverse on the whole conic.
:::

::: solution exr:mrat-cusp-domain
Where $x \ne 0$ the function is regular. The only other point of $Y$ is $(0, 0)$. By @ex:avar-cusp the ring $k[Y]$ is the ring $k[t^2, t^3]$ of the polynomials in $t$ without a term of degree $1$, with $x = t^2$, $y = t^3$ and $y/x = t$. Suppose that $y/x$ is regular at $(0, 0)$. Then $t = g/h$ with $g, h \in k[t^2, t^3]$ and $h(0) \ne 0$ (@prop:mrat-local-ring). In $g = th$ the coefficient of $t$ is $h(0) \ne 0$, a contradiction. So the domain is $Y \setminus \{ (0, 0) \}$.

The function $(y/x)^2 = x^3/x^2 = x$ is defined on all of $Y$.
:::

::: solution exr:mrat-segre-image
With $a = [a_0 : a_1]$ and $b = [b_0 : b_1]$ the coordinates are $x = a_0b_0$, $y = a_0b_1$, $z = a_1b_0$ and $w = a_1b_1$. For $a = [1 : 2]$ we get $z = 2x$ and $w = 2y$, a line. For $b = [1 : 2]$ we get $y = 2x$ and $w = 2z$, a line. For $a = b$ we get $y = z$, and the points $[a_0^2 : a_0a_1 : a_0a_1 : a_1^2]$. This is the conic $xw = y^2$ in the plane $y = z$, by @exr:mrat-conic. It is not a line, since it contains $[1 : 0 : 0 : 0]$, $[0 : 0 : 0 : 1]$ and $[1 : 1 : 1 : 1]$.
:::

::: solution exr:mrat-node-inverse
The inverse is the rational function $f = y/x$. For $t \ne \pm 1$ we have $f(\varphi(t)) = (t^3 - t)/(t^2 - 1) = t$. For a point of $C$ with $x \ne 0$ and $t = y/x$ the equation gives $t^2 = x + 1$. So $\varphi(t) = (x, tx) = (x, y)$.

Suppose that $f$ is regular on a neighbourhood $U$ of $(0, 0)$. Then $f \circ \varphi$ is regular on the open set $\varphi^{-1}(U)$, which contains $1$ and $-1$. It is equal to $t$ except perhaps at $\pm 1$, so it is equal to $t$ everywhere (@lem:mrat-continuous). Hence $f(0, 0) = f(\varphi(1)) = 1$ and $f(0, 0) = f(\varphi(-1)) = -1$. This is impossible, because $1 \ne -1$ in $k$.
:::

::: solution exr:mrat-line-minus-point
The set is $D(t)$, so it is affine by @prop:mrat-affine-basis, with the ring $k[t, t^{-1}]$. The unit $t$ of this ring is not constant. The units of $k[t]$ are the nonzero constants. So the rings are not isomorphic as $k$-algebras, and the varieties are not isomorphic.

The isomorphisms correspond to the automorphisms $\alpha$ of the $k$-algebra $k[t, t^{-1}]$. Such an $\alpha$ sends $t$ to a unit. Let $fg = 1$, and write $f = t^if_0$ and $g = t^jg_0$ with polynomials $f_0, g_0$ that are not $0$ at $0$. Then $f_0g_0 = t^{-i - j}$. The left side is a polynomial that is not $0$ at $0$, so it is $1$, and $f_0$ is constant. So $\alpha(t) = ct^i$ with $c \ne 0$. The image of $\alpha$ is $k[t^i, t^{-i}]$. It contains $t$ only for $i = \pm 1$. Hence the isomorphisms are $t \mapsto ct$ and $t \mapsto c/t$ with $c \ne 0$.
:::

::: solution exr:mrat-line-to-affine
1. Let $f$ be regular on $\mathbb{P}^1$, and $t = x_1/x_0$. On $x_0 \ne 0$ it is a polynomial $g(t)$, and on $x_1 \ne 0$ a polynomial $h(1/t)$, by @thm:mrat-affine-regular. For all $t \ne 0$ we have $g(t) = h(1/t)$. Multiply by $t^m$ with $m = \deg h$. Then $t^mg(t) = t^mh(1/t)$, where the right side is a polynomial of degree at most $m$. So $\deg g = 0$ or $g = 0$, and $f$ is constant on a dense set and therefore on $\mathbb{P}^1$.
2. We may assume that the target is a closed subset of $\mathbb{A}^m$. The coordinates of the morphism are regular functions on $\mathbb{P}^1$ by @prop:mrat-to-affine, so they are constant.
3. Let $p \ne q$ be points of $\mathbb{P}^n$. The line through them is the image of a morphism $\mathbb{P}^1 \to \mathbb{P}^n$, $[s : t] \mapsto [sa + tb]$ with $p = [a]$ and $q = [b]$. By part 2 the given morphism is constant on this line, so it has the same value at $p$ and $q$.
:::

::: solution exr:mrat-graph
1. Let $Y \subseteq \mathbb{P}^m$. The points $([a], [b])$ of $\mathbb{P}^m \times \mathbb{P}^m$ with $a_ib_j = a_jb_i$ for all $i, j$ are the points for which $a$ and $b$ are linearly dependent, that is $[a] = [b]$. These equations are bihomogeneous. So the diagonal of $\mathbb{P}^m$ is closed, and $\Delta_Y$ is its intersection with $Y \times Y$.
2. The map $X \times Y \to Y \times Y$, $(p, q) \mapsto (\varphi(p), q)$, is a morphism by part 3 of @prop:mrat-product, since its components are morphisms. So it is continuous, and $\Gamma_\varphi$ is the preimage of $\Delta_Y$. The map $X \to \Gamma_\varphi$, $p \mapsto (p, \varphi(p))$, is a morphism by the same proposition, and the projection to $X$ is its inverse.
3. The map $X \to Y \times Y$, $p \mapsto (\varphi(p), \psi(p))$, is a morphism, and the preimage of $\Delta_Y$ is the set where $\varphi = \psi$. So this set is closed. If it contains a dense set, it is $X$.
:::

::: solution exr:mrat-cremona-line
*All of $a, b, c$ are nonzero.* Then $L$ contains no corner and lies in the domain. For $xyz \ne 0$ the point $\kappa([x : y : z]) = [u : v : w]$ satisfies $x : y : z = vw : uw : uv$. So $\kappa$ gives a bijection from the points of $L$ with $xyz \ne 0$ to the points with $uvw \ne 0$ of the conic $\Gamma$ with the equation $avw + buw + cuv = 0$. The other points of $L$ are $[0 : c : -b]$, $[c : 0 : -a]$ and $[b : -a : 0]$. They go to the three corners. The conic $\Gamma$ meets the sides of the triangle only in the corners: for $u = 0$ we get $vw = 0$. So $\kappa(L) = \Gamma$, which is closed. It is not a line, because the three corners do not lie on one line.

*One of them is zero*, say $a = 0$. Then $L$ passes through the corner $[1 : 0 : 0]$, and its points are $[u : cr : -br]$. For $r \ne 0$ the image is $[-bcr^2 : -bur : cur] = [-bcr : -bu : cu]$. These are the points of the line $cy + bz = 0$ except $[0 : -b : c]$. The closure is this line, which passes through the same corner.

*Two of them are zero*, say $b = c = 0$. Then $L$ is the side $x = 0$, and its points in the domain have $yz \ne 0$. They all go to $[1 : 0 : 0]$. The image is one point, and it is closed.

So the closure of the image is a line exactly for the lines through exactly one corner.
:::

::: solution exr:mrat-complement
1. Name the coordinates of $\mathbb{P}^5$ by their monomials. The hyperplane $H_F$ is $z_{xy} - z_{zz} = 0$. Outside it we divide by $z_{xy} - z_{zz}$ and take the coordinates $a, b, c, u, v$ of $\mathbb{A}^5$ that are on $X$ the functions
$$ a = \frac{x^2}{F} , \quad b = \frac{y^2}{F} , \quad c = \frac{z^2}{F} , \quad u = \frac{xz}{F} , \quad v = \frac{yz}{F} . $$
The sixth quotient is $xy/F = c + 1$, since $xy = F + z^2$. The equations @eq:mrat-veronese-equations say that the symmetric matrix with the rows $(a, c + 1, u)$, $(c + 1, b, v)$ and $(u, v, c)$ has all $2 \times 2$ minors $0$:
$$ ab = (c + 1)^2 , \quad ac = u^2 , \quad bc = v^2 , \quad av = (c + 1)u , \quad bu = (c + 1)v , \quad uv = c(c + 1) . $$
These six equations define the closed subset of $\mathbb{A}^5$, and by @prop:mrat-veronese it is isomorphic to $X$. For example $[1 : 1 : 0]$ goes to $(1, 1, 0, 0, 0)$.
2. A quotient $G/F^m$ of this form is regular on $X$, since $F$ has no zero there. Conversely, let $\ell = \sum c_\alpha z_\alpha$ be the linear form of $H_F$. The coordinate functions of $\mathbb{P}^N \setminus H_F \cong \mathbb{A}^N$ are linear combinations of the functions $z_\alpha/\ell$. By @thm:mrat-affine-regular every regular function on $\nu_d(X)$ is a polynomial in them. The pullback of $z_\alpha/\ell$ is $x^\alpha/F$. So every regular function on $X$ is a polynomial in the functions $x^\alpha/F$ with $|\alpha| = d$. With a common denominator $F^m$ it is $G/F^m$, where $G$ is a form of degree $md$.
3. The function $x_0/x_1 = x_0^2/F$ is regular on $X$, and so is its inverse $x_1/x_0 = x_1^2/F$. It is not constant, since it has the value $1/\lambda$ at $[1 : \lambda : 0 : \dots : 0]$ for $\lambda \ne 0$. So $\mathcal{O}_X(X)$ has a unit that is not constant. All units of $k[x_1, \dots, x_n]$ are constant. So the rings of regular functions are not isomorphic as $k$-algebras, and $X$ is not isomorphic to $\mathbb{A}^n$.
:::

::: solution exr:mrat-quadric-plane
1. Suppose that $V(F, G) = \emptyset$. By @thm:pvar-nullstellensatz the ideal $(F, G)$ contains $S_d$ for all large $d$, where $S = k[x, y, z]$. Let $D(e) = \dim S_e = \binom{e + 2}{2}$ for $e \ge 0$, and take $d \ge m + n$. The part of degree $d$ of the ideal is the image of
$$ S_{d - m} \times S_{d - n} \to S_d , \qquad (A, B) \mapsto AF + BG . $$
The kernel contains the pairs $(GC, -FC)$ with $C \in S_{d - m - n}$. They form a space of dimension $D(d - m - n)$, since $S$ is a domain. So the dimension of the image is at most
$$ D(d - m) + D(d - n) - D(d - m - n) = D(d) - mn . $$
To see the last equality, insert $D(e) = \tfrac12(e + 1)(e + 2)$. In $D(d) - D(d - m) - D(d - n) + D(d - m - n)$ the constant and linear terms cancel, and $\tfrac12\bigl( d^2 - (d - m)^2 - (d - n)^2 + (d - m - n)^2 \bigr) = mn$ remains. Since $mn > 0$, the image is not $S_d$, a contradiction.
2. The open set $U_0 \times U_0$ of $\mathbb{P}^1 \times \mathbb{P}^1$ is isomorphic to $\mathbb{A}^2$, by @prop:mrat-product, and so is an open set of $\mathbb{P}^2$. Also $\mathbb{P}^1 \times \mathbb{P}^1$ is irreducible: the four sets $U_i \times U_j$ are irreducible, and each of them meets $U_0 \times U_0$. So $U_0 \times U_0$ is dense, and it is irreducible. Now use @cor:mrat-birational.
3. Let $\varphi : \mathbb{P}^1 \times \mathbb{P}^1 \to \mathbb{P}^2$ be an isomorphism. The sets $A = \{ [1 : 0] \} \times \mathbb{P}^1$ and $B = \{ [0 : 1] \} \times \mathbb{P}^1$ are closed, infinite and disjoint. So $\varphi(A)$ and $\varphi(B)$ are closed, infinite and disjoint, and none of them is $\mathbb{P}^2$. We claim that a closed infinite set $Z \ne \mathbb{P}^2$ contains a curve $V(F)$ with a form $F$ of positive degree. One of the pieces, say $U_0 \cong \mathbb{A}^2$, contains infinitely many points of $Z$. It is not contained in $Z$, because it is dense. By @prop:avar-plane-closed a closed proper subset of $\mathbb{A}^2$ is the union of a finite set and a set $V(f)$, and here $f$ is not constant. So $Z$ contains the closure of $V(f)$ in $\mathbb{P}^2$. By @cor:pvar-hypersurface-closure this is $V(F)$ for the homogenization $F$ of $f$. Hence $\varphi(A)$ and $\varphi(B)$ contain curves $V(F)$ and $V(G)$. By part 1 these have a common point, a contradiction.
:::

::: solution exr:mrat-to-affine
Let $y_1, \dots, y_m$ be the coordinate functions on $Y$, so that $\varphi_i = y_i \circ \varphi$.

1. The $y_i$ are regular on $Y$. So if $\varphi$ is a morphism, then the $\varphi_i$ are regular. Conversely let all $\varphi_i$ be regular. For a polynomial $g$ in $m$ variables the function $g \circ \varphi = g(\varphi_1, \dots, \varphi_m)$ is a sum of products of regular functions, so it is regular. The preimage of $V(g) \cap Y$ is its zero set, which is closed by @lem:mrat-continuous. Every closed subset of $Y$ is an intersection of such sets, so $\varphi$ is continuous. Now let $V \subseteq Y$ be open, $f \in \mathcal{O}_Y(V)$ and $p \in \varphi^{-1}(V)$. On a neighbourhood $V'$ of $\varphi(p)$ we have $f = g/h$ with polynomials $g, h$, and $h$ has no zero in $V'$. On the open set $\varphi^{-1}(V')$ then $f \circ \varphi = (g \circ \varphi)/(h \circ \varphi)$ is a quotient of regular functions, and the denominator has no zero. So $f \circ \varphi$ is regular near $p$.
2. The pullback $\varphi^* : k[Y] \to \mathcal{O}_X(X)$ determines the coordinates $\varphi_i = \varphi^*y_i$, so it determines $\varphi$. Let $\alpha : k[Y] \to \mathcal{O}_X(X)$ be a homomorphism of $k$-algebras. Put $\varphi_i = \alpha(y_i)$, and let $\varphi : X \to \mathbb{A}^m$ be the map with these coordinates. For $G \in I(Y)$ we have $G(\varphi_1, \dots, \varphi_m) = \alpha(G(y_1, \dots, y_m)) = 0$. So $\varphi(X) \subseteq V(I(Y)) = Y$. By part 1, $\varphi$ is a morphism to $Y$. The homomorphisms $\varphi^*$ and $\alpha$ agree on the generators $y_i$ of $k[Y]$, so they are equal.
:::

::: solution exr:mrat-curve-extend
1. By @prop:mrat-forms the map $\varphi$ is given on a nonempty open set $U \subseteq \mathbb{P}^1$ by binary forms $F_0, \dots, F_m$ of one degree. They are not all $0$. Divide them by their greatest common divisor. The map on $U$, or on a smaller nonempty open set, does not change. A common zero $[a : b]$ of the new forms would give the common factor $bs - at$. So they have no common zero, and they define a morphism $\psi : \mathbb{P}^1 \to \mathbb{P}^m$. The preimage $\psi^{-1}(X)$ is closed and contains a nonempty open set, so it is $\mathbb{P}^1$. Thus $\psi$ is a morphism to $X$ that represents $\varphi$.
2. The quadratic Cremona transformation $\mathbb{P}^2 \dashrightarrow \mathbb{P}^2$ is not defined at three points (@prop:mrat-cremona). The rational function $x_1/x_0 : \mathbb{P}^1 \dashrightarrow \mathbb{A}^1$ is not constant. By @cor:mrat-constant it is not regular on $\mathbb{P}^1$.
:::

::: solution exr:mrat-pgl2
Let $\varphi$ be an isomorphism of $\mathbb{P}^1$, and let $\infty = [1 : 0]$. By @prop:pvar-frames there is a projective map $\alpha$ with $\alpha(\varphi(\infty)) = \infty$. Then $\alpha \circ \varphi$ is an isomorphism that sends $\infty$ to $\infty$. So it restricts to an isomorphism of $\mathbb{P}^1 \setminus \{ \infty \} = \mathbb{A}^1$ with the coordinate $s/t$. The restriction is a polynomial $g$, and its inverse is a polynomial $h$, with $h(g(x)) = x$. So $\deg g \cdot \deg h = 1$ and $g(x) = \lambda x + \mu$ with $\lambda \ne 0$. Hence $\alpha \circ \varphi$ agrees with the projective map $\beta : [s : t] \mapsto [\lambda s + \mu t : t]$ on $\mathbb{A}^1$, and it also agrees at $\infty$. So $\varphi = \alpha^{-1} \circ \beta$ is a projective map, given by an invertible matrix.
:::

::: solution exr:mrat-resultant
1. The set $Z = \{ (p, F, G) : F(p) = G(p) = 0 \}$ in $\mathbb{P}^1 \times \mathbb{A}^{m + n + 2}$ is closed by part 4 of @prop:mrat-product: its two equations are homogeneous in $s, t$, with coefficients that are polynomials in the coordinates $a_i, b_j$. The set $R$ is the image of $Z$ in $\mathbb{A}^{m + n + 2}$. It is closed by @thm:mrat-complete.
2. The source has the dimension $n + m$, and so has $S_{m + n - 1}$. Let $(F, G) \in R$ with a common zero $p$. Then all $AF + BG$ are $0$ at $p$. Some monomial of degree $m + n - 1$ is not $0$ at $p$. So the map is not surjective, and its determinant is $0$. Now let $(F, G) \notin R$. Then $F \ne 0$ and $G \ne 0$, since every binary form of positive degree has a zero. Suppose $AF + BG = 0$. The form $F$ is a product of linear forms, and none of them divides $G$, because there is no common zero. So $F$ divides $B$. Since $\deg B = m - 1 < m$, we get $B = 0$, and then $A = 0$. The map is injective, and its determinant is not $0$.
3. Put $f(x) = F(x, 1) = a_0x^m + \dots + a_m$ and $g(x) = G(x, 1) = b_0x^n + \dots + b_n$. The rows of the Sylvester matrix are the coefficients of the products $x^if$ for $i < n$ and $x^jg$ for $j < m$. So if $a_0b_0 \ne 0$, then $\operatorname{Res}(F, G)$ is the Sylvester determinant, and by A5 it is the resultant of $f$ and $g$. The signs depend on the order of the bases. In this case $[1 : 0]$ is not a zero of $F$. If only one of $a_0, b_0$ is $0$, then $[1 : 0]$ is not a common zero. For nonzero $f$ and $g$, $\operatorname{Res}(F, G)$ is then up to sign the resultant of $f$ and $g$ times a power of the other one of $a_0, b_0$. So nothing is missed. If $a_0 = b_0 = 0$, then $[1 : 0]$ is a common zero of $F$ and $G$, but $f$ and $g$ have smaller degrees than $m$ and $n$ and may have no common zero. For example $F = st$ and $G = (s + t)t$ have the common zero $[1 : 0]$, while $f = x$ and $g = x + 1$ have the resultant $1$. The resultant of $f$ and $g$ misses the point at infinity.
:::

::: solution exr:mrat-pgln
1. *Existence.* By @prop:mrat-forms, $\varphi$ is given by forms of one degree on a nonempty open set. Divide them by their greatest common divisor, a form. This changes nothing where the divisor is not $0$.

*A division.* Let $F_0, \dots, F_m$ be such forms without a common factor, and let $G_0, \dots, G_m$ be any forms of one degree that give $\varphi$ on a nonempty open set. We show that there is a form $H$ with $G_i = HF_i$ for all $i$. On a nonempty open set the vectors $F(p)$ and $G(p)$ are proportional, so $F_iG_j = F_jG_i$ there, and then as forms. Suppose $F_j \ne 0$, and let $\pi$ be a prime factor of $F_j$ of multiplicity $e$. There is an $i$ such that $\pi$ does not divide $F_i$. From $F_iG_j = F_jG_i$ we see that $\pi^e$ divides $G_j$. So $F_j$ divides $G_j$, and $G_j = H_jF_j$. If $F_j = 0$, then $F_iG_j = 0$ for all $i$, so $G_j = 0$. If $F_i$ and $F_j$ are both nonzero, then $F_iH_jF_j = F_jH_iF_i$, so $H_i = H_j$. This is $H$.

*Uniqueness.* If the $G_i$ have no common factor either, then $H$ is a constant.

*Domain.* Where the $F_i$ are not all $0$, they define $\varphi$. Conversely let $p \in \operatorname{dom} \varphi$. By @prop:mrat-forms, $\varphi$ is given near $p$ by forms $G_i$ that are not all $0$ at $p$. Since $G_i = HF_i$, the $F_i$ are not all $0$ at $p$.

2. For $n = 0$ there is nothing to prove. Let $n \ge 1$. Let $\varphi$ be an isomorphism of $\mathbb{P}^n$, and let $F = (F_0, \dots, F_n)$ and $G = (G_0, \dots, G_n)$ be the forms of part 1 for $\varphi$ and $\varphi^{-1}$, of degrees $d$ and $e$. Both maps are defined everywhere, so by part 1 the $F_i$ have no common zero, and neither have the $G_i$. The forms $G_i(F_0, \dots, F_n)$ of degree $de$ give the identity, which is also given by $x_0, \dots, x_n$. By the division in part 1
$$ G_i(F_0, \dots, F_n) = H\,x_i , \qquad i = 0, \dots, n , $$
with a form $H$ of degree $de - 1$. If $H$ is not constant, it has a zero $p$ in $\mathbb{P}^n$. Then $F(p)$ is a nonzero vector and a common zero of all $G_i$, which is impossible. So $H$ is a constant, $de = 1$ and $d = 1$. The $F_i$ are linear forms. They have no common zero, so their matrix is invertible. By the uniqueness in part 1, two matrices give the same map exactly when one is a multiple of the other. This is the group $\mathrm{PGL}_{n + 1}(k)$.
:::

::: solution exr:mrat-cubic-threefold
We use two facts. By @exr:mrat-quadric-plane, two forms of positive degree on a plane have a common zero. This holds also if one of them or both are the zero form. And if a form is a sum $G_1H_1 + G_2H_2$, then it and all its partial derivatives vanish at each common zero of $G_1, H_1, G_2, H_2$, by the product rule.

*Step 1.* Suppose $F = GH$ with $\deg G, \deg H > 0$. The restrictions of $G$ and $H$ to a plane in $\mathbb{P}^4$ have a common zero. By the second fact with $G_2 = H_2 = 0$, it is a common zero of $F$ and its derivatives. This contradicts smoothness. So $F$ is irreducible and $X$ is irreducible. Suppose that $X$ contains a plane, given by two linear forms $\ell = m = 0$. Then $F = \ell A + mB$ with forms $A, B$ of degree $2$. They have a common zero on the plane, and there $\ell = m = A = B = 0$. This is again a contradiction.

*Step 2.* Since $F$ vanishes on $L$, each of its monomials contains some $y_j$. Sorting by the powers of $s$ and $t$ gives @eq:mrat-threefold. At $p = [s : t : 0]$ the form $F$ and the derivatives for $s$ and $t$ are $0$. The derivative for $y_j$ is the coefficient of $y_j$ in $\ell_p$, because all other terms contain two factors $y_i$. Since $X$ is smooth, one of these coefficients is not $0$.

*Step 3.* Write $p = (s, t, 0)$ and $q = (u, v, y)$ as vectors. In $F(\lambda p + \mu q)$ sort by powers of $\lambda$ and $\mu$:
$$ F(\lambda p + \mu q) = \lambda^2\mu\,\ell_p(y) + \lambda\mu^2 D + \mu^3 F(q) , $$
$$ D = 2su\,a(y) + (sv + tu)\,b(y) + 2tv\,c(y) + s\,d(y) + t\,e(y) . $$
If $\ell_p(y) = 0$, this is $\mu^2(\lambda D + \mu F(q))$. So $p$, where $\mu = 0$, counts twice, and the third point is $Dq - F(q)p$. It is defined if $D$ and $F(q)$ are not both $0$, that is, if the line does not lie in $X$.

For $p = [1 : t]$ write $\ell_p(y) = \alpha_1(t)y_1 + \alpha_2(t)y_2 + \alpha_3(t)y_3$ with polynomials $\alpha_j \in k[t]$. They are not all $0$, and we may assume $\alpha_3 \ne 0$. For $(t, v, \eta_1, \eta_2) \in \mathbb{A}^4$ put
$$ p = (1, t, 0) , \qquad q = (0, v, y) , \qquad y = (\alpha_3(t)\eta_1, \ \alpha_3(t)\eta_2, \ -\alpha_1(t)\eta_1 - \alpha_2(t)\eta_2) . $$
Then $\ell_p(y) = 0$, and $(t, v, \eta_1, \eta_2) \mapsto [Dq - F(q)p]$ is given by polynomials. It is a rational map $\Phi : \mathbb{A}^4 \dashrightarrow X$, if the polynomials are not all $0$. Step 5 shows that they are not.

*Step 4.* For $y \in k^3 \setminus \{ 0 \}$ let $P_y$ be the plane of the points $[s : t : \mu y]$, with the coordinates $s, t, \mu$. On it $F = \mu Q_y$ with
$$ Q_y = a(y)s^2 + b(y)st + c(y)t^2 + \mu\bigl( d(y)s + e(y)t \bigr) + \mu^2f(y) . $$
Here $\mu = 0$ is $L$, and $Q_y \ne 0$ by step 1. Suppose that $Q_y$ is a product of two linear forms for every $y$. We derive a contradiction.

*Many lines through each point of $L$.* Let $p \in L$. The equation $\ell_p(y) = 0$ defines a subspace $K \subseteq k^3$ of dimension $2$. For $y \in K \setminus \{ 0 \}$ we have $Q_y(p) = \ell_p(y) = 0$. So one of the two linear factors of $Q_y$ vanishes at $p$. It defines a line $M_y \subseteq X \cap P_y$ through $p$. If $M_y = L$, then $\mu$ divides $Q_y$, and $a(y) = b(y) = c(y) = 0$. This can happen only for finitely many $[y] \in \mathbb{P}(K)$. Otherwise the linear forms $a, b, c$ would be $0$ on $K$, so they would be multiples $a_0\ell_p$, $b_0\ell_p$, $c_0\ell_p$. The binary form $a_0s^2 + b_0st + c_0t^2$ has a zero $p'$, and then $\ell_{p'} = 0$ against step 2. Two planes $P_y$ for different $[y]$ meet only in $L$. So infinitely many lines of $X$ pass through $p$.

*The equation at $p$.* Choose coordinates $x_0, \dots, x_4$ of $\mathbb{P}^4$ with $p = [1 : 0 : \dots : 0]$, and write
$$ F = x_0^2\,\ell + x_0\,q + g $$
with forms $\ell, q, g$ of degrees $1, 2, 3$ in $x_1, \dots, x_4$. Then $\ell \ne 0$, as in step 2. The line through $p$ and $[0 : x_1 : \dots : x_4]$ lies in $X$ exactly when $\ell = q = g = 0$ at this point. So on the plane $\ell = 0$ in the $\mathbb{P}^3$ with the coordinates $x_1, \dots, x_4$, the restrictions $\bar q$ and $\bar g$ have infinitely many common zeros. Two polynomials in two variables without a common factor have only finitely many common zeros (@prop:avar-plane-closed). We apply this in the three affine pieces of the plane. It follows that $\bar q = 0$, or $\bar q \ne 0$ and $\bar g$ have a common factor.

- Suppose that they have a common linear factor $\bar m$, where $m$ is a linear form in $x_1, \dots, x_4$. Then $\ell$, $q$ and $g$ vanish where $\ell = m = 0$, and so does $F$. Thus $X$ contains a plane, against step 1.
- Suppose that $\bar q$ is irreducible and divides $\bar g$. Then $g = \ell r + qm$ with forms $r$ of degree $2$ and $m$ of degree $1$, and
$$ F = \ell\,(x_0^2 + r) + q\,(x_0 + m) . $$
The linear forms $\ell$ and $x_0 + m$ are independent, so they define a plane in $\mathbb{P}^4$. On it the forms $x_0^2 + r$ and $q$ have a common zero. By the second fact this contradicts smoothness.
- So $\bar q = 0$, that is, $\ell$ divides $q$. This holds for each point $p$ of $L$.

*Three points of $L$.* We compute $\ell$ and $q$ from @eq:mrat-threefold. For $p = [1 : 0]$ take $x_0 = s$. Then $\ell = a$ and $q = bt + d$. So $a$ divides $b$. In the same way the point $[0 : 1]$ shows that $c$ divides $b$. For the point $[1 : 1]$ substitute $t + s$ for $t$. Then $\ell = a + b + c$, and the terms of $q$ with $t$ are $(b + 2c)t$. So $a + b + c$ divides $b + 2c$. If $a$ and $c$ are proportional, then $a, b, c$ are multiples of one linear form, and we saw above that this is impossible. So $a$ and $c$ are independent, and both divide the linear form $b$. Hence $b = 0$, and $a + c$ divides $2c$. Since $\operatorname{char} k \ne 2$, this contradicts independence.

*Step 5.* *A point that lies on no line of $X$ that meets $L$.* Take $y$ from step 4 such that $Q_y$ is irreducible. Its zero set in $P_y$ is infinite, contains no line, and meets $L$ in at most two points. So it has a point $x \notin L$. Suppose that a line $M \subseteq X$ passes through $x$ and meets $L$. Then $M \subseteq P_y$ and $M \ne L$, so $\mu Q_y = 0$ on $M$ implies $Q_y = 0$ on $M$, a contradiction.

*An open set of such points.* Consider the points $(p, x) \in L \times X$ with $x = [q]$ and $q = (u, v, y)$, such that $\ell_p(y) = 0$ and $D = 0$. These equations are bihomogeneous in $p$ and $q$, so they define a closed set $T$. By the formula of step 3, for $x \notin L$ the pair is in $T$ exactly when the line through $p$ and $x$ lies in $X$. By @thm:mrat-complete the image of $T$ in $X$ is closed, and by the first part of this step it is not $X$. So the complement $X_1$ of the image is open and nonempty. For $x \in L$ we have $y = 0$, so $(p, x) \in T$. Hence $X_1$ contains no point of $L$.

*The end.* Let $p_1, \dots, p_r$ be the point $[0 : 1]$ and the points $[1 : t]$ of $L$ with $\alpha_3(t) = 0$. Let $X_2$ be the set of the $x \in X_1$ with $\ell_{p_i}(y) \ne 0$ for all $i$. The irreducible cubic $X$ is not contained in a hyperplane, so $X_2$ is open and nonempty. Let $x = [u : v : y] \in X_2$. The binary form $a(y)s^2 + b(y)st + c(y)t^2$ has a zero $p$. So $\ell_p(y) = 0$, and $p$ is none of the $p_i$. Hence $p = [1 : t]$ with $\alpha_3(t) \ne 0$. The line through $p$ and $x$ does not lie in $X$, and it contains the point $[0 : v - ut : y]$. Since $\ell_p(y) = 0$ and $\alpha_3(t) \ne 0$, the vector $y$ has the form of step 3 with $\eta_j = y_j/\alpha_3(t)$ for $j = 1, 2$. So $\Phi(t, v - ut, \eta_1, \eta_2)$ is defined, and it is the third point of this line, which is $x$.

The image of $\Phi$ thus contains the nonempty open set $X_2$ of the irreducible variety $X$. So $\Phi$ is dominant. Since $\mathbb{A}^4$ is open in $\mathbb{P}^4$, the variety $X$ is unirational.
:::

::: solution exr:mrat-quadric-f7
The program computes both lists. The function `normal` scales a point over $\mathbb{F}_7$ so that its first nonzero coordinate is $1$, and `Second` is @alg:mrat-param.

```go file=examples/G7/maps/maps.go region=census
q := X(0).Mul(X(3)).Sub(X(1).Mul(X(2)))
p := []int{1, 0, 0, 0}
for _, a := range points(3, m) {
    if q.At(a)%m == 0 {
        if u := normal(a[1:], m); u != nil {
            over[[3]int(u)] = append(over[[3]int(u)], a)
        }
    }
}
for _, u := range points(2, m) {
    back[[3]int(u)] = Second(q, p, append([]int{0}, u...), m)
}
```

For $m = 7$ it finds the following.

| points $[y : z : w]$ of the plane | number | points of the quadric over each | image under $\rho$ |
|---|---|---|---|
| $w \ne 0$ | $49$ | $1$ | the one point of the quadric over it |
| $[1 : 0 : 0]$ and $[0 : 1 : 0]$ | $2$ | $7$ | not defined |
| the others with $w = 0$ | $6$ | $0$ | $p$ |

By hand: for $w \ne 0$ the equation has the one solution $x = yz/w$. For $w = 0$ it is $yz = 0$ with $x$ free. So over $[1 : 0 : 0]$ and over $[0 : 1 : 0]$ there are the $7$ points $[x : 1 : 0 : 0]$ and $[x : 0 : 1 : 0]$, and there are none over the other $6$ points of the line $w = 0$. The point $p$ has no image. The quadric has $49 + 2 \cdot 7 + 1 = 64 = 8^2$ points, as in @ex:mrat-quadric, and the plane has $49 + 2 + 6 = 57$. The bijection fails on the two lines of the quadric through $p$, and on the line $w = 0$ of the plane.
:::

::: solution exr:mrat-segre-lean
Since $b' \ne 0$, there is an index $j$ with $b'_j \ne 0$. Put $r = c\,b_j/b'_j$. Then $a'_i = c\,a_ib_j/b'_j = r\,a_i$ for all $i$. If $r$ were $0$, then $a'$ would be $0$. So $r \ne 0$. By symmetry $b'$ is a nonzero multiple of $b$, and the two pairs give the same points. The proof in Lean follows this. The hypothesis $c \ne 0$ is not needed, since it follows from $a' \ne 0$ and $b' \ne 0$.

```lean
import Mathlib.Algebra.Field.Basic
import Mathlib.Tactic

example {k : Type*} [Field k] {a a' b b' : Fin 2 → k} (ha' : a' ≠ 0) (hb' : b' ≠ 0)
    {c : k} (h : ∀ i j, a' i * b' j = c * (a i * b j)) :
    ∃ r : k, r ≠ 0 ∧ ∀ i, a' i = r * a i := by
  obtain ⟨j, hj⟩ := Function.ne_iff.mp hb'
  have hj' : b' j ≠ 0 := by simpa using hj
  have key : ∀ i, a' i = c * b j / b' j * a i := fun i => by
    field_simp
    linear_combination h i j
  refine ⟨c * b j / b' j, fun hr => ha' ?_, key⟩
  funext i
  simp [key i, hr]
```
:::
