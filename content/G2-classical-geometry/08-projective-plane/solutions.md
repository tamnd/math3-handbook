---
title: Solutions
---

## Check yourself

::: answer chk:rpp-perspective
1. The line is $y = 3x - 7$, so its point at infinity is the class of slope $3$. All the lines $y = 3x + b$ pass through it.
2. The line spanned by $(2, -1, 1)$. The plane $x + y - z = 0$.
3. The point at infinity of the vertical lines, which is the line through $O$ in the direction $(0, 1, 0)$.
:::

::: answer chk:rpp-homogeneous
1. $(1, 2, 3) \times (1, 1, 1) = (-1, 2, -1)$, so the line is $[1 : -2 : 1]$, that is $x - 2y + z = 0$.
2. Yes. The determinant is $1 \cdot (1 - 3) + 1 \cdot (2 - 0) = 0$. In fact $(2, 1, 3) = 2(1, 0, 1) + (0, 1, 1)$.
3. $[b : -a : 0] = [-3 : -2 : 0] = [3 : 2 : 0]$.
:::

::: answer chk:rpp-axioms
1. Each line has $6$ points, and the plane has $25 + 5 + 1 = 31$.
2. The line through $100$ and $011$ also holds their sum $111$. It is the median from the corner $100$.
3. The affine plane has the order $5$, so its extended plane has $31$ points and $31$ lines.
:::

::: answer chk:rpp-duality
1. Any two distinct lines meet in exactly one point. This is P2.
2. The dual is a complete quadrangle: $4$ points and $6$ lines, with $3$ lines through each point and $2$ points on each line.
3. The points $x$ with $x_1 + x_3 = 0$: $010$, $101$ and $111$.
:::

::: answer chk:rpp-desargues-pappus
1. Ten points, $O$, the six vertices, $P$, $Q$, $R$, and ten lines: $AA'$, $BB'$, $CC'$, the six sides and the line $PQR$.
2. $P = [a - b] = [1 : -1 : 0]$.
3. Here $ij = k$ and $k^{-1} = -k$, so $-(ij)^{-1} = k$. Also $ji = -k$ and $(-k)^{-1} = k$, so $-(ji)^{-1} = -k$. The slopes $k$ and $-k$ differ, as the proof says.
:::

::: answer chk:rpp-topology
1. The opposite point $(-\frac{3}{5}, -\frac{4}{5})$.
2. Yes: the complement of $z = 0$ is the chart $\mathbb{R}^2$, and $y = 0$ cuts it into $y > 0$ and $y < 0$. No: in $\mathbb{RP}^2$ a path from one side to the other can pass through the line $z = 0$, by @prop:rpp-line-not-separating.
3. $[3 : 4 : 1]$ is outside, since $9 + 16 > 1$. The point $[1 : 0 : 0]$ is outside too, since $1 > 0$. It lies on the line at infinity, which is outside the conic.
:::

::: answer chk:rpp-compute
1. The inverse of $3$ modulo $5$ is $2$, so the vector is $(4, 8, 6) = (4, 3, 1)$.
2. $(1, 2, 1) \times (3, 0, 1) = (2, 2, -6) = (2, 2, 4)$. The inverse of $4$ is $4$, so the line is $(3, 3, 1)$, that is $3x + 3y + z = 0$.
3. Each line has $5$ points other than the common point, and there are $5 \cdot 4 \cdot 3 = 60$ ordered triples on each line, so $60^2 = 3600$.
:::

## Exercises

::: solution exr:rpp-join-example
$(1, 2, 1) \times (0, 1, 3) = (5, -3, 1)$, so the line is $5x - 3y + z = 0$. It meets $z = 0$ at $(5, -3, 1) \times (0, 0, 1) = (-3, -5, 0)$, the point $[3 : 5 : 0]$.
:::

::: solution exr:rpp-infinity-example
The line is $2x - y + 1 = 0$, so its point at infinity is $[-1 : -2 : 0] = [1 : 2 : 0]$. The other lines through it are the lines $y = 2x + b$ with $b \ne 1$.
:::

::: solution exr:rpp-f5-count
There are $31$ points and $31$ lines. Each line has $6$ points, and $6$ of the points lie on $z = 0$: the points $[x : 1 : 0]$ for the five values of $x$, and $[1 : 0 : 0]$.
:::

