---
title: Solutions
---

## Check yourself

::: answer chk:sie-rank
1. The Jacobian matrix is $\operatorname{diag}(2x, 1)$. Its rank is $2$ where $x \ne 0$ and $1$ on the line $x = 0$. So $F$ is a submersion exactly on the open set $\{ x \ne 0 \}$.
2. The velocity $(-\sin t, \cos t, 1)$ never vanishes, so the helix is an immersion. The differential of $x^2 + y^2$ has the matrix $(2x, 2y, 0)$, which is zero on the $z$-axis. So the map is not a submersion, though it is one on the complement of the $z$-axis.
3. An immersion needs a one to one linear map $T_pS^3 \to \mathbb{R}^2$, from a space of dimension $3$ to a space of dimension $2$. There is none.
:::

::: answer chk:sie-rank-theorem
1. $\varphi^{-1}(u, v) = (u - v^2, v)$, and $F \circ \varphi^{-1}(u, v) = u - v^2 + v^2 = u$.
2. Here $Q(x, y) = x + y$ and $\varphi(x, y) = (x + y, y)$. Then $F \circ \varphi^{-1}(u, y) = (u, u^2)$, so $\tilde{R}(u, y) = u^2$ and $S(u) = u^2$.
3. The rank of $x^3$ is $0$ at $0$ and $1$ elsewhere, so it is not constant near $0$. The form with $r = 0$ would make $F$ constant near $0$. The form with $r = 1$ would make $F = \psi^{-1} \circ \varphi$ a local diffeomorphism, with $F'(0) \ne 0$. Both are false.
:::

::: answer chk:sie-embeddings
1. No. The map is not smooth at $t = 0$, since $|t|$ is not differentiable there.
2. It is an injective immersion, and its inverse on the image is the angle in $(0, 2\pi)$, which is continuous on the circle minus $(1, 0)$. So it is a smooth embedding. It is not proper: the preimage of the compact circle is $(0, 2\pi)$, which is not compact.
3. Then $\gamma(t + 2) = \gamma(t)$, so $\gamma$ is not injective. Its image is a closed curve, the image of the embedding $[t] \mapsto \gamma(t)$ of the circle $\mathbb{R}/2\mathbb{Z}$, and it is not dense.
:::

::: answer chk:sie-submanifolds
1. The identity chart of $\mathbb{R}^2$ is a slice chart of dimension $1$ at each point, since it maps the axis to $\mathbb{R} \times 0$. Its chart $\hat\varphi$ is $(x, 0) \mapsto x$.
2. No. It is not open in $\mathbb{R}^2$ and not discrete, so its dimension would be $1$. By @prop:sie-tangent-subspace there would be a smooth curve $\gamma(t) = (\gamma_1(t), 0)$ in the half-line with $\gamma(0) = (0, 0)$ and $\gamma'(0) \ne 0$. But $\gamma_1 \ge 0$ and $\gamma_1(0) = 0$, so $\gamma_1$ has a minimum at $0$ and $\gamma_1'(0) = 0$.
3. The curve $t \mapsto (t, t^2)$ lies in $S$ and has the velocity $(1, 2)$ at $t = 1$. So $T_{(1,1)}S$ is the line of the vectors $(a, 2a)$.
:::

::: answer chk:sie-level-sets
1. The differential has the matrix $(2x, -2y)$, which vanishes only at the origin. Since $f(\mathbf{0}) = 0$, the value $0$ is critical and not regular. The level set $f^{-1}(1)$ does not contain the origin, so $1$ is a regular value.
2. $\dim O(4) = 4 \cdot 3/2 = 6$, and $\dim SL(3, \mathbb{R}) = 9 - 1 = 8$.
3. With $f(\mathbf{x}) = \lVert \mathbf{x} \rVert^2$, $df_{\mathbf{p}}(\mathbf{v}) = 2\,\mathbf{p} \cdot \mathbf{v}$. Its kernel is $\mathbf{p}^\perp$.
:::

