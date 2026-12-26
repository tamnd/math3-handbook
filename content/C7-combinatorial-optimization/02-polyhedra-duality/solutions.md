---
title: Solutions
---

## Check yourself

::: answer chk:pldy-opening
1. For example $w = (2, 2, 1)$. The sets $\{1\}$ and $\{2\}$ both have the largest weight 2.
2. The constraints $x_2 \ge 0$, $x_3 \ge 0$, $x_1 + x_2 \le 1$ and $x_1 + x_3 \le 1$ hold with equality. The first three are independent, so $(1, 0, 0)$ is a corner.
3. The value is 2. Each vertex is in three of the six pairs. So the sum of the six constraints is $3(x_1 + x_2 + x_3 + x_4) \le 6$. The point with all coordinates $1/2$ has the value 2.
:::

::: answer chk:pldy-polytope
1. The vectors are $(1, 1, 0)$, $(1, 0, 1)$ and $(0, 1, 1)$. The system is $x_1 + x_2 + x_3 = 2$ and $x_1, x_2, x_3 \le 1$. To check it, put $z_i = 1 - x_i$. Then $z \ge 0$ and $z_1 + z_2 + z_3 = 1$, so $z$ is a convex combination of the unit vectors, and $x$ is a convex combination of the three given vectors.
2. The costs with $c_{12} + c_{34} = c_{13} + c_{24} = c_{14} + c_{23}$. For example, the costs $1, 2, 3, 3, 4, 5$ of the roads $12, 13, 14, 23, 24, 34$ give the cost 6 for each matching.
3. By part 1 of @prop:pldy-linear-over-hull the smallest value of $cx$ over $P_{\mathcal{F}}$ is the smallest of the numbers $c(F)$, and this is at least 5.
:::

::: answer chk:pldy-duality
1. The dual is to minimize $3y_1 + 4y_2$ with $y_1 \le 0$ and $y_2$ free, subject to $y_1 + y_2 \ge 1$ and $2y_1 \le -1$. The primal is feasible, for example with $x = (4, 0)$. Its optimum is $x = (4, -1/2)$ with the value $9/2$, and $y = (-1/2, 3/2)$ has the same value.
2. Take $y = (2, -1)$. Then $yA = (2 - 2, \ 6 - 5) = (0, 1) \ge 0$ and $yb = 4 - 5 = -1 < 0$. So there is no solution $x \ge 0$. The only solution of the equations is $(5, -1)$.
3. All three coordinates of $x$ are positive. So the three dual constraints are equations: $y_{12} + y_{13} = y_{12} + y_{23} = y_{13} + y_{23} = 1$. Their only solution is $(1/2, 1/2, 1/2)$.
:::

::: answer chk:pldy-faces
1. The inequality $x_1 \le 1$. A row $c$ has a finite maximum on the strip exactly when $c_2 = 0$, since $x_2$ can have any value.
2. There are 8 corners, 12 edges, 6 sides, the cube and $\emptyset$, together 28 faces. A set of rows gives the empty face exactly when it contains $-x_j \le 0$ and $x_j \le 1$ for the same $j$.
3. The set is an affine subspace. A linear function that is bounded above on it is constant on it. So the only faces are the set itself and $\emptyset$.
:::

::: answer chk:pldy-facets
1. $P$ has the corners $(0, 0)$, $(1, 0)$, $(1, 1)$ and $(0, 2)$. The facets come from $x_1 \ge 0$, $x_2 \ge 0$, $x_1 \le 1$ and $x_1 + x_2 \le 2$. The row $x_1 + 2x_2 \le 4$ is superfluous: it is twice $x_1 + x_2 \le 2$ plus $-x_1 \le 0$. It is tight only at the corner $(0, 2)$.
2. For $0 < k < n$ the dimension is $n - 1$. All points satisfy $x_1 + \dots + x_n = k$. The differences $e_i - e_j$ of two feasible sets that differ by one exchange span a space with the dimension $n - 1$. For $k = 0$ there is one point, and the dimension is 0.
3. The $n$ points $0$ and $e_u$ for $u \ne v$ are in $P$, they are affinely independent, and they satisfy $x_v = 0$.
:::

