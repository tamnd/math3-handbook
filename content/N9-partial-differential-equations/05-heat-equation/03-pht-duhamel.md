---
title: Sources
---

## A source is many starts

Now heat is produced inside the body, at the rate $f(x, t)$. We look for the solution of
$$ u_t = \Delta u + f \ \text{ for } t > 0 , \qquad u(x, 0) = 0 . $$ {#eq:pht-source}
In the short time from $s$ to $s + ds$ the source adds the temperature $f(y, s) \, ds$ at the point $y$. From then on this amount spreads as if it were a start at the time $s$. At the time $t$ it has spread for the time $t - s$, and gives $\int K_{t-s}(x - y) f(y, s) \, dy \, ds$ at $x$. We add over all $s$:
$$ u(x, t) = \int_0^t \int_{\mathbb{R}^n} K_{t-s}(x - y) f(y, s) \, dy \, ds . $$ {#eq:pht-duhamel}

::: definition def:pht-duhamel (Duhamel's principle)
**Duhamel's principle** treats a linear equation of evolution with a source $f$ and the start $0$. It says that the solution is the integral over $s$ of the solutions without a source that start at the time $s$ with the data $f(\cdot, s)$.
:::

For linear systems of ordinary differential equations this is the formula of variation of constants, $\int_0^t e^{(t - s)A} \mathbf{b}(s) \, ds$ (@thm:lsys-variation-constants). Chapter 6 uses the principle for the wave equation. @fig:pht-duhamel shows it with four starts.

::: figure fig:pht-duhamel {fig=n9-pht-duhamel width=0.8}
The source $f(x, s) = e^{-x^2}$ for $0 \le s \le 2$, and the temperature at $t = 2$. The source is replaced by four starts with the data $\frac12 e^{-x^2}$ at the times $s = \frac14, \frac34, \frac54, \frac74$. The thin curves are the sums of the first one, two, three and four starts. The thick curve is the exact temperature @eq:pht-duhamel. At $x = 0$ the four starts give $0.984$, and the exact value is $1$.
:::

::: example ex:pht-duhamel (Two sources)
Let $n = 1$. For $f(x, t) = \cos x$ the start $\cos x$ at the time $s$ has become $e^{-(t - s)} \cos x$. So $u(x, t) = \int_0^t e^{-(t-s)} \, ds \, \cos x = (1 - e^{-t}) \cos x$. As $t \to \infty$ this tends to $\cos x$, a solution of $-u_{xx} = \cos x$.

For $f(x, t) = e^{-x^2}$, @eq:pht-gaussian-solution gives $u(0, t) = \int_0^t \frac{dr}{\sqrt{1 + 4r}} = \frac12 \big( \sqrt{1 + 4t} - 1 \big)$ with $r = t - s$. At $t = 2$ this is $1$. The temperature at $0$ grows without a bound, like $\sqrt t$.
:::

## The proof

The kernel $K_{t-s}(x - y)$ is large near $y = x$ when $s$ is close to $t$. Its derivatives are worse. We have $\int |\partial_t K_r(z)| \, dz = \frac{c}{r}$ with a constant $c > 0$, and $\frac1r$ is not integrable near $r = 0$. So we may not differentiate @eq:pht-duhamel twice under the integral. The way out is to put one derivative on $f$. The first derivatives of the kernel are integrable up to $r = 0$:
$$ \int_{\mathbb{R}^n} |\partial_{z_i} K_r(z)| \, dz = \frac{1}{2r} \int_{\mathbb{R}^n} |z_i| K_r(z) \, dz = \frac{1}{\sqrt{\pi r}} . $$ {#eq:pht-kernel-gradient}
Indeed, after the integration over the other variables the last integral is $2 \int_0^\infty \frac{z}{\sqrt{4\pi r}} e^{-z^2/(4r)} \, dz = \frac{4r}{\sqrt{4\pi r}}$.

::: theorem thm:pht-duhamel (Duhamel's formula)
Let $f$ be continuous and bounded on $\mathbb{R}^n \times [0, \infty)$, with partial derivatives $f_{x_1}, \dots, f_{x_n}$ that are continuous and bounded there. Let $u$ be given by @eq:pht-duhamel for $t > 0$, and let $u(x, 0) = 0$.

1. $u$ is continuous on $\mathbb{R}^n \times [0, \infty)$, and $|u(x, t)| \le t \sup |f|$.
2. The derivatives $u_t$, $u_{x_i}$ and $u_{x_i x_j}$ exist and are continuous on $\mathbb{R}^n \times (0, \infty)$.
3. $u_t = \Delta u + f$ on $\mathbb{R}^n \times (0, \infty)$.
:::

::: proof
Let $|f| \le F$ and $|f_{x_i}| \le F_1$ for all $i$. The plan. Step 1 bounds $u$. Step 2 computes the derivatives in $x$, with one derivative on the kernel and one on $f$. Step 3 shows that they are continuous. Step 4 cuts off the last short time $\varepsilon$, computes the derivative in $t$, and lets $\varepsilon \to 0$.

Step 1. For $0 \le s < t$ let
$$ h(x, t, s) = \int_{\mathbb{R}^n} K_{t-s}(x - y) f(y, s) \, dy = \int_{\mathbb{R}^n} K_{t-s}(z) f(x - z, s) \, dz . $$ {#eq:pht-one-start}
This is the solution that starts at the time $s$ with the data $f(\cdot, s)$. By part 4 of @thm:pht-cauchy, $|h| \le F$. So $u(x, t) = \int_0^t h(x, t, s) \, ds$ satisfies $|u| \le tF$, which also shows that $u$ is continuous at the points with $t = 0$.

Step 2. In the second form of $h$ we may differentiate under the integral, since $|f_{x_i}| \le F_1$ and $K_{t-s}$ is integrable. So
$$ h_{x_i}(x, t, s) = \int_{\mathbb{R}^n} K_{t-s}(x - y) f_{x_i}(y, s) \, dy , \qquad |h_{x_i}| \le F_1 . $$
This is again of the form of @thm:pht-cauchy, with the bounded continuous data $f_{x_i}(\cdot, s)$. Hence
$$ h_{x_i x_j}(x, t, s) = \int_{\mathbb{R}^n} \partial_{x_j} K_{t-s}(x - y) \, f_{x_i}(y, s) \, dy , \qquad |h_{x_i x_j}| \le \frac{F_1}{\sqrt{\pi(t - s)}} $$ {#eq:pht-second-derivative}
by @eq:pht-kernel-gradient. Both bounds are integrable over $0 < s < t$ and do not depend on $x$. By @thm:mct-parameter-derivative, used twice, $u_{x_i} = \int_0^t h_{x_i} \, ds$ and $u_{x_i x_j} = \int_0^t h_{x_i x_j} \, ds$.

Step 3. Put $r = t - s$ and $z = x - y$. Then
$$ u_{x_i x_j}(x, t) = \int_0^\infty \int_{\mathbb{R}^n} \mathbf{1}_{\{r < t\}} \, \partial_{z_j} K_r(z) \, f_{x_i}(x - z, t - r) \, dz \, dr . $$
Let $t \le T$. The integrand is at most $F_1 \, |\partial_{z_j} K_r(z)|$ for $r < T$ and $0$ for $r \ge T$. This function is integrable, since its integral is $F_1 \int_0^T \frac{dr}{\sqrt{\pi r}} = 2F_1 \sqrt{T/\pi}$. For fixed $(r, z)$ with $r \ne t_0$ the integrand is continuous in $(x, t)$ at $(x_0, t_0)$. So $u_{x_i x_j}$ is continuous by @thm:mct-parameter-continuity. The same argument with $K_r$ in place of $\partial_{z_j} K_r$ gives the continuity of $u$ and $u_{x_i}$.

Step 4. Fix $0 < t_0 < T$, let $0 < \varepsilon < t_0$, and for $t_0 \le t \le T$ put
$$ u_\varepsilon(x, t) = \int_0^{t - \varepsilon} h(x, t, s) \, ds . $$
Here $t - s \ge \varepsilon$, so the kernel has no singularity. By @thm:pht-cauchy $h_t = \Delta h$, with the Laplacian in $x$. The functions $h$ and $h_t$ are continuous in $(t, s)$ for $s \le t - \varepsilon$, by dominated convergence with the bound @eq:pht-envelope. So we may differentiate under the integral, and the chain rule, for the upper limit and the integrand, gives
$$ \partial_t u_\varepsilon(x, t) = h(x, t, t - \varepsilon) + \int_0^{t - \varepsilon} \Delta h(x, t, s) \, ds . $$ {#eq:pht-cut-derivative}

Let $\varepsilon \to 0$, for a fixed $x$. By @eq:pht-second-derivative the integral differs from $\int_0^t \Delta h \, ds = \Delta u(x, t)$ by at most $nF_1 \int_0^\varepsilon \frac{dr}{\sqrt{\pi r}} = 2nF_1 \sqrt{\varepsilon/\pi}$. The first term is
$$ h(x, t, t - \varepsilon) = \int_{\mathbb{R}^n} K_\varepsilon(z) f(x - z, t - \varepsilon) \, dz . $$
It tends to $f(x, t)$ uniformly for $t_0 \le t \le T$. To see this, use the uniform continuity of $f$ on a compact set for $|z| \le \delta$, and the bound $2F \int_{|z| > \delta} K_\varepsilon \, dz$ for the rest, as in @eq:pht-near-far.

So $\partial_t u_\varepsilon \to \Delta u + f$ uniformly on $[t_0, T]$, and $|u_\varepsilon - u| \le \varepsilon F$. By @thm:uniform-limit-derivative, $u_t$ exists and is $\Delta u + f$. This function is continuous by Step 3.
:::

The theorem asks for one derivative of $f$ in $x$ and for none in $t$. If $f$ is only continuous, $u$ may fail to have second derivatives. The formula still makes sense then, and it is taken as the definition of a solution in a weaker sense.

Let $g$ be as in @thm:pht-cauchy and continuous, let $0 < T < T_a$, and let $f$ be as in @thm:pht-duhamel. By linearity, for $t \le T$ the problem $u_t = \Delta u + f$ with $u(x, 0) = g(x)$ has the solution
$$ u(x, t) = \int_{\mathbb{R}^n} K_t(x - y) g(y) \, dy + \int_0^t \int_{\mathbb{R}^n} K_{t-s}(x - y) f(y, s) \, dy \, ds . $$ {#eq:pht-full-solution}

::: check chk:pht-duhamel
1. Solve $u_t = u_{xx} + e^{-t} \cos x$ with $u(x, 0) = 0$.
2. Where does the proof use that $f_{x_i}$ is bounded?
3. The source $f(x, t) = 1$ gives $u = t$. Which terms of @eq:pht-cut-derivative are not $0$ in this case?
:::
