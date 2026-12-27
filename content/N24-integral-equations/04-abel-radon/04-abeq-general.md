---
title: A general kernel
---

Many problems lead to a kernel that looks like Abel's only near the diagonal. In @sec:abeq-support we shall meet the kernel $(t - s)^{-1/2}$ times a polynomial of a root. The method of @sec:abeq-inversion still works, if we do not expect a formula at the end.

::: definition def:abeq-general (General kernel) {lean="none: Mathlib has no Abel equation"}
Let $0 < \alpha < 1$, and let $k$ and $\partial_1 k$ be continuous on $\Delta = \{ 0 \le s \le t \le T \}$, with $k(t, t) \ne 0$ for all $t \in [0, T]$. **Abel's equation with a general kernel** is
$$ \int_0^t \frac{k(t, s)}{(t - s)^\alpha} \, u(s) \, ds = f(t) , \qquad 0 < t < T . $$ {#eq:abeq-general}
:::

The words "$\partial_1 k$ is continuous on $\Delta$" have the same meaning as in @sec:volt-first-kind. For $s < x$ let
$$ L(x, s) = \int_s^x \frac{k(t, s)}{(x - t)^{1 - \alpha} (t - s)^\alpha} \, dt = \int_0^1 k \big( s + (x - s) \tau, s \big) \, (1 - \tau)^{\alpha - 1} \tau^{-\alpha} \, d\tau . $$ {#eq:abeq-second-kernel}
The two forms are equal by the substitution $t = s + (x - s)\tau$. For $k = 1$ this is the constant $\frac{\pi}{\sin \pi\alpha}$ of @eq:abeq-reflection. In general it is a function of $x$ and $s$, but it is not singular any more. @fig:abeq-triangle shows the two integrations.

::: figure fig:abeq-triangle {fig=n24-abeq-triangle width=0.62}
The second integration. The left side of @eq:abeq-general at $t$ is an integral over a vertical segment. We multiply by $(x - t)^{\alpha - 1}$ and integrate over $t$ from 0 to $x$. For a fixed $s$ the point $t$ then runs from $s$ to $x$, along the horizontal segment.
:::

::: theorem thm:abeq-general (Abel's equation with a general kernel) {lean="none: Mathlib has no Abel equation"}
Let $k$ and $\alpha$ be as in @def:abeq-general, let $f \in L^1(0, T)$ and $g(x) = \int_0^x f(t) \, (x - t)^{\alpha - 1} \, dt$.

1. The function $L$ extends to a continuous function on $\Delta$ with $L(s, s) = \frac{\pi}{\sin \pi\alpha} \, k(s, s)$, and $\partial_1 L$ is continuous on $\Delta$. A function $u \in L^1(0, T)$ solves @eq:abeq-general almost everywhere if and only if
$$ \int_0^x L(x, s) \, u(s) \, ds = g(x) \qquad \text{for almost every } x . $$ {#eq:abeq-general-smooth}
2. There is at most one solution in $L^1(0, T)$. It exists if and only if $g$ is equal almost everywhere to an absolutely continuous function $G$ on $[0, T]$ with $G(0) = 0$. This is so for each absolutely continuous $f$.
3. If $f \in C^1[0, T]$ and $f(0) = 0$, then the solution is continuous on $[0, T]$.
:::

::: proof
*Part 1.* Let $B$ be the operator with the kernel $k(t, s) (t - s)^{-\alpha}$, so that @eq:abeq-general is $Bu = f$. By @lem:volt-weak-composition with $m_1 = 1$, $m_2 = k$ and the exponents $\alpha$ and $1 - \alpha$, the operator $\Gamma(\alpha) J^\alpha B$ on $L^1(0, T)$ has the kernel $L$. By @eq:volt-weak-factor $L$ is continuous on $\Delta$. For $x = s$ the factor $k(s, s)$ comes out of the integral @eq:abeq-second-kernel, and $B(\alpha, 1 - \alpha)$ remains.

If $Bu = f$, then $\Gamma(\alpha) J^\alpha B u = \Gamma(\alpha) J^\alpha f$, and this is @eq:abeq-general-smooth. Conversely, @eq:abeq-general-smooth says that $J^\alpha (Bu - f) = 0$ almost everywhere. Apply $J^{1 - \alpha}$: then $J^1(Bu - f) = 0$, and so $Bu = f$ almost everywhere.

Now we differentiate $L$ in $x$. The difference $k(s + (x + h - s)\tau, s) - k(s + (x - s)\tau, s)$ is the integral of $\partial_1 k(\cdot, s)$ over an interval of length $|h| \tau$. Divide it by $h$. The quotient tends to $\tau \, \partial_1 k(s + (x - s)\tau, s)$, and its size is at most $\max |\partial_1 k|$. So by dominated convergence (@thm:mct-dominated)
$$ \partial_1 L(x, s) = \int_0^1 \partial_1 k \big( s + (x - s) \tau, s \big) \, (1 - \tau)^{\alpha - 1} \tau^{1 - \alpha} \, d\tau . $$ {#eq:abeq-second-derivative}
At $x = s$ and $x = T$ this holds for the one-sided derivatives. The function $\partial_1 k$ is uniformly continuous and the weight is integrable, so $\partial_1 L$ is continuous on $\Delta$.

*Part 2.* By part 1, @eq:abeq-general-smooth is an equation of the first kind with $L$ and $\partial_1 L$ continuous and $L(s, s) \ne 0$. For each $u \in L^1(0, T)$ its left side is an absolutely continuous function with the value 0 at 0 (part 3 of @thm:volt-first-kind). So the condition on $g$ is necessary. If it holds, there is exactly one solution (part 2 of @thm:volt-first-kind). If $f$ is absolutely continuous, the proof of @cor:abeq-smooth-data shows that $g$ is absolutely continuous with $g(0) = 0$.

*Part 3.* The same proof gives $g' = \Gamma(\alpha) J^\alpha f'$, and this is continuous. So $g \in C^1[0, T]$ with $g(0) = 0$, and part 1 of @thm:volt-first-kind gives a continuous solution.
:::

The proof is also a method. By @eq:volt-first-to-second the solution satisfies
$$ u(x) + \int_0^x \frac{\partial_1 L(x, s)}{L(x, x)} \, u(s) \, ds = \frac{G'(x)}{L(x, x)} , $$ {#eq:abeq-general-second-kind}
and this equation of the second kind has a resolvent kernel.

::: example ex:abeq-general (A kernel that grows)
Solve $\int_0^t \frac{1 + t - s}{\sqrt{t - s}} \, u(s) \, ds = \sqrt t$. Here $k(t, s) = 1 + t - s$ and $\alpha = \frac12$, so
$$ L(x, s) = \int_0^1 \frac{1 + (x - s)\tau}{\sqrt{\tau (1 - \tau)}} \, d\tau = \pi + \frac\pi2 (x - s) , \qquad g(x) = \int_0^x \frac{\sqrt t}{\sqrt{x - t}} \, dt = \frac\pi2 x . $$
We used $B(\frac12, \frac12) = \pi$ and $B(\frac12, \frac32) = \frac\pi2$. The equation @eq:abeq-general-second-kind is $u(x) + \frac12 \int_0^x u(s) \, ds = \frac12$. So $u(0) = \frac12$ and $u' = -\frac12 u$, and $u(t) = \frac12 e^{-t/2}$.

The program of @alg:abeq-invert takes the values of $k$ in the middle of each step. On $[0, 1]$ the largest error is $0.0115$ for 10 steps, $0.0060$ for 20, $0.0031$ for 40 and $0.0015$ for 80. The largest error is in the first step. There the program gives $\frac{1}{2 + h}$, and the exact value in the middle of the step is $\frac12 e^{-h/4}$. The difference is about $\frac h8$, so half the step gives half the error.
:::

::: pitfall pit:abeq-corner (A kernel that is not smooth at 0)
The equation $\int_0^t \frac{u(s)}{\sqrt{t^2 - s^2}} \, ds = f(t)$ has $\alpha = \frac12$ and $k(t, s) = \frac{1}{\sqrt{t + s}}$. This function is not bounded at the corner $(0, 0)$ of $\Delta$, so @thm:abeq-general does not apply on $[0, T]$. The substitution $x = t^2$, $y = s^2$ helps. It gives Abel's equation for the function $\frac{u(\sqrt y)}{2 \sqrt y}$.
:::

::: check chk:abeq-general
1. Let $\partial_1 k(s, s) = c$ for some $s$. Compute $\partial_1 L(s, s)$.
2. Find the number $c$ for which $u = 1$ solves $\int_0^t \frac{t - cs}{\sqrt{t - s}} \, u(s) \, ds = 0$. Which hypothesis of @def:abeq-general fails?
3. Let $k(t, s) = e^{\lambda(t - s)}$. Solve @eq:abeq-general with the function $e^{-\lambda t} f(t)$, without @thm:abeq-general.
:::
