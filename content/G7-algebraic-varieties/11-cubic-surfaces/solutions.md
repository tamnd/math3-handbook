---
title: Solutions
---

## Check yourself

::: answer chk:cubs-opening
1. The points are $[s : -s : t : -t]$, $[s : t : -s : -t]$ and $[s : t : -t : -s]$.
2. The lines $x + y = z + \omega'w = 0$ with $\omega'^3 = 1$. These are three lines in the plane $x + y = 0$. A line of another pairing does not contain the point: for example $x + \omega z = 0$ and $y + \omega'w = 0$ are not true there.
3. In characteristic $3$ we have $x^3 + y^3 + z^3 + w^3 = (x + y + z + w)^3$. The surface is a plane and contains infinitely many lines.
:::

::: answer chk:cubs-points
1. No. The derivatives $yz$, $xz$, $xy$ and $-3w^2$ are all $0$ at $p$. The lines of the surface through $p$ are $x = w = 0$ and $y = w = 0$. Indeed let $[a : b : c : d] \ne p$ be a point of such a line. Then $ab(c + s) = d^3$ for all $s \in k$, so $ab = 0$ and $d = 0$.
2. At the three common points of two of the lines. By @prop:cubs-plane-sections these are the singular points of the section: a point on only one of the three lines is not singular.
3. If $H$ is the tangent plane at infinitely many points, then $F_H$ has infinitely many singular points. But $F_H$ has no multiple factor, so it has only finitely many singular points (@prop:pcrv-finite-singular).
:::

::: answer chk:cubs-planes
1. For $\lambda = 0$ and $\mu = 0$. At the points of $l$, where $s = 0$, the residual conic has the equation $\lambda x^2 + \mu z^2 = 0$. For $\lambda\mu \ne 0$ these are two points, so the two other lines meet $l$ in different points. For $\mu = 0$ both lines meet $l$ in the point $x = 0$, and for $\lambda = 0$ in the point $z = 0$.
2. The planes through the line are $x = \lambda s$, $w = \mu s$ with the coordinates $y, z, s$. The section is $s(\lambda yz - \mu^3s^2)$. So $b = \lambda$, $f = -\mu^3$ and $\Delta = -fb^2 = \lambda^2\mu^3$. There are only two zeros, both multiple, for the planes $x = 0$ and $w = 0$. So @thm:cubs-five-planes is not true for this singular surface.
3. No. The section would have a multiple factor, against @prop:cubs-plane-sections.
:::

::: answer chk:cubs-theorem
1. In several places. There are five tritangent planes through a line, because the zeros of $\Delta$ are simple. No section has a multiple factor, so a tritangent plane has three different lines. And the lines of $S$ through a point lie in one plane.
2. If a line lies on $S$, then the complex conjugate line does, too. So the lines that are not real come in pairs, and their number is even. Since $27$ is odd, the number of the real lines is odd.
3. Let $l_3$ be the third line in the plane $H$ of $l_1$ and $l_2$. Each line outside $H$ meets exactly one of the three lines. So the lines that meet neither $l_1$ nor $l_2$ are the $8$ lines outside $H$ that meet $l_3$.
:::

::: answer chk:cubs-rational
1. The five transversals $n_1, \dots, n_5$. If $\varphi$ is constant on a curve, then its points outside $l$ and $m$ lie on one line that meets $l$ and $m$. So the curve is this line. The curves $l$ and $m$ are not contracted, since one component of $\varphi$ is the coordinate on them.
2. For $q = ([x : y], [z : w])$ it is the point $[xR : yR : 0 : 0] = [x : y : 0 : 0]$ of $l$.
3. Ten lines meet $l$, ten meet $m$, and five meet both. So $15$ lines meet at least one of them, and $27 - 2 - 15 = 10$ meet neither.
:::

::: answer chk:cubs-six-points
1. The conic $C$ itself. A cubic form of $W$ that is $0$ at one more point of $C$ is $0$ on $C$. As in the proof of part 1 of the theorem, all points of $C$ then have the same image.
2. The point $u$ is on none of the $15$ lines through two of the points and on none of the $6$ conics.
3. The cubic is the union of the conic through all points but $p_2$ and of the line through $p_1$ and $p_2$. It has a double point at $p_1$, and this is the reason that the line $a_1$ belongs to the section.
:::

