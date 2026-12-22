---
title: The gradient inside
---

## A solution and its translate

Move the graph of $u$ by a vector $\tau$, and compare it with the old graph over the points that belong to both domains. This idea replaces the derivative of the equation (@fig:eql-translate).

::: figure fig:eql-translate {fig=n11-eql-translate width=0.95}
A solution and its translate. (a) The disc $U$, the moved disc $U - \tau$ and their common part $V$. Each point of $\partial V$ lies on $\partial U$ or has $z + \tau \in \partial U$. (b) The profiles of $u(z)$ and $u(z + \tau)$ over the common part. The difference is largest at the boundary of $V$.
:::

::: proposition prop:eql-gradient-maximum (The largest slope is at the boundary)
Let $u \in C^2(U) \cap C(\bar U)$ with $Qu = 0$ in $U$, and let
$$ |u(x) - u(x_0)| \le K \, |x - x_0| \qquad \text{for all } x \in \bar U , \ x_0 \in \partial U . $$
Then $|u(x) - u(y)| \le K |x - y|$ for all $x, y \in \bar U$. In particular $|\nabla u| \le K$ in $U$.
:::

::: proof
Let $x, y \in U$ and $\tau = y - x \ne 0$. The set $V = \{ z \in U : z + \tau \in U \}$ is open, and $x \in V$. The function $u_\tau(z) = u(z + \tau)$ solves $Q u_\tau = 0$ in $V$, and so does $u + K |\tau|$. Both are continuous on $\bar V$. Let $z \in \partial V$. Then $z$ and $z + \tau$ are in $\bar U$. They are not both in $U$, because then $z$ would be in the open set $V$. So one of them is on $\partial U$, and by assumption
$$ u_\tau(z) = u(z + \tau) \le u(z) + K |\tau| \qquad \text{for } z \in \partial V . $$
By @thm:eql-comparison the inequality holds in $V$. For $z = x$ this is $u(y) \le u(x) + K |x - y|$. We exchange $x$ and $y$ and get the claim in $U$. By continuity it holds in $\bar U$.
:::

The proof uses only that $Q$ has no $x$ in its coefficients, so that translates of solutions are solutions, and that constants can be added. The convexity of $U$ plays no role here.

::: corollary cor:eql-gradient-bound (The gradient bound)
Let $U$ be uniformly convex with the radius $R$, let $g \in C^2(\bar U)$, and let $K$ be the number @eq:eql-slope-constant. If $u \in C^2(U) \cap C(\bar U)$ solves $Qu = 0$ in $U$ and $u = g$ on $\partial U$, then $|\nabla u| \le K$ in $U$.
:::

::: proof
Combine @lem:eql-bounded-slope, @prop:eql-boundary-gradient and @prop:eql-gradient-maximum.
:::

So steps 2 and 3 of the plan are done. The number $K$ depends on $U$ and $g$ only, and the equation does not enter. It is the same for the minimal surface equation and for $\Delta u = 0$.

::: example ex:eql-films-bound (Slopes over the disc)
Let $U$ be the unit disc and $g = x_1^2$. By @ex:eql-disc-slope each solution of each equation $Qu = 0$ with these boundary values has $|\nabla u| \le 2$. For $Q = -\Delta$ the solution is $u = \frac12 (1 + x_1^2 - x_2^2)$ with $|\nabla u| = |x|$. The largest slope is $1$, so the bound by planes is safe but not sharp. For the film we do not know a formula. But we know that the matrix in @eq:eql-minimal-surface-open has eigenvalues between $\frac15$ and $1$ on this film.
:::

## Bounds that see less

The bound $K$ needs all of $\partial U$ and smooth data. For the minimal surface equation more is true: the slope at a point has a bound that uses only $u$. If $u > 0$ solves the equation in the ball $B_R \subset \mathbb{R}^n$, then
$$ |\nabla u(0)| \le C_1 \, e^{C_2 u(0)^2 / R^2} $$ {#eq:eql-interior-bound}
with constants that depend only on $n$. In two variables a bound of this kind goes back to Finn [@finn1954]. Bombieri, De Giorgi and Miranda proved an interior bound for all $n$ [@bombieridegiorgimiranda1969], and Korevaar found a proof that needs only the maximum principle [@korevaar1986]. @exr:eql-interior-bound leads through it. With such a bound one can solve the Dirichlet problem for boundary values that are only continuous. For harmonic functions $u > 0$ the bound is $|\nabla u(0)| \le \frac nR \, u(0)$, with no exponential function.

::: check chk:eql-interior-gradient
1. In the proof of @prop:eql-gradient-maximum, why is $V$ not empty?
2. Where would the proof fail for $- \sum a_{ij}(x, \nabla u) \, \partial_{ij} u = 0$?
3. Let $U$ be the unit ball and $g = \frac12 |x|^2 + x_1$. Find $K$ from @eq:eql-slope-constant. What is the true solution for $Q = -\Delta$, and its slope?
4. Is @prop:eql-gradient-maximum true for the equation $Qu + u = 0$?
:::