::: answer chk:sie-submersions
1. $H(1/\sqrt{2}, i/\sqrt{2}) = \big( 2 \cdot \tfrac{1}{\sqrt{2}} \cdot \tfrac{-i}{\sqrt{2}}, \ \tfrac12 - \tfrac12 \big) = (-i, 0)$, the point $(0, -1, 0)$ of $S^2$.
2. No. At $(x, y) \in S^1$ the tangent line is spanned by $(-y, x)$, and the differential sends it to $-y$. This is zero at $(\pm 1, 0)$, which are critical points.
3. By @prop:sie-open-map the image would be open and compact, so closed. As $S^1 \times \mathbb{R}$ is connected, the image would be all of it. But $S^1 \times \mathbb{R}$ is not compact.
:::

::: answer chk:sie-immersed
1. Only at the origin. The set $E \setminus \{(0, 0)\}$ is open in both structures, and it is an embedded submanifold (@exr:sie-eight-not-submanifold). By the uniqueness in @thm:sie-slice-chart both structures restrict to the same structure on it, with the same tangent lines.
2. Yes. With the restricted topology and structure, the inclusion is the composite of the inclusion of an open subset, a local diffeomorphism, and the inclusion of $S$. Both are immersions.
3. Yes. As a map into $E_\beta$ it is $\beta$ composed with $t \mapsto t/2$, and $\beta$ is a diffeomorphism of $(-\pi, \pi)$ onto $E_\beta$.
:::

::: answer chk:sie-link-g3
1. It is $f^{-1}(4)$ for $f = x^2 + y^2 + z^2$. At $(0, 0, 2)$ the gradient is $(0, 0, 4)$, so the tangent plane is the set of vectors $(a, b, 0)$.
2. The map $(x, y, z) \mapsto (x, y, z - x^2 + y^2)$ is a diffeomorphism of $\mathbb{R}^3$ that maps the surface onto the plane $z = 0$.
:::

## Exercises

::: solution exr:sie-rank-square
In real coordinates $F(x, y) = (x^2 - y^2, 2xy)$, with the Jacobian matrix
$$ \begin{pmatrix} 2x & -2y \\ 2y & 2x \end{pmatrix} , \qquad \det = 4(x^2 + y^2) . $$
The rank is $2$ for $z \ne 0$ and $0$ at $z = 0$. By the inverse function theorem, $F$ is a local diffeomorphism on $\mathbb{C} \setminus \{0\}$. The only critical point is $0$, so the only critical value is $F(0) = 0$. Each $w \ne 0$ has the two square roots $\pm\sqrt{w}$, so $F^{-1}(w)$ has two points, and $F^{-1}(0) = \{0\}$ has one.
:::

::: solution exr:sie-torus-critical
For $c = 0$ the equation $(2 + \cos v)\sin u = 0$ means $\sin u = 0$, since $2 + \cos v \ge 1$. So $u = 0$ or $u = \pi$, and $h^{-1}(0)$ is the union of the two circles $v \mapsto X(0, v)$ and $v \mapsto X(\pi, v)$.

For $c = 2$ we need $\sin u = 2/(2 + \cos v)$, which is at most $1$ only when $\cos v \ge 0$. For $|v| < \pi/2$ there are two solutions $u$ and $\pi - u$, with $u \in (0, \pi/2)$, and they meet at $u = \pi/2$ when $v = \pm\pi/2$. So the solutions form one closed curve around the point $(\pi/2, 0)$ of the maximum, and $h^{-1}(2)$ is one circle.

The values $c \ne \pm 1, \pm 3$ are regular, so their level sets are embedded. For $c = \pm 3$ the level set is a single point, an embedded submanifold of dimension $0$. For $c = 1$ write $u = \pi/2 + a$ and $v = \pi + b$. Then $\hat{h} = (2 - \cos b)\cos a = 1 + b^2/2 - a^2/2 + O(4)$. So near the critical point the level set is two curves that cross with the slopes $\pm 1$, and as in @exr:sie-eight-not-submanifold it is not an embedded submanifold there. The value $-1$ is the same, by the symmetry $u \mapsto -u$. So the answer is $c = \pm 1$.
:::

