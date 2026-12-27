---
title: Solutions
---

## Check yourself

::: answer chk:inv-local
1. $D\mathbf{f}(x, y) = \begin{bmatrix} 1 & 1 \\ y & x \end{bmatrix}$, with the determinant $x - y$. It is zero exactly on the line $y = x$. Since $x + y$ and $xy$ do not change when $x$ and $y$ are swapped, $\mathbf{f}(x, y) = \mathbf{f}(y, x)$. Each disc around a point $(c, c)$ contains the two points $(c + t, c - t)$ and $(c - t, c + t)$ for small $t > 0$, and $\mathbf{f}$ sends both to the same point. So $\mathbf{f}$ is not one to one near $(c, c)$.
2. By @prop:inverse-derivative-rn, $D\mathbf{g}(\mathbf{f}(\mathbf{a})) = \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}^{-1} = -\frac12 \begin{bmatrix} 4 & -2 \\ -3 & 1 \end{bmatrix} = \begin{bmatrix} -2 & 1 \\ 1.5 & -0.5 \end{bmatrix}$.
:::

::: answer chk:inv-contraction
1. By @prop:operator-norm-bound, $\lVert A \rVert \le (0.09 + 0.16 + 0.09)^{1/2} = \sqrt{0.34} \approx 0.583 < 1$. So $\mathbf{g}$ is a contraction of $\mathbb{R}^2$, since $\lVert \mathbf{g}(\mathbf{x}) - \mathbf{g}(\mathbf{y}) \rVert = \lVert A(\mathbf{x} - \mathbf{y}) \rVert$. The fixed point solves $(I - A)\mathbf{x} = \mathbf{b}$, that is, $0.7x - 0.4y = 1$ and $0.7y = 1$. So $y = \tfrac{10}{7}$ and $x = \tfrac{110}{49}$.
2. The bound is $0.5^k \cdot 2/0.5 = 4 \cdot 2^{-k}$. It is below $10^{-3}$ when $2^k > 4000$, so for $k \ge 12$.
:::

::: answer chk:inv-inverse
1. $D\mathbf{f}(x, y) = \begin{bmatrix} 1 & 2y \\ 2x & 1 \end{bmatrix}$ is the identity at the origin. By @thm:inverse-function there is a local inverse $\mathbf{g}$ near $(0, 0)$, and $D\mathbf{g}(0, 0) = I$. So $\mathbf{g}(0.01, 0.02) \approx (0.01, 0.02)$. One correction from the equations $x = 0.01 - y^2$ and $y = 0.02 - x^2$ gives $(0.0096, 0.0199)$.
2. The set $V$ must be open, and $\mathbf{f}$ must send $V$ onto $W$. We define $V$ inside the open ball, and for this we need each solution $\mathbf{x}$ with $\mathbf{f}(\mathbf{x})$ in $W$ to lie in the open ball. A solution on the sphere $\lVert \mathbf{x} - \mathbf{a} \rVert = r$ would be lost.
:::

::: answer chk:inv-implicit-two
1. For $F(x, y) = y^5 + y - x$, $F_y = 5y^4 + 1 > 0$. For each $x$ the function $y \mapsto y^5 + y$ is strictly increasing with the limits $\pm\infty$, so it takes the value $x$ exactly once, at $y = \varphi(x)$. Near each point of the curve, @thm:implicit-function-two-variables gives a $C^1$ function whose graph is the curve, and this function agrees with $\varphi$. So $\varphi$ is of class $C^1$ on $\mathbb{R}$, and $\varphi'(2) = -F_x/F_y = 1/(5 + 1) = \tfrac16$.
2. For $F(x, y) = e^y + xy - 1$, $F_x = y = 0$ and $F_y = e^y + x = 1$ at $(0, 0)$. The slope is $-0/1 = 0$.
:::

::: answer chk:inv-implicit
1. For $F = xyz + \sin(x + y + z)$, $F_z = xy + \cos(x + y + z) = 1 \ne 0$ at the origin, so $z$ is a $C^1$ function of $(x, y)$ near it. Also $F_x = yz + \cos(x + y + z) = 1$ and $F_y = 1$ there. So $\partial z / \partial x = -1$ and $\partial z / \partial y = -1$.
2. Two unknowns are free, and three are functions of them: $n - m = 5 - 3 = 2$.
:::

