---
title: A tower of straight rods
---

Some cooling towers of power stations are made of straight steel rods. The surface bends in two directions, and still each rod is straight. @fig:shlt-rods shows the shape, a hyperboloid of one sheet. Here is its equation:
$$ x^2 + y^2 = z^2 + 1. $$ {#eq:shlt-tower}
Its points with $z = 0$ form the unit circle, and the surface gets wider above and below. In this section we find all lines on the surface. Then we complete the surface in projective space. There we find one sentence about points and lines that holds for this surface, and the rest of the chapter takes this sentence as an axiom.

## Two lines through each point

::: example ex:shlt-tower-lines (The lines of the tower)
Let $(a, b, c)$ be a point of the surface @eq:shlt-tower, and let $(a + t d_1, b + t d_2, c + t d_3)$ with $t \in \mathbb{R}$ be a line through it. We put this point into the equation and use $a^2 + b^2 = c^2 + 1$. This gives
$$ t^2 (d_1^2 + d_2^2 - d_3^2) + 2 t (a d_1 + b d_2 - c d_3) = 0. $$
The line lies on the surface if and only if this holds for all $t$, so if and only if both brackets are $0$. If $d_3 = 0$, then the first bracket gives $d_1 = d_2 = 0$, which is not a direction. So no line of the surface is horizontal, and we can take $d_3 = 1$. Then the conditions are
$$ d_1^2 + d_2^2 = 1, \qquad a d_1 + b d_2 = c. $$
In the plane with the coordinates $d_1, d_2$ the first condition is the unit circle, and the second one is a line. The distance of this line from the origin is $|c| / \sqrt{a^2 + b^2} = |c| / \sqrt{1 + c^2}$, and this is less than $1$. So the line cuts the circle in exactly two points. Each point of the surface lies on exactly two lines of the surface.

At $(1, 0, 0)$ the conditions are $d_1 = 0$ and $d_2 = \pm 1$. The two lines are $(1, t, t)$ and $(1, t, -t)$.
:::

The lines with the direction $(-\sin \theta, \cos \theta, 1)$ through the point $(\cos \theta, \sin \theta, 0)$ of the circle form one family. The lines with the direction $(\sin \theta, -\cos \theta, 1)$ through the same points form the other family. @fig:shlt-rods shows some of each.

## A point and a line

Now take the line $L = \{ (1, t, t) \}$ and the point $p = (-1, 0, 0)$, which is not on $L$. Which points of $L$ can we join to $p$ by a line of the surface? By the example, the lines through $p$ have $d_1 = 0$ and $d_2 = \pm 1$. They are $(-1, t, t)$ and $(-1, -t, t)$. The first one has the direction of $L$, so it is parallel to $L$. The second one does not meet $L$, since its first coordinate is $-1$. So no point of $L$ is joined to $p$.

In projective space this changes. We write the points of $\mathbf{P}^3(\mathbb{R})$ as $(x : y : z : w)$, and the points with $w \ne 0$ as $(x, y, z)$. The completion of the surface is the quadric
$$ x^2 + y^2 = z^2 + w^2. $$ {#eq:shlt-tower-projective}
The line $L$ becomes the set of the points $(1 : t : t : 1)$ together with the point $(0 : 1 : 1 : 0)$ at infinity. The parallel line $(-1 : t : t : 1)$ has the same point at infinity. So in the completion the point $p$ is joined to exactly one point of $L$, and the two families of lines now behave in the same way. To see all of this at once, we change the coordinates.

## The grid

Let $u_1 = x - z$, $v_1 = x + z$, $u_2 = w - y$ and $v_2 = w + y$. Then $u_1 v_1 = x^2 - z^2$ and $u_2 v_2 = w^2 - y^2$, so @eq:shlt-tower-projective is the equation
$$ u_1 v_1 = u_2 v_2. $$ {#eq:shlt-grid}
The change of coordinates can be inverted if $2 \ne 0$ in the field, since $x = (u_1 + v_1)/2$ and so on. The quadric @eq:shlt-grid makes sense over each field $F$. We write $\mathbf{P}^1(F)$ for the points $(a : b)$ of the projective line.

::: example ex:shlt-grid (The quadric is a grid)
The map
$$ \big( (a : b), (c : d) \big) \mapsto (u_1 : v_1 : u_2 : v_2) = (a c : b d : a d : b c) $$
is a bijection from $\mathbf{P}^1(F) \times \mathbf{P}^1(F)$ onto the points of @eq:shlt-grid. Indeed, both sides of @eq:shlt-grid are $abcd$, so the image is on the quadric. Conversely, let $(u_1 : v_1 : u_2 : v_2)$ be on the quadric. If $u_1 \ne 0$, then a preimage has $a c \ne 0$, and we can take $a = c = 1$. Then $d = u_2 / u_1$ and $b = v_2 / u_1$, so the only preimage is $((u_1 : v_2), (u_1 : u_2))$. Its image is $u_1 \cdot (u_1 : u_2 v_2 / u_1 : u_2 : v_2)$, and this is the given point, since $u_2 v_2 / u_1 = v_1$. If $u_1 = 0$, then one of $v_1, u_2, v_2$ is not $0$, and the same computation with this coordinate in the place of $u_1$ finds the only preimage.

For a fixed $(a : b)$ the image of $\{(a : b)\} \times \mathbf{P}^1(F)$ is the set of the points $(ac : bd : ad : bc)$, and this depends linearly on $(c, d)$. So it is a line of $\mathbf{P}^3(F)$, and the same holds for $\mathbf{P}^1(F) \times \{(c : d)\}$. We call these lines the rows and the columns.

There are no other lines on the quadric. Let $B(X, X') = u_1 v_1' + u_1' v_1 - u_2 v_2' - u_2' v_2$, so that $Q(X + \lambda X') = Q(X) + \lambda B(X, X') + \lambda^2 Q(X')$ for $Q = u_1 v_1 - u_2 v_2$. Let $X$ and $X'$ be the images of $((a : b), (c : d))$ and $((a' : b'), (c' : d'))$. A computation gives
$$ B(X, X') = (a b' - a' b)(c d' - c' d). $$
If the two points are in different rows and in different columns, then $B(X, X') \ne 0$. Then $Q(X + \lambda X') = \lambda B(X, X')$ is $0$ only for $\lambda = 0$, so the line $XX'$ meets the quadric only in $X$ and $X'$. A line on the quadric has $|F| + 1 \ge 3$ points, so any two of its points are in one row or in one column. So the line is this row or column.
:::

So the points of the quadric form a grid, as on a chess board with $|F| + 1$ rows and $|F| + 1$ columns. Each point lies on one row and on one column. Let $p$ be a point and $L$ a line with $p \notin L$. If $L$ is a row, then $L$ meets the column of $p$ in one point, and no other point of $L$ is on a line with $p$. If $L$ is a column, the same holds with the row of $p$. This is the sentence that we wanted:

> A point $p$ off a line $L$ is joined by a line to exactly one point of $L$.

Over the real numbers this explains the example of the point $(-1, 0, 0)$. Its row meets $L$ at infinity.

## Over a finite field

Let $F = \mathbb{F}_q$ with $q$ odd. By @ex:shlt-grid the quadric @eq:shlt-tower-projective has $(q + 1)^2$ points and $2(q + 1)$ lines, and each point is on two lines. The points with $w = 0$ satisfy $x^2 + y^2 = z^2$, a conic of the plane at infinity. In the coordinates of the grid, $w = 0$ means $u_2 = -v_2$, so $a d = -b c$. For each $(c : d)$ this has the one solution $(a : b) = (c : -d)$. So the conic has $q + 1$ points, one on each column. So $q(q + 1)$ points of the quadric have $w \ne 0$, and they are the points of the surface @eq:shlt-tower over $\mathbb{F}_q$.

::: example ex:shlt-grid-three (Over three elements)
Over $\mathbb{F}_3$ the quadric has $16$ points and $8$ lines, and $12$ of the points lie on the surface $x^2 + y^2 = z^2 + 1$ in $\mathbb{F}_3^3$. One of them is $(1, 1, 1)$, since $1 + 1 = 1 + 1$. The program of this chapter finds these numbers also for $q = 5, 7, 9$. It checks that each point is on two lines, and that a point off a line is joined to exactly one of its points.
:::

In the chess board the word "exactly one" looks special to the grid. For other quadrics it must be weakened. On the quadric $x_1 y_1 + x_2 y_2 + x_3 y_3 = 0$ in $\mathbf{P}^5(F)$ there are planes, and a point in such a plane is joined to all points of each line in it. But the weak form holds for all quadrics: a point off a line is joined to one point of it or to all of its points. This is the axiom of the next section.

::: check chk:shlt-opening
1. Find the two lines of the surface @eq:shlt-tower through $(0, 1, 0)$.
2. How many points and lines has the quadric @eq:shlt-tower-projective over $\mathbb{F}_5$? How many of its points have $w \ne 0$?
3. In the grid, let $p$ be a point on the line $L$. Which points of $L$ are joined to $p$ by a line?
:::