::: answer chk:cubs-configuration
1. $a_1$ and $a_2$ are skew, so there are five lines: $b_3$, $b_4$, $b_5$, $b_6$ and $c_{12}$.
2. It is $c_{56}$, the only line that meets both.
3. The group joins all $27$ lines, so $51840/27 = 1920$ symmetries fix $a_6$.
:::

::: answer chk:cubs-real
1. The $15$ lines of the first kind. For the others $\rho = (-1 \pm \sqrt{5})/2$. If such a line had equations with rational coefficients, then it would contain a rational point with $x_i \ne 0$ for some $i$, and $\rho = (x_{i - 1} + x_{i + 1})/x_i$ would be rational.
2. Six. The points have the coordinates $1$ and $-\omega$ at two places and $0$ at the others, and $\omega = 1$ is the only real choice. So there is one for each pair of coordinates.
3. In the plane $x + y + z + w = 0$.
:::

::: answer chk:cubs-computing
1. The form $xy(x + y)$ is not $0$, but it is $0$ at all three points over $\mathbb{F}_2$ of the line $z = w = 0$. A form of degree $3$ can have three zeros on a line.
2. The formula gives $13^2 + 7 \cdot 13 + 1 = 261$.
3. Over $\mathbb{F}_7$ the surface has only $15$ lines, and the proposition needs all $27$.
:::

## Exercises

::: solution exr:cubs-triple-plane
The derivatives are $yz$, $xz$, $xy$ and $-3w^2$. They are all $0$ exactly when $w = 0$ and two of $x, y, z$ are $0$. So the singular points are $[1 : 0 : 0 : 0]$, $[0 : 1 : 0 : 0]$ and $[0 : 0 : 1 : 0]$.

In the plane $z = cw$ we have the coordinates $x, y, w$ and the section $cxyw - w^3 = w(cxy - w^2)$. For $c \ne 0$ the conic is irreducible, and there is no multiple factor. For $c = 0$ the section is $-w^3$.

In the plane $z = cx$ the section is $cx^2y - w^3$. For $c \ne 0$ it is irreducible, because it has degree $1$ in $y$ and its two coefficients $cx^2$ and $-w^3$ have no common factor. For $c = 0$ it is again $-w^3$. So only the plane $z = 0$ gives a multiple factor. A smooth cubic surface has no such plane by @prop:cubs-plane-sections.
:::

::: solution exr:cubs-clebsch-line
By @prop:cubs-clebsch the surface contains the lines with $x_0 + x_1 = 0$, where two of $x_2, x_3, x_4$ have the sum $0$ and the third one is $0$. These are
$$ x_0 + x_1 = x_2 + x_3 = x_4 = 0 , \quad x_0 + x_1 = x_2 + x_4 = x_3 = 0 , \quad x_0 + x_1 = x_3 + x_4 = x_2 = 0 . $$
All three contain the point $[1 : -1 : 0 : 0 : 0]$. By @prop:cubs-three-lines at most three lines of a smooth cubic surface pass through one point, so there are no more.
:::

::: solution exr:cubs-ten
The lines that meet $a_1$ are $b_2, \dots, b_6$ and $c_{12}, \dots, c_{16}$. The lines $b_j$ and $c_{1j}$ meet, so the five planes contain $a_1, b_j, c_{1j}$ for $j = 2, \dots, 6$.

The lines that meet $c_{12}$ are $a_1, a_2, b_1, b_2$ and the six $c_{ij}$ with $i, j \in \{3, 4, 5, 6\}$. The planes contain $c_{12}$ and one of the pairs
$$ a_1, b_2 \qquad a_2, b_1 \qquad c_{34}, c_{56} \qquad c_{35}, c_{46} \qquad c_{36}, c_{45} . $$
:::

::: solution exr:cubs-fermat-tritangent
*First kind.* Let $x_i$ and $x_j$ be two of the four coordinates and $x_m, x_n$ the other two. Let $\omega^3 = 1$. In the plane $x_i + \omega x_j = 0$ we have $x_i^3 + x_j^3 = 0$, so the section is $x_m^3 + x_n^3 = \prod_\eta (x_m + \eta x_n)$ with $\eta^3 = 1$. These are three lines, and all of them contain the point with $x_m = x_n = 0$. There are $6 \cdot 3 = 18$ such planes.

