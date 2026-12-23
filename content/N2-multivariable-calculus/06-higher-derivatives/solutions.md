---
title: Solutions
---

## Check yourself

::: answer chk:hder-hessian
1. All second partial derivatives of $e^x \sin y$ are $\pm e^x \sin y$ or $\pm e^x \cos y$: $f_{xx} = e^x \sin y$, $f_{xy} = f_{yx} = e^x \cos y$ and $f_{yy} = -e^x \sin y$. At $(0, \pi/2)$ this gives
$$ H_f(0, \pi/2) = \begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix} . $$
2. $f_x = 2xy^3$ and $f_{xy} = 6xy^2$. In the other order, $f_y = 3x^2 y^2$ and $f_{yx} = 6xy^2$. They agree.
:::

::: answer chk:hder-schwarz
1. $S(h, k) = hk - 0 - 0 + 0 = hk$, so $S(h, k) / (hk) = 1$ for all $h, k \ne 0$. This is $f_{xy} = f_{yx} = 1$.
2. Let $y \ne 0$. Then $\dfrac{f(h, y) - f(0, y)}{h} = \dfrac{y(h^2 - y^2)}{h^2 + y^2}$, which tends to $\dfrac{y \cdot (-y^2)}{y^2} = -y$ as $h \to 0$. For $y = 0$ we know $f_x(0, 0) = 0 = -0$.
:::

::: answer chk:hder-classes
1. No. For $y \ne 0$ the quotient $\big(f(h, y) - f(0, y)\big) / h = |h| y / h$ is $y$ for $h > 0$ and $-y$ for $h < 0$, so $f_x(0, y)$ does not exist. On the half plane $x > 0$ we have $f(x, y) = xy$, a polynomial, so $f$ is of class $C^\infty$ there.
2. By @prop:hder-order-free only the number of derivatives in $x$ and in $y$ counts. So there are four: $f_{xxx}$, $f_{xxy}$, $f_{xyy}$ and $f_{yyy}$.
:::

::: answer chk:hder-taylor
1. At the origin $f = 0$, $f_x = \cos(x + 2y) = 1$, $f_y = 2$, and all second partial derivatives contain $\sin 0 = 0$. So $T_2(x, y) = x + 2y$.
2. $\varphi(t) = (1 + t)^2 (1 + 2t) = 1 + 4t + 5t^2 + 2t^3$, so $\varphi''(0) = 10$. On the other side, $f_{xx} = 2y$, $f_{xy} = 2x$ and $f_{yy} = 0$, so at $(1, 1)$ we get $\mathbf{h}^{\mathsf T} H_f \mathbf{h} = 2 \cdot 1^2 + 2 \cdot 2 \cdot 1 \cdot 2 + 0 = 10$.
:::

::: answer chk:hder-multi-index
1. The six multi-indices are $(2, 0, 0)$, $(0, 2, 0)$ and $(0, 0, 2)$, with the factorial 2, and $(1, 1, 0)$, $(1, 0, 1)$ and $(0, 1, 1)$, with the factorial 1. The count agrees with $\binom{2 + 3 - 1}{3 - 1} = 6$.
2. The term with $\alpha = (2, 2)$ is $\dfrac{\partial^{(2, 2)} f(\mathbf{a})}{2! \, 2!} \, h^2 k^2$, so the coefficient is $\tfrac14 f_{xxyy}(\mathbf{a})$.
:::

::: answer chk:hder-laplacian
1. $\Delta(x^3 - 3xy^2) = 6x - 6x = 0$ and $\Delta(e^y \sin x) = -e^y \sin x + e^y \sin x = 0$, so these two are harmonic. $\Delta(x^3 + y^3) = 6x + 6y$, so the second one is not harmonic.
2. For $u = v(r)$ the term $v_{\theta\theta}$ is 0, so $u$ is harmonic if and only if $v'' + v'/r = 0$, that is $(r v')' = 0$. So $r v'(r) = c$ and $v(r) = c \ln r + d$ for constants $c$ and $d$.
:::

## Exercises

