---
title: A form of constant length
---

Let $\omega$ be a $1$-form without zeros on a compact surface $\Sigma$ of genus $2$. The field $\omega^\sharp$ with $\langle \omega^\sharp, Y \rangle = \omega(Y)$ has no zeros either. But the sum of the indices of the zeros is $\chi(\Sigma) = -2$ by @thm:ggb-poincare-hopf. So each $1$-form on $\Sigma$, closed or not, has a zero, and none has constant length $1$. On the flat torus $dx$ and $dy$ have length $1$. Which curvature allows such forms? The forms of @fig:boch-opening satisfy $d\omega = 0$ and a second equation $\delta\omega = 0$. This section defines $\delta$.

## The length of a form

At $p \in M$ let $e_1, \dots, e_n$ be an orthonormal basis of $T_pM$, and $e^1, \dots, e^n$ the dual basis. We take the inner product of $k$-forms for which the forms $e^{i_1} \wedge \dots \wedge e^{i_k}$ with $i_1 < \dots < i_k$ are orthonormal. This is @eq:wedge-inner for the dual space, so it does not depend on the basis. The sum runs over increasing indices only. Thus $|e^1 \wedge e^2| = 1$, not $\sqrt2$. For $1$-forms $|\omega| = |\omega^\sharp|$.