::: answer chk:inv-level-sets
1. $\nabla F = (3x^2 - 3, \ -2y)$ is zero at $(\pm 1, 0)$, where $F(1, 0) = -2$ and $F(-1, 0) = 2$. The critical values are $\pm 2$. For $c \ne \pm 2$ the value is regular, and the level set is a smooth curve at each of its points.
2. $D\mathbf{F} = \begin{bmatrix} 2x & 2y & -2z \\ 0 & 0 & 1 \end{bmatrix}$ has rank $2$ unless $x = y = 0$. A point with $x = y = 0$ and $\mathbf{F} = (0, \sqrt2)$ would have $z = \sqrt2$ and $-z^2 = 0$, which is impossible. So $(0, \sqrt2)$ is a regular value. At $(1, 1, \sqrt2)$ the kernel is given by $2v_1 + 2v_2 - 2\sqrt2 v_3 = 0$ and $v_3 = 0$. The tangent space is the line spanned by $(1, -1, 0)$. The level set is the circle $x^2 + y^2 = 2$ in the plane $z = \sqrt2$.
:::

::: answer chk:inv-newton
1. $\mathbf{F}(1, 0) = (-3, -1)$ and $D\mathbf{F}(1, 0) = \begin{bmatrix} 2 & 0 \\ 0 & 1 \end{bmatrix}$. The step solves $2s_1 = 3$, $s_2 = 1$, so $\mathbf{x}_1 = (2.5, 1)$.
2. One step. The affine approximation of $A\mathbf{x} - \mathbf{b}$ is the map itself, so the first step lands on the solution $A^{-1}\mathbf{b}$.
:::

## Exercises

::: solution exr:inv-exp-map
1. $D\mathbf{f}(x, y) = \begin{bmatrix} e^x \cos y & -e^x \sin y \\ e^x \sin y & e^x \cos y \end{bmatrix}$, and $\det D\mathbf{f} = e^{2x}(\cos^2 y + \sin^2 y) = e^{2x} > 0$. By @thm:inverse-function, $\mathbf{f}$ is a local diffeomorphism at every point.
2. $\mathbf{f}(x, y + 2\pi) = \mathbf{f}(x, y)$.
3. $D\mathbf{f}(0, \pi/2) = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$, so $D\mathbf{g}(0, 1) = \begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix}$. As a check, near $(0, 1)$ the inverse is $\mathbf{g}(u, v) = (\ln \sqrt{u^2 + v^2}, \theta)$ with the polar angle $\theta$ near $\pi/2$, and its partial derivatives at $(0, 1)$ agree.
:::

::: solution exr:inv-implicit-apply
1. $F_x = 3x^2 - 3y = \tfrac{27}{4} - \tfrac92 = \tfrac94$ and $F_y = 3y^2 - 3x = \tfrac94$. Since $F_y \ne 0$, the theorem applies, and $\varphi'(\tfrac32) = -1$.
2. $F_x = F_y = 0$ at the origin, so the theorem says nothing. In fact the curve, the folium of Descartes, crosses itself at the origin. Near the origin it has one branch close to $y = x^2/3$ and one close to $x = y^2/3$. So above a small $x > 0$ it has three points near the origin, and it is not a graph of a function of $x$.
3. $F = xe^y + y$ has $F_y = xe^y + 1 = 1$ and $F_x = e^y = 1$ at $(0, 0)$. So $\varphi'(0) = -1$.
:::

::: solution exr:inv-regular-values
1. $\nabla F = (2x, -2y)$ is zero only at the origin, the only critical point. The only critical value is $F(0, 0) = 0$, and every $c \ne 0$ is a regular value.
2. $F = 1$ is a hyperbola with two branches, opening to the left and to the right. $F = -1$ is a hyperbola opening up and down. $F = 0$ is the pair of lines $y = \pm x$. The levels $\pm 1$ are smooth curves at each point. The level $0$ is not smooth at the origin, where the two lines cross.
3. $\nabla F(\sqrt2, 1) = (2\sqrt2, -2)$, so the tangent space is $\{\mathbf{v} : 2\sqrt2 v_1 - 2v_2 = 0\}$, the line spanned by $(1, \sqrt2)$. The tangent line is $(\sqrt2, 1) + t(1, \sqrt2)$.
:::

::: solution exr:inv-contraction-practice
1. $D\mathbf{g}(x, y) = \tfrac14 \begin{bmatrix} 0 & -\sin y \\ \cos x & 0 \end{bmatrix}$. For $\mathbf{h} = (h_1, h_2)$, $\lVert D\mathbf{g}\,\mathbf{h} \rVert^2 = \tfrac{1}{16}(h_2^2 \sin^2 y + h_1^2 \cos^2 x) \le \tfrac{1}{16} \lVert \mathbf{h} \rVert^2$. So $\lVert D\mathbf{g} \rVert \le \tfrac14$, and by the mean value inequality on the convex set $\mathbb{R}^2$, $\mathbf{g}$ is a contraction with $L = \tfrac14$.
2. $\mathbf{x}_1 = \mathbf{g}(0, 0) = (\tfrac12, \tfrac12)$ and $\mathbf{x}_2 = \big(\tfrac14(1 + \cos 0.5), \ \tfrac14 \sin 0.5 + \tfrac12\big) \approx (0.46940, 0.61986)$. The fixed point is about $(0.45493, 0.60985)$.
3. $\lVert \mathbf{x}_1 - \mathbf{x}_0 \rVert = \sqrt2/2$, so the bound is $4^{-k} (\sqrt2/2)/(3/4) \approx 0.9428 \cdot 4^{-k}$. It is below $10^{-6}$ when $4^k > 942809$, so for $k \ge 10$.
:::

