---
title: Solutions
---

## Check yourself

::: answer chk:grsm-opening
1. The eigenvectors are $(1, 0)$ for the eigenvalue $2$ and $(0, 1)$ for $3$. The transversals are $T_{(1, 0)} = \{ [s : 0 : t : 0] \}$ and $T_{(0, 1)} = \{ [0 : s : 0 : t] \}$. They meet $L_4$ where $s/t$ is the eigenvalue, in $[2 : 0 : 1 : 0]$ and $[0 : 3 : 0 : 1]$.
2. A common point of $L_3$ and $L_4$ is a point $[v : v]$ with $v = Av$ and $v \ne 0$. It exists if and only if $1$ is an eigenvalue of $A$. A common point of $L_1$ and $L_4$ is a point $[0 : v]$ with $Av = 0$ and $v \ne 0$. It exists if and only if $\det A = 0$.
3. In characteristic $5$ we have $x^2 - x - 1 = (x - 3)^2$, since $9 = -1$ and $-6 = -1$. So $3$ is the only eigenvalue. The matrix $A$ is not a scalar matrix, so it has one eigenline, and exactly one line meets all four lines.
:::

::: answer chk:grsm-variety
1. There are $\binom{6}{3} = 20$ coordinates, and the dimension is $3 \cdot 3 = 9$.
2. The line through the coordinate points $[e_i]$ and $[e_j]$ has only the coordinate $p_{ij} \ne 0$. There are $6$ such lines, because a point of the Grassmannian determines the line.
3. The relation holds, since $-1 + 1 = 0$. For $a = 0$ and $b = 2$, @alg:grsm-plucker gives the points $[0 : 0 : 1 : 1]$ and $[-1 : -1 : 0 : 0]$. So it is the line through $[0 : 0 : 1 : 1]$ and $[1 : 1 : 0 : 0]$.
:::

::: answer chk:grsm-klein
1. In both vectors each product in $Q$ has a factor $0$, so $Q = 0$ and both lines exist. All products in $B$ are $0$, too, so the lines meet. The first line goes through $[0 : 1 : 0 : 0]$ and $[-1 : 0 : 0 : 1]$, the second one through $[0 : 0 : 0 : 1]$ and $[1 : 1 : 0 : 0]$. The common point is $[1 : 1 : 0 : -1]$.
2. Let the lines be different. Two of them meet in a point $a$ and span a plane $h$. The third line meets both. If it does not contain $a$, it meets them in two different points of $h$, so it lies in $h$. If two of the lines are equal, the claim holds, since two lines that meet lie in a plane.
3. Infinitely many. The planes $\Pi_a$ contain the line $L$ for each point $a \in L$, and the planes $\Pi_h$ for each plane $h \supset L$. So the point $L$ of the quadric lies on two families of planes, one for the points on $L$ and one for the planes through $L$. Each family is parametrized by a $\mathbb{P}^1$.
:::

::: answer chk:grsm-incidence
1. The dimension is $5$. Over a point $x$ lie the planes through $x$, a $\mathbb{P}^2$, and over a plane lie its points, a $\mathbb{P}^2$. Both ways give $3 + 2$.
2. By part 2 of @prop:grsm-incidence with $r = 3$ there are $\binom{d + 2}{2}$ conditions. The forms of degree $d$ that are $0$ on the plane $x_0 = 0$ are the products of $x_0$ with a form of degree $d - 1$. So the number of conditions is $\binom{d + 3}{3} - \binom{d + 2}{3}$, which is the same number.
3. We expect $4 - 2 = 2$. For two skew lines $L$ and $L'$, the map $L \times L' \to \mathrm{Gr}(2, 4)$ that sends $([u], [v])$ to $[u \wedge v]$ is a morphism. It is injective, because a line that meets both and is not equal to $L$ or $L'$ meets each of them in one point. Its image is the set of the lines that meet both. It is closed and irreducible, and its dimension is $\dim(L \times L') = 2$ (@thm:vdim-fibres).
:::

::: answer chk:grsm-lines
1. For $d = 4$ we have $\dim J = N - 1$. So $\pi(J)$ cannot be the whole space, and the finite fibre does not help.
2. Yes. The projection $\pi$ maps closed sets to closed sets, since $J$ is projective. So the set of the $[F]$ with $\dim \pi^{-1}([F]) \ge 1$ is closed by @cor:vdim-semicontinuous. It does not contain $[xyz - w^3]$. Its complement is the open set we need.
3. With $n = 5$ and $d = 3$ the number is $2 \cdot 3 - 4 = 2$.
:::

::: answer chk:grsm-schubert
1. Row reduction gives the reduced echelon matrix
$$ \begin{pmatrix} 0 & 1 & 0 & 1 \\ 0 & 0 & 1 & -1 \end{pmatrix} . $$
The pivots are in the columns $1$ and $2$, so the line is in $C_{12}$.
2. For $01, 02, 03, 04, 12, 13, 14, 23, 24, 34$ the numbers $d(I)$ are $6, 5, 4, 3, 4, 3, 2, 2, 1, 0$. For $q = 2$ the sum is $64 + 32 + 16 + 8 + 16 + 8 + 4 + 4 + 2 + 1 = 155$. The product formula gives $(31 \cdot 30)/(3 \cdot 2) = 155$, too.
3. These are the lines outside $C_{01}$, so their number is $q^3 + 2q^2 + q + 1$.
:::

::: answer chk:grsm-four-lines
1. The lines $u = \lambda v$ of the quadric form the family of $L_1$, together with $v = 0$. So for $L_4 \ne L_2$ the matrix $A = \lambda$ is a scalar matrix. All transversals of the first three lines meet $L_4$, and there are infinitely many.
2. Now $b_{12} = b_{13} = 0$, so $x = y = 0$ and $\Delta = z^2 = (b_{14}b_{23})^2$. If $L_1$ and $L_4$ are skew and $L_2$ and $L_3$ are skew, then exactly two lines meet all four. In the other cases $\Delta = 0$, and part 1 of the theorem does not apply.
3. $\sigma_1^3 = \sigma_1\sigma_2 + \sigma_1\sigma_{11} = 2\sigma_{21}$. The transversals of three general lines form a curve in the Klein quadric that counts like two pencils: two of its lines meet a general fourth line. By @ex:grsm-four-equations this curve is a conic.
:::

## Exercises

