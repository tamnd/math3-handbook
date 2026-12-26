---
title: "The product rule"
---

For two sequences of numbers $x_k$ and $y_k$, the change of the product over one step is
$$ x_{k+1} y_{k+1} - x_k y_k = x_k \, \Delta_k y + y_k \, \Delta_k x + \Delta_k x \, \Delta_k y , $$
with $\Delta_k x = x_{k+1} - x_k$. @fig:itof-product draws the three terms as parts of a rectangle. For paths of finite variation the corner term $\Delta_k x \, \Delta_k y$ adds up to $0$ in the limit, and the sum of the identity over $k$ becomes integration by parts (@thm:bv-parts). For semimartingales the corner terms add up to the covariation.

::: figure fig:itof-product {fig=p6-itof-product width=0.6}
The change of $xy$ over one step. The rectangle with the sides $x_k$ and $y_k$ grows to the one with the sides $x_{k+1}$ and $y_{k+1}$. The added area is the strip $x_k \, \Delta_k y$, the strip $y_k \, \Delta_k x$, and the corner $\Delta_k x \, \Delta_k y$.
:::

::: theorem thm:itof-product (Itô's product rule)
Let $X$ and $Y$ be continuous semimartingales. Then, almost surely, for all $t \ge 0$,
$$ X_t Y_t = X_0 Y_0 + \int_0^t X_s \, dY_s + \int_0^t Y_s \, dX_s + \langle X, Y \rangle_t . $$ {#eq:itof-product}
:::

::: proof
Fix $t$ and take partitions $0 = t_0 < \dots < t_n = t$ of $[0, t]$ whose mesh tends to $0$. Sum the identity above with $x_k = X_{t_k}$ and $y_k = Y_{t_k}$:
$$ X_t Y_t - X_0 Y_0 = \sum_k X_{t_k} (Y_{t_{k+1}} - Y_{t_k}) + \sum_k Y_{t_k} (X_{t_{k+1}} - X_{t_k}) + \sum_k (X_{t_{k+1}} - X_{t_k})(Y_{t_{k+1}} - Y_{t_k}) . $$
$X$ and $Y$ are continuous and adapted, so by @prop:itoi-riemann the first two sums tend in probability to $\int_0^t X \, dY$ and $\int_0^t Y \, dX$. The last sum tends to $\langle X, Y \rangle_t$ in probability by @thm:qvs-semimartingale-bracket. A limit in probability is unique up to a null set, so @eq:itof-product holds almost surely for this $t$. It then holds for all rational $t$ at once, almost surely, and both sides are continuous in $t$, so it holds for all $t$.
:::

This is the **Itô product rule**. It is often written in differentials, $d(XY) = X \, dY + Y \, dX + d\langle X, Y \rangle$, where $d\langle X, Y \rangle = dX \, dY$ is the product of the two increments. If one of the two processes has finite variation, then $\langle X, Y \rangle = 0$ and the rule is the one of ordinary calculus. With $Y = X$ it is @eq:itoi-square. Conversely, @eq:itof-product follows from @eq:itoi-square by polarization: apply @eq:itoi-square to $X + Y$ and to $X - Y$, subtract, and divide by $4$, using @eq:qvs-polarization for the brackets.

The product rule also gives the decomposition of $XY$. If $X = X_0 + M + A$ and $Y = Y_0 + N + C$, then the martingale part of $XY$ is $\int X \, dN + \int Y \, dM$, and its part of finite variation is $\int X \, dC + \int Y \, dA + \langle M, N \rangle$. So the product of two continuous local martingales is a local martingale exactly when their covariation vanishes.

::: example ex:itof-correlated (Two correlated Brownian motions)
Let $B^1$ and $B^2$ be independent Brownian motions for the filtration, let $-1 \le \rho \le 1$, and put $W = \rho B^1 + \sqrt{1 - \rho^2} \, B^2$, a Brownian motion with $\langle B^1, W \rangle_t = \rho t$ (@ex:qvs-correlated). By @thm:itof-product,
$$ B^1_t W_t = \int_0^t B^1_s \, dW_s + \int_0^t W_s \, dB^1_s + \rho t . $$
Both integrands are in $L^2$ of the integrators on $[0, t]$, since $\mathbb{E} \int_0^t (B^1_s)^2 \, ds = t^2/2$, so the two integrals are martingales on $[0, t]$ with the mean $0$ (@thm:itoi-integral), and $\mathbb{E} [B^1_t W_t] = \rho t$. This is the covariance of the two coordinates, found without their joint law. For $\rho = 0$ the product $B^1 B^2$ is a martingale.
:::

The time $t$ is a process of finite variation, so the rule gives $t B_t = \int_0^t s \, dB_s + \int_0^t B_s \, ds$, as for a smooth function; @exr:itof-tb asks for the details. The rule for two independent Brownian motions is @exr:itof-independent.

::: check chk:itof-product
1. Write $d(B_t^2 \, e^{t})$ by the product rule, using $d(B_t^2) = 2 B_t \, dB_t + dt$.
2. For a continuous local martingale $M$ and a process $A$ of finite variation, what is $\langle M, A \rangle$, and what does the product rule say about $MA$?
:::
