---
title: Solutions
---

## Check yourself

::: answer chk:vff-fields
1. At $p = (x, y, z)$ the dot product $p \cdot (y, -x, 1) = xy - yx + z = z$ is not $0$ off the equator, so the first map is not tangent to $S^2$ at each point. For the second, $p \cdot (-z, 0, x) = -xz + zx = 0$, so it is tangent everywhere. It is the field $-Y$ of @ex:vff-sphere-rotation.
2. As a vector of $\mathbb{R}^3$, $\partial/\partial u$ is $\mathbf{x}_u = \big( -(a + b\cos v)\sin u, \ (a + b\cos v)\cos u, \ 0 \big)$. Its length is $a + b\cos v$, which is $a + b$ on the outer equator and $a - b$ on the inner one.
3. $Zf = -y \, \partial f/\partial x + x \, \partial f/\partial y = -y \cdot y + x \cdot x = x^2 - y^2$.
:::

::: answer chk:vff-integral-curves
1. The system is $x' = 1$, $y' = y$, so $\gamma(t) = (x_0 + t, \ y_0 e^t)$ on $\mathbb{R}$. The curves are the graphs $y = c \, e^x$, one for each constant $c$, and the line $y = 0$ is the case $c = 0$.
2. Yes. Here $\alpha = -3/4 = a/b$ with $a = -3$ and $b = 4$, so by @prop:vff-kronecker the curve satisfies $\gamma(t + 8\pi) = \gamma(t)$. By @exr:vff-kronecker-period it first returns to its start at the time $8\pi$.
3. The curve is $x(t) = -1/(1 + t)$, since then $x' = 1/(1 + t)^2 = x^2$ and $x(0) = -1$. Its domain is $(-1, \infty)$: as $t \to -1$ the curve runs off to $-\infty$, and as $t \to \infty$ it tends to the zero $0$ of the field.
:::

::: answer chk:vff-flows
1. The curve through $x$ is $t \mapsto x + t$, as long as it does not hit $0$. For $x > 0$ the domain is $(-x, \infty)$, and for $x < 0$ it is $(-\infty, -x)$. So $\mathcal{D} = \{ (t, x) : x \ne 0, \ x(x + t) > 0 \}$.
2. The system $x' = x$, $y' = 2y$ gives $\theta_t(x, y) = (e^t x, \ e^{2t} y)$ on $\mathbb{R} \times \mathbb{R}^2$. Then $\theta_s(\theta_t(x, y)) = (e^{s + t} x, \ e^{2(s + t)} y) = \theta_{s + t}(x, y)$.
3. $R_t Z(p) = R_t(-y, x, 0) = (-y\cos t - x\sin t, \ -y\sin t + x\cos t, \ 0)$. Also $R_t p = (x\cos t - y\sin t, \ x\sin t + y\cos t, \ z)$, and $Z$ of this point is $\big( -(x\sin t + y\cos t), \ x\cos t - y\sin t, \ 0 \big)$. The two vectors are equal.
:::

::: answer chk:vff-complete
1. No. The curve through $0$ solves $x' = 1 + x^2$, $x(0) = 0$, so it is $x(t) = \tan t$ on $(-\pi/2, \pi/2)$, and it leaves every compact set as $t \to \pi/2$.
2. On $\mathbb{R}$ the curves are $x_0 e^t$ on $\mathbb{R}$, so the field is complete. On $(0, \infty)$ the same curves stay in $(0, \infty)$, so it is complete there too. On $(0, 1)$ the curve through $x_0$ leaves the interval at the time $-\log x_0$, so its domain is $(-\infty, -\log x_0)$ and the field is not complete.
3. $\theta_0(x) = x$, $\theta_s(\theta_t(x)) = e^{s + t} x = \theta_{s + t}(x)$, and $(t, x) \mapsto e^t x$ is smooth. By @prop:vff-one-parameter its field is $X_x = \frac{d}{dt}\big|_{t = 0} e^t x = x$, so $X = x \, d/dx$.
:::

