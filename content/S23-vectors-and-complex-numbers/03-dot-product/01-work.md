---
title: Work and the dot product
---

In physics, a constant force $\mathbf{F}$ that moves an object along the vector $\mathbf{d}$ does work. When the force points the way of the move, the work is the size of the force times the distance, $\lVert \mathbf{F} \rVert \, \lVert \mathbf{d} \rVert$. A pull of 50 N over 20 m does 1000 J (joules) of work. When the force points at an angle to the move, only its part along the move counts (@fig:dot-work).

::: figure fig:dot-work {fig=s23-dot-work width=0.95}
The work of a force in three steps. (a) The force $\mathbf{F}$ points the way of the move $\mathbf{d}$. (b) The force makes an angle with the move. (c) Split $\mathbf{F}$ into a part along $\mathbf{d}$ and a part at a right angle to it; only the first part does work.
:::

Put the $x$-axis along the move, so that $\mathbf{d} = (d_1, 0)$ with $d_1 > 0$, and let $\mathbf{F} = (F_1, F_2)$. The part of the force along the move is $F_1\mathbf{e}_1$, and the part $F_2\mathbf{e}_2$ is at a right angle to the move. So the work is $F_1 d_1$. Since $d_2 = 0$, we may also write it as $F_1 d_1 + F_2 d_2$. This sum of products of components is the new product.

::: definition def:dot-coordinates (Dot product in components)
Let $\mathbf{u} = (u_1, u_2)$ and $\mathbf{v} = (v_1, v_2)$. The dot product of $\mathbf{u}$ and $\mathbf{v}$ is the number
$$ \mathbf{u} \cdot \mathbf{v} = u_1 v_1 + u_2 v_2. $$ {#eq:dot-coordinates}
:::

::: lean def:dot-coordinates
:::

The [[dot-product>|dot product]] multiplies the first components, multiplies the second components, and adds the two results. Its result is a number, not a vector. For this reason it is also called the [scalar product]{.idx}. We read $\mathbf{u} \cdot \mathbf{v}$ as "u dot v". In Section 3 we prove that the dot product gives the work for a move in any direction, not only along the $x$-axis.

::: example ex:dot-compute
$$ \begin{bmatrix} 3 \\ -1 \end{bmatrix} \cdot \begin{bmatrix} 2 \\ 5 \end{bmatrix} = 3 \cdot 2 + (-1) \cdot 5 = 1, \qquad \begin{bmatrix} 1 \\ 2 \end{bmatrix} \cdot \begin{bmatrix} -2 \\ 1 \end{bmatrix} = -2 + 2 = 0. $$
Also $\mathbf{e}_1 \cdot \mathbf{e}_1 = 1$, $\mathbf{e}_2 \cdot \mathbf{e}_2 = 1$ and $\mathbf{e}_1 \cdot \mathbf{e}_2 = 0$.
:::

::: example ex:dot-sled
The child of the opening pulls with 50 N along a rope at $30^\circ$ to the ground, and the sled moves 20 m. With the $x$-axis along the ground,
$$ \mathbf{F} = 50\begin{bmatrix} \cos 30^\circ \\ \sin 30^\circ \end{bmatrix} \approx \begin{bmatrix} 43.3 \\ 25 \end{bmatrix}, \qquad \mathbf{d} = \begin{bmatrix} 20 \\ 0 \end{bmatrix}. $$
The work is $\mathbf{F} \cdot \mathbf{d} \approx 43.3 \cdot 20 + 25 \cdot 0 = 866$ J. The upward part of 25 N does no work. A pull along the ground with the same 50 N would do 1000 J.
:::

## The dot product of a vector with itself

The first link between the dot product and length is direct.

::: proposition prop:dot-self (A vector dotted with itself)
For each vector $\mathbf{v}$,
$$ \mathbf{v} \cdot \mathbf{v} = \lVert \mathbf{v} \rVert^2. $$ {#eq:dot-self}
:::

::: proof
For $\mathbf{v} = (v_1, v_2)$, $\mathbf{v} \cdot \mathbf{v} = v_1^2 + v_2^2$, and this is $\lVert \mathbf{v} \rVert^2$ by @eq:coord-length.
:::

::: lean prop:dot-self
:::

So $\lVert \mathbf{v} \rVert = \sqrt{\mathbf{v} \cdot \mathbf{v}}$. In A1 Linear Algebra this is the definition of length, for vectors with any number of components.

::: pitfall pit:dot-is-a-number (The dot product is a number)
$(1, 2) \cdot (3, 4)$ is $3 + 8 = 11$, a number. It is not the vector $(3, 8)$. Because the result is a number, some expressions make no sense. In $\mathbf{u} \cdot \mathbf{v} \cdot \mathbf{w}$ the first dot gives a number, and a number cannot be dotted with the vector $\mathbf{w}$. The expression $(\mathbf{u} \cdot \mathbf{v})\,\mathbf{w}$ makes sense: it is the vector $\mathbf{w}$ times the number $\mathbf{u} \cdot \mathbf{v}$. Before you compute, ask of each part: is this a number or a vector?
:::

The same question catches a second error. The length of a vector has double bars, $\lVert \mathbf{v} \rVert$. A dot product is a number, so its size has the single bars of absolute value: $|\mathbf{u} \cdot \mathbf{v}|$.

::: check chk:dot-work
1. Compute $(4, -3) \cdot (2, 6)$ and $(-1, -5) \cdot (-2, 3)$.
2. Is $(\mathbf{u} \cdot \mathbf{v})(\mathbf{v} \cdot \mathbf{w})$ a number, a vector, or meaningless? And $\mathbf{u} + \mathbf{v} \cdot \mathbf{w}$?
3. A force $(6, 8)$ N moves an object by $(3, 0)$ m. Find the work.
:::