::: solution exr:hder-hessian-practice
1. $f_x = 2xy$ and $f_y = x^2 + 3y^2$, so $f_{xx} = 2y$, $f_{xy} = 2x$ and $f_{yy} = 6y$. At $(1, 1)$, $H_f = \begin{bmatrix} 2 & 2 \\ 2 & 6 \end{bmatrix}$.
2. $f_x = y \cos(xy)$ and $f_y = x \cos(xy)$. Then $f_{xx} = -y^2 \sin(xy)$, $f_{xy} = \cos(xy) - xy \sin(xy)$ and $f_{yy} = -x^2 \sin(xy)$. At the origin, $H_f = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$, the Hessian matrix of $xy$.
3. $\nabla f = (y + z, \ x + z, \ x + y)$, so $H_f = \begin{bmatrix} 0 & 1 & 1 \\ 1 & 0 & 1 \\ 1 & 1 & 0 \end{bmatrix}$ at each point. The function is a quadratic form, as in @ex:hder-quadratic-hessian.
:::

::: solution exr:hder-mixed-practice
1. $f_x = (1 + xy) e^{xy}$, so $f_{xy} = x e^{xy} + (1 + xy) x e^{xy} = (2x + x^2 y) e^{xy}$. In the other order, $f_y = x^2 e^{xy}$, so $f_{yx} = 2x e^{xy} + x^2 y e^{xy}$, the same function.
2. $f_{xx} = 6xy^4$ gives $f_{xxy} = 24xy^3$. $f_{xy} = 12x^2 y^3$ gives $f_{xyx} = 24xy^3$. $f_{yx} = 12x^2 y^3$ gives $f_{yxx} = 24xy^3$. The function is a polynomial, so it is of class $C^\infty$, and @prop:hder-order-free says that the order of the derivatives does not matter.
:::

::: solution exr:hder-taylor-practice
1. At the origin $f = 1$ and $\nabla f = \mathbf{0}$. The second partial derivatives are $f_{xx} = -\cos x \cos y = -1$, $f_{xy} = \sin x \sin y = 0$ and $f_{yy} = -1$. So $T_2(x, y) = 1 - \tfrac12 (x^2 + y^2)$.
2. With $w = 1 + x + 2y$ we have $f_x = 1/w$, $f_y = 2/w$, $f_{xx} = -1/w^2$, $f_{xy} = -2/w^2$ and $f_{yy} = -4/w^2$. At the origin $w = 1$, so
$$ T_2(x, y) = x + 2y - \tfrac12 (x^2 + 4xy + 4y^2) = x + 2y - \tfrac12 (x + 2y)^2 . $$
This is the polynomial $t - t^2/2$ of $\ln(1 + t)$ with $t = x + 2y$.
3. At $(1, 1)$: $f = 1$, $f_x = 1/y = 1$, $f_y = -x/y^2 = -1$, $f_{xx} = 0$, $f_{xy} = -1/y^2 = -1$ and $f_{yy} = 2x/y^3 = 2$. So
$$ T_2 = 1 + h - k + \tfrac12 (0 \cdot h^2 - 2hk + 2k^2) = 1 + h - k - hk + k^2 . $$
The product $(1 + h)(1 - k + k^2) = 1 + h - k - hk + k^2 + hk^2$ agrees up to the term $hk^2$ of order three.
:::

::: solution exr:hder-multi-index-practice
1. $|\alpha| = 3$, $\alpha! = 2! \, 0! \, 1! = 2$ and $\mathbf{h}^\alpha = 1^2 \cdot 2^0 \cdot 3^1 = 3$. Two derivatives in $x$ and one in $z$ give $\partial^\alpha f = \partial_z (6xyz^2) = 12xyz$.
2. There are $\binom{3 + 3 - 1}{3 - 1} = 10$: $(3, 0, 0)$, $(0, 3, 0)$, $(0, 0, 3)$, $(2, 1, 0)$, $(2, 0, 1)$, $(1, 2, 0)$, $(0, 2, 1)$, $(1, 0, 2)$, $(0, 1, 2)$ and $(1, 1, 1)$.
3. For $m = 2$, $m!/\alpha! = 1$ when $\alpha$ has an entry 2, and $m!/\alpha! = 2$ when $\alpha$ has two entries 1. So $(h_1 + h_2 + h_3)^2 = h_1^2 + h_2^2 + h_3^2 + 2h_1 h_2 + 2h_1 h_3 + 2h_2 h_3$.
:::