::: solution exr:inv-newton-one-step
1. $\mathbf{F}(2, 0) = (0, -1)$ and $D\mathbf{F}(2, 0) = \begin{bmatrix} 4 & 0 \\ 0 & 2 \end{bmatrix}$, so $\mathbf{s} = (0, 0.5)$ and $\mathbf{x}_1 = (2, 0.5)$, the same point as from $(2, 1)$ in @ex:inv-newton-circle.
2. $D\mathbf{F}(1, 1) = \begin{bmatrix} 2 & 2 \\ 1 & 1 \end{bmatrix}$ is singular, so the linear system of @alg:newton-rn has no unique solution. On the line $y = x$ the gradients $(2x, 2y)$ and $(y, x)$ of the two components are parallel. So at each point of this line the circle $x^2 + y^2 = r^2$ and the hyperbola $xy = c$ through the point are tangent to each other, and the zero lines of the two affine approximations are parallel. They meet nowhere or everywhere. The circle of radius $2$ and the hyperbola $xy = 1$ cross the line $y = x$ at the different points $(\sqrt2, \sqrt2)$ and $(1, 1)$, and their four common points lie off the line, in pairs symmetric about it.
:::

::: solution exr:inv-second-derivative
1. By @eq:inv-implicit-derivative, $\varphi'(x) = -F_x(x, \varphi(x))/F_y(x, \varphi(x))$. Since $F$ is of class $C^2$ and $\varphi$ of class $C^1$, the right side is of class $C^1$ by the chain rule, so $\varphi$ is of class $C^2$. The derivatives of $x \mapsto F_x(x, \varphi(x))$ and $x \mapsto F_y(x, \varphi(x))$ are $F_{xx} + F_{xy}\varphi'$ and $F_{xy} + F_{yy}\varphi'$. The quotient rule gives
$$ \varphi'' = -\frac{(F_{xx} + F_{xy}\varphi') F_y - F_x (F_{xy} + F_{yy}\varphi')}{F_y^2} . $$
Put $\varphi' = -F_x/F_y$: the numerator becomes $(F_{xx}F_y^2 - 2F_{xy}F_xF_y + F_{yy}F_x^2)/F_y$, and the formula follows.
2. At $(0.6, 0.8)$: $F_x = 1.2$, $F_y = 1.6$, $F_{xx} = F_{yy} = 2$, $F_{xy} = 0$. The formula gives $-(2 \cdot 2.56 + 2 \cdot 1.44)/4.096 = -8/4.096 = -1.953125$. From $\varphi(x) = \sqrt{1 - x^2}$, $\varphi''(x) = -(1 - x^2)^{-3/2}$, and $\varphi''(0.6) = -1/0.512 = -1.953125$.
:::

::: solution exr:inv-not-c1
1. For $x \ne 0$, $f$ is differentiable by the product and chain rules. At $0$, $\big(f(h) - f(0)\big)/h = 1 + 2h\sin(1/h)$, and $|2h \sin(1/h)| \le 2|h| \to 0$. So $f'(0) = 1$.
2. For $x \ne 0$, $f'(x) = 1 + 4x\sin(1/x) - 2\cos(1/x)$. At $x = 1/(2\pi k)$, $\sin(1/x) = 0$ and $\cos(1/x) = 1$, so $f'(x) = -1$. At $x = 1/((2k + 1)\pi)$, $\cos(1/x) = -1$, so $f'(x) = 3$.
3. Suppose $f$ is one to one on $(-\delta, \delta)$. It is continuous, so it is strictly monotone there (@prop:int-injective-monotone). If it is increasing, then $f' \ge 0$ at each point of the interval, but $f'(1/(2\pi k)) = -1$ for each $k$ with $1/(2\pi k) < \delta$. If it is decreasing, then $f'(0) \le 0$, but $f'(0) = 1$. So $f$ is not one to one. The hypothesis that fails is the class $C^1$: $f'$ takes the value $-1$ at points arbitrarily close to $0$, so it is not continuous at $0$.
:::

