---
title: The time between two flips
---

Two integrals of three equations leave one equation with one unknown. It says how long the book waits before it flips.

## One equation for the middle component

Let $I_1 < I_2 < I_3$. Eliminate $\Omega_3$ from @eq:rigb-integrals, and then eliminate $\Omega_1$:
$$ \begin{aligned} I_1(I_3 - I_1)\Omega_1^2 &= 2EI_3 - \lvert\mathbf{M}\rvert^2 - I_2(I_3 - I_2)\Omega_2^2 , \\ I_3(I_3 - I_1)\Omega_3^2 &= \lvert\mathbf{M}\rvert^2 - 2EI_1 - I_2(I_2 - I_1)\Omega_2^2 . \end{aligned} $$ {#eq:rigb-eliminate}
Define $A, B \ge 0$ by
$$ A^2 = \frac{2EI_3 - \lvert\mathbf{M}\rvert^2}{I_2(I_3 - I_2)} , \qquad B^2 = \frac{\lvert\mathbf{M}\rvert^2 - 2EI_1}{I_2(I_2 - I_1)} . $$ {#eq:rigb-ab}
So $\Omega_1 = 0$ where $\lvert\Omega_2\rvert = A$, and $\Omega_3 = 0$ where $\lvert\Omega_2\rvert = B$. The second equation @eq:rigb-euler-components, squared, becomes
$$ \Omega_2'^2 = \sigma^2(A^2 - \Omega_2^2)(B^2 - \Omega_2^2) $$ {#eq:rigb-quadrature-ode}
with the $\sigma$ of @eq:rigb-rate. Moreover $A^2 - B^2$ has the sign of $2EI_2 - \lvert\mathbf{M}\rvert^2$, since
$$ A^2 - B^2 = \frac{(I_3 - I_1)(2EI_2 - \lvert\mathbf{M}\rvert^2)}{I_2(I_3 - I_2)(I_2 - I_1)} . $$ {#eq:rigb-difference}

::: proposition prop:rigb-quadrature (The middle component as an elliptic integral)
Let $I_1 < I_2 < I_3$, and let $\boldsymbol{\Omega}$ be a solution with $A, B > 0$.

1. If $A \ne B$, let $a$ be the smaller and $b$ the larger of the two. Then $\Omega_2$ oscillates between $-a$ and $a$. It is monotone between two successive turning points, and the time between them is
$$ T_f = \int_{-a}^{a}\frac{dx}{\sigma\sqrt{(b^2 - x^2)(a^2 - x^2)}} = \frac{2}{\sigma b}\,K\!\Bigl(\frac ab\Bigr) . $$ {#eq:rigb-flip-time}
The solution has the period $2T_f$.
2. If $A = B$, that is, $\lvert\mathbf{M}\rvert^2 = 2EI_2$, and the solution is not constant, then $\Omega_2(t) = \pm A\tanh\bigl(\sigma A(t - t_0)\bigr)$. It has no turning point, and it needs an infinite time from $-A$ to $A$.
:::

::: proof
Part 1. Let $A > B$, so $a = B$, $b = A$; the other case is the same with $\Omega_1$ and $\Omega_3$ exchanged. By @eq:rigb-eliminate, $\lvert\Omega_2\rvert \le a < b$, so $\Omega_1$ never vanishes and keeps its sign. Put $\Omega_2 = a\sin\alpha$ and $\Omega_3 = \pm\sqrt{I_2(I_2 - I_1)/(I_3(I_3 - I_1))}\;a\cos\alpha$. The second equation @eq:rigb-eliminate says that this is possible with a smooth angle $\alpha(t)$. We choose the sign so that $\alpha' > 0$ at one time. Then @eq:rigb-euler-components gives
$$ \alpha' = \sigma\sqrt{b^2 - a^2\sin^2\alpha} > 0 $$
at all times. So $\alpha$ grows without bound. The component $\Omega_2$ turns back where $\alpha$ is an odd multiple of $\pi/2$. Between two such angles the time is $\int_{-\pi/2}^{\pi/2}d\alpha/\alpha' = \frac{2}{\sigma b}K(a/b)$ with $K$ as in @eq:nwtn-k. The substitution $x = a\sin\alpha$ gives the other integral. After $\alpha$ has grown by $2\pi$, all three components return.

Part 2. Now $\Omega_2' = \pm\sigma(A^2 - \Omega_2^2)$, and the sign is constant as long as $\Omega_1\Omega_3 \ne 0$. By @eq:rigb-eliminate, $\Omega_1\Omega_3 = 0$ means $\lvert\Omega_2\rvert = A$ and $\Omega_1 = \Omega_3 = 0$, which is a constant solution. So the sign never changes, and the solutions of this equation with $\lvert\Omega_2\rvert < A$ are the given ones.
:::

::: lean prop:rigb-quadrature
:::

If $A = 0$ or $B = 0$, the solution is a stationary rotation about the third or the first axis. The elliptic integral in the time is the same function as for the pendulum in Chapter 1.

## Numbers for the book

By a flip we mean the motion of $\Omega_2$ from one turning point to the next, from its largest to its least value or back. So $T_f$ is the time between two successive turning points.

::: example ex:rigb-flip (Starts near the middle axis)
Let $I = (1, 2, 3)$ and $\boldsymbol{\Omega}(0) = (\varepsilon, 1, 0)$ with $\varepsilon > 0$. Then $2E = \varepsilon^2 + 2$ and $\lvert\mathbf{M}\rvert^2 = \varepsilon^2 + 4$, so @eq:rigb-ab gives $A^2 = 1 + \varepsilon^2$ and $B = 1$. Since $\Omega_3(0) = 0$, the start is a turning point with the largest value $\Omega_2 = 1$. The next turning point has $\Omega_2 = -1$. It comes after
$$ T_f = \frac{2\sqrt3}{\sqrt{1 + \varepsilon^2}}\,K\!\Bigl(\frac{1}{\sqrt{1 + \varepsilon^2}}\Bigr) . $$ {#eq:rigb-flip-example}
For $\varepsilon = 10^{-1}, 10^{-2}, 10^{-3}$ this is $12.76$, $20.75$ and $28.73$. A start ten times closer to the axis adds about $2\sqrt3\ln10 = 7.98$. In the unit of time where $\Omega_2(0) = 1$ one turn takes $2\pi$. So even an error of $10^{-3}$ gives fewer than five turns before the book has flipped.
:::

@fig:rigb-flip shows the three components. For most of the time the book turns almost steadily about its middle axis, and the change from $1$ to $-1$ is short.

::: figure fig:rigb-flip {fig=c8-rigb-flip width=0.9}
The components of $\boldsymbol{\Omega}$ for $I = (1, 2, 3)$ and $\boldsymbol{\Omega}(0) = (10^{-3}, 1, 0)$. The middle component jumps between $1$ and $-1$. Its turning points are $T_f = 28.73$ apart.
:::

::: check chk:rigb-quadrature
1. For $I = (1, 2, 3)$ and $\boldsymbol{\Omega}(0) = (1, 1, 1)$ find $A$ and $B$. Which component never vanishes?
2. The start $(0, 1, \varepsilon)$ is also near the middle axis. Which of $A$ and $B$ is larger now, and what does the body turn around?
3. Why does $T_f \to \infty$ as $\varepsilon \to 0$ not contradict the instability of the middle axis?
:::