::: answer chk:vff-related
1. By @eq:vff-pushforward, $F_*(d/dx)$ at $q$ is $dF(d/dx) = 2 \, d/dx$. For $x \, d/dx$, the point is $x = q/2$, and $dF(x \, d/dx) = 2x \, d/dx = q \, d/dx$. So $F_*(x \, d/dx) = x \, d/dx$: the field is unchanged by the scaling.
2. Yes. $dF_{(x, y)}$ sends $(a, b)$ to $a$, so it sends $(1, y)$ to $1$, which is $d/dx$ at $F(x, y)$.
3. On the equator $z = 0$, so $\varphi_N(x, y, 0) = (x, y)$. The image is the unit circle.
:::

::: answer chk:vff-bracket
1. With $X = (0, x)$ and $Y = (y, 0)$, @eq:vff-bracket-coordinates gives the first component $X(y) - Y(0) = x$ and the second $X(0) - Y(x) = -y$. So $[x \, \partial/\partial y, \ y \, \partial/\partial x] = x \, \partial/\partial x - y \, \partial/\partial y$.
2. Only the term $\partial(e^x)/\partial x = e^x$ survives, so the bracket is $e^x \, \partial/\partial y$. From the origin the four legs reach $(t, 0)$, $(t, te^t)$, $(0, te^t)$ and $(0, te^t - t)$. The gap is $\big( 0, t(e^t - 1) \big) = \big( 0, t^2 + t^3/2 + \dots \big)$, and $t^2$ times the bracket at the origin is $(0, t^2)$, as @eq:vff-gap says.
3. $[L_x, [L_x, L_y]] = [L_x, -L_z] = [L_z, L_x] = -L_y$. For the Jacobi identity, $[L_y, L_z] = -L_x$, $[L_z, L_x] = -L_y$ and $[L_x, L_y] = -L_z$ give the three terms $[L_x, -L_x]$, $[L_y, -L_y]$ and $[L_z, -L_z]$, which are each $0$.
:::

::: answer chk:vff-canonical
1. Use the slice $x = 0$. The construction gives $\psi(t, u) = \theta_t(0, u) = (t, u + t)$, with the inverse $(x, y) \mapsto (x, y - x)$. In the chart $x^1 = x$, $x^2 = y - x$ we have $\partial/\partial x^1 = \partial/\partial x + \partial/\partial y = X$, and this chart works on all of $\mathbb{R}^2$.
2. The centre. Its curves $e^{tA}\mathbf{x}_0$ are circles about the origin, each closed with the period $2\pi$. The curves of the source, the sink and the saddle, except the constant curve at the origin, all run off to infinity in one direction of time.
3. On $(0, \infty)$ take $y = \log x$. Then $dy(x \, d/dx) = (1/x) \cdot x = 1$, so $x \, d/dx = d/dy$ there, and $\log x$ is a flow box chart near $1$ and on all of $(0, \infty)$.
:::

## Exercises

::: solution exr:vff-saddle
The system $x' = x$, $y' = -y$ gives $\gamma(t) = (x_0 e^t, \ y_0 e^{-t})$ on $\mathbb{R}$, and $\theta_t(x, y) = (e^t x, \ e^{-t} y)$. Then $\theta_s \circ \theta_t = \theta_{s + t}$, since $e^s e^t = e^{s + t}$. The product $x(t) y(t) = x_0 y_0$ is constant, so a curve with $x_0 y_0 = c \ne 0$ runs along one branch of the hyperbola $xy = c$. When $c = 0$ the curve lies on an axis. There are five such curves: the constant curve at the origin and the four open half-axes. The two half-axes of the $x$-axis run away from the origin, and the two of the $y$-axis run into it. The field is complete, since every curve is defined on $\mathbb{R}$. This is the saddle of @fig:vff-singular-points.
:::