::: solution exr:hder-laplacian-practice
1. $\Delta = 2 + 2 + 2 = 6$. Not harmonic.
2. $f_{xx} = 12x^2 - 12y^2$ and $f_{yy} = -12x^2 + 12y^2$, so $\Delta f = 0$ and $f$ is harmonic.
3. $f_{xx} = a^2 f$ and $f_{yy} = -b^2 f$, so $\Delta f = (a^2 - b^2) e^{ax} \sin(by)$. The function is harmonic if and only if $a^2 = b^2$ or $b = 0$ (then $f = 0$).
:::

::: solution exr:hder-second-counterexample
1. For $(x, y) \ne (0, 0)$ the quotient rule gives
$$ \begin{gathered} f_x = \frac{3x^2 y (x^2 + y^2) - x^3 y \cdot 2x}{(x^2 + y^2)^2} = \frac{x^2 y (x^2 + 3y^2)}{(x^2 + y^2)^2} , \\[6pt] f_y = \frac{x^3 (x^2 + y^2) - x^3 y \cdot 2y}{(x^2 + y^2)^2} = \frac{x^3 (x^2 - y^2)}{(x^2 + y^2)^2} . \end{gathered} $$
At the origin $f(x, 0) = 0$ and $f(0, y) = 0$, so $f_x(0, 0) = f_y(0, 0) = 0$.
2. Let $r^2 = x^2 + y^2$. Since $x^2 \le r^2$ and $x^2 + 3y^2 \le 3r^2$, we get $|f_x| \le |y| \cdot r^2 \cdot 3r^2 / r^4 = 3|y|$. Since $|x^2 - y^2| \le r^2$ and $x^2 \le r^2$, we get $|f_y| \le |x| \cdot x^2 \cdot r^2 / r^4 \le |x|$. Away from the origin $f_x$ and $f_y$ are quotients of continuous functions. At the origin the bounds give $f_x \to 0$ and $f_y \to 0$, the values there. So $f$ is of class $C^1$.
3. The formula for $f_x$ has the factor $x^2$, so $f_x(0, y) = 0$ for all $y$, and $f_{xy}(0, 0) = 0$. For $x \ne 0$, $f_y(x, 0) = x^5 / x^4 = x$, and $f_y(0, 0) = 0$, so $f_y(x, 0) = x$ for all $x$ and $f_{yx}(0, 0) = 1$. By @thm:schwarz, the mixed partial derivatives cannot both be continuous at the origin.
:::

::: solution exr:hder-harmonic-examples
1. By the chain rule $\partial_i u = g'(r) \, x_i / r$, since $\partial_i r = x_i / r$. Again by the product rule and the chain rule,
$$ \partial_i^2 u = g''(r) \frac{x_i^2}{r^2} + g'(r) \Big( \frac1r - \frac{x_i^2}{r^3} \Big) . $$
The sum over $i$ uses $\sum x_i^2 = r^2$ and gives $g''(r) + g'(r) (n - 1)/r$.
2. For $n = 2$ and $g(r) = \ln r^2 = 2\ln r$: $g' = 2/r$ and $g'' = -2/r^2$, so $\Delta u = -2/r^2 + 2/r^2 = 0$. For $n \ge 3$ and $g(r) = r^{2 - n}$: $g' = (2 - n) r^{1 - n}$ and $g'' = (2 - n)(1 - n) r^{-n}$, so $\Delta u = (2 - n) r^{-n} \big( (1 - n) + (n - 1) \big) = 0$.
3. $\partial_i (uv) = (\partial_i u) v + u \, \partial_i v$, and once more $\partial_i^2 (uv) = (\partial_i^2 u) v + 2 \, \partial_i u \, \partial_i v + u \, \partial_i^2 v$. The sum over $i$ is the formula. If $u$ and $v$ are harmonic, $\Delta(uv) = 2 \nabla u \cdot \nabla v$, so $uv$ is harmonic if and only if $\nabla u \cdot \nabla v = 0$ at each point. For $x$ and $y$ the gradients $(1, 0)$ and $(0, 1)$ are orthogonal, and $xy$ is harmonic. For $x$ and $x$ we get $\Delta(x^2) = 2 \cdot 1 = 2$.
:::

