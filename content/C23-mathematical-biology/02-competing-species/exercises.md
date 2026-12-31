---
title: Exercises
---

::: exercise exr:lvco-nullcline-case {level=1}
For each pair below, draw the lines $x + ay = 1$ and $y + bx = 1$ in the closed quadrant. Say which case of @thm:lvco-two-competitors applies, and where the solutions from positive starts go.

1. $(a, b) = (0.5, 2)$.
2. $(a, b) = (3, 0.25)$.
3. $(a, b) = (0.5, 0.5)$.
4. $(a, b) = (2, 1.5)$.
:::

::: exercise exr:lvco-inner-node {level=1}
Take @eq:lvco-competition with $a = b = 0.5$ and $\rho = 3$.

1. Find $E$, the trace and the determinant of $J$ at $E$, and the two eigenvalues.
2. For any $a, b < 1$ and $\rho > 0$, show that $(\operatorname{tr} J)^2 - 4 \det J = (x^* - \rho y^*)^2 + 4 \rho a b x^* y^*$. Deduce that $E$ is a node and never a focus.
:::

::: exercise exr:lvco-break-even {level=1}
Take the chemostat of @ex:lvco-chemostat with $q = 0.5$, $b_1 = 3$ and $b_2 = 2$.

1. Find the two break-even levels, the winner, and the rate at which the loser declines.
2. Suppose that species 1 also dies at the extra rate $\mu > 0$, so that $m_1 = 0.5 + \mu$. For which $\mu$ does species 1 still win?
:::

::: exercise exr:lvco-hump {level=1}
Take the prey nullcline $y = g(x)/m$ of @eq:lvco-rm-factored.

1. For $K > 1$, show that its largest value on $[0, K]$ is $(K + 1)^2/(4Km)$, at $x = (K - 1)/2$. For $K \le 1$, show that it decreases on $[0, K]$.
2. For $m = 2$, $d = 1$ and $K = 5$, find the height of the hump and the point $E$.
3. For $m = 2$ and $d = 1$, for which $K$ does the hump lie at $x = \hat x$?
:::

::: exercise exr:lvco-a-equals-one {level=2}
Take @eq:lvco-competition with $a = 1$, a border case that @thm:lvco-two-competitors leaves out.

1. Show that $\frac{d}{dt} \big( \ln x - \frac{1}{\rho} \ln y \big) = (b - 1) x$.
2. Let $b > 1$. Show that every positive start tends to $(1, 0)$.
3. Let $b < 1$. Show that every positive start tends to $(0, 1)$.
:::

::: exercise exr:lvco-diagonal-separatrix {level=2}
Take @eq:lvco-competition with $a = b > 1$ and $\rho = 1$.

1. Show that the line $y = x$ is invariant, and that the solutions on it in the open quadrant tend to $E$.
2. Show that $\frac{d}{dt} \ln(x/y) = (a - 1)(x - y)$. Deduce that a start with $x > y > 0$ tends to $(1, 0)$.
3. Deduce that the stable curve of $E$ in part 4 of @thm:lvco-two-competitors is the open half-line $y = x > 0$.
:::

::: exercise exr:lvco-cooperative-bounded {level=2}
Take $x' = x(1 - x + 0.5 y)$ and $y' = y(1 - y + 0.5 x)$.

1. Show that the system is cooperative on the open quadrant, and find its equilibria.
2. Show that the square $[0, M]^2$ is positively invariant for each $M \ge 2$.
3. Deduce from @cor:lvco-planar-convergence that every positive start tends to $(2, 2)$.
:::

::: exercise exr:lvco-saturating-uptake {level=2}
Two species in a chemostat take up the resource with the rate $h(R) = R/(1 + R)$:
$$ R' = q(1 - R) - \sum_{i = 1}^{2} b_i h(R) x_i , \qquad x_i' = x_i \big( b_i h(R) - q \big) . $$
Let $b_i > q$, and call $\lambda_i = q/(b_i - q)$ the break-even level of species $i$. Let $\lambda_1 < \lambda_2 < 1$.

1. Show that $\Sigma = R + x_1 + x_2$ tends to $1$.
2. Let a solution with positive start converge. Show that its limit is $(\lambda_1, 1 - \lambda_1, 0)$.
3. Evaluate the limit for $q = 1$, $b_1 = 5$ and $b_2 = 3$.
:::

::: exercise exr:lvco-fishing {level=2}
A predator and its prey are fished with the same effort $E$, with $0 < E < 1$:
$$ x' = x(1 - y) - E x , \qquad y' = y(x - 1) - E y . $$

1. Show that $H = x - (1 + E) \ln x + y - (1 - E) \ln y$ is constant along solutions, and deduce that every positive solution stays between two positive bounds.
2. Use @prop:lvco-averages to find the time averages of $x$ and $y$.
3. Compare with $E = 0$. Which species gains on average from the fishing?
:::

::: exercise exr:lvco-period-five {level=2 compute=true}
Take @eq:lvco-rm with $m = 2$, $d = 1$ and $K = 5$, as in @ex:lvco-enrichment.

1. Compute the periodic orbit with the function `Cycle` of the examples, or with your own Runge-Kutta program. Find its period and the smallest and largest prey size on it.
2. Repeat for $K = 4$, and compare the two smallest prey sizes.
:::

::: exercise exr:lvco-food-chain {level=2}
Take the food chain $x_1' = x_1(1 - x_1 - x_2)$, $x_2' = x_2(-d_2 + x_1 - x_3)$, $x_3' = x_3(-d_3 + x_2)$ with $d_2, d_3 > 0$ and $d_2 + d_3 < 1$.