::: solution exr:rpp-dual-pappus
Let $L \ne M$ be points, and let $o$ be the line $LM$. Let $a_1$, $a_2$, $a_3$ be distinct lines through $L$, and $b_1$, $b_2$, $b_3$ distinct lines through $M$, all different from $o$. For $i \ne j$ let $c_{ij}$ be the line through the points $a_i \cap b_j$ and $a_j \cap b_i$. Then the lines $c_{12}$, $c_{13}$, $c_{23}$ pass through one point. It holds in $\mathbf{P}^2(F)$ because the dual of $\mathbf{P}^2(F)$ is $\mathbf{P}^2(F)$.
:::

::: solution exr:rpp-order-two
Let $\Pi$ have the order $2$, and remove a line $\ell$. By @thm:rpp-affine-completion the rest is an affine plane with $4$ points, in which each line has $2$ points. Its $6$ lines are all the pairs of points, so it is the four-point model of Chapter 1, up to the names of the points. By part 2 of the theorem, $\Pi$ is isomorphic to the extended plane of the four-point model. The same holds for the Fano plane, so $\Pi$ is isomorphic to the Fano plane.
:::

::: solution exr:rpp-affine-minus-line
Call the structure $A$. Each line $m \ne \ell$ meets $\ell$ in one point, so $m$ keeps at least two points, and two lines that share two points are equal. So I1 and I2 follow from P1. For I3, at most two of the four points of P3 lie on $\ell$. If at most one does, three remain. If $\ell = CD$, take $A$, $B$ and the point $X = AC \cap BD$, which is on neither $AB$ nor $CD$, as in the proof of @thm:rpp-counts.

Two lines $m, m' \ne \ell$ are parallel in $A$ when their common point in $\Pi$ lies on $\ell$. Let $P$ be a point of $A$ not on $m$, and $X = m \cap \ell$. A line through $P$ is parallel to $m$ exactly when it passes through $X$, so $PX$ is the only parallel. For the isomorphism, send the class of $m$ to the point $m \cap \ell$. This is a bijection from the classes onto the points of $\ell$, since each point of $\ell$ lies on a line other than $\ell$. It sends the line at infinity to $\ell$ and each $\bar{m}$ to $m$.
:::

::: solution exr:rpp-desargues-special
$A' = 2A$, $B' = 3B$ and $C' = 2C$, so $A'$, $B'$, $C'$ lie on the lines $OA$, $OB$, $OC$. The lines $AB$ and $A'B'$ are $x + y = 1$ and $3x + 2y = 6$, which meet at $P = (4, -3)$. The lines $AC$ and $A'C'$ are $x = 1$ and $x = 2$, which meet at the point at infinity $Q = [0 : 1 : 0]$. The lines $BC$ and $B'C'$ are $y = 1$ and $x + 2y = 6$, which meet at $R = (4, 1)$. All three lie on the line $x = 4$, which is $[1 : 0 : -4]$.
:::

::: hint exr:rpp-f7-pappus
Use Lines and LineOf. Each line has $8$ points, $7$ of them off the common point of two lines, so one pair of lines gives $(7 \cdot 6 \cdot 5)^2 = 44100$ ordered configurations. There are $\binom{57}{2} = 1596$ pairs of lines, so $70383600$ configurations in all. Each takes a few microseconds.
:::

::: hint exr:rpp-desargues-lift
The points $S$, $O$, $B$, $B'$ and $B''$ lie in one plane, the plane through $S$ and the line $OB$. So the lines $OB''$ and $SB'$ meet. The triangles $AB''C$ and $A'B'''C'$ are in perspective from $O$, and their planes differ from each other and from the plane $w = 0$. The projection from $S$ maps $B''$ to $B$, $B'''$ to $B'$, and fixes the points of $w = 0$. It maps lines to lines, so it maps the three collinear points of the proposition to $P$, $Q$ and $R$.
:::

::: solution exr:rpp-moulton-fails
The lines $OA$, $OB$, $OC$ are $x = -2$, $y = 2x + 5$ and $y = \frac{2}{3}x + \frac{7}{3}$. They have no negative slope, so they are ordinary lines, and they hold $A'$, $B'$, $C'$. The lines $AB$, $A'B'$, $AC$, $A'C'$ have the slopes $\frac{3}{2}$, $\frac{5}{4}$, $\frac{1}{3}$, $0$, so they are ordinary too, and $P = (6, 14)$ and $Q = (4, 4)$ as in $\mathbb{R}^2$.