::: solution exr:sie-sl2
The gradient of $ad - bc$ is $(d, -c, -b, a)$. It vanishes only at the zero matrix, which is not in $SL(2, \mathbb{R})$. So $1$ is a regular value, and $SL(2, \mathbb{R})$ is a closed embedded submanifold of dimension $3$. At $I$ the gradient is $(1, 0, 0, 1)$, and the tangent space is $\{ a + d = 0 \}$, the matrices of trace $0$. At $A = \operatorname{diag}(2, 1/2)$ the gradient is $(1/2, 0, 0, 2)$, and the tangent space is the set of matrices $\begin{pmatrix} \alpha & \beta \\ \gamma & \delta \end{pmatrix}$ with $\alpha/2 + 2\delta = 0$. It is the set $\{ AB : \operatorname{tr} B = 0 \}$. The matrices $\operatorname{diag}(t, 1/t)$ lie in $SL(2, \mathbb{R})$ for all $t > 0$, so it is not bounded and not compact.
:::

::: solution exr:sie-curve-immersion
The velocity $c'(t) = (3t^2 - 1, 2t)$ vanishes only if $t = 0$ and $3t^2 = 1$, which is impossible. So $c$ is an immersion on each interval. If $c(s) = c(t)$ with $s \ne t$, then $s^2 = t^2$ gives $s = -t$, and $t^3 - t = -(t^3 - t)$ gives $t^3 = t$, so $\{s, t\} = \{1, -1\}$. The only double point is $c(1) = c(-1) = (0, 1)$.

- On $\mathbb{R}$, $c$ is an immersion that is not injective.
- On $(-1, \infty)$, $c$ is an injective immersion. As $t \to -1$ the point $c(t)$ tends to $c(1)$, so as in @prop:sie-figure-eight the image of $(1/2, 3/2)$ is not open in the image, and $c$ is not an embedding.
- On $(-1, 1)$, $c$ is a smooth embedding. It extends to a continuous injective map of the circle $[-1, 1]/(-1 \sim 1)$, a homeomorphism onto its compact image, and $c$ is its restriction to the circle minus one point.

The map $(t^3, t^2)$ is injective and a homeomorphism onto its image, with the inverse $(x, y) \mapsto x^{1/3}$. Its velocity $(3t^2, 2t)$ vanishes at $0$, so it is not an immersion, and not a smooth embedding.
:::

::: solution exr:sie-eight-not-submanifold
Suppose $E$ is an embedded submanifold of dimension $k$. It is not discrete, so $k \ge 1$. The curves $\beta$ and $\tilde\beta$ are smooth into $\mathbb{R}^2$, with values in $E$, and pass through the origin at $t = 0$ with the velocities $(2, 1)$ and $(2, -1)$. By @prop:sie-tangent-subspace both lie in $T_{(0,0)}E$, so $k = 2$. Then $E$ would be open in $\mathbb{R}^2$. But each point of $E$ satisfies $x^2 = 4y^2(1 - y^2)$, since $\sin^2 2t = 4\sin^2 t \cos^2 t$, and a nonzero polynomial does not vanish on an open disc. So $E$ is not an embedded submanifold.

The set $E \setminus \{(0, 0)\}$ is the image of $(-\pi, 0) \cup (0, \pi)$, and the two parts are the open sets $\{ y < 0 \}$ and $\{ y > 0 \}$ of it. On $(0, \pi)$ the map $\beta$ extends to a continuous injective map of the circle $[0, \pi]/(0 \sim \pi)$, a homeomorphism onto its compact image. So $\beta$ is a homeomorphism of $(0, \pi)$ onto the loop minus the origin. The same holds on $(-\pi, 0)$. So $\beta$ restricted to $(-\pi, 0) \cup (0, \pi)$ is a smooth embedding, and its image $E \setminus \{(0, 0)\}$ is an embedded submanifold of dimension $1$.
:::

