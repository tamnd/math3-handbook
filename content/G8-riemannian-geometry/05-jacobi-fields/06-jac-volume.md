---
title: Volumes
---

Let $n \ge 2$, and let $\gamma \colon [0, b] \to M$ be a geodesic of unit speed from $p$. We take all Jacobi fields that vanish at $p$ at once. They are the columns of the matrix $A$ of @eq:jac-matrix, with
$$ A'' + R_\gamma A = 0 , \qquad A(0) = 0 , \quad A'(0) = 1 , $$ {#eq:jac-matrix-equation}
where $R_\gamma$ also stands for its matrix on $\gamma'^\perp$ in the frame $E_1, \dots, E_{n-1}$.

## The meaning of the determinant

::: definition def:jac-density (Volume density)
The function $\theta(t) = \det A(t)$ is the **volume density in geodesic polar coordinates** along $\gamma$. For the geodesic with $\gamma'(0) = \xi$ we write $\theta(t, \xi)$.
:::

It does not depend on the frame, since another frame changes $A$ to $BAB^{-1}$ with a constant orthogonal matrix $B$. Let $\exp_p$ map $B_\rho(0)$ diffeomorphically onto its image $U$, and let $\Phi(r, \xi) = \exp_p(r\xi)$ as in @prop:jac-constant. By @eq:jac-polar $d\Phi$ maps an orthonormal basis $\partial_r, E_1(0), \dots, E_{n-1}(0)$ to $\gamma'(r), J_1(r), \dots, J_{n-1}(r)$. These span a parallelepiped of volume $|\det A(r)|$. So for each continuous function $h$ with compact support in $U$
$$ \int_U h \, dV_g = \int_{S^{n-1}} \int_0^\rho h(\exp_p(r\xi)) \, \theta(r, \xi) \, dr \, d\xi . $$ {#eq:jac-polar-volume}
Here $d\xi$ is the measure of the unit sphere of $T_pM$, and $\theta > 0$ for $0 < r < \rho$ by the next proposition.

::: example ex:jac-densities (The model spaces of dimension 3)
For constant curvature $k$ we have $A = \mathrm{sn}_k(t) \cdot 1$, so $\theta = \mathrm{sn}_k(t)^{n-1}$. For $n = 3$ this is $\sin^2 r$ on $S^3$, $r^2$ on $\mathbb{R}^3$ and $\sinh^2 r$ on $\mathbb{H}^3$. The ball of radius $r$ in $S^3$ has the volume $4\pi \int_0^r \sin^2 s \, ds = 2\pi(r - \sin r \cos r)$, as in @ex:rcur-balls.
:::

## The radial curvature equation

::: proposition prop:jac-radial (The matrix $A'A^{-1}$)
Suppose that there is no conjugate point of $p$ on $\gamma$ for $0 < t < t_1$. On this interval $\det A > 0$, and the matrix $U = A' A^{-1}$ is symmetric and satisfies
$$ U' + U^2 + R_\gamma = 0 . $$ {#eq:jac-radial}
For $t \to 0$ we have $U = \frac{1}{t} \cdot 1 - \frac{t}{3} R_\gamma(0) + O(t^2)$.
:::

::: proof
For small $t > 0$ we have $\det A(t) = t^{n-1}(1 + O(t)) > 0$. It has no zero in $(0, t_1)$, so it stays positive. Multiply $A'^{\mathsf{T}} A = A^{\mathsf{T}} A'$ (@eq:jac-lagrange) from the left by $(A^{-1})^{\mathsf{T}}$ and from the right by $A^{-1}$. The result is $U^{\mathsf{T}} = U$. The derivative of $A^{-1}$ is $-A^{-1} A' A^{-1}$, so
$$ U' = A'' A^{-1} - A' A^{-1} A' A^{-1} = -R_\gamma - U^2 . $$
As in @prop:jac-taylor, $A = t - \frac{t^3}{6} R_\gamma(0) + O(t^4)$ and $A' = 1 - \frac{t^2}{2} R_\gamma(0) + O(t^3)$. So $U = \frac{1}{t} \big( 1 - \frac{t^2}{2} R_\gamma(0) \big) \big( 1 + \frac{t^2}{6} R_\gamma(0) \big) + O(t^2)$.
:::

We call @eq:jac-radial the **radial curvature equation**. It is of first order, and it is not linear. The matrix $U$ is the shape of the spheres around $p$. Let $X = \partial_r$ be the unit field along the rays of a normal ball. A vector $J(t)$ tangent to the sphere of radius $t$ comes from a family $f(s, t)$ of rays, and $\nabla_J X = D_s \partial_t f = J' = UJ$. So $U = -S_X$ in the notation of @def:rcur-second-form. In $\mathbb{R}^n$ it is $\frac{1}{t}$, the curvature of the sphere of radius $t$.

## An inequality with the Ricci curvature

::: proposition prop:jac-volume-density (Concavity of the density)
Let $n \ge 2$, and let there be no conjugate point of $p$ on $\gamma$ for $0 < t < t_1$. On this interval
$$ \big( \theta^{1/(n-1)} \big)'' \le -\frac{\operatorname{Ric}(\gamma', \gamma')}{n - 1} \, \theta^{1/(n-1)} . $$ {#eq:jac-density-inequality}
There is equality at $t$ exactly if $U(t)$ is a multiple of the identity.
:::

::: proof
By @prop:jac-radial $\theta > 0$ and $U$ is symmetric. The derivative of a determinant is $\theta' = \theta \operatorname{tr}(A'A^{-1}) = \theta \, h$ with $h = \operatorname{tr} U$. The trace of @eq:jac-radial is
$$ h' = -\operatorname{tr} U^2 - \operatorname{Ric}(\gamma', \gamma') , $$ {#eq:jac-trace}
because $\operatorname{tr} R_\gamma = \sum_a \langle R(E_a, \gamma')\gamma', E_a \rangle = \operatorname{Ric}(\gamma', \gamma')$. Let $\mu_1, \dots, \mu_{n-1}$ be the eigenvalues of the symmetric matrix $U$. By the inequality of Cauchy and Schwarz
$$ h^2 = \Big( \sum_a \mu_a \Big)^2 \le (n - 1) \sum_a \mu_a^2 = (n-1) \operatorname{tr} U^2 , $$
with equality exactly if all $\mu_a$ are equal. Let $\varphi = \theta^{1/(n-1)}$. Then $\varphi' = \frac{h}{n-1} \varphi$ and
$$ \varphi'' = \frac{\varphi}{n-1} \Big( h' + \frac{h^2}{n-1} \Big) \le \frac{\varphi}{n-1} \big( h' + \operatorname{tr} U^2 \big) = -\frac{\operatorname{Ric}(\gamma', \gamma')}{n-1} \, \varphi . $$
:::

In spaces of constant curvature $\varphi = \mathrm{sn}_k$ and there is equality. If $\operatorname{Ric} \ge 0$, then $\varphi$ is concave up to the first conjugate point. For $\mathbb{H}^n$ this fails, since $\sinh$ is convex. After the first conjugate point the statement can lose its meaning, because $\theta$ can be negative.

::: example ex:jac-product-density (Rays in $S^2 \times \mathbb{R}$)
Let $\gamma' = s \, e + c \, \partial_z$ with a unit vector $e$ tangent to $S^2$, $s > 0$ and $s^2 + c^2 = 1$. Let $E_1 \perp e$ be tangent to $S^2$, and $E_2 = c \, e - s \, \partial_z$. By @eq:rcur-product $R_\gamma E_1 = s^2 E_1$ and $R_\gamma E_2 = 0$. So the Jacobi fields are $\frac{\sin st}{s} E_1$ and $t E_2$, and
$$ \theta(t) = \frac{t \sin st}{s} , \qquad \operatorname{Ric}(\gamma', \gamma') = s^2 . $$ {#eq:jac-product-density}
The first conjugate point is at $t = \frac{\pi}{s}$. Up to this point $\varphi = \theta^{1/2}$ is concave, and it lies below the solution $\mathrm{sn}_{s^2/2}$ of the equation with equality (@fig:jac-density).
:::

::: figure fig:jac-density {fig=g8-jac-density width=1.0}
The function $\theta^{1/2}$ along rays of $S^2 \times \mathbb{R}$, for (a) $s = 1$ and (b) $s = \frac{1}{2}$, up to the first conjugate point $\frac{\pi}{s}$. It is concave. The dashed curve is $\mathrm{sn}_{s^2/2}$, the solution with equality in @eq:jac-density-inequality.
:::

::: check chk:jac-volume
1. Compute $U$ and $\theta$ on a sphere of radius $a$ in dimension $n$.
2. Let $\operatorname{Ric} \ge 0$. Show that $\theta(t) \le t^{n-1}$ up to the first conjugate point.
3. Where does the proof of @eq:jac-density-inequality use that $U$ is symmetric?
:::