::: answer chk:pldy-integral
1. The polyhedron is a line, its own minimal face. By @lem:pldy-integer-farkas the equation $4x_1 + 6x_2 = b$ has an integer solution exactly when $b$ is an even integer. The number 0 is even too.
2. Take $c = (0, 1)$. The maximum is $1/2$.
3. No. The minimal face is the line $x_1 + x_2 = 3/2$, which has no integer point. An integer point of the half-plane has $x_1 + x_2 \le 1$, so the integer hull is the half-plane $x_1 + x_2 \le 1$.
:::

::: answer chk:pldy-tdi
1. The first system is not TDI: for $c = 1$ the only dual solution is $y = 1/2$. The second one is TDI, with $y = c$ for each integer $c \ge 0$. The two systems have the same solutions.
2. The numbers are $z = (5, 4, 4)$, so $y = (1, 0, 4)$. The value is $1 \cdot 2 + 0 \cdot 3 + 4 \cdot 7 = 30$. The point $x = (2, 0, 5)$ is feasible and has the value $10 + 0 + 20 = 30$.
3. In general not after we multiply by 2, as question 1 shows. The new system stays TDI after we add a valid inequality: an old integer dual solution, with the multiplier 0 for the new row, is still optimal.
:::

::: answer chk:pldy-separation
1. For the cube, look at each coordinate. If $y_j > 1$, return $e_j$ as a row, and if $y_j < 0$, return $-e_j$. If neither happens, $y$ is in the cube. For the ball, compute $|y|$. If $|y| > 1$, return the row $c = y^{\mathsf{T}}$: for $|x| \le 1$ we have $cx \le |y| < |y|^2 = cy$.
2. Here $n = 2$, $M = I$ and $cMc^{\mathsf{T}} = 1$. So $z' = (0, -1/3)$, and $M'$ is diagonal with the entries $4/3$ and $\frac{4}{3}(1 - \frac{2}{3}) = \frac{4}{9}$.
3. Then $z \in K$, and the method stops with $z$. To maximize, note $z$ and its value, and make the next step with the row $-c$, which keeps the half with $cx \ge cz$.
:::

::: answer chk:pldy-computing
1. From the equation for $s_3$ we get $s_2 = \frac{4}{3} - \frac{1}{3} s_1 + \frac{5}{3} s_3$. Insert it: $x_1 = \frac{5}{3} + \frac{1}{3} s_1 - \frac{2}{3} s_3$ and $x_2 = \frac{7}{3} - \frac{1}{3} s_1 - \frac{1}{3} s_3$. The objective function is $\frac{31}{3} - \frac{1}{3} s_1 - \frac{7}{3} s_3$.
2. The dual simplex method needs a basis with coefficients that are at most 0, and an unbounded program has no such basis. The simplex method would return a direction in which the objective function grows, and no point $x$ for the routine.
3. The rows $x_1 + x_2 \le 4$ and $x_2 \le 2$ with the multipliers 2 and 1. Their sum is $2x_1 + 3x_2 \le 8 + 2 = 10$.
:::

## Exercises

::: solution exr:pldy-path
The independent sets are $\emptyset$, $\{1\}$, $\{2\}$, $\{3\}$ and $\{1, 3\}$. The system is $x \ge 0$, $x_1 + x_2 \le 1$, $x_2 + x_3 \le 1$. All five incidence vectors satisfy it.

Now let $x$ be a solution. Then $0 \le x_2 \le 1$, and $x_1$ and $x_3$ are between 0 and $1 - x_2$. If $x_2 = 1$, then $x = (0, 1, 0)$. Otherwise $(x_1, x_3) = (1 - x_2)(u, v)$ with a point $(u, v)$ of the square $[0, 1]^2$, so
$$ x = x_2\, (0, 1, 0) + (1 - x_2)\, (u, 0, v) . $$
The point $(u, 0, v)$ is a convex combination of $(0, 0, 0)$, $(1, 0, 0)$, $(0, 0, 1)$ and $(1, 0, 1)$. So the system is right. The polytope is a pyramid with a square base, with five corners and five facets.
:::

::: solution exr:pldy-route-dual
*Weak duality.* Let $A = v_0, v_1, \dots, v_k = G$ be a route. Then $\pi_G - \pi_A = \sum_{i=1}^{k} (\pi_{v_i} - \pi_{v_{i-1}}) \le \sum_{i=1}^{k} \ell_{v_{i-1} v_i}$, the length of the route.

