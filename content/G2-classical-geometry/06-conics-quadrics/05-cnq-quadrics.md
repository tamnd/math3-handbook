---
title: Quadrics in space
---

Turn the ellipse $x^2/4 + z^2 = 1$ about the $z$-axis. It sweeps out a closed surface shaped like a lentil, with the equation $(x^2 + y^2)/4 + z^2 = 1$. Turn the hyperbola $x^2 - z^2 = 1$ about the same axis, and you get a surface with a waist, $x^2 + y^2 - z^2 = 1$. Both equations have degree $2$ in three variables. The method of @sec:cnq-affine works for all such equations with one more variable: the matrices grow to $3 \times 3$ and $4 \times 4$, and the list of types grows from nine to seventeen.

::: definition def:cnq-quadric (Quadric)
A **quadric** is a polynomial
$$ q(x) = x^{\mathsf T} A x + 2 b^{\mathsf T} x + c $$
in $x = (x_1, x_2, x_3)$, with a symmetric $3 \times 3$ matrix $A \ne 0$, a vector $b \in \mathbb{R}^3$ and a number $c$, up to a nonzero factor. Its matrix is the symmetric $4 \times 4$ matrix
$$ \hat A = \begin{pmatrix} A & b \\ b^{\mathsf T} & c \end{pmatrix} , $$
and $q(x) = \hat x^{\mathsf T} \hat A \hat x$ with $\hat x = (x_1, x_2, x_3, 1)$. The set $Z(q)$ of the zeros of $q$ is the set of its points.
:::

An affine map $x = M x' + t$ of space changes the matrices to $\hat M^{\mathsf T} \hat A \hat M$ and $M^{\mathsf T} A M$, with the same computation as for @eq:cnq-change. So Sylvester's law of inertia gives the same invariant as in the plane. We choose the sign of $q$ by the rule of @sec:cnq-affine, and call the two signatures the signature pair of $q$.

::: theorem thm:cnq-quadric-classification (Affine classification of quadrics)
For each quadric there is an affine map that moves it, after a nonzero factor, to exactly one of the seventeen quadrics in the table. Two quadrics are moved to the same quadric exactly when they have the same signature pair.

| | Normal form | Points | Signature of $A$ | Signature of $\hat A$ |
| --- | --- | --- | --- | --- |
| 1 | $x^2 + y^2 + z^2 - 1$ | ellipsoid | $(3, 0)$ | $(3, 1)$ |
| 2 | $x^2 + y^2 + z^2 + 1$ | none | $(3, 0)$ | $(4, 0)$ |
| 3 | $x^2 + y^2 - z^2 - 1$ | hyperboloid of one sheet | $(2, 1)$ | $(2, 2)$ |
| 4 | $x^2 + y^2 - z^2 + 1$ | hyperboloid of two sheets | $(2, 1)$ | $(3, 1)$ |
| 5 | $x^2 + y^2 + z^2$ | one point | $(3, 0)$ | $(3, 0)$ |
| 6 | $x^2 + y^2 - z^2$ | cone | $(2, 1)$ | $(2, 1)$ |
| 7 | $x^2 + y^2 - z$ | elliptic paraboloid | $(2, 0)$ | $(3, 1)$ |
| 8 | $x^2 - y^2 - z$ | hyperbolic paraboloid | $(1, 1)$ | $(2, 2)$ |
| 9 | $x^2 + y^2 - 1$ | elliptic cylinder | $(2, 0)$ | $(2, 1)$ |
| 10 | $x^2 + y^2 + 1$ | none | $(2, 0)$ | $(3, 0)$ |
| 11 | $x^2 - y^2 - 1$ | hyperbolic cylinder | $(1, 1)$ | $(2, 1)$ |
| 12 | $x^2 + y^2$ | one line | $(2, 0)$ | $(2, 0)$ |
| 13 | $x^2 - y^2$ | two crossing planes | $(1, 1)$ | $(1, 1)$ |
| 14 | $x^2 - y$ | parabolic cylinder | $(1, 0)$ | $(2, 1)$ |
| 15 | $x^2 - 1$ | two parallel planes | $(1, 0)$ | $(1, 1)$ |
| 16 | $x^2 + 1$ | none | $(1, 0)$ | $(2, 0)$ |
| 17 | $x^2$ | double plane | $(1, 0)$ | $(1, 0)$ |
:::

