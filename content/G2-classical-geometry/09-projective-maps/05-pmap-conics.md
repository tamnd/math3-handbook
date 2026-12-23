---
title: Conics in the projective plane
---

In the affine plane, the ellipse, the parabola and the hyperbola are three kinds of curve. In the projective plane they become one curve, seen in three affine charts. In this section $F$ is a field with $1 + 1 \ne 0$.

::: definition def:pmap-projective-conic (Projective conic)
Let $S$ be an invertible symmetric $3 \times 3$ matrix over $F$. The set $C_S = \{[x] \in \mathbf{P}^2(F) : x^{\mathsf T} S x = 0\}$ is a **projective conic** if it is not empty. We call $S$ a matrix of the conic.
:::

::: lean def:pmap-projective-conic
:::

The condition $x^{\mathsf T} S x = 0$ does not depend on the choice of $x$ in its class, because $(\lambda x)^{\mathsf T} S (\lambda x) = \lambda^2 x^{\mathsf T} S x$. The matrices $S$ and $\lambda S$ give the same conic. The real matrix $\operatorname{diag}(1, 1, -1)$ gives the circle $x^2 + y^2 = z^2$, which in the chart $z = 1$ is the unit circle.

A projective transformation $[A]$ maps $C_S$ to a conic. Indeed $y = Ax$ gives $x^{\mathsf T} S x = y^{\mathsf T} S' y$ with $S' = A^{-\mathsf T} S A^{-1}$, so $[A](C_S) = C_{S'}$. The matrix $S'$ is again symmetric and invertible.

::: theorem thm:pmap-conic-normal-form (One conic up to projective maps) {lean="none: the proof is long and is left to a later pass"}
Every projective conic over $F$ is the image of the conic $xz = y^2$ under a projective transformation.
:::

::: proof
Let $C = C_S$ and let $f(x) = x^{\mathsf T} S x$. Choose a point $P$ on $C$, and move it to $[1:0:0]$ by a projective transformation. Then $f$ has no $x^2$ term, so $f = x L(y, z) + g(y, z)$ with $L$ linear and $g$ quadratic. If $L = 0$ the first row of $S$ is zero, which is false. Choose $(y, z)$ with $L(y, z) \ne 0$ and put $x = -g(y, z)/L(y, z)$. This gives a second point $Q \ne P$ of $C$. Move $Q$ to $[0:0:1]$ by a projective transformation that fixes $[1:0:0]$.

Now $f$ has no $x^2$ and no $z^2$ term, so $f = s\,xz + t\,xy + u\,yz + v\,y^2$. Here $s \ne 0$, since otherwise the first row of $S$ is $(0, t/2, 0)$ and the third row is $(0, u/2, 0)$, and they are dependent. Expand the product
$$(sx + uy)\Big(z + \frac{t}{s}y\Big) = s\,xz + t\,xy + u\,yz + \frac{ut}{s}y^2.$$
With $X = sx + uy$, $Y = y$, $Z = z + (t/s)y$ and $w = v - ut/s$, we get $f = XZ + wY^2$. The change of coordinates is invertible. If $w = 0$, the form $XZ$ has the singular matrix with middle row zero, which is false. So $w \ne 0$, and with $X' = -X/w$ the conic is $X'Z = Y^2$.
:::

Over $\mathbb{R}$ the circle $x^2 + y^2 = z^2$ is a conic, so it is projectively the same as $xz = y^2$. The substitution $x \mapsto z - x$, $z \mapsto z + x$ shows this directly. Sylvester's law of inertia (@thm:form-sylvester) gives the same result from the other side: a real invertible $S$ with $C_S$ not empty has signature $(2, 1)$ or $(1, 2)$. So $S$ or $-S$ is congruent to $\operatorname{diag}(1, 1, -1)$.

In the chart $z = 1$, the circle is an ellipse. Other charts show other curves. The conic $xz = y^2$ in the chart $z = 1$ is the parabola $x = y^2$, and in the chart $y = 1$ it is the hyperbola $xz = 1$. In general, a conic is an ellipse, a parabola or a hyperbola in a chart when it meets the line at infinity of the chart in $0$, $1$ or $2$ points. You find the parabola and the hyperbola as images of a circle in @exr:pmap-affine-types.

::: proposition prop:pmap-conic-parametrization (Rational parametrization) {lean="none: this library has not stated it yet"}
The map $[s:t] \mapsto [s^2 : st : t^2]$ is a bijection from $\mathbf{P}^1(F)$ to the conic $xz = y^2$. So a conic over $\mathbb{F}_q$ has exactly $q + 1$ points.
:::

::: proof
The image lies on the conic, since $s^2 t^2 = (st)^2$. Let $[x:y:z]$ be on the conic. If $x \ne 0$, then $[x:y:z] = [x^2 : xy : xz] = [x^2 : xy : y^2]$, the image of $[x:y]$. If $x = 0$, then $y = 0$, and the point is $[0:0:1]$, the image of $[0:1]$. The image determines $[s:t]$: it is $[s^2 : st]$ when $s \ne 0$ and $[st : t^2]$ when $t \ne 0$. The count follows from @thm:pmap-conic-normal-form, since $\mathbf{P}^1(\mathbb{F}_q)$ has $q + 1$ points.
:::

The pencil of lines through a point $P$ is a line of the dual plane. So a projective map from the pencil at $P$ to the pencil at $Q$ makes sense.

::: theorem thm:pmap-steiner (Steiner's construction) {lean="none: the proof is long and is left to a later pass"}
Let $P \ne Q$ be points of $\mathbf{P}^2(F)$, and $\varphi$ a projective map from the pencil at $P$ to the pencil at $Q$ with $\varphi(PQ) \ne PQ$. Then the points $\ell \cap \varphi(\ell)$ form a projective conic through $P$ and $Q$. Every conic through $P$ and $Q$ arises in this way.
:::

::: proof
Take coordinates with $P = [1:0:0]$ and $Q = [0:0:1]$. The lines through $P$ are $[0:b:c]$, the lines through $Q$ are $[a:b:0]$, and $PQ$ is $[0:1:0]$, the line $y = 0$. Write $\varphi$ as $(b, c) \mapsto M(b, c)^{\mathsf T}$ for an invertible $2 \times 2$ matrix $M = (m_{ij})$.

A point $[x:y:z]$ lies on the line $[0:b:c]$ through $P$ for $[b:c] = [z:-y]$, and on the line $[a:b:0]$ through $Q$ for $[a:b] = [y:-x]$. So it lies on some pair $\ell$, $\varphi(\ell)$ exactly when $M(z, -y)^{\mathsf T}$ and $(y, -x)^{\mathsf T}$ are dependent:
$$m_{11}\,xz - m_{12}\,xy + m_{21}\,yz - m_{22}\,y^2 = 0.$$
The matrix $S$ of this form has $\det S = \tfrac14 m_{11} \det M$, and $\varphi(PQ) = PQ$ means $M(1, 0)^{\mathsf T} \in F(0, 1)^{\mathsf T}$, that is $m_{11} = 0$. So the locus is a conic exactly when $\varphi(PQ) \ne PQ$. It contains $P$ and $Q$.

Conversely, a conic through $P$ and $Q$ has, in these coordinates, an equation with no $x^2$ and no $z^2$ term. It has the form above for some $M$. Since $\det S \ne 0$, both $m_{11}$ and $\det M$ are not zero, so $M$ gives a projective map $\varphi$ with $\varphi(PQ) \ne PQ$.
:::

In @fig:pmap-steiner, the line $PX$ is paired with the line $QX$. Read the slopes of the lines as points of the projective line: the map between the slopes is a fractional linear map. Steiner took this construction as the definition of a conic [@steiner1832]. It needs no metric, and it gives the conic from two pencils and a projective map between them.

::: figure fig:pmap-steiner {fig=g2-pmap-steiner width=0.6}
Steiner's construction. Each line through $P$ is paired with a line through $Q$ by a projective map, and each pair meets at a point of the ellipse.
:::

::: check chk:pmap-conics
1. Write the matrix $S$ of the conic $xz = y^2$, and check that $\det S \ne 0$.
2. Over $\mathbb{R}$, is $x^2 + y^2 + z^2 = 0$ a projective conic?
3. How many points has the conic $x^2 + y^2 = z^2$ over $\mathbb{F}_5$? List them.
:::
