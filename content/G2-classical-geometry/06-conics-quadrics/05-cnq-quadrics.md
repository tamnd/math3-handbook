---
title: Quadrics in space
---

In space the same method works with one more variable. The matrices grow to $3$ by $3$ and $4$ by $4$, and the list of classes grows to seventeen.

::: definition def:cnq-quadric (Quadric)
A **quadric** is a polynomial $F(x) = x^T A x + 2 k^T x + f$ in $x = (x, y, z)^T$, with a real symmetric $3$ by $3$ matrix $A \ne 0$, a vector $k \in \mathbb{R}^3$ and a number $f$, up to a nonzero factor. Its matrix is the $4$ by $4$ matrix
$$\hat{A} = \begin{pmatrix} A & k \\ k^T & f \end{pmatrix},$$
and $F(x) = \hat{x}^T \hat{A} \hat{x}$ with $\hat{x} = (x, y, z, 1)^T$. The points of the quadric are the solutions of $F = 0$.
:::

An affine map of space changes $A$ and $\hat{A}$ to congruent matrices, as in @sec:cnq-matrices, and Sylvester's law gives the same invariant: the pair of signatures, up to a swap of both.

::: theorem thm:cnq-quadric-classification (Affine classification of quadrics)
Each quadric is affinely equivalent to exactly one of the seventeen quadrics of the table, up to a nonzero factor.

| | Normal form | Points | $\operatorname{sig} A$ | $\operatorname{sig} \hat{A}$ |
| --- | --- | --- | --- | --- |
| 1 | $x^2 + y^2 + z^2 = 1$ | ellipsoid | $(3, 0)$ | $(3, 1)$ |
| 2 | $x^2 + y^2 + z^2 = -1$ | none | $(3, 0)$ | $(4, 0)$ |
| 3 | $x^2 + y^2 - z^2 = 1$ | hyperboloid of one sheet | $(2, 1)$ | $(2, 2)$ |
| 4 | $x^2 + y^2 - z^2 = -1$ | hyperboloid of two sheets | $(2, 1)$ | $(3, 1)$ |
| 5 | $x^2 + y^2 + z^2 = 0$ | one point | $(3, 0)$ | $(3, 0)$ |
| 6 | $x^2 + y^2 - z^2 = 0$ | cone | $(2, 1)$ | $(2, 1)$ |
| 7 | $x^2 + y^2 = z$ | elliptic paraboloid | $(2, 0)$ | $(3, 1)$ |
| 8 | $x^2 - y^2 = z$ | hyperbolic paraboloid | $(1, 1)$ | $(2, 2)$ |
| 9 | $x^2 + y^2 = 1$ | elliptic cylinder | $(2, 0)$ | $(2, 1)$ |
| 10 | $x^2 + y^2 = -1$ | none | $(2, 0)$ | $(3, 0)$ |
| 11 | $x^2 - y^2 = 1$ | hyperbolic cylinder | $(1, 1)$ | $(1, 2)$ |
| 12 | $x^2 + y^2 = 0$ | a line | $(2, 0)$ | $(2, 0)$ |
| 13 | $x^2 - y^2 = 0$ | two crossing planes | $(1, 1)$ | $(1, 1)$ |
| 14 | $x^2 = y$ | parabolic cylinder | $(1, 0)$ | $(2, 1)$ |
| 15 | $x^2 = 1$ | two parallel planes | $(1, 0)$ | $(1, 1)$ |
| 16 | $x^2 = -1$ | none | $(1, 0)$ | $(2, 0)$ |
| 17 | $x^2 = 0$ | a double plane | $(1, 0)$ | $(1, 0)$ |
:::

::: proof
The proof is the proof of @thm:cnq-affine-classification with three variables. Diagonalize $A$ by a rotation and complete the squares in the variables with nonzero eigenvalues. If $A$ has rank $3$, this gives $\pm x^2 \pm y^2 \pm z^2 + c$, and scaling gives rows 1 to 6. If $A$ has rank $2$, we get $\lambda_1 x^2 + \lambda_2 y^2 + 2 k_3 z + c$. For $k_3 \ne 0$ a translation in $z$ removes $c$, and scaling gives row 7 or row 8; for $k_3 = 0$ we get rows 9 to 13. If $A$ has rank $1$, we get $\lambda x^2 + 2k_2 y + 2k_3 z + c$. A rotation in the $(y, z)$-plane turns $(k_2, k_3)$ into $(\sqrt{k_2^2 + k_3^2}, 0)$. Then row 14 comes from $k_2 \ne 0$, and rows 15 to 17 come from $k_2 = k_3 = 0$. The seventeen pairs of signatures are distinct, also up to the swap, so the rows are not equivalent.
:::

