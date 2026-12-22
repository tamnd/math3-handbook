---
title: Two derivatives from one equation
---

## The identity and what is missing

For a function $u \in C_c^\infty(\mathbb{R}^n)$ two integrations by parts move the derivatives:
$$ \int \partial_{ij} u \, \partial_{ij} u \, dx = -\int \partial_{j} u \, \partial_{iij} u \, dx = \int \partial_{jj} u \, \partial_{ii} u \, dx . $$
The sum over $i$ and $j$ is
$$ \int |D^2 u|^2 \, dx = \int (\Delta u)^2 \, dx . $$ {#eq:edq-identity}
@lem:ewk-hessian extends this to all $u \in H_0^2(U)$. @fig:edq-opening shows an example. Now let $u$ be a weak solution of $-\Delta u = f$ with $f \in L^2(U)$. We would like to read @eq:edq-identity from right to left and conclude $D^2 u \in L^2$. Three things are missing.

1. *The derivatives.* The identity holds for functions that have second derivatives. Our $u$ has only one. We must prove that the second derivatives exist, and a formula that contains them cannot prove this.
2. *The compact support.* A solution does not vanish near $\partial U$. We must cut it off, and the cutoff produces new terms with $u$ and $\nabla u$.
3. *The boundary.* Up to $\partial U$ we cannot cut off at all. There the shape of the boundary decides.

@sec:edq-quotients, @sec:edq-caccioppoli and @sec:edq-boundary answer these points in this order.

## In one variable

In dimension $1$ the equation itself contains the only second derivative. Let $-u'' = f$ in the weak sense on $(0, 1)$ with $f \in L^2$. This says that $-f$ is the weak derivative of $u'$, so $u \in H^2(0, 1)$. With a coefficient there is already something to see.

::: example ex:edq-jump (A coefficient that jumps)
The temperature $u$ of @ex:ewk-wall solves $-(A u')' = 0$ on $(0, 1)$, with $A = 1$ on the left half and $A = 4$ on the right half. The flux $A u' = -1.6$ is constant, hence as smooth as possible. But $u'$ jumps from $-1.6$ to $-0.4$ at $x = \frac12$. A function with a jump has no weak derivative in $L^2$, so $u \notin H^2$.

In general $u' = \frac{q}{A}$ with a constant $q$. So $u' \in H^1(0, 1)$ if $A$ is Lipschitz, since then $\frac1A$ is Lipschitz too (@prop:esb-lipschitz). The derivative of $u$ is as smooth as $A$ and not smoother.
:::

So a condition on the coefficients is necessary. The theorem of @sec:edq-interior asks for Lipschitz coefficients. Chapters 6, 7 and 9 ask for less and get less: for Hölder continuous $A$ the gradient is Hölder continuous, and for measurable $A$ the function $u$ is Hölder continuous.

## The plan of the proof

Suppose for a moment that $u$ is smooth, and let $\zeta$ be a cutoff function. Put $v = -\partial_k (\zeta^2 \partial_k u)$ into the weak equation $\int \nabla u \cdot \nabla v \, dx = \int f v \, dx$, and move $\partial_k$ to the other factor. The left side becomes
$$ \int \nabla \partial_k u \cdot \nabla (\zeta^2 \partial_k u) \, dx = \int \zeta^2 |\nabla \partial_k u|^2 \, dx + 2 \int \zeta \, \partial_k u \, \nabla \partial_k u \cdot \nabla \zeta \, dx . $$
The first term on the right is what we want. The second one contains the second derivatives only to the first power, so a small part of the first term absorbs it. This is the whole computation.

For a weak solution this $v$ is not allowed, because it contains two derivatives of $u$ and must have one more. The way out is to replace $\partial_k$ by the difference quotient with a step $h$. Then $v$ is a sum of shifted copies of $u$ with smooth factors, and it is as good as $u$. The computation stays the same, and the bound does not depend on $h$.

::: check chk:edq-opening
1. For $u = x^2 - y^2$ we have $\Delta u = 0$ and $|D^2 u|^2 = 8$. Why does this not contradict @eq:edq-identity?
2. Compute both sides of @eq:edq-identity for $u = \sin x \, \sin 2y$ on the square $(0, 2\pi)^2$. Why does the identity hold, although $u$ has no compact support?
3. Let $A(x) = 1 + \sqrt{|x|}$ on $(-1, 1)$ and $(A u')' = 0$ with $u' \ne 0$. Is $u \in H^2(-1, 1)$?
:::
