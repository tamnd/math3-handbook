---
title: The equations of Laplace and Helmholtz
---

## Heat that flows forever

A source that gives one unit of heat in each unit of time leads to a steady temperature if the heat can escape. The flash at the time $s$ has the effect $K_{t-s}$ at the time $t$. We add up all flashes from the past.

::: proposition prop:pfs-laplace (The Laplacian in three or more dimensions)
Let $n \ge 3$.

1. For $x \ne 0$ the integral of the heat kernel over the time is the function $\Phi$ of @def:pgn-phi:
$$ \int_0^\infty K_t(x) \, dt = \frac{\Gamma(\frac n2 - 1)}{4\pi^{n/2}} \, |x|^{2-n} = \frac{1}{n(n - 2)\omega_n} \, |x|^{2-n} = \Phi(x) . $$ {#eq:pfs-laplace}
2. On $\mathbb{R}^n$ we have $-\Delta\Phi = \delta$ in the sense of distributions.
:::

For part 1 put $s = \frac{|x|^2}{4t}$. Then $dt = -\frac{|x|^2}{4s^2} \, ds$, and
$$ \int_0^\infty K_t(x) \, dt = \int_0^\infty \Big( \frac{s}{\pi|x|^2} \Big)^{n/2} e^{-s} \, \frac{|x|^2}{4s^2} \, ds = \frac{|x|^{2-n}}{4\pi^{n/2}} \int_0^\infty s^{n/2 - 2} e^{-s} \, ds . $$
The last integral is $\Gamma(\frac n2 - 1)$, and it converges at $s = 0$ exactly for $n > 2$. The second form of the constant follows from $n\omega_n = 2\pi^{n/2}/\Gamma(\frac n2)$ and $\Gamma(\frac n2) = (\frac n2 - 1)\Gamma(\frac n2 - 1)$. For part 2, note that $-\Delta K_t = -\partial_t K_t$. So the integral over $t$ is the value at $t = 0$, which is $\delta$, minus the value at $\infty$, which is $0$. @exr:pfs-laplace-proof makes this exact. N8 has the case $n = 3$ of part 1 (@eq:fpde-heat-newton), and Chapter 4 has part 2 in the form of @thm:pgn-newtonian. For $n = 3$, @fig:pfs-laplace shows how the potential fills up.

::: figure fig:pfs-laplace {fig=n9-pfs-laplace width=0.8}
The integrals $\int_0^T K_t(x) \, dt$ in $\mathbb{R}^3$ against $r = |x|$ for $T = \frac1{16}, \frac14, 1, 4$, and their limit $\Phi = \frac{1}{4\pi r}$ (thick). At $r = 1$ the limit is $\frac{1}{4\pi} = 0.0796$. The integral up to $T = 4$ reaches $0.0576$ there, since heat leaves slowly.
:::

In $\mathbb{R}^2$ the heat does not escape fast enough. The kernel falls like $\frac{1}{4\pi t}$ and the integral diverges. The differences converge: for $x \ne 0$ and a unit vector $e$ we get $\int_0^\infty \big( K_t(x) - K_t(e) \big) \, dt = -\frac{1}{2\pi} \log|x| = \Phi(x)$. So the logarithm is what remains after we subtract an infinite constant.

## Vibrations of one frequency

A loudspeaker plays one tone. Look for solutions $U(x, t) = u(x) e^{-ikt}$ of the wave equation in $\mathbb{R}^3$, with $k > 0$. Then $U_{tt} = -k^2 U$, so $-\Delta u - k^2 u = 0$ where there is no source.

::: definition def:pfs-helmholtz (Helmholtz equation and radiation condition)
Let $k > 0$. The equation
$$ -\Delta u - k^2 u = f $$ {#eq:pfs-helmholtz}
on an open set of $\mathbb{R}^3$ is the **Helmholtz equation** with the wave number $k$. Let $u$ be of class $C^1$ outside a ball and $r = |x|$. **Sommerfeld's radiation condition** is
$$ r \Big( \frac{\partial u}{\partial r}(x) - ik \, u(x) \Big) \to 0 \qquad \text{as } r \to \infty , \text{ uniformly in the direction } \frac{x}{r} . $$ {#eq:pfs-sommerfeld}
:::

The symbol $4\pi^2|\xi|^2 - k^2$ vanishes on a whole sphere, and the division has no direct meaning. The opposite sign, $-\Delta u + a^2 u = \delta$ with $a > 0$, had no zero, and N8 found the one tempered solution $\frac{e^{-a|x|}}{4\pi|x|}$ (@prop:tdis-helmholtz). If we put $a = \mp ik$, we get two candidates:
$$ E_k(x) = \frac{e^{ik|x|}}{4\pi|x|} , \qquad \overline{E_k}(x) = \frac{e^{-ik|x|}}{4\pi|x|} . $$ {#eq:pfs-outgoing}
With the factor $e^{-ikt}$ the first is $\frac{e^{ik(|x| - t)}}{4\pi|x|}$. Its crests move away from $0$ with the speed $1$. The second gives $e^{-ik(|x| + t)}$, whose crests move to the center. A loudspeaker sends waves out. How do we see this from $u$ without the time? For $E_k$ we have $\partial_r E_k - ikE_k = -\frac1r E_k$, of the size $\frac{1}{r^2}$. For $\overline{E_k}$ the same expression is about $-2ik\overline{E_k}$, of the size $\frac1r$. The condition @eq:pfs-sommerfeld keeps the first and rejects the second.

::: figure fig:pfs-helmholtz {fig=n9-pfs-helmholtz width=0.95}
The outgoing wave for $k = 2\pi$, so that the wave length is $1$. (a) The values $r \operatorname{Re} \big( E_k e^{-ikt} \big) = \frac{1}{4\pi} \cos k(r - t)$ at the times $0$, $\frac18$ and $\frac14$: the crests move out. (b) The values $r|\partial_r u - iku|$ for $u = E_k$ and for $u = \overline{E_k}$. The first is $\frac{1}{4\pi r}$ and tends to $0$. The second tends to $\frac{2k}{4\pi} = 1$.
:::

::: proposition prop:pfs-helmholtz (The outgoing solution)
Let $k > 0$.

1. $-\Delta E_k - k^2 E_k = \delta$ on $\mathbb{R}^3$.
2. Let $f \in C_c^\infty(\mathbb{R}^3)$. Then $u = E_k * f$ solves the Helmholtz equation @eq:pfs-helmholtz on $\mathbb{R}^3$ and satisfies Sommerfeld's condition @eq:pfs-sommerfeld.
3. This $u$ is the only function of class $C^2$ on $\mathbb{R}^3$ that solves @eq:pfs-helmholtz and satisfies @eq:pfs-sommerfeld. It is enough to assume that $\int_{|x| = R} |\partial_r u - iku|^2 \, dS \to 0$ as $R \to \infty$.
:::

::: proof
*Part 1.* We use the wave kernel. Let $\varphi \in C_c^\infty(\mathbb{R}^3)$ be $0$ for $|x| \ge R$, and let $\chi \in C_c^\infty(\mathbb{R})$ be $1$ on $[-1, R + 1]$. Test $\Box W = \delta$ with $\varphi(x) e^{ikt} \chi(t)$. On the support of $W$ we have $|x| = t$. Where also $\varphi(x) \ne 0$, the time lies in $[0, R]$, and there $\chi = 1$. So
$$ \varphi(0) = \int_0^\infty \frac{1}{4\pi t} \int_{|x| = t} \big( -k^2\varphi - \Delta\varphi \big) e^{ikt} \, dS \, dt = \int_{\mathbb{R}^3} \frac{e^{ik|x|}}{4\pi|x|} \big( -\Delta\varphi - k^2\varphi \big) \, dx . $$

*Part 2.* The equation is @prop:lcvx-solve. Let $f = 0$ outside $B(0, \rho)$, and let $|x| \ge 2\rho$, $|y| \le \rho$ and $z = x - y$. With the unit vectors $x' = \frac{x}{|x|}$ and $z' = \frac{z}{|z|}$ we get
$$ (\partial_r - ik) E_k(x - y) = E_k(z) \Big( ik \, (x' \cdot z' - 1) - \frac{x' \cdot z'}{|z|} \Big) . $$
Here $|z| \ge \frac{|x|}{2}$. Also $|x' - z'| \le \frac{2|y|}{|x|}$ and $1 - x' \cdot z' = \frac12|x' - z'|^2 \le \frac{2\rho^2}{|x|^2}$. So the expression is at most $\frac{C}{|x|^2}$, with $C$ depending on $k$ and $\rho$ only. We multiply by $f(y)$ and integrate. The derivative goes under the integral, since the integrand is smooth for these $x$ and $y$.

*Part 3.* Let $w$ be the difference of two solutions, so $\Delta w = -k^2 w$ on $\mathbb{R}^3$. By @eq:pfs-sommerfeld or by the weaker assumption $J(R) = \int_{|x| = R} |\partial_r w - ikw|^2 \, dS \to 0$. We show that the integral of $|w|^2$ over spheres tends to $0$, and then that $w = 0$ by means over spheres.

The divergence theorem for the field $\bar w \nabla w$ on $B(0, R)$ gives
$$ \int_{|x| = R} \bar w \, \partial_r w \, dS = \int_{B(0, R)} \big( |\nabla w|^2 + \bar w \Delta w \big) \, dx = \int_{B(0, R)} \big( |\nabla w|^2 - k^2|w|^2 \big) \, dx . $$
This is real. Since $|a - ikb|^2 = |a|^2 + k^2|b|^2 - 2k \operatorname{Im}(a\bar b)$, we find $J(R) = \int_{|x| = R} (|\partial_r w|^2 + k^2|w|^2) \, dS$. So $I(R) = \int_{|x| = R} |w|^2 \, dS$ is at most $J(R)/k^2$, and it tends to $0$.

Fix $x_0$, and let $M(r)$ be the mean of $w$ over the sphere $\partial B(x_0, r)$, with $M(0) = w(x_0)$. By @lem:plp-mean-derivative $4\pi r^2 M'(r) = \int_{B(x_0, r)} \Delta w \, dx = -k^2 \int_0^r 4\pi s^2 M(s) \, ds$. So $(r^2 M')' = -k^2 r^2 M$, that is $(rM)'' = -k^2 (rM)$ for $r > 0$. As $r \to 0$, $rM \to 0$ and $(rM)' \to w(x_0)$. Hence $rM(r) = w(x_0) \frac{\sin kr}{k}$. By the Cauchy-Schwarz inequality $4\pi r^2|M(r)|^2 \le \int_{\partial B(x_0, r)} |w|^2 \, dS$. We integrate over $R \le r \le R + \frac\pi k$, where $\int \sin^2 kr \, dr = \frac{\pi}{2k}$:
$$ \frac{4\pi}{k^2} \cdot \frac{\pi}{2k} \, |w(x_0)|^2 \le \int_{R \le |x - x_0| \le R + \pi/k} |w|^2 \, dx \le \int_{R - |x_0|}^{R + \pi/k + |x_0|} I(r) \, dr . $$
The last interval has a fixed length and $I(r) \to 0$. Let $R \to \infty$. So $w(x_0) = 0$.
:::

Without a condition at infinity there are many solutions: $u + ce^{ikx_1}$ is one for each $c$. The size alone does not decide. The function $\frac{\sin k|x|}{|x|}$ solves the equation without a source and tends to $0$ at infinity. It is a sum of an incoming and an outgoing wave.

::: check chk:pfs-helmholtz
1. Which mistake is in this sentence: "By @eq:pfs-laplace, $\Delta\Phi = \delta$"?
2. Which equation does $\frac{\cos k|x|}{4\pi|x|}$ solve on $\mathbb{R}^3$? Is it outgoing?
3. Where does Part 3 fail for $-\Delta u = 0$, that is $k = 0$? Which $u$ satisfy the condition in this case?
:::
