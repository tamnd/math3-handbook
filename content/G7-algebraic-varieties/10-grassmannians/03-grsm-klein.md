---
title: The Klein quadric
---

For lines in $\mathbb{P}^3$ there are six coordinates and one equation. So all geometry of lines in space is geometry of points on one quadric in $\mathbb{P}^5$. This section writes the dictionary.

## When do two lines meet?

Let $L$ be the line through $[u]$ and $[v]$, and let $L'$ be the line through $[u']$ and $[v']$. They have a common point exactly when the four vectors in $k^4$ are linearly dependent. So we expand the determinant with the rows $u, v, u', v'$ by its first two rows. With the Plücker coordinates $p$ of $L$ and $p'$ of $L'$ we get
$$ \det(u, v, u', v') = p_{01}p'_{23} - p_{02}p'_{13} + p_{03}p'_{12} + p_{12}p'_{03} - p_{13}p'_{02} + p_{23}p'_{01} . $$ {#eq:grsm-bilinear}
We write $B(p, p')$ for the right side, for any two vectors $p, p' \in k^6$. Let $Q(p) = p_{01}p_{23} - p_{02}p_{13} + p_{03}p_{12}$ be the form of the Plücker relation. The two are related by
$$ B(p, p') = Q(p + p') - Q(p) - Q(p') , \qquad B(p, p) = 2Q(p) . $$ {#eq:grsm-polar}
So $B$ is the symmetric bilinear form that belongs to $Q$. If the characteristic is $2$, then $B(p, p) = 0$ for every $p$. For this reason we do not divide by $2$, and we keep $Q$ and $B$ apart.

::: proposition prop:grsm-klein (The Klein quadric)
1. $\mathrm{Gr}(2, 4) = V(Q) \subset \mathbb{P}^5$, and $V(Q)$ is a smooth hypersurface of dimension $4$, in every characteristic.
2. Two lines $L$ and $L'$ in $\mathbb{P}^3$ with the Plücker coordinates $p$ and $p'$ meet or are equal if and only if $B(p, p') = 0$.
3. For a point $a$ and a plane $h$ of $\mathbb{P}^3$ let $\Pi_a$ be the set of the lines through $a$ and $\Pi_h$ the set of the lines in $h$. These sets are planes in $\mathbb{P}^5$ that lie in $V(Q)$, and every plane that lies in $V(Q)$ is one of them.
:::

The hypersurface $V(Q)$ is the **Klein quadric**. The proof of part 3 also shows which lines of $\mathbb{P}^5$ lie in it. For a point $a$ in a plane $h$ the *pencil* $(a, h)$ is the set $\Pi_a \cap \Pi_h$ of the lines through $a$ in $h$. @fig:grsm-klein shows a pencil and @fig:grsm-planes the two kinds of planes.

::: figure fig:grsm-klein {fig=g7-grsm-klein width=0.92}
Points of the Klein quadric, drawn as a surface on the left, are lines of space on the right. The points $p$ and $q$ lie on a line inside the quadric, so the lines $p$ and $q$ of space meet. The points of the segment between them are lines of one pencil. The points $p$ and $r$ are not joined inside the quadric, and the lines are skew. A real picture of the quadric would have dimension $4$; the drawing shows a surface instead.
:::

::: proof
1. The equation is @thm:grsm-embedding. The partial derivatives of $Q$ are the six coordinates up to sign and order, for example $\partial Q/\partial p_{02} = -p_{13}$. They have no common zero in $\mathbb{P}^5$. So $Q$ is a smooth form, and $V(Q)$ is a smooth variety of pure dimension $4$ (@prop:tspc-smooth-form).
2. This is @eq:grsm-bilinear: the determinant is $0$ exactly when the two planes $\langle u, v \rangle$ and $\langle u', v' \rangle$ of $k^4$ have a common vector that is not $0$.
3. *They are planes.* Let $a = [w]$. The linear map $k^4 \to \Lambda^2 k^4$, $x \mapsto w \wedge x$, has the kernel $\langle w \rangle$, so its image has dimension $3$. The points of the image are the lines through $a$. For $h = \mathbb{P}(H)$ with $\dim H = 3$, the space $\Lambda^2 H$ has dimension $3$, and all its vectors are decomposable by @thm:wedge-decomposable. So its points are the lines in $h$.

   *There are no others.* Let $E \subset V(Q)$ be a plane, and let $p, q$ be two different points of $E$. Then $Q$ is $0$ at $p$, at $q$ and at $p + q$, so $B(p, q) = 0$ by @eq:grsm-polar. Hence any two lines of the family $E$ meet. Fix two different lines $p$ and $q$ of $E$. Let $a$ be their common point and $h$ the plane that contains both, with $a = [w]$, $p = w \wedge x$ and $q = w \wedge y$. The points $sp + tq = w \wedge (sx + ty)$ are the lines of the pencil $(a, h)$. So the line of $\mathbb{P}^5$ through $p$ and $q$ is a pencil.

   Now let $l \in E$ be a line outside this pencil. It meets $p$ and $q$. Either it passes through $a$, or it meets $p$ and $q$ in two different points and lies in $h$. In the first case $p, q, l$ lie in the plane $\Pi_a$. They span the plane $E$, so $E = \Pi_a$. In the second case $E = \Pi_h$ in the same way.
:::

::: figure fig:grsm-planes {fig=g7-grsm-planes width=0.9}
The two kinds of planes in the Klein quadric. Left, lines through a point $a$. Right, lines in a plane $h$. In each family any two lines meet, and each family is a projective plane of lines.
:::

So the Klein quadric contains two families of planes, one for the points and one for the planes of $\mathbb{P}^3$. Two planes of the same family have exactly one common point: through two different points $a \ne b$ there is one line, and two planes $h \ne h'$ meet in one line. Two planes $\Pi_a$ and $\Pi_h$ of different families are disjoint if $a \notin h$. If $a \in h$, their intersection is a pencil, a line of $\mathbb{P}^5$. In the proof we have also seen that each line inside the quadric is a pencil: any two of its points span it.

## The lines that meet a given line

::: example ex:grsm-four-equations (The four lines again)
We translate @ex:grsm-golden. The coordinates of $\mathbb{P}^3$ are $x_0 = u_0$, $x_1 = u_1$, $x_2 = v_0$, $x_3 = v_1$. Let the matrix $A$ have the rows $(a, b)$ and $(c, d)$. The line $L_4 : u = Av$ goes through $[a : c : 1 : 0]$ and $[b : d : 0 : 1]$. The Plücker coordinates, in the order $p_{01}, p_{02}, p_{03}, p_{12}, p_{13}, p_{23}$, are
$$ L_1 : (0, 0, 0, 0, 0, 1) , \quad L_2 : (1, 0, 0, 0, 0, 0) , \quad L_3 : (1, 0, 1, -1, 0, 1) , \quad L_4 : (ad - bc, -b, a, -d, c, 1) . $$
By @prop:grsm-klein a line $p$ meets $L_1$ if and only if $p_{01} = 0$, it meets $L_2$ if and only if $p_{23} = 0$, and then it meets $L_3$ if and only if $p_{03} = p_{12}$. So the transversals of the first three lines are the points of the conic
$$ p_{01} = p_{23} = 0 , \qquad p_{03} = p_{12} , \qquad p_{02}p_{13} = p_{03}^2 . $$
The line $T_a$ of @eq:grsm-transversal with $a = (s, t)$ is the point $p_{02} = s^2$, $p_{03} = p_{12} = st$, $p_{13} = t^2$ of this conic. The condition for $L_4$ becomes
$$ -c\,s^2 + (a - d)\,st + b\,t^2 = 0 . $$
This is a form of degree $2$ in $s$ and $t$. For the golden ratio matrix it is $-s^2 + st + t^2$, with the zeros $s/t = \varphi$ and $s/t = 1 - \varphi$ again.
:::

For a fixed line $L$ with the coordinates $p$, the condition $B(p, x) = 0$ is one linear equation in $x$, and it is not $0$. So the lines that meet $L$ form the intersection of the Klein quadric with a hyperplane of $\mathbb{P}^5$. This hyperplane contains the point $p$ itself. The derivatives of $Q$ at $p$ are the coefficients of the linear form $B(p, x)$. So the hyperplane is the projective tangent space of the quadric at $p$ (@def:tspc-projective). Points of the quadric with the same tangent space are equal. @exr:grsm-cone shows that the intersection has one singular point, namely $p$.

Not every hyperplane arises in this way. Hyperplanes of $\mathbb{P}^5$ have the form $B(q, x) = 0$ with a point $q \in \mathbb{P}^5$. If $q$ is not on the quadric, the hyperplane is not tangent to it at any point. So by @prop:tspc-transversal it cuts out a smooth variety, a family of lines of dimension $3$. In the nineteenth century the families of lines with one linear equation were called linear complexes.

::: check chk:grsm-klein
1. Do the lines with the coordinates $(1, 0, 0, 0, 1, 0)$ and $(0, 0, 1, 0, 1, 0)$ exist, in the order of @ex:grsm-four-equations? Do they meet?
2. Three lines in $\mathbb{P}^3$ meet each other pairwise. Show that they pass through one point or lie in one plane.
3. How many planes of the Klein quadric contain a given point of it, and what do they mean for the line in space?
:::
