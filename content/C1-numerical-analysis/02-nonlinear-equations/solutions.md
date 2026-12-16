---
title: Solutions
---

## Check yourself

::: answer chk:nle-brackets
1. The chord through $(1, -1)$ and $(2, 2)$ meets the axis at $x = 2 - 2/3 = 4/3$. Since $f(4/3) = -2/9 < 0$, the new bracket is $[4/3, 2]$.
2. The chord lies above the convex graph, so its zero lies left of the root, where $f < 0$. The left end moves and the right end stays.
3. The bracket test: the root lies in the bracket, so its length bounds the error.
:::

::: answer chk:nle-fixed-point
1. $g'(x) = -2/x^2$, so $g'(\sqrt{2}) = -1$. From $x_0 = 1$ the points are $1, 2, 1, 2, \dots$, a cycle.
2. $\Delta x_0 = -1/2$ and $\Delta^2 x_0 = 1/4$, so $\hat{x}_0 = 1 - (1/4)/(1/4) = 0$, the limit.
3. It replaces $f'$ by a difference quotient through points whose distance from $p$ shrinks with the error, so the quotient becomes exact fast enough. @exr:nle-aitken-secant shows the link with the secant method.
:::

::: answer chk:nle-newton
1. $x_1 = 2 - 2/4 = 1.5$ and $x_2 = 1.5 - 0.25/3 = 17/12 \approx 1.41667$.
2. $1 - a x_n (2 - a x_n) = 1 - 2 a x_n + a^2 x_n^2 = (1 - a x_n)^2$.
3. The rate $1/2$. The step $x - 2 f(x)/f'(x)$ restores order 2.
:::

::: answer chk:nle-secant
1. $f(1) = -1$ and $f(2) = 2$, so $x_2 = 2 - 2 \cdot 1/3 = 4/3$.
2. $F_{11} = 144$. After eleven steps the bound is $\delta^{144}$, for example $2^{-144}$ for $\delta = 1/2$.
3. With $\theta = 1 > 0.44$ the secant method.
:::

::: answer chk:nle-brent
1. With $(a, f_a) = (0, -1)$, $(b, f_b) = (1, 1)$ and $(c, f_c) = (2, 5)$, @eq:nle-iqi gives $0 + 5/8 - 1/12 = 13/24 \approx 0.542$.
2. $a$ and $b$ may lie on the same side of the root. The point $c$ keeps a change of sign, so a bisection step is always possible.
3. When $a = c$, so that only two distinct points are known: at the start and after a bisection step.
:::

::: answer chk:nle-polynomials
1. $q = 1, 1, -1, -6$ and $d = 0, 1, 2, 1$, so $p(1) = -6$ and $p'(1) = 1$.
2. Forwards: $b_2 = 1$, $b_1 = -6 + 1 = -5$, $b_0 = 11 - 5 = 6$. Backwards: $b_0 = 6$, $b_1 = (6 - 11)/1 = -5$, $b_2 = (-5 + 6)/1 = 1$. Both give $x^2 - 5x + 6$.
3. The matrix has the rows $(0, -2)$ and $(1, 3)$. Its characteristic polynomial is $\lambda^2 - 3\lambda + 2 = (\lambda - 1)(\lambda - 2)$.
:::

::: answer chk:nle-systems
1. $J_{\mathbf{f}}$ has the rows $(y, x)$ and $(1, -1)$. At $(2, 1)$, $\mathbf{f} = (1, 1)$, and $s_1 + 2 s_2 = -1$, $s_1 - s_2 = -1$ give $\mathbf{s} = (-1, 0)$. The step lands on the root $(1, 1)$.
2. The radius keeps $J_{\mathbf{f}}$ invertible on the whole ball with $\lVert J_{\mathbf{f}}^{-1} \rVert \le 2\beta$, and makes the error shrink at the first step.
3. It saves the Jacobians and the factorizations after the first, and loses the quadratic convergence: it is linear.
:::

## Exercises

::: solution exr:nle-by-hand
1. The midpoints are $1.5$, $1.25$ and $1.375$, with the errors $0.175$, $-0.075$ and $0.050$.
2. Both give $1.16667$ and $1.25311$, since the secant method uses the same two points as the bracket for two steps. Then regula falsi gives $1.29344$, with the error $-0.031$, and the secant method $1.33721$, with $0.012$.
3. $1.347826$, $1.325200$ and $1.3247182$, with the errors $2.3 \cdot 10^{-2}$, $4.8 \cdot 10^{-4}$ and $2.2 \cdot 10^{-7}$.
:::

::: solution exr:nle-half-plus
The fixed point is $p = \sqrt{2}$. $g'(x) = 1/2 - 1/x^2$ vanishes there and $g''(x) = 2/x^3$ does not, so by @thm:nle-fixed-point-order the order is 2 with the constant $g''(p)/2 = 1/(2\sqrt{2}) \approx 0.354$. It is Newton's method for $x^2 - 2$.
:::

::: solution exr:nle-reciprocal
1. $f'(x) = -1/x^2$, so $x - f/f' = x + x^2 (1/x - a) = x(2 - ax)$.
2. $r_n = r_0^{2^n}$ tends to 0 if and only if $\lvert r_0 \rvert < 1$, that is $0 < x_0 < 2/a$.
3. $r_0 = 0.1$, and $x_1 = 0.33$, $x_2 = 0.3333$, $x_3 = 0.33333333$, with $r_3 = 10^{-8}$.
:::