1. Find the inner equilibrium $\mathbf{x}^*$.
2. With all weights $1$, show that $\dot V = -(x_1 - x_1^*)^2$ for the function $V$ of @eq:lvco-volterra-function.
3. Use part 1 of @thm:lvco-global-stability to show that every positive start tends to $\mathbf{x}^*$. Evaluate $\mathbf{x}^*$ for $d_2 = 0.2$ and $d_3 = 0.3$.
:::

::: exercise exr:lvco-best-weights {level=3}
Take two competitors with $ab < 1$, as in @ex:lvco-weights, and let $r = w_1/w_2$.

1. Show that $DA + A^{\mathsf T}D$ is negative definite exactly when $\rho (1 - s)^2/a^2 < r < \rho (1 + s)^2/a^2$, with $s = \sqrt{1 - ab}$.
2. Show that the ratio $\rho b/a$ of @ex:lvco-weights is the geometric mean of the two ends.
3. Evaluate the interval for $a = b = 0.5$ and $\rho = 1$.
:::

::: exercise exr:lvco-refuge {level=3}
A refuge hides $c > 0$ prey from the predator. On the set $x > c$, $y > 0$ take
$$ x' = x - (x - c) y , \qquad y' = y (x - c - d) $$
with $d > 0$.

1. Show that the set $x > c$, $y > 0$ is positively invariant, and find the equilibrium $E = (\hat x, \hat y)$ in it.
2. Put $u = x - c$ and $V = u - d \ln u + y - \hat y \ln y$. Show that $\dot V = -c(u - d)^2/(u d)$.
3. Deduce that every solution in the set tends to $E$. For $c = 0$ the orbits are closed: compare.
:::

::: exercise exr:lvco-equal-competitors {level=3}
Take $n \ge 2$ equal competitors $x_i' = x_i \big( 1 - x_i - a \sum_{j \ne i} x_j \big)$ with $0 < a < 1$.

1. Show that the system has $2^n$ equilibria in the closed orthant, one for each set of species that are present, and find them.
2. Show that $A$ is negative definite, and deduce that the inner equilibrium attracts every positive start.
3. At an equilibrium with $k < n$ species present, find the growth rate $x_j'/x_j$ of an absent species $j$.
:::

::: exercise exr:lvco-cooperation-bound {level=3}
Take $x' = x(1 - x + a y)$ and $y' = y(1 - y + b x)$ with $a, b > 0$.

1. Let $ab < 1$. Find the inner equilibrium $E$, and show that the box $[0, \sigma x^*] \times [0, \sigma y^*]$ is positively invariant for each $\sigma \ge 1$. Deduce that every solution is bounded.
2. Let $ab \ge 1$. Show that every positive solution is unbounded.
:::

::: exercise exr:lvco-waiting-times {level=3}
Here is a simple model of the visits of @sec:lvco-may-leonard, with $\beta < 1 < \alpha$ and $\lambda = (\alpha - 1)/(1 - \beta)$. In visit $k$ the solution is near some $\mathbf{e}_i$. The arriving species, with the index $i + 1$, starts at $\ln x = -L_k$ and grows at the rate $1 - \beta$, until $\ln x = 0$. This ends the visit, and the next one is near $\mathbf{e}_{i + 1}$. Meanwhile the species that the solution left, with the index $i + 2$, starts at $\ln x = -c$ with $c > 0$ fixed, and falls at the rate $\alpha - 1$. It is the arriving species of visit $k + 1$. The trips between the saddles take no time.

1. Show that the visit lasts $T_k = L_k/(1 - \beta)$, and that $L_{k + 1} = c + \lambda L_k$.
2. Let $\lambda > 1$. Show that $T_{k + 1}/T_k \to \lambda$, and that $\lambda > 1$ exactly when $\alpha + \beta > 2$.
3. Compare $\lambda$ with the ratios of the table of @sec:lvco-may-leonard.
:::

::: exercise exr:lvco-cyclic-averages {level=3}
Keep the model of @exr:lvco-waiting-times with $\lambda > 1$, and let $T_k = T_1 \lambda^{k - 1}$ exactly. Let the solution equal $\mathbf{e}_1, \mathbf{e}_2, \mathbf{e}_3, \mathbf{e}_1, \dots$ in the visits $1, 2, 3, 4, \dots$, and let $\mathbf{z}(t)$ be its time average over $[0, t]$.

1. Let $\tau_k$ be the end of visit $k$. Find the limit of $\mathbf{z}(\tau_{3j})$ as $j \to \infty$.
2. Find the limits of $\mathbf{z}(\tau_{3j + 1})$ and $\mathbf{z}(\tau_{3j + 2})$, and deduce that $\mathbf{z}(t)$ has no limit.
3. Evaluate the three limits for $\lambda = 2$.
:::

::: exercise exr:lvco-lean-identity {level=2 lean=true}
Prove in Lean, with Mathlib, the polynomial identity behind @lem:lvco-cyclic-identity. Write $f_i = x_i (1 - x_i - \alpha x_{i+1} - \beta x_{i+2})$, $S' = f_1 + f_2 + f_3$ and $P' = f_1 x_2 x_3 + x_1 f_2 x_3 + x_1 x_2 f_3$. Show that $P' S - 3 P S' = P \big( 1 - \frac{\alpha + \beta}{2} \big) \sum_{i < j} (x_i - x_j)^2$ for all real numbers, and explain why this gives @eq:lvco-cyclic-identity.
:::

## Talk about it

- Gause saw one species of *Paramecium* displace the other in a tube. What would you need to see in a lake before you speak of competitive exclusion there?
- The paradox of enrichment says that more food for the prey can make the system less steady. Would you advise a fish farm to add nutrients on the strength of @thm:lvco-rosenzweig?
- In the circle of three competitors each species falls to $e^{-58}$ and comes back. What does this say about the use of a model with real sizes for small numbers of animals?