::: solution exr:sie-tangent-on
The kernel of $dF_A(B) = B^{\mathsf{T}} A + A^{\mathsf{T}} B$: write $B = AC$ with $C = A^{\mathsf{T}} B$. Then $B^{\mathsf{T}} A = C^{\mathsf{T}} A^{\mathsf{T}} A = C^{\mathsf{T}}$ and $A^{\mathsf{T}} B = C$, so $dF_A(B) = C^{\mathsf{T}} + C$, which is zero exactly when $C$ is skew.

With curves: left multiplication $L_A(X) = AX$ is a linear isomorphism of $M(n, \mathbb{R})$ that maps $O(n)$ onto itself. A curve $\gamma$ in $O(n)$ through $I$ with $\gamma'(0) = C$ gives the curve $A\gamma$ through $A$ with the velocity $AC$, and each curve through $A$ arises from the curve $A^{-1}\gamma$ through $I$. By @prop:sie-tangent-subspace the velocities give $T_A O(n) = A \, T_I O(n)$.

For $A = \operatorname{diag}(1, -1)$ and $C = \begin{pmatrix} 0 & -s \\ s & 0 \end{pmatrix}$, $AC = \begin{pmatrix} 0 & -s \\ -s & 0 \end{pmatrix}$. So $T_A O(2)$ is the line of the symmetric matrices with zero diagonal.
:::

::: solution exr:sie-graph-saddle
The map $\varphi(x, y, z) = (x, y, z - xy)$ is a diffeomorphism of $\mathbb{R}^3$, with the inverse $\varphi^{-1}(u_1, u_2, u_3) = (u_1, u_2, u_3 + u_1 u_2)$, and it maps $S$ onto the plane $u_3 = 0$. The gradient of $F = z - xy$ is $(-y, -x, 1)$, which never vanishes, so $0$ is a regular value and $S = F^{-1}(0)$.

At $p = (1, 2, 2)$, where $(u_1, u_2) = (1, 2)$, the coordinate vectors of $\varphi$ are the columns of $D\varphi^{-1}$: $\partial/\partial u_1 = (1, 0, u_2) = (1, 0, 2)$ and $\partial/\partial u_2 = (0, 1, u_1) = (0, 1, 1)$. By @eq:sie-kernel the tangent plane is the kernel of $\nabla F(p) = (-2, -1, 1)$, the plane $-2a - b + c = 0$. Both vectors satisfy this equation, so the two descriptions agree.
:::

::: solution exr:sie-cone
1. On the open set $\mathbb{R}^3 \setminus \{\mathbf{0}\}$ the function $g = x^2 + y^2 - z^2$ has no critical point, so $C \setminus \{\mathbf{0}\} = g^{-1}(0) \cap (\mathbb{R}^3 \setminus \{\mathbf{0}\})$ is an embedded submanifold of the open set, and slice charts of the open set are slice charts of $\mathbb{R}^3$.
2. The projection is continuous and has the continuous inverse $(x, y) \mapsto (x, y, \sqrt{x^2 + y^2})$.
3. Suppose $C_+$ is an embedded submanifold. Its dimension is $2$, because $C_+ \setminus \{\mathbf{0}\}$ is an open subset of the surface of part 1. Let $P = T_{\mathbf{0}} C_+$ and choose a coordinate plane on which the projection $p$ of $P$ is one to one. Then $d(p \circ \iota)_{\mathbf{0}}$ is an isomorphism. So by the inverse function theorem, $p$ maps a neighbourhood of $\mathbf{0}$ in $C_+$ diffeomorphically onto an open set of the plane, and $C_+$ is near $\mathbf{0}$ the graph of a smooth function over it. Over the $(x, y)$-plane the function is $\sqrt{x^2 + y^2}$, which is not differentiable at $\mathbf{0}$. Over the $(x, z)$-plane it is impossible, because the points $(0, t, t)$ and $(0, -t, t)$ of $C_+$ lie over the same point $(0, t)$. The $(y, z)$-plane is the same. So $C_+$ is not an embedded submanifold.
:::