::: solution exr:hder-hessian-gradient
1. $f(\mathbf{x}) = \tfrac12 \sum_{i, j} a_{ij} x_i x_j + \sum_i b_i x_i$. The variable $x_k$ is in the terms with $i = k$ and in the terms with $j = k$, so
$$ \partial_k f = \tfrac12 \Big( \sum_j a_{kj} x_j + \sum_i a_{ik} x_i \Big) + b_k = \tfrac12 \big( (A + A^{\mathsf T}) \mathbf{x} \big)_k + b_k . $$
This is a linear function of $\mathbf{x}$ plus a constant, so $\partial_l \partial_k f = \tfrac12 (a_{kl} + a_{lk})$, and $H_f = \tfrac12 (A + A^{\mathsf T})$. Only the symmetric part of $A$ matters, because $\mathbf{x}^{\mathsf T} A \mathbf{x} = \mathbf{x}^{\mathsf T} A^{\mathsf T} \mathbf{x}$.
2. Let $r = \lVert \mathbf{x} \rVert$. Then $\partial_i r = x_i / r$ and
$$ \partial_j \partial_i r = \frac{\delta_{ij}}{r} - \frac{x_i x_j}{r^3} = \frac1r (\delta_{ij} - u_i u_j) , $$
which is the entry $(i, j)$ of $\frac1r (I - \mathbf{u}\mathbf{u}^{\mathsf T})$. Since $\mathbf{u}^{\mathsf T} \mathbf{u} = 1$ we get $H_f \mathbf{u} = \frac1r (\mathbf{u} - \mathbf{u}) = \mathbf{0}$, and for $\mathbf{v} \perp \mathbf{u}$ we get $H_f \mathbf{v} = \mathbf{v} / r$. The cone is a straight line along each ray, so the second derivative in the direction $\mathbf{u}$ is 0. Across the rays the cone bends like a circle of radius $r$, and the second derivative is $1/r$.
:::

::: solution exr:hder-taylor-error
1. The function is of class $C^\infty$. By @thm:taylor-higher-order-rn with $\mathbf{a} = \mathbf{0}$, $\mathbf{h} = (x, y)$ and $k = 2$,
$$ f(x, y) - T_2(x, y) = \sum_{|\alpha| = 3} \frac{\partial^\alpha f(\mathbf{c})}{\alpha!} \, \mathbf{h}^\alpha $$
for a point $\mathbf{c}$ of the segment from $\mathbf{0}$ to $(x, y)$. Each partial derivative of order 3 of $e^x \cos y$ is $\pm e^x \cos y$ or $\pm e^x \sin y$. The first coordinate of $\mathbf{c}$ is at most $0.1$, so $|\partial^\alpha f(\mathbf{c})| \le e^{0.1}$. Then @eq:hder-multinomial with $m = 3$ and the numbers $|x|$, $|y|$ gives
$$ |f(x, y) - T_2(x, y)| \le e^{0.1} \sum_{|\alpha| = 3} \frac{|x|^{\alpha_1} |y|^{\alpha_2}}{\alpha!} = \frac{e^{0.1}}{3!} (|x| + |y|)^3 . $$
2. On the square $|x| + |y| \le 0.2$, so the bound is $1.10517 \cdot 0.008 / 6 = 0.001474 \le 0.00148$. At the corner, $f(0.1, 0.1) = 1.105171 \cdot 0.995004 = 1.099650$ and $T_2(0.1, 0.1) = 1.1$, so the error is $0.00035$. The bound is about four times too large: it gives all terms of order three the same sign and the largest size.
:::

