---
title: No integration by parts
---

## An equation without a weak form

Consider
$$ -\sum_{i,j=1}^n a_{ij}(x) \, \partial_{ij} u = f . $$ {#eq:eks-equation}
If the $a_{ij}$ have bounded derivatives, we can write it as $-\operatorname{div}(A \nabla u) + b \cdot \nabla u = f$ with $b_j = \sum_i \partial_i a_{ij}$, and Chapter 3 applies. If the $a_{ij}$ are only measurable, there is no such $b$. We cannot move a derivative from $u$ to a test function, because it would also fall on $a_{ij}$. So @eq:eks-equation has no weak form, and $u$ must have second derivatives.

A strong solution of Chapter 7 has them: it is in $W^{2,p}_{\mathrm{loc}}(U)$ for some $p$, and the equation holds almost everywhere. For continuous $A$ the estimates of that chapter hold for all $p$ with $1 < p < \infty$. Is the choice of $p$ then only a matter of taste? It is not, and @pit:ecz-discontinuous has already shown the reason. We look at this example again, with numbers.

::: proposition prop:eks-nonuniqueness (Two solutions)
Let $n \ge 2$, $b > n - 2$, $\gamma = 1 - \frac{n-1}{1+b}$ and
$$ A(x) = I + b \, \frac{x \otimes x}{|x|^2} \qquad (x \ne 0) . $$ {#eq:eks-radial-matrix}
Then $0 < \gamma < 1$, and $A$ has the eigenvalue $1 + b$ in the direction of $x$ and the eigenvalue $1$ in all directions orthogonal to $x$. The function $u(x) = |x|^\gamma - 1$ satisfies $A : D^2 u = 0$ in $B_1$ except at $0$, and $u = 0$ on $\partial B_1$. It is in $W^{2,p}(B_1)$ if and only if $p < \frac{n}{2 - \gamma}$.
:::

The second derivatives of $|x|^\gamma$ are $\gamma (\gamma - 1) |x|^{\gamma - 2}$ along the ray and $\gamma |x|^{\gamma - 2}$ across it. So $A : D^2 u = \gamma \, |x|^{\gamma - 2} \big( (1 + b)(\gamma - 1) + n - 1 \big)$, and the bracket is $0$ by the choice of $\gamma$. The rest of the check is @exr:eks-nonuniqueness.

::: pitfall pit:eks-almost-everywhere (An equation almost everywhere is not enough)
For $1 \le p < \frac{n}{2-\gamma}$ the Dirichlet problem $A : D^2 u = 0$ in $B_1$, $u = 0$ on $\partial B_1$ has two solutions in $W^{2,p}(B_1)$, and all multiples of $|x|^\gamma - 1$ are solutions too. The coefficients are bounded and jump at one point only. The function $u$ is continuous on $\bar B_1$. It even has a strict minimum inside, so no maximum principle holds for it.
:::

::: example ex:eks-numbers (Numbers in dimension 3)
Let $n = 3$. For $b = 4$ we get $\gamma = 1 - \frac25 = 0.6$, and $u = |x|^{0.6} - 1$ is in $W^{2,p}(B_1)$ exactly for $p < \frac{3}{1.4} = 2.1429$. For $b = 9$ the numbers are $\gamma = 0.8$ and $p < 2.5$, and for $b = 2$ they are $\gamma = \frac13$ and $p < 1.8$. In general the limit is $\frac{3(1+b)}{3+b}$. It increases with $b$, and it stays below $3$ (@fig:eks-exponent).
:::

::: figure fig:eks-exponent {fig=n11-eks-exponent width=0.8}
The limit $\frac{n}{2 - \gamma} = \frac{3(1+b)}{3+b}$ of @prop:eks-nonuniqueness against $b$ in dimension $n = 3$. For $p$ in the shaded region below the curve the function $|x|^\gamma - 1$ is a second solution in $W^{2,p}(B_1)$. The dashed line is $p = n$.
:::

## The exponent $n$

Since $\gamma < 1$, the limit $\frac{n}{2 - \gamma}$ is always smaller than $n$, and it tends to $n$ as $b \to \infty$. So for each $p < n$ there is a matrix for which uniqueness fails in $W^{2,p}$. The example says nothing about $p = n$. In fact uniqueness holds there for every bounded measurable $A$ (@cor:eks-uniqueness). So $n$ is a sharp limit: for $p \ge n$ the solution is unique, and for $p < n$ it may not be.

Where does $n$ come from? The determinant of $D^2 u$ is a sum of products of $n$ second derivatives, so it is integrable if $u \in W^{2,n}$. And the determinant is a volume: it says how much the map $x \mapsto \nabla u(x)$ stretches. The next section uses this.

In dimension $n = 1$ there is no example. The equation is $-a u'' = f$, and it is the same as $-u'' = f / a$. The ellipticity makes division by $a$ harmless.

::: check chk:eks-opening
1. Let $n = 2$. For which $b$ does @prop:eks-nonuniqueness give a second solution, and what is the limit for $p$ if $b = 1$?
2. Why does @cor:emx-comparison not contradict @prop:eks-nonuniqueness?
3. For which $b$ is the matrix @eq:eks-radial-matrix continuous at $0$, after a suitable choice of $A(0)$?
:::
