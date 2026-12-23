---
title: Second-order equations in two variables
---

This section studies the equation
$$ a\, u_{xx} + 2b\, u_{xy} + c\, u_{yy} + H(x, y, u, u_x, u_y) = 0 $$ {#eq:pcl-second-order}
on an open set $U \subseteq \mathbb{R}^2$. The coefficients $a$, $b$, $c$ are continuous real functions of $(x, y)$ with $(a, b, c) \ne (0, 0, 0)$ at each point. The solutions $u$ are of class $C^2$, so $u_{xy} = u_{yx}$ by @thm:schwarz.

::: definition def:pcl-types (The three types)
At a point of $U$ the equation @eq:pcl-second-order is

1. a **hyperbolic equation** if $b^2 - ac > 0$;
2. a **parabolic equation** if $b^2 - ac = 0$;
3. an **elliptic equation** if $b^2 - ac < 0$.

It has a type on $U$ if it has this type at each point of $U$.
:::

::: lean def:pcl-types
:::

With $y = t$ the wave equation $c^2 u_{xx} - u_{tt} = 0$ has $b^2 - ac = c^2 > 0$: it is hyperbolic. The heat equation $k u_{xx} - u_t = 0$ has $b = c = 0$: it is parabolic. The Laplace equation has $b^2 - ac = -1$: it is elliptic.

The names come from conic sections. With numbers $p$ and $q$ in place of $\partial_x$ and $\partial_y$ the terms of order $2$ give the [[quadratic-form]]
$$ Q(p, q) = a p^2 + 2b\, pq + c q^2 = \begin{bmatrix} p & q \end{bmatrix} \begin{bmatrix} a & b \\ b & c \end{bmatrix} \begin{bmatrix} p \\ q \end{bmatrix} . $$ {#eq:pcl-form}
@fig:pcl-conics shows the curves $Q = 1$ for the three model equations.

::: figure fig:pcl-conics {fig=n9-pcl-conics width=0.95}
The level set $Q(p, q) = 1$. (a) $Q = p^2 + q^2$, elliptic: a closed curve. (b) $Q = p^2$, parabolic: two parallel lines. (c) $Q = p^2 - q^2$, hyperbolic: two branches. On the dashed lines in (c) $Q = 0$.
:::

## New coordinates

A change of variables near a point is a pair $\xi = \xi(x, y)$, $\eta = \eta(x, y)$ of class $C^2$ whose [[jacobian-matrix]] $J = \begin{bmatrix} \xi_x & \xi_y \\ \eta_x & \eta_y \end{bmatrix}$ is invertible. By @thm:inverse-function it has near the point an inverse of class $C^1$, and by the formula for its derivative the inverse is of class $C^2$. Write $u(x, y) = v(\xi(x, y), \eta(x, y))$. The chain rule gives $u_x = v_\xi \xi_x + v_\eta \eta_x$, and then
$$ u_{xx} = v_{\xi\xi} \xi_x^2 + 2 v_{\xi\eta} \xi_x \eta_x + v_{\eta\eta} \eta_x^2 + v_\xi \xi_{xx} + v_\eta \eta_{xx} . $$ {#eq:pcl-uxx}
The derivatives $u_{xy}$ and $u_{yy}$ have the same form. The last two terms have order $1$ in $v$. So the new equation is $A v_{\xi\xi} + 2B v_{\xi\eta} + C v_{\eta\eta} + \dots = 0$, where the dots contain only $\xi$, $\eta$, $v$, $v_\xi$ and $v_\eta$, and
$$ \begin{aligned} A &= a \xi_x^2 + 2b\, \xi_x \xi_y + c \xi_y^2 , \\ B &= a \xi_x \eta_x + b (\xi_x \eta_y + \xi_y \eta_x) + c \xi_y \eta_y , \\ C &= a \eta_x^2 + 2b\, \eta_x \eta_y + c \eta_y^2 . \end{aligned} $$ {#eq:pcl-new-coefficients}
So $A = Q(\nabla \xi)$ and $C = Q(\nabla \eta)$.

::: proposition prop:pcl-invariant (The type does not depend on the coordinates)
With @eq:pcl-new-coefficients, $B^2 - AC = (\det J)^2 (b^2 - ac)$. So a change of variables keeps the type at each point.
:::

::: proof
Let $M$ be the matrix of $Q$ in @eq:pcl-form. The rows of $J$ are $\nabla \xi$ and $\nabla \eta$, so @eq:pcl-new-coefficients says that the new matrix is $J M J^{\mathsf T}$. Its determinant is $AC - B^2 = (\det J)^2 (ac - b^2)$, and $(\det J)^2 > 0$.
:::

::: lean prop:pcl-invariant
:::

@exr:pcl-invariant asks for a second proof, without matrices.

::: example ex:pcl-wave-variables (The wave equation in the variables $x + ct$ and $x - ct$)
Take $c^2 u_{xx} - u_{tt} = 0$ on the plane, with $c > 0$, and let $\xi = x + ct$, $\eta = x - ct$. The coefficients are $c^2$, $0$ and $-1$, and $\xi_x = \eta_x = 1$, $\xi_t = c$, $\eta_t = -c$. So $A = c^2 - c^2 = 0$, $C = 0$ and $B = c^2 + c^2 = 2c^2$. The second derivatives of $\xi$ and $\eta$ are $0$, and the equation becomes $4c^2 v_{\xi\eta} = 0$.

So $(v_\xi)_\eta = 0$, and $v_\xi = \varphi(\xi)$ for some continuous $\varphi$. Let $F$ be an antiderivative of $\varphi$. Then $(v - F(\xi))_\xi = 0$, so $v = F(\xi) + G(\eta)$ and
$$ u(x, t) = F(x + ct) + G(x - ct) . $$ {#eq:pcl-two-waves}
Each solution of class $C^2$ is a sum of a wave that moves to the left and a wave that moves to the right. Conversely, all $F$ and $G$ of class $C^2$ give a solution. D'Alembert found this form in 1747 [@dalembert1747]. @fig:pcl-characteristics shows the two families of lines.
:::

::: figure fig:pcl-characteristics {fig=n9-pcl-characteristics width=0.7}
The characteristics of the wave equation with $c = 1$. In @eq:pcl-two-waves, $F$ is constant on each dashed line and $G$ on each solid line.
:::

## Curves on which $Q = 0$

The wave equation became simple because $Q(\nabla \xi) = Q(\nabla \eta) = 0$. We look for such functions in general. Let $a \ne 0$, and let $\varphi$ satisfy $Q(\nabla \varphi) = 0$ and $\varphi_y \ne 0$. A curve $y = y(x)$ on which $\varphi$ is constant has $\varphi_x + \varphi_y y' = 0$. Put $\varphi_x = -y' \varphi_y$ in $Q(\nabla \varphi) = 0$ and divide by $\varphi_y^2$:
$$ a\, y'^2 - 2b\, y' + c = 0 , \qquad y' = \frac{b \pm \sqrt{b^2 - ac}}{a} . $$ {#eq:pcl-characteristic-ode}
The solutions of this ordinary equation are called the characteristics of @eq:pcl-second-order. There are two families in the hyperbolic case, one in the parabolic case, and none in the elliptic case.

::: pitfall pit:pcl-sign (The sign of the middle term)
The equation for $y'$ has $-2b$. For $u_{xx} + 2 u_{xy} - 3 u_{yy} = 0$ the slopes solve $y'^2 - 2y' - 3 = 0$, so they are $3$ and $-1$, not $-3$ and $1$. To check, $\varphi = y - 3x$ has $\nabla \varphi = (-3, 1)$ and $Q(-3, 1) = 9 - 6 - 3 = 0$.
:::

::: lemma lem:pcl-first-integral (A function that is constant on the solution curves) {lean="none: Mathlib has no solution curves of a first-order linear equation in two variables and no first integrals"}
Let $\lambda$ be a real function of class $C^\infty$ near $(x_0, y_0)$. Then there is a function $\varphi$ of class $C^\infty$ near $(x_0, y_0)$ with $\varphi_x + \lambda \varphi_y = 0$ and $\varphi_y \ne 0$.
:::

::: proof
Let $Y(x; s)$ be the solution of $y' = \lambda(x, y)$ with $y(x_0) = s$. By @thm:exu-picard-lindelof and @cor:dep-ck it exists and is of class $C^\infty$ for $(x, s)$ near $(x_0, y_0)$. The map $(x, s) \mapsto (x, Y(x; s))$ has at $(x_0, y_0)$ the Jacobian determinant $\partial_s Y(x_0; y_0) = 1$. By @thm:inverse-function it has near this point an inverse $(x, y) \mapsto (x, \varphi(x, y))$, and $\varphi$ is of class $C^\infty$, by the formula for the derivative of the inverse. From $\varphi(x, Y(x; s)) = s$ the derivative in $x$ gives $\varphi_x + \lambda \varphi_y = 0$, and the derivative in $s$ gives $\varphi_y \, \partial_s Y = 1$, so $\varphi_y \ne 0$.
:::

## Canonical forms

A real function is real analytic near a point if it is the sum of a power series in $x - x_0$ and $y - y_0$ that converges near the point. In the next theorem "lower terms" means a function of $\xi$, $\eta$, $v$, $v_\xi$ and $v_\eta$.

::: theorem thm:pcl-canonical (Canonical forms) {lean="none: needs local characteristic coordinates from the inverse function theorem and the change of variables in a second-order operator, which Mathlib does not have"}
Let $a$, $b$, $c$ be of class $C^\infty$ near a point $P$ with $(a, b, c) \ne (0, 0, 0)$ at $P$. Suppose that @eq:pcl-second-order has the same type at all points near $P$. Then there is a change of variables of class $C^\infty$ near $P$ such that, after a division by a function without zeros, the equation becomes:

1. $v_{\xi\eta} + \text{lower terms} = 0$ in the hyperbolic case;
2. $v_{\eta\eta} + \text{lower terms} = 0$ in the parabolic case;
3. $v_{\xi\xi} + v_{\eta\eta} + \text{lower terms} = 0$ in the elliptic case, if $a$, $b$, $c$ are constant or real analytic near $P$.
:::

::: proof
The plan: Step 1 makes $a \ne 0$, and Steps 2 to 4 choose $\xi$ and $\eta$ in the three cases. Let $d = b^2 - ac$ and $P = (x_0, y_0)$.

Step 1: we can take $a(P) \ne 0$. If $a(P) = 0$ and $c(P) \ne 0$, exchange $x$ and $y$. If $a(P) = c(P) = 0$, then $b(P) \ne 0$. In the variables $x' = x + y$, $y' = y$ the new first coefficient is $Q(1, 1) = 2b(P) \ne 0$. Both changes are linear, so the coefficients stay smooth, or constant, or real analytic, and the type does not change. We work near $P$, where $a \ne 0$.

Step 2: the hyperbolic case. Here $d > 0$, so $\lambda_\pm = (b \pm \sqrt d)/a$ are of class $C^\infty$, with $\lambda_+ \ne \lambda_-$ and $a \lambda_\pm^2 - 2b \lambda_\pm + c = 0$. Let $\xi$ and $\eta$ be the functions of @lem:pcl-first-integral for $\lambda_+$ and $\lambda_-$. Then $\xi_x = -\lambda_+ \xi_y$, so
$$ A = \xi_y^2 (a \lambda_+^2 - 2b \lambda_+ + c) = 0 , $$
and $C = 0$ in the same way. The Jacobian determinant is $\xi_x \eta_y - \xi_y \eta_x = (\lambda_- - \lambda_+) \xi_y \eta_y \ne 0$. By @prop:pcl-invariant $B^2 = (\det J)^2 d > 0$, so we can divide the equation by $2B$.

Step 3: the parabolic case. Here $d = 0$, and $\lambda = b/a$ is a double root of the equation for the slope. Let $\xi$ be the function of @lem:pcl-first-integral for $\lambda$, and let $\eta = x$. Then $A = 0$ as in Step 2, and $\det J = \xi_x \cdot 0 - \xi_y \cdot 1 \ne 0$. By @prop:pcl-invariant $B^2 - AC = 0$, so $B = 0$. Last, $C = Q(1, 0) = a \ne 0$, and we divide by $a$.

Step 4: the elliptic case. Here $d < 0$. Let $\lambda = (b + i\sqrt{-d})/a$, so again $a\lambda^2 - 2b\lambda + c = 0$. Suppose that a complex function $\varphi$ of class $C^\infty$ near $P$ satisfies
$$ \varphi_x + \lambda \varphi_y = 0 , \qquad \varphi_y(P) = 1 , $$ {#eq:pcl-complex-first-integral}
and let $\xi = \operatorname{Re} \varphi$, $\eta = \operatorname{Im} \varphi$. The computation of Step 2 gives $a \varphi_x^2 + 2b \varphi_x \varphi_y + c \varphi_y^2 = 0$. Put $\varphi = \xi + i\eta$ in this equation. By @eq:pcl-new-coefficients the left side is $A - C + 2iB$, so $A = C$ and $B = 0$. At $P$, $\xi_y = 1$ and $\eta_y = 0$, and $\eta_x = -\operatorname{Im} \lambda$. So $\det J = \operatorname{Im} \lambda \ne 0$ at $P$, and near $P$ by continuity. By @prop:pcl-invariant $A^2 = AC - B^2 > 0$, and we divide by $A$.

It remains to find $\varphi$. If $a$, $b$, $c$ are constant, take $\varphi = y - \lambda x$. Now let them be real analytic near $P$. Their power series converge also for complex $x$ and $y$ near $x_0$ and $y_0$. Since $a \ne 0$ and $-d > 0$ at $P$, the formula for $\lambda$ gives a function that is continuous near $P$ in $\mathbb{C}^2$ and holomorphic in each variable. Let $|\lambda| \le K$ and $|\lambda_y| \le K$ for $|x - x_0| \le r$, $|y - y_0| \le r$. Choose $h > 0$ with $h \le r$, $hK \le r/2$ and $hK \le \frac12$. For $|z - x_0| \le h$ and $|s - y_0| \le r/2$ let $Y_0 = s$ and
$$ Y_{k+1}(z; s) = s + \int_{x_0}^z \lambda(\zeta, Y_k(\zeta; s)) \, d\zeta , $$
with the integral along the segment. By induction $|Y_k - y_0| \le r$. Each $Y_k$ is continuous, and holomorphic in $z$ and in $s$ (@prop:cif-integral-holomorphic). The difference of two values of $\lambda$ at the same $\zeta$ is at most $K$ times the distance, so $\sup |Y_{k+1} - Y_k| \le \frac12 \sup |Y_k - Y_{k-1}|$. So $Y_k$ converges uniformly to a function $Y$, which is holomorphic in $z$ and in $s$ by @thm:cif-weierstrass. The limit satisfies $Y_z = \lambda(z, Y)$ and $Y(x_0; s) = s$.

For real $x$ consider the map $(x, s) \mapsto (x, Y(x; s))$ of $\mathbb{R} \times \mathbb{C} = \mathbb{R}^3$. It is of class $C^\infty$: by Cauchy's formula for derivatives (@thm:cif-derivative-formula) all derivatives of $Y$ in $z$ and $s$ are continuous, as the proof of @lem:pcl-loss shows. At $(x_0, y_0)$ we have $\partial_s Y = 1$, so its derivative is invertible. By @thm:inverse-function there is a smooth inverse $(x, y) \mapsto (x, \varphi(x, y))$ for $(x, y)$ near $P$ in $\mathbb{R} \times \mathbb{C}$. For fixed $x$ the function $y \mapsto \varphi(x, y)$ is the inverse of a holomorphic function with nonzero derivative, so it is holomorphic (@prop:conf-inverse). As in @lem:pcl-first-integral, the derivative of $\varphi(x, Y(x; s)) = s$ in $x$ gives $\varphi_x + \lambda \varphi_y = 0$. Since $\varphi(x_0, y) = y$, also $\varphi_y(P) = 1$. Restrict $\varphi$ to real $y$.
:::

If $H$ is linear in $u$, $u_x$ and $u_y$, then the lower terms are linear too, by @eq:pcl-uxx. In the hyperbolic case the variables $\xi + \eta$ and $\xi - \eta$ give a second form, $v_{\xi\xi} - v_{\eta\eta} + \text{lower terms} = 0$.

::: remark rem:pcl-smooth-elliptic (Smooth coefficients in the elliptic case, stated)
Part 3 is true for all coefficients of class $C^\infty$. The proof above does not give this, since a smooth $\lambda$ has no values at complex points. The solutions of $A = C$, $B = 0$ are called isothermal coordinates, and Chern proves that they exist [@chern1955].
:::

## An equation that changes its type

::: example ex:pcl-tricomi (The Tricomi equation)
The Tricomi equation is $y u_{xx} + u_{yy} = 0$. Here $a = y$, $b = 0$, $c = 1$ and $b^2 - ac = -y$. So it is hyperbolic for $y < 0$, parabolic on the line $y = 0$ and elliptic for $y > 0$.

For $y < 0$ equation @eq:pcl-characteristic-ode is $y\, y'^2 + 1 = 0$, that is $\frac{dx}{dy} = \pm \sqrt{-y}$. The solutions are
$$ x \pm \tfrac23 (-y)^{3/2} = \text{const} . $$ {#eq:pcl-tricomi-curves}
At a point $(x_0, 0)$ two of these curves meet with a common vertical tangent. For $\xi = x + \frac23 (-y)^{3/2}$, $\eta = x - \frac23 (-y)^{3/2}$ and $s = \sqrt{-y}$ we have $\xi_y = -s$, $\eta_y = s$, $\xi_{yy} = \frac{1}{2s}$ and $\eta_{yy} = -\frac{1}{2s}$. So $A = C = 0$ and $B = -2s^2$. The equation becomes $-4s^2 v_{\xi\eta} + \frac{1}{2s} (v_\xi - v_\eta) = 0$. Since $\xi - \eta = \frac43 s^3$, this is
$$ v_{\xi\eta} = \frac{v_\xi - v_\eta}{6 (\xi - \eta)} . $$
The coefficient has no limit on the line $y = 0$, where $\xi = \eta$ and the type changes. @fig:pcl-tricomi shows the curves.
:::

::: figure fig:pcl-tricomi {fig=n9-pcl-tricomi width=0.85}
The Tricomi equation. Above the line $y = 0$ it has no real characteristics. Below it the two families @eq:pcl-tricomi-curves start vertically from the line.
:::

::: check chk:pcl-two-variables
1. Find the type of $u_{xx} + 2x u_{xy} + y u_{yy} = 0$ at the points $(2, 1)$, $(1, 1)$ and $(0, 1)$.
2. Find the characteristics of $u_{xx} - 4 u_{yy} = 0$, and all its solutions of class $C^2$ on the plane.
3. Why can a change of variables not bring the heat equation to the form $v_{\xi\xi} + v_{\eta\eta} + \dots = 0$?
:::