*Second kind.* Consider first the plane $x + y + z + w = 0$. We put $w = -(x + y + z)$. Then
$$ x^3 + y^3 + z^3 - (x + y + z)^3 = -3(x + y)(y + z)(z + x) . $$
The lines are $x + y = z + w = 0$, $y + z = x + w = 0$ and $z + x = y + w = 0$. A common point satisfies $x + y = y + z = z + x = 0$, so $x = z = -y$ and $2x = 0$. Since $\operatorname{char} k \ne 2$, there is no common point, and the lines form a triangle.

The multiplications of $y$, $z$, $w$ by cube roots of $1$ send the surface to itself. So the planes $x + \omega_1y + \omega_2z + \omega_3w = 0$ with $\omega_i^3 = 1$ are tritangent planes, too, and their lines form a triangle. There are $3^3 = 27$ such planes.

*No others.* The planes in the two lists are different, and $18 + 27 = 45$. By @prop:cubs-numbers these are all. So the three lines pass through one point exactly in the $18$ planes of the first kind.
:::

::: solution exr:cubs-triple-cover
*Part 1.* The derivatives of $w^3 - f$ are $3w^2$ and $-f_x$, $-f_y$, $-f_z$. At a common zero of them and of $w^3 - f$ we have $w = 0$, so $f$ and its derivatives are $0$ at $(x, y, z)$. Since $f$ is smooth, $x = y = z = 0$, too. So there is no singular point.

*Part 2.* We choose coordinates of the plane such that $t$ is $y = 0$ and $p$ is $x = 0$ on $t$. The form $f$ on $t$ has degree $3$ and a zero of order $3$ at $p$, so it is $cx^3$. We have $c \ne 0$: otherwise $y$ divides $f$, and a smooth form of degree $3$ is irreducible, because the common points of two factors are singular. The plane through $t$ and $[0 : 0 : 0 : 1]$ is $y = 0$, and the section is $w^3 - cx^3$. It is a product of three different linear forms in $x$ and $w$, all $0$ at $p$. So the plane contains three lines through $p$.

*Part 3.* Let $L$ be a line on the surface. It does not contain the point $e = [0 : 0 : 0 : 1]$, since $e$ is not on the surface. So the projection from $e$ sends $L$ to a line $t$ of the plane, and $w$ is a linear form $g$ on $t$ with $g^3 = f$ on $t$. We have $g \ne 0$, because $f$ is irreducible. So $f$ on $t$ has a zero of order $3$ at the zero of $g$, and $t$ is a flex tangent. Conversely, by part 2 there are exactly three lines of the surface over each flex tangent, the solutions $g$ of $g^3 = f$ on $t$. By @thm:cubs-27 there are $27/3 = 9$ flex tangents.
:::

::: solution exr:cubs-third-line
Let $H$ be the plane that $l$ and $m$ span. By @prop:cubs-plane-sections the section $S \cap H$ consists of three different lines, and two of them are $l$ and $m$. The third one is $n$. A tritangent plane that contains $l$ and $m$ is $H$, so $n$ is unique.

The third line meets both others. By @prop:cubs-meeting the line $c_{12}$ is the only line that meets $a_1$ and $b_2$. For $a_1, c_{12}$ it is $b_2$, and for $c_{14}, c_{26}$ it is $c_{35}$.

Let $m'$ be a line of $S$ that meets neither $l$ nor $m$. Then $m'$ does not lie in $H$. It meets $H$ in a point of $S \cap H = l \cup m \cup n$. This point is not on $l$ or $m$, so it is on $n$.
:::

::: solution exr:cubs-skew-pairs
By @prop:cubs-meeting the skew pairs are the following.

- $a_i, a_j$ and $b_i, b_j$: $15 + 15 = 30$ pairs.
- $a_i, b_i$: $6$ pairs.
- $a_i, c_{jk}$ with $i \notin \{j, k\}$: $6 \cdot 10 = 60$ pairs, and the same number for $b_i, c_{jk}$. Together $120$.
- $c_{ij}, c_{ik}$ with three different numbers: a number $i$ and two others from the remaining five give $6 \cdot 10 = 60$ pairs.

The sum is $30 + 6 + 120 + 60 = 216$.

