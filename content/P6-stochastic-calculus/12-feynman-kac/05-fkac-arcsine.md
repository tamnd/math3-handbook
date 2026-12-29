---
title: "The arcsine law again"
---

Kac's method finds the law of the time $A_t$ of @eq:fkac-time-above. The potential $V = \lambda \mathbf{1}_{(0, \infty)}$ gives the weight $e^{-\lambda A_t}$, and a factor $e^{-\alpha t}$ removes the time. As $V$ is not continuous, the proof smooths the solution.

::: proposition prop:fkac-kac-transform (Kac's transform)
Let $B$ start at $0$, and let $\alpha > 0$ and $\lambda \ge 0$. Then
$$ \begin{aligned} &\int_0^\infty e^{-\alpha t} \, \mathbb{E} \, e^{-\lambda A_t} \, dt \\ &= \frac{1}{\sqrt{\alpha (\alpha + \lambda)}} . \end{aligned} $$ {#eq:fkac-kac-transform}
:::

::: proof
*Step 1: the equation on two half lines.* Let $W(x) = \alpha + \lambda \mathbf{1}\{x > 0\}$, $\beta = \sqrt{2(\alpha + \lambda)}$ and $\gamma = \sqrt{2 \alpha}$. The bounded function
$$ \begin{aligned} \phi(x) &= \frac{1}{\alpha + \lambda} + A e^{-\beta x} \quad (x \ge 0) , \\ \phi(x) &= \frac1\alpha + C e^{\gamma x} \quad (x < 0) \end{aligned} $$
solves $\frac12 \phi'' - W \phi = -1$ on each half line. The constants that make $\phi$ and $\phi'$ continuous at $0$, with $\frac{1}{\alpha + \lambda} + A = \frac1\alpha + C$ and $-\beta A = \gamma C$, are
$$ \begin{gathered} A = \frac{\lambda \gamma}{\alpha (\alpha + \lambda)(\beta + \gamma)} , \\ C = -\frac{\beta}{\gamma} A . \end{gathered} $$
Then $\phi \in C^1(\mathbb{R})$, and $\phi''$ is bounded and continuous off $0$. With $\alpha = \gamma^2/2$ and $\alpha + \lambda = \beta^2/2$,
$$ \begin{aligned} \phi(0) &= \frac{2}{\beta^2} + \frac{2 (\beta - \gamma)}{\gamma \beta^2} \\ &= \frac{2}{\beta \gamma} = \frac{1}{\sqrt{\alpha (\alpha + \lambda)}} . \end{aligned} $$

*Step 2: smoothing.* Let $\rho_n(y) = n \rho(n y)$ with $\rho \in C^\infty_c$, $\rho \ge 0$, support in $[-1, 1]$ and $\int \rho = 1$, and let $\phi_n = \phi * \rho_n$. Then $\phi_n' = \phi' * \rho_n$, and $\phi_n'' = \phi'' * \rho_n$ with $\phi''$ taken off $0$, since in an integration by parts on the two sides of the jump the boundary terms cancel, as $\phi'$ is continuous. So $\phi_n$, $\phi_n'$, $\phi_n''$ are bounded uniformly in $n$, and $\phi_n \to \phi$ uniformly. Let
$$ \begin{aligned} e_n &= \tfrac12 \phi_n'' - W \phi_n + 1 \\ &= \tfrac12 (\phi'' * \rho_n - \phi'') - W (\phi_n - \phi) \quad \text{off } 0 . \end{aligned} $$
Then $e_n$ is bounded uniformly in $n$, and $e_n(x) \to 0$ for $x \ne 0$.

*Step 3: Itô's formula.* Let $Z_t = e^{-\alpha t - \lambda A_t}$, so $dZ_t = -W(B_t) Z_t \, dt$. Itô's formula (@thm:itof-ito) and the product rule (@thm:itof-product) give
$$ \begin{aligned} d\big( Z_t \phi_n(B_t) \big) &= Z_t \big( -1 + e_n(B_t) \big) \, dt \\ &\quad + Z_t \phi_n'(B_t) \, dB_t . \end{aligned} $$
The $dB$ integral has mean $0$ (@cor:itoi-isometry), so
$$ \begin{aligned} \mathbb{E} \, Z_t \phi_n(B_t) - \phi_n(0) &= -\int_0^t \mathbb{E} Z_s \, ds \\ &\quad + \mathbb{E} \int_0^t Z_s e_n(B_s) \, ds . \end{aligned} $$
As $\mathbb{P}(B_s = 0) = 0$ for $s > 0$, Fubini's theorem gives $e_n(B_s) \to 0$ for almost all $(s, \omega)$, and the last term tends to $0$ by dominated convergence. Hence $\mathbb{E} \, Z_t \phi(B_t) - \phi(0) = -\int_0^t \mathbb{E} Z_s \, ds$. As $t \to \infty$, $0 < Z_t \le e^{-\alpha t}$ gives $\phi(0) = \int_0^\infty \mathbb{E} Z_s \, ds$, which is @eq:fkac-kac-transform.
:::

Step 1 is the Laplace transform in $t$ of Kac's equation in @sec:fkac-opening. Since $\phi''$ jumps at $0$, Itô's formula does not apply to $\phi$ itself, and Step 2 smooths it.

::: theorem thm:fkac-arcsine (The arcsine law)
For $0 \le a \le 1$, $\mathbb{P}(A_1 \le a) = \frac{2}{\pi} \arcsin \sqrt a$.
:::

::: proof
By scaling (@thm:brown-invariance), $A_t = t \int_0^1 \mathbf{1}\{B_{tu} > 0\} \, du$ has the law of $t A_1$. With Fubini's theorem, @eq:fkac-kac-transform with $\alpha = 1$ becomes
$$ \begin{aligned} &\mathbb{E} \int_0^\infty e^{-t (1 + \lambda A_1)} \, dt \\ &\qquad = \mathbb{E} \, \frac{1}{1 + \lambda A_1} \\ &\qquad = \frac{1}{\sqrt{1 + \lambda}} , \qquad \lambda \ge 0 . \end{aligned} $$
Let $\mu$ be the law of $A_1$ and $\nu$ the arcsine law of @eq:fkac-arcsine. With $a = \sin^2 \theta$, $\nu(da) = \frac2\pi \, d\theta$ on $(0, \pi/2)$, and with $v = \tan\theta$,
$$ \begin{aligned} &\int \frac{\nu(da)}{1 + \lambda a} \\ &\qquad = \frac2\pi \int_0^{\pi/2} \frac{d\theta}{1 + \lambda \sin^2 \theta} \\ &\qquad = \frac2\pi \int_0^\infty \frac{dv}{1 + (1 + \lambda) v^2} \\ &\qquad = \frac{1}{\sqrt{1 + \lambda}} . \end{aligned} $$
So $\int (1 + \lambda a)^{-1} \, d\mu = \int (1 + \lambda a)^{-1} \, d\nu$ for $\lambda \ge 0$. For $0 \le \lambda < 1$, $(1 + \lambda a)^{-1} = \sum_k (-\lambda)^k a^k$ uniformly on $[0, 1]$, so the power series $\sum_k (-\lambda)^k m_k$ and $\sum_k (-\lambda)^k n_k$ in the moments of $\mu$ and $\nu$ agree on $[0, 1)$, and $m_k = n_k$ for all $k$. By the theorem of Weierstrass (@thm:sw-weierstrass), $\int g \, d\mu = \int g \, d\nu$ for every continuous $g$ on $[0, 1]$. Continuous functions $g_k$ decrease to $\mathbf{1}_{[0, a]}$, so by dominated convergence (@thm:mct-dominated) $\mu[0, a] = \nu[0, a] = \frac2\pi \arcsin \sqrt a$.
:::

P4 proved the same law by counting paths (@prop:dnsk-arcsine). This proof computes a transform with an equation, as Kac did. @fig:fkac-kac compares @eq:fkac-kac-transform with a simulation.

::: figure fig:fkac-kac {fig=p6-fkac-kac width=0.75}
Kac's transform $1/\sqrt{1 + \lambda}$ of @eq:fkac-kac-transform with $\alpha = 1$, for $0 \le \lambda \le 10$ (curve), and the estimates $\mathbb{E} \, e^{-\lambda T A_1}$ by `KacSimulated` with the seed $127$ at $\lambda = 0.5$, $1$, $2$, $4$ and $8$ (dots), with bars of two standard errors. Here $T$ is exponential with the mean $1$, independent of the path, and $A_1$ is the grid fraction of $4000$ paths with $2^{12}$ steps. The dots lie slightly above the curve, by $1.7$ to $2.4$ standard errors.
:::

If $T$ is exponential with the rate $\alpha$ and independent of $B$, then $A_T$ has the law of $T A_1$, so the left side of @eq:fkac-kac-transform is $\frac1\alpha \mathbb{E} \, e^{-\lambda T A_1}$. The same paths serve all five values of $\lambda$, so the five errors are strongly correlated, and here they all have the same sign.

::: check chk:fkac-arcsine
1. Check that $\phi(x) \to 1/(\alpha + \lambda)$ as $x \to \infty$ and $\phi(x) \to 1/\alpha$ as $x \to -\infty$. Explain the two limits with the paths: a path that starts far to the right stays there for a long time.
2. Expand @eq:fkac-kac-transform with $\alpha = 1$ to the first order in $\lambda$, and deduce $\mathbb{E} A_1 = \frac12$ again.
:::
