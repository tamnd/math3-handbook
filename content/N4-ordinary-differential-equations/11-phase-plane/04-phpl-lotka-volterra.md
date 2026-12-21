---
title: Predators and prey
---

In the 1920s Lotka and Volterra wrote down, for different reasons, the same model of a prey and a predator. Lotka came from chemistry and was looking for reactions with periodic behaviour. Volterra was asked by the biologist D'Ancona why the fraction of predators in the fish catch of the Adriatic had risen during the First World War, when there was less fishing. The model has a first integral, so the methods of @sec:phpl-conservative apply, and the nullclines of @sec:phpl-nullclines show the direction of the motion.

::: definition def:phpl-lotka-volterra (Lotka-Volterra system)
Let $a, b, c, d > 0$. The **Lotka-Volterra system** is
$$ x' = x (a - b y) , \qquad y' = y (-c + d x) $$ {#eq:phpl-lotka-volterra}
on the closed quadrant $x, y \ge 0$. Here $x$ is the size of the prey population and $y$ that of the predators.
:::

::: lean def:phpl-lotka-volterra
:::

The prey grows at the rate $a$ when there are no predators, and each meeting of a prey and a predator, at a rate proportional to $xy$, removes prey and feeds predators. Without prey the predators die out at the rate $c$. As for the competing species of @sec:phpl-nullclines, the axes are invariant, so the open quadrant $Q$ is invariant. On the axes the solutions are explicit: $x = x_0 e^{at}$ with $y = 0$, and $y = y_0 e^{-ct}$ with $x = 0$. So the origin is a saddle with the axes as its separatrices. The only equilibrium in $Q$ is $\mathbf{p} = (c/d, \, a/b)$.

The time change of @ex:exu-lotka-volterra-time-change, with the factor $1/(xy)$, finds a first integral in the case $a = b = c = d = 1$, and the same works in general. Let
$$ H(x, y) = d x - c \log x + b y - a \log y . $$ {#eq:phpl-lv-integral}
Along a solution in $Q$,
$$ \frac{d}{dt} H = \Big( d - \frac{c}{x} \Big) x (a - b y) + \Big( b - \frac{a}{y} \Big) y (dx - c) = (dx - c)(a - by) + (by - a)(dx - c) = 0 . $$

::: theorem thm:phpl-lotka-volterra (The cycles of Lotka and Volterra)
Every orbit of @eq:phpl-lotka-volterra in $Q$ other than $\mathbf{p}$ is a closed orbit around $\mathbf{p}$, the level curve of $H$ through its points. If $(x, y)$ is a periodic solution with the period $T$, then
$$ \frac1T \int_0^T x(t) \, dt = \frac{c}{d} , \qquad \frac1T \int_0^T y(t) \, dt = \frac{a}{b} . $$ {#eq:phpl-lv-averages}
:::

::: proof
The function $\varphi(x) = dx - c \log x$ on $(0, \infty)$ has $\varphi''(x) = c/x^2 > 0$, its minimum at $x = c/d$, and it tends to $\infty$ as $x \to 0$ and as $x \to \infty$. The same holds for $\psi(y) = by - a \log y$ with its minimum at $a/b$. So $H = \varphi + \psi$ has its minimum $h_0$ at $\mathbf{p}$, and for each $h$ the set $K_h = \{ H \le h \}$ is a compact subset of $Q$.

Let $\mathbf{x}$ be a solution through a point $\mathbf{q} \ne \mathbf{p}$ of $Q$, and let $h = H(\mathbf{q}) > h_0$. The solution stays in the level set $H = h$, a subset of $K_h$, so by @thm:exu-blowup it exists for all time. The nullclines $x = c/d$ and $y = a/b$ cut $Q$ into four open regions. The signs of the factors $a - by$ and $dx - c$ show that the field points up and to the right in $R_1 = \{ x > c/d , \, y < a/b \}$, up and to the left in $R_2 = \{ x > c/d , \, y > a/b \}$, down and to the left in $R_3 = \{ x < c/d , \, y > a/b \}$, and down and to the right in $R_4 = \{ x < c/d , \, y < a/b \}$. So the motion is counterclockwise around $\mathbf{p}$. The solution cannot stay in one region for all later times. If it did, @prop:phpl-monotone would make it converge to an equilibrium of $K_h$, and the only one is $\mathbf{p}$, where $H = h_0 \ne h$. While it is in $R_1$ both coordinates increase, so it can leave $R_1$ only across the half-line $\{ y = a/b , \, x > c/d \}$, into $R_2$. In the same way it passes from $R_2$ to $R_3$, from $R_3$ to $R_4$ and from $R_4$ back to $R_1$, and it crosses each half-line, since there one coordinate has a nonzero derivative.

So the solution comes back to the half-line $\{ y = a/b , \, x > c/d \}$ after it leaves it. On this half-line $H(x, a/b) = \varphi(x) + \psi(a/b)$, and $\varphi$ increases strictly for $x > c/d$, so the level $h$ meets the half-line in one point. The solution therefore returns to the same point, and it is periodic by @exr:exu-periodic. In each region the level set is one arc from one half-line to the next, since there $y$ is a monotone function of $x$ along it, and the solution runs along the whole arc. So the orbit is the whole level curve.

For the averages, divide the first equation by $x$: $(\log x)' = a - b y$. Integration over one period gives $0 = \log x(T) - \log x(0) = aT - b \int_0^T y \, dt$. In the same way $(\log y)' = -c + d x$ gives the average of $x$.
:::

::: lean thm:phpl-lotka-volterra
:::

The averages do not depend on the orbit. A large cycle and a small one have the same mean populations, and these are the coordinates of the equilibrium.

::: example ex:phpl-lv-numbers (A cycle computed)
Take $x' = x(2 - y)$, $y' = y(x - 1)$, so $a = 2$ and $b = c = d = 1$, with $\mathbf{p} = (1, 2)$. The Jacobian matrix at $\mathbf{p}$ is $\begin{pmatrix} 0 & -1 \\ 2 & 0 \end{pmatrix}$, with the eigenvalues $\pm i\sqrt2$, so the small cycles have periods close to $2\pi/\sqrt2 = 4.4429$. The orbits through $(x_0, 2)$ have the periods $4.4455$, $4.4955$, $4.6149$, $4.9560$ and $5.3754$ for $x_0 = 1.1$, $1.5$, $2$, $3$ and $4$: larger cycles take longer. The orbit through $(2, 2)$ reaches $y = 3.321$ at the top and $y = 1.087$ at the bottom, and $x$ falls to $0.406$. Over one period the numerical averages of $x$ and $y$ agree with $1$ and $2$ to five digits. @fig:phpl-lotka-volterra shows the portrait, and @fig:phpl-populations shows the populations against time.
:::

::: figure fig:phpl-lotka-volterra {fig=n4-phpl-lotka-volterra width=0.65}
Orbits of $x' = x(2 - y)$, $y' = y(x - 1)$ through $(x_0, 2)$ for $x_0 = 1.25$, $1.5$, $2$, $3$ and $4$, with arrows for the counterclockwise motion around the equilibrium $(1, 2)$ (dot). The nullclines $x = 1$ and $y = 2$ (dashed) cut the quadrant into the four regions of the proof of @thm:phpl-lotka-volterra. The orbit through $(2, 2)$ is in accent.
:::

::: figure fig:phpl-populations {fig=n4-phpl-populations width=1.0}
The prey $x(t)$ (accent) and the predators $y(t)$ (dark) for the solution with $x(0) = y(0) = 2$, over two periods of $4.615$. The dashed lines are the averages $1$ and $2$. Each peak of the predators comes after a peak of the prey.
:::

## Fishing

Volterra used the averages to answer D'Ancona's question. Suppose that fishing removes both species at the same rate $\varepsilon$, with $0 < \varepsilon < a$. The system becomes
$$ x' = x (a - \varepsilon - b y) , \qquad y' = y (-c - \varepsilon + d x) , $$
again of the form @eq:phpl-lotka-volterra. By @thm:phpl-lotka-volterra the averages are now $(c + \varepsilon)/d$ for the prey and $(a - \varepsilon)/b$ for the predators. Moderate fishing increases the mean prey population and decreases the mean predator population. Less fishing has the opposite effect, and this is what D'Ancona saw in the catches of the war years. Volterra called this the law of the disturbance of the averages. The same reasoning applies to an insecticide that kills a pest and its natural enemy: it can increase the mean number of pests.

::: pitfall pit:phpl-lv-fragile (The cycles are fragile)
The closed orbits of @thm:phpl-lotka-volterra come from the exact first integral $H$, and a small change in the model can destroy all of them. If the prey also competes with itself, as in $x' = x(a - ex - by)$ with a small $e > 0$, then there is no closed orbit at all, and the solutions spiral into an equilibrium (@sec:phpl-dulac shows this). So the model explains why the populations oscillate, but its family of cycles, with an amplitude fixed by the initial values, should not be taken as a fact of nature.
:::

::: check chk:phpl-lotka-volterra
1. Find the equilibrium in the open quadrant of $x' = x(3 - y)$, $y' = y(-2 + x/2)$, and the average of $y$ along each cycle.
2. At which points of a cycle of @eq:phpl-lotka-volterra does the prey population have its maximum?
3. Use the function $H$ of @eq:phpl-lv-integral to show that no solution in $Q$ tends to a point of the axis $y = 0$.
:::