The contraction $i_X\beta = \beta(X, \cdot, \dots, \cdot)$ is adjoint to a wedge product:
$$ \langle e^i \wedge \alpha, \beta \rangle = \langle \alpha, i_{e_i} \beta \rangle . $$ {#eq:boch-contraction}
It is enough to check this for products of the $e^j$.

By @prop:lcc-induced the connection acts on forms by
$$ (\nabla_X \omega)(Y_1, \dots, Y_k) = X\big( \omega(Y_1, \dots, Y_k) \big) - \sum_j \omega(Y_1, \dots, \nabla_X Y_j, \dots, Y_k) . $$ {#eq:boch-nabla-form}
It satisfies the product rule for $\alpha \wedge \beta$, and also for $\langle \alpha, \beta \rangle$, since $\nabla g = 0$.

We often use an orthonormal frame near $p$ with $\nabla e_i = 0$ at $p$. To get one, move an orthonormal basis of $T_pM$ by parallel transport along the geodesics from $p$. We call it *parallel at* $p$.

::: lemma lem:boch-d (The exterior derivative by the connection)
For each orthonormal frame $d\omega = \sum_i e^i \wedge \nabla_{e_i} \omega$.
:::

::: proof
The right side $D\omega$ does not depend on the frame. On functions $Df = df$. The product rule gives $D(\alpha \wedge \beta) = D\alpha \wedge \beta + (-1)^k \alpha \wedge D\beta$ for a $k$-form $\alpha$. For a function $f$,
$$ (D \, df)(X, Y) = (\nabla_X df)(Y) - (\nabla_Y df)(X) = \operatorname{Hess} f(X, Y) - \operatorname{Hess} f(Y, X) = 0 . $$
By @thm:dfm-exterior-derivative these rules determine $d$.
:::

So $d$ takes the derivatives and wedges. The next operator takes the derivatives and contracts.

## The codifferential

::: definition def:boch-codifferential (Codifferential)
The **codifferential** $\delta \colon \Omega^k(M) \to \Omega^{k-1}(M)$ is
$$ \delta\omega = -\sum_{i=1}^{n} i_{e_i} \nabla_{e_i} \omega $$ {#eq:boch-codifferential}
for any orthonormal frame. For a function $\delta f = 0$.
:::

It needs no orientation. For a $1$-form $\delta\omega = -\operatorname{div} \omega^\sharp$ (@exr:boch-divergence), so in $\mathbb{R}^n$ it is $-\sum \partial_i \omega_i$. For $\omega = df$ we get $\delta \, df = -\Delta f$, where $\Delta f = \operatorname{div} \operatorname{grad} f$ is the [[laplace-beltrami|Laplace operator]] as in G4.

For forms $\alpha, \beta$ of the same degree, one of them with compact support, let
$$ (\alpha, \beta) = \int_M \langle \alpha, \beta \rangle \, dV_g , \qquad \|\alpha\|^2 = (\alpha, \alpha) , $$ {#eq:boch-l2}
with the density $dV_g$ of @eq:rmet-density.

::: proposition prop:boch-adjoint ($\delta$ is the adjoint of $d$)
Let $\alpha \in \Omega^{k}(M)$ and $\beta \in \Omega^{k+1}(M)$, one of them with compact support. Then $(d\alpha, \beta) = (\alpha, \delta\beta)$. Here $M$ does not have to be orientable.
:::

::: proof
Let $X$ be the field with $\langle X, Y \rangle = \langle \alpha, i_Y \beta \rangle$ for all $Y$. It has compact support. Take a frame that is parallel at $p$. At $p$ the product rule and @eq:boch-contraction give
$$ \begin{aligned} \operatorname{div} X = \sum_i e_i \langle X, e_i \rangle &= \sum_i \langle \nabla_{e_i} \alpha, i_{e_i} \beta \rangle + \sum_i \langle \alpha, i_{e_i} \nabla_{e_i} \beta \rangle \\ &= \langle d\alpha, \beta \rangle - \langle \alpha, \delta\beta \rangle . \end{aligned} $$ {#eq:boch-field}
We used @lem:boch-d. The integral of $\operatorname{div} X$ is $0$ by part 2 of @prop:lcc-divergence.
:::

So $\delta\delta = 0$. Indeed $(\delta\delta\beta, \alpha) = (\beta, dd\alpha) = 0$ for all $\alpha$ with compact support.

If $M$ is oriented, there is also a formula with the Hodge star of @def:wedge-hodge-star. On $k$-forms
$$ \delta = (-1)^{n(k+1)+1} \star d \, \star . $$ {#eq:boch-star}
By Stokes $\int d(\alpha \wedge \star\beta) = 0$, so for $\beta \in \Omega^k$ we get $(d\alpha, \beta) = \int d\alpha \wedge \star\beta = (-1)^k \int \alpha \wedge d \star \beta$. The form $d \star \beta$ has the degree $n - k + 1$, and there $\star\star = (-1)^{(n-k+1)(k-1)}$. The two signs give @eq:boch-star. For example, let $\omega = x \, dx$ in the plane. Then $\star\omega = x \, dy$ and $\star d \star \omega = 1$. The sign is $(-1)^5$, and $\delta\omega = -1 = -\partial_x x$.

## The Hodge Laplacian

::: definition def:boch-hodge-laplacian (Hodge Laplacian)
The **Hodge Laplacian** is $\Delta_H = d\delta + \delta d \colon \Omega^k(M) \to \Omega^k(M)$.
:::

On functions
$$ \Delta_H f = \delta \, df = -\Delta f . $$ {#eq:boch-sign}
So $\Delta_H$ has the opposite sign to $\Delta$. By @prop:boch-adjoint, on a compact $M$,
$$ (\Delta_H \omega, \omega) = \|d\omega\|^2 + \|\delta\omega\|^2 \ge 0 . $$ {#eq:boch-energy}

::: pitfall pit:boch-signs (Which Laplacian?)
Many books write $\Delta$ for our $\Delta_H$. In this chapter $\Delta$ acts only on functions, and $\Delta = \operatorname{div} \operatorname{grad}$. An eigenvalue $\lambda \ge 0$ always belongs to $-\Delta$ or to $\Delta_H$.
:::

Both $d$ and $\delta$ commute with $\Delta_H$, since $dd = 0$ and $\delta\delta = 0$. For example, let $z$ be the height on the unit sphere $S^2$. By @ex:stk-cap $\Delta z = -2z$. So
$$ \Delta_H z = 2z , \qquad \Delta_H \, dz = d\Delta_H z = 2 \, dz . $$ {#eq:boch-dz}

::: check chk:boch-opening
1. Compute $\delta\omega$ and $\Delta_H\omega$ for $\omega = x^2 \, dy$ and for $\omega = x^2 \, dx$ in the plane.
2. What is $|dx \wedge dy + dy \wedge dz|$ in $\mathbb{R}^3$?
3. Why does @prop:boch-adjoint need a condition on the supports?
:::