*Optimal solutions.* Take for $\pi_v$ the distance from A: $\pi_A = 0$, $\pi_B = \pi_H = 5$, $\pi_C = 6$, $\pi_E = 9$, $\pi_D = \pi_F = 11$, $\pi_G = 15$. The differences along the roads AB, AC, AH, BC, BE, BH, CD, CF, DE, DG, EH, FG are $5, 6, 5, 1, 4, 0, 5, 5, 2, 4, 4, 4$. Each one is at most the length of its road. So no route is shorter than 15. The route A, C, D, G has the length $6 + 5 + 4 = 15$.
:::

::: solution exr:pldy-prism
The corners are $(u, h)$, where $u$ is one of $(0, 0), (1, 0), (0, 1)$ and $h$ is 0 or 1. So there are 6 corners. There are 9 edges: 3 in the triangle with $x_3 = 0$, 3 in the triangle with $x_3 = 1$, and 3 vertical ones. There are 5 facets, one for each row: 2 triangles and 3 rectangles. With the prism itself and $\emptyset$ this makes $6 + 9 + 5 + 1 + 1 = 22$ faces.

There are no others by @thm:pldy-faces: the rows for $x_3$ allow the choices "none", "$x_3 = 0$" and "$x_3 = 1$", and the three rows of the triangle give its 7 nonempty faces. This gives $3 \cdot 7 = 21$ nonempty faces.
:::

::: solution exr:pldy-triangle-facet
The corners of $P$ are $0, e_1, e_2, e_3$. A face is the hull of the corners in it.

- $x_1 + x_2 + x_3 \le 1$ is tight at $e_1, e_2, e_3$. The face is a triangle with the dimension 2, a facet.
- $x_1 + x_2 \le 1$ is tight at $e_1, e_2$. The face is an edge with the dimension 1.
- $x_1 \le 1$ is tight at $e_1$ only. The dimension is 0.
- $-x_3 \le 0$ is tight at $0, e_1, e_2$. The dimension is 2, so this is a facet.
- $x_1 + 2x_2 \le 3$ is tight nowhere, since the largest value is 2. The face is empty, with the dimension $-1$.
:::

::: solution exr:pldy-intersection
Let $F = \{x \in P : cx = \delta\}$ and $G = \{x \in P : dx = \varepsilon\}$ with valid inequalities $cx \le \delta$ and $dx \le \varepsilon$. The sum $(c + d)x \le \delta + \varepsilon$ is valid for $P$. For $x \in P$ equality holds in the sum exactly when it holds in both inequalities, since neither of them can be exceeded. So the sum defines the face $F \cap G$. It can be empty, and then the sum defines the empty face.
:::

::: solution exr:pldy-integral-faces
Let $P$ be integral and let $F$ be a face. If $F$ is empty, it is integral. Otherwise, by part 2 of @thm:pldy-faces, the faces of $F$ are the faces of $P$ inside $F$. So a minimal face of $F$ is a minimal face of $P$, and it contains an integer point. Hence $F$ is integral.

The answer to the question is no. The triangle with the corners $(0, 0)$, $(2, 0)$ and $(0, 1/2)$ is not integral. Its facet between $(0, 0)$ and $(2, 0)$ is integral.
:::

::: solution exr:pldy-no-corner
1. The three rows of $A$ are $(1, -1, 0)$, $(0, 1, -1)$ and $(-1, 0, 1)$. Their sum is 0 and two of them are independent, so $\operatorname{rank} A = 2 < 3$. By @thm:pldy-faces there is no corner, and the minimal faces are lines in the direction $(1, 1, 1)$. All three rows cannot be tight together, since their sum would give $0 = 3$. If the first two are tight, then $x_3 - x_1 = -2 \le 1$ holds. So the minimal faces are given by two tight rows:
$$ (2, 1, 0) + t(1, 1, 1), \qquad (0, 2, 1) + t(1, 1, 1), \qquad (1, 0, 2) + t(1, 1, 1) \qquad (t \in \mathbb{R}) . $$
Each line contains an integer point, so $P$ is integral.
2. Let $P = \{x : Ax \le b\}$ be nonempty. If it has no corner, then $\operatorname{rank} A < n$, and there is $u \ne 0$ with $Au = 0$. For $x \in P$ the line $x + tu$ is in $P$. Conversely, let the line $x + tu$, $u \ne 0$, be in $P$. Then $a_i x + t\, a_i u \le b_i$ for all $t$, so $a_i u = 0$ for each row. Hence $\operatorname{rank} A < n$, and $P$ has no corner.
:::