::: solution exr:nle-stopping
The residual test accepts every $x$ with $\lvert x - 1 \rvert < 10^{-1.2} \approx 0.063$. Newton's method is linear with the rate $9/10$ by @prop:nle-multiple-root, so the error is about 9 times the step. The bracket test cannot start, since $f \ge 0$ has no change of sign.
:::

::: solution exr:nle-falsi-sqrt2
1. From $[1, 2]$ the chord gives $4/3$ with $f = -2/9$, then $2 - 2 (2/3)/(20/9) = 7/5$ with $f = -1/25$, then $2 - 2 (3/5)/(51/25) = 24/17$.
2. $f'(p)(2 - p)/f(2) = 2\sqrt{2}(2 - \sqrt{2})/2 = 2\sqrt{2} - 2$, so the rate is $3 - 2\sqrt{2}$. The errors $-0.0809$, $-0.0142$, $-0.00245$ have the quotients $0.176$ and $0.172$.
:::

::: solution exr:nle-aitken-secant
1. $f(x_n) = \Delta x_n$ and $f(x_{n + 1}) = \Delta x_{n + 1}$, so the secant step is $x_{n + 1} - \Delta x_{n + 1} \Delta x_n / \Delta^2 x_n$. Its difference from $\hat{x}_n$ is $\Delta x_n - \Delta x_n (\Delta x_{n + 1} - \Delta x_n)/\Delta^2 x_n = 0$.
2. $\Delta x_n = -1/((n + 1)(n + 2))$ and $\Delta^2 x_n = 2/((n + 1)(n + 2)(n + 3))$ give $\hat{x}_n = 1/(2(n + 2))$. The quotients $e_{n + 1}/e_n$ tend to $C = 1$, which the proposition excludes.
:::

::: solution exr:nle-triple
1. $f/f' = (x - 1)/3$, so $x - f/f' - 1 = \frac{2}{3}(x - 1)$, and $x - 3f/f' = 1$.
2. $(m - 1)/m = 0.75$ gives $m = 4$.
:::

::: solution exr:nle-cos-forms
$\lvert g_1'(p) \rvert = \sin p = 0.674$. Since $\sqrt{1 - p^2} = \sin p$, $\lvert g_2'(p) \rvert = 1/\sin p = 1.485 > 1$, so $g_2$ moves away from $p$. $\lvert g_3'(p) \rvert = (1 - \sin p)/2 = 0.163$. The forms $g_1$ and $g_3$ converge, and $g_3$ is the fastest.
:::

::: solution exr:nle-system-circle
At $(2, 0)$, $\mathbf{f} = (2, 2)$ and $J_{\mathbf{f}}$ has the rows $(4, 0)$ and $(1, -1)$, so $\mathbf{x}_1 = (1.5, 1.5)$. On the diagonal the method is Newton's method for $2t^2 - 2$: $\mathbf{x}_2 = (13/12, 13/12)$ and $\mathbf{x}_3 = (1.003205, 1.003205)$. The errors $0.5$, $0.0833$, $0.0032$, $5.1 \cdot 10^{-6}$ have quotients $e_{n + 1}/e_n^2$ of $0.33$, $0.46$, $0.50$.
:::

::: solution exr:nle-cost-digits
Newton's method doubles the digits: $1, 2, 4, 8, 16$ in 4 steps, at the cost $4(1 + \theta)$, that is $5$ or $8$. The secant method adds the digits of the last two steps: $1, 1, 2, 3, 5, 8, 13, 21$ in 6 steps, at the cost 6. Newton's method wins for $\theta = 0.25$ and loses for $\theta = 1$, as @eq:nle-cost says.
:::

::: hint exr:nle-secant-full
Put $\rho_n = \lvert e_{n + 1} \rvert / \lvert e_n \rvert^\phi$ and $c_n = e_{n + 1}/(e_n e_{n - 1}) \to C$. Use $\phi^2 = \phi + 1$ to show $\rho_n = \lvert c_n \rvert \rho_{n - 1}^{-1/\phi}$. Then $\log \rho_n$ satisfies a linear recurrence with the factor $-1/\phi$, and tends to $\log \lvert C \rvert / (1 + 1/\phi) = \log \lvert C \rvert / \phi$.
:::

::: hint exr:nle-halley
Show that Halley's step is Newton's step for $h = f/\sqrt{\lvert f' \rvert}$, and that $h''(p) = 0$. Part 1 of @thm:nle-newton-local for $h$ then gives $e_{n + 1} = O(e_n^3)$.
:::

::: hint exr:nle-convex-everywhere
The tangent lies below the graph, so $f(x_1) \ge 0$ and $x_1 \ge p$ for every $x_0$. From then on @prop:nle-newton-convex applies. For $f(x) = e^x - 2$ and $x_0 = -5$ we get $x_1 = 2e^5 - 6 \approx 290.8$.
:::

::: hint exr:nle-double-condition
Taylor's theorem gives $p(x) - \varepsilon = \tfrac12 p''(r) (x - r)^2 + O(\lvert x - r \rvert^3) - \varepsilon$. A relative error $u$ in the coefficients acts like $\varepsilon \approx u \sum \lvert a_i r^i \rvert$, so the error of the root is of order $\sqrt{u}$, about $10^{-8}$.
:::

::: hint exr:nle-basins-four
For $z = t(1 + i)$ the Newton step gives $(1 + i)(12 t^4 - 1)/(16 t^3)$, again on the diagonal, while no fourth root of 1 lies there.
:::
