---
title: Three small problems
---

Let $\Gamma$ be the unit circle. We look for a function $\Phi$ that is holomorphic for $|z| < 1$ and for $|z| > 1$, is continuous up to the circle on each side, and is bounded at $\infty$. On the circle $\Phi^+$ is the limit from the inside, and $\Phi^-$ is the limit from the outside. Inside, $\Phi$ has a power series. Outside it has a series in $\frac1z$:
$$ \Phi(z) = \sum_{n \ge 0} a_n z^n \quad (|z| < 1) , \qquad \Phi(z) = \sum_{n \le 0} b_n z^n \quad (|z| > 1) . $$ {#eq:rhpr-two-series}
So $\Phi^+$ has the Fourier coefficients $a_n$ for $n \ge 0$ and 0 for $n < 0$. The Fourier coefficients of $\Phi^-$ are $b_n$ for $n \le 0$ and 0 for $n > 0$.

::: example ex:rhpr-three (Three problems on the circle)
*First problem: $\Phi^+(t) = t \, \Phi^-(t)$.* We compare the coefficients of $t^n$. For $n \ge 2$ we get $a_n = 0$. For $n = 1$ and $n = 0$ we get $a_1 = b_0$ and $a_0 = b_{-1}$. For $n < 0$ we get $0 = b_{n-1}$. With $c_0 = a_0$ and $c_1 = a_1$ the solutions are
$$ \Phi(z) = c_0 + c_1 z \quad \text{inside} , \qquad \Phi(z) = c_1 + \frac{c_0}{z} \quad \text{outside} . $$ {#eq:rhpr-first}
There are two free constants.

*Second problem: $\Phi^+(t) = t^{-1} \, \Phi^-(t)$.* For $n \ge 0$ we get $a_n = b_{n+1} = 0$, so $\Phi = 0$ inside. Then $\Phi^- = t\Phi^+ = 0$, and $\Phi = 0$ outside as well. Only 0 is a solution.

*Third problem: $\Phi^+(t) = t^{-2} \, \Phi^-(t) + g(t)$* with a given Hölder continuous function $g$ with the Fourier coefficients $g_n$. For $n \ge 0$ we get $a_n = b_{n+2} + g_n = g_n$. For $n = -1$ we get $0 = b_1 + g_{-1}$, and since $b_1 = 0$, this is the condition
$$ g_{-1} = 0 , \qquad \text{that is,} \quad \int_\Gamma g(\tau) \, d\tau = 0 . $$ {#eq:rhpr-one-condition}
For $n \le -2$ we get $b_{n+2} = -g_n$. So if $g$ satisfies the condition, there is exactly one solution. For example, $g(t) = 2t + \frac{5}{t^2}$ gives $\Phi(z) = 2z$ inside and $\Phi(z) = -5$ outside. For $g(t) = \frac1t$ there is no solution.
:::

When $t$ goes once around the circle, $t$ goes once around 0 in the positive direction, $t^{-1}$ goes once around in the other direction, and $t^{-2}$ goes twice around in the other direction. The number of free constants minus the number of conditions is 2 in the first problem, 0 in the second and $-1$ in the third.

| Coefficient | Turns around 0 | Free constants | Conditions on $g$ | Difference |
| --- | --- | --- | --- | --- |
| $t$ | 1 | 2 | 0 | 2 |
| $t^{-1}$ | $-1$ | 0 | 0 | 0 |
| $t^{-2}$ | $-2$ | 0 | 1 | $-1$ |

In each line the difference is the number of turns plus 1. This is no accident, and it does not depend on the circle.

## The problem

As in Chapter 6, $\Gamma$ is a closed curve of class $C^2$ whose inside $D$ is on the left.

::: definition def:rhpr-problem (Riemann-Hilbert problem) {lean="none: Mathlib has no boundary values on a closed curve"}
Let $G$ and $g$ be continuous functions on $\Gamma$, and let $G(t) \ne 0$ for all $t$. The **Riemann-Hilbert problem** with the *coefficient* $G$ and the *right side* $g$ asks for a function $\Phi$ with these properties.

1. $\Phi$ is holomorphic on $\mathbb{C} \setminus \Gamma$.
2. $\Phi$ on $D$ extends continuously to $D \cup \Gamma$, with the values $\Phi^+$ on $\Gamma$. On the outside $\Phi$ extends continuously to $\Gamma$ as well, with the values $\Phi^-$.
3. For all $t \in \Gamma$
$$ \Phi^+(t) = G(t) \, \Phi^-(t) + g(t) . $$ {#eq:rhpr-problem}
4. $\Phi$ has *finite degree at $\infty$*: there are numbers $M$ and $n \ge 0$ with $|\Phi(z)| \le M |z|^n$ for all large $|z|$.

For $g = 0$ the problem is *homogeneous*.
:::

In this chapter a *solution* always has these four properties. In many problems one asks for more at $\infty$. The function $\Phi$ is *bounded at $\infty$* if property 4 holds with $n = 0$. Then $\Phi(\frac1w)$ has a removable singularity at $w = 0$ (@thm:laur-riemann-removable), so the limit $\Phi(\infty)$ exists. The third class consists of the solutions with $\Phi(\infty) = 0$. The three classes have different numbers of solutions. So each count below says which class it counts.

For $G = 1$ the problem is the one of Chapter 6, $\Phi^+ - \Phi^- = g$. If $g \in C^\alpha(\Gamma)$ with $0 < \alpha < 1$, the Cauchy integral $Cg$ is a solution with the limit 0 at $\infty$ (@thm:plem-sokhotski-plemelj). It is the only one with this limit, by part 4 of @thm:plem-boundary-values.

The assumption that $G$ has no zero is essential. @exr:rhpr-zero shows what goes wrong at a zero. The names in the literature differ: some books say Riemann's problem or Hilbert's problem for @eq:rhpr-problem. In this book *Hilbert's problem* is the problem of @sec:rhpr-hilbert.

::: check chk:rhpr-opening
1. Which solutions of $\Phi^+ = t\Phi^-$ satisfy $\Phi(\infty) = 0$?
2. Find all solutions of $\Phi^+ = t^{-1}\Phi^-$ with $|\Phi(z)| \le M|z|$ for large $|z|$.
3. Solve $\Phi^+ = t^{-2}\Phi^- + g$ for $g(t) = t^3 - \frac{1}{t^3}$, with $\Phi$ bounded at $\infty$.
:::