::: solution exr:sie-hopf-fibre
$H(1/\sqrt{2}, 1/\sqrt{2}) = (2 \cdot \tfrac12, \tfrac12 - \tfrac12) = (1, 0)$, the point $(1, 0, 0)$. By @prop:sie-hopf-map the fibre is $e^{it}(1, 1)/\sqrt{2}$, the points $(\cos t, \sin t, \cos t, \sin t)/\sqrt{2}$ of $\mathbb{R}^4$. Its stereographic image is
$$ t \mapsto \frac{(\cos t, \sin t, \cos t)}{\sqrt{2} - \sin t} , $$
which has $x_1 = x_3$. It meets the $x_3$-axis only if $\cos t = \sin t = 0$, which is impossible.
:::

::: solution exr:sie-rank-normal-form
The Jacobian matrix is $\begin{pmatrix} 1 & 1 \\ 2(x + y) & 2(x + y) \end{pmatrix}$. Its rows are proportional and the first is not zero, so the rank is $1$ everywhere. Step 2 of the proof uses $Q(x, y) = x + y$ and $\varphi(x, y) = (x + y, y)$, a linear isomorphism with $\varphi^{-1}(u, v) = (u - v, v)$. Then $F \circ \varphi^{-1}(u, v) = (u, u^2)$, so $S(u) = u^2$. Step 4 uses $\psi(a, b) = (a, b - a^2)$, a diffeomorphism of $\mathbb{R}^2$ with the inverse $(a, b) \mapsto (a, b + a^2)$. Then $\psi \circ F \circ \varphi^{-1}(u, v) = (u, 0)$. The image of $F$ is the parabola $b = a^2$, and the level set over $(a, a^2)$ is the line $x + y = a$.
:::

::: solution exr:sie-level-set-chart
On $\{ z > 0 \}$ the equations $u = x$, $v = y$, $s = x^2 + y^2 + z^2 - 1$ have the unique solution $z = \sqrt{1 + s - u^2 - v^2}$ whenever $1 + s - u^2 - v^2 > 0$. So $\varphi$ is a bijection of the half space onto the open set $\{ 1 + s > u^2 + v^2 \}$, with the smooth inverse
$$ \varphi^{-1}(u, v, s) = \big( u, v, \sqrt{1 + s - u^2 - v^2} \big) . $$
A point lies in $S^2$ exactly when $s = 0$, so $\varphi$ is a slice chart with the slice coordinate last. Its chart $\hat\varphi(x, y, z) = (x, y)$ is the projection of the upper hemisphere to the disc. The graph chart of @prop:sie-graph for $z = \sqrt{1 - x^2 - y^2}$ is the different slice chart $(x, y, z - \sqrt{1 - x^2 - y^2})$, defined on the cylinder over the open disc, but it gives the same chart $\hat\varphi$.
:::

::: solution exr:sie-dense-not-embedded
If $(U, \varphi)$ is a slice chart, then $U \cap S = \varphi^{-1}\big( \varphi(U) \cap (\mathbb{R}^k \times 0) \big)$ is closed in $U$. So an embedded submanifold is locally closed.

Let $S$ be locally closed and dense, and $p \in S$ with $U$ as above. Since $U$ is open and $S$ is dense, $U \cap S$ is dense in $U$. It is also closed in $U$, so $U \cap S = U$, and $U \subseteq S$. So $S$ is open.

For $c \in \mathbb{R}$ let $\gamma_c(t) = (e^{2\pi i t}, e^{2\pi i (\alpha t + c)})$. If $\gamma_c(t) = \gamma(s)$, then $t - s \in \mathbb{Z}$ and $\alpha(t - s) + c \in \mathbb{Z}$, so $c \in \mathbb{Z} + \alpha\mathbb{Z}$. This set is countable, so we can choose $c$ outside it. Then $\gamma_c(\mathbb{R})$ lies in $T^2 \setminus L$, and it is dense, since it is the image of $L$ under the rotation of the second factor by $e^{2\pi i c}$. If $L$ were embedded, it would be open and not empty, and it would meet the dense set $\gamma_c(\mathbb{R})$, which is impossible.
:::