The line $c_{12}$ is a transversal of the skew pairs among the ten lines that meet it. These ten lines form five pairs, by @thm:cubs-five-planes, and lines of different pairs are skew. So there are $\binom{10}{2} - 5 = 40$ skew pairs. This agrees with a count of all incidences: $216 \cdot 5 = 1080 = 27 \cdot 40$.
:::

::: solution exr:cubs-forty-five
*Part 1.* The three lines of a tritangent plane meet each other. The lines $a_i$ are skew to each other, and so are the $b_j$. So a plane contains at most one of each. If it contains $a_i$, the two others are $b_j$ and $c_{ij}$, by @exr:cubs-ten. These are $6 \cdot 5 = 30$ planes with $i \ne j$, and they contain all planes with a line $b_j$. The other planes contain three lines $c_{ij}, c_{kl}, c_{mn}$ that meet each other. So $i, j, k, l, m, n$ are the six numbers in some order, and there are $5 \cdot 3 = 15$ ways to split them into three pairs. The sum is $45$.

*Part 2.* Let $l$ be a line of $S$ in $H$. It is not in $H'$: the lines of $S$ in $H'$ are three lines, and none of them is in $H$. In the proof of @thm:cubs-27 we saw that a line of $S$ outside $H'$ meets exactly one of the three lines of $S$ in $H'$.
:::

::: solution exr:cubs-cayley-lines
The equation $xyz + xyw + xzw + yzw = 0$ is $xy(z + w) = -zw(x + y)$. The nine lines of @ex:cubs-cayley lie on the surface: on an edge such as $x = y = 0$ each term is $0$, and on $x + y = z + w = 0$ both sides are $0$. The other lines come from permutations of the coordinates.

Let $L$ be any line on the surface. The coordinates are linear forms $x, y, z, w$ in two variables on $L$ that span the space of linear forms.

*First case: a coordinate is $0$ on $L$.* Say $x = 0$. Then $yzw = 0$ on $L$, so one more coordinate is $0$, and $L$ is an edge.

*Second case: no coordinate is $0$ on $L$, but $x + y = 0$.* Then $xy(z + w) = 0$, so $z + w = 0$, and $L$ is one of the nine lines. The same holds for the other pairs.

*Third case: no coordinate and no sum of two coordinates is $0$ on $L$.* Then both sides of $xy(z + w) = -zw(x + y)$ are not $0$, and we compare the linear factors up to constants. Suppose first that $x$ is not proportional to $z$ or $w$. Then $x$ is proportional to $x + y$, so $y = cx$ with a constant $c$. The equation becomes $cx^2(z + w) = -(1 + c)zwx$, and so $cx(z + w) = -(1 + c)zw$. Then $x$ divides $zw$, a contradiction. So each coordinate is proportional to another one of the other side: $x$ is proportional to $z$ or to $w$. The same argument with the pairs $x, z$ and $y, w$ on the two sides shows that $x$ is proportional to $y$ or to $w$. With the pairs $x, w$ and $y, z$ it is proportional to $y$ or to $z$. So $x$ is proportional to at least two of the three other coordinates. The same holds for each coordinate. So at least three coordinates, with $x$, are proportional to each other. The fourth one is proportional to two of the others, and so to all. This contradicts that they span a space of dimension $2$.

So there are exactly nine lines.
:::

::: solution exr:cubs-three-lines
Let $H = \mathbb{T}_pS$. All lines of $S$ through $p$ lie in $H$, by part 1 of the proposition.

Suppose that three lines of $S$ pass through $p$. Then their equations are three different linear factors of $F_H$. Since $F_H \ne 0$ has degree $3$, it is the product of these three forms up to a constant. All three are $0$ at $p$, so the multiplicity of $F_H$ at $p$ is $3$. The set $S \cap H$ is the union of the three lines.

Conversely let $F_H$ have multiplicity $3$ at $p$. We choose the coordinates of $H$ such that $p = [0 : 0 : 1]$. Then $F_H(x, y, 1)$ has no terms of degree less than $3$. So $F_H$ is a form of degree $3$ in $x$ and $y$ only. By @prop:pvar-line-hypersurface it is a product of three linear forms in $x$ and $y$. By @prop:cubs-plane-sections they are not proportional to each other. They give three different lines of $S$ through $p$.
:::