::: solution exr:inv-polar-inverse
1. $D\mathbf{P}(r, \theta) = \begin{bmatrix} \cos\theta & -r\sin\theta \\ \sin\theta & r\cos\theta \end{bmatrix}$ with the determinant $r$. The Jacobian matrix of the local inverse $(x, y) \mapsto (r, \theta)$ is its inverse:
$$ \begin{bmatrix} \partial r/\partial x & \partial r/\partial y \\ \partial \theta/\partial x & \partial \theta/\partial y \end{bmatrix} = \begin{bmatrix} \cos\theta & \sin\theta \\ -\sin\theta/r & \cos\theta/r \end{bmatrix} = \begin{bmatrix} x/r & y/r \\ -y/r^2 & x/r^2 \end{bmatrix} . $$
2. $\partial \sqrt{x^2 + y^2}/\partial x = x/\sqrt{x^2 + y^2} = x/r$.
3. $\partial x/\partial \theta = -r\sin\theta = -y$, so $1/(\partial x/\partial \theta) = -1/y$, while $\partial \theta/\partial x = -y/r^2$. They agree only when $y^2 = r^2$, that is, $x = 0$. The two partial derivatives hold different variables fixed: $\partial \theta/\partial x$ holds $y$ fixed, and $\partial x/\partial \theta$ holds $r$ fixed. The rule of the inverse holds for the whole Jacobian matrices, not for single entries.
:::

::: solution exr:inv-space-curve
1. $D\mathbf{F}(1, 1, 1) = \begin{bmatrix} 2 & 2 & 2 \\ 2 & -2 & 1 \end{bmatrix}$. The rows are not proportional, so the rank is $2$.
2. The kernel is spanned by the cross product of the rows, $(2, 2, 2) \times (2, -2, 1) = (6, 2, -8)$, or by $(3, 1, -4)$. The tangent line is $(1, 1, 1) + t(3, 1, -4)$.
3. The $2 \times 2$ minors of the columns $(y, z)$, $(x, z)$, $(x, y)$ are $6$, $-2$ and $-8$, all nonzero. So each of $x$, $y$, $z$ can serve as the parameter. Along the tangent direction $(3, 1, -4)$, $dy/dx = \tfrac13$ and $dz/dx = -\tfrac43$. The formula $-B^{-1}A$ with $A = \begin{bmatrix} 2 \\ 2 \end{bmatrix}$ and $B = \begin{bmatrix} 2 & 2 \\ -2 & 1 \end{bmatrix}$ gives the same.
:::

::: solution exr:inv-one-variable
The derivative $f'$ is continuous and never zero, so by the intermediate value theorem it has one sign. Say $f' > 0$. By the mean value theorem $f$ is strictly increasing, so it is one to one. Its image $J$ is an interval (@cor:int-image-interval). It has no largest element, since $f(x + 1) > f(x)$, and no smallest one, so $J$ is open. The inverse $g \colon J \to \mathbb{R}$ is continuous (@thm:continuous-inverse) and differentiable with $g'(y) = 1/f'(g(y))$ (@thm:inverse-derivative), which is continuous. So $f$ is a diffeomorphism of $\mathbb{R}$ onto $J$.

In the plane the argument has nothing to stand on. The sign of $f'$ tells in which direction $f$ moves along the line, and the mean value theorem turns this into a global statement. The sign of $\det D\mathbf{f}$ only says that $\mathbf{f}$ keeps the orientation near each point. The exponential map has $\det D\mathbf{f} > 0$ everywhere, and it winds each vertical line around the origin infinitely often.
:::

::: solution exr:inv-cusp
1. $D\mathbf{f}(x, y) = \begin{bmatrix} 1 & 0 \\ y & 3y^2 + x \end{bmatrix}$, so $\det D\mathbf{f} = 3y^2 + x$. It is zero on the parabola $x = -3y^2$, which opens to the left.
2. $\mathbf{f}(-t^2, y) = (-t^2, \ y(y - t)(y + t))$, so the three points $(-t^2, 0)$ and $(-t^2, \pm t)$ have the image $(-t^2, 0)$. They tend to the origin as $t \to 0$, so each disc around the origin contains three points with one image.
3. If $\mathbf{f}(x, y) = \mathbf{f}(x', y')$, then $x = x'$ and $y^3 + xy = y'^3 + xy'$. For $x > 0$ the function $y \mapsto y^3 + xy$ has the derivative $3y^2 + x > 0$, so it is strictly increasing, and $y = y'$.
:::