::: solution exr:pldy-sum
1. Let $P = \operatorname{conv} S$ and $Q = \operatorname{conv} T$ with finite sets $S$ and $T$. The set $P + Q$ is convex and contains $S + T$. Conversely, let $p = \sum_s \lambda_s s$ and $q = \sum_t \mu_t t$ be convex combinations. Then $p + q = \sum_{s, t} \lambda_s \mu_t (s + t)$ is a convex combination of points of $S + T$. So $P + Q = \operatorname{conv}(S + T)$ is a polytope.

   Let $v = p + q$ be a corner. If $p$ is the midpoint of $p_1, p_2 \in P$, then $v$ is the midpoint of $p_1 + q$ and $p_2 + q$. So $p_1 + q = p_2 + q$ and $p_1 = p_2$. Hence $p$ is a corner of $P$, and in the same way $q$ is a corner of $Q$. Let also $v = p' + q'$. Then $v$ is the midpoint of $p + q'$ and $p' + q$, which are in $P + Q$. So $p + q' = v = p + q$, and $q' = q$, $p' = p$.
2. The sum is $\{x : 0 \le x_1 \le 2, \ 0 \le x_2 \le 2, \ x_1 + x_2 \le 3\}$. Its corners are $(0, 0)$, $(2, 0)$, $(2, 1)$, $(1, 2)$ and $(0, 2)$. The sum of corners $(1, 1) = (1, 1) + (0, 0)$ is not a corner.
:::

::: solution exr:pldy-tdi-equation
Let $P = \{x : Ax \le b\}$, and let $P'$ be the set of the $x \in P$ with $a_1 x = b_1$. The new system is $Ax \le b$, $-a_1 x \le -b_1$. Let $c$ be an integer row for which $\omega = \max \{cx : x \in P'\}$ is finite. Then $P'$ and $P$ are nonempty.

Let $(y, \mu)$ be an optimal dual solution for the new system, with the multiplier $\mu$ for the last row: $y \ge 0$, $\mu \ge 0$, $yA - \mu a_1 = c$ and $yb - \mu b_1 = \omega$. Take an integer $N \ge \mu$ for which $N a_1$ is an integer vector, and put $c' = c + N a_1$. The multipliers $y$, with $N - \mu$ added to $y_1$, are at least 0 and give $c'$. So for $x \in P$ we have $c'x \le yb + (N - \mu) b_1 = \omega + N b_1$. A point $x \in P'$ with $cx = \omega$ has $c'x = \omega + N b_1$. So $\max \{c'x : x \in P\} = \omega + N b_1$.

