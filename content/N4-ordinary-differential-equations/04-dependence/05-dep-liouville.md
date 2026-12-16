---
title: Liouville's formula
---

The derivative $D\varphi_t(\boldsymbol{\xi})$ of a flow is a matrix, and its determinant tells how the time-$t$ map changes volumes near $\boldsymbol{\xi}$. We do not need the whole matrix to find this number. Its determinant satisfies a linear equation of the first order, and the coefficient is the divergence of the field. The pendulum of @ex:dep-variational-pendulum had $\det X(1.5) = 1$, and the formula of this section explains it.

## The determinant of a solution of a linear system

We start with a fact about linear systems that Chapter 5 uses again. Let $A(t)$ be a continuous $n \times n$ matrix function on an interval $J$. Recall that the trace $\operatorname{tr} B$ of a square matrix is the sum of its diagonal entries.

::: lemma lem:dep-det (The determinant of a solution)
Let $X \colon J \to \mathbb{R}^{n \times n}$ solve $X' = A(t) X$. Then
$$ \frac{d}{dt} \det X(t) = \operatorname{tr} A(t) \, \det X(t) , \qquad \text{so} \qquad \det X(t) = \det X(t_0) \exp \int_{t_0}^t \operatorname{tr} A(s) \, ds . $$ {#eq:dep-det}
:::

::: proof
First we show that $\det(I + hB) = 1 + h \operatorname{tr} B + O(h^2)$ as $h \to 0$, for a fixed matrix $B$. The determinant is a sum of products of $n$ entries, one from each row and each column. The product of the diagonal entries is $\prod_i (1 + h b_{ii}) = 1 + h \sum_i b_{ii} + O(h^2)$. Each other product contains at least two entries off the diagonal, and each of these has the factor $h$, so it is $O(h^2)$.

Now fix $t$. Since $X$ is differentiable, $X(t + h) = X(t) + hA(t)X(t) + E(h)$ with $E(h)/h \to 0$, so $X(t + h) = \big(I + hA(t)\big) X(t) + E(h)$. The determinant is a polynomial in the entries, so it is differentiable, and
$$ \det X(t + h) = \det\big( (I + hA(t)) X(t) \big) + o(h) = \big( 1 + h \operatorname{tr} A(t) \big) \det X(t) + o(h) . $$
Subtract $\det X(t)$, divide by $h$ and let $h \to 0$. This is the first formula. The second is the solution of the linear equation $u' = \operatorname{tr} A(t)\, u$ for $u = \det X$.
:::

In particular $\det X(t)$ is either never $0$ or always $0$. A solution matrix that is invertible at one time is invertible at all times. For a constant matrix $A$ and $X(t) = e^{tA}$ the lemma gives
$$ \det e^{tA} = e^{t \operatorname{tr} A} . $$ {#eq:dep-det-exp}
For a diagonal matrix this is the rule $e^{a_1 t} \cdots e^{a_n t} = e^{(a_1 + \dots + a_n)t}$. For a general matrix it says that the product of the eigenvalues of $e^{tA}$ is the exponential of $t$ times their sum, which also follows from the Jordan form of Chapter 2.

## The formula for a flow

For a field $\mathbf{f} = (f_1, \dots, f_n)$ of class $C^1$ the trace of the Jacobian matrix is the [[divergence]]:
$$ \operatorname{div} \mathbf{f} = \operatorname{tr} D\mathbf{f} = \frac{\partial f_1}{\partial x_1} + \dots + \frac{\partial f_n}{\partial x_n} . $$
N2 defined it in the plane (@def:divergence-plane), and the formula is the same in $\mathbb{R}^n$.

::: theorem thm:dep-liouville (Liouville's formula)
Let $\mathbf{f}$ be of class $C^1$ on the open set $W \subseteq \mathbb{R}^n$, with the flow $\varphi$ on $\Omega$. Then for $(t, \boldsymbol{\xi}) \in \Omega$
$$ \det D\varphi_t(\boldsymbol{\xi}) = \exp \int_0^t \operatorname{div} \mathbf{f}\big( \varphi_s(\boldsymbol{\xi}) \big) \, ds . $$ {#eq:dep-liouville}
:::

::: proof
By @thm:dep-differentiable, $D\varphi_t(\boldsymbol{\xi}) = X(t)$, where $X$ solves the variational equation with $A(s) = D\mathbf{f}(\varphi_s(\boldsymbol{\xi}))$ and $X(0) = I$. Here $\operatorname{tr} A(s) = \operatorname{div} \mathbf{f}(\varphi_s(\boldsymbol{\xi}))$ and $\det X(0) = 1$. Apply @lem:dep-det.
:::

We call @eq:dep-liouville and @eq:dep-det **Liouville's formula**. For a system $\mathbf{x}' = \mathbf{f}(t, \mathbf{x})$ that depends on the time, the same proof gives $\det D_{\boldsymbol{\xi}} \mathbf{x}(t; \boldsymbol{\xi}) = \exp \int_{t_0}^t \operatorname{div}_{\mathbf{x}} \mathbf{f}(s, \mathbf{x}(s; \boldsymbol{\xi})) \, ds$, with the divergence in the variable $\mathbf{x}$.

The right side of @eq:dep-liouville is positive. So the derivative of each time-$t$ map has a positive determinant: a flow does not turn space over. This agrees with the fact that $\varphi_t$ is joined to the identity $\varphi_0$ by the maps $\varphi_s$, $0 \le s \le t$, along which the determinant can not pass through $0$.

## Volume

The Jacobian determinant of a map measures its change of volume (@thm:change-of-variables). With Liouville's formula this becomes a statement about the flow.

::: proposition prop:dep-volume (The volume of a moving region)
Let $\mathbf{f}$ be of class $C^1$ on $W$, let $t$ be a time, and let $D \subseteq W_t$ be compact and Jordan measurable. Then
$$ \operatorname{vol} \varphi_t(D) = \int_D \exp \Big( \int_0^t \operatorname{div} \mathbf{f}\big( \varphi_s(\boldsymbol{\xi}) \big) \, ds \Big) \, d\boldsymbol{\xi} . $$
In particular:

1. If $\operatorname{div} \mathbf{f} = 0$ on $W$, then $\operatorname{vol} \varphi_t(D) = \operatorname{vol} D$.
2. If $\operatorname{div} \mathbf{f} = c$ is constant, then $\operatorname{vol} \varphi_t(D) = e^{ct} \operatorname{vol} D$.
3. If $\operatorname{div} \mathbf{f} \le -c < 0$ on $W$, then $\operatorname{vol} \varphi_t(D) \le e^{-ct} \operatorname{vol} D$ for $t \ge 0$.
:::

::: proof
The time-$t$ map is a diffeomorphism of the open set $W_t$ onto $W_{-t}$ (@sec:dep-differentiable). @thm:change-of-variables with the function $1$ gives $\operatorname{vol} \varphi_t(D) = \int_D |\det D\varphi_t|$. Insert @eq:dep-liouville, which is positive. The three cases follow from the bounds for the integrand.
:::

The volume changes at the rate $\frac{d}{dt} \operatorname{vol} \varphi_t(D) = \int_{\varphi_t(D)} \operatorname{div} \mathbf{f}$, the integral of the divergence over the moving region. This is @exr:dep-volume-rate, and it fits the meaning of the divergence in N2 as the rate at which a field creates area per unit of area.

## Fields that keep volume

The pendulum $x' = v$, $v' = -\sin x$ has the divergence $\partial v/\partial x + \partial(-\sin x)/\partial v = 0$. So its flow keeps area, which explains $\det X(1.5) = 1$ in @ex:dep-variational-pendulum. The same holds for each system
$$ x' = \frac{\partial H}{\partial v}(x, v) , \qquad v' = -\frac{\partial H}{\partial x}(x, v) $$ {#eq:dep-hamilton-form}
with a function $H$ of class $C^2$, since its divergence is $\partial^2 H / \partial x \partial v - \partial^2 H / \partial v \partial x = 0$. The pendulum is of this form with $H = \tfrac12 v^2 - \cos x$, and so is each equation $x'' = g(x)$, with $H = \tfrac12 v^2 - G(x)$ and $G' = g$. A system of the form @eq:dep-hamilton-form is a Hamiltonian system, and Chapter 10 studies them. The function $H$ is a first integral (@def:exu-first-integral), so the orbits lie on its level curves, and the flow keeps area as well.

Friction removes the second property. The damped pendulum $x' = v$, $v' = -\sin x - cv$ has the divergence $-c$, and by @prop:dep-volume its flow multiplies areas by $e^{-ct}$. @fig:dep-liouville shows a disc of initial states moved by both flows. Without friction the disc is drawn out along the level curves of $H$, but its area stays the same. With $c = 0.4$ the disc shrinks, and its area falls by the factor $e^{-0.6} \approx 0.55$ in each step of $1.5$ time units.

::: figure fig:dep-liouville {fig=n4-dep-liouville width=0.85}
A disc of radius $0.4$ about $(0, 1.5)$ and its images under the flow at the times $1.5$, $3$ and $4.5$. The grey curves are level curves of $H = \tfrac12 v^2 - \cos x$. In the pendulum without friction the images are stretched, and each has the area $0.503$ of the disc. In the pendulum with friction $c = 0.4$ the areas are $0.276$, $0.151$ and $0.083$, which is $0.503 e^{-0.4t}$.
:::

A flow that keeps volume can not have an equilibrium that attracts all points of a ball around it, since a ball would then be carried into a smaller ball, with a smaller volume. A flow with negative divergence brings each bounded region to volume $0$ as $t \to \infty$. The Lorenz equations of @sec:dep-sensitive have the divergence $-41/3$, yet their solutions do not come together: a region becomes thin in some directions while it stretches in another.

::: example ex:dep-liouville-linear (A planar linear system)
For $\mathbf{x}' = A\mathbf{x}$ with $A = \begin{bmatrix} a & b \\ c & d \end{bmatrix}$ the divergence is $a + d = \operatorname{tr} A$. A saddle such as $x' = x$, $y' = -y$ keeps area, and a focus with $\operatorname{tr} A < 0$ shrinks areas by $e^{t \operatorname{tr} A}$.
:::

::: check chk:dep-liouville
1. Compute $\det e^{tA}$ for $A = \begin{bmatrix} 1 & 2 \\ 3 & -4 \end{bmatrix}$ without computing $e^{tA}$.
2. Does the flow of $x' = y$, $y' = x - x^3 - y$ keep area? Find the area of the image of the unit square at $t = 2$.
3. Why is $\det D\varphi_t(\boldsymbol{\xi})$ never negative?
:::
