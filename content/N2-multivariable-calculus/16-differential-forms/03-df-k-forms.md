---
title: Forms of higher degree
---

A 1-form measures one vector. A form of degree 2 measures a pair of vectors $\mathbf{u}$, $\mathbf{v}$, or the small parallelogram that they span. In the plane the natural measure is the signed area of A1:
$$ (dx \wedge dy)(\mathbf{u}, \mathbf{v}) = \det \begin{pmatrix} u_1 & v_1 \\ u_2 & v_2 \end{pmatrix} = u_1 v_2 - u_2 v_1 . $$ {#eq:df-dx-dy}
By @thm:det-volume its absolute value is the area of the parallelogram. The sign is $+$ when the turn from $\mathbf{u}$ to $\mathbf{v}$ is counterclockwise, and $-$ when it is clockwise (@fig:df-wedge-area). So $(dx \wedge dy)(\mathbf{v}, \mathbf{u}) = -(dx \wedge dy)(\mathbf{u}, \mathbf{v})$, and $(dx \wedge dy)(\mathbf{u}, \mathbf{u}) = 0$.

::: figure fig:df-wedge-area {fig=n2-wedge-area width=0.85}
(a) The vectors $\mathbf{u} = (2, 0.5)$ and $\mathbf{v} = (0.7, 1.5)$ span a parallelogram of area $2.65$. The turn from $\mathbf{u}$ to $\mathbf{v}$ is counterclockwise, and $(dx \wedge dy)(\mathbf{u}, \mathbf{v}) = 2.65$. (b) In the other order the turn is clockwise, and $(dx \wedge dy)(\mathbf{v}, \mathbf{u}) = -2.65$.
:::

## Forms of degree k

For a list $I = (i_1, \dots, i_k)$ of indices with $1 \le i_1 < i_2 < \dots < i_k \le n$ and vectors $\mathbf{v}_1, \dots, \mathbf{v}_k$ in $\mathbb{R}^n$, let
$$ dx_I(\mathbf{v}_1, \dots, \mathbf{v}_k) = \det \begin{pmatrix} (\mathbf{v}_1)_{i_1} & \cdots & (\mathbf{v}_k)_{i_1} \\ \vdots & & \vdots \\ (\mathbf{v}_1)_{i_k} & \cdots & (\mathbf{v}_k)_{i_k} \end{pmatrix} . $$ {#eq:df-dx-list}
The matrix keeps the rows $i_1, \dots, i_k$ of the $n \times k$ matrix with the columns $\mathbf{v}_1, \dots, \mathbf{v}_k$. So $dx_I$ measures the signed volume of the shadow of the parallelepiped on $\mathbf{v}_1, \dots, \mathbf{v}_k$ in the coordinate space of $x_{i_1}, \dots, x_{i_k}$.

::: definition def:k-form (Differential form of degree k)
Let $k \ge 1$. A **differential form** of degree $k$, or a $k$-form, on $U$ is an expression
$$ \omega = \sum_{I} a_I \, dx_I , $$
where the sum runs over the increasing lists $I$ of length $k$ and the coefficients $a_I$ are functions on $U$. At a point $\mathbf{x}$ it takes $k$ vectors to the number $\omega(\mathbf{x})(\mathbf{v}_1, \dots, \mathbf{v}_k) = \sum_I a_I(\mathbf{x}) \, dx_I(\mathbf{v}_1, \dots, \mathbf{v}_k)$. A $0$-form is a function on $U$.
:::

::: lean def:k-form
:::

There are $\binom{n}{k}$ increasing lists of length $k$, so a $k$-form on $\mathbb{R}^n$ has $\binom{n}{k}$ coefficients, and for $k > n$ the only $k$-form is 0. By the rules for the determinant (@def:determinant), $\omega(\mathbf{x})$ is linear in each vector, it changes its sign when two vectors change places, and it is 0 when two vectors are equal. The form $dx_1 \wedge \dots \wedge dx_n$ of degree $n$ gives the determinant of the $n$ vectors, the signed volume of their parallelepiped.

## The wedge product

The symbol $\wedge$ in $dx \wedge dy$ is a product of forms. For indices $j_1, \dots, j_k$ in any order, let $dx_{j_1} \wedge \dots \wedge dx_{j_k}$ be given by @eq:df-dx-list with the rows $j_1, \dots, j_k$ in this order. If two indices are equal, the matrix has two equal rows and the form is 0. If not, sort the rows into increasing order; each exchange of two rows changes the sign. So $dx_{j_1} \wedge \dots \wedge dx_{j_k} = \pm dx_I$, where $I$ is the sorted list.

::: definition def:wedge-product (Wedge product) {lean="none: Mathlib has the wedge product only for alternating maps without a topology, not for continuous alternating maps"}
Let $\alpha = \sum_I a_I \, dx_I$ be a $k$-form and $\beta = \sum_J b_J \, dx_J$ an $l$-form on $U$. Their **wedge product** is the $(k + l)$-form
$$ \alpha \wedge \beta = \sum_{I} \sum_{J} a_I b_J \; dx_{i_1} \wedge \dots \wedge dx_{i_k} \wedge dx_{j_1} \wedge \dots \wedge dx_{j_l} . $$ {#eq:df-wedge}
For a function $f$, $f \wedge \beta = f \beta$.
:::

::: proposition prop:df-wedge-rules (Rules for the wedge product) {lean="none: the statement uses the wedge product of forms, which this library has not defined yet"}
Let $\alpha$ be a $k$-form, $\beta$ an $l$-form and $\gamma$ an $m$-form on $U$.

1. The product is linear in each factor, and $(\alpha \wedge \beta) \wedge \gamma = \alpha \wedge (\beta \wedge \gamma)$.
2. $\beta \wedge \alpha = (-1)^{kl} \, \alpha \wedge \beta$. In particular $\beta \wedge \alpha = -\alpha \wedge \beta$ and $\alpha \wedge \alpha = 0$ for 1-forms.
3. For 1-forms $\alpha_1, \dots, \alpha_k$ and vectors $\mathbf{v}_1, \dots, \mathbf{v}_k$ at a point, $(\alpha_1 \wedge \dots \wedge \alpha_k)(\mathbf{v}_1, \dots, \mathbf{v}_k) = \det \big( \alpha_l(\mathbf{v}_m) \big)_{l, m = 1}^{k}$.
:::

::: proof
1. Linearity follows from @eq:df-wedge. Both sides of the associative law are sums of the terms $a_I b_J c_K$ times the product of the three lists of $dx$ in one row.
2. By linearity it suffices to take $\alpha = dx_I$ and $\beta = dx_J$. To move the $l$ factors of $dx_J$ in front of the $k$ factors of $dx_I$, move each of them past $k$ factors. These are $kl$ exchanges of neighbours, and each one changes the sign. For $k = l = 1$ we get $\alpha \wedge \alpha = -\alpha \wedge \alpha$, so $\alpha \wedge \alpha = 0$.
3. Both sides are linear in each $\alpha_l$: the left side by part 1, and the right side because the determinant is linear in each row. Each $\alpha_l$ is a sum of multiples of $dx_1, \dots, dx_n$. So it suffices to take $\alpha_l = dx_{j_l}$, and then $\alpha_l(\mathbf{v}_m) = (\mathbf{v}_m)_{j_l}$ and both sides are the determinant in @eq:df-dx-list with the rows $j_1, \dots, j_k$.
:::

## Forms in space

In $\mathbb{R}^3$ we write the 2-forms in the cyclic order $dy \wedge dz$, $dz \wedge dx$, $dx \wedge dy$. For the field $\mathbf{F} = (P, Q, R)$ and vectors $\mathbf{u}$, $\mathbf{v}$, @eq:df-dx-list gives
$$ \big( P \, dy \wedge dz + Q \, dz \wedge dx + R \, dx \wedge dy \big)(\mathbf{u}, \mathbf{v}) = \mathbf{F} \cdot (\mathbf{u} \times \mathbf{v}) , $$ {#eq:df-two-form-flux}
because the three $2 \times 2$ determinants are the coordinates of the cross product. So this 2-form, the flux form of $\mathbf{F}$, measures the flux of $\mathbf{F}$ through the small parallelogram on $\mathbf{u}$ and $\mathbf{v}$. In the same way $f \, dx \wedge dy \wedge dz$ gives $f \det(\mathbf{u}, \mathbf{v}, \mathbf{w})$, $f$ times a signed volume. In space, functions match the 0-forms and the 3-forms, and vector fields match the 1-forms and the 2-forms.

::: example ex:df-wedge-3d (Wedge products in space)
Let $\alpha = a_1 \, dx + a_2 \, dy + a_3 \, dz$ and $\beta = b_1 \, dx + b_2 \, dy + b_3 \, dz$ with constant coefficients. Expand with @prop:df-wedge-rules: the terms $dx \wedge dx$, $dy \wedge dy$ and $dz \wedge dz$ are 0, and $dy \wedge dx = -dx \wedge dy$. Then
$$ \alpha \wedge \beta = (a_2 b_3 - a_3 b_2) \, dy \wedge dz + (a_3 b_1 - a_1 b_3) \, dz \wedge dx + (a_1 b_2 - a_2 b_1) \, dx \wedge dy . $$
The coefficients are the coordinates of $\mathbf{a} \times \mathbf{b}$. One more factor $\gamma = c_1 \, dx + c_2 \, dy + c_3 \, dz$ gives $\alpha \wedge \beta \wedge \gamma = (\mathbf{a} \times \mathbf{b}) \cdot \mathbf{c} \; dx \wedge dy \wedge dz = \det(\mathbf{a}, \mathbf{b}, \mathbf{c}) \, dx \wedge dy \wedge dz$.
:::

::: check chk:df-k-forms
1. Compute $(dx \wedge dz)(\mathbf{u}, \mathbf{v})$ for $\mathbf{u} = (1, 2, 3)$ and $\mathbf{v} = (0, 1, -1)$.
2. Write $(dx + 2 \, dy) \wedge (3 \, dx - dy)$ as a multiple of $dx \wedge dy$.
3. How many coefficients does a 3-form on $\mathbb{R}^5$ have?
:::
