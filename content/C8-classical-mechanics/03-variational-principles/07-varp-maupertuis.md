---
title: The principles of Maupertuis and Fermat
---

Hamilton's principle fixes the time of the motion. An older principle fixes the energy and leaves the time free. We prove it for each Lagrangian that does not depend on the time, and we compare it with the principle of Fermat in optics.

## The reduced action

::: definition def:varp-reduced-action (Reduced action)
Let $L$ be a smooth Lagrangian on $TQ$ that does not depend on the time, and let $p_i = \partial L/\partial v^i$. The reduced action of a smooth curve $\gamma \colon [a, b] \to Q$ is
$$ S_0(\gamma) = \int_a^b \sum_i p_i \, (q^i)' \, dt = \int_\gamma \sum_i p_i \, dq^i , $$ {#eq:varp-reduced-action}
with $p_i$ taken at $(\gamma, \gamma')$.
:::

::: lean def:varp-reduced-action
:::

The number $\sum_i p_i v^i$ is the derivative of $L$ at $v$ in the direction $v$ of the fiber, so it does not depend on the chart. With the energy function (@def:lagm-energy-function), written here as $H_L = \sum_i p_i v^i - L$, it is $L + H_L$. For a natural system it is $\lvert v \rvert_g^2$, twice the kinetic energy.

::: theorem thm:varp-maupertuis (Maupertuis's principle) {lean="none: the proof varies the time interval together with the curve on a manifold, which is not done in Lean"}
Let $\gamma \colon [a, b] \to Q$ be a motion with the energy $E$. Let $\gamma_s \colon [a_s, b_s] \to Q$, for $\lvert s \rvert < \varepsilon$, be curves with $\gamma_0 = \gamma$ that all start at $\gamma(a)$, end at $\gamma(b)$ and have the energy $E$ at each time. Let $a_s$ and $b_s$ be smooth in $s$, with $a_s < b_s$, and let $\gamma_s(a_s + u(b_s - a_s))$ be smooth in $(s, u)$ for $0 \le u \le 1$. Then $S_0(\gamma_s)$ has the derivative $0$ at $s = 0$.
:::

::: proof
Write $\theta(s) = b_s - a_s$ and $\beta_s(u) = \gamma_s(a_s + u\,\theta(s))$. On each $\gamma_s$ the integrand of $S_0$ is $L + E$. So
$$ S_0(\gamma_s) = A(s, \theta(s)) + E\,\theta(s) , \qquad A(s, \theta) = \int_0^1 L\big(\beta_s, \tfrac1\theta \beta_s'\big) \, \theta \, du . $$ {#eq:varp-maupertuis-split}
For fixed $\theta = \theta(0) = b - a$, the number $A(s, \theta)$ is the action of the curve $t \mapsto \beta_s((t - a)/\theta)$ on $[a, b]$. These curves are a variation of $\gamma$ with fixed ends. So $\partial_s A = 0$ at $s = 0$ by @thm:varp-hamilton-principle. For fixed $s = 0$, with $v = \beta_0'/\theta$,
$$ \frac{\partial}{\partial\theta} \big( L(\beta_0, \tfrac1\theta \beta_0')\,\theta \big) = L - \sum_i p_i v^i = -E . $$
So $\partial_\theta A = -E$ at $\theta = b - a$. The derivative of $S_0(\gamma_s)$ at $s = 0$ is $0 - E\theta'(0) + E\theta'(0) = 0$.
:::

This is **Maupertuis's principle**. Its name is older than its correct statement, as the notes tell. Jacobi asked that the energy law be used to remove the time from the integral [@jacobi1866, Lecture 6], and the corollary does this.

::: corollary cor:varp-maupertuis-jacobi (The reduced action is a length) {lean="none: it follows from the principle of Maupertuis, which is not in Lean"}
Let $\gamma$ be a smooth curve in $Q_E$ with the energy $E$ in a natural system. Then $S_0(\gamma)$ is the length of $\gamma$ for the Jacobi metric $g_E$. The curve $\gamma$ is a motion if and only if $S_0(\gamma_s)$ has the derivative $0$ at $s = 0$ for all families of @thm:varp-maupertuis.
:::

::: proof
The energy gives $\lvert\gamma'\rvert_g = \sqrt{2(E - U)}$. So $S_0(\gamma) = \int \lvert\gamma'\rvert_g^2 \, dt = \int \sqrt{2(E - U)}\,\lvert\gamma'\rvert_g \, dt$, the length for $g_E$. If $\gamma$ is a motion, use the theorem. Conversely, let $S_0$ be stationary at $\gamma$, and let $\sigma_s$ be a variation of $\gamma$ with fixed ends. For small $\lvert s \rvert$ it is regular and stays in $Q_E$. Give $\sigma_s$ the new time $\tau = \int_a^t \lvert\sigma_s'\rvert_g/\sqrt{2(E - U(\sigma_s))} \, dt$. This is smooth in $(s, t)$ with a positive derivative in $t$, and with it $\sigma_s$ has the energy $E$. So the new curves are a family of the theorem, up to a shift of the time. Their reduced action is the length of $\sigma_s$ for $g_E$. Hence $\gamma$ is stationary for this length, and @thm:varp-jacobi-metric gives the claim.
:::

## Fermat's principle

Fermat's principle says that light takes the path of least time. It gives the law of refraction. Let light have the speed $v_1$ for $y > 0$ and $v_2$ for $y < 0$. Inside each medium the fastest path is a straight segment.

::: proposition prop:varp-snell (The law of refraction)
Let $A = (0, a)$ and $B = (d, -b)$ with $a, b, d > 0$. Among the paths of two segments from $A$ over a point $(x, 0)$ to $B$, exactly one has the least time. It has $0 < x < d$, and its angles $\alpha_1$, $\alpha_2$ with the vertical satisfy
$$ \frac{\sin\alpha_1}{v_1} = \frac{\sin\alpha_2}{v_2} . $$ {#eq:varp-snell}
:::

::: lean prop:varp-snell
:::

The proof is @exr:varp-snell. For $a = b = 1$, $d = 2$, $v_1 = 1$ and $v_2 = 0.75$ the light crosses at $x = 1.270505$ (@fig:varp-refraction). The sines are $0.785794$ and $0.589345$, with the quotient $4/3$. The time is $3.267251$, against $3.299832$ on the straight line.

::: figure fig:varp-refraction {fig=c8-varp-refraction width=0.65}
The fastest path from $A$ to $B$ when the speed is $1$ above the line and $0.75$ below it. The path bends toward the normal in the slow medium. The dashed segment is shorter, but it takes more time.
:::

In a medium with the speed $v(\mathbf{x})$, the time of light along a curve is $\int \lvert d\mathbf{x}\rvert/v$. For a unit mass in the plane the reduced action is $\int \sqrt{2(E - U)}\,\lvert d\mathbf{x}\rvert$. So the orbits of the energy $E$ are the light rays of a medium where the speed of light is proportional to $1/\sqrt{2(E - U)}$. Where the mass is fast, the light is slow. Maupertuis derived the law of refraction from the sum of $v\,\lvert d\mathbf{x}\rvert$, and so he had to take light to be faster in the denser medium [@maupertuis1744].

Johann Bernoulli used the same analogy in 1697 for the brachistochrone [@bernoulli1697]. The bead at the depth $y$ has the speed $\sqrt{2gy}$. Take a medium of thin layers in which light has this speed. By @eq:varp-snell the quotient $\sin\alpha/\sqrt y$ is the same in all layers. With $\sin\alpha = 1/\sqrt{1 + y'^2}$ this is the first integral $y(1 + y'^2) = \text{const}$. @exr:varp-bernoulli follows his path.

::: pitfall pit:varp-fixed (What stays fixed)
The principles differ in the curves that they compare. A family with a fixed time and free energy tests Hamilton's action, and not the reduced action.

| Principle | Fixed | Stationary |
| --- | --- | --- |
| Hamilton | ends and times | $\int L \, dt$ |
| Maupertuis | ends and energy | $\int \sum_i p_i \, dq^i$ |
| Fermat | ends | $\int \lvert d\mathbf{x}\rvert/v$ |
:::

::: check chk:varp-maupertuis
1. Find $S_0$ and $S$ for a free point of mass $m$ that moves over the distance $d$ with the speed $v$. Express both by $d$, $m$, the energy $E$ and the time $T$.
2. A free point of the energy $E$ goes from $A$ to $B$. In @thm:varp-maupertuis, which varied curves are allowed, and what is their time?
3. Light goes from water, with the speed $0.75$, to air, with the speed $1$. For which angles $\alpha_1$ in the water does @eq:varp-snell have no solution $\alpha_2$?
:::