::: proof
By the spectral theorem a rotation makes $A$ diagonal, $\operatorname{diag}(\lambda_1, \lambda_2, \lambda_3)$, with the nonzero eigenvalues first. Then complete the square in each variable $x_k$ with $\lambda_k \ne 0$. A scaling of each axis makes each nonzero $\lambda_k$ equal to $\pm 1$.

If $A$ has rank $3$, we get $\pm x^2 \pm y^2 \pm z^2 + k$. After a change of sign of $q$ and an order of the axes, the signs are $+ + +$ or $+ + -$. Scaling by $1/|k|$ when $k \ne 0$ gives rows 1 to 6. If $A$ has rank $2$, we get $\pm x^2 \pm y^2 + 2 \beta z + k$. If $\beta \ne 0$, a translation in $z$ removes $k$, and a scaling of $z$ gives row 7 or row 8. If $\beta = 0$, we get rows 9 to 13. If $A$ has rank $1$, we get $x^2 + 2 \beta_2 y + 2 \beta_3 z + k$. A rotation in the $(y, z)$-plane turns $(\beta_2, \beta_3)$ into $(\beta, 0)$ with $\beta = (\beta_2^2 + \beta_3^2)^{1/2}$. If $\beta \ne 0$, a translation and a scaling in $y$ give row 14. If $\beta = 0$, we get rows 15 to 17.

The signatures in the table can be read off as in the proof of @thm:cnq-affine-classification. The seventeen pairs are different, so no affine map moves one row to another. As in the plane, a quadric with a given signature pair moves to the row with that pair.
:::

A quadric that an affine map moves to row 1 is an **ellipsoid**, to row 3 a **hyperboloid of one sheet**, to row 4 a **hyperboloid of two sheets**, to row 7 an **elliptic paraboloid**, and to row 8 a **hyperbolic paraboloid**. These are the five rows with real points and $\det \hat A \ne 0$, and @fig:cnq-quadrics shows them. The other rows are cones, cylinders over the conics of @thm:cnq-affine-classification, and pairs of planes.

::: figure fig:cnq-quadrics {fig=g2-cnq-quadrics width=1.0}
The five nondegenerate quadrics with real points, with a net of curves on each surface. Top: an ellipsoid, a hyperboloid of one sheet and a hyperboloid of two sheets. Bottom: an elliptic paraboloid and a hyperbolic paraboloid.
:::

A plane cuts a quadric in a conic, or the plane lies in the quadric. To see this, write the plane as $x = p + s u + t v$ and put it into $q$: the result is a polynomial of degree at most $2$ in $s$ and $t$. For example, the planes $z = h$ cut the hyperboloid $x^2 + y^2 - z^2 = 1$ in the circles $x^2 + y^2 = 1 + h^2$, and the plane $y = 0$ cuts it in the hyperbola $x^2 - z^2 = 1$. The hyperbolic paraboloid $z = x^2 - y^2$ is also called a saddle. The rotation $x = (u - v)/\sqrt2$, $y = (u + v)/\sqrt2$ turns $x^2 - y^2$ into $-2uv$, so the saddle $z = xy$ is in row 8 too.

::: example ex:cnq-quadric-type (The type of a quadric)
Let $q = x^2 + 2y^2 + 2yz + 2z^2 - 4x + 3$. The block of $A$ in $y$ and $z$ has the rows $(2, 1)$ and $(1, 2)$, with the eigenvalues $3$ and $1$, so $A$ has the signature $(3, 0)$. The centre solves $A t = -b = (2, 0, 0)$, so $t = (2, 0, 0)$, and $q(t) = 4 - 8 + 3 = -1$. So $q = x'^{\mathsf T} A x' - 1$ around the centre, and $q$ is an ellipsoid.
:::

## Lines on quadrics

A cylinder and a cone are unions of lines. Two of the five surfaces of @fig:cnq-quadrics contain lines too, although they curve in two directions.

::: definition def:cnq-ruling (Ruling)
A **ruling** of a surface $S$ in $\mathbb{R}^3$ is a family of lines in $S$ such that each point of $S$ lies on exactly one line of the family.
:::

::: theorem thm:cnq-rulings (Two rulings)
The hyperboloid of one sheet $x^2 + y^2 - z^2 = 1$ and the saddle $z = xy$ each have two rulings. Through each point of each surface pass exactly two lines of the surface, one from each ruling.
:::

