---
title: Nonlinear problems
---

For a nonlinear equation the alternative has no analogue, and @fig:bvp-opening showed a problem with two solutions. The Green's function still turns the problem into a fixed point equation. On a short interval the fixed point map is a contraction, and the solution is unique.

## The integral equation

Consider
$$ y'' = f(t, y) , \qquad y(a) = \alpha , \qquad y(b) = \beta , $$ {#eq:bvp-nonlinear}
with $f$ continuous on $[a, b] \times \mathbb{R}$. Let $\ell(t) = \alpha + \frac{t - a}{b - a} (\beta - \alpha)$ be the line through the two end points, and let $G_0$ be the Green's function of $-y''$ on $[a, b]$ from @ex:bvp-green-tent. For a continuous function $y$ define
$$ (T y)(t) = \ell(t) - \int_a^b G_0(t, s) \, f\big( s, y(s) \big) \, ds . $$ {#eq:bvp-fixed-point}

The problem @eq:bvp-nonlinear is equivalent to $T y = y$ for $y \in C[a, b]$. If $y$ is a solution, then $y - \ell$ solves $-(y - \ell)'' = -f(t, y)$ with zero end values, and @thm:bvp-green with the continuous right side $-f(t, y(t))$ gives $y - \ell = -\int G_0 f(s, y(s)) \, ds$. Conversely, if $y = T y$ with $y$ continuous, then $g(s) = f(s, y(s))$ is continuous, and @thm:bvp-green shows that $T y$ is of class $C^2$ with $(T y)'' = f(t, y)$ and the end values $\alpha$ and $\beta$. This is an integral equation of Hammerstein's kind, nonlinear in $y$, with the kernel $G_0$.

::: theorem thm:bvp-nonlinear (Unique solutions on short intervals)
Let $f$ be continuous on $[a, b] \times \mathbb{R}$ and Lipschitz in $y$ with the constant $L$:
$$ |f(t, y) - f(t, z)| \le L |y - z| \qquad \text{for all } t, y, z . $$
If
$$ \kappa = \frac{L (b - a)^2}{8} < 1 , $$ {#eq:bvp-contraction-condition}
then for all $\alpha$, $\beta$ the problem @eq:bvp-nonlinear has exactly one solution $y$. For each $y_0 \in C[a, b]$ the iterates $y_{k+1} = T y_k$ converge uniformly to $y$, with
$$ \lVert y_k - y \rVert_\infty \le \frac{\kappa^k}{1 - \kappa} \lVert y_1 - y_0 \rVert_\infty . $$
:::

::: proof
The space $C[a, b]$ with the norm $\lVert y \rVert_\infty = \max |y|$ is complete, and $T$ maps it to itself. For $y, z \in C[a, b]$ and each $t$, since $G_0 \ge 0$,
$$ |T y(t) - T z(t)| \le \int_a^b G_0(t, s) \, L \, |y(s) - z(s)| \, ds \le L \lVert y - z \rVert_\infty \int_a^b G_0(t, s) \, ds . $$
By @ex:bvp-green-tent the last integral is $\frac12 (t - a)(b - t)$, whose largest value is $\frac18 (b - a)^2$ at the midpoint. So $\lVert T y - T z \rVert_\infty \le \kappa \lVert y - z \rVert_\infty$, and $T$ is a [[metric-contraction]] with the constant $\kappa < 1$. By @thm:cmap-banach, the fixed point theorem of Banach, $T$ has exactly one fixed point, the iterates converge to it, and the error bound holds. By the equivalence above, the fixed points of $T$ are the solutions of @eq:bvp-nonlinear.
:::

The theorem has the same structure as the theorem of Picard and Lindelöf, @thm:exu-picard-lindelof: a Lipschitz condition, an integral operator and a contraction. There the integral operator was a Volterra operator, and a short interval or a weighted norm made it a contraction for every $L$. Here the operator has the kernel $G_0$ over the whole interval, and the condition on $L (b - a)^2$ cannot be dropped.

## The pendulum with fixed ends

A pendulum has the angle $\theta(t)$ from the lowest position, and in suitable units $\theta'' = -\sin \theta$. Instead of the starting angle and speed, fix the angle at two times: $\theta(0) = 0$ and $\theta(b) = 1$. The function $f = -\sin\theta$ has the Lipschitz constant $L = 1$.

::: example ex:bvp-pendulum (One solution and three)
For $b = 2$ the constant in @eq:bvp-contraction-condition is $\kappa = \frac{4}{8} = \frac12$, and @thm:bvp-nonlinear gives exactly one solution. Shooting, as in @sec:bvp-numerics, finds its initial speed $\theta'(0) = 0.996148$. For $b = 6$ the constant is $\kappa = 4.5$, and the theorem says nothing. A scan of the initial speeds finds three solutions, with $\theta'(0) = 1.975844$, $-1.188247$ and $-1.925728$. The first swings out to $\theta = 2.830$ and comes back to $1$. The second swings to $-1.272$, then to $1.272$, and ends at $1$. The third swings to $-2.595$ and turns back. @fig:bvp-pendulum shows the solutions for both values of $b$.
:::

::: figure fig:bvp-pendulum {fig=n4-bvp-pendulum width=1.0}
The pendulum $\theta'' = -\sin\theta$ with $\theta(0) = 0$ and $\theta(b) = 1$. (a) For $b = 2$ there is exactly one solution, as @thm:bvp-nonlinear predicts. (b) For $b = 6$ there are three solutions, with the initial speeds $\theta'(0) = 1.976$ (solid), $-1.188$ (dashed) and $-1.926$ (dotted).
:::

The condition $b < \sqrt{8} \approx 2.83$ is sufficient, not necessary. With zero end values, $\theta(0) = \theta(b) = 0$, the pendulum has the solution $\theta = 0$, and a second solution exists when half a period of a swing fits into $[0, b]$. The period of a small swing is $2\pi$, and it grows with the size of the swing, so nonzero solutions with zero end values exist exactly for $b > \pi$. For $\sqrt 8 \le b \le \pi$ the theorem does not decide.

## Monotone right sides and Bratu's problem

A second way to uniqueness uses the sign of $\partial f / \partial y$ instead of its size. If $f(t, y)$ is nondecreasing in $y$, then two solutions $y$, $z$ of @eq:bvp-nonlinear have a difference $e = y - z$ with $e(a) = e(b) = 0$ and $e'' = f(t, y) - f(t, z)$, which has the sign of $e$. Where $e > 0$ the function $e$ is convex, so it cannot have a positive maximum, and in the same way it cannot have a negative minimum. So $e = 0$, on every interval and for every Lipschitz constant (@exr:bvp-monotone). The equation $y'' = \frac32 y^2$ of @fig:bvp-opening has $\partial f / \partial y = 3y$, which is negative where $y < 0$. The second solution there passes through this region, and the first does not.

Bratu studied in 1914 the problem
$$ u'' + \lambda e^u = 0 , \qquad u(0) = u(1) = 0 , $$ {#eq:bvp-bratu}
with a parameter $\lambda > 0$ [@bratu1914]. Here $f = -\lambda e^u$ is decreasing in $u$, and it has no global Lipschitz constant, so neither argument applies. The problem has the explicit solutions
$$ u(t) = -2 \ln \frac{\cosh\big( (t - \frac12) \frac{\theta}{2} \big)}{\cosh \frac{\theta}{4}} , \qquad \theta = \sqrt{2\lambda} \, \cosh \frac{\theta}{4} , $$ {#eq:bvp-bratu-solution}
one for each root $\theta > 0$ of the second equation. The line $\theta / \sqrt{2\lambda}$ and the curve $\cosh(\theta / 4)$ meet twice for small $\lambda$, touch at a critical value $\lambda_c$, and do not meet for $\lambda > \lambda_c$. So there are two solutions for $\lambda < \lambda_c$, one for $\lambda = \lambda_c$ and none for $\lambda > \lambda_c$.

| $\lambda$ | $\theta$ | $u(\frac12)$ | second $\theta$ | second $u(\frac12)$ |
| --- | --- | --- | --- | --- |
| $1$ | $1.51716$ | $0.14054$ | $10.93870$ | $4.09147$ |
| $2$ | $2.35755$ | $0.32895$ | $8.50720$ | $2.89553$ |
| $3$ | $3.37351$ | $0.64015$ | $6.57657$ | $1.97527$ |

The critical value is $\lambda_c = 3.513831$, with $\theta_c = 4.798715$. Bratu wrote it as $\lambda_c = 1.8745^2$ for the interval $[0, 1]$ (@exr:bvp-bratu-paper). The upper solutions are large and unstable as states of the physical system, a combustion model in which $u$ is a temperature and $e^u$ the rate of a reaction.

::: check chk:bvp-nonlinear
1. Show that $y'' = \frac12 \sin y + t$ on $[0, 1]$ has exactly one solution for all end values, and find $\kappa$.
2. For which $b$ does @thm:bvp-nonlinear apply to $y'' = 2 \arctan y$ on $[0, b]$? Does the monotone argument give more?
3. For $y'' = y^2$ on $[0, 1]$ with $y(0) = y(1) = 0$, compute $T y_0$ for $y_0 = 1$.
:::