The five rows with real points and $\det \hat{A} \ne 0$ have names, and @fig:cnq-quadrics shows them. A quadric affinely equivalent to row 1 is an **ellipsoid**, to row 3 a **hyperboloid of one sheet**, to row 4 a **hyperboloid of two sheets**, to row 7 an **elliptic paraboloid** and to row 8 a **hyperbolic paraboloid**. The sections of these surfaces by planes are conics. For example, the planes $z = c$ cut the hyperboloid $x^2 + y^2 - z^2 = 1$ in circles, and the plane $y = 0$ cuts it in the hyperbola $x^2 - z^2 = 1$. The hyperbolic paraboloid $z = x^2 - y^2$ is also called a saddle, and the rotation by $45^\circ$ about the $z$-axis with $x = (u - v)/\sqrt{2}$, $y = (u + v)/\sqrt{2}$ turns $x^2 - y^2$ into $-2uv$, so the saddle $z = xy$ is also in row 8.

::: figure fig:cnq-quadrics {fig=g2-cnq-quadrics width=1.0}
The five nondegenerate quadrics with real points, drawn with curves on each surface. Top: an ellipsoid, a hyperboloid of one sheet and a hyperboloid of two sheets. Bottom: an elliptic paraboloid and a hyperbolic paraboloid.
:::

## Lines on quadrics

A cylinder and a cone are unions of lines. Two of the five surfaces of @fig:cnq-quadrics also contain lines, although they curve in two directions.

::: definition def:cnq-ruling (Ruling)
A **ruling** of a surface $S$ is a family of lines in $S$ such that each point of $S$ lies on exactly one line of the family.
:::

::: theorem thm:cnq-rulings (Two rulings)
The hyperboloid of one sheet $x^2 + y^2 - z^2 = 1$ and the saddle $z = xy$ each have two rulings. Through each point of these surfaces pass exactly two lines in the surface, one from each ruling.
:::

::: proof
The saddle. The lines $x = \lambda$, $z = \lambda y$ for $\lambda \in \mathbb{R}$ lie in the surface, and the point $(x_0, y_0, x_0 y_0)$ lies on the line with $\lambda = x_0$ only. The same holds for the lines $y = \mu$, $z = \mu x$. Let $p + t v$ be a line in the surface. Then $p_z + t v_z = (p_x + t v_x)(p_y + t v_y)$ for all $t$, and the coefficient of $t^2$ gives $v_x v_y = 0$. If $v_x = 0$ the line lies in a plane $x = \lambda$ and is a line of the first family; if $v_y = 0$ it is a line of the second.

The hyperboloid. Write a point as $(q, z)$ with $q \in \mathbb{R}^2$, and let $J$ be the rotation of $\mathbb{R}^2$ by $90^\circ$. A horizontal line $(q + t u, z)$ is not in the surface, since $|q + tu|^2 - z^2$ has the coefficient $|u|^2 \ne 0$ at $t^2$. So we can write a line through $(q, z)$ as $(q + t u, z + t)$, and on it
$$|q + tu|^2 - (z + t)^2 = |q|^2 - z^2 + 2t (q \cdot u - z) + t^2 (|u|^2 - 1).$$
The line lies in the surface if and only if $|u| = 1$ and $q \cdot u = z$. On the surface $|q|^2 = 1 + z^2$, so $|z| < |q|$, and the line $q \cdot u = z$ of $\mathbb{R}^2$ meets the unit circle at two points:
$$u_\pm = \frac{z q \pm J q}{1 + z^2}.$$
So exactly two lines of the surface pass through $(q, z)$. For the point $(\cos\varphi, \sin\varphi, 0)$ of the waist circle they have the directions $(\mp\sin\varphi, \pm\cos\varphi, 1)$. On the line through this point with direction $(-\sin\varphi, \cos\varphi, 1)$, a computation gives $u_+ = (-\sin\varphi, \cos\varphi)$ at each point. So the lines with the direction $(u_+, 1)$ form one family, and each point lies on exactly one of them. The lines with the direction $(u_-, 1)$ form the second ruling in the same way.
:::

::: figure fig:cnq-rulings {fig=g2-cnq-rulings width=1.0}
Left: sixteen lines of each ruling of the hyperboloid $x^2 + y^2 - z^2 = 1$, through equally spaced points of the waist circle. Right: the lines $x = \lambda$, $z = \lambda y$ and $y = \mu$, $z = \mu x$ on the saddle $z = xy$.
:::

Builders use these lines. A cooling tower can have the form of a hyperboloid of one sheet, and its frame can be made of straight steel bars, as in @fig:cnq-rulings.

::: check chk:cnq-quadrics
1. Find the affine class of the quadric $x^2 + y^2 - z^2 - 2z$.
2. Explain why an ellipsoid contains no line.
3. Find the two lines of the saddle $z = xy$ through the point $(1, 1, 1)$.
:::
