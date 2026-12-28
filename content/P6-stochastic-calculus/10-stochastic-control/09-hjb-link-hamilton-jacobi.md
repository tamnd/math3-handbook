---
title: "Link: the Hamilton-Jacobi equation"
---

This section connects the chapter with the Hamilton-Jacobi equation of Chapter N9. Nothing in this volume depends on it.

## The Hopf-Lax formula as a value function {#sec:hjb-link-hopf-lax link=N9}

Chapter N9 solves $u_t + H(\nabla u) = 0$ with $u(x, 0) = g(x)$, for a convex and superlinear $H$ with the Legendre transform $L$, by the Hopf-Lax formula $u(x, t) = \min_y \{ t L((x - y)/t) + g(y) \}$ (@thm:phj-hopf-lax). The formula is the value of a control problem without noise. We show this for $H(p) = L(p) = \frac12 \lvert p \rvert^2$, where all steps are explicit.

Take $\sigma = 0$, $b(x, u) = u$ with $U = \mathbb{R}^n$, the running cost $f(x, u) = \frac12 \lvert u \rvert^2$ and a Lipschitz final cost $g$. A control is now a deterministic function $u$ with $\int_s^T \lvert u_r \rvert^2 \, dr < \infty$, and the state is $X_r = x + \int_s^r u$. The infimum in @eq:hjb-hjb is $\inf_u (u \cdot p + \frac12 \lvert u \rvert^2) = -\frac12 \lvert p \rvert^2$, at $u = -p$. So the equation is $\partial_s v - \frac12 \lvert \nabla v \rvert^2 = 0$, and $u(x, t) = v(T - t, x)$ solves the equation of N9 with the time to go $t = T - s$.

The value is the Hopf-Lax formula. With $t = T - s$ and $y = X_T$, the inequality of Cauchy and Schwarz gives $\lvert y - x \rvert^2 = \lvert \int_s^T u \rvert^2 \le t \int_s^T \lvert u \rvert^2$, so the cost is at least $\lvert x - y \rvert^2/(2t) + g(y)$. The constant control $u = (y - x)/t$ attains this bound. Taking the infimum over $y$,
$$ v(s, x) = \min_{y \in \mathbb{R}^n} \Big\{ \frac{\lvert x - y \rvert^2}{2 t} + g(y) \Big\} , $$
which is $t L((x - y)/t) + g(y)$ minimized over $y$. The optimal paths are the straight lines of N9, the characteristics, and the corners of $u$ appear where two straight lines reach the same point with the same cost.

## The vanishing viscosity limit {#sec:hjb-link-vanishing link=N9}

Now add the noise $\sqrt{\varepsilon} \, dB$ to the state. The equation becomes $\partial_s v + \frac{\varepsilon}{2} \Delta v - \frac12 \lvert \nabla v \rvert^2 = 0$, with a term of the second order. The substitution of Hopf [@hopf1950] and Cole [@cole1951], $v = -\varepsilon \log \psi$, removes the square of the gradient: $\psi$ solves the backward heat equation $\partial_s \psi + \frac{\varepsilon}{2} \Delta \psi = 0$ with $\psi(T, \cdot) = e^{-g/\varepsilon}$ (@exr:hjb-cole-hopf). So
$$ v_\varepsilon(s, x) = -\varepsilon \log \mathbb{E} \exp\Big( -\frac{g(x + \sqrt{\varepsilon} \, B_t)}{\varepsilon} \Big) , \qquad t = T - s . $$ {#eq:hjb-cole-hopf}
The mean is an integral of $\exp(-(g(y) + \lvert y - x \rvert^2/(2t))/\varepsilon)$ against $dy/(2 \pi \varepsilon t)^{n/2}$. As $\varepsilon \to 0$, the integral is dominated by the points where the exponent is smallest, and $v_\varepsilon$ tends to the Hopf-Lax formula.

::: example ex:hjb-vanishing (The data $\lvert y \rvert$)
Let $n = 1$, $g(y) = \lvert y \rvert$ and $t = 1$. Splitting the mean at $x + \sqrt{\varepsilon} B_1 = 0$ and completing the square in each half gives
$$ v_\varepsilon(x) = -\frac12 - \varepsilon \log \Big[ e^{-x/\varepsilon} \, \Phi\Big( \frac{x - 1}{\sqrt{\varepsilon}} \Big) + e^{x/\varepsilon} \, \Phi\Big( -\frac{x + 1}{\sqrt{\varepsilon}} \Big) \Big] , $$
where $\Phi$ is the standard normal distribution function. The Hopf-Lax formula gives $x^2/2$ for $\lvert x \rvert \le 1$ and $\lvert x \rvert - \frac12$ for $\lvert x \rvert > 1$. At $x = 0$, $v_\varepsilon(0) = -\frac12 - \varepsilon \log (2 \Phi(-1/\sqrt{\varepsilon}))$ is $0.6479$, $0.1460$ and $0.0254$ for $\varepsilon = 1$, $0.1$ and $0.01$ (@fig:hjb-vanishing).
:::

::: figure fig:hjb-vanishing {fig=p6-hjb-vanishing width=0.75}
The value $v_\varepsilon$ of @ex:hjb-vanishing on $[-2, 2]$ for $\varepsilon = 1$ (dotted), $0.1$ (dashed) and $0.01$ (dash-dot), above the Hopf-Lax solution $\min_y \{ (x - y)^2/2 + \lvert y \rvert \}$ (solid). As $\varepsilon$ decreases, the curves fall to the Hopf-Lax solution.
:::

The limit of $v_\varepsilon$ is a viscosity solution, by the result of Crandall and Lions quoted in @sec:hjb-viscosity, and the uniqueness theorem of N9 (@thm:phj-unique) shows by other means that the Hopf-Lax formula is the right solution. So the two chapters pick the same solution, one by semiconcavity and one by touching with test functions.