::: solution exr:inv-perturbation
1. For each $\mathbf{h}$, $\mathbf{h} = A^{-1}N\mathbf{h} - A^{-1}(N - A)\mathbf{h}$, so $\lVert \mathbf{h} \rVert \le \lVert A^{-1} \rVert \, \lVert N\mathbf{h} \rVert + \theta \lVert \mathbf{h} \rVert$, and
$$ \lVert \mathbf{h} \rVert \le \frac{\lVert A^{-1} \rVert}{1 - \theta} \, \lVert N\mathbf{h} \rVert . $$
If $N\mathbf{h} = \mathbf{0}$, then $\mathbf{h} = \mathbf{0}$, so $N$ is invertible (@thm:invertible-matrix). With $\mathbf{h} = N^{-1}\mathbf{k}$ the inequality gives the bound for $\lVert N^{-1} \rVert$.
2. $N^{-1} - A^{-1} = N^{-1}(A - N)A^{-1}$, as you see by multiplying out. By @prop:rn-operator-norm-rules and part 1, $\lVert N^{-1} - A^{-1} \rVert \le \lVert N^{-1} \rVert \, \lVert A - N \rVert \, \lVert A^{-1} \rVert \le \lVert A^{-1} \rVert^2 \lVert N - A \rVert/(1 - \theta)$. If $N \to A$, the right side tends to $0$, with $\theta = \tfrac12$ for $N$ close to $A$. So $N^{-1} \to A^{-1}$.
:::

::: solution exr:inv-newton-compute
1. From $(2, 2, 0)$ the iterates converge to $(1, 2, 1)$. From $(2, 1, 1)$ they converge to about $(1.94823, 0.80282, 1.24895)$, another solution: its coordinates add up to $4$, its squares add up to $6$, and $1.24895^3 \approx 1.94823$.
2. The errors are:

| $k$ | from $(2, 2, 0)$ | from $(2, 1, 1)$ |
| --- | --- | --- |
| 0 | $1.414$ | $3.218 \cdot 10^{-1}$ |
| 1 | $1.871$ | $1.683 \cdot 10^{-1}$ |
| 2 | $7.071 \cdot 10^{-1}$ | $1.706 \cdot 10^{-2}$ |
| 3 | $1.700 \cdot 10^{-1}$ | $1.969 \cdot 10^{-4}$ |
| 4 | $1.539 \cdot 10^{-2}$ | $2.577 \cdot 10^{-8}$ |
| 5 | $1.496 \cdot 10^{-4}$ | |
| 6 | $1.446 \cdot 10^{-8}$ | |

From $(2, 2, 0)$ the first step increases the error: the start is too far for @thm:newton-rn. From then on, the exponent of the error about doubles at each step, and the plot of $\log_{10} e_k$ bends down like the one in @fig:inv-newton-rn-steps.

3. At $(1.5, 1.5, 1.5)$ the Jacobian matrix has the rows $(3, 3, 3)$, $(1, 1, 1)$ and $(1, 0, -6.75)$. The first two rows are proportional, so the matrix is singular, and the Go function returns the error of a zero pivot.
:::