The line $BC$ has the slope $-2$ above the axis and crosses it at $x = \frac{5}{2}$. The line $B'C'$ has the slope $-10$ and crosses it at $x = \frac{29}{10}$. Above the axis they do not meet, since the ordinary lines meet at $(3, -1)$. Below the axis they are $y = -(x - \frac{5}{2})$ and $y = -5(x - \frac{29}{10})$, which meet at $R = (3, -\frac{1}{2})$. The Moulton line through $P$ and $Q$ has the slope $5$, so it is the ordinary line $y = 5x - 16$. At $x = 3$ it has $y = -1$, so it misses $R$.
:::

::: solution exr:rpp-counting-axioms
Let $\ell$ be a line. Two distinct lines share at most one point, since two points lie on only one line. Each of the $n + 1$ points of $\ell$ lies on $n$ lines other than $\ell$. So $(n + 1)n$ lines other than $\ell$ meet $\ell$, and each of them is counted once. Counting the pairs of a point and a line through it gives $b(n + 1) = (n^2 + n + 1)(n + 1)$, where $b$ is the number of lines. So there are $n^2 + n$ lines other than $\ell$, and each of them meets $\ell$.
:::

::: solution exr:rpp-fano-axiom
Write $e_1$, $e_2$, $e_3$, $d$ for the four vertices. The side $e_1 e_2$ is $z = 0$ and the side $e_3 d$ is $x = y$, so they meet at $[1 : 1 : 0]$. In the same way the other diagonal points are $[1 : 0 : 1]$ and $[0 : 1 : 1]$. The determinant of these three rows is $-2$. It is $0$ exactly when $1 + 1 = 0$. In @fig:rpp-fano the points $110$, $101$, $011$ lie on the circle.
:::

::: hint exr:rpp-desargues-space-converse
The lines $AB$ and $A'B'$ meet, so $A$, $B$, $A'$, $B'$ lie in one plane, and the lines $AA'$ and $BB'$ meet. So the three lines meet in pairs. They do not lie in one plane, since that plane would hold $A$, $B$, $C$ and $A'$, $B'$, $C'$. Now let $Z = BB' \cap CC'$. If $Z$ is not on $AA'$, the plane through $AA'$ and $Z$ holds $BB'$ and $CC'$, since each of them meets $AA'$ and passes through $Z$.
:::

::: hint exr:rpp-moulton-affine
Let $(x_1, y_1)$ and $(x_2, y_2)$ have $x_1 < x_2$. If the ordinary slope is at least $0$, use the ordinary line. If both points are on or above the axis, use the bent line with the upper slope $(y_2 - y_1)/(x_2 - x_1)$. If both are on or below it, use twice this slope. If $y_1 > 0 > y_2$, the upper slope must be $m = (2y_2 - y_1)/(x_2 - x_1)$, which is negative. For the parallels, two bent lines of the same upper slope are horizontal shifts of each other. Two lines of different slopes meet at least once by the intermediate value theorem, and at most once by the first part.
:::

::: solution exr:rpp-bruck-ryser
The numbers up to $30$ that are not prime powers are $6$, $10$, $12$, $14$, $15$, $18$, $20$, $21$, $22$, $24$, $26$, $28$, $30$. Those that leave the rest $1$ or $2$ on division by $4$ are $6$, $10$, $14$, $18$, $21$, $22$, $26$, $30$. Of these, $10 = 9 + 1$, $18 = 9 + 9$ and $26 = 25 + 1$ are sums of two squares, and the theorem rules out $6$, $14$, $21$, $22$ and $30$. With $10$ ruled out by Lam's search, the open cases are $12$, $15$, $18$, $20$, $24$, $26$, $28$.
:::

::: solution exr:rpp-incidence-matrix
The entry $(i, k)$ of $MM^{T}$ is the number of lines that hold both the point $i$ and the point $k$. For $i = k$ it is $n + 1$, by @thm:rpp-counts. For $i \ne k$ it is $1$, by P1. So $MM^{T} = nI + J$. The vector of ones is an eigenvector of $J$ with the eigenvalue $N$, and the vectors whose entries add to $0$ are eigenvectors with the eigenvalue $0$. So $nI + J$ has the eigenvalues $n + N = (n + 1)^2$ once and $n$ with multiplicity $N - 1$. Its determinant $(n + 1)^2 n^{N - 1}$ is not $0$, and it is $\det(M)^2$, so $M$ is invertible.
:::