::: proof
First the saddle. The line $x = \lambda$, $z = \lambda y$ lies in the surface for each $\lambda \in \mathbb{R}$, and the point $(x_0, y_0, x_0 y_0)$ lies on the line with $\lambda = x_0$ and on no other. The lines $y = \mu$, $z = \mu x$ behave in the same way. Now let $p + t v$ be any line in the surface. Then $p_3 + t v_3 = (p_1 + t v_1)(p_2 + t v_2)$ for all $t$, and the coefficient of $t^2$ gives $v_1 v_2 = 0$. If $v_1 = 0$, the line lies in a plane $x = \lambda$, and it is the line $z = \lambda y$ of that plane. If $v_2 = 0$, it is a line of the second family.

Now the hyperboloid. Write a point of space as $(w, z)$ with $w \in \mathbb{R}^2$, and let $J$ be the rotation of $\mathbb{R}^2$ by $\pi/2$. A horizontal line $(w + t u, z)$ does not lie in the surface, since $|w + t u|^2 - z^2$ has the coefficient $|u|^2 \ne 0$ at $t^2$. So we can write each line through the point $(w, z)$ as $(w + t u, z + t)$, and on it
$$ |w + t u|^2 - (z + t)^2 - 1 = \bigl( |w|^2 - z^2 - 1 \bigr) + 2t (w \cdot u - z) + t^2 \bigl( |u|^2 - 1 \bigr) . $$
Let $(w, z)$ lie in the surface. Then the line lies in the surface exactly when $|u| = 1$ and $w \cdot u = z$. Since $|w|^2 = 1 + z^2 > z^2$, the line $w \cdot u = z$ of the $u$-plane has the distance $|z| / |w| < 1$ from $0$, so it meets the unit circle in two points:
$$ u_{\pm} = \frac{z w \pm J w}{1 + z^2} . $$
Indeed $w \cdot u_{\pm} = z |w|^2 / (1 + z^2) = z$, and $|u_{\pm}|^2 = (z^2 + 1) |w|^2 / (1 + z^2)^2 = 1$. So exactly two lines of the surface pass through each of its points.

At the point $(\cos\varphi, \sin\varphi, 0)$ of the waist circle, $u_{\pm} = \pm(-\sin\varphi, \cos\varphi)$. Follow the line through this point with the direction $(u_+, 1)$. Its point at the height $t$ is $w = (\cos\varphi - t \sin\varphi, \sin\varphi + t \cos\varphi)$, and a short computation gives $z w + J w = (1 + t^2)(-\sin\varphi, \cos\varphi)$. So the value of $u_+$ stays the same along the line, and in the same way $u_-$ stays the same along the line through the waist point with the direction $(u_-, 1)$. Let the first family be the lines through the points of the waist circle with the directions $(-\sin\varphi, \cos\varphi, 1)$. Let $X$ be a point of the surface, and let $L$ be the line of the surface through $X$ with the direction $(u_+(X), 1)$. It meets the plane $z = 0$ in a point $W$ of the waist circle. If $L$ had the direction $(u_-(W), 1)$, then $u_-$ would stay the same along $L$, and $L$ would have the direction $(u_-(X), 1) \ne (u_+(X), 1)$ at $X$. So $L$ is the line of the first family through $W$. Two lines of the first family through $X$ both have the direction $(u_+(X), 1)$, so they are equal. Hence the first family is a ruling. The lines with the direction $(u_-, 1)$ form the second ruling in the same way.
:::

@fig:cnq-rulings shows both rulings. Two lines of the same ruling of the hyperboloid never meet, and two lines of different rulings meet or are parallel (@exr:cnq-ruling-meet). A cooling tower or a water tower can have the shape of a hyperboloid of one sheet, and then its frame can be built from straight steel bars.

::: figure fig:cnq-rulings {fig=g2-cnq-rulings width=1.0}
Lines on quadrics. (a) Sixteen lines of each ruling of the hyperboloid $x^2 + y^2 - z^2 = 1$, through equally spaced points of the waist circle. (b) The lines $x = \lambda$, $z = \lambda y$ and $y = \mu$, $z = \mu x$ on the saddle $z = xy$.
:::

An ellipsoid contains no line, since it is bounded. A hyperboloid of two sheets and an elliptic paraboloid contain no line either (@exr:cnq-no-lines).

::: check chk:cnq-quadrics
1. Find the affine type of the quadric $x^2 + y^2 - z^2 - 2z$.
2. Find the two lines of the saddle $z = xy$ through the point $(1, 1, 1)$.
3. Which rows of @thm:cnq-quadric-classification have $\det \hat A > 0$?
:::