::: solution exr:inv-from-implicit
Let $\mathbf{b} = \mathbf{f}(\mathbf{a})$. The map $\mathbf{F}(\mathbf{y}, \mathbf{x}) = \mathbf{f}(\mathbf{x}) - \mathbf{y}$ is of class $C^1$ on the open set $\mathbb{R}^n \times U$ of $\mathbb{R}^{2n}$, with $\mathbf{F}(\mathbf{b}, \mathbf{a}) = \mathbf{0}$, and its Jacobian matrix is $\begin{bmatrix} -I & D\mathbf{f}(\mathbf{x}) \end{bmatrix}$. The block of $\mathbf{x}$ at $(\mathbf{b}, \mathbf{a})$ is $D\mathbf{f}(\mathbf{a})$, which is invertible. By @thm:implicit-function there are an open set $V'$ of $\mathbb{R}^n$ with $\mathbf{b} \in V'$, an open set $W'$ with $(\mathbf{b}, \mathbf{a}) \in W'$, and a $C^1$ map $\boldsymbol{\varphi} \colon V' \to \mathbb{R}^n$ with
$$ \{ (\mathbf{y}, \mathbf{x}) \in W' : \mathbf{f}(\mathbf{x}) = \mathbf{y} \} = \{ (\mathbf{y}, \boldsymbol{\varphi}(\mathbf{y})) : \mathbf{y} \in V' \} . $$
Let $V = \{\mathbf{x} \in U : (\mathbf{f}(\mathbf{x}), \mathbf{x}) \in W'\}$ and $W = V'$. The set $V$ is open, as the preimage of $W'$ under the continuous map $\mathbf{x} \mapsto (\mathbf{f}(\mathbf{x}), \mathbf{x})$ on $U$, and it contains $\mathbf{a}$.

For $\mathbf{x}$ in $V$, the point $(\mathbf{f}(\mathbf{x}), \mathbf{x})$ lies in the left set, so $\mathbf{f}(\mathbf{x}) \in V'$ and $\mathbf{x} = \boldsymbol{\varphi}(\mathbf{f}(\mathbf{x}))$. So $\mathbf{f}$ is one to one on $V$, and $\mathbf{f}(V) \subseteq W$. For $\mathbf{y}$ in $W$, the point $(\mathbf{y}, \boldsymbol{\varphi}(\mathbf{y}))$ lies in $W'$ and $\mathbf{f}(\boldsymbol{\varphi}(\mathbf{y})) = \mathbf{y}$. So $\boldsymbol{\varphi}(\mathbf{y})$ lies in $V$, and $\mathbf{y} = \mathbf{f}(\boldsymbol{\varphi}(\mathbf{y}))$ lies in $\mathbf{f}(V)$. So $\mathbf{f}$ sends $V$ one to one onto $W$, with the inverse $\boldsymbol{\varphi}$ of class $C^1$. Formula @eq:inv-implicit-jacobian gives $D\boldsymbol{\varphi}(\mathbf{y}) = -D\mathbf{f}(\mathbf{x})^{-1}(-I) = D\mathbf{f}(\mathbf{x})^{-1}$ with $\mathbf{x} = \boldsymbol{\varphi}(\mathbf{y})$, as in @eq:inv-ift-derivative. So the two theorems are equivalent: each follows from the other.
:::

::: solution exr:inv-system-near
1. In the order $(x, y, z, u)$ the Jacobian matrix at the origin is $\begin{bmatrix} 1 & 1 & 1 & 0 \\ 1 & -1 & 1 & 1 \end{bmatrix}$. The block of $(x, y)$ is $B = \begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}$ with $\det B = -2$, and the block of $(z, u)$ is $A = \begin{bmatrix} 1 & 0 \\ 1 & 1 \end{bmatrix}$. With $B^{-1} = \tfrac12 \begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}$,
$$ -B^{-1}A = -\frac12 \begin{bmatrix} 2 & 1 \\ 0 & -1 \end{bmatrix} = \begin{bmatrix} -1 & -\tfrac12 \\ 0 & \tfrac12 \end{bmatrix} . $$
So $\partial x/\partial z = -1$, $\partial x/\partial u = -\tfrac12$, $\partial y/\partial z = 0$ and $\partial y/\partial u = \tfrac12$.
2. The estimate is $x \approx -0.1 - 0.1 = -0.2$ and $y \approx 0.1$. The system is linear in $x$ and $y$: the sum and the difference of the equations give $x = -\tfrac12(2z + u + u^2 + z^3) = -0.2205$ and $y = \tfrac12(u - u^2 + z^3) = 0.0805$.
3. The columns are $(1, 1)$ for $x$, $(1, -1)$ for $y$, $(1, 1)$ for $z$ and $(0, 1)$ for $u$. Each pair of columns forms an invertible matrix except the pair of $x$ and $z$, which are equal. So the theorem applies to all pairs except $(x, z)$. Suppose that $x = \psi_1(y, u)$ and $z = \psi_2(y, u)$ are $C^1$ near the origin, with $\psi_1(0, 0) = \psi_2(0, 0) = 0$, and solve the system. Differentiate both equations by $y$ at the origin, where $z = 0$:
$$ \partial_y \psi_1 + 1 + \partial_y \psi_2 = 0, \qquad \partial_y \psi_1 - 1 + \partial_y \psi_2 = 0 . $$
Subtracting gives $2 = 0$, a contradiction. So no such functions exist.
:::

::: solution exr:inv-global-lipschitz
1. Fix $\mathbf{y}$. The equation $\mathbf{f}(\mathbf{x}) = \mathbf{y}$ says $\mathbf{x} = \mathbf{y} - \mathbf{g}(\mathbf{x})$. The map $\mathbf{x} \mapsto \mathbf{y} - \mathbf{g}(\mathbf{x})$ is a contraction of the closed set $\mathbb{R}^n$ with the constant $L$, so by @thm:contraction-rn it has exactly one fixed point. So $\mathbf{f}$ is a bijection. For all $\mathbf{x}, \mathbf{x}'$,
$$ \lVert \mathbf{x} - \mathbf{x}' \rVert \le \lVert \mathbf{f}(\mathbf{x}) - \mathbf{f}(\mathbf{x}') \rVert + \lVert \mathbf{g}(\mathbf{x}) - \mathbf{g}(\mathbf{x}') \rVert \le \lVert \mathbf{f}(\mathbf{x}) - \mathbf{f}(\mathbf{x}') \rVert + L \lVert \mathbf{x} - \mathbf{x}' \rVert , $$
so $\lVert \mathbf{x} - \mathbf{x}' \rVert \le \lVert \mathbf{f}(\mathbf{x}) - \mathbf{f}(\mathbf{x}') \rVert/(1 - L)$. With $\mathbf{x} = \mathbf{f}^{-1}(\mathbf{y})$ and $\mathbf{x}' = \mathbf{f}^{-1}(\mathbf{y}')$ this is the claim.
2. For each $\mathbf{h}$, $D\mathbf{g}(\mathbf{x})\mathbf{h}$ is the limit of $\big(\mathbf{g}(\mathbf{x} + t\mathbf{h}) - \mathbf{g}(\mathbf{x})\big)/t$ as $t \to 0^+$, and these quotients have norm at most $L\lVert \mathbf{h} \rVert$. So $\lVert D\mathbf{g}(\mathbf{x}) \rVert \le L$. If $D\mathbf{f}(\mathbf{x})\mathbf{h} = \mathbf{h} + D\mathbf{g}(\mathbf{x})\mathbf{h} = \mathbf{0}$, then $\lVert \mathbf{h} \rVert \le L\lVert \mathbf{h} \rVert$, so $\mathbf{h} = \mathbf{0}$, and $D\mathbf{f}(\mathbf{x})$ is invertible. By @thm:inverse-function, each point $\mathbf{x}$ has an open set $V$ around it, which $\mathbf{f}$ sends onto an open set $W$ with an inverse of class $C^1$. Since $\mathbf{f}$ is one to one on $\mathbb{R}^n$, this local inverse is the restriction of $\mathbf{f}^{-1}$ to $W$. So $\mathbf{f}^{-1}$ has continuous partial derivatives near each point, and $\mathbf{f}$ is a diffeomorphism of $\mathbb{R}^n$ onto $\mathbb{R}^n$.
:::

