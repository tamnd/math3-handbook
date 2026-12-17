---
title: Five points
---

Two points fix a line. How many points fix a conic? A conic $q = a_{11} x^2 + 2 a_{12} xy + a_{22} y^2 + 2 b_1 x + 2 b_2 y + c$ has six coefficients, and only their ratios count. Each point that the conic must pass through gives one linear equation for them. So we expect five points to fix a conic, as two points fix a line and three points fix a circle. @fig:cnq-five-points shows five points and their conic. This section proves that the count is right, and says when it fails.

## Tangent lines

Let $P$ be a point of a conic $q$, and let $v \ne 0$. On the line $P + t v$,
$$ q(P + t v) = \alpha t^2 + 2 \beta t , \qquad \alpha = v^{\mathsf T} A v , \quad \beta = v^{\mathsf T} (A P + b) , $$ {#eq:cnq-restrict}
with no constant term, since $q(P) = 0$.

::: definition def:cnq-tangent (Tangent line)
The line through $P$ with the direction $v$ is a tangent line of $q$ at $P$ if $t = 0$ is a double root of @eq:cnq-restrict, that is, if $\beta = 0$.
:::

::: proposition prop:cnq-tangent (The tangent line)
Let $P$ be a point of the conic $q$. If $A P + b \ne 0$, the conic has exactly one tangent line at $P$: the line
$$ \hat P^{\mathsf T} \hat A \hat x = 0 , \qquad \text{or} \qquad (A P + b) \cdot (x - P) = 0 . $$
If $A P + b = 0$, then $\hat A \hat P = 0$, each line through $P$ is a tangent line, and $q$ is degenerate.
:::

::: proof
The line with the direction $v$ is a tangent line exactly when $v \cdot (A P + b) = 0$. If $A P + b \ne 0$, these directions $v$ form one line through $0$, and the tangent line is $(A P + b) \cdot (x - P) = 0$. Expand: $(A P + b) \cdot x - P^{\mathsf T} A P - b \cdot P = (A P + b) \cdot x + b \cdot P + c - q(P)$. Since $q(P) = 0$, this is $\hat P^{\mathsf T} \hat A \hat x$. If $A P + b = 0$, then $0 = q(P) = P^{\mathsf T} (A P + b) + b \cdot P + c = b \cdot P + c$, which is the last entry of $\hat A \hat P$. So $\hat A \hat P = 0$, and $\det \hat A = 0$.
:::

So $A P + b$, half the gradient of $q$ at $P$, is a normal vector of the tangent line. A point of a nondegenerate conic has exactly one tangent line. The crossing point of two lines is a point where each line through it is a tangent line, and only degenerate conics have such points.

The formula $\hat X^{\mathsf T} \hat A \hat x = 0$ makes sense for each point $X$. If $X$ is off the conic, it gives the [[pole-and-polar>|polar]] of $X$, which Chapter 9 studies. Here is one fact about it. If the tangent line at a point $T$ of the conic passes through $X$, then $\hat T^{\mathsf T} \hat A \hat X = 0$, and since $\hat A$ is symmetric, $\hat X^{\mathsf T} \hat A \hat T = 0$. So $T$ lies on the polar of $X$. For example, the polar of $X = (2, 0)$ with respect to the unit circle $x^2 + y^2 - 1$ is $2x - 1 = 0$, and the two tangent lines from $X$ touch the circle at $(1/2, \pm \sqrt3/2)$.

## Lines in a conic

A line meets a conic in at most two points, since @eq:cnq-restrict has at most two roots, unless the whole line lies in the conic. The next lemma says when that happens. We write $\ell$ for a polynomial of degree $1$ and for its line $Z(\ell)$.

::: lemma lem:cnq-line-in-conic (A line in a conic)
If a conic $q$ is zero at three points of a line $\ell$, then $q = \ell m$ for a polynomial $m$ of degree at most $1$. In particular $q$ is zero on all of $\ell$, and $q$ is degenerate.
:::

::: proof
Choose affine coordinates with $\ell = x_2$, by @eq:cnq-change. Then $q(x_1, 0) = a_{11} x_1^2 + 2 b_1 x_1 + c$ has three roots, so $a_{11} = b_1 = c = 0$, and $q = x_2 (2 a_{12} x_1 + a_{22} x_2 + 2 b_2)$.
:::

A polynomial of degree at most $1$ that is zero at three points that are not on one line is zero, and one that is zero at two points $P \ne Q$ is a multiple of the polynomial of the line $PQ$. We use these two facts below.

## The conic through five points

::: theorem thm:cnq-five-points (Five points fix a conic)
Let $P_1, \dots, P_5$ be five different points of the plane.

1. There is a conic through the five points.
2. If no four of them lie on a line, this conic is unique up to a factor.
3. If no three of them lie on a line, this conic is nondegenerate. If three of them lie on a line, each conic through them is degenerate.
:::

::: proof
For part 1, the condition $q(P_i) = 0$ is a linear equation for the six coefficients of $q$. Five equations in six unknowns have a solution $q \ne 0$. If its quadratic part is $0$, then $q$ is a polynomial of degree $1$, since a nonzero constant has no zeros. So the five points lie on the line $Z(q)$, and the double line $q^2$ is a conic through them.

For part 2, let $q_1$ and $q_2$ be conics through the five points that are not multiples of each other. Suppose first that three points lie on a line, say $P_1$, $P_2$, $P_3$ on $\ell$. By @lem:cnq-line-in-conic, $q_1 = \ell m_1$ and $q_2 = \ell m_2$. The points $P_4$ and $P_5$ are not on $\ell$, since no four points lie on a line. So $m_1$ and $m_2$ are zero at $P_4$ and $P_5$, and both are multiples of the polynomial of the line $P_4 P_5$. Then $q_1$ and $q_2$ are multiples of each other, which is false. Suppose next that no three points lie on a line. Choose a point $X$ on the line $\ell = P_1 P_2$ other than $P_1$ and $P_2$. Some $q = s q_1 + t q_2$ with $(s, t) \ne (0, 0)$ is zero at $X$, since that is one linear equation for $s$ and $t$, and $q \ne 0$. Now $q$ is zero at $P_1$, $P_2$ and $X$ on $\ell$. As in the proof of the lemma, $q = \ell m$ with $m$ of degree at most $1$. The points $P_3$, $P_4$, $P_5$ are not on $\ell$, so $m$ is zero at these three points, which are not on one line. So $m = 0$ and $q = 0$, which is false.

For part 3, recall from @sec:cnq-matrices that the real points of a degenerate conic lie on at most two lines. If the conic through the five points were degenerate, three of the points would lie on one of these lines. Conversely, if three of the points lie on a line, each conic through them contains the line by @lem:cnq-line-in-conic.
:::

In part 2 the condition is needed: if $P_1, \dots, P_4$ lie on a line $\ell$, each product $\ell m$ with a line $m$ through $P_5$ is a conic through the five points. To compute the conic, solve the five equations. A neat way to write the answer is a determinant: the conic through $P_1, \dots, P_5$ is
$$ \det \begin{pmatrix} x^2 & xy & y^2 & x & y & 1 \\ x_1^2 & x_1 y_1 & y_1^2 & x_1 & y_1 & 1 \\ \vdots & & & & & \vdots \\ x_5^2 & x_5 y_5 & y_5^2 & x_5 & y_5 & 1 \end{pmatrix} = 0 , $$
with $P_i = (x_i, y_i)$, since the determinant is zero when $(x, y)$ is one of the $P_i$. If the conic is unique, this determinant is not the zero polynomial (@exr:cnq-five-det).

::: example ex:cnq-five-points (The conic through five points)
Let $P_1 = (0, 0)$, $P_2 = (3, 1)$, $P_3 = (1, 3)$, $P_4 = (-1, 2)$, $P_5 = (2, -1)$, and write $q = a x^2 + h xy + a' y^2 + d x + e y + c$. The point $P_1$ gives $c = 0$. Swapping $x$ and $y$ swaps $P_2$ with $P_3$ and $P_4$ with $P_5$, so the conic is symmetric, with $a' = a$ and $e = d$. The other points give
$$ 10 a + 3 h + 4 d = 0 , \qquad 5 a - 2 h + d = 0 . $$
With $a = 11$ the solution is $h = 10$ and $d = -35$. So the conic is $11 x^2 + 10 xy + 11 y^2 - 35 x - 35 y = 0$. Its quadratic part has $\det A = 121 - 25 = 96 > 0$, and $\det \hat A = -3675$ has the sign opposite to $a_{11}$, so it is an ellipse by @sec:cnq-affine. No three of the points lie on a line, as part 3 of the theorem needs.
:::

::: figure fig:cnq-five-points {fig=g2-cnq-five-points width=0.5}
The five points $P_1, \dots, P_5$ of @ex:cnq-five-points, no three on a line, and the ellipse $11 x^2 + 10 xy + 11 y^2 - 35 x - 35 y = 0$ through them.
:::

## Pencils of conics

Four points, one fewer than five, leave one ratio free. So the conics through four points form a family with one parameter.

::: definition def:cnq-pencil (Pencil of conics)
Let $q_1$ and $q_2$ be conics that are not multiples of each other. The **pencil of conics** spanned by $q_1$ and $q_2$ is the family of the polynomials $s q_1 + t q_2$, with $(s, t) \ne (0, 0)$ and up to a factor.
:::

Each member of the pencil passes through each common point of $q_1$ and $q_2$. A member can have the quadratic part $0$, as $x^2 + y$ and $x^2$ give the member $y$. This happens for at most one ratio $s : t$.

::: proposition prop:cnq-pencil (The pencil through four points)
Let $P_1, \dots, P_4$ be four points, no three on a line, and let $\ell_{ij}$ be the polynomial of the line $P_i P_j$. The conics through the four points are the members of the pencil spanned by $\ell_{12} \ell_{34}$ and $\ell_{13} \ell_{24}$. Each member is a conic, and exactly three members are degenerate: the pairs of lines $\ell_{12} \ell_{34}$, $\ell_{13} \ell_{24}$ and $\ell_{14} \ell_{23}$.
:::

::: proof
The polynomials of degree at most $2$ that are zero at the four points form the null space of a $4 \times 6$ matrix. Its rows are independent. Indeed, $\ell_{23} \ell_{24}$ is zero at $P_2$, $P_3$, $P_4$ but not at $P_1$, since $P_1$ is on neither line, so the row of $P_1$ is not a combination of the others. The same holds for each point. So the null space has the dimension $6 - 4 = 2$. It contains $q_1 = \ell_{12} \ell_{34}$ and $q_2 = \ell_{13} \ell_{24}$. They are not multiples of each other: $q_1$ is zero on the line $\ell_{12}$, but on this line $q_2$ is zero only at $P_1$ and $P_2$. So $q_1$ and $q_2$ span the null space. A member with the quadratic part $0$ would be a polynomial of degree at most $1$ that is zero at four points not on one line, so it would be $0$. So each member is a conic.

Let $q$ be a degenerate member. By @sec:cnq-matrices its real points lie on at most two lines. These lines contain the four points, and no three points lie on one line, so each line contains exactly two of them, say $P_1$, $P_2$ on the first and $P_3$, $P_4$ on the second. By @lem:cnq-line-in-conic, $q = \ell_{12} m$, and $m$ is zero at $P_3$ and $P_4$. So $q$ is a multiple of $\ell_{12} \ell_{34}$. The three ways to split the four points into two pairs give the three degenerate members.
:::

In matrix terms, the member $s q_1 + t q_2$ has the matrix $s \hat A_1 + t \hat A_2$, and $\det(s \hat A_1 + t \hat A_2)$ is a homogeneous polynomial of degree $3$ in $s$ and $t$. Its three roots $s : t$ are the three degenerate members.

::: example ex:cnq-pencil (The pencil through the corners of a square)
Let the four points be $(\pm 1, \pm 1)$. The pairs of lines $x^2 - 1$ and $y^2 - 1$ pass through them, so the pencil is $s (x^2 - 1) + t (y^2 - 1)$, with the matrix $\operatorname{diag}(s, t, -s - t)$ and the determinant $-s t (s + t)$. The roots $t = 0$, $s = 0$ and $s = -t$ give the two vertical lines, the two horizontal lines and the two diagonals $x^2 - y^2$. For $s t > 0$ the member is an ellipse, the circle $x^2 + y^2 = 2$ when $s = t$. For $s t < 0$ and $s \ne -t$ it is a hyperbola. @fig:cnq-pencil shows the pencil.
:::

::: figure fig:cnq-pencil {fig=g2-cnq-pencil width=0.9}
The pencil of conics through the four points $(\pm 1, \pm 1)$. (a) Its three degenerate members: two vertical lines, two horizontal lines and the two diagonals. (b) Some other members: a circle and two ellipses, drawn solid, and four hyperbolas, drawn dashed.
:::

The pencil gives a second way to find the conic through five points $P_1, \dots, P_5$, no three on a line: it is the member of the pencil through $P_1, \dots, P_4$ that passes through $P_5$, namely
$$ q = q_2(P_5) \, q_1 - q_1(P_5) \, q_2 , \qquad q_1 = \ell_{12} \ell_{34} , \quad q_2 = \ell_{13} \ell_{24} . $$

::: check chk:cnq-five-points
1. Find the tangent line of the ellipse $x^2 + 4y^2 = 8$ at the point $(2, 1)$.
2. Is there a conic through $(0, 0)$, $(1, 0)$, $(2, 0)$, $(0, 1)$, $(1, 1)$? Is it unique?
3. Find the three degenerate members of the pencil through $(0, 0)$, $(1, 0)$, $(0, 1)$, $(1, 1)$.
:::
