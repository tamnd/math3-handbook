---
title: Forms of degree 1
---

In this chapter $U$ is an open set in $\mathbb{R}^n$, with the coordinates $x_1, \dots, x_n$. In the plane and in space we also write $x, y, z$. A vector field on $U$ gives a vector at each point. A form of degree 1 gives, at each point, a linear function that takes a vector to a number.

## The definition

::: definition def:differential-1-form (Differential 1-form)
A **1-form** on $U$ is an expression
$$ \omega = a_1 \, dx_1 + a_2 \, dx_2 + \dots + a_n \, dx_n , $$
where the coefficients $a_1, \dots, a_n$ are functions on $U$. The form is of class $C^k$ if its coefficients are. At a point $\mathbf{x} \in U$ the form takes a vector $\mathbf{v} \in \mathbb{R}^n$ to the number
$$ \omega(\mathbf{x})(\mathbf{v}) = a_1(\mathbf{x}) \, v_1 + a_2(\mathbf{x}) \, v_2 + \dots + a_n(\mathbf{x}) \, v_n . $$ {#eq:df-one-form-value}
:::

::: lean def:differential-1-form
:::

In particular $dx_i(\mathbf{v}) = v_i$: the form $dx_i$ takes a vector to its $i$-th coordinate. At each point, $\omega(\mathbf{x})$ is a linear function on $\mathbb{R}^n$, a row vector, where a vector field gives a column vector.

The first example is the differential of a function. Let $f$ be of class $C^1$ on $U$. Its [differential]{.idx} is the 1-form
$$ df = \frac{\partial f}{\partial x_1} \, dx_1 + \dots + \frac{\partial f}{\partial x_n} \, dx_n . $$ {#eq:df-differential}
By @def:total-derivative, $df(\mathbf{x})(\mathbf{v}) = Df(\mathbf{x}) \, \mathbf{v}$, the rate of change of $f$ at $\mathbf{x}$ in the direction $\mathbf{v}$. For the coordinate function $f(\mathbf{x}) = x_i$ the formula gives $d(x_i) = dx_i$. So the symbol $dx_i$ is the differential of the $i$-th coordinate, and the notation is consistent.

## A picture

A linear function $\mathbf{v} \mapsto \omega(\mathbf{x})(\mathbf{v})$ on the plane has parallel level lines. Draw the lines where it takes the values $0, \pm 1, \pm 2, \dots$, at the point $\mathbf{x}$. Then the value on a vector $\mathbf{v}$ is about the number of lines that $\mathbf{v}$ crosses, counted with a sign. @fig:df-one-form-levels shows this for the form $2 \, dx + dy$, and for the differential of $f(x, y) = x^2 + y^2$. For $df$ the short stacks at the points fit together into the level curves of $f$, and the integral of $df$ along a curve counts the level curves that the curve crosses.

::: figure fig:df-one-form-levels {fig=n2-one-form-levels width=0.95}
(a) The 1-form $2 \, dx + dy$ at one point, drawn as the level lines of $\mathbf{v} \mapsto 2 v_1 + v_2$ at the values $-2, \dots, 3$. The vector $\mathbf{v} = (1, 1)$ crosses three lines, and $(2 \, dx + dy)(\mathbf{v}) = 3$. (b) The differential of $f(x, y) = x^2 + y^2$, drawn as the level circles $f = 1, 2, \dots, 8$. The curve from $f = 1$ to $f = 8$ crosses seven circles, and the integral of $df$ along it is $8 - 1 = 7$.
:::

## Line integrals of 1-forms

A 1-form is the thing that we integrate along a curve.

::: definition def:df-line-integral-form (Integral of a 1-form along a curve)
Let $\omega = a_1 \, dx_1 + \dots + a_n \, dx_n$ be a continuous 1-form on $U$, and let $\boldsymbol{\gamma} \colon [a, b] \to U$ be a piecewise smooth curve. The integral of $\omega$ along $\boldsymbol{\gamma}$ is
$$ \int_{\boldsymbol{\gamma}} \omega = \int_a^b \omega(\boldsymbol{\gamma}(t))\big( \boldsymbol{\gamma}'(t) \big) \, dt = \int_a^b \sum_{i=1}^{n} a_i(\boldsymbol{\gamma}(t)) \, \gamma_i'(t) \, dt , $$ {#eq:df-line-integral}
with the sum over the smooth pieces as in @def:line-integral-vector.
:::

::: lean def:df-line-integral-form
:::

Compare @eq:df-line-integral with @eq:li-vector. If $\mathbf{F} = (a_1, \dots, a_n)$, then $\int_{\boldsymbol{\gamma}} \omega = \int_{\boldsymbol{\gamma}} \mathbf{F} \cdot d\mathbf{r}$. So the notation $\int P \, dx + Q \, dy$ of Chapter 12 was the integral of a 1-form, and each vector field $\mathbf{F}$ gives the 1-form $F_1 \, dx_1 + \dots + F_n \, dx_n$, the work form of $\mathbf{F}$. The gradient theorem now reads
$$ \int_{\boldsymbol{\gamma}} df = f(\boldsymbol{\gamma}(b)) - f(\boldsymbol{\gamma}(a)) . $$ {#eq:df-gradient-theorem}
If fields and 1-forms carry the same numbers, why have both? A field is what we draw as arrows, and a form is what we integrate. The two behave in different ways when we change the coordinates: the coefficients of a form change by the rows of the Jacobian matrix, as $dx_i$ does in @sec:df-pullback. The dot product of $\mathbb{R}^n$ turns one into the other, and a form needs no dot product.

::: example ex:df-one-form (A 1-form and its integral)
Let $\omega = y \, dx + x \, dy$ on $\mathbb{R}^2$. At the point $(1, 2)$ and on the vector $\mathbf{v} = (3, -1)$ it gives $2 \cdot 3 + 1 \cdot (-1) = 5$. Along $\boldsymbol{\gamma}(t) = (t, t^2)$ with $0 \le t \le 1$ we have $\boldsymbol{\gamma}'(t) = (1, 2t)$, and
$$ \int_{\boldsymbol{\gamma}} \omega = \int_0^1 \big( t^2 \cdot 1 + t \cdot 2t \big) \, dt = 1 . $$
Here $\omega = d(xy)$, and the gradient theorem gives the same number: $xy$ is 1 at $(1, 1)$ and 0 at $(0, 0)$. The form $\eta = -y \, dx + x \, dy$ is not the differential of a function: its integral along the unit circle $(\cos t, \sin t)$, $0 \le t \le 2\pi$, is $\int_0^{2\pi} (\sin^2 t + \cos^2 t) \, dt = 2\pi$, and not 0.
:::

::: check chk:df-one-forms
1. Compute the value of $\omega = x \, dy - y \, dx$ at the point $(1, 1)$ on the vector $(2, 3)$.
2. Compute $df$ for $f(x, y, z) = x e^{yz}$.
3. Compute $\int_{\boldsymbol{\gamma}} z \, dx + x \, dy + y \, dz$ along the helix $\boldsymbol{\gamma}(t) = (\cos t, \sin t, t)$, $0 \le t \le 2\pi$.
:::
