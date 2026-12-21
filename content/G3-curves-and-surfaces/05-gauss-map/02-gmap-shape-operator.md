---
title: The shape operator
---

The differential of the Gauss map is a linear map of each tangent plane into itself. With a change of sign it becomes the main object of this chapter. Its sign is chosen so that a surface that bends toward its normal gets positive numbers.

## The shape operator is self-adjoint

::: definition def:gmap-shape-operator (Shape operator)
Let $S$ be an oriented regular surface with the Gauss map $\mathbf{N}$, and let $\mathbf{p} \in S$. The **shape operator** of $S$ at $\mathbf{p}$ is the linear map
$$ W_{\mathbf{p}} = -d\mathbf{N}_{\mathbf{p}} \colon T_{\mathbf{p}}S \to T_{\mathbf{p}}S . $$
It is also called the [Weingarten map]{.idx}. In a chart, $W(\mathbf{x}_u) = -\mathbf{N}_u$ and $W(\mathbf{x}_v) = -\mathbf{N}_v$.
:::

::: lean def:gmap-shape-operator
:::

When we change the orientation, $\mathbf{N}$ and $W_{\mathbf{p}}$ change sign. The tangent plane carries the inner product of $\mathbb{R}^3$, the first fundamental form of Chapter 4. For this inner product the shape operator is [[self-adjoint-operator|self-adjoint]] (@def:cip-self-adjoint).

::: theorem thm:gmap-self-adjoint (The shape operator is self-adjoint)
For all $\mathbf{w}_1, \mathbf{w}_2 \in T_{\mathbf{p}}S$,
$$ \langle W_{\mathbf{p}}(\mathbf{w}_1), \mathbf{w}_2 \rangle = \langle \mathbf{w}_1, W_{\mathbf{p}}(\mathbf{w}_2) \rangle . $$
:::

::: proof
Take a chart $\mathbf{x}$ with $\mathbf{x}(u_0, v_0) = \mathbf{p}$. Both sides are bilinear in $(\mathbf{w}_1, \mathbf{w}_2)$, and $\mathbf{x}_u$, $\mathbf{x}_v$ is a basis of $T_{\mathbf{p}}S$. So it is enough to show $\langle W(\mathbf{x}_u), \mathbf{x}_v \rangle = \langle \mathbf{x}_u, W(\mathbf{x}_v) \rangle$, that is $\langle \mathbf{N}_u, \mathbf{x}_v \rangle = \langle \mathbf{x}_u, \mathbf{N}_v \rangle$. The normal is orthogonal to the tangent plane, so $\langle \mathbf{N}, \mathbf{x}_u \rangle = 0$ and $\langle \mathbf{N}, \mathbf{x}_v \rangle = 0$ on the whole domain. The derivative of the first identity in $v$ and of the second in $u$ give
$$ \langle \mathbf{N}_v, \mathbf{x}_u \rangle + \langle \mathbf{N}, \mathbf{x}_{uv} \rangle = 0 , \qquad \langle \mathbf{N}_u, \mathbf{x}_v \rangle + \langle \mathbf{N}, \mathbf{x}_{vu} \rangle = 0 . $$
The chart is smooth, so $\mathbf{x}_{uv} = \mathbf{x}_{vu}$ by @thm:schwarz. Subtract the two identities.
:::

::: lean thm:gmap-self-adjoint
:::

## The second fundamental form

A self-adjoint map $W$ of an inner product space gives the [[quadratic-form|quadratic form]] $\mathbf{w} \mapsto \langle W\mathbf{w}, \mathbf{w} \rangle$ (@def:quadratic-form), and the form determines the map.

::: definition def:gmap-second-form (Second fundamental form)
The **second fundamental form** of $S$ at $\mathbf{p}$ is the quadratic form on $T_{\mathbf{p}}S$
$$ II_{\mathbf{p}}(\mathbf{w}) = \langle W_{\mathbf{p}}(\mathbf{w}), \mathbf{w} \rangle = -\langle d\mathbf{N}_{\mathbf{p}}(\mathbf{w}), \mathbf{w} \rangle . $$
:::