::: solution exr:inv-open-map
Let $O \subseteq U$ be open and $\mathbf{a} \in O$, with $\mathbf{c} = \mathbf{F}(\mathbf{a})$. We find a ball around $\mathbf{c}$ inside $\mathbf{F}(O)$. If $m = n$, the matrix $D\mathbf{F}(\mathbf{a})$ is invertible, and @thm:inverse-function applied to $\mathbf{F}$ on $O$ gives an open set $W \subseteq \mathbf{F}(O)$ that contains $\mathbf{c}$.

Let $m < n$. Renumber the coordinates so that the last $m$ columns of $D\mathbf{F}(\mathbf{a})$ form an invertible matrix, and write $\mathbf{a} = (\mathbf{b}, \mathbf{a}_2)$. As in the proof of @thm:implicit-function, the map $\mathbf{G}(\mathbf{u}, \mathbf{w}) = (\mathbf{u}, \mathbf{F}(\mathbf{u}, \mathbf{w}))$ on $O$ has an invertible Jacobian matrix at $\mathbf{a}$. So it sends an open set $W_0 \subseteq O$ with $\mathbf{a} \in W_0$ onto an open set $W'$ that contains $(\mathbf{b}, \mathbf{c})$. Choose $\varepsilon > 0$ with $B((\mathbf{b}, \mathbf{c}), \varepsilon) \subseteq W'$. For $\mathbf{z}$ in $\mathbb{R}^m$ with $\lVert \mathbf{z} - \mathbf{c} \rVert < \varepsilon$, the point $(\mathbf{b}, \mathbf{z})$ lies in this ball, so $(\mathbf{b}, \mathbf{z}) = \mathbf{G}(\mathbf{x})$ for some $\mathbf{x}$ in $W_0$, and then $\mathbf{z} = \mathbf{F}(\mathbf{x})$. So the ball $B(\mathbf{c}, \varepsilon)$ lies in $\mathbf{F}(O)$. Since $\mathbf{a}$ was any point of $O$, the set $\mathbf{F}(O)$ is open.
:::