::: solution exr:cubs-multiple-root
*Part 1.* We choose the coordinates such that $l$ is $z = w = 0$ and $p = [0 : 0 : 1 : 0]$. This is possible, since $p \notin l$. In the notation of @eq:cubs-sorted the plane through $l$ and $p$ is $w = 0$, with $[\lambda : \mu] = [1 : 0]$. A form of degree $3$ is singular at $p$ exactly when it has no term with $z^3$ or $z^2$. So $d$ and $e$ have no term $z^2$, and $f$ has no term $z^3$ and no term $z^2w$. That is,
$$ w \mid d , \qquad w \mid e , \qquad w^2 \mid f . $$
Hence $\mu^2$ divides each of the five terms $4acf$, $bde$, $-ae^2$, $-cd^2$ and $-fb^2$ of $\Delta$. So $\Delta = 0$, or $[1 : 0]$ is a zero of multiplicity at least $2$.

*Part 2.* We write the equation as $xy(z + w) + zw(x + y) = 0$ and use $u = x + y$ and $v = z + w$ in place of $y$ and $w$. Then $xy = xu - x^2$ and $zw = zv - z^2$. For $u = \lambda s$ and $v = \mu s$ the equation is
$$ s \, \big( \mu(\lambda xs - x^2) + \lambda(\mu zs - z^2) \big) = 0 . $$
So the residual conic has $a = -\mu$, $b = 0$, $c = -\lambda$, $d = \lambda\mu$, $e = \lambda\mu$ and $f = 0$. This gives
$$ \Delta = -ae^2 - cd^2 = \lambda^2\mu^3 + \lambda^3\mu^2 = \lambda^2\mu^2(\lambda + \mu) . $$
The double zeros are the planes $\lambda = 0$, that is $x + y = 0$, and $z + w = 0$. Each of them contains two of the four singular points. The simple zero is the plane $x + y + z + w = 0$, which contains no singular point.

*Part 3.* Let $F = x^2z + w^3$. The surface is a cone over a cubic curve with the vertex $[0 : 1 : 0 : 0]$, and it contains the line $z = w = 0$. The point $[0 : 0 : 1 : 0]$ is singular and not on the line. In @eq:cubs-sorted we have $a = z$, $f = w^3$ and $b = c = d = e = 0$. So each term of $\Delta$ is $0$. Indeed each form $\lambda x^2 + \mu^3s^2$ is a product of two linear forms in $x$ and $s$, so the residual conic consists of lines through the vertex.
:::

::: solution exr:cubs-seventy-two
By @prop:cubs-meeting the following sets are sixes.

- $\{a_1, \dots, a_6\}$, with six lines $a_i$.
- $\{b_1, \dots, b_6\}$, with no line $a_i$.
- $\{a_i, b_i, c_{jm} : m \ne i, j\}$ for two numbers $i \ne j$, for example $\{a_1, b_1, c_{23}, c_{24}, c_{25}, c_{26}\}$. These are $30$ sixes with one line $a_i$. Indeed $a_i$ and $b_i$ are skew to $c_{jm}$, because $i \notin \{j, m\}$. The lines $c_{jm}$ share the number $j$.
- $\{a_i, a_j, a_m, c_{np}, c_{nq}, c_{pq}\}$, where $\{i, j, m\}$ and $\{n, p, q\}$ are the two parts of $\{1, \dots, 6\}$. These are $20$ sixes with three lines $a_i$.
- $\{b_i, b_j, b_m, c_{np}, c_{nq}, c_{pq}\}$ in the same way. These are $20$ sixes with no line $a_i$.

The sum is $1 + 1 + 30 + 20 + 20 = 72$. By @thm:cubs-group these are all. So one six has six lines $a_i$, $20$ have three, $30$ have one, and $21$ have none.

Each six determines its double-six. We find them with @prop:cubs-meeting.

- The rows $a_1, \dots, a_6$ and $b_1, \dots, b_6$ give $1$ double-six.
- For $i \ne j$ let $m, n, p, q$ be the other numbers. The rows
$$ \begin{array}{cccccc} a_i & b_i & c_{jm} & c_{jn} & c_{jp} & c_{jq} \\ a_j & b_j & c_{im} & c_{in} & c_{ip} & c_{iq} \end{array} $$
form a double-six. The exchange of $i$ and $j$ exchanges the rows, so these are $30/2 = 15$.
- For each of the $20$ parts $\{i, j, m\}$ the rows
$$ \begin{array}{cccccc} a_i & a_j & a_m & c_{np} & c_{nq} & c_{pq} \\ c_{jm} & c_{im} & c_{ij} & b_q & b_p & b_n \end{array} $$
form a double-six.

