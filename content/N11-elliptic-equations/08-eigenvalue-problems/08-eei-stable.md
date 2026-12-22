---
title: Stable solutions and De Giorgi's conjecture
---

## The second derivative of the energy

Two metals, or two phases of one alloy, meet in a thin layer. A model uses a function $u$ with values near $1$ in one phase and near $-1$ in the other, and the energy
$$ E(u) = \int \Big( \frac12 |\nabla u|^2 + \frac14 (1 - u^2)^2 \Big) \, dx . $$ {#eq:eei-allen-cahn-energy}
The first term dislikes steep layers, and the second one dislikes values between the phases. A critical point satisfies the **Allen-Cahn equation** [@allencahn1979]
$$ -\Delta u = u - u^3 . $$ {#eq:eei-allen-cahn}
We see in nature those critical points that a small disturbance does not destroy. So we look at the second derivative.

Let $f$ be of class $C^1$ on $\mathbb{R}$, and let $U \subset \mathbb{R}^n$ be open, bounded or not. For a solution of $-\Delta u = f(u)$ and a disturbance $\xi$ with compact support the energy of $u + s\xi$ has the second derivative $\int ( |\nabla \xi|^2 - f'(u) \xi^2 )$ at $s = 0$.

::: definition def:eei-stable (Stable solutions)
A solution $u$ of $-\Delta u = f(u)$ in $U$ of class $C^2$ is a **stable solution** if
$$ \int_U |\nabla \xi|^2 \, dx \ge \int_U f'(u) \, \xi^2 \, dx \qquad \text{for all } \xi \in C_c^\infty(U) . $$ {#eq:eei-stable}
:::

If $U$ is bounded and $f'(u)$ is bounded, then @eq:eei-stable says that the first eigenvalue of $-\Delta - f'(u)$ in $U$ is $\ge 0$, by @eq:eei-minmax. The first eigenvalue is a statement about positive functions, and this is the test that we use.

::: proposition prop:eei-positive-stable (A positive function proves stability)
Let $u$ be of class $C^2$ on $U$ with $-\Delta u = f(u)$. If there is a function $v > 0$ of class $C^2$ on $U$ with $-\Delta v \ge f'(u) v$, then $u$ is stable.
:::

::: proof
Let $\xi \in C_c^\infty(U)$. Multiply the inequality by $\xi^2 / v \ge 0$ and integrate by parts:
$$ \int_U f'(u) \, \xi^2 \, dx \le \int_U \nabla v \cdot \nabla \frac{\xi^2}{v} \, dx = \int_U \Big( 2 \xi \nabla \xi \cdot \frac{\nabla v}{v} - \xi^2 \frac{|\nabla v|^2}{v^2} \Big) \, dx \le \int_U |\nabla \xi|^2 \, dx , $$
because $2 a \cdot b - |b|^2 \le |a|^2$ with $a = \nabla \xi$ and $b = \xi \nabla v / v$.
:::

Let $f$ be of class $C^\infty$, and let $u$ be a solution in $\mathbb{R}^n$ that increases in one direction, $\partial_n u > 0$. By @prop:esc-semilinear $u$ is of class $C^\infty$, so we may differentiate the equation: $v = \partial_n u$ satisfies $-\Delta v = f'(u) v$. So $u$ is stable.

::: example ex:eei-log (Stability depends on the dimension)
For $n \ge 3$ the function $v = |x|^{-(n-2)/2}$ satisfies $-\Delta v = \frac{(n-2)^2}{4} \, |x|^{-2} v$ in $\mathbb{R}^n \setminus \{0\}$. The computation in the proof gives
$$ \int |\nabla \xi|^2 \, dx \ge \frac{(n-2)^2}{4} \int \frac{\xi^2}{|x|^2} \, dx \qquad \text{for all } \xi \in C_c^\infty(\mathbb{R}^n \setminus \{0\}) . $$ {#eq:eei-hardy}
This is Hardy's inequality. The constant is the best one: for $\xi = |x|^{-(n-2)/2} \, \psi(\log |x|)$ the quotient of the two integrals is $\frac{(n-2)^2}{4} + \int \psi'^2 / \int \psi^2$, and the last fraction is as small as we like.

Now let $u = -2 \log |x|$. It satisfies $-\Delta u = \frac{2(n-2)}{|x|^2} = f(u)$ with $f(s) = 2(n-2) e^s$, and $f'(u) = f(u)$. So $u$ is stable exactly if $2(n-2) \le \frac{(n-2)^2}{4}$, which means $n \ge 10$. An unbounded function can be stable, but only in high dimensions.
:::

This example is a limit for what can be true. Let $U$ be bounded with a smooth boundary, and let $f \ge 0$ be increasing and convex with $f(s)/s \to \infty$. Cabré, Figalli, Ros-Oton and Serra proved in 2020 that stable solutions of class $C^2$ on $\bar U$ with $u = 0$ on $\partial U$ have a bound that depends only on $U$ and $f$, if $n \le 9$ [@cabre2020]. We do not prove this.

## One variable is enough

::: example ex:eei-layer (The profile)
Look for a solution of @eq:eei-allen-cahn that depends only on $y$ and goes from $-1$ to $1$. We have $-g'' = g - g^3$. Multiply by $g'$ and integrate: $\frac12 g'^2 = \frac14 (1 - g^2)^2$, where the constant is $0$, because $g' \to 0$ and $g^2 \to 1$ at infinity. So $g' = \frac{1}{\sqrt2} (1 - g^2)$ and
$$ g(y) = \tanh \frac{y - y_0}{\sqrt2} . $$ {#eq:eei-profile}
Its energy per unit of area is $\int_{-\infty}^\infty g'^2 \, dy = \int_{-1}^1 \frac{1 - g^2}{\sqrt2} \, dg = \frac{2 \sqrt2}{3} = 0.9428$. This number is the surface tension of the layer.
:::

In 1978 De Giorgi asked [@degiorgi1979]: let $u$ be a bounded solution of @eq:eei-allen-cahn in all of $\mathbb{R}^n$ with $\partial_n u > 0$. Are the level sets of $u$ hyperplanes, at least for $n \le 8$? Then $u$ is the profile @eq:eei-profile in some direction. We prove this in the plane. The tool is a theorem of Liouville's type for an equation with a weight about which we know almost nothing.

::: lemma lem:eei-liouville (A Liouville theorem with a weight)
Let $\varphi > 0$ be of class $C^1$ and $\sigma$ of class $C^2$ on $\mathbb{R}^n$, with $\operatorname{div}(\varphi^2 \nabla \sigma) = 0$. Suppose that there is a constant $C$ with
$$ \int_{B_R} \varphi^2 \sigma^2 \, dx \le C R^2 \qquad \text{for all } R \ge 1 . $$ {#eq:eei-growth}
Then $\sigma$ is constant.
:::

::: proof
Let $\eta$ be a Lipschitz function with $\eta = 1$ on $B_R$, $\eta = 0$ outside $B_{2R}$ and $|\nabla \eta| \le \frac1R$. Multiply the equation by $\eta^2 \sigma$ and integrate by parts:
$$ I = \int \eta^2 \varphi^2 |\nabla \sigma|^2 \, dx = -2 \int \eta \, \varphi^2 \sigma \, \nabla \eta \cdot \nabla \sigma \, dx \le 2 \Big( \int_{B_{2R} \setminus B_R} \eta^2 \varphi^2 |\nabla \sigma|^2 \, dx \Big)^{1/2} \Big( \int \varphi^2 \sigma^2 |\nabla \eta|^2 \, dx \Big)^{1/2} . $$
By @eq:eei-growth the last factor is at most $2 \sqrt C$. The other factor is at most $I^{1/2}$, so $I \le 16 C$ for all $R$. Hence $\int_{\mathbb{R}^n} \varphi^2 |\nabla \sigma|^2 \, dx$ is finite. Then its part over $B_{2R} \setminus B_R$ goes to $0$ for $R \to \infty$, and the inequality gives $I \to 0$. So $\nabla \sigma = 0$.
:::

In the plane this decides the whole question. All bounded solutions that increase in one direction have the profile of @fig:eei-profile.

::: theorem thm:eei-de-giorgi-plane (De Giorgi's conjecture in the plane)
Let $u$ be a bounded solution of $-\Delta u = u - u^3$ in $\mathbb{R}^2$ of class $C^2$ with $\partial_y u > 0$. Then there are a unit vector $e$ with $e_2 > 0$ and a number $s_0$ with
$$ u(z) = \tanh \frac{z \cdot e - s_0}{\sqrt2} \qquad \text{for all } z \in \mathbb{R}^2 . $$
:::

::: proof
By @prop:esc-semilinear $u$ is of class $C^\infty$. By @prop:emx-bernstein with $R = 1$ in each ball of radius $1$ the gradient of $u$ is bounded in the plane.

*One direction.* Let $\varphi = u_y > 0$ and $\sigma = u_x / u_y$. Both $u_x$ and $u_y$ satisfy the linear equation $-\Delta w = f'(u) w$. So
$$ \operatorname{div}(\varphi^2 \nabla \sigma) = \operatorname{div}(u_y \nabla u_x - u_x \nabla u_y) = u_y \Delta u_x - u_x \Delta u_y = 0 . $$
Since $\varphi \sigma = u_x$ is bounded, $\int_{B_R} \varphi^2 \sigma^2 \le C R^2$. This is where we use the dimension $2$. By @lem:eei-liouville $\sigma$ is a constant $\kappa$. So $\nabla u = u_y \, (\kappa, 1)$, and $u$ is constant on the lines orthogonal to $e = (\kappa, 1) / \sqrt{1 + \kappa^2}$. Hence $u(z) = g(z \cdot e)$ with a function $g$ of one variable, $g' > 0$, and $-g'' = g - g^3$.

*The profile.* $g$ is bounded and increasing, so it has limits $g_- < g_+$ at $-\infty$ and $\infty$. The function $\frac12 g'^2 - \frac14 (1 - g^2)^2$ has the derivative $g' (g'' + g - g^3) = 0$, so it is a constant $h$. Since $g$ is bounded, there are points $s_j \to \infty$ with $g'(s_j) \to 0$, and the same at $-\infty$. So $h = -\frac14 (1 - g_\pm^2)^2$. Also $g''$ converges to $g_\pm^3 - g_\pm$, and this limit is $0$, since otherwise $g'$ would be unbounded. So $g_\pm \in \{ -1, 0, 1 \}$. The value $0$ gives $h = -\frac14$, and the values $\pm 1$ give $h = 0$. Hence $g_- = -1$, $g_+ = 1$ and $h = 0$, and @ex:eei-layer gives $g$.
:::

::: figure fig:eei-profile {fig=n11-eei-profile width=0.95}
(a) The profile $\tanh(s / \sqrt2)$, solid, and its energy density, dashed, with the integral $0.9428$. (b) Level lines of $u(x, y) = \tanh \frac{x + 2y}{\sqrt{10}}$ for the values $-0.9$, $-0.5$, $0$, $0.5$ and $0.9$. They are parallel lines, orthogonal to the vector $e$.
:::

The first half of the proof works for each $f$ of class $C^\infty$. For $n = 3$ the integral in @eq:eei-growth could grow like $R^3$, and one needs a better bound of the energy in balls (@exr:eei-three-dimensions).

The present state is as follows. Ghoussoub and Gui proved the case $n = 2$ in 1998 [@ghoussoubgui1998], and Ambrosio and Cabré the case $n = 3$ in 2000 [@ambrosiocabre2000]. For $4 \le n \le 8$ Savin proved it in 2009 under the additional condition $u \to \pm 1$ for $x_n \to \pm \infty$ [@savin2009]. For $n \ge 9$ it is false: del Pino, Kowalczyk and Wei constructed a counterexample in 2011 [@delpino2011]. The number $8$ comes from minimal surfaces, which the level sets of $u$ resemble on large scales.

::: check chk:eei-stable
1. Is the constant solution $u = 0$ of @eq:eei-allen-cahn in $\mathbb{R}^n$ stable? Is $u = 1$?
2. On $(0, l)$ consider $u = 0$ as a solution of @eq:eei-allen-cahn with zero boundary values. For which $l$ is it stable?
3. Show that the profile @eq:eei-profile is stable, with @prop:eei-positive-stable.
4. Where does the proof of @thm:eei-de-giorgi-plane use $\partial_y u > 0$?
:::
