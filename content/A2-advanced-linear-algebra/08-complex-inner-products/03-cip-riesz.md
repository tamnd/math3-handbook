---
title: The Riesz representation
---

Fix a vector $u$ of a complex inner product space $V$. The map $v \mapsto \langle u, v \rangle$ is linear, because the inner product is linear in the second slot. So it is a linear functional on $V$, an element of the dual space $V^*$ of Chapter 3 (@def:dual-space). This section proves that every linear functional on a finite-dimensional space has this form, for exactly one $u$. So a functional becomes a vector, and the next section uses this to define the adjoint.

## The theorem

::: theorem thm:cip-riesz (Riesz representation)
Let $V$ be a finite-dimensional complex inner product space and let $\varphi$ be a linear functional on $V$. There is exactly one vector $u$ in $V$ such that
$$ \varphi(v) = \langle u, v \rangle \quad \text{for every } v \text{ in } V . $$
If $e_1, \dots, e_n$ is an orthonormal basis of $V$, then $u = \overline{\varphi(e_1)}\,e_1 + \dots + \overline{\varphi(e_n)}\,e_n$.
:::

::: proof
Existence. Put $u = \sum_k \overline{\varphi(e_k)}\,e_k$. Write $v = \sum_k \langle e_k, v \rangle e_k$ by @eq:cip-coordinates. Since $\varphi$ is linear, $\varphi(v) = \sum_k \langle e_k, v \rangle\,\varphi(e_k)$. The first slot is conjugate linear by @eq:cip-first-slot, so
$$ \langle u, v \rangle = \sum_{k=1}^{n} \overline{\overline{\varphi(e_k)}}\,\langle e_k, v \rangle = \sum_{k=1}^{n} \varphi(e_k)\,\langle e_k, v \rangle = \varphi(v) . $$
Uniqueness. Let $\langle u, v \rangle = \langle u', v \rangle$ for every $v$. Then $\langle u - u', v \rangle = 0$ for every $v$. With $v = u - u'$ this gives $\lVert u - u' \rVert^2 = 0$, so $u = u'$.
:::

::: lean thm:cip-riesz
:::

We call $u$ the **Riesz vector** of $\varphi$. The conjugates in the formula for $u$ come from the first slot. For example, the functional $\varphi(z) = z_1 + iz_2$ on $\mathbb{C}^2$ has the Riesz vector $u = (1, -i)$, since $\langle u, z \rangle = \overline{1}\,z_1 + \overline{(-i)}\,z_2 = z_1 + iz_2$.

The uniqueness part is a tool that we use often: two vectors are equal when they have the same inner product with every vector.

## The picture

@fig:cip-riesz shows a real example. On $\mathbb{R}^2$ the functional $\varphi(x, y) = 2x + y$ has the Riesz vector $u = (2, 1)$. The sets where $\varphi$ is constant are lines, and the Riesz vector is perpendicular to all of them. By Cauchy-Schwarz, its length is the largest value of $|\varphi|$ on unit vectors.

::: figure fig:cip-riesz {fig=a2-cip-riesz width=0.8}
The functional $\varphi(x, y) = 2x + y$ on $\mathbb{R}^2$. The thin lines are the sets where $\varphi$ takes the value written at the top of each line. The Riesz vector $u = (2, 1)$ (coloured) is perpendicular to the lines. The vector $v = (1, 1.5)$ has $\varphi(v) = 3.5$, and $\varphi(v)$ is $\lVert u \rVert$ times the length of the projection of $v$ on the line of $u$.
:::

The picture gives a formula for $u$ that needs no basis. Let $\varphi \neq 0$. Its kernel has dimension $n - 1$ by rank-nullity, so the orthogonal complement of the kernel is a line. Let $w \neq 0$ be a vector on that line. Then
$$ u = \frac{\overline{\varphi(w)}}{\lVert w \rVert^2}\,w . $$ {#eq:cip-riesz-kernel}
Both sides of $\varphi(v) = \langle u, v \rangle$ are 0 on $\ker\varphi$, and they agree at $v = w$. Every vector is a sum of a vector of $\ker\varphi$ and a multiple of $w$, so they agree everywhere.

::: check chk:cip-riesz-c3
Find the Riesz vector of the functional $\varphi(z) = 2z_1 - iz_3$ on $\mathbb{C}^3$.
:::

## The map from functionals to vectors

Write $u_\varphi$ for the Riesz vector of $\varphi$. Then $u_{\varphi + \psi} = u_\varphi + u_\psi$, but $u_{c\varphi} = \overline{c}\,u_\varphi$. The map $\varphi \mapsto u_\varphi$ is a conjugate linear bijection from $V^*$ to $V$. Over $\mathbb{R}$ it is an isomorphism, which is why A1 could treat a row vector as a column turned on its side.

## Examples

::: example ex:cip-riesz-poly (Evaluation at 0)
Let $V$ be the space of the polynomials $p(x) = a + bx$ with complex coefficients, with $\langle p, q \rangle = \int_0^1 \overline{p(x)}\,q(x)\,dx$. The functional $\varphi(p) = p(0)$ is linear. Its Riesz vector $u$ must satisfy $\langle u, 1 \rangle = \varphi(1) = 1$ and $\langle u, x \rangle = \varphi(x) = 0$. Try a real $u = a + bx$. The two conditions are $a + \tfrac{b}{2} = 1$ and $\tfrac{a}{2} + \tfrac{b}{3} = 0$, with the solution $a = 4$, $b = -6$. So
$$ p(0) = \int_0^1 (4 - 6x)\,p(x)\,dx $$
for every $p$ in $V$. For $p = 1 + x$ the integral is $4 - 1 - 2 = 1 = p(0)$.
:::

In N2 the same idea gives the gradient. The derivative of a function $f : \mathbb{R}^n \to \mathbb{R}$ at a point is a linear functional $h \mapsto Df(p)h$, and the gradient $\nabla f(p)$ is its Riesz vector for the dot product. So the gradient is perpendicular to the level sets of $f$, as in @fig:cip-riesz.

In infinite dimensions the theorem holds for the continuous functionals on a complete space, a Hilbert space.
