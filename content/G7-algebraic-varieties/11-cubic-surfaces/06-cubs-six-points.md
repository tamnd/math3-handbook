---
title: Six points of the plane
---

## Five points of a quadric

We keep the two skew lines $l$ and $m$ of $S$, the coordinates of @sec:cubs-rational and the forms $P$ and $R$. The morphism $\varphi : S \to \mathbb{P}^1 \times \mathbb{P}^1$ sends each transversal $n_i$ of $l$ and $m$ to one point $q_i$. Nothing else is contracted.

::: proposition prop:cubs-contraction (The map to the quadric is a blow-up) {lean="none: Mathlib has no blow-up of P^1 x P^1 at points, so the map from the cubic surface to the quadric has no statement there"}
1. The points $q_1, \dots, q_5$ are the common zeros of $P$ and $R$. Two of them never have the same first component or the same second component.
2. Near each $q_i$, in affine coordinates of the two factors, $P$ and $R$ are local parameters at $q_i$.
3. $\varphi$ is the blow-up of $\mathbb{P}^1 \times \mathbb{P}^1$ at $q_1, \dots, q_5$, with the exceptional curves $n_1, \dots, n_5$.
:::

::: proof
*Part 1.* Let $q$ be a common zero. By @eq:cubs-third-point the line of $q$ lies in $S$. It meets $l$ and $m$, so it is one of the $n_i$. Conversely, $F$ is $0$ on the line $n_i$, so $P$ and $R$ are $0$ at $q_i$. If $q_i$ and $q_j$ have the same first component, then $n_i$ and $n_j$ meet $l$ in the same point. This contradicts @prop:cubs-transversals. The second component is similar.