::: solution exr:inv-kantorovich
1. Let $\mathbf{d} = \mathbf{y} - \mathbf{x}$ and $\mathbf{R} = \mathbf{F}(\mathbf{y}) - \mathbf{F}(\mathbf{x}) - D\mathbf{F}(\mathbf{x})\mathbf{d}$. If $\mathbf{R} = \mathbf{0}$ there is nothing to prove. Otherwise let $\mathbf{w} = \mathbf{R}/\lVert \mathbf{R} \rVert$. The segment from $\mathbf{x}$ to $\mathbf{y}$ lies in the convex set $\bar B$. By the chain rule, $\psi'(t) = \mathbf{w} \cdot \big(D\mathbf{F}(\mathbf{x} + t\mathbf{d}) - D\mathbf{F}(\mathbf{x})\big)\mathbf{d}$, which is continuous, and by the Cauchy-Schwarz inequality $|\psi'(t)| \le \gamma t \lVert \mathbf{d} \rVert^2$. So
$$ \lVert \mathbf{R} \rVert = \psi(1) - \psi(0) = \int_0^1 \psi'(t) \, dt \le \int_0^1 \gamma t \lVert \mathbf{d} \rVert^2 \, dt = \frac{\gamma}{2} \lVert \mathbf{d} \rVert^2 . $$
2. $\lVert D\mathbf{F}(\mathbf{x}_0)^{-1} \rVert \, \lVert D\mathbf{F}(\mathbf{x}) - D\mathbf{F}(\mathbf{x}_0) \rVert \le \beta\gamma t = Kt < 1$. @exr:inv-perturbation with $A = D\mathbf{F}(\mathbf{x}_0)$ and $\theta = Kt$ gives the claim.
3. The roots of $p$ are $(1 \pm \sqrt{1 - 2h})/K$, so $0 < t^* \le 1/K$, and $p'(t) = Kt - 1 < 0$ for $t < 1/K$. Let $t_k < t^*$. Then $p(t_k) > p(t^*) = 0$, since $p$ is decreasing on $[t_k, t^*]$, and $p'(t_k) < 0$, so $t_{k+1} = t_k - p(t_k)/p'(t_k) > t_k$. The tangent line $\ell(t) = p(t_k) + p'(t_k)(t - t_k)$ satisfies $p(t) - \ell(t) = \tfrac{K}{2}(t - t_k)^2$, so $\ell(t^*) < p(t^*) = 0$. Since $\ell$ is decreasing with $\ell(t_{k+1}) = 0$, we get $t_{k+1} < t^*$. So $(t_k)$ is increasing and bounded by $t^*$, and it has a limit $s \le t^*$. From $p(t_k) = (t_{k+1} - t_k)(1 - Kt_k)$ and $t_{k+1} - t_k \to 0$ we get $p(s) = 0$, so $s = t^*$, the smaller root. Note also the identity $p(t_{k+1}) = p(t_{k+1}) - p(t_k) - p'(t_k)(t_{k+1} - t_k) = \tfrac{K}{2}(t_{k+1} - t_k)^2$.
4. We have $t_1 = \eta$ and $\lVert \mathbf{x}_1 - \mathbf{x}_0 \rVert = \lVert D\mathbf{F}(\mathbf{x}_0)^{-1}\mathbf{F}(\mathbf{x}_0) \rVert \le \eta$, so the claims hold for $k = 0$ and $\mathbf{x}_1$ lies in $\bar B$. Suppose that they hold up to $\mathbf{x}_k$ with $k \ge 1$. Since $\lVert \mathbf{x}_k - \mathbf{x}_0 \rVert \le t_k < t^* \le 1/K$, part 2 makes $D\mathbf{F}(\mathbf{x}_k)$ invertible with $\lVert D\mathbf{F}(\mathbf{x}_k)^{-1} \rVert \le \beta/(1 - Kt_k)$, so $\mathbf{x}_{k+1}$ is defined. The Newton step from $\mathbf{x}_{k-1}$ gives $\mathbf{F}(\mathbf{x}_{k-1}) + D\mathbf{F}(\mathbf{x}_{k-1})(\mathbf{x}_k - \mathbf{x}_{k-1}) = \mathbf{0}$, so by part 1
$$ \lVert \mathbf{F}(\mathbf{x}_k) \rVert = \lVert \mathbf{F}(\mathbf{x}_k) - \mathbf{F}(\mathbf{x}_{k-1}) - D\mathbf{F}(\mathbf{x}_{k-1})(\mathbf{x}_k - \mathbf{x}_{k-1}) \rVert \le \frac{\gamma}{2}(t_k - t_{k-1})^2 . $$
Then, with the identity of part 3,
$$ \lVert \mathbf{x}_{k+1} - \mathbf{x}_k \rVert \le \frac{\beta}{1 - Kt_k} \cdot \frac{\gamma}{2} (t_k - t_{k-1})^2 = \frac{p(t_k)}{1 - Kt_k} = t_{k+1} - t_k , $$
and $\lVert \mathbf{x}_{k+1} - \mathbf{x}_0 \rVert \le \lVert \mathbf{x}_{k+1} - \mathbf{x}_k \rVert + \lVert \mathbf{x}_k - \mathbf{x}_0 \rVert \le t_{k+1}$.
5. For $j > k$, $\lVert \mathbf{x}_j - \mathbf{x}_k \rVert \le t_j - t_k \le t^* - t_k \to 0$, so $(\mathbf{x}_k)$ is a Cauchy sequence. It converges to a point $\mathbf{p}$ (@prop:top-cauchy-complete), which lies in the closed ball $\bar B$, with $\lVert \mathbf{p} - \mathbf{x}_k \rVert \le t^* - t_k$. By part 4, $\lVert \mathbf{F}(\mathbf{x}_k) \rVert \le \tfrac{\gamma}{2}(t_k - t_{k-1})^2 \to 0$, and $\mathbf{F}$ is continuous, so $\mathbf{F}(\mathbf{p}) = \mathbf{0}$.
:::