::: solution exr:sie-hopf-cpn
In the chart on $\{ z_j \ne 0 \}$, $\pi$ has the components $z_k/z_j$ for $k \ne j$, which are smooth on the open set $z_j \ne 0$ of $\mathbb{C}^{n+1}$. Each line contains unit vectors, so $\pi$ is onto. Two unit vectors span the same line exactly when $w = \lambda z$ with $|\lambda| = 1$, which gives the fibres.

Let $z \in S^{2n+1}$ with $z_j \ne 0$, and let $(c_k)_{k \ne j}$ be any target vector in $\mathbb{C}^n$. Let $v$ have $v_j = 0$ and $v_k = c_k z_j$. The derivative of $z_k/z_j$ along $v$ is $(v_k z_j - z_k v_j)/z_j^2 = c_k$. The functions $z_k/z_j$ are constant along the radial direction $z$, so the same holds for $v' = v - \operatorname{Re}\langle v, z \rangle z$, which is orthogonal to $z$ and so tangent to $S^{2n+1}$. Hence $d\pi_z$ is onto, and $\pi$ is a submersion.

For $n = 1$, with the coordinates $(z_1, z_2)$, the chart on $\{ z_2 \ne 0 \}$ is $[z] \mapsto z_1/z_2$. By @eq:sie-hopf-chart, $H = \Phi \circ \pi$ with the diffeomorphism $\Phi \colon \mathbb{C}P^1 \to S^2$, $\Phi([z]) = \varphi_N^{-1}(z_1/z_2)$ and $\Phi([1 : 0]) = N$.
:::

::: solution exr:sie-compact-no-submersion
Each $dF_p$ is a one to one linear map between spaces of the same dimension, so it is an isomorphism, and $F$ is a submersion and a local diffeomorphism. By @prop:sie-open-map, $F$ is onto and $N$ is compact. Each point has a neighbourhood on which $F$ is one to one, so each fibre is discrete. It is also closed in the compact $M$, so it is compact and finite. The plane $\mathbb{R}^2$ and the cylinder $S^1 \times \mathbb{R}$ are connected and not compact, so they receive no such immersion from $S^2$ or $T^2$.
:::

::: solution exr:sie-hopf
Write $X_3 = x_3/(1 - x_4)$ for the third coordinate of the stereographic image.

1. The fibre over the south pole is $(0, e^{it})$, the points $(0, 0, \cos t, \sin t)$, with the images $(0, 0, \cos t/(1 - \sin t))$. The image meets the plane $X_3 = 0$ only at $t = -\pi/2$, at the origin, which lies in $D$. The point $t = \pi/2$ is the pole of the projection.
2. Let $r = \sqrt{1 + |a|^2}$ and $a \ne 0$. On the fibre, $x_3 = \cos t/r$ and $x_4 = \sin t/r$, so $X_3 = 0$ exactly when $\cos t = 0$. At $t = \pi/2$ the point $z_1 = ia/r$ projects to a point at the distance $(|a|/r)/(1 - 1/r) = |a|/(r - 1)$ from the axis. As $r < 1 + |a|$, this distance is larger than $1$. At $t = -\pi/2$ the distance is $|a|/(r + 1) < 1$. So exactly one of the two points lies in $D$.
3. At $t = -\pi/2$, $dx_3/dt = -\sin t/r = 1/r$ and $x_3 = 0$, so $dX_3/dt = (1/r)/(1 + 1/r) \ne 0$. The fibre crosses the plane, so the disc $D$, transversally at one point, and its other crossing of the plane lies outside the closed disc. So the signed count of crossings with $D$ is $\pm 1$, and the linking number is $\pm 1$. By part 1 the same holds for the fibre over the south pole.
:::

