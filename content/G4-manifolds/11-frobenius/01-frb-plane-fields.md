---
title: Plane fields in space
---

At each point $(x, y, z)$ of $\mathbb{R}^3$ take the plane of vectors $v$ with $dz(v) = 0$, the horizontal plane. These planes fit together: the surface $z = c$ through the point has them as its tangent planes. Now take the plane of the vectors $v$ with $(dz - y \, dx)(v) = 0$. It contains $\partial/\partial y$ and $\partial/\partial x + y \, \partial/\partial z$. Along the $x$-axis it is horizontal, and along a line parallel to the $y$-axis it turns, with the slope $y$ in the direction of $x$. @fig:frb-contact shows both lines. This section asks which fields of planes fit together into surfaces.

::: figure fig:frb-contact {fig=g4-frb-contact width=1.0}
The planes $\ker(dz - y \, dx)$. (a) Along the $x$-axis, where $y = 0$, all the planes are horizontal. (b) Along the line $x = 0$, $z = 0$, parallel to the $y$-axis, the plane at $(0, y, 0)$ contains $\partial/\partial y$ and has the slope $y$ in the direction of $x$. It turns about the line as $y$ grows, and it is never vertical.
:::

## Distributions

::: definition def:frb-distribution (Distribution)
Let $M$ be a smooth manifold of dimension $n$, and let $1 \le k \le n$. A **distribution on a manifold** $M$, of rank $k$, is a choice of a linear subspace $\mathcal{D}_p \subseteq T_pM$ of dimension $k$ at each $p \in M$, which is smooth in this sense. Each point of $M$ has a neighbourhood $U$ with smooth vector fields $X_1, \dots, X_k$ on $U$ that are a basis of $\mathcal{D}_q$ at each $q \in U$. Such fields are a local frame of $\mathcal{D}$. A vector field $X$ on an open set $U$ lies in $\mathcal{D}$ when $X_q \in \mathcal{D}_q$ for each $q \in U$.
:::

::: lean def:frb-distribution
:::

The union of the spaces $\mathcal{D}_p$ is a subbundle of $TM$ of rank $k$, as in @sec:vbd-constructions, and each subbundle of $TM$ arises in this way. A distribution of rank $1$ is a field of lines, and one of rank $2$ is a field of planes. The word has nothing to do with the distributions of analysis.

The examples of this chapter come from vector fields and from $1$-forms. A vector field $X$ with no zero spans a distribution of rank $1$. Let $\theta$ be a $1$-form on $M$ with no zero. Then $\ker\theta$ is a distribution of rank $n - 1$. To see this, write $\theta = a_1 dx^1 + \dots + a_n dx^n$ in a chart at $p$. Some $a_i(p) \ne 0$, say $a_n$, and then $a_n \ne 0$ near $p$. The fields
$$ X_i = \frac{\partial}{\partial x^i} - \frac{a_i}{a_n} \frac{\partial}{\partial x^n} , \qquad 1 \le i \le n - 1 , $$ {#eq:frb-kernel-frame}
are independent, since their first $n - 1$ components are those of $\partial/\partial x^i$, and $\theta(X_i) = 0$. So they are a local frame of $\ker\theta$. The same argument shows that the common kernel of $m$ independent $1$-forms is a distribution of rank $n - m$. Near each point some $m \times m$ minor of their coefficient matrix is invertible, and Cramer's rule gives a frame as above.

::: example ex:frb-four-fields (Four plane fields)
1. On $\mathbb{R}^3$, $\ker dz$ has the global frame $\partial/\partial x$, $\partial/\partial y$.
2. On $\mathbb{R}^3$, $\ker(dz - y \, dx)$ has the global frame given by @eq:frb-kernel-frame,
$$ X = \frac{\partial}{\partial x} + y \frac{\partial}{\partial z} , \qquad Y = \frac{\partial}{\partial y} . $$ {#eq:frb-contact-frame}
3. On $\mathbb{R}^3 \setminus \{0\}$, the plane $\mathcal{D}_p = p^\perp$ is the kernel of $x \, dx + y \, dy + z \, dz$, and it is the tangent plane of the sphere about $0$ through $p$. Near each point two of the rotation fields $L_x$, $L_y$, $L_z$ of @prop:vff-rotation-brackets are independent, and they are a local frame.
4. On $S^3$, let $\mathcal{H}_q$ be the span of $X_2(q)$ and $X_3(q)$ of @eq:vbd-s3-frame. It is the plane of $T_qS^3$ orthogonal to the Hopf field $X_1$, that is, to the circle of the Hopf map through $q$.
:::

## Lines and planes

A field of lines always fits together into curves. Let $\mathcal{D}$ have rank $1$, and near $p$ let $X$ be a local frame. By the flow box theorem (@thm:vff-flow-box) there is a chart at $p$ in which $X = \partial/\partial x^1$. The lines $x^2, \dots, x^n$ constant are then curves whose tangent lines are $\mathcal{D}$.

A field of planes may not fit together into surfaces. Suppose that a surface $S$ through $0$ has the planes $\ker(dz - y \, dx)$ as its tangent planes. These planes do not contain $\partial/\partial z$, so the projection $(x, y, z) \mapsto (x, y)$ is one to one on each tangent plane of $S$. By the inverse function theorem, $S$ is the graph of a smooth function $z = u(x, y)$ near $0$. Its tangent planes are the kernels of $dz - u_x dx - u_y dy$, so $u_x = y$ and $u_y = 0$. Then $u_{xy} = 1$ and $u_{yx} = 0$, against the symmetry of second derivatives. So no surface is tangent to these planes, even near one point.

Curves tangent to the planes show the same failure. Go from $0$ along the $x$-axis to $(a, 0, 0)$, and then along $\partial/\partial y$ to $(a, b, 0)$. Both curves are tangent to the planes, since $dz = y \, dx = 0$ on the first and $dz = 0$ on the second. Now go first to $(0, b, 0)$ and then along $X$. On this curve $y = b$ and $dz = b \, dx$, so it ends at $(a, b, ab)$. A surface through $0$ tangent to the planes would contain both curves. The two ends lie over the same point $(a, b)$ and differ in height by $ab$, the area of the rectangle.

::: check chk:frb-plane-fields
1. Give a global frame of $\ker(dz - x \, dy)$ on $\mathbb{R}^3$.
2. Show that $\partial/\partial z$ does not lie in $\ker(dz - y \, dx)$ at any point. Which vertical vectors lie in it?
3. Show that $X_2(q)$ and $X_3(q)$ of @eq:vbd-s3-frame are orthogonal to $X_1(q)$ and to $q$.
:::
