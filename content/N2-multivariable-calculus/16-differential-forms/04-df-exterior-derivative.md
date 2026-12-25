---
title: The exterior derivative
---

The differential $df$ of @eq:df-differential turns a function into a 1-form. The exterior derivative extends $d$ to forms of each degree. It raises the degree by 1.

::: definition def:exterior-derivative (Exterior derivative)
Let $\omega = \sum_I a_I \, dx_I$ be a $k$-form of class $C^1$ on $U$. Its **exterior derivative** is the $(k + 1)$-form
$$ d\omega = \sum_I da_I \wedge dx_I = \sum_I \sum_{j=1}^{n} \frac{\partial a_I}{\partial x_j} \, dx_j \wedge dx_I . $$ {#eq:df-d}
For $k = 0$ this is the differential $df$.
:::

::: lean def:exterior-derivative
:::

So we differentiate the coefficients and leave each $dx_I$ as it is. The rule also holds when the factors of $dx_I$ are not in increasing order, because sorting them changes $dx_I$ and $d(a_I \, dx_I)$ by the same sign. To keep the statements short, from now on the forms and the maps of this chapter are smooth, of class $C^\infty$, when we do not name a class.

## Grad, curl and div

In $\mathbb{R}^3$ let $f$ be a function and $\mathbf{F} = (P, Q, R)$ a field. For a 1-form, @eq:df-d gives
$$ d(P \, dx + Q \, dy + R \, dz) = (P_y \, dy + P_z \, dz) \wedge dx + (Q_x \, dx + Q_z \, dz) \wedge dy + (R_x \, dx + R_y \, dy) \wedge dz , $$
since the terms $P_x \, dx \wedge dx$, $Q_y \, dy \wedge dy$ and $R_z \, dz \wedge dz$ are 0. Collect the terms with @prop:df-wedge-rules. With the 2-form for $\mathbf{F} \cdot (\mathbf{u} \times \mathbf{v})$ of @eq:df-two-form-flux, we get three formulas:
$$ \begin{aligned} df &= f_x \, dx + f_y \, dy + f_z \, dz , \\ d(P \, dx + Q \, dy + R \, dz) &= (R_y - Q_z) \, dy \wedge dz + (P_z - R_x) \, dz \wedge dx \\ &\quad + (Q_x - P_y) \, dx \wedge dy , \\ d(P \, dy \wedge dz + Q \, dz \wedge dx + R \, dx \wedge dy) &= (P_x + Q_y + R_z) \, dx \wedge dy \wedge dz . \end{aligned} $$ {#eq:df-grad-curl-div}
In the last line, $dy \wedge dz \wedge dx$ and $dz \wedge dx \wedge dy$ are equal to $dx \wedge dy \wedge dz$, since a cyclic shift of three factors is two exchanges. So the exterior derivative of a function is the work form of its gradient. The exterior derivative of the work form of $\mathbf{F}$ is the flux form of $\operatorname{curl} \mathbf{F}$. The exterior derivative of the flux form of $\mathbf{F}$ is $\operatorname{div} \mathbf{F} \, dx \wedge dy \wedge dz$. @fig:df-forms-table shows the dictionary. In the plane, $d(P \, dx + Q \, dy) = (Q_x - P_y) \, dx \wedge dy$ is the scalar curl of @def:scalar-curl.

::: figure fig:df-forms-table {fig=n2-forms-table width=1.0}
The forms of each degree on $\mathbb{R}^3$, top row, and the functions and fields that they match, bottom row. The exterior derivative $d$ on the top row becomes the gradient, the curl and the divergence on the bottom row. A 1-form matches the field of its coefficients by the work form, and a 2-form matches its field by the flux form.
:::

## Two rules

::: proposition prop:df-d-product (Product rule) {lean="none: the statement uses the wedge product of forms, which this library has not defined yet"}
Let $\alpha$ be a $k$-form and $\beta$ an $l$-form of class $C^1$ on $U$. Then
$$ d(\alpha \wedge \beta) = d\alpha \wedge \beta + (-1)^k \, \alpha \wedge d\beta . $$ {#eq:df-d-product}
:::

::: proof
Both sides are linear in $\alpha$ and in $\beta$, so take $\alpha = f \, dx_I$ and $\beta = g \, dx_J$. Then $\alpha \wedge \beta = fg \, dx_I \wedge dx_J$, and $d(fg) = g \, df + f \, dg$ gives
$$ d(\alpha \wedge \beta) = g \, df \wedge dx_I \wedge dx_J + f \, dg \wedge dx_I \wedge dx_J . $$
The first term is $(df \wedge dx_I) \wedge (g \, dx_J) = d\alpha \wedge \beta$. In the second term, move the 1-form $dg$ past the $k$ factors of $dx_I$; by @prop:df-wedge-rules this gives the sign $(-1)^k$, and the term becomes $(-1)^k (f \, dx_I) \wedge (dg \wedge dx_J) = (-1)^k \alpha \wedge d\beta$.
:::

::: theorem thm:d-squared-zero ($d \circ d = 0$)
Let $\omega$ be a $k$-form of class $C^2$ on $U$. Then $d(d\omega) = 0$.
:::

::: proof
By linearity take $\omega = f \, dx_I$. Write $f_j = \partial f / \partial x_j$ and $f_{jl} = \partial f_j / \partial x_l$. Then $d\omega = \sum_j f_j \, dx_j \wedge dx_I$ and
$$ d(d\omega) = \sum_{j=1}^{n} \sum_{l=1}^{n} f_{jl} \, dx_l \wedge dx_j \wedge dx_I . $$
The terms with $l = j$ are 0, because $dx_j \wedge dx_j = 0$. For $l \ne j$ the terms of $(j, l)$ and $(l, j)$ cancel: $f_{jl} = f_{lj}$ by Schwarz's theorem (@thm:schwarz), and $dx_j \wedge dx_l = -dx_l \wedge dx_j$.
:::

::: lean thm:d-squared-zero
:::

With @eq:df-grad-curl-div, the theorem on a function in $\mathbb{R}^3$ says $\operatorname{curl} \nabla f = \mathbf{0}$, and on a 1-form it says $\operatorname{div} \operatorname{curl} \mathbf{F} = 0$. These are @prop:curl-grad-zero and @prop:div-curl-zero, two cases of one theorem with one proof.

## Closed and exact forms

::: definition def:closed-form (Closed form)
A $k$-form $\omega$ on $U$ is a **closed form** if $d\omega = 0$.
:::

::: lean def:closed-form
:::

::: definition def:exact-form (Exact form)
Let $k \ge 1$. A $k$-form $\omega$ on $U$ is an **exact form** if there is a $(k - 1)$-form $\eta$ on $U$ with $d\eta = \omega$.
:::

::: lean def:exact-form
:::

By @thm:d-squared-zero each exact form is closed: if $\omega = d\eta$, then $d\omega = d(d\eta) = 0$. For a 1-form $\omega = \sum_i a_i \, dx_i$, @eq:df-d gives
$$ d\omega = \sum_{i < j} \Big( \frac{\partial a_j}{\partial x_i} - \frac{\partial a_i}{\partial x_j} \Big) \, dx_i \wedge dx_j . $$
So $\omega$ is closed exactly when its field $(a_1, \dots, a_n)$ is a closed field (@def:closed-field), and $\omega$ is exact exactly when the field is conservative (@def:conservative-field). In space, the flux form of $\mathbf{F}$ is closed when $\operatorname{div} \mathbf{F} = 0$, and it is exact when $\mathbf{F}$ has a vector potential. The question of Chapter 12, when a closed field is conservative, becomes the question when a closed form is exact. @sec:df-poincare answers it.

::: check chk:df-d
1. Compute $d(xy \, dz + z \, dx)$ on $\mathbb{R}^3$.
2. Compute $d(x \, dy \wedge dz + y \, dz \wedge dx + z \, dx \wedge dy)$.
3. Is $\omega = yz \, dx + xz \, dy + xy \, dz$ closed? Is it exact?
:::
