---
title: Bernstein's method
---

## An equation for the square of the gradient

A maximum principle for $u$ bounds $u$. Can it bound $\nabla u$ too? Bernstein's idea was to find an inequality for the function $P = |\nabla u|^2$ itself. For $u$ of class $C^3$
$$ \Delta |\nabla u|^2 = 2 |D^2 u|^2 + 2 \nabla u \cdot \nabla (\Delta u) , \qquad |D^2 u|^2 = \sum_{i,j} (\partial_{ij} u)^2 . $$ {#eq:emx-bochner}
This is the product rule: $\partial_{ii} (\partial_j u)^2 = 2 (\partial_{ij} u)^2 + 2 \, \partial_j u \, \partial_{iij} u$. If $u$ is harmonic, then $\Delta P \ge 0$. So $|\nabla u|$ takes its maximum on the boundary. The good term $2 |D^2 u|^2$ is still unused. It pays for a cutoff function, and then no information at the boundary is needed.

::: proposition prop:emx-bernstein (Interior gradient bound)
Let $f$ be of class $C^1$ on $\mathbb{R}$, and let $u$ be of class $C^3$ in the ball $B = B_R(y)$ with $-\Delta u = f(u)$ and $|u| \le M$ there. Let $F$ be the maximum of $|f|$ and $G$ the maximum of $f'_+$ on $[-M, M]$. Then
$$ |\nabla u(y)|^2 \le \Big( G + \frac{2n + 16}{R^2} \Big) \Big( M^2 + \frac{R^2}{n} \, M F \Big) . $$ {#eq:emx-bernstein}
:::

::: proof
We take $y = 0$. It is enough to prove the bound for each smaller radius and to let the radius go to $R$. So let $u$ be of class $C^3$ on $\bar B$. Let $\zeta = 1 - |x|^2 / R^2$, $P = |\nabla u|^2$ and
$$ z = \zeta^2 P + \lambda u^2 , \qquad \lambda = G + \frac{2n + 16}{R^2} . $$ {#eq:emx-bernstein-function}

*The first part.* From @eq:emx-bochner and $\nabla (\Delta u) = -f'(u) \nabla u$ we get $\Delta P \ge 2 |D^2 u|^2 - 2 G P$. Further $\nabla P = 2 D^2 u \, \nabla u$, so
$$ 2 \nabla (\zeta^2) \cdot \nabla P \ge -8 \zeta \, |\nabla \zeta| \, |D^2 u| \, |\nabla u| \ge -2 \zeta^2 |D^2 u|^2 - 8 |\nabla \zeta|^2 P . $$
We have $|\nabla \zeta|^2 = 4 |x|^2 / R^4 \le 4 / R^2$, and $\Delta (\zeta^2) = 2 \zeta \Delta \zeta + 2 |\nabla \zeta|^2 \ge -4n / R^2$. Together
$$ \Delta (\zeta^2 P) = \zeta^2 \Delta P + 2 \nabla (\zeta^2) \cdot \nabla P + P \, \Delta (\zeta^2) \ge -\Big( 2G + \frac{4n + 32}{R^2} \Big) P = -2 \lambda P . $$

*The second part.* $\Delta (u^2) = 2 |\nabla u|^2 + 2 u \Delta u = 2P - 2 u f(u) \ge 2P - 2MF$. So $\Delta z \ge -2 \lambda M F$, and the unknown $P$ has canceled.

*Comparison.* The function $z + \frac{\lambda M F}{n} |x|^2$ has a Laplacian that is not negative. By @thm:emx-weak its value at $0$ is at most its maximum on $\partial B$, where $\zeta = 0$. So
$$ |\nabla u(0)|^2 \le z(0) \le \lambda M^2 + \frac{\lambda M F}{n} R^2 . $$
:::

Both sides of @eq:emx-bernstein change in the same way if $u(x)$ is replaced by $u(rx)$: then $R$ becomes $R/r$, and $f$, $F$ and $G$ get the factor $r^2$. For $f = 0$ the bound is $|\nabla u(y)| \le \sqrt{2n + 16} \, \frac MR$. The mean value property gave $\frac nR M$ in @prop:plp-gradient. For $n \ge 6$ the new constant is smaller, although the proof knows nothing about means.

This is an a priori bound: it assumes that $u$ has three derivatives, and they do not appear in the bound. For $f$ of class $C^\infty$ all bounded solutions are smooth. Chapter 6 shows this with Schauder's estimates.

This use of a function of $\nabla u$ in the maximum principle is **Bernstein's gradient method**. The choice $\zeta^2 P + \lambda u^2$ is typical. The derivative of highest order enters with a good sign, the cutoff costs a multiple of $P$, and $\lambda u^2$ repays it.

::: example ex:emx-front (A bound on the whole space)
Let $u$ be a solution of $-\Delta u = u - u^3$ on $\mathbb{R}^2$ of class $C^3$ with $|u| \le 1$. We use the proposition with $M = 1$. The maximum of $|s - s^3|$ on $[-1, 1]$ is $F = \frac{2}{3 \sqrt 3} = 0.3849$, and $G = 1$. In each ball
$$ |\nabla u(y)|^2 \le \Big( 1 + \frac{20}{R^2} \Big) \Big( 1 + \frac{F}{2} R^2 \Big) . $$
The right side is smallest for $R^2 = \sqrt{40 / F} = 10.19$, and there it is $8.77$. So $|\nabla u| \le 2.97$ on the whole plane, for every solution. The solution $u = \tanh (x_1 / \sqrt 2)$ has the largest gradient $\frac{1}{\sqrt 2} = 0.707$. The constant is not sharp, but the bound does not depend on the solution.
:::

::: check chk:emx-bernstein
1. Let $u$ be harmonic on $\mathbb{R}^n$ and bounded. What does @eq:emx-bernstein give for $R \to \infty$?
2. Let $f' \le 0$, and let $u$ be of class $C^3$ on $\bar U$ with $-\Delta u = f(u)$ in a bounded $U$. Show that $|\nabla u|$ takes its maximum over $\bar U$ on $\partial U$.
3. Where does the proof fail for $-\operatorname{div}(A \nabla u) = 0$ if $A$ is only bounded?
:::