::: solution exr:sie-whitney
1. The Jacobian matrix has the columns $(2x, y, 0)$ and $(0, x, 1)$. The second column is not zero. If the first were a multiple $\lambda$ of it, the third entries give $\lambda = 0$, so $x = y = 0$. So $W$ is an immersion except at the origin.
2. $X = x^2 \ge 0$ and $Y^2 = x^2 y^2 = XZ^2$. Conversely, let $Y^2 = XZ^2$ and $X \ge 0$. If $Z \ne 0$, then $W(Y/Z, Z) = (Y^2/Z^2, Y, Z) = (X, Y, Z)$. If $Z = 0$, then $Y = 0$ and $W(\sqrt{X}, 0) = (X, 0, 0)$.
3. $W(x, y) = W(x', y')$ gives $y = y'$, $x^2 = x'^2$ and $xy = x'y$. If $x' = -x \ne 0$, then $xy = 0$, so $y = 0$. So the double points are $W(x, 0) = W(-x, 0) = (x^2, 0, 0)$, on the half axis $X > 0$.
4. A sketch. The double points of $W$ form a curve that ends at the image of the origin. Near a double point where the two sheets cross transversally, the double points of a map form a curve with no end, by @thm:sie-regular-level-set applied to the difference of two local parametrizations. Whitney showed that after a small change, the curve of double points still has an end near the origin. At such an end the map cannot be an immersion with transversal crossings, so the singular point cannot be removed.
:::

::: solution exr:sie-compute
1. `RankAt` returns $2$ at each of the $1000$ points. By hand, $X_u = (2 + \cos v)(-\sin u, 0, \cos u)$ and $X_v = (-\sin v \cos u, \cos v, -\sin v \sin u)$. They are orthogonal, with the lengths $2 + \cos v$ and $1$. So $dX^{\mathsf{T}} dX = \operatorname{diag}\big( (2 + \cos v)^2, 1 \big)$, and the singular values are $2 + \cos v$ and $1$. `SingularValues` agrees within $10^{-10}$, and the smallest singular value is never below $1$.
2. With $n = 20$ and $n = 200$ the program finds the four points $(\pm\pi/2, 0)$ and $(\pm\pi/2, -\pi)$. With $n = 50$ it lists the two points $(\pm\pi/2, 0)$ twice. In that grid $\pi/2$ lies halfway between two grid values of $u$, the gradient has the same length at both, and both pass the test of a local minimum. Newton's method takes both to the same point. A program for general use merges the points that are closer than a tolerance.
3. The gradient is $\big( (2 + \cos v)\cos u - 0.3\sin u, \ -\sin v \sin u \big)$. If $\sin u = 0$, the first component is $\pm(2 + \cos v) \ne 0$. So $\sin v = 0$. For $v = 0$, $\tan u = 10$, and for $v = \pi$, $\tan u = 10/3$. There are four critical points, about $(1.4711, 0)$, $(-1.6705, 0)$, $(1.2793, \pi)$ and $(-1.8623, \pi)$, with the critical values $\pm\sqrt{9.09} \approx \pm 3.01496$ and $\pm\sqrt{1.09} \approx \pm 1.04403$. `Critical` finds the same four points, with $-\pi$ in place of $\pi$.
:::

::: solution exr:sie-lean
The lemma `contMDiff_coe_sphere` of Mathlib says that the inclusion of the unit sphere is smooth.

```lean
open Metric Module in
open scoped Manifold ContDiff in
example {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E] {n : ℕ}
    [Fact (finrank ℝ E = n + 1)] :
    ContMDiff (𝓡 n) 𝓘(ℝ, E) ∞ ((↑) : sphere (0 : E) 1 → E) := by
  exact contMDiff_coe_sphere
```

Mathlib gives the sphere its smooth structure by the stereographic charts, as in Chapter 1. The fact that the inclusion is an immersion, so that the sphere is an embedded submanifold, is the content of @thm:sie-regular-level-set for $\lVert \mathbf{x} \rVert^2$.
:::