::: solution exr:hder-stencil-error
1. $u(\pm h, 0) = u(0, \pm h) = h^4$ and $u(\mathbf{0}) = 0$, so the quotient is $4h^4 / h^2 = 4h^2$. Since $\Delta u = 12x^2 + 12y^2$ is 0 at the origin, the error is $4h^2$.
2. $u_{xxxx} = u_{yyyy} = 24$, so $M = 24$ and $M h^2 / 6 = 4h^2$. The bound is reached for each $h$, so no smaller constant works for all functions of class $C^4$.
:::

::: solution exr:hder-taylor-unique
1. Write $P = \sum_{m = 0}^k P_m$, where $P_m$ is the sum of the terms of $P$ of degree $m$. Then $P(t\mathbf{v}) = \sum_m t^m P_m(\mathbf{v})$. Fix $\mathbf{v} \ne \mathbf{0}$ and suppose some $P_m(\mathbf{v}) \ne 0$. Let $m_0 \le k$ be the smallest such $m$. Then $P(t\mathbf{v}) / t^{m_0} \to P_{m_0}(\mathbf{v}) \ne 0$ as $t \to 0$. But
$$ \frac{|P(t\mathbf{v})|}{|t|^{m_0}} = \frac{|P(t\mathbf{v})|}{\lVert t\mathbf{v} \rVert^k} \, \lVert \mathbf{v} \rVert^k \, |t|^{k - m_0} \to 0 , $$
since the first factor tends to 0. This contradiction gives $P_m(\mathbf{v}) = 0$ for all $m$, so $P(\mathbf{v}) = 0$ for all $\mathbf{v} \ne \mathbf{0}$, and $P(\mathbf{0}) = \lim P(t\mathbf{v}) = 0$ too. So $P$ is the zero function. Its coefficients are $\partial^\alpha P(\mathbf{0}) / \alpha! = 0$, so $P$ is the zero polynomial.
2. Let $T_k$ be the Taylor polynomial. By @eq:hder-taylor-k-peano, $f(\mathbf{a} + \mathbf{h}) = T_k(\mathbf{h}) + o(\lVert \mathbf{h} \rVert^k)$. Subtract: $P - T_k$ is a polynomial of degree at most $k$ and is $o(\lVert \mathbf{h} \rVert^k)$. By part 1, $P = T_k$.
3. From N1, $e^x = p(x) + r_1(x)$ with $p(x) = 1 + x + x^2/2 + x^3/6$ and $r_1(x) = o(|x|^3)$, and $\sin y = q(y) + r_2(y)$ with $q(y) = y - y^3/6$ and $r_2(y) = o(|y|^3)$. Then $e^x \sin y = pq + p r_2 + q r_1 + r_1 r_2$. The product $pq$ is $P(x, y) = y + xy + \tfrac12 x^2 y - \tfrac16 y^3$ plus terms of degree 4 to 6, which are $O(\lVert \mathbf{h} \rVert^4)$. Since $p$ and $q$ are bounded near 0 and $|x|, |y| \le \lVert \mathbf{h} \rVert$, the other three terms are $o(\lVert \mathbf{h} \rVert^3)$. So $e^x \sin y = P(x, y) + o(\lVert \mathbf{h} \rVert^3)$, and by part 2 the Taylor polynomial of order 3 is $y + xy + \tfrac12 x^2 y - \tfrac16 y^3$.
4. Let $\mathbf{a} = \mathbf{0}$ and $\mathbf{h} \in \mathbb{R}^n$. The segment $[\mathbf{0}, \mathbf{h}]$ is in $\mathbb{R}^n$, so @eq:hder-taylor-k-lagrange holds. Its last sum is 0, because all partial derivatives of order $k + 1$ vanish. So $f(\mathbf{h}) = \sum_{|\alpha| \le k} \partial^\alpha f(\mathbf{0}) \, \mathbf{h}^\alpha / \alpha!$ for each $\mathbf{h}$, a polynomial of degree at most $k$.
:::