The sum is $1 + 15 + 20 = 36$.
:::

::: solution exr:cubs-four-parameters
*Part 1.* A projective map $T$ with $T(S) = S$ permutes the $27$ lines. There are only finitely many permutations. So it is enough to show that $T$ is the identity if $T$ sends each of the $27$ lines to itself.

Let $l = b_2$ and $m = b_1$ be the skew lines, with the equations $z = w = 0$ and $x = y = 0$. The five transversals of $l$ and $m$ lie in different tritangent planes through $l$, by the proof of @prop:cubs-transversals. So they meet $l$ in five different points by part 3 of @thm:cubs-five-planes. The map $T$ fixes these points, and so it fixes all points of $l$. The same holds for $m$. So $T$ is given by a diagonal matrix with the entries $\alpha, \alpha, \beta, \beta$.

The line $c_{12}$ is one of the transversals, and it also meets $c_{34}$. The line $c_{34}$ does not meet $b_1$ or $b_2$. So the common point of $c_{12}$ and $c_{34}$ is a point $[v + v']$ with $v \ne 0$ on $l$ and $v' \ne 0$ on $m$. The map $T$ fixes it, so $\alpha = \beta$. Hence $T$ is the identity.

*Part 2.* The projective maps are the points $[A]$ of the open set $\det A \ne 0$ in $\mathbb{P}^{15}$. This is an irreducible variety of dimension $15$. The surface $S = V(F)$ goes to the surface with the equation $F(A^*v) = 0$, where $A^*$ is the adjugate matrix, a multiple of $A^{-1}$ with polynomial entries. So we have a morphism from this variety to $\mathbb{P}^{19}$. Let $Y$ be the closure of its image. It is irreducible. Two maps have the same image exactly when they differ by a map that sends $S$ to itself. By part 1 each fibre is finite. So @thm:vdim-fibres gives $\dim Y = 15$.

*Part 3.* Six points of the plane depend on $6 \cdot 2 = 12$ parameters. A projective map of the plane depends on $8$ parameters. It does not change the surface up to projective maps of $\mathbb{P}^3$, because it only changes the coordinates of the cubics. By @prop:pvar-frames we can move the first four points to $[1 : 0 : 0]$, $[0 : 1 : 0]$, $[0 : 0 : 1]$ and $[1 : 1 : 1]$. Then only the $4 = 12 - 8$ coordinates of $p_5$ and $p_6$ are free. Up to projective maps of $\mathbb{P}^3$, a surface comes from only finitely many of these pairs $p_5, p_6$. Indeed there are $51840$ ordered sixes, and each one gives the points up to a projective map of the plane. So the parameters are not superfluous, and the number is again $4$.
:::

::: solution exr:cubs-fermat-group
A multiplication of the four coordinates by cube roots of $1$ does not change $x^3 + y^3 + z^3 + w^3$, and a permutation does not change it either. There are $3^4$ multiplications, and two of them are the same projective map exactly when they differ by a common factor. So they give $27$ projective maps, and these form a group $D$. The permutations give $24$ maps. Each permutation $\sigma$ satisfies $\sigma D\sigma^{-1} = D$, and only the identity is a permutation and in $D$. So the products form a group with $27 \cdot 24 = 648$ elements.

The line $x + \omega y = z + \omega'w = 0$ comes from $x + y = z + w = 0$ by a multiplication of $y$ and $w$ by cube roots of $1$. The permutations join the three pairings of the coordinates. So the group joins all $27$ lines.

The group acts on the set of the lines, and all lines form one orbit. So the elements that fix a given line form a subgroup with $648/27 = 24$ elements.
:::

::: solution exr:cubs-real-lines
*Part 1.* The lines that are not real form pairs, so their number is even. Since $27$ is odd, there is a real line. A line that is equal to its conjugate line has real equations.

*Part 2.* A real plane whose two other lines are not exchanged contains two real lines, and there are $5 - 2t - n$ such planes. The two lines other than $l$ in the other planes are not real. So $2(5 - 2t - n)$ real lines meet $l$.

*Part 3.* By @thm:cubs-group the symmetries join all lines, so we can take $l = a_6$. The five planes $H_j$ through $a_6$ contain the lines $b_j$ and $c_{j6}$ for $j \le 5$. For a line $m$ that does not meet $a_6$ let $J(m)$ be the set of the numbers $j \le 5$ such that $m$ meets $c_{j6}$. It meets $b_j$ for the other $j$. By @prop:cubs-meeting we have
$$ J(a_i) = \{i\} , \qquad J(c_{ij}) = \{1, \dots, 5\} \setminus \{i, j\} , \qquad J(b_6) = \{1, \dots, 5\} . $$
So the sets $J(m)$ are the $5 + 10 + 1 = 16$ subsets of $\{1, \dots, 5\}$ with an odd number of elements, each one once. Two odd subsets differ in an even number of places. All subsets that differ from a given odd one in an even number of places are odd, so they all occur.

*Part 4.* We name the other lines $l_i, l_i'$ in the planes $H_i$ such that $\tau$ sends $l_i$ to $l_j$ and $l_i'$ to $l_j'$ if it exchanges $H_i$ and $H_j$. This is possible, since $\tau^2 = 1$. A line $m$ that does not meet $l$ gives the set of the $i$ such that $m$ meets $l_i'$. By part 3 the $16$ sets have all an even number of elements, or all an odd number. The map $\tau$ changes the choice in the $n$ planes whose lines it exchanges, and besides this it only permutes the planes. It sends the $16$ sets to each other, so $n$ is even.

A line $m$ is real exactly when its set does not change. This never happens if $n > 0$. Let $n = 0$. Then the set of a real line contains both or none of two exchanged planes, and it is free on the $5 - 2t \ge 1$ real planes. These are $2^t \cdot 2^{5 - 2t} = 2^{5 - t}$ sets. Because at least one plane is free, half of them have the correct parity. So the number of the real lines is
$$ 1 + 2(5 - 2t) + 2^{4 - t} \quad \text{for } n = 0 , \qquad 1 + 2(5 - 2t - n) \quad \text{for } n > 0 . $$
For $n = 0$ and $t = 0, 1, 2$ this is $27$, $15$, $7$. For $n = 2$ and $t = 0, 1$ it is $7$ and $3$. For $n = 4$ and $t = 0$ it is $3$. No other values are possible, since $2t + n \le 5$ and $n$ is even.
:::

::: solution exr:cubs-monodromy
*Part 1.* The proof of @thm:cubs-six-points gives for each choice of two skew lines, of one of their transversals and of an order of the four others a map $S \to \mathbb{P}^2$ and an ordered six $(a_1, \dots, a_6)$. The choice can be found again from the six: the two skew lines are $b_2$ and $b_1$, the transversal is $c_{12}$, and the four others are $a_3, \dots, a_6$. So the $27 \cdot 16 \cdot 5 \cdot 24 = 51840$ choices give different ordered sixes. By @thm:cubs-group there are only $51840$ ordered sixes, so each one occurs.

*Part 2.* The cubics through the six points are the solutions of six linear equations for ten coefficients. For points in $V$ these equations have rank $6$ by @lem:cubs-dimension. Let $V'$ be the open subset of $V$ where a given minor of size $6$ and one given coordinate of each point are not $0$. We set these six coordinates to $1$. Here Cramer's rule gives a basis of the solutions. After multiplication by the minor its coefficients are polynomials in the coordinates of the points. The matrices in $\mathrm{GL}_4(k)$ change this basis into all bases of the space. So the pairs in $V' \times \mathrm{GL}_4(k)$ give all surfaces that come from points of $V'$, in all coordinates, with their ordered sixes. By part 1 the images of the sets $V' \times \mathrm{GL}_4(k)$ cover $M$. Each $V'$ is an open subset of $(\mathbb{P}^2)^6$, so it is irreducible, and the product with the open subset $\mathrm{GL}_4(k)$ of $\mathbb{A}^{16}$ is irreducible, too. Each two nonempty sets $V'$ have a common point, because $V$ is irreducible.

*Part 3.* Let $U$ be the set of the smooth complex cubic surfaces. We show first that the $27$ lines move continuously with the surface.

Let smooth surfaces $S_n$ converge to a smooth surface $S$. The lines of $\mathbb{P}^3$ form the projective variety $\mathrm{Gr}(2, 4)$, which is compact. So on a subsequence the $27$ lines of $S_n$ converge, and the limits are lines of $S$. We claim that the limits are different. Suppose that two lines $l_n \ne l_n'$ of $S_n$ have the same limit $l$. We pass to a subsequence where $l_n$ and $l_n'$ always meet or are always skew.

- *They meet.* Then a limit of their planes cuts $S$ in a cubic that contains $l$ twice, against @prop:cubs-plane-sections.
- *They are skew.* By @prop:cubs-transversals there is a line $m_n$ of $S_n$ that meets both. On a subsequence it has a limit $m$, and $m \ne l$ by the first case. The plane of $m_n$ and $l_n$ and the plane of $m_n$ and $l_n'$ are different, and both converge to the plane of $m$ and $l$. So the form $\Delta$ for the line $m$ of $S$ is $0$ or has a multiple zero, against @thm:cubs-five-planes.

Hence the limits are all $27$ lines of $S$. So the lines move continuously with the surface, and near a given surface they can be named without a conflict.

So $M \to U$ is a covering whose fibres are the sets of the $51840$ ordered sixes. The lines $b_j$ and $c_{ij}$ are spanned by the images of two points of the conics and lines of @thm:cubs-six-points. So they depend continuously on the points and the basis, and so do the lines $a_i$, since $a_i$ is the third line in the plane of $b_j$ and $c_{ij}$. Hence the maps $V' \times \mathrm{GL}_4(\mathbb{C}) \to M$ of part 2 are continuous. By the fact in the exercise the sets $V' \times \mathrm{GL}_4(\mathbb{C})$ are connected, and so are their images. Each two of the images have a common point, so $M$ is connected. A connected covering of an open set of a projective space is connected by paths.

Let $\sigma$ be a symmetry of the lines of $S$. A path in $M$ joins $(S; a_1, \dots, a_6)$ to $(S; \sigma(a_1), \dots, \sigma(a_6))$. Its image in $U$ is a closed path. Lines that meet stay lines that meet along the path, so the path gives a symmetry. This symmetry and $\sigma$ agree on $a_1, \dots, a_6$. By part 2 of @thm:cubs-group they are equal.
:::

::: solution exr:cubs-random
Suppose that $F$ is not smooth. Then there is a point $p$ over the algebraic closure where the four derivatives are $0$. All products with the derivatives are $0$ at $p$. But some power $x_i^5$ is not $0$ at $p$, so the products do not span the forms of degree $5$. This space has dimension $\binom{8}{3} = 56$. The four derivatives and the $20$ monomials of degree $3$ give $80$ products, and we compute the rank of a matrix with $80$ rows and $56$ columns over $\mathbb{F}_7$. The rank is the same over the algebraic closure. The converse is also true, by a theorem of Macaulay, but we do not need it here.

The program takes the $20$ coefficients at random. In one run with a fixed seed $221$ forms did not pass the test before $1000$ forms passed it. The numbers of lines of these $1000$ surfaces were as follows.

| Lines | $0$ | $1$ | $2$ | $3$ | $5$ | $7$ | $9$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Surfaces | $447$ | $318$ | $109$ | $87$ | $35$ | $1$ | $3$ |

The mean value is $1006/1000 \approx 1$. This is what one expects. The map $c \mapsto c^7$ gives a symmetry of the $27$ lines, and the lines that it fixes are the lines over $\mathbb{F}_7$. If all symmetries occur equally often, then the mean number of fixed lines is $1$, because the group joins all lines (Burnside's lemma). The numbers $15$ and $27$ also occur, but only for a few of the $51840$ symmetries: the identity fixes $27$ lines, and the $36$ symmetries like $s$ fix $15$.
:::

::: solution exr:cubs-lean
```lean
import Mathlib.Tactic.LinearCombination
import Mathlib.Algebra.Field.Basic

example {K : Type*} [Field K] (ζ η y w : K) (h : ζ ^ 3 = 1) (h' : η ^ 3 = 1) :
    (-(ζ * y)) ^ 3 + y ^ 3 + (-(η * w)) ^ 3 + w ^ 3 = 0 := by
  linear_combination (-y ^ 3) * h + (-w ^ 3) * h'
```

The left side is $-y^3(\zeta^3 - 1) - w^3(\eta^3 - 1)$, and this is what the last line says. The proof needs no hypothesis on the characteristic.
:::