::: lean def:gmap-second-form
:::

Like $W_{\mathbf{p}}$, the form $II_{\mathbf{p}}$ changes sign with the orientation. The first fundamental form $I_{\mathbf{p}}$ measures tangent vectors, and $II_{\mathbf{p}}$ measures how the normal turns along them. In a chart the second form has three coefficients, as the first one does.

::: lemma lem:gmap-second-form-coefficients (The coefficients of the second form)
In a chart $\mathbf{x}$ with the chart normal $\mathbf{N}$, let
$$ e = \langle \mathbf{N}, \mathbf{x}_{uu} \rangle , \qquad f = \langle \mathbf{N}, \mathbf{x}_{uv} \rangle , \qquad g = \langle \mathbf{N}, \mathbf{x}_{vv} \rangle . $$ {#eq:gmap-efg}
Then $e = -\langle \mathbf{N}_u, \mathbf{x}_u \rangle$, $f = -\langle \mathbf{N}_u, \mathbf{x}_v \rangle = -\langle \mathbf{N}_v, \mathbf{x}_u \rangle$, $g = -\langle \mathbf{N}_v, \mathbf{x}_v \rangle$, and
$$ II_{\mathbf{p}}(a\,\mathbf{x}_u + b\,\mathbf{x}_v) = e\,a^2 + 2f\,ab + g\,b^2 = \begin{pmatrix} a & b \end{pmatrix} B \begin{pmatrix} a \\ b \end{pmatrix} , \qquad B = \begin{pmatrix} e & f \\ f & g \end{pmatrix} . $$ {#eq:gmap-matrix}
:::

::: proof
The derivative of $\langle \mathbf{N}, \mathbf{x}_u \rangle = 0$ in $u$ is $\langle \mathbf{N}_u, \mathbf{x}_u \rangle + \langle \mathbf{N}, \mathbf{x}_{uu} \rangle = 0$, which gives $e$. The formulas for $f$ are the identities in the proof of @thm:gmap-self-adjoint, and the derivative of $\langle \mathbf{N}, \mathbf{x}_v \rangle = 0$ in $v$ gives $g$. Finally,
$$ II(a\,\mathbf{x}_u + b\,\mathbf{x}_v) = -\langle a\,\mathbf{N}_u + b\,\mathbf{N}_v, \ a\,\mathbf{x}_u + b\,\mathbf{x}_v \rangle = e\,a^2 + 2f\,ab + g\,b^2 . $$
:::

::: lean lem:gmap-second-form-coefficients
:::

Gauss wrote the second form with the letters $D$, $D'$, $D''$, and many books write $L$, $M$, $N$. We follow do Carmo with $e$, $f$, $g$ [@docarmo2016]. The matrix $M$ of @eq:ffm-matrix and the matrix $B$ are both symmetric, but only $M$ is positive definite.

## The second form as a height

The second fundamental form has a direct meaning: it measures how far the surface rises above its tangent plane.

::: proposition prop:gmap-height (The second form is the Hessian of the height)
Choose coordinates with $\mathbf{p} = \mathbf{0}$, $T_{\mathbf{p}}S$ the $xy$-plane and $\mathbf{N}(\mathbf{p}) = (0, 0, 1)$. Near $\mathbf{p}$ the surface is a graph $z = h(x, y)$ with $h(0, 0) = 0$ and $\nabla h(0, 0) = \mathbf{0}$, and for $\mathbf{w} = (a, b, 0) \in T_{\mathbf{p}}S$,
$$ II_{\mathbf{p}}(\mathbf{w}) = \begin{pmatrix} a & b \end{pmatrix} \operatorname{Hess} h(0, 0) \begin{pmatrix} a \\ b \end{pmatrix} , \qquad h(a, b) = \tfrac{1}{2}\, II_{\mathbf{p}}(\mathbf{w}) + o(a^2 + b^2) . $$ {#eq:gmap-height}
:::

::: proof
By @prop:rsf-local-graph a neighbourhood of $\mathbf{p}$ is a graph over the tangent plane, so it is a graph $z = h(x, y)$ with $h(0, 0) = 0$. The plane $z = 0$ is tangent at $\mathbf{0}$, so $\nabla h(0, 0) = \mathbf{0}$. The chart $\mathbf{x}(x, y) = (x, y, h(x, y))$ has $\mathbf{x}_x \times \mathbf{x}_y = (-h_x, -h_y, 1)$, which is $(0, 0, 1)$ at the origin. So the chart normal agrees with the given orientation at $\mathbf{p}$. Since $\mathbf{x}_{xx} = (0, 0, h_{xx})$, $\mathbf{x}_{xy} = (0, 0, h_{xy})$ and $\mathbf{x}_{yy} = (0, 0, h_{yy})$, @eq:gmap-efg gives $e = h_{xx}$, $f = h_{xy}$, $g = h_{yy}$ at the origin. So $B$ is the [[hessian-matrix|Hessian matrix]] of $h$ at $(0, 0)$ (@def:hessian), and $\mathbf{x}_x$, $\mathbf{x}_y$ are $(1, 0, 0)$, $(0, 1, 0)$ there. The second statement is Taylor's formula of order two (@thm:taylor-second-order-rn), since $h$ and its gradient vanish at the origin.
:::

So to second order the surface is the graph of $\frac{1}{2} II_{\mathbf{p}}$ over its tangent plane. When $II_{\mathbf{p}}(\mathbf{w}) > 0$ the surface rises toward $\mathbf{N}$ in the direction $\mathbf{w}$, and when $II_{\mathbf{p}}(\mathbf{w}) < 0$ it falls away from $\mathbf{N}$.

::: example ex:gmap-forms (The plane, the sphere, the cylinder and the saddle)
1. On a plane $\mathbf{N}$ is constant, so $W = 0$ and $II = 0$.
2. On the sphere of radius $r$ with the outward normal, $d\mathbf{N} = \frac{1}{r}\,\mathrm{id}$, so $W = -\frac{1}{r}\,\mathrm{id}$ and $II(\mathbf{w}) = -\lVert \mathbf{w} \rVert^2/r$. With the inward normal, $II(\mathbf{w}) = \lVert \mathbf{w} \rVert^2/r$. In the chart @eq:rsf-spherical the chart normal is $\mathbf{x}_\theta \times \mathbf{x}_\varphi = \cos\varphi\,\mathbf{x}$, the outward normal, and the unit sphere has $e = -\cos^2\varphi$, $f = 0$, $g = -1$.
3. The cylinder $\mathbf{x}(u, v) = (r\cos u, r\sin u, v)$ has $\mathbf{x}_u \times \mathbf{x}_v = (r\cos u, r\sin u, 0)$, so $\mathbf{N} = (\cos u, \sin u, 0)$ points outward. From $\mathbf{x}_{uu} = (-r\cos u, -r\sin u, 0)$ and $\mathbf{x}_{uv} = \mathbf{x}_{vv} = \mathbf{0}$ we get $e = -r$ and $f = g = 0$. The unit vector $\mathbf{x}_u/r$ has $II = -1/r$, and the ruling direction $\mathbf{x}_v$ has $II = 0$.
4. The saddle $z = xy$ at the origin is in the position of @prop:gmap-height with $h = xy$. Its Hessian matrix has the entries $0, 1, 1, 0$, so $II_{\mathbf{0}}(a, b, 0) = 2ab$. It is positive on the diagonal $a = b$ and negative on $a = -b$.
:::

::: check chk:gmap-shape-operator
1. Find $e$, $f$, $g$ at the origin for the graph $z = 3x^2 - xy + y^2$.
2. Show that the matrix $B$ of the sphere of radius $r$ in the chart $r\,\mathbf{x}(\theta, \varphi)$ is $-1/r$ times the matrix $M$ of its first fundamental form.
:::