*Part 2.* By an exchange of $x$ with $y$ and of $z$ with $w$ we may take $q_i = ([1 : y_0], [1 : w_0])$. Let
$$ \hat{P}(y, w) = P(1, y, 1, w) = P_1(1, y) + wP_2(1, y) , \qquad \hat{R}(y, w) = R(1, y, 1, w) . $$
Since $P_1(1, y_0) + w_0P_2(1, y_0) = 0$ and $P_1$, $P_2$ have no common zero, $\partial \hat{P}/\partial w = P_2(1, y_0) \ne 0$ at $q_i$. So the linear part of $\hat{P}$ at $q_i$ is not $0$. The same holds for $\hat{R}$. Suppose that the two linear parts are dependent. Then $\sigma\hat{P} + \tau\hat{R}$ has no linear part at $q_i$ for some $\sigma, \tau \ne 0$. In
$$ F(\sigma, \sigma y, \tau, \tau w) = \sigma\tau(\sigma\hat{P} + \tau\hat{R}) $$ {#eq:cubs-chart}
we take the derivatives by $y$ and $w$, and then those by $\sigma$ and $\tau$. All four are $0$ at this point. So all derivatives of $F$ are $0$ at $[\sigma : \sigma y_0 : \tau : \tau w_0]$. This is impossible, since $F$ is smooth.

*Part 3.* Let $U = \mathbb{A}^2$ be the chart with the coordinates $y, w$, and let
$$ T = \{ (q, [\sigma : \tau]) \in U \times \mathbb{P}^1 : \sigma\hat{P}(q) + \tau\hat{R}(q) = 0 \} . $$
We claim that $\varphi^{-1}(U)$ is isomorphic to $T$ over $U$. By @eq:cubs-chart there is a morphism $T \to S$, $(y, w, [\sigma : \tau]) \mapsto [\sigma : \sigma y : \tau : \tau w]$. In the other direction we send $p = [x : y : z : w]$ to $(\varphi(p), [x : z])$. This is defined on $\varphi^{-1}(U)$: on $l$ we have $x \ne 0$, on $m$ we have $z \ne 0$, and elsewhere both are not $0$. It maps into $T$ and is a right inverse of the first map, since both claims are closed conditions that hold outside $l$ and $m$. It remains to see that a point $(q, [\sigma : \tau])$ of $T$ comes back to itself. For $\sigma, \tau \ne 0$ this is clear from the formulas. For $\tau = 0$ we have $\hat{P}(q) = 0$, so $P_1(1, y) = -wP_2(1, y)$ and $P_2(1, y) \ne 0$. The image is the point $[1 : y : 0 : 0]$ of $l$, and $\varphi$ sends it to $([1 : y], [-P_2 : P_1]) = ([1 : y], [1 : w])$. The case $\sigma = 0$ is similar.

At points $q$ other than the $q_i$ the map $T \to U$ is an isomorphism with the inverse $q \mapsto (q, [\hat{R}(q) : -\hat{P}(q)])$. Near $q_i$ we use @prop:blw-local with the local parameters $s = \hat{P}$ and $t = -\hat{R}$. The set $sb = ta$ with $[a : b] = [\tau : \sigma]$ is $T$. So $T$ is there the blow-up of $q_i$. The four charts of this kind cover $\mathbb{P}^1 \times \mathbb{P}^1$.
:::

## From the quadric to the plane

::: definition def:cubs-general (Six points in general position)
We say that six different points of $\mathbb{P}^2$ are six **points in general position for cubics** if no three of them lie on a line and not all six lie on a conic.
:::

::: lean def:cubs-general
:::

@fig:cubs-six-points shows an example. The cubic forms in $u_0, u_1, u_2$ have $10$ coefficients. Each point gives one linear condition.

::: lemma lem:cubs-dimension (Cubics through six points) {lean="none: Mathlib does not count the conditions that six points in general position put on cubic forms, which needs the linear algebra of the space of cubic forms in three variables"}
Let $p_1, \dots, p_6$ be six points in general position for cubics. The cubic forms that vanish at all six points form a vector space $W$ of dimension $4$.
:::

::: proof
The conic through the five points $p_i$ with $i \ne j$ does not contain $p_j$ (@prop:pvar-five-points). Multiply its equation by a linear form that is not $0$ at $p_j$. The product is a cubic form that vanishes at the five points, but not at $p_j$. So none of the six conditions follows from the others, and $\dim W = 10 - 6 = 4$.
:::

A basis $G_0, \dots, G_3$ of $W$ gives a rational map $\mathbb{P}^2 \dashrightarrow \mathbb{P}^3$, $u \mapsto [G_0(u) : \dots : G_3(u)]$. Another basis changes it by a projective map of $\mathbb{P}^3$.

::: theorem thm:cubs-six-points (Cubic surfaces and six points) {lean="none: Mathlib has no blow-up of P^2 at six points and no rational maps given by cubics, so this theorem has no statement there"}
1. Let $S$ be a smooth cubic surface. There are six points of $\mathbb{P}^2$ in general position for cubics such that $S$ is isomorphic to the blow-up of $\mathbb{P}^2$ at these points. The rational map $\mathbb{P}^2 \dashrightarrow S$ is given by a basis of the space $W$ of the cubics through them.
2. Conversely let $p_1, \dots, p_6$ be six points in general position for cubics. Then a basis of $W$ defines an isomorphism from the blow-up of $\mathbb{P}^2$ at $p_1, \dots, p_6$ to a smooth cubic surface.
3. The $27$ lines are the images of three kinds of curves. There are the $6$ exceptional curves $a_i$ over $p_i$, and the strict transforms $c_{ij}$ of the $15$ lines through $p_i$ and $p_j$. And there are the strict transforms $b_j$ of the $6$ conics through the five points $p_i$ with $i \ne j$.
:::

::: proof
*Part 1, the six points.* We choose the coordinates such that $q_1 = ([0 : 1], [0 : 1])$. The birational map
$$ \chi : \mathbb{P}^2 \dashrightarrow \mathbb{P}^1 \times \mathbb{P}^1 , \qquad [u_0 : u_1 : u_2] \mapsto ([u_0 : u_1], [u_0 : u_2]) $$ {#eq:cubs-chi}
is not defined at $p_1 = [0 : 0 : 1]$ and $p_2 = [0 : 1 : 0]$. By @prop:blw-quadric with $[X : Y : Z] = [u_0 : u_2 : u_1]$ the blow-up of $\mathbb{P}^1 \times \mathbb{P}^1$ at $q_1$ is the blow-up of $\mathbb{P}^2$ at $p_1$ and $p_2$. The map $\chi$ is an isomorphism from the part $u_0 \ne 0$ to the part $x \ne 0$, $z \ne 0$. This part contains $q_2, \dots, q_5$, by part 1 of @prop:cubs-contraction. Let $p_3, \dots, p_6$ be the corresponding points of the plane. Then by @prop:cubs-contraction $S$ is the blow-up of $\mathbb{P}^2$ at $p_1, \dots, p_6$.

*Part 1, the equations.* Since $P$ and $R$ vanish at $q_1$, they have no terms $y^2w$ and $yw^2$. The other terms of $P(u_0, u_1, u_0, u_2)$ and $R(u_0, u_1, u_0, u_2)$ contain $u_0$. So
$$ P(u_0, u_1, u_0, u_2) = u_0C , \qquad R(u_0, u_1, u_0, u_2) = u_0D $$ {#eq:cubs-two-conics}
with forms $C$ and $D$ of degree $2$. We put $\chi$ into @eq:cubs-psi and divide by the common factor $u_0$. This gives
$$ \psi \circ \chi : \ [u_0 : u_1 : u_2] \mapsto [u_0D : u_1D : -u_0C : -u_2C] . $$ {#eq:cubs-four-cubics}
Substitution of $\chi$ changes the terms of $P$ and $R$ as follows, after division by $u_0$:
$$ \begin{array}{c|ccccc} P & x^2z & xyz & y^2z & x^2w & xyw \\ \hline C & u_0^2 & u_0u_1 & u_1^2 & u_0u_2 & u_1u_2 \end{array} \qquad \begin{array}{c|ccccc} R & xz^2 & xzw & xw^2 & yz^2 & yzw \\ \hline D & u_0^2 & u_0u_2 & u_2^2 & u_0u_1 & u_1u_2 \end{array} $$ {#eq:cubs-table}
There is no $u_2^2$ in $C$ and no $u_1^2$ in $D$, so $C(p_1) = 0$ and $D(p_2) = 0$. And $C$ and $D$ vanish at $p_3, \dots, p_6$. So the four cubics in @eq:cubs-four-cubics vanish at all six points. They are linearly independent, since $S$ does not lie in a plane.

*Part 1, no common factor.* Suppose that an irreducible form $g$ divides all four cubics. Then $g$ divides $C$ and $D$. By part 1 of @prop:cubs-contraction $C$ and $D$ have only finitely many common zeros with $u_0 \ne 0$. So $g = u_0$ up to a constant. Then by @eq:cubs-table there are no terms $xyw$ and $y^2z$ in $P$ and no terms $xw^2$ and $yzw$ in $R$. With $y = w = 1$ the forms $P$ and $R$ have no linear part at $q_1$. This contradicts part 2 of @prop:cubs-contraction.

*Part 1, general position.* Let $V$ be the space of the four cubics. Suppose that $C'$ is a line through three of the points, or that no three points are on a line and $C'$ is a conic through all six. In the second case $C'$ is irreducible. Let $u \in C'$ be a point, not one of the six, where not all forms of $V$ are $0$. There are infinitely many such points. The forms of $V$ that vanish at $u$ are a subspace $V_u$ of dimension $3$. Each of them has at least $3 \deg C' + 1$ common zeros with $C'$. So by Bézout's theorem (@thm:bzt-bezout) it is $0$ on $C'$. If $u'$ is another such point, then $V_u \subseteq V_{u'}$, and the two spaces are equal. So $u$ and $u'$ have the same image in $S$. But the map $S \to \mathbb{P}^2$ sends the image of $u$ back to $u$. This is a contradiction. So the six points are in general position for cubics. By @lem:cubs-dimension $V$ is the space $W$.

*Part 2, the equation.* We choose coordinates such that $p_1 = [0 : 0 : 1]$ and $p_2 = [0 : 1 : 0]$. Then $u_0 = 0$ is the line through $p_1$ and $p_2$, and $u_0 \ne 0$ at the other points. Let $C$ be the conic through all points but $p_2$, and $D$ the conic through all points but $p_1$. By @prop:pvar-five-points they exist and are irreducible. We have $C(p_2) \ne 0$ and $D(p_1) \ne 0$, because the six points are not on a conic. Since $C(p_1) = 0$ and $D(p_2) = 0$, we can read @eq:cubs-table from below to above. So there are forms $P$ and $R$ with @eq:cubs-two-conics. We put $F = P + R$ and claim that $F$ is smooth.

*Part 2, common zeros of $P$ and $R$.* We show that at each common zero $q$ in $\mathbb{P}^1 \times \mathbb{P}^1$ the linear parts of $P$ and $R$ are independent. If $x \ne 0$ and $z \ne 0$, then $q = \chi(u)$ with $u_0 = 1$, and near $q$ the functions $P$ and $R$ are the polynomials $C(1, u_1, u_2)$ and $D(1, u_1, u_2)$. The conics $C$ and $D$ have the four common points $p_3, \dots, p_6$. By @thm:bzt-bezout there are no others, and the intersection numbers are $1$. So the tangent lines are different (@prop:bzt-multiplicities). Now let $x = 0$. Then $P = \beta y^2z$, where $\beta$ is the coefficient of $u_1^2$ in $C$. It is $C(p_2) \ne 0$. So $z = 0$. In the same way $z = 0$ gives $x = 0$, since $D(p_1) \ne 0$. So the only other common zero is $q_1 = ([0 : 1], [0 : 1])$. For $y = w = 1$ the linear parts there are $\alpha x + \beta z$ and $\gamma x + \delta z$, and by @eq:cubs-table
$$ C(0, u_1, u_2) = u_1(\beta u_1 + \alpha u_2) , \qquad D(0, u_1, u_2) = u_2(\gamma u_2 + \delta u_1) . $$
If the linear parts are dependent, then $\alpha\delta = \beta\gamma$, and $[0 : -\alpha : \beta]$ is a common zero of $C$ and $D$. This is impossible, since $p_3, \dots, p_6$ are not on the line $u_0 = 0$.

*Part 2, $F$ is smooth.* Suppose that $F$ and its derivatives are $0$ at $p = [x : y : z : w]$. First let $p$ be a point of $l$, the line $z = w = 0$. Then $P_1$ and $P_2$ are $0$ at $[x : y]$, so $P = gB$ with a linear form $g$ in $x, y$ and a form $B$ of degree $1$ in $x, y$ and degree $1$ in $z, w$. In $u_0C = g(u_0, u_1) \, B(u_0, u_1, u_0, u_2)$ the irreducible form $C$ divides the second factor. So $C(p_2)$ is a multiple of $B(0, 1, 0, 0) = 0$, a contradiction. The case of the line $x = y = 0$ is the same with $R$, $D$ and $p_1$. Now let $p$ be outside these two lines. Then
$$ 0 = xF_x + yF_y = 2P + R , \qquad 0 = zF_z + wF_w = P + 2R , \qquad 0 = F = P + R $$
at $p$. So $P = R = 0$ at $p$, and $q = ([x : y], [z : w])$ is a common zero. We divide $p$ by a nonzero coordinate among $x$ and $y$, scale the other two and use @eq:cubs-chart. The derivatives of $F$ are $0$, so some $\sigma\hat{P} + \tau\hat{R}$ with $\sigma, \tau \ne 0$ has no linear part at $q$. This contradicts the step before.

*Part 2, the end.* So $S = V(F)$ is a smooth cubic surface, and $F = P + R$ as in @eq:cubs-pr. The point $q_1$ is a common zero of $P$ and $R$, and the others are $\chi(p_3), \dots, \chi(p_6)$. By the proof of part 1, $S$ is the blow-up of $\mathbb{P}^2$ at $p_1, \dots, p_6$, and the map to $S$ is given by a basis of $W$.

*Part 3.* In this construction $a_3, \dots, a_6$ are the transversals $n_2, \dots, n_5$, and $c_{12}$, the strict transform of $u_0 = 0$, is $n_1$. At a point of the conic $C = 0$ outside $D = 0$ the value of @eq:cubs-four-cubics lies on $z = w = 0$. So $b_2 = l$, and in the same way $b_1 = m$. All of these are lines of $S$. The space $W$ does not depend on the order of the points, and so $S$ does not depend on it up to a projective map. Hence with another order we see that all $a_i$, $b_j$ and $c_{ij}$ are lines. These are $6 + 6 + 15 = 27$ different curves, so they are all lines of $S$.
:::

::: figure fig:cubs-six-points {fig=g7-cubs-six-points width=0.85}
Six points in general position for cubics, here the corners of a regular pentagon and its centre. Left: the $15$ lines through two of the points. Right: the $6$ conics through five of them. On the blown-up plane these curves and the six exceptional curves become the $27$ lines of a cubic surface.
:::

A plane section of $S$ belongs to a cubic curve through the six points. For a tritangent plane this cubic consists of a line $c_{ij}$ and a conic, or of three lines.

::: check chk:cubs-six-points
1. Six points lie on a conic, no three on a line. Which curve does the map given by the cubics through them send to one point?
2. Let $u$ be a point outside the six points. Which condition on $u$ says that its image on $S$ lies on none of the $27$ lines?
3. Which cubic curve through the six points belongs to the three lines $a_1$, $b_2$ and $c_{12}$ in one plane?
:::