::: solution exr:hder-mean-value-property
1. The closed disc is a compact subset of the open set $U$, so a slightly larger closed disc, of radius $R' > R$, is in $U$ too. Let $J = (-R', R')$, $\mathbf{e}(\theta) = (\cos\theta, \sin\theta)$ and $h(r, \theta) = u(\mathbf{a} + r\mathbf{e}(\theta))$. Here $\mathbf{a} + r\mathbf{e}(\theta)$ is in the closed disc of radius $R'$ for $r \in J$. By the chain rule
$$ \dot h(r, \theta) = \nabla u(\mathbf{a} + r\mathbf{e}) \cdot \mathbf{e} , \qquad \ddot h(r, \theta) = \mathbf{e}^{\mathsf T} H_u(\mathbf{a} + r\mathbf{e}) \, \mathbf{e} , $$
where the dot is the derivative in $r$. The partial derivatives of order 2 of $u$ are continuous on the compact disc of radius $R'$, so they are bounded there, and $\ddot h$ is bounded on $J \times [0, 2\pi]$. @lem:tech-differentiate-under gives $m'(r) = \frac{1}{2\pi} \int_0^{2\pi} \dot h(r, \theta) \, d\theta$. The same lemma for $\dot h$ in place of $h$ needs a bound on the third derivative in $r$. This is a sum of partial derivatives of order 3 of $u$ times products of $\cos\theta$ and $\sin\theta$, and it is bounded in the same way, since $u$ is of class $C^3$. So $m''(r) = \frac{1}{2\pi} \int_0^{2\pi} \ddot h(r, \theta) \, d\theta$.
2. In polar coordinates around $\mathbf{a}$, $v(r, \theta) = h(r, \theta)$, so $v_r = \dot h$ and $v_{rr} = \ddot h$. The function $u(\mathbf{a} + \mathbf{x})$ has the Laplacian $\Delta u(\mathbf{a} + \mathbf{x}) = 0$, so @eq:hder-polar-laplacian gives $\ddot h + \dot h / r + v_{\theta\theta} / r^2 = 0$ for $0 < r < R'$. Integrate over $\theta \in [0, 2\pi]$ and divide by $2\pi$. The last term gives $\big( v_\theta(r, 2\pi) - v_\theta(r, 0) \big) / (2\pi r^2) = 0$, since $v$ has the period $2\pi$ in $\theta$. So $m'' + m'/r = 0$, that is $(r m')' = r m'' + m' = 0$, and $r m'(r) = C$ on $(0, R')$ by the zero derivative test of N1.
3. Let $G$ bound $\lVert \nabla u \rVert$ on the disc of radius $R$. Then $|\dot h| \le G$ by the Cauchy-Schwarz inequality, so $|m'(r)| \le G$, and $|C| = |r m'(r)| \le rG$ for all small $r > 0$. So $C = 0$, $m' = 0$ on $(0, R')$, and $m$ is constant there. The function $m$ is differentiable on $J$, so it is continuous at 0, and $m(0) = u(\mathbf{a})$. Thus $m(r) = u(\mathbf{a})$ for $0 < r \le R$.
:::

::: solution exr:hder-mixed-zero
1. Fix $x$. The function $y \mapsto f_x(x, y)$ has the derivative $f_{xy}(x, y) = 0$, so it is constant: $f_x(x, y) = f_x(x, 0)$. Let $F(x, y) = f(x, y) - f(x, 0)$. Then $F_x(x, y) = f_x(x, y) - f_x(x, 0) = 0$, so for fixed $y$ the function $x \mapsto F(x, y)$ is constant, and $F(x, y) = F(0, y) = f(0, y) - f(0, 0)$. So $f(x, y) = g(x) + h(y)$ with $g(x) = f(x, 0)$ and $h(y) = f(0, y) - f(0, 0)$.
2. The map $(\xi, \eta) \mapsto (x, t)$ is linear, so $w$ is of class $C^2$, and $\partial x / \partial \xi = \partial x / \partial \eta = \tfrac12$, $\partial t / \partial \xi = \tfrac{1}{2c}$, $\partial t / \partial \eta = -\tfrac{1}{2c}$. By @eq:chain-classical, $w_\xi = \tfrac12 u_x + \tfrac{1}{2c} u_t$, and once more
$$ w_{\xi\eta} = \tfrac12 \big( \tfrac12 u_{xx} - \tfrac{1}{2c} u_{xt} \big) + \tfrac{1}{2c} \big( \tfrac12 u_{tx} - \tfrac{1}{2c} u_{tt} \big) = \frac{1}{4c^2} \big( c^2 u_{xx} - u_{tt} \big) = 0 , $$
where @prop:hessian-symmetric gives $u_{xt} = u_{tx}$. By part 1, $w(\xi, \eta) = F(\xi) + G(\eta)$. The inverse map is $\xi = x + ct$, $\eta = x - ct$, so $u(x, t) = F(x + ct) + G(x - ct)$: two waves that move to the left and to the right with speed $c$.
:::

::: solution exr:hder-laplacian-rotation
1. Let $A(\mathbf{x}) = Q\mathbf{x} + \mathbf{b}$, with $J_A = Q$. By the chain rule $\nabla v(\mathbf{x})^{\mathsf T} = \nabla u(A\mathbf{x})^{\mathsf T} Q$, so $\nabla v(\mathbf{x}) = Q^{\mathsf T} \nabla u(A\mathbf{x})$. This is the map $\nabla u \circ A$ followed by the linear map $Q^{\mathsf T}$. By @eq:hder-hessian-jacobian and the chain rule again, $H_v(\mathbf{x}) = Q^{\mathsf T} J_{\nabla u}(A\mathbf{x}) \, Q = Q^{\mathsf T} H_u(A\mathbf{x}) \, Q$.
2. The Laplacian is the trace of the Hessian matrix, and $\operatorname{tr}(XY) = \operatorname{tr}(YX)$. So $\Delta v(\mathbf{x}) = \operatorname{tr}(Q^{\mathsf T} H_u Q) = \operatorname{tr}(H_u Q Q^{\mathsf T}) = \operatorname{tr} H_u(A\mathbf{x}) = \Delta u(A\mathbf{x})$.
3. Let $Lu = u_{xx} + 2u_{yy}$, $u = x^2$, and let $Q$ be the rotation by $\pi/2$, $Q(x, y) = (-y, x)$. Then $v(x, y) = u(-y, x) = y^2$, and $Lv = 4$, but $(Lu) \circ Q = 2$.
:::

::: solution exr:hder-maximum-principle
1. $\Delta v = \Delta u + 2n\varepsilon = 2n\varepsilon > 0$ on $U$. The set $\overline U$ is closed and bounded, so it is compact, and the continuous function $v$ takes its maximum on $\overline U$ at a point $\mathbf{p}$. If $\mathbf{p}$ were in $U$, it would be a local maximum of $v$ in $U$, which @prop:hder-no-interior-max excludes. So $\mathbf{p} \in \overline U \setminus U$. Since $U$ is open, $\overline U \setminus U = \partial U$.
2. For $\mathbf{x} \in \overline U$,
$$ u(\mathbf{x}) \le v(\mathbf{x}) \le v(\mathbf{p}) = u(\mathbf{p}) + \varepsilon \lVert \mathbf{p} \rVert^2 \le \max_{\partial U} u + \varepsilon \rho^2 . $$
The maximum on $\partial U$ exists, since $\partial U$ is closed and bounded and $u$ is continuous. Let $\varepsilon \to 0$: $\max_{\overline U} u \le \max_{\partial U} u$. The other inequality holds because $\partial U \subseteq \overline U$.
3. The function $-u$ is harmonic too, so $\max_{\overline U} (-u) = \max_{\partial U} (-u)$, which is the statement for the minimum.
4. The difference $w$ of the two functions is continuous on $\overline U$, harmonic on $U$ and 0 on $\partial U$. By parts 2 and 3, its maximum and its minimum on $\overline U$ are 0, so $w = 0$.

Gauss proved in 1840 that the potential of masses has no maximum and no minimum in a region free of masses [@gauss1840]. The argument with $\varepsilon \lVert \mathbf{x} \rVert^2$ is the standard modern proof, as in [@evans2010].
:::
