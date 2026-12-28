---
title: The nonhomogeneous problem
---

Now the right side $g$ is not 0. We divide the equation $\Phi^+ = G\Phi^- + g$ by $X^+ = GX^-$:
$$ \frac{\Phi^+}{X^+} - \frac{\Phi^-}{X^-} = \frac{g}{X^+} . $$ {#eq:rhpr-divide}
This is the jump problem of Chapter 6 for the function $\frac{\Phi}{X}$. One solution is the Cauchy integral of $\frac{g}{X^+}$. If $X$ grows at $\infty$, the product with $X$ may be too large there. This is where conditions on $g$ come from.

Let $0 \in D$, $0 < \alpha < 1$, $G \in C^\alpha(\Gamma)$ without zeros, and $g \in C^\alpha(\Gamma)$. Let $X$ be the canonical solution. The function $\frac{1}{X^+}$ is in $C^\alpha(\Gamma)$, so
$$ \Psi(z) = \frac{1}{2\pi i} \int_\Gamma \frac{g(\tau)}{X^+(\tau)} \, \frac{d\tau}{\tau - z} , \qquad \mu_m = \int_\Gamma \frac{g(\tau) \, \tau^m}{X^+(\tau)} \, d\tau \quad (m \ge 0) $$ {#eq:rhpr-moments}
are a Cauchy integral with a Hölder density and its *moments*. The moments appear in the series of $\Psi$ at $\infty$. If $|z| > \max_{\tau \in \Gamma} |\tau|$, then $\frac{1}{\tau - z} = -\sum_{m \ge 0} \frac{\tau^m}{z^{m+1}}$, and the series converges uniformly in $\tau$. So
$$ \Psi(z) = -\frac{1}{2\pi i} \sum_{m=0}^\infty \frac{\mu_m}{z^{m+1}} . $$ {#eq:rhpr-moment-series}

::: theorem thm:rhpr-nonhomogeneous (The nonhomogeneous problem) {lean="none: rests on thm:rhpr-canonical and on the jump formulas, which are not in Mathlib"}
Let $G$, $g$, $X$ and $\Psi$ be as above and $\kappa = \operatorname{wind} G$.

1. The solutions of $\Phi^+ = G\Phi^- + g$ are the functions
$$ \Phi = X \, (\Psi + P) \qquad \text{with a polynomial } P . $$ {#eq:rhpr-general}
Their limits $\Phi^+$ and $\Phi^-$ are in $C^\alpha(\Gamma)$.
2. Let $\kappa \ge -1$. For each $g$ there is a solution that is bounded at $\infty$. All of them are given by @eq:rhpr-general with $\deg P \le \kappa$, where $\deg P \le -1$ means that $P = 0$. So there are $\kappa + 1$ free constants, and for $\kappa = -1$ there is exactly one solution.
3. Let $\kappa \le -2$. There is a solution that is bounded at $\infty$ if and only if $\mu_m = 0$ for $m = 0, 1, \ldots, -\kappa - 2$. These are $-\kappa - 1$ conditions. Then $\Phi = X\Psi$ is the only one.
4. For solutions with $\Phi(\infty) = 0$ the number $\kappa$ takes the place of $\kappa + 1$. If $\kappa \ge 0$, there is a solution for each $g$, and $\deg P \le \kappa - 1$. If $\kappa \le -1$, there is a solution if and only if $\mu_m = 0$ for $m = 0, \ldots, -\kappa - 1$. These are $-\kappa$ conditions, and $\Phi = X\Psi$ is the only solution.
5. The conditions are independent: for given numbers $\nu_0, \ldots, \nu_r$ there is a $g \in C^\alpha(\Gamma)$ with $\mu_m = \nu_m$ for $m = 0, \ldots, r$.
:::

The plan of the proof has four steps:

1. We check that $X\Psi$ solves the problem.
2. The difference of two solutions solves the homogeneous problem, so @thm:rhpr-homogeneous gives all solutions of finite degree.
3. We compare the powers of $z$ in $\Psi + P$ with the growth of $X$ at $\infty$. This decides which solutions are bounded.
4. For the independence we choose $g$ as $X^+$ times negative powers of $\tau$.

::: proof
*Step 1.* The density $\frac{g}{X^+}$ is in $C^\alpha(\Gamma)$. So by @thm:plem-sokhotski-plemelj $\Psi^+ - \Psi^- = \frac{g}{X^+}$, and
$$ (X\Psi)^+ = X^+ \Psi^- + g = G X^- \Psi^- + g = G \, (X\Psi)^- + g . $$
By @thm:plem-privalov the limits of $\Psi$ are in $C^\alpha(\Gamma)$, and so are those of $X\Psi$. Since $\Psi$ tends to 0 at $\infty$, $X\Psi$ has finite degree there.

*Step 2.* If $\Phi$ is a solution, then $\Phi - X\Psi$ solves the homogeneous problem. By @thm:rhpr-homogeneous it is $XP$. Conversely, each $X\Psi + XP$ is a solution. This is part 1.

*Step 3.* Since $z^\kappa X(z) \to 1$, the function $\Phi = X(\Psi + P)$ is bounded at $\infty$ if and only if $z^{-\kappa} (\Psi(z) + P(z))$ is bounded there. The expansion of $\Psi + P$ at $\infty$ has the positive powers and the constant of $P$, and the negative powers of @eq:rhpr-moment-series. The product with $z^{-\kappa}$ is bounded exactly when $\Psi + P$ has no power $z^j$ with $j > \kappa$.

- For $\kappa \ge -1$ this means that $\deg P \le \kappa$, and for $\kappa = -1$ that $P = 0$. There is no condition on $\Psi$.
- For $\kappa \le -2$ it means that $P = 0$ and that the powers $z^{-1}, z^{-2}, \ldots, z^{\kappa + 1}$ do not appear in $\Psi$. The power $z^{-m-1}$ has the coefficient $-\frac{\mu_m}{2\pi i}$, so $\mu_m = 0$ for $0 \le m \le -\kappa - 2$.

This proves parts 2 and 3. For $\Phi(\infty) = 0$ the product with $z^{-\kappa}$ must tend to 0, so the power $z^\kappa$ is not allowed either. For $\kappa \ge 0$ this is $\deg P \le \kappa - 1$. For $\kappa \le -1$ it gives $P = 0$ and the additional condition with $m = -\kappa - 1$. This is part 4.

*Step 4.* Let $g(\tau) = \frac{X^+(\tau)}{2\pi i} \sum_{j=0}^r \nu_j \tau^{-j-1}$. This function is in $C^\alpha(\Gamma)$. Since $0 \in D$, the integral $\int_\Gamma \tau^{m - j - 1} \, d\tau$ is $2\pi i$ for $j = m$ and 0 for the other $j$. So $\mu_m = \nu_m$.
:::

The table collects the counts. In each line and each column the number of free constants minus the number of conditions is the same expression, $\kappa + 1$ or $\kappa$ (@fig:rhpr-count).

| | $\Phi$ bounded at $\infty$: constants | conditions on $g$ | $\Phi(\infty) = 0$: constants | conditions on $g$ |
| --- | --- | --- | --- | --- |
| $\kappa \ge 0$ | $\kappa + 1$ | 0 | $\kappa$ | 0 |
| $\kappa = -1$ | 0 | 0 | 0 | 1 |
| $\kappa \le -2$ | 0 | $-\kappa - 1$ | 0 | $-\kappa$ |

::: figure fig:rhpr-count {fig=n24-rhpr-count width=0.95}
The number of free constants (upward) and the number of conditions on $g$ (downward) for the indices from $-4$ to 4. Left: solutions that are bounded at $\infty$. For $\kappa = -1$ there is exactly one solution and no condition. Right: solutions with $\Phi(\infty) = 0$. Here this happens for $\kappa = 0$.
:::

::: example ex:rhpr-nonhomogeneous (Two right sides)
Let $\Gamma$ be the unit circle.

*A problem with a free solution.* Let $G(t) = \frac{2t - 1}{t + 3}$ and $g(t) = \frac1t$. By @eq:rhpr-rational $X^+(t) = \frac{2}{t + 3}$, so $\frac{g}{X^+} = \frac{t + 3}{2t} = \frac12 + \frac{3}{2t}$. The constant belongs to the inside, and $\frac{3}{2t}$ to the outside. So $\Psi = \frac12$ inside and $\Psi(z) = -\frac{3}{2z}$ outside. The solutions that are bounded at $\infty$ are
$$ \Phi(z) = \frac{1 + 2c_0 + 2c_1 z}{z + 3} \quad \text{inside} , \qquad \Phi(z) = \frac{1}{z - \frac12} \Big( c_0 + c_1 z - \frac{3}{2z} \Big) \quad \text{outside} . $$
For a check take $c_0 = c_1 = 0$. Then $G\Phi^- + g = -\frac{2t - 1}{t + 3} \cdot \frac{3}{t (2t - 1)} + \frac1t = \frac{1}{t + 3} = \Phi^+$.

*A problem with conditions.* Let $G(t) = t^{-3}$. Then $\kappa = -3$, $X = 1$ inside and $X = z^3$ outside. A solution that is bounded at $\infty$ exists exactly when $\int_\Gamma g \, d\tau = 0$ and $\int_\Gamma g \, \tau \, d\tau = 0$. These are the two conditions $g_{-1} = g_{-2} = 0$ on the Fourier coefficients. If they hold, then $\Phi(z) = \sum_{n \ge 0} g_n z^n$ inside and $\Phi(z) = -\sum_{n \le -3} g_n z^{n + 3}$ outside.
:::

On the circle the moments are Fourier coefficients: if $\frac{g}{X^+} = \sum_k d_k t^k$, then $\mu_m = 2\pi i \, d_{-m-1}$. The function `Moments` of the package `examples/N24/rhp` computes them, and so a program can decide if a problem is solvable. In floating-point numbers the moments are almost never exactly 0. So a program compares them with a small bound. If they are below it, the program computes $X(\Psi + P)$. This function solves the problem for a right side near $g$.

::: pitfall pit:rhpr-plus-one (One constant more or less)
For $\kappa = -1$ a solution that is bounded at $\infty$ always exists, but one with $\Phi(\infty) = 0$ needs a condition. If two books give the counts $\kappa + 1$ and $\kappa$, they use different classes. The singular equations of the next section need $\Phi(\infty) = 0$.
:::

::: check chk:rhpr-nonhomogeneous
1. Let $\kappa = -4$. How many conditions must $g$ satisfy for a bounded solution, and how many for a solution with $\Phi(\infty) = 0$?
2. On the unit circle let $G(t) = \frac1t$ and $g(t) = t + \frac1t$. Find the solution that is bounded at $\infty$. Is $\Phi(\infty) = 0$?
3. Let $\kappa \ge 0$ and $z_0 \in D$. Is there a solution of $\Phi^+ = G\Phi^- + g$ that is bounded at $\infty$ and has $\Phi(z_0) = 0$?
:::