The old system is TDI. So there is an integer $y' \ge 0$ with $y'A = c'$ and $y'b = \omega + N b_1$. Now $(y', N)$ is an integer vector that is feasible for the dual of the new system, because $y'A - N a_1 = c$. Its value is $y'b - N b_1 = \omega$, so it is optimal.
:::

::: solution exr:pldy-not-tdi
The polyhedron is the triangle with the corners $(0, 0)$, $(3, 0)$ and $(0, 1)$, so it is integral. Let $c = (0, 1)$. The maximum is 1. The dual asks for $y \ge 0$ with $-y_1 + y_3 = 0$ and $-y_2 + 3y_3 = 1$, and its value is $3y_3$. The value 1 needs $y_3 = 1/3$. So no optimal dual solution is an integer vector.

Add the row $x_2 \le 1$. It is superfluous. We test the cones at the corners with @prop:pldy-tdi-cones. At $(0, 0)$ the tight rows are $(-1, 0)$ and $(0, -1)$, and at $(3, 0)$ they are $(0, -1)$ and $(1, 3)$. Both pairs have the determinant 1, so the multipliers of integer vectors are integers. At $(0, 1)$ the tight rows are $(-1, 0)$, $(1, 3)$ and $(0, 1)$. An integer vector $(p, q)$ of the cone has $q \ge 0$ and $q \ge 3p$. If $p \le 0$, it is $-p\,(-1, 0) + q\,(0, 1)$. If $p > 0$, it is $p\,(1, 3) + (q - 3p)(0, 1)$. So the new system is TDI.
:::

::: solution exr:pldy-hilbert
1. The set of the sums with $0 \le \lambda_i \le 1$ is bounded, so $H$ is finite. Let $z$ be an integer point of the cone, $z = \sum_i \lambda_i d_i$ with $\lambda_i \ge 0$. Then
$$ z = \sum_i \lfloor \lambda_i \rfloor d_i + h, \qquad h = \sum_i (\lambda_i - \lfloor \lambda_i \rfloor) d_i . $$
The first sum is an integer vector, so $h$ is an integer vector too, and $h \in H$. The vectors $d_i$ are in $H$ as well. So $z$ is a sum as wanted.
2. A point $\lambda (1, 0) + \mu (1, 3)$ is an integer point when $3\mu$ and $\lambda + \mu$ are integers. This gives $H = \{(0, 0), (1, 0), (1, 1), (1, 2), (1, 3), (2, 3)\}$. The vector $(2, 3) = (1, 0) + (1, 3)$ and the zero vector are not needed. The other four are needed: a sum of two nonzero integer vectors of the cone has a first coordinate of at least 2.
:::

::: solution exr:pldy-ellipsoid-volume
Let $|u| \le 1$ and $a = u_1$ with $0 \le a \le 1$. Then $u_2^2 + \dots + u_n^2 \le 1 - a^2$. So $u \in E_t$ follows from
$$ \frac{(a - t)^2}{(1 - t)^2} + \frac{(1 - a^2)(1 - 2t)}{(1 - t)^2} = \frac{(1 - t)^2 - 2t\, a (1 - a)}{(1 - t)^2} \le 1 . $$
To check the equation, expand the numerator of the left side: $a^2 - 2ta + t^2 + 1 - 2t - a^2 + 2ta^2 = (1 - t)^2 - 2ta(1 - a)$.

The volume is proportional to $g(t) = (1 - t)\, s^{n-1} = (1 - t)^n (1 - 2t)^{-(n-1)/2}$. We have
$$ \frac{g'(t)}{g(t)} = -\frac{n}{1 - t} + \frac{n - 1}{1 - 2t} = \frac{(n + 1)t - 1}{(1 - t)(1 - 2t)} . $$
This is negative for $t < 1/(n+1)$ and positive for $t > 1/(n+1)$. So the volume is smallest at $t = 1/(n+1)$. There the half axes are $n/(n+1)$ and $n/\sqrt{n^2 - 1}$, the ones of @lem:pldy-ellipsoid-step.
:::

::: solution exr:pldy-hermite
The algorithm uses three steps on columns: exchange two columns, change the sign of a column, subtract an integer multiple of a column from another one. Each step multiplies the matrix from the right by an integer matrix with an integer inverse. The product $U$ of these matrices has an integer inverse too.

For $i = 1, \dots, m$ do this. The rows before $i$ have the wanted form, so they are 0 in the columns $i, \dots, n$, except for the diagonal entries of the earlier rows, which stand in earlier columns. As long as two entries of row $i$ in the columns $i, \dots, n$ are not 0, subtract a multiple of the column with the smaller absolute value from the other one, as in the algorithm of Euclid. This stops, because the sum of the absolute values falls. At least one entry in these columns is not 0: otherwise row $i$ is a combination of the rows before it, since these form an invertible triangular matrix in the first $i - 1$ columns, and the rows of $A$ are independent. Bring the last nonzero entry to column $i$ and make it positive. Then subtract multiples of column $i$ from the columns $j < i$, so that $0 \le B_{ij} < B_{ii}$. This changes no earlier row, because column $i$ is 0 there. The later steps never change row $i$ in the first $i$ columns in a way that destroys the form: they use only columns with numbers larger than $i$, and these are 0 in row $i$. After row $m$ the matrix has the form $(B \mid 0)$.

For the example the program returns
$$ \begin{pmatrix} 4 & 6 & 10 \\ 3 & 5 & 9 \end{pmatrix} U = \begin{pmatrix} 2 & 0 & 0 \\ 0 & 1 & 0 \end{pmatrix}, \qquad U = \begin{pmatrix} 9 & -5 & -2 \\ -9 & 5 & 3 \\ 2 & -1 & -1 \end{pmatrix}, \qquad \det U = -1 . $$
Put $x = Uz$. The equations become $2z_1 = 2$ and $z_2 = 4$, and $z_3 = k$ is free. So all integer solutions are $x = (-11 - 2k, \ 11 + 3k, \ -2 - k)$ with $k \in \mathbb{Z}$. For $k = -3$ this is $(-5, 2, 1)$, and indeed $-20 + 12 + 10 = 2$ and $-15 + 10 + 9 = 4$.
:::

::: solution exr:pldy-tdi-system
If $P$ is empty, take the system $0x \le -1$. No maximum is finite, so it is TDI. Now let $P = \{x : Cx \le d\}$ be nonempty, with an integer matrix $C$ and a rational $d$. For each minimal face $F$ let $I(F)$ be the set of the rows of $C$ that are tight on $F$, and choose a point $x_F \in F$. Let $H_F$ be the finite set of @exr:pldy-hilbert for the vectors $c_i$ with $i \in I(F)$, or $\{0\}$ if $I(F) = \emptyset$. The new system has the rows
$$ ax \le a x_F \qquad \text{for each minimal face } F \text{ and each } a \in H_F . $$

*It describes $P$.* Each $a \in H_F$ is a nonnegative combination of rows that are tight on $F$. So $ax \le a x_F$ holds on $P$, with equality on $F$. Conversely, let $x$ satisfy the new system, and let $c_i x \le d_i$ be a row of the old one. The maximum of $c_i x$ over $P$ is finite, so it is attained on some minimal face $F$. By complementary slackness $c_i$ is in $\operatorname{cone}\{c_j : j \in I(F)\}$. So $c_i$ is a sum of elements of $H_F$ with nonnegative integer multipliers. The new rows then give $c_i x \le c_i x_F \le d_i$.

*It is TDI.* The minimal faces belong to the set $P$, so they are the same. Let $F$ be one, and let $c$ be an integer vector in the cone of the new rows that are tight on $F$. Then $cx$ is largest on $F$. As above, $c \in \operatorname{cone}\{c_j : j \in I(F)\}$, and $c$ is a sum of elements of $H_F$ with nonnegative integer multipliers. These rows are tight on $F$. So the condition of @prop:pldy-tdi-cones holds.

*The right side.* If $P$ is integral, choose each $x_F$ as an integer point. Then all $a x_F$ are integers. This number does not depend on the choice, since $a$ is constant on $F$. Conversely, if all right sides are integers, then $P$ is integral by @thm:pldy-tdi.
:::

::: solution exr:pldy-feasibility
*A point of a nonempty polyhedron.* Let $Bx \le d$ be a system with $k$ rows that has a solution. For $i = 1, \dots, k$ ask if the system still has a solution when row $i$ becomes an equation, together with the equations fixed before. If yes, fix row $i$ as an equation. An equation is two inequalities, so the algorithm can answer.

Let $I$ be the set of the fixed rows at the end, and let $F$ be the set of the solutions. It is not empty. A row $j \notin I$ is not tight at any point of $F$: it was impossible to make it tight with fewer equations. Now let $z$ be *any* solution of the equations $B_I z = d_I$. Suppose that $z$ violates some row. Go from a point $x \in F$ to $z$. The equations hold on the way, and at the last point that satisfies all rows some row $j \notin I$ is tight. This is impossible. So $z$ is a solution of the system. We find it by elimination. This takes $k$ calls, after one call that tests if the system has a solution.

*The optimum.* Look at the system in the unknowns $x$ and $y$
$$ Ax \le b, \qquad y \ge 0, \qquad yA = c, \qquad yb \le cx . $$
By duality it has a solution exactly when the maximum is finite, and then $x$ is optimal in each solution. It has $2m + 2n + 1$ inequalities, so $2m + 2n + 2$ calls are enough to find a solution. If the first call says that there is none, one more call for $Ax \le b$ decides: if it has no solution, the program is infeasible, and otherwise it is unbounded. All systems have rational data.
:::

::: solution exr:pldy-polar
1. If $cx \le 1$ and $dx \le 1$ on $P$, then $(\lambda c + (1 - \lambda) d) x \le 1$ for $0 \le \lambda \le 1$. If $|c| \le 1/R$ and $x \in P$, then $cx \le |c| |x| \le 1$. If $c \in P^\circ$ and $c \ne 0$, then the point $x = r c^{\mathsf{T}} / |c|$ is in $B(0, r) \subseteq P$, so $cx = r|c| \le 1$.
2. For a given row $c$, call the routine and get a point $x^* \in P$ with the largest value $cx^*$. If $cx^* \le 1$, then $c \in P^\circ$. If $cx^* > 1$, then $dx^* \le 1 < cx^*$ for all $d \in P^\circ$. So the point $x^*$, as a linear function of the rows, separates $c$ from $P^\circ$.
3. $P$ is closed and convex, and it does not contain $(1 - \varepsilon) y$. So a row $c_0$ and a number $\beta$ have $c_0 x \le \beta < (1 - \varepsilon) c_0 y$ for all $x \in P$. Since $B(0, r) \subseteq P$ and $c_0 \ne 0$, $\beta > 0$, and we can divide by $\beta$. So $c_0 \in P^\circ$ and $c_0 y > 1/(1 - \varepsilon)$. Put $\eta = \varepsilon/2$. For each row $d$ with $|d| \le 1/R$ let $c = (1 - \eta) c_0 + \eta d$. By part 1, $c \in P^\circ$. Also $dy \ge -|d||y| \ge -1$. So
$$ cy > \frac{1 - \varepsilon/2}{1 - \varepsilon} - \frac{\varepsilon}{2} = 1 + \frac{\varepsilon/2}{1 - \varepsilon} - \frac{\varepsilon}{2} > 1 . $$
These $c$ form the ball with the center $(1 - \eta) c_0$ and the radius $\eta/R = \varepsilon/(2R)$, and it is contained in $K$.
4. $K$ is convex and lies in $B(0, 1/r)$. A separation routine for $K$ first tests $cy \ge 1$. If this fails, all $d \in K$ have $dy \ge 1 > cy$, and we have a separation. Otherwise it uses part 2. Run @alg:pldy-ellipsoid-method on $K$, starting with $B(0, 1/r)$, with the limit $N = \lfloor 2n(n+1) \ln \frac{2R}{r\varepsilon} \rfloor$. If it finds a point $c \in K$, then $cx \le 1 \le cy$ for all $x \in P$. If it does not, then $K$ contains no ball with the radius $\varepsilon/(2R)$, by the proof of @thm:pldy-ellipsoid. By part 3, $(1 - \varepsilon) y \in P$.

For rational polytopes the book continues with a small $\varepsilon$ and with rounding, and gets an exact answer.
:::

::: solution exr:pldy-c5
There are 11 independent sets: $\emptyset$, 5 single vertices and 5 pairs of vertices that are not joined. So $P$ has 11 corners. The function `Facets` returns 11 facets: $x_v \ge 0$ for 5 vertices, $x_u + x_v \le 1$ for 5 edges, and
$$ x_1 + x_2 + x_3 + x_4 + x_5 \le 2 . $$
The last one says that at most two vertices of the cycle can be chosen. It does not follow from the edges: the point with all coordinates $1/2$ satisfies the other 10 rows and has the sum $5/2$. This is the largest value without the last row, since the sum of the five edge rows is $2(x_1 + \dots + x_5) \le 5$. The test `TestIndependentSetPolytopes` computes these numbers.
:::

::: solution exr:pldy-lean-hull-min
A finite nonempty set has a point $s$ with the smallest value of $f$. The set of all $x$ with $f(s) \le f(x)$ is a half-space, so it is convex. It contains $S$, so it contains the convex hull of $S$.

```lean
import Mathlib

theorem linear_min_on_hull {V : Type*} [AddCommGroup V] [Module ℝ V]
    {S : Set V} (hS : S.Finite) (hne : S.Nonempty) (f : V →ₗ[ℝ] ℝ) :
    ∃ s ∈ S, ∀ x ∈ convexHull ℝ S, f s ≤ f x := by
  obtain ⟨s, hs, hmin⟩ := Set.exists_min_image S f hS hne
  refine ⟨s, hs, fun x hx => ?_⟩
  exact convexHull_min (fun y hy => hmin y hy)
    (convex_halfSpace_ge f.isLinear (f s)) hx
```
:::