::: solution exr:vff-circle-sine
1. $\partial_\theta$ is $(-y, x)$ at $(x, y) = (\cos\theta, \sin\theta)$, so $X = y \, (-y, x) = (-y^2, xy)$. Its zeros are the points with $y = \sin\theta = 0$, which are $(1, 0)$ and $(-1, 0)$.
2. In the angle chart the equation is $\theta' = \sin\theta$. With $\sin\theta = 2\sin(\theta/2)\cos(\theta/2)$,
$$ \frac{d}{dt} \tan\frac{\theta}{2} = \frac{\theta'}{2\cos^2(\theta/2)} = \frac{\sin(\theta/2)}{\cos(\theta/2)} = \tan\frac{\theta}{2} . $$
So $\tan(\theta/2) = e^t \tan(\theta_0/2)$, and $\theta(t) = 2\arctan\big( e^t \tan(\theta_0/2) \big)$ stays in $(0, \pi)$ for all $t$.
3. As $t \to \infty$, $\tan(\theta/2) \to \infty$ and $\theta \to \pi$, so the curve tends to $(-1, 0)$. As $t \to -\infty$ it tends to $(1, 0)$. The lower half circle behaves in the same way, with $\theta \to -\pi$ and $\theta \to 0$. So both open half circles flow from $(1, 0)$ to $(-1, 0)$. The field is complete, by @thm:vff-compact-complete, and the formula shows the domain $\mathbb{R}$ directly.
:::

::: solution exr:vff-plane-brackets
1. Both fields are linear: $X = A\mathbf{x}$ and $Y = \mathbf{x}$ with $A = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$. By @eq:vff-bracket-coordinates, $[X, Y] = DY \, X - DX \, Y = A\mathbf{x} - A\mathbf{x} = 0$. By @thm:vff-commuting-flows the flows commute: a rotation commutes with the scaling $\mathbf{x} \mapsto e^s \mathbf{x}$.
2. For $[\partial/\partial x, x^2 \, \partial/\partial y]$ only $X^1 \, \partial Y^2/\partial x = 2x$ survives, so the bracket is $2x \, \partial/\partial y$. For $X = (x, 0)$ and $Y = (0, x^2)$ the second component is $X^1 \, \partial Y^2/\partial x = 2x^2$, and the first is $-Y^2 \, \partial X^1/\partial y = 0$. So $[x \, \partial/\partial x, \ x^2 \, \partial/\partial y] = 2x^2 \, \partial/\partial y$.
:::

::: solution exr:vff-linear-pushforward
The differential of $A$ at each point is $A$. By @eq:vff-pushforward, $(A_*X)_{\mathbf{q}} = A \, X(A^{-1}\mathbf{q}) = ABA^{-1}\mathbf{q}$. For $A = \operatorname{diag}(2, 1)$ and the rotation matrix $B$,
$$ ABA^{-1} = \begin{pmatrix} 0 & -2 \\ \frac12 & 0 \end{pmatrix} , \qquad A_*X = -2y \, \frac{\partial}{\partial x} + \frac{x}{2} \, \frac{\partial}{\partial y} . $$
By @prop:vff-related-flows the curves of $A_*X$ are the images of the circles $x^2 + y^2 = r^2$ under $A$, which are the ellipses $x^2 + 4y^2 = 4r^2$. As a check, $A_*X$ applied to $x^2 + 4y^2$ gives $2x(-2y) + 8y(x/2) = 0$.
:::

::: solution exr:vff-stereographic-coordinate
1. On the overlap $\mathbf{u} \ne \mathbf{0}$, write $s = \lVert \mathbf{u} \rVert^2$ and $\mathbf{w} = \mathbf{u}/s$. By the change of basis formula of Chapter 2,
$$ \frac{\partial}{\partial u^1} = \frac{\partial w^1}{\partial u^1} \frac{\partial}{\partial w^1} + \frac{\partial w^2}{\partial u^1} \frac{\partial}{\partial w^2} , \qquad \frac{\partial w^1}{\partial u^1} = \frac{(u^2)^2 - (u^1)^2}{s^2} , \quad \frac{\partial w^2}{\partial u^1} = \frac{-2u^1 u^2}{s^2} . $$
The inverse of the transition map is $\mathbf{u} = \mathbf{w}/\lVert \mathbf{w} \rVert^2$, so $u^i/s = w^i$, and $u^i u^j/s^2 = w^i w^j$. This gives the formula.
2. The right side is a polynomial in $\mathbf{w}$, so it is a smooth field on the whole domain $S^2 \setminus \{S\}$ of $\varphi_S$, with the value $0$ at $\mathbf{w} = \mathbf{0}$, the north pole. On the overlap it agrees with $\partial/\partial u^1$, which is smooth on $S^2 \setminus \{N\}$. So the two together are a smooth field on $S^2$. It has no zero on $S^2 \setminus \{N\}$, where it is a coordinate field, so its only zero is the north pole. In the complex number $w = w^1 + iw^2$ the field is $-w^2$. It has one zero, as G3 says it must have at least one, see @sec:vff-link-g3.
:::

::: solution exr:vff-bracket-derivation
By the product rule for $Y$ and then for $X$,
$$ X\big( Y(fg) \big) = X(f \, Yg + g \, Yf) = (Xf)(Yg) + f \, X(Yg) + (Xg)(Yf) + g \, X(Yf) . $$
Exchange $X$ and $Y$ and subtract. The terms $(Xf)(Yg) + (Xg)(Yf)$ appear in both and cancel, and what is left is $f \, [X, Y]g + g \, [X, Y]f$. For the example take $X = Y = d/dx$ on $\mathbb{R}$ and $f = g = x$, at the point $0$. Then $X(Y(x^2)) = 2$, while $f(0) \, X(Yg)(0) + g(0) \, X(Yf)(0) = 0$. So $X \circ Y$ is not a derivation: the product rule fails because of the second derivatives.
:::

::: solution exr:vff-s3-frame
1. Write $X_i = A_i \mathbf{x}$. Each matrix $A_i$ is skew-symmetric and orthogonal, and $A_1 A_2 = A_3$, $A_2 A_3 = A_1$, $A_3 A_1 = A_2$, as you can check by multiplying. For a skew $A$, $\mathbf{x} \cdot A\mathbf{x} = 0$, so each $X_i$ is tangent to $S^3$, and it is smooth on $S^3$ by @prop:vff-restriction. Since $A_i$ is orthogonal, $\lVert X_i \rVert = \lVert \mathbf{x} \rVert = 1$. For $i \ne j$, $A_i\mathbf{x} \cdot A_j\mathbf{x} = -\mathbf{x} \cdot A_i A_j \mathbf{x}$, and $A_i A_j = \pm A_k$ is skew, so this is $0$. Three orthonormal vectors in the $3$-dimensional space $T_pS^3$ are a basis.
2. $D(B\mathbf{x}) = B$ and $D(A\mathbf{x}) = A$, so @eq:vff-bracket-coordinates gives $B A\mathbf{x} - A B\mathbf{x}$.
3. The transpose of $A_1 A_2 = A_3$ is $A_2 A_1 = -A_3$. So $[X_1, X_2] = (A_2 A_1 - A_1 A_2)\mathbf{x} = -2A_3\mathbf{x} = -2X_3$. In the same way $[X_2, X_3] = -2X_1$ and $[X_3, X_1] = -2X_2$. Up to the factor $-1$, these are the rules $[i, j] = 2k$ of the quaternions $i$, $j$, $k$, and Chapter 12 meets them as left-invariant fields on $S^3$.
:::

::: solution exr:vff-linear-growth
Let $\gamma \colon J \to \mathbb{R}^n$ be a maximal integral curve, and suppose $b = \sup J < \infty$. For $0 \le t < b$, put $u(t) = 1 + \lVert \gamma(t) \rVert$. From $\gamma(t) = \gamma(0) + \int_0^t X(\gamma(r)) \, dr$,
$$ u(t) \le u(0) + C \int_0^t u(r) \, dr = U(t) . $$
Then $U' = Cu \le CU$, so $(e^{-Ct} U)' \le 0$, and $u(t) \le U(t) \le u(0) e^{Ct} \le u(0) e^{Cb}$. So $\gamma(t)$ stays in the closed ball of radius $u(0)e^{Cb}$ for $0 \le t < b$, which is compact. This contradicts @prop:vff-escape. So $\sup J = \infty$. The field $-X$ obeys the same bound, and its curves are $t \mapsto \gamma(-t)$, so $\inf J = -\infty$ as well.
:::

::: solution exr:vff-reparametrize
1. $\tau$ is smooth with $\tau' = f \circ \gamma > 0$, so it is a diffeomorphism of $J$ onto an open interval $J'$ that contains $0$. From $\gamma = \beta \circ \tau$ and the chain rule, $\gamma'(s) = \tau'(s) \, \beta'(\tau(s))$. Also $\gamma'(s) = f(\gamma(s)) \, X(\gamma(s))$. Divide by $\tau'(s) = f(\gamma(s))$: $\beta'(\tau(s)) = X(\beta(\tau(s)))$. So $\beta$ is an integral curve of $X$ on $J'$.
2. The function $f = 1/\sqrt{1 + \lVert X \rVert^2}$ is smooth and positive, and $\lVert fX \rVert < 1$. So @exr:vff-linear-growth applies with $C = 1$, and $fX$ is complete.
:::

::: solution exr:vff-cube
Suppose that $Y = g \, d/dy$ is $F$-related to $d/dx$. Then $g(x^3) = F'(x) = 3x^2$ for all $x$, so $g(y) = 3y^{2/3}$, where $y^{1/3}$ is the real cube root. Then $(g(h) - g(0))/h = 3h^{-1/3}$ is unbounded as $h \to 0$, so $g$ is not differentiable at $0$, and no smooth $Y$ exists. For $x \, d/dx$, $dF_x(x) = 3x^2 \cdot x = 3F(x)$, which is the value of $3y \, d/dy$ at $F(x)$. The flows are $\theta_t(x) = e^t x$ and $\psi_t(y) = e^{3t} y$, and $F(\theta_t(x)) = e^{3t} x^3 = \psi_t(F(x))$.
:::

::: solution exr:vff-projective
1. For a function $h$, $f(gh')' - g(fh')' = fg'h' + fgh'' - gf'h' - gfh'' = (fg' - gf')h'$. So $[X_0, X_1] = X_0$, $[X_0, X_2] = 2X_1$ and $[X_1, X_2] = (x \cdot 2x - x^2) \, d/dx = X_2$.
2. The flow of $X_0$ is $x + t$, and that of $X_1$ is $e^t x$, both on $\mathbb{R} \times \mathbb{R}$. For $X_2$ the equation $x' = x^2$ gives
$$ \theta_t(x) = \frac{x}{1 - tx} , \qquad \mathcal{D} = \{ (t, x) : tx < 1 \} . $$
All three have the form $(ax + b)/(cx + d)$: the matrices are $\begin{pmatrix} 1 & t \\ 0 & 1 \end{pmatrix}$, $\begin{pmatrix} e^t & 0 \\ 0 & 1 \end{pmatrix}$ and $\begin{pmatrix} 1 & 0 \\ -t & 1 \end{pmatrix}$.
3. $X_0$ and $X_1$ are complete. $X_2$ is not: the curve through $x > 0$ is defined only for $t < 1/x$, as in @fig:vff-escape. The three fields span a Lie algebra of dimension $3$, and on the projective line $\mathbb{R}P^1$, where the escape to infinity is a point, all three flows are complete.
:::

::: solution exr:vff-stereographic-x
1. On the sphere $u = x/(1 - z)$ and $v = y/(1 - z)$. Along $L_x$ the derivatives of $x$, $y$, $z$ are $0$, $-z$, $y$, so
$$ L_x u = \frac{xy}{(1 - z)^2} = uv , \qquad L_x v = \frac{-z(1 - z) + y^2}{(1 - z)^2} . $$
With $s = u^2 + v^2$, $1 - z = 2/(1 + s)$, $z = (s - 1)/(s + 1)$ and $y = 2v/(1 + s)$, the second is $\big( -2(s - 1) + 4v^2 \big)/4 = \frac12(1 - u^2 + v^2)$. By @eq:vff-pushforward these are the components of $(\varphi_N)_* L_x$. A zero needs $uv = 0$ and $1 - u^2 + v^2 = 0$. With $u = 0$ the second is $1 + v^2 \ne 0$, so $v = 0$ and $u = \pm 1$: the zeros are $(\pm 1, 0)$, the images of $(\pm 1, 0, 0)$.
2. The flow of $L_x$ is the rotation about the $x$-axis, so each curve lies on a plane $x = c$. By item 2 of @prop:vff-related-flows, $\varphi_N$ carries these curves to the curves of the pushforward. On the sphere $x = 2u/(1 + s)$. For $c = 0$ the condition is $u = 0$. For $c \ne 0$ it is $u^2 + v^2 - 2u/c + 1 = 0$, which is $(u - 1/c)^2 + v^2 = 1/c^2 - 1$. For $0 < |c| < 1$ this is a circle with the centre $(1/c, 0)$, and for $c = \pm 1$ it is the zero $(\pm 1, 0)$.
3. Let $g = u^2 + v^2 - 2u/c + 1$. The field applied to $g$ gives $uv(2u - 2/c) + (1 - u^2 + v^2)v = v(u^2 + v^2 - 2u/c + 1) = vg$, which is $0$ on the circle $g = 0$.
:::

::: solution exr:vff-kronecker-period
1. The map $\mathbf{x}$ of @eq:smf-torus satisfies $\mathbf{x}(u, v) = \mathbf{x}(u', v')$ exactly when $u - u'$ and $v - v'$ are both in $2\pi\mathbb{Z}$. So $\gamma(t + T) = \gamma(t)$ exactly when $T = 2\pi k$ and $\alpha T = 2\pi m$ for integers $k$ and $m$. The second condition says that $ka/b$ is an integer, so $b$ divides $ka$, and since $a$ and $b$ have no common factor, $b$ divides $k$. The least $T > 0$ is $2\pi b$. In this time the angle $u$ grows by $2\pi b$ and $v$ by $2\pi a$, so the curve goes $b$ times round in $u$ and $|a|$ times round in $v$.
2. A period $T \ne 0$ would give $T = 2\pi k$ and $\alpha T = 2\pi m$ with $k \ne 0$. Then $\alpha = m/k$ is rational.
:::

::: solution exr:vff-rotation-derivative
Here $\theta_t = R_t$, which is linear, so $d(\theta_{-t}) = R_{-t}$. The vector of @eq:vff-lie-derivative is
$$ R_{-t} \big( \mathbf{e}_1 \times R_t p \big) = R_{-t}\mathbf{e}_1 \times R_{-t} R_t p = (R_{-t}\mathbf{e}_1) \times p . $$
Since $R_{-t}\mathbf{e}_1 = (\cos t, -\sin t, 0)$, its derivative at $t = 0$ is $-\mathbf{e}_2$, and the derivative of the vector is $-\mathbf{e}_2 \times p = -L_y(p)$. @eq:vff-rotation-brackets gives $[L_z, L_x] = -L_y$, the same field.
:::

::: solution exr:vff-commuting-local
The plan: show that $d\theta_t$ carries $Y$ to $Y$ near $p$, so $\theta_t$ carries $\psi$-curves to $\psi$-curves, and then choose $U$ and $\varepsilon$ so that all the maps are defined.

Replace $M$ by the open set $W$, where $[X, Y] = 0$. The flows of the restrictions to $W$ agree with $\theta$ and $\psi$ as long as the curves stay in $W$. By @lem:vff-uniform-time applied to a compact neighbourhood, and by the openness of the flow domains in @thm:vff-fundamental-flows, there are an $\varepsilon > 0$ and open sets $U \subseteq U' \subseteq W$ with $p \in U$ and three properties. First, $\psi_s(U) \subseteq U'$ for $|s| < \varepsilon$. Second, $\theta_t(q)$ is defined for $q \in U'$ and $|t| < \varepsilon$. Third, $\psi_s(\theta_t(q))$ is defined for $q \in U$ and $|s|, |t| < \varepsilon$.

Step 1. For $q \in U'$ and $|t| < \varepsilon$, $d(\theta_t)_q(Y_q) = Y_{\theta_t(q)}$. Put $V(r) = d(\theta_{-r})_{\theta_r(q)}\big( Y_{\theta_r(q)} \big)$ for $r$ between $0$ and $t$. The computation in the proof of @thm:vff-commuting-flows uses only the curve $r \mapsto \theta_r(q)$, and it gives $V' = 0$. So $V(t) = V(0) = Y_q$, and $d\theta_t$ applied to this is the claim.

Step 2. Fix $q \in U$ and $|t| < \varepsilon$, and let $\sigma(s) = \theta_t(\psi_s(q))$ for $|s| < \varepsilon$. By Step 1 at the point $\psi_s(q) \in U'$, $\sigma'(s) = d\theta_t\big( Y_{\psi_s(q)} \big) = Y_{\sigma(s)}$. So $\sigma$ is an integral curve of $Y$ that starts at $\theta_t(q)$. By the uniqueness in @thm:vff-integral-curves, $\sigma(s) = \psi_s(\theta_t(q))$.
:::

::: solution exr:vff-two-parameter
By @thm:vff-fundamental-flows, $\hat{c}$ is smooth near $(0, 0)$, so Taylor's theorem gives
$$ \hat{c}(s, t) = \hat{p} + \sum_{1 \le k + l \le 2} \frac{s^k t^l}{k! \, l!} \, \partial_s^k \partial_t^l \hat{c}(0, 0) + O\big( (|s| + |t|)^3 \big) . $$
Since $c(s, 0) = \psi_{-s}\psi_s(p) = p$ for all $s$, every derivative $\partial_s^k \hat{c}(0, 0)$ is $0$, and since $c(0, t) = \theta_{-t}\theta_t(p) = p$, so is every $\partial_t^l \hat{c}(0, 0)$. Only the term $st \, \partial_s \partial_t \hat{c}(0, 0)$ is left. Put $s = t$: then $\hat{c}(t, t) = \hat{p} + t^2 \, \partial_s \partial_t \hat{c}(0, 0) + O(t^3)$. By @eq:vff-gap the coefficient of $t^2$ is $[X, Y]^\wedge(\hat{p})$, so $\partial_s \partial_t \hat{c}(0, 0) = [X, Y]^\wedge(\hat{p})$.
:::

::: solution exr:vff-linear-part
1. In the two charts the vector $X_q$ has the components $\hat{X}(\mathbf{x})$ and $\tilde{X}(\tau(\mathbf{x}))$, where $\mathbf{x}$ is the coordinate of $q$ in the first chart. By the change of basis formula of Chapter 2, the components change by the Jacobian matrix $D\tau(\mathbf{x})$.
2. Differentiate item 1 at $\hat{p}$ by the product rule:
$$ D\tilde{X}(\tau(\hat{p})) \, D\tau(\hat{p}) = D^2\tau(\hat{p})\big( \hat{X}(\hat{p}), \cdot \big) + D\tau(\hat{p}) \, D\hat{X}(\hat{p}) . $$
The first term contains $\hat{X}(\hat{p}) = \mathbf{0}$, so it vanishes, and multiplying by $D\tau(\hat{p})^{-1}$ on the right gives the formula. When $X_p \ne 0$ the second derivatives of $\tau$ stay in the formula.
3. Here $\tau(x) = e^x$ and $\tilde{X}(e^x) = e^x$, so $\tilde{X}(y) = y$ and $X = y \, d/dy$. Then $D\hat{X} = 0$ at each point, but $D\tilde{X} = 1$. The formula of item 2 would give $0$, so it fails, as it must since $X$ has no zero.
:::

::: solution exr:vff-lie
Lie writes an infinitesimal transformation as a first order operator $Xf = \xi_1(x) \, \partial f/\partial x_1 + \dots + \xi_n(x) \, \partial f/\partial x_n$ [@lie1888]. In our words it is a vector field $X$, with the components $\xi_i$, acting on the function $f$ as in @prop:vff-derivation. A one-parameter group of transformations is obtained by integrating the system $dx_i/dt = \xi_i(x)$, and it is the flow of $X$, as in @prop:vff-one-parameter. Conversely the derivative of the group at $t = 0$ gives back $Xf$. For two such operators he forms $X(Yf) - Y(Xf)$, which he writes with round brackets. The second derivatives of $f$ cancel, as in @def:vff-lie-bracket, so the result is again a first order operator. His main condition says that $r$ independent infinitesimal transformations $X_1 f, \dots, X_r f$ generate an $r$-parameter group exactly when each bracket of two of them is a combination $\sum_s c_{iks} X_s f$ with constant coefficients. The constants $c_{iks}$ are the structure constants of the Lie algebra, and the rotation fields of @prop:vff-rotation-brackets are the example with $r = 3$.
:::

::: solution exr:vff-jacobi
Jacobi wants to integrate a first order partial differential equation, and a system of such equations, by finding enough functions that are constant along the solutions [@jacobi1862]. For two linear first order operators $A(f) = \sum_i a_i \, \partial f/\partial x_i$ and $B(f) = \sum_i b_i \, \partial f/\partial x_i$ he forms $A(B(f)) - B(A(f))$. Each term $a_i b_j \, \partial^2 f/\partial x_i \partial x_j$ appears in both and cancels, because mixed partial derivatives are equal, so the combination is again a linear first order operator. This is @eq:vff-bracket-coordinates. He then turns to the Poisson bracket $(f, g)$ of two functions of the variables $x_i$ and $p_i$. In Section 26 he proves that the sum of the three brackets of the form $((f, g), h)$, taken in cyclic order, is $0$. It is @eq:vff-jacobi for the operators $f \mapsto (g, f)$ defined by the functions $g$. It shows that the bracket of two first integrals is again a first integral.
:::

::: solution exr:vff-compute
1. The test `TestOrder` runs this. The errors are about $2.666 \times 10^{-5}$, $1.667 \times 10^{-6}$ and $1.042 \times 10^{-7}$ for $n = 10$, $20$ and $40$. Each doubling divides the error by $16.00 = 2^4$. So the error of the method is $O(h^4)$ in the step $h = t/n$, and the method has the order $4$.
2. The values of $\lVert \text{gap} \rVert / t^2$ are about $0.6712$, $0.6292$, $0.6067$, $0.5950$, $0.5891$ and $0.5861$. They approach $\lVert L_z(\mathbf{q}) \rVert = \sqrt{0.34} \approx 0.583095$, since $[L_x, L_y] = -L_z$ by @eq:vff-rotation-brackets. The differences from this number are about $0.088$, $0.046$, $0.024$, $0.012$, $0.006$ and $0.003$, so they halve with $t$, which is the $O(t^3)$ of @eq:vff-gap after the division by $t^2$. The gap divided by $t^2$ approaches the vector $-L_z(\mathbf{q}) = (y, -x, 0) = (-0.5, -0.3, 0)$; at $t = 0.00625$ it is $(-0.5022, -0.3022, -0.0006)$.
:::

::: solution exr:vff-lean
The lemma `VectorField.lieBracket_swap` of Mathlib is this statement for every normed space.

```lean
example (V W : ℝ × ℝ → ℝ × ℝ) (x : ℝ × ℝ) :
    VectorField.lieBracket ℝ V W x = - VectorField.lieBracket ℝ W V x :=
  VectorField.lieBracket_swap
```

Its proof unfolds the definition: the two sides are $DW \, V - DV \, W$ and $-(DV \, W - DW \, V)$, which are equal. The bracket of fields on a manifold is `VectorField.mlieBracket`, defined through charts, and `VectorField.mlieBracket_swap` is the same rule there.
:::