::: solution exr:grsm-two-lines
The first line goes through $[1 : 0 : 1 : 0]$ and $[0 : 1 : 0 : -1]$. So $p_{02} = p_{13} = 0$ and
$$ p_{01} = 1 , \qquad p_{03} = 1 \cdot (-1) - 0 = -1 , \qquad p_{12} = 0 - 1 \cdot 1 = -1 , \qquad p_{23} = 1 \cdot (-1) - 0 = -1 . $$

The second line goes through $[0 : 1 : -1 : 0]$ and $[0 : 1 : 0 : -1]$. So $p'_{01} = p'_{02} = p'_{03} = 0$ and
$$ p'_{12} = 1 \cdot 0 - (-1) \cdot 1 = 1 , \qquad p'_{13} = 1 \cdot (-1) - 0 \cdot 1 = -1 , \qquad p'_{23} = (-1)(-1) - 0 = 1 . $$
In $B(p, p')$ only the terms with $p'_{12}$, $p'_{13}$ and $p'_{23}$ are left, so $B(p, p') = p_{01}p'_{23} - p_{02}p'_{13} + p_{03}p'_{12} = 1 - 0 - 1 = 0$, and the lines meet. The common point is $[0 : 1 : 0 : -1]$.
:::

::: solution exr:grsm-dimension
The dimension is $3 \cdot 4 = 12$, and there are $\binom{7}{3} = 35$ coordinates, so $\mathrm{Gr}(3, 7) \subset \mathbb{P}^{34}$. The equation $r(7 - r) = 12$ has the solutions $r = 3$ and $r = 4$. So $\mathrm{Gr}(4, 7)$ is the only other one. By @exr:grsm-dual the two varieties are even isomorphic.
:::

::: solution exr:grsm-point-plane
The lines through $a$ have the coordinates of $w \wedge x$ with $w = (1, 0, 2, 0)$ and $x \in k^4$:
$$ p_{01} = x_1 , \quad p_{02} = x_2 - 2x_0 , \quad p_{03} = x_3 , \quad p_{12} = -2x_1 , \quad p_{13} = 0 , \quad p_{23} = 2x_3 . $$
So the plane $\Pi_a$ is given by
$$ p_{12} = -2p_{01} , \qquad p_{13} = 0 , \qquad p_{23} = 2p_{03} , $$
and $p_{01}, p_{02}, p_{03}$ are coordinates on it. These three equations are independent, so they describe a plane, and it contains the plane $\Pi_a$. On it, $Q = p_{01} \cdot 2p_{03} - p_{02} \cdot 0 + p_{03} \cdot (-2p_{01}) = 0$.

A line through $a$ and $[x]$ lies in the plane $x_1 = 0$ if and only if $x_1 = 0$, that is, $p_{01} = 0$. So these lines form the line $p_{01} = 0$ in $\Pi_a$, a pencil.
:::

::: solution exr:grsm-f7
The cells have $7^4, 7^3, 7^2, 7^2, 7, 1$ points. The sum is $2401 + 343 + 49 + 49 + 7 + 1 = 2850$.

For the second count, $\mathbb{P}^3$ has $1 + 7 + 49 + 343 = 400$ points over $\mathbb{F}_7$. The lines through a point correspond to the points of a $\mathbb{P}^2$, so there are $57$ of them. Each line has $8$ points. So the number of the lines is $400 \cdot 57/8 = 50 \cdot 57 = 2850$.
:::

::: solution exr:grsm-dual
The form $\sum_j x_jy_j$ is nondegenerate. So $\dim W^\perp = n - r$ and $(W^\perp)^\perp = W$. Hence the map is bijective, and its inverse is the map of the same kind from $\mathrm{Gr}(n - r, n)$. It is enough to show that every such map is a morphism, and this can be done on the charts $G_I$.

Let $I$ be a set of $r$ column numbers and $I^c$ its complement. Let $W \in G_I$ have the matrix $X$ of @prop:grsm-charts, with the unit matrix in the columns $I$ and the entries $x_{ij}$ for $i \in I$, $j \in I^c$. Here we number the rows by the elements of $I$. For $j \in I^c$ let $y_j$ be the vector with the entry $1$ in the column $j$, the entry $-x_{ij}$ in the column $i$ for each $i \in I$, and $0$ in the other columns. The product of $y_j$ with the row $i$ of $X$ is $-x_{ij} + x_{ij} = 0$. So the $n - r$ vectors $y_j$ lie in $W^\perp$. They are independent, so they are a basis. They form the matrix of $W^\perp$ in the chart $G_{I^c}$. In the coordinates of the charts the map is $x_{ij} \mapsto -x_{ij}$, which is a morphism.

Now let $r = 2$ and $n = 4$. If $a = [w]$, then the lines $\mathbb{P}(W)$ through $a$ are those with $w \in W$, that is, $W^\perp \subset w^\perp$. So $\Pi_a$ goes to $\Pi_h$ with $h = \mathbb{P}(w^\perp)$. In the same way $\Pi_h$ goes to a plane $\Pi_a$. The map exchanges the two families.
:::

::: solution exr:grsm-cone
A matrix $g \in \mathrm{GL}_4(k)$ acts on $\mathbb{P}^5$ by a projective map that sends $\mathrm{Gr}(2, 4)$ to itself and lines that meet to lines that meet. So we may assume that $L$ is the line $x_0 = x_1 = 0$. Its only coordinate that is not $0$ is $p_{23}$. By part 2 of @prop:grsm-klein, a line with the coordinates $x_{ij}$ is in $Y$ if and only if $x_{01} = 0$. So $Y$ is the subset of the $\mathbb{P}^4$ with the coordinates $x_{02}, x_{03}, x_{12}, x_{13}, x_{23}$ given by
$$ g = x_{03}x_{12} - x_{02}x_{13} = 0 . $$
As a polynomial in $x_{03}$, $g$ has degree $1$, and its coefficients $x_{12}$ and $-x_{02}x_{13}$ have no common factor. So $g$ is irreducible. Hence $Y$ is irreducible of dimension $3$, and $I(Y) = (g)$ (@thm:pvar-nullstellensatz).

Since $I(Y) = (g)$, a point of $Y$ is singular if and only if all partial derivatives of $g$ are $0$ there (@def:tspc-projective: otherwise the projective tangent space has dimension $3$). The derivatives are $x_{12}$, $x_{03}$, $-x_{13}$, $-x_{02}$, and $0$ for $x_{23}$. Their only common zero is the point with $x_{02} = x_{03} = x_{12} = x_{13} = 0$. This is the point $L$.

One can see the shape of $Y$ from this. The variable $x_{23}$ does not occur in $g$. So $Y$ is a cone with the vertex $L$ over the quadric $x_{03}x_{12} = x_{02}x_{13}$ in $\mathbb{P}^3$.
:::

::: solution exr:grsm-incidence
Call the set $J$. Let $W \in G_I$, and let $X$ be its matrix in the chart, with the rows $X_1, \dots, X_r$.

*Closed.* We have $F = 0$ on $W$ if and only if the form $F(t_1X_1 + \dots + t_rX_r)$ in the variables $t_1, \dots, t_r$ is $0$. Here we use that $k$ is infinite. The coefficients of this form are polynomials in the entries $x_{lj}$ of $X$ and in the coefficients of $F$, and they are linear in the coefficients of $F$. So by part 4 of @prop:mrat-product, $J \cap (G_I \times \mathbb{P}(S_d))$ is closed in $G_I \times \mathbb{P}(S_d)$. The open sets $G_I \times \mathbb{P}(S_d)$ cover the product. So $J$ is closed, and it is a projective variety.

*Fibres.* Let $W$ be given, and choose a basis of $k^n$ whose first $r$ vectors are a basis of $W$. In the coordinates $y_1, \dots, y_n$ for this basis, the restriction of a form to $W$ is the substitution $y_{r + 1} = \dots = y_n = 0$. This is a surjective linear map from $S_d$ to the space of the forms of degree $d$ in $y_1, \dots, y_r$, and this space has the dimension $\binom{r - 1 + d}{d}$. The kernel contains $y_n^d$, since $r < n$, so it is not $0$. Hence the fibre of $J \to \mathrm{Gr}(r, n)$ over $W$ is a projective space, a linear subspace of $\mathbb{P}(S_d)$, of the dimension $\dim \mathbb{P}(S_d) - \binom{r - 1 + d}{d} \ge 0$. This number does not depend on $W$.

*Conclusion.* The projection is surjective, $\mathrm{Gr}(r, n)$ is irreducible of dimension $r(n - r)$, and the fibres are irreducible of one dimension. So @thm:vdim-irreducible shows that $J$ is irreducible, of the dimension in @eq:grsm-incidence-dim.
:::

::: solution exr:grsm-quadric-line
We look for a subspace of dimension $2$ in $k^4$ on which $F$ is $0$. The function $\beta$ is a symmetric bilinear form, and $\beta(x, x) = F(2x) - 2F(x) = 2F(x)$. Moreover
$$ F(sx + ty) = s^2F(x) + st\,\beta(x, y) + t^2F(y) . $$
The set $V(F)$ is not empty (@thm:vdim-hypersurface). Let $p \ne 0$ with $F(p) = 0$, and let $p^\perp$ be the space of all $x$ with $\beta(p, x) = 0$. It is given by one linear equation, so its dimension is at least $3$. It contains $p$, because $\beta(p, p) = 2F(p) = 0$.

So there is a subspace $E \subset p^\perp$ of dimension $2$ that does not contain $p$. The restriction of $F$ to $E$ is a form of degree $2$ in two variables, or it is $0$. In both cases it has a zero $e \in E$ with $e \ne 0$ (@prop:pvar-line-hypersurface). Then $p$ and $e$ are independent, and $F(sp + te) = 0$ for all $s, t$, since $F(p) = \beta(p, e) = F(e) = 0$. So the line through $[p]$ and $[e]$ lies in $V(F)$. The proof works in every characteristic.
:::

::: solution exr:grsm-full-flags
1. For $1 \le m \le n - 1$ let $Y_m = \mathrm{Fl}(1, \dots, m; n)$. Then $Y_1 = \mathbb{P}^{n - 1}$ and $Y_{n - 1} = \mathrm{Fl}_n$. The projection $Y_{m + 1} \to Y_m$ forgets $W_{m + 1}$. It is a morphism of projective varieties, and it is surjective. The fibre over $(W_1, \dots, W_m)$ is the set of all $W_{m + 1} \supset W_m$ of dimension $m + 1$. If $\omega$ is the wedge of a basis of $W_m$, these are the points $[\omega \wedge v]$ with $v \notin W_m$. They form the projective space of the image of the linear map $v \mapsto \omega \wedge v$. This map has the kernel $W_m$ (@cor:wedge-span), so the image has the dimension $n - m$. So the fibre is irreducible of dimension $n - m - 1$.

   By @thm:vdim-irreducible all $Y_m$ are irreducible, and
$$ \dim \mathrm{Fl}_n = (n - 1) + (n - 2) + \dots + 1 = \frac{n(n - 1)}{2} . $$
2. A flag is chosen in the same steps. When $W_m$ is given, the subspaces $W_{m + 1}$ of $\mathbb{F}_q^n$ that contain it correspond to the lines through $0$ in $\mathbb{F}_q^n/W_m$, a space of dimension $n - m$. There are $(q^{n - m} - 1)/(q - 1)$ of them. For $m = 0, 1, \dots, n - 2$ we get the factors with $j = n, n - 1, \dots, 2$. The factor for $j = 1$ is $1$.
:::

::: solution exr:grsm-ideal
1. As a polynomial in $p_{01}$, $Q$ has degree $1$, with the coefficients $p_{23}$ and $-p_{02}p_{13} + p_{03}p_{12}$. The variable $p_{23}$ is irreducible and does not divide the second coefficient. So the coefficients have no common factor, and $Q$ is irreducible. Hence $(Q)$ is a prime ideal, since $R$ has unique factorization, and it is equal to its radical. By @prop:grsm-klein and @thm:pvar-nullstellensatz, $I(\mathrm{Gr}(2, 4)) = I(V(Q)) = (Q)$.
2. The Plücker relation says that $Q \in \ker \varphi$. Now let $f \in \ker \varphi$. The homomorphism $\varphi$ sends forms of degree $d$ to forms of degree $2d$. So each homogeneous part of $f$ is in the kernel, and we may assume that $f$ is a form. For every pair $(u, v)$ of independent vectors in $k^4$ we have $f(p(u, v)) = 0$. So $f$ is $0$ at all points of $\mathrm{Gr}(2, 4)$, and part 1 gives $f \in (Q)$. (A nonzero constant $f$ is not in the kernel.)
3. The forms of degree $d$ in the ideal $(Q)$ are the products $Qg$ with $g$ of degree $d - 2$, and $g$ is determined by $Qg$. So the dimension is
$$ \binom{d + 5}{5} - \binom{d + 3}{5} , $$
   where the second number is $0$ for $d < 2$. For $d = 1$ it is $6$, and for $d = 2$ it is $21 - 1 = 20$.
:::

::: solution exr:grsm-quadric-conics
1. By @exr:grsm-quadric-line there is a line in $X$, and we choose coordinates such that it is $x_0 = x_1 = 0$. Every monomial of $F$ then contains $x_0$ or $x_1$. So $F = x_0A + x_1B$ with linear forms $A$ and $B$. The derivatives of $F$ are combinations of $x_0, x_1, A, B$ with coefficients in $k$ or in the linear forms, and each term contains one of the four forms $x_0, x_1, A, B$. If these four linear forms were dependent, they would have a common zero in $\mathbb{P}^3$. There $F$ and all its derivatives would be $0$, but $F$ is a smooth form. So the four forms are independent, and we can take the new coordinates $u_0 = x_0$, $v_1 = A$, $u_1 = x_1$, $v_0 = -B$. Then $F = u_0v_1 - u_1v_0$.
2. A point $[u : v]$ is on $X$ if and only if $u$ and $v$ are proportional, that is, $[u : v] = [sa : ta]$ with $a \in k^2$, $a \ne 0$ and $[s : t] \in \mathbb{P}^1$. So $X$ contains the lines
$$ T_a = \{ [sa : ta] : [s : t] \in \mathbb{P}^1 \} , \qquad L_{[s : t]} = \{ [sb : tb] : b \in k^2 , \ b \ne 0 \} . $$

   *There are no other lines.* Let a line in $X$ go through the different points $[sa : ta]$ and $[s'b : t'b]$. All points $[sa + s'cb : ta + t'cb]$ with $c \in k$ are on $X$. So the determinant of the two vectors $sa + s'cb$ and $ta + t'cb$ of $k^2$ is $0$. It is equal to $c(st' - s't)\det(a, b)$. Hence $[s : t] = [s' : t']$ or $a$ and $b$ are proportional. In the first case the line is $L_{[s : t]}$, in the second case it is $T_a$.

   *Coordinates.* As in @ex:grsm-four-equations, let $x_0 = u_0$, $x_1 = u_1$, $x_2 = v_0$, $x_3 = v_1$. For $a = (a_0, a_1)$ the line $T_a$ goes through $[a : 0]$ and $[0 : a]$, so
$$ p_{01} = p_{23} = 0 , \quad p_{02} = a_0^2 , \quad p_{03} = p_{12} = a_0a_1 , \quad p_{13} = a_1^2 . $$
   These are the points of the conic $p_{02}p_{13} = p_{03}^2$ in the plane $p_{01} = p_{23} = 0$, $p_{03} = p_{12}$. The line $L_{[s : t]}$ goes through $[s : 0 : t : 0]$ and $[0 : s : 0 : t]$, so
$$ p_{02} = p_{13} = 0 , \quad p_{01} = s^2 , \quad p_{03} = st , \quad p_{12} = -st , \quad p_{23} = t^2 . $$
   These are the points of the conic $p_{01}p_{23} = p_{03}^2$ in the plane $p_{02} = p_{13} = 0$, $p_{12} = -p_{03}$. On the first conic $p_{02}$ or $p_{13}$ is not $0$, and on the second one both are $0$. So the conics are disjoint.
:::

::: solution exr:grsm-chow
Write $\bar R = R/(Q)$. By @exr:grsm-ideal this is an integral domain, and its forms are the forms in $R$ as functions on $\mathrm{Gr}(2, 4)$.

1. By @prop:grsm-meeting, $Z$ is closed and irreducible of dimension $3$. *Plan.* On one chart $Z$ is a hypersurface in $\mathbb{A}^4$, so it has one equation there. We make it homogeneous, and then we show that nothing is lost at infinity.

   Some coordinate $p_{ij}$ is not $0$ on all of $Z$. We number the coordinates of $k^4$ such that this is $p_{01}$. The set $Z' = Z \cap G_{01}$ is a nonempty open subset of $Z$, so it is irreducible of dimension $3$, and it is closed in $G_{01} \cong \mathbb{A}^4$. Take a polynomial $f \ne 0$ in $k[\mathbb{A}^4]$ that is $0$ on $Z'$. One of its irreducible factors $g$ is $0$ on $Z'$, since $Z'$ is irreducible. So $Z' \subseteq V(g)$. Both sets are irreducible of dimension $3$, so $Z' = V(g)$, and $I(Z') = (g)$ (@prop:avar-hypersurface).

   The coordinates on $G_{01}$ are $p_{02}/p_{01}$, $p_{03}/p_{01}$, $p_{12}/p_{01}$, $p_{13}/p_{01}$ up to sign, and $p_{23}/p_{01}$ is a polynomial in them. So $g = G/p_{01}^e$ with a form $G \in \bar R$ of degree $e$. We take the smallest possible $e \ge 0$. Then $p_{01}$ does not divide $G$ in $\bar R$, or $e = 0$. The case $e = 0$ is impossible, since $g$ is not constant.

   The element $p_{01}$ is a prime element of $\bar R$. Indeed $\bar R/(p_{01}) = R/(p_{01}, p_{02}p_{13} - p_{03}p_{12})$. This is a polynomial ring in five variables modulo an irreducible polynomial, so it is an integral domain.

   Now let $H \in \bar R$ be a form of degree $m$ that is $0$ on $Z$. Then $H/p_{01}^m$ is $0$ on $Z'$, so it is a multiple of $g$ in $k[G_{01}]$. After multiplication by powers of $p_{01}$ we get $p_{01}^NH = GA$ in $\bar R$ with a form $A$ and $N \ge 0$. Since $p_{01}$ is prime and does not divide $G$, it divides $A$ if $N \ge 1$. We cancel one factor $p_{01}$ after the other and get $H = GA'$. So $H$ is a multiple of $G$. Conversely, $G$ is $0$ on $Z'$, which is dense in $Z$, so $G$ is $0$ on $Z$.

   So the ideal of $Z$ in $\bar R$ is generated by $G$. The closed set $Z$ is the zero set of its ideal, so it is the zero set of $G$ on $\mathrm{Gr}(2, 4)$.

2. *Plan.* The flags $(a, h)$ of a point in a plane form an irreducible variety $\mathcal{F} = \mathrm{Fl}(1, 3; 4)$ of dimension $3 + 2 = 5$. We show that outside a closed set of dimension at most $4$ the form $G$ has $e$ simple zeros on the pencil $(a, h)$, and that these zeros correspond to the points of $C \cap h$.

   *The zeros are the points of $C \cap h$.* The lines of the pencil $(a, h)$ that lie in $Z$ are the lines that join $a$ to the points of $C \cap h$, if $a \notin C$. Suppose that $C \not\subset h$, so that $C \cap h$ is finite, and that $a$ is not on a line through two points of $C \cap h$. Then different points of $C \cap h$ give different lines of the pencil. So the number of the lines of the pencil in $Z$ is $\lvert C \cap h \rvert$.

   The flags without these properties form a set of dimension at most $4$. If $a \in C$, there are $1 + 2 = 3$ parameters. Now let $a$ be on the line through two different points $c, c' \in C \cap h$. There are $2$ parameters for $(c, c')$, $1$ for the plane $h$ through both and $1$ for the point $a$ on the line, so $4$ in all. If $C \subset h$, then either $C$ is a line, with $1$ parameter for $h$ and $2$ for $a$, or there is only one such plane $h$, with $2$ parameters for $a$. In each case the set is an image of a variety of this dimension.

   *Simple zeros.* A pencil is a line in $\mathbb{P}^5$, so the restriction of $G$ to it is a form of degree $e$ in two variables. Let $\mathcal{W}$ be the set of the triples $(L, a, h)$ with $a \in L \subset h$ and $L \in Z$. The fibre of $\mathcal{W} \to Z$ over $L$ is the product of $L$ with the $\mathbb{P}^1$ of the planes through $L$. So $\mathcal{W}$ is irreducible of dimension $3 + 2 = 5$ (@thm:vdim-irreducible). Let $\mathcal{D} \subset \mathcal{W}$ be the set of the triples for which $G$ has at least a double zero at $L$ on the pencil $(a, h)$, or is $0$ on the whole pencil. With $a = [w]$, $L = [w \wedge x]$ and $h = \mathbb{P}(\langle w, x, y \rangle)$, this says that the coefficient of $t$ in $G(w \wedge (x + ty))$ is $0$. Locally on $\mathcal{W}$ we can choose $w, x, y$ as regular functions, so $\mathcal{D}$ is closed.

   We show $\mathcal{D} \ne \mathcal{W}$. By @thm:tspc-smooth-dense the hypersurface $Z' = V(g) \subset \mathbb{A}^4$ has a smooth point $L$. There the differential $dg$ is not $0$, since $I(Z') = (g)$. We change the coordinates of $k^4$ such that $L$ is the origin of the chart $G_{01}$, that is, $L = [e_0 \wedge e_1]$. If $L$ goes through $e_0 + c$ and $e_1 + c'$ with $c, c' \in \langle e_2, e_3 \rangle$, the map with $e_0 \mapsto e_0 - c$ and $e_1 \mapsto e_1 - c'$ that fixes $e_2$ and $e_3$ does this. It keeps the chart and is a translation of $\mathbb{A}^4$, so $dg$ at $L$ is still not $0$. The points of the chart are the $2 \times 2$ matrices $N$, and $N$ belongs to the line through $e_0 + N_1$ and $e_1 + N_2$. Here $N_1$ and $N_2$ are the rows of $N$, as vectors in $\langle e_2, e_3 \rangle$. Let $N$ have rank $1$, with the rows $N_1 = \lambda_0 y$ and $N_2 = \lambda_1 y$. The lines for the matrices $tN$ contain the point $a = [\lambda_1e_0 - \lambda_0e_1]$ and lie in the plane $h = \mathbb{P}(\langle e_0, e_1, y \rangle)$. So they are the lines of the pencil $(a, h)$ except one. The coefficient of $t$ in $g(tN)$ is $dg(N)$. The matrices of rank $1$ span the space of all $2 \times 2$ matrices, and $dg \ne 0$. So $dg(N) \ne 0$ for some $N$ of rank $1$. Then $G$ has a simple zero at $L$ on this pencil, and $(L, a, h) \notin \mathcal{D}$.

   So $\dim \mathcal{D} \le 4$, and the image of $\mathcal{D}$ in $\mathcal{F}$ is a closed set of dimension at most $4$. If $(a, h)$ is not in this image, then $G$ is not $0$ on the whole pencil: otherwise every line $L$ of the pencil would lie in $Z$, and $(L, a, h) \in \mathcal{D}$. So $G$ has only simple zeros on the pencil, and there are exactly $e$ of them (@prop:pvar-line-hypersurface).

   *Conclusion.* Let $E \subset \mathcal{F}$ be the closure of the set of all flags that we excluded. Its dimension is at most $4$. The set of the planes $h$ for which all flags $(a, h)$ lie in $E$ is closed by @cor:vdim-semicontinuous, because these are the planes whose fibre in $E$ has dimension at least $2$. It is not the set of all planes, since otherwise $\dim E = 5$. For every other plane $h$ there is a point $a$ with $(a, h) \notin E$, and then $\lvert C \cap h \rvert = e$.
:::

::: solution exr:grsm-f2-cubic
Write the coordinates as $x, y, z, w$. The form
$$ N = x^3 + y^3 + z^3 + x^2y + y^2z + xz^2 + xyz $$
has the value $1$ at each of the seven nonzero vectors of $\mathbb{F}_2^3$. Take
$$ F = N + w(x^2 + y^2 + z^2 + xy + yz + zx) + w^3 . $$

*No line over $\mathbb{F}_2$.* A line that is spanned by two points over $\mathbb{F}_2$ meets the plane $w = 0$ in a point over $\mathbb{F}_2$: this is a linear equation over $\mathbb{F}_2$ in two unknowns. But on this plane $F = N$, and $N$ has no zero over $\mathbb{F}_2$. So the line is not contained in $V(F)$.

*Where $N$ comes from.* Let $\theta$ be a zero of $x^3 + x^2 + 1$. This polynomial has no zero in $\mathbb{F}_2$, so it is irreducible, and $\theta \in \mathbb{F}_8$. Its zeros are $\theta, \theta^2, \theta^4$. So their sum is $1$, the sum of the products of two of them is $0$, and their product is $1$. Put
$$ a = \theta x + \theta^2 y + \theta^4 z , \qquad b = \theta^2 x + \theta^4 y + \theta z , \qquad c = \theta^4 x + \theta y + \theta^2 z . $$
Then $a + b + c = x + y + z$. In $ab + bc + ca$ the coefficient of $x^2$ is $0$, and so are those of $y^2$ and $z^2$. The coefficient of $xy$ is the sum of six products, namely
$$ (\theta \cdot \theta^4 + \theta^2 \cdot \theta^2) + (\theta^2 \cdot \theta + \theta^4 \cdot \theta^4) + (\theta^4 \cdot \theta^2 + \theta \cdot \theta) = 0 + (\theta + \theta^2 + \theta^4)^2 = 1 , $$
and in the same way for $yz$ and $zx$. So $ab + bc + ca = xy + yz + zx$.

We compute $abc$ in the same way. The coefficient of $x^3$ is $\theta^7 = 1$. The coefficient of $x^2y$ is $\theta^4 + \theta^9 + \theta^8 = \theta^4 + \theta^2 + \theta = 1$, and that of $xy^2$ is $\theta^6 + \theta^5 + \theta^{10} = \theta^6 + \theta^5 + \theta^3 = 0$. The six terms of the coefficient of $xyz$ are $1, 1, 1, \theta^3, \theta^6, \theta^{12} = \theta^5$, with the sum $1$. If we replace $x, y, z$ by $y, z, x$, then $a, b, c$ are only permuted, so the other coefficients follow. Hence $abc = N$.

For $x, y, z \in \mathbb{F}_2$ we have $b = a^2$ and $c = b^2 = a^4$, since squaring is additive in characteristic $2$. So $N = a^7$. If $a \ne 0$, then $N = 1$, because $\mathbb{F}_8 \setminus \{ 0 \}$ has $7$ elements. And $a = 0$ holds only for $x = y = z = 0$, because $\theta, \theta^2, \theta^4$ are three different nonzero elements with the sum $1 \ne 0$. This proves the statement about the values of $N$, which one can also check in a table with seven rows.

*Smooth.* The change from $(x, y, z)$ to $(a, b, c)$ is invertible. Its matrix $D$ is symmetric with the rows $(\theta, \theta^2, \theta^4)$, $(\theta^2, \theta^4, \theta)$, $(\theta^4, \theta, \theta^2)$, and $D^2$ is the unit matrix, by the sums above. With $s = a + b + c$ and $e_2 = ab + bc + ca$ we have
$$ F = abc + w(s^2 + e_2) + w^3 . $$
In characteristic $2$ the derivative of $s^2$ is $0$. So the partial derivatives for $a$, $b$, $c$ and $w$ are
$$ bc + w(b + c) , \qquad ca + w(c + a) , \qquad ab + w(a + b) , \qquad s^2 + e_2 + w^2 . $$
Suppose that all four are $0$ at a point with coordinates in the algebraic closure. The sum of the first three is $e_2 + 2ws = e_2$, so $e_2 = 0$. The last one gives $w^2 = s^2$, so $w = s$. Then the first one is
$$ bc + (a + b + c)(b + c) = bc + ab + ac + b^2 + c^2 = e_2 + (b + c)^2 = (b + c)^2 . $$
So $b = c$. By symmetry $a = b = c$. Then $0 = e_2 = 3a^2 = a^2$, so $a = b = c = 0$ and $w = s = 0$. This is not a point of $\mathbb{P}^3$. So $F$ is a smooth form, and $V(F)$ is a smooth surface (@prop:tspc-smooth-form).
:::

::: solution exr:grsm-closure
Let $Z_I$ be the union of the cells $C_J$ with $J \ge I$, as in @prop:grsm-closure. For $J \ge I$ and $J \ne I$ we have $p_I = 0$ on $C_J$, because $I \ge J$ is false. So $C_I$ is the set of the points of $Z_I$ with $p_I \ne 0$. It is open in $Z_I$ and not empty. If $Z_I$ is irreducible, then $C_I$ is dense in $Z_I$ (@prop:avar-dense), and its closure is $Z_I$. So we show that the six sets $Z_I$ are irreducible. The set $Z_I$ is given by $p_J = 0$ for all $J$ with $J \not\ge I$.

- $Z_{01} = \mathrm{Gr}(2, 4)$ is irreducible by @prop:grsm-charts.
- $Z_{02}$ is given by $p_{01} = 0$. These are the lines that meet $M$. The set is irreducible by @prop:grsm-meeting.
- $Z_{03}$ is given by $p_{01} = p_{02} = p_{12} = 0$. By @prop:grsm-closure it is the union of $C_{03}$, $C_{13}$ and $C_{23}$. These are the $W$ with a pivot in the last column, that is, with $e_3 \in W$. So $Z_{03}$ is the plane $\Pi_P$.
- $Z_{12}$ is given by $p_{01} = p_{02} = p_{03} = 0$. These are the $W$ without a pivot in the column $0$, that is, with $W \subset E_1$. So $Z_{12}$ is the plane $\Pi_H$.
- $Z_{13}$ is the union of $C_{13}$ and $C_{23}$. These are the $W$ with $e_3 \in W \subset E_1$. This is the pencil $(P, H)$, a line in $\mathbb{P}^5$.
- $Z_{23}$ is one point.
:::

::: solution exr:grsm-catalan
Let $V = k^{n + 1}$, so that the lines of $\mathbb{P}^n$ are the points of $\mathrm{Gr}(2, n + 1)$, a variety of dimension $2(n - 1)$.

1. Let $I = \{ i_1 < i_2 \}$ be a subset of $\{ 0, \dots, n \}$. Write $W \in C_I$ as $\langle w_1, w_2 \rangle$ with $w_l \in E_{i_l}$. So $W \subset E_{i_1}$, and $W$ meets $E_{i_2}$ in a space of dimension at least $1$. Both conditions are closed and hold on $X_I$. Conversely, a line that satisfies both has jumps $j_1 \ge i_1$ and $j_2 \ge i_2$. The set of all these lines is the image of the set of the pairs $(x, L)$ with $x \in L \cap A$ and $L \subset B$, for $A = \mathbb{P}(E_{i_2})$ and $B = \mathbb{P}(E_{i_1})$. This set of pairs lies over $A$ with fibres $\mathbb{P}(E_{i_1}/x)$. So it is irreducible, and the set of the lines is irreducible, too. It contains $C_I$ as the open subset $p_I \ne 0$. So it is $X_I$.

   With $\dim A = n - i_2 = n - 1 - a$ and $\dim B = n - i_1 = n - b$ we get $a = i_2 - 1$ and $b = i_1$. So $n - 1 \ge a \ge b \ge 0$, and all these pairs occur. The number $d(I)$ is $(n - i_1 - 1) + (n - i_2) = 2(n - 1) - a - b$, so the codimension is $a + b$.

2. Let $N(\dots)$ be the numbers in @thm:grsm-schubert. They can be computed with any general list of flags. Here $\sigma_{n - 1, n - 1}$ is the class of a point.

   *Two conditions.* Let $a + b + c + d = 2(n - 1)$. Take general flags, $A \subset B$ for $\sigma_{a, b}$ and $A' \subset B'$ for $\sigma_{c, d}$. A line $L$ that satisfies both conditions meets $A$ and lies in $B'$, so it meets $A \cap B'$. In the same way it meets $A' \cap B$. For general subspaces the dimensions are
$$ \dim(A \cap B') = n - 1 - a - d , \qquad \dim(A' \cap B) = n - 1 - c - b , $$
   where a negative number means that the intersection is empty. The sum of the two numbers is $0$. If they are not both $0$, one is negative, and there is no line $L$. If both are $0$, then $d = n - 1 - a$ and $c = n - 1 - b$. The intersections are two points $x$ and $y$. Here $A \cap A' = \emptyset$, because its dimension would be $n - 2 - a - c = b - a - 1 < 0$. So $x \ne y$. The line $xy$ lies in $B \cap B'$, meets $A$ and $A'$, and is the only solution. So $N = 1$ if $(c, d) = (n - 1 - b, n - 1 - a)$, and $N = 0$ otherwise.

   It follows that the coefficient of $\sigma_{e, f}$ in a class $\tau$ of the codimension $e + f$ is the coefficient of the point in $\tau \cdot \sigma_{n - 1 - f, n - 1 - e}$. We apply this to $\tau = \sigma_{1, 0}\sigma_{a, b}$.

   *Three conditions.* Let $a + b + c + d = 2(n - 1) - 1$, and let $K$ be a general subspace of codimension $2$. We count the lines $L$ that meet $K$ and satisfy the conditions for $(a, b)$ and $(c, d)$. Now the numbers $\dim(A \cap B')$ and $\dim(A' \cap B)$ have the sum $1$. If one is negative, there is no line. Two cases remain.

   *Case 1:* $\dim(A \cap B') = 1$ and $A' \cap B$ is a point $y$. Then $d = n - 2 - a$ and $c = n - 1 - b$. The dimension of $A \cap A'$ would be $n - 2 - a - c = b - a - 1 < 0$, so $y$ is not on the line $A \cap B'$. The lines $L$ that satisfy the two conditions are the lines through $y$ and a point of $A \cap B'$. They are a pencil in a plane. The general $K$ meets this plane in one point different from $y$, so exactly one of these lines meets $K$. Hence $N = 1$. The class $\sigma_{e, f}$ with $(c, d) = (n - 1 - f, n - 1 - e)$ is $\sigma_{a + 1, b}$, and $d \ge 0$ means $a + 1 \le n - 1$.

   *Case 2:* $A \cap B'$ is a point $x$ and $\dim(A' \cap B) = 1$. Then $d = n - 1 - a$ and $c = n - 2 - b$, and the class is $\sigma_{a, b + 1}$. If $a > b$, then $\dim(A \cap A')$ would be $b - a < 0$. So $x$ is not on the line $A' \cap B$, and as in case 1 we get $N = 1$. If $a = b$, then $c = n - 2 - a < d$, so $(c, d)$ is not an allowed pair, and $\sigma_{a, b + 1}$ is $0$ by definition.

   So $\sigma_{1, 0}\sigma_{a, b}$ has the coefficient $1$ at $\sigma_{a + 1, b}$ and at $\sigma_{a, b + 1}$, if these exist, and $0$ at all other classes.

3. A subspace of codimension $2$ gives the condition $\sigma_{1, 0}$: here $\dim A = n - 2$ and $B = \mathbb{P}^n$. So the number is the coefficient of $\sigma_{n - 1, n - 1}$ in $\sigma_{1, 0}^{2(n - 1)}$. Put $m = n - 1$. By part 2 it is the number of the paths from $(0, 0)$ to $(m, m)$ with steps $(1, 0)$ and $(0, 1)$ for which $a \ge b$ holds at every point $(a, b)$.

   Without the condition there are $\binom{2m}{m}$ paths. A bad path has a first point with $b = a + 1$. Exchange the two kinds of steps in the part of the path after this point. The new path ends in $(m - 1, m + 1)$. Conversely, every path to $(m - 1, m + 1)$ has a first point with $b = a + 1$, and the same exchange gives a bad path to $(m, m)$. So there are $\binom{2m}{m + 1}$ bad paths, and
$$ \binom{2m}{m} - \binom{2m}{m + 1} = \binom{2m}{m}\Big( 1 - \frac{m}{m + 1} \Big) = \frac{1}{m + 1}\binom{2m}{m} = \frac{1}{n}\binom{2n - 2}{n - 1} . $$
   For $n = 3$ this is $\frac{1}{3} \cdot 6 = 2$, the number of @thm:grsm-four-lines. For $n = 4$ it is $\frac{1}{4} \cdot 20 = 5$: five lines in $\mathbb{P}^4$ meet six general planes.
:::

::: solution exr:grsm-quintic
1. The product has $d + 1 = 2n - 2 = 2(n - 1)$ factors, and this is the dimension of $\mathrm{Gr}(2, n + 1)$. In @ex:grsm-expected, with $n + 1$ in place of $n$, this says that the expected dimension of the family of the lines is $0$.
2. The class $p = \sigma_{1, 1}$ belongs to $\dim A = n - 2$ and $\dim B = n - 1$. Every line in the hyperplane $B$ meets $A$. So the condition is "$L$ lies in the hyperplane $B$". It is enough to treat a product $f$ of $n - 2$ or more classes $s$ and $p$ of the total codimension $2(n - 2)$, since $f(s, p)$ is a sum of such products. The coefficient of the point in $p \cdot f(s, p)$ is the number of the lines in a hyperplane $H \cong \mathbb{P}^{n - 1}$ that satisfy the conditions of $f$ for general flags. A line in $H$ meets a subspace $K$ of codimension $2$ in $\mathbb{P}^n$ if and only if it meets $K \cap H$. This is a subspace of codimension $2$ in $H$. It lies in a hyperplane $H'$ if and only if it lies in $H \cap H'$. So these are the same conditions for $H$ in place of $\mathbb{P}^n$, and every general choice in $H$ arises in this way.
3. For $n = 3$ and $d = 3$ the product is
$$ 3\alpha(2\alpha + \beta)(\alpha + 2\beta)3\beta = 9\alpha\beta(2\alpha^2 + 5\alpha\beta + 2\beta^2) = 9p(2s^2 + p) . $$
   By part 2 we need the coefficient of the point in $2s^2 + p$ for the lines of $\mathbb{P}^2$. There $s$ means "contains a given point", since a subspace of codimension $2$ is a point. Exactly one line contains two given points, so $s^2$ gives $1$. The class $p$ means "is a given line", so it gives $1$. The number is $9(2 + 1) = 27$.
4. For $n = 4$ and $d = 5$ the product is
$$ 5\alpha \cdot 5\beta \cdot (4\alpha + \beta)(\alpha + 4\beta) \cdot (3\alpha + 2\beta)(2\alpha + 3\beta) . $$
   Here $(4\alpha + \beta)(\alpha + 4\beta) = 4\alpha^2 + 17\alpha\beta + 4\beta^2 = 4s^2 + 9p$ and $(3\alpha + 2\beta)(2\alpha + 3\beta) = 6\alpha^2 + 13\alpha\beta + 6\beta^2 = 6s^2 + p$. So the product is
$$ 25p(4s^2 + 9p)(6s^2 + p) = 25p(24s^4 + 58s^2p + 9p^2) . $$
   We need the coefficients of the point for the lines of $\mathbb{P}^3$. By @eq:grsm-sigma-four, $s^4$ gives $2$. By part 2, $s^2p$ gives the coefficient for $s^2$ in $\mathbb{P}^2$, which is $1$, and $p^2$ gives the one for $p$ in $\mathbb{P}^2$, which is $1$. So the number of the lines is
$$ 25(24 \cdot 2 + 58 + 9) = 25 \cdot 115 = 2875 . $$
:::

::: solution exr:grsm-random
1. The type `Tally` in `examples/G7/grassmannian` has the counters. This is the step for one list `ls` of four lines.

```go file=examples/G7/grassmannian/grassmannian.go region=tally
lines, infinite := Transversals(ls, p)
switch {
case infinite:
    t.Infinite++
case len(lines) == 0:
    t.None++
case len(lines) == 1:
    t.One++
default:
    t.Two++
}
```

   In $100000$ trials for each $p$ the test of the package finds these shares.

   | $p$ | none | one | two | infinitely many |
   | --- | --- | --- | --- | --- |
   | $2$ | $0.5\,\%$ | $6.6\,\%$ | $36.2\,\%$ | $56.7\,\%$ |
   | $3$ | $3.2\,\%$ | $12.7\,\%$ | $55.7\,\%$ | $28.4\,\%$ |
   | $11$ | $27.5\,\%$ | $8.4\,\%$ | $63.0\,\%$ | $1.0\,\%$ |
   | $101$ | $47.1\,\%$ | $0.9\,\%$ | $52.0\,\%$ | $0.0\,\%$ |

   Over a small field, two of the four lines often meet or are equal, and then the special cases are frequent. For $p = 101$ the cases with two lines and with no line have almost the same share. This is what we expect: the discriminant $\Delta$ is a square in $\mathbb{F}_p$ for about half of its values.

2. The lines $T_a$ over $\mathbb{F}_p$ that meet $L_4$ belong to the eigenlines of $A$ in $\mathbb{F}_p^2$. The group $\mathrm{GL}_2(\mathbb{F}_p)$ has $(p^2 - 1)(p^2 - p)$ elements.

   *Two lines.* Then $A$ has two different eigenvalues in $\mathbb{F}_p$. Such a matrix is given by a set of two different eigenvalues and by the two different eigenlines. There are $\binom{p}{2}$ sets and $(p + 1)p$ ordered pairs of eigenlines. So there are $\frac{1}{2}p(p - 1) \cdot p(p + 1) = \frac{1}{2}p^2(p^2 - 1)$ matrices.

   *One line.* Then $A$ has one eigenvalue $\lambda$ in $\mathbb{F}_p$, and it is a double zero of the characteristic polynomial, since the other zero lies in $\mathbb{F}_p$, too. So $A - \lambda \ne 0$ has the square $0$. Its kernel and its image are the same line. There are $p$ values of $\lambda$, $p + 1$ lines, and $p - 1$ matrices $A - \lambda$ for each line. So there are $p(p + 1)(p - 1) = p(p^2 - 1)$ matrices.

   *Infinitely many.* These are the $p$ scalar matrices.

   *No line.* These are the other matrices. Their number is
$$ p^4 - \tfrac{1}{2}p^2(p^2 - 1) - p(p^2 - 1) - p = \tfrac{1}{2}p^2(p^2 - 2p + 1) = \tfrac{1}{2}p^2(p - 1)^2 . $$
   The shares are $\frac{p^2 - 1}{2p^2}$ for two lines, $\frac{(p - 1)^2}{2p^2}$ for none, $\frac{p^2 - 1}{p^3}$ for one and $\frac{1}{p^3}$ for infinitely many. For large $p$, two lines and no line are almost equally frequent, and the other cases are rare. The program finds these numbers for $p = 2, 3, 5, 7, 11$.
:::

::: solution exr:grsm-lean
After the function `m` is unfolded, the claim is an identity between polynomials in the eight entries, and `ring` proves it.

```lean
import Mathlib.Tactic.Ring

example {K : Type*} [CommRing K] (u v : Fin 4 → K) :
    let m := fun i j => u i * v j - u j * v i
    m 0 1 * m 2 3 - m 0 2 * m 1 3 + m 0 3 * m 1 2 = 0 := by
  intro m
  simp only [m]
  ring
```
:::
