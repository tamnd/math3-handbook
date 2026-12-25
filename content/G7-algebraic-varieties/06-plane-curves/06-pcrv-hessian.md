---
title: Flexes and the Hessian curve
---

## Tangents that fit too well

At a smooth point the tangent line meets the curve with order at least $2$ (@prop:pcrv-lines). On the cubic $y = x^3 - 3x$ the tangent at $(a, b)$ has the slope $3a^2 - 3$, and along it we get
$$ (a + t)^3 - 3(a + t) - b - (3a^2 - 3)t = 3at^2 + t^3 . $$
For $a \ne 0$ the order is $2$, if $\operatorname{char} k \ne 3$. For $a = 0$ it is $3$.

A *flex* of a curve $F$ is a smooth point $p$ of $F$ whose tangent line $L$ meets $F$ at $p$ with order at least $3$, or is a component of $F$. If $F$ has no repeated factors, this means $\operatorname{ord}_p(L) \ge 3$.

The second derivatives of $F$ form a symmetric matrix. With $x_1, x_2, x_3$ for $x, y, z$ we write
$$ H(F) = \left( \frac{\partial^2 F}{\partial x_i\,\partial x_j} \right)_{1 \le i, j \le 3} , \qquad h_F = \det H(F) . $$

::: definition def:pcrv-hessian (Hessian curve)
Let $F$ be a curve of degree $d \ge 2$. The polynomial $h_F$ is $0$ or a form of degree $3(d - 2)$. If it is not constant, it defines the **Hessian curve** of $F$.
:::

::: lean def:pcrv-hessian
:::

