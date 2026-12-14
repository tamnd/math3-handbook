---
title: Components
---

Put a coordinate system on the plane: an origin $O$, an $x$-axis and a $y$-axis at a right angle, and the same unit of length on both axes. Two vectors now have a special role. Let $\mathbf{e}_1$ be the vector that moves each point one unit in the direction of the $x$-axis. Let $\mathbf{e}_2$ be the vector that moves each point one unit in the direction of the $y$-axis. Both have length 1, and they are not parallel.

By @thm:two-directions of Chapter 1, each vector $\mathbf{v}$ of the plane is a combination of $\mathbf{e}_1$ and $\mathbf{e}_2$ in exactly one way:
$$ \mathbf{v} = a\,\mathbf{e}_1 + b\,\mathbf{e}_2. $$ {#eq:coord-split}
So the two numbers $a$ and $b$ fix the vector, and the vector fixes the two numbers.

::: definition def:coord-components (Components)
Let $\mathbf{v} = a\,\mathbf{e}_1 + b\,\mathbf{e}_2$. The numbers $a$ and $b$ are the **components** of $\mathbf{v}$: $a$ is the first component and $b$ is the second component. We write
$$ \mathbf{v} = \begin{bmatrix} a \\ b \end{bmatrix}. $$
:::

::: lean def:coord-components
:::

A vector written in this way is a column of two numbers. In a line of text a column takes too much room, so we also write $\mathbf{v} = (a, b)$. Both forms mean the same vector. The column is the form that A1 Linear Algebra uses, and it is the form for long computations.

To read the components of an arrow on a grid, count the steps. Go from the start of the arrow to its end: the first component is the number of steps to the right, and the second is the number of steps up. A step to the left or down counts as $-1$. In @fig:coord-components the vector $\mathbf{v}$ goes 4 steps right and 3 steps up, so $\mathbf{v} = 4\mathbf{e}_1 + 3\mathbf{e}_2 = (4, 3)$.

::: figure fig:coord-components {fig=s23-coord-components width=0.9}
Components in three steps. (a) The vector $\mathbf{v}$ and the two unit vectors $\mathbf{e}_1$ and $\mathbf{e}_2$. (b) Four copies of $\mathbf{e}_1$ head to tail make $4\mathbf{e}_1$. (c) Then three copies of $\mathbf{e}_2$ make $3\mathbf{e}_2$, and $4\mathbf{e}_1 + 3\mathbf{e}_2 = \mathbf{v}$.
:::

In particular $\mathbf{e}_1 = (1, 0)$, $\mathbf{e}_2 = (0, 1)$ and the [[zero-vector>]] is $\mathbf{0} = (0, 0)$.

::: remark rem:coord-ij
Many school books and physics books write $\mathbf{i}$ and $\mathbf{j}$ for $\mathbf{e}_1$ and $\mathbf{e}_2$. This book keeps the letter $i$ for the number whose square is $-1$, from Chapter 6 on. The names $\mathbf{e}_1$ and $\mathbf{e}_2$ also grow well: in space there is a third vector $\mathbf{e}_3$, and in A1 Linear Algebra there are as many as we need.
:::

## Equal vectors

Because the split @eq:coord-split is unique, a vector has only one pair of components. This gives a test for equal vectors that uses no picture.

::: proposition prop:coord-equal (Equal vectors have equal components)
Let $\mathbf{u} = (u_1, u_2)$ and $\mathbf{v} = (v_1, v_2)$. Then $\mathbf{u} = \mathbf{v}$ exactly when $u_1 = v_1$ and $u_2 = v_2$.
:::

::: proof
If the components are equal, then $\mathbf{u} = u_1\mathbf{e}_1 + u_2\mathbf{e}_2 = v_1\mathbf{e}_1 + v_2\mathbf{e}_2 = \mathbf{v}$. If $\mathbf{u} = \mathbf{v}$, then $u_1\mathbf{e}_1 + u_2\mathbf{e}_2$ and $v_1\mathbf{e}_1 + v_2\mathbf{e}_2$ are two splits of one vector. By the uniqueness in @thm:two-directions, $u_1 = v_1$ and $u_2 = v_2$.
:::

::: lean prop:coord-equal
:::

So one vector equation in the plane is the same as two equations of numbers. This is the reason why vectors save work: one line of vectors carries two lines of numbers.

## Sums and multiples in components

The robot of the opening added orders number by number. The next proposition says that this is always right.

::: proposition prop:coord-rules (Rules for components)
Let $\mathbf{u} = (u_1, u_2)$ and $\mathbf{v} = (v_1, v_2)$, and let $t$ be a number. Then
$$ \begin{bmatrix} u_1 \\ u_2 \end{bmatrix} + \begin{bmatrix} v_1 \\ v_2 \end{bmatrix} = \begin{bmatrix} u_1 + v_1 \\ u_2 + v_2 \end{bmatrix}, \qquad t\begin{bmatrix} v_1 \\ v_2 \end{bmatrix} = \begin{bmatrix} t v_1 \\ t v_2 \end{bmatrix}. $$ {#eq:coord-rules}
:::

::: proof
We use the rules of addition and of multiples from Chapter 1 (@thm:addition-rules and @prop:multiple-rules). They let us change the order of the terms and collect them:
$$ \mathbf{u} + \mathbf{v} = (u_1\mathbf{e}_1 + u_2\mathbf{e}_2) + (v_1\mathbf{e}_1 + v_2\mathbf{e}_2) = (u_1 + v_1)\mathbf{e}_1 + (u_2 + v_2)\mathbf{e}_2. $$
So the components of $\mathbf{u} + \mathbf{v}$ are $u_1 + v_1$ and $u_2 + v_2$. In the same way $t\mathbf{v} = t(v_1\mathbf{e}_1 + v_2\mathbf{e}_2) = (t v_1)\mathbf{e}_1 + (t v_2)\mathbf{e}_2$.
:::

::: lean prop:coord-rules
:::

@fig:coord-sum shows the first rule on a grid. The steps to the right of $\mathbf{u}$ and of $\mathbf{v}$ add up to the steps to the right of $\mathbf{u} + \mathbf{v}$, and the steps up add in the same way.

::: figure fig:coord-sum {fig=s23-coord-sum width=0.6}
The sum $(4, 1) + (1, 3) = (5, 4)$ on a grid. The steps to the right add, $4 + 1 = 5$, and the steps up add, $1 + 3 = 4$.
:::

From the two rules we get the opposite vector and the difference: $-\mathbf{v} = (-1)\mathbf{v} = (-v_1, -v_2)$ and $\mathbf{u} - \mathbf{v} = (u_1 - v_1, u_2 - v_2)$.

::: example ex:coord-combination
Let $\mathbf{u} = (2, -1)$ and $\mathbf{v} = (-3, 4)$. Then
$$ 2\mathbf{u} - 3\mathbf{v} = \begin{bmatrix} 4 \\ -2 \end{bmatrix} - \begin{bmatrix} -9 \\ 12 \end{bmatrix} = \begin{bmatrix} 13 \\ -14 \end{bmatrix}. $$
Write the vectors as columns and keep the signs in brackets. Most errors in such sums are errors of sign.
:::

## Writing a vector by two other vectors

In Chapter 1, @thm:two-directions said that two vectors that are not parallel reach each vector of the plane. It did not say how to find the numbers. With components, we find them by solving two equations.

::: example ex:coord-decompose
Write $\mathbf{w} = (7, 0)$ as a combination of $\mathbf{u} = (1, 2)$ and $\mathbf{v} = (3, -1)$.

We look for numbers $a$ and $b$ with $a\mathbf{u} + b\mathbf{v} = \mathbf{w}$. By @prop:coord-rules and @prop:coord-equal this vector equation is the pair of equations
$$ a + 3b = 7, \qquad 2a - b = 0. $$
The second equation gives $b = 2a$. Then the first gives $a + 6a = 7$, so $a = 1$ and $b = 2$. Check: $(1, 2) + 2(3, -1) = (1 + 6, 2 - 2) = (7, 0)$. @fig:coord-decompose shows the result as a path on the grid.
:::

::: figure fig:coord-decompose {fig=s23-coord-decompose width=0.6}
The vector $\mathbf{w} = (7, 0)$ as $\mathbf{u} + 2\mathbf{v}$, with $\mathbf{u} = (1, 2)$ and $\mathbf{v} = (3, -1)$: one arrow of $\mathbf{u}$, then two arrows of $\mathbf{v}$, head to tail.
:::

The pair of equations in @ex:coord-decompose is a [[linear-system>|system of two linear equations]]. In A1 Linear Algebra the same question, with more vectors and more components, leads to the method of elimination.

::: pitfall pit:coord-order (The order of the components)
The vector $(4, 3)$ is not the vector $(3, 4)$. The first component always goes with $\mathbf{e}_1$, along the $x$-axis, and the second with $\mathbf{e}_2$. Read the steps of an arrow in this order: first right or left, then up or down.
:::

::: check chk:coord-components
1. Read the components of the arrow from the grid point $(1, 5)$ to the grid point $(4, 2)$.
2. Let $\mathbf{u} = (3, -2)$ and $\mathbf{v} = (-1, 5)$. Compute $\mathbf{u} + 2\mathbf{v}$ and $3\mathbf{u} - \mathbf{v}$.
3. Find $x$ and $y$ with $(x + 1, 4) = (3, 2y)$.
:::