Under a change of coordinates $A$ the chain rule gives $H(F \circ A) = A^{\mathsf{T}}\,(H(F) \circ A)\,A$. So
$$ h_{F \circ A} = (\det A)^2 \; h_F \circ A , $$ {#eq:pcrv-hessian-change}
and the Hessian curve moves together with $F$.

::: theorem thm:pcrv-hessian (Flexes and the Hessian) {lean="none: Mathlib has the Euler identity, but not the flexes of a plane curve as points where the tangent meets with order at least 3, so their relation to the Hessian has no statement there"}
Let $F$ be a curve of degree $d \ge 2$, and let $2(d - 1) \ne 0$ in $k$. This holds if $\operatorname{char} k = 0$ or $\operatorname{char} k > d$.

1. A smooth point $p$ of $F$ is a flex if and only if $h_F(p) = 0$.
2. At every singular point of $F$ the Hessian $h_F$ is $0$.
:::

::: proof
Let $p = [a]$, let $H$ be the matrix $H(F)$ at $a$, and let $\nabla F$ be the row of the first derivatives at $a$. These derivatives are forms of degree $d - 1$, so Euler's identity for them says
$$ a^{\mathsf{T}} H = (d - 1)\,\nabla F . $$ {#eq:pcrv-euler-second}
If $p$ is singular, then $\nabla F = 0$. So $a^{\mathsf{T}}H = 0$ with $a \ne 0$, and $\det H = 0$. This is part 2.

Let $p$ be smooth. The tangent line consists of the points $[v]$ with $\nabla F \cdot v = 0$. It contains $a$, since $\nabla F \cdot a = dF(a) = 0$. Choose $v_0$ so that $a, v_0$ is a basis of this plane in $k^3$, and a vector $w$ outside it. Then $\beta = (d - 1)\,\nabla F \cdot w \ne 0$. By @eq:pcrv-euler-second we have $a^{\mathsf{T}}Ha = 0$, $a^{\mathsf{T}}Hv_0 = 0$ and $a^{\mathsf{T}}Hw = \beta$. Let $B$ be the matrix with the columns $a, v_0, w$. With $\gamma = v_0^{\mathsf{T}}Hv_0$ we get
$$ B^{\mathsf{T}}HB = \begin{pmatrix} 0 & 0 & \beta \\ 0 & \gamma & * \\ \beta & * & * \end{pmatrix} , \qquad (\det B)^2 \det H = -\beta^2\gamma . $$
So $h_F(p) = 0$ exactly when $\gamma = 0$.

On the tangent line, the Taylor formula up to degree $2$ is
$$ F(a + tv_0) = F(a) + t\,\nabla F \cdot v_0 + \tfrac{1}{2}t^2\,v_0^{\mathsf{T}}Hv_0 + \cdots = \tfrac{1}{2}\gamma t^2 + (\text{terms of degree at least } 3) . $$
Hence $\gamma = 0$ means that $F$ vanishes on the tangent line at $p$ with order at least $3$, or identically.
:::

::: corollary cor:pcrv-flex (Existence of flexes) {lean="none: Mathlib has no flexes of plane curves and no Bezout's theorem, which the existence of a flex needs"}
Let $F$ be a smooth curve of degree $d \ge 3$, and let $2(d - 1) \ne 0$ in $k$. Then $F$ has a flex.
:::

::: proof
If $h_F = 0$, every point is a flex. Otherwise $h_F$ is a form of degree $3(d - 2) \ge 3$. Two forms of positive degree in three variables have a common zero in $\mathbb{P}^2$ (@cor:vdim-many-equations). A common zero of $F$ and $h_F$ is a smooth point of $F$, so it is a flex.
:::

::: example ex:pcrv-fermat (Nine flexes)
Let $\operatorname{char} k \ne 2, 3$ and $F = x^3 + y^3 + z^3$. The derivatives $3x^2, 3y^2, 3z^2$ have no common zero, so $F$ is smooth. The matrix $H(F)$ is diagonal and $h_F = 216\,xyz$. So the flexes are the points of the curve with $xyz = 0$. For $x = 0$ they are the points $[0 : 1 : -\varepsilon]$ with $\varepsilon^3 = 1$. The same holds for $y = 0$ and $z = 0$, and no point has two zero coordinates. This gives nine flexes. The Hessian curve is a triangle, and each side contains three of them.

Three flexes are real: $[0 : 1 : -1]$, $[1 : 0 : -1]$ and $[1 : -1 : 0]$. They lie on the line $x + y + z = 0$.
:::

In @fig:pcrv-hessian the Hessian curve is not a triangle.

::: figure fig:pcrv-hessian {fig=g7-pcrv-hessian width=0.68}
A smooth cubic of the family $x^3 + y^3 + z^3 + 3\lambda xyz$ and its Hessian curve, which is dashed, in a real affine part. They meet in the three real flexes, and these lie on a line. The other six flexes are not real.
:::

Let $\operatorname{char} k \ne 2, 3$, and let $F = x^3 + y^3 + z^3 + 3\lambda xyz$ be the cubic of @fig:pcrv-hessian. Its Hessian belongs to the same family:
$$ h_F = -54\lambda^2(x^3 + y^3 + z^3) + 54(4 + \lambda^3)\,xyz . $$ {#eq:pcrv-hesse-family}
On $F$ we have $x^3 + y^3 + z^3 = -3\lambda xyz$, so there $h_F = 216(1 + \lambda^3)\,xyz$. For $\lambda^3 \ne -1$ the common points are the nine points of @ex:pcrv-fermat again.

::: pitfall pit:pcrv-small-characteristic (The Hessian in small characteristic)
Let $\operatorname{char} k = 3$ and $F = yz^3 - x^2z^2 - x^4$, the curve of $y = x^2 + x^4$. Here $d = 4$, so $d - 1 = 0$ in $k$. The derivative $\partial F/\partial y = z^3$ has the derivatives $0$, $0$ and $3z^2 = 0$. So $H(F)$ has a row of zeros, and $h_F = 0$. But no point $(a, b)$ is a flex: along the tangent the terms of degree $2$ are $(1 + 6a^2)t^2 = t^2$. In characteristic $2$ the symmetric matrix $H(F)$ has the diagonal $0$ for every $F$, so $h_F = 0$ for every curve.
:::

::: check chk:pcrv-hessian
1. Show with the Hessian that a smooth conic has no flex if $\operatorname{char} k \ne 2$.
2. Find the flexes of $yz^2 = x^3$ for $\operatorname{char} k \ne 2, 3$. Is the curve smooth?
3. A curve $F$ contains the line $L$ as a component. Why does $L$ divide $h_F$, if $2(d - 1) \ne 0$ in $k$?
:::
