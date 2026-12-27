---
title: Comparison
---

Often we have only an inequality for a function $v$: $v(t)$ is at most $g(t)$ plus an integral of its own past. Then $v$ is at most the solution of the equation, if the kernel is not negative.

In this section $k$ is a kernel as in @thm:volt-resolvent (continuous on $\Delta$) or as in @thm:volt-weak-resolvent (with a weak singularity). Let $R$ be the operator with the resolvent kernel $r$.

::: theorem thm:volt-comparison (Comparison) {lean="none: Mathlib has only the inequality of Gronwall in its differential form"}
Let $k$ and $g, v \in L^1(0, T)$ be real, and let $k \ge 0$. If
$$ v(t) \le g(t) + \int_0^t k(t, s) v(s) \, ds $$ {#eq:volt-inequality}
for almost every $t \in [0, T]$, then $v \le g + Rg$ almost everywhere. So $v \le u$, where $u$ is the solution of $u = g + Ku$. If $g$ and $v$ are continuous, then $v \le u$ on $[0, T]$.
:::

::: proof
Let $d = g + Kv - v$. This function is in $L^1(0, T)$, and $d \ge 0$. The definition of $d$ says $v = (g - d) + Kv$. So $v$ is the solution for the right side $g - d$, and $v = (g - d) + R(g - d) = u - d - Rd$. All iterated kernels are integrals of products of $k$, so $r = \sum k_n \ge 0$, and $Rd \ge 0$. Therefore $v \le u$ almost everywhere. For continuous $g$ and $v$ the function $u$ is continuous, and the inequality holds everywhere.
:::

This is the **comparison principle for Volterra equations**. It does not need $g \ge 0$. The gap is $d + Rd$, so $r(t, s)$ says how much a gap at the time $s$ adds at the time $t$. @fig:volt-comparison shows an example.

::: figure fig:volt-comparison {fig=n24-volt-comparison width=0.72}
The case $g = 1$ and $k = 1$ with $u = e^t$. The function $v$ satisfies $v \le g + Kv$ (dashed).
:::

::: pitfall pit:volt-negative-kernel (A negative kernel)
Let $k = -1$ and $g = 0$, so $u = 0$. The function $v(t) = t - 1$ satisfies $v(t) \le -\int_0^t v(s) \, ds = t - \frac{t^2}{2}$ for $0 \le t \le \sqrt2$. But $v > 0 = u$ for $t > 1$. So check the sign of $k$ before you compare.
:::

## Grönwall's inequality

For a simple kernel we can compute $r$.

::: corollary cor:volt-gronwall (Two inequalities of Grönwall's type) {lean="none: Mathlib has the differential form, as norm_le_gronwallBound_of_norm_deriv_right_le"}
Let $g$ and $v$ be real and continuous on $[0, T]$.

1. If $v(t) \le g(t) + \int_0^t b(s) v(s) \, ds$ with a continuous function $b \ge 0$, then
$$ v(t) \le g(t) + \int_0^t b(s) \, g(s) \exp \Big( \int_s^t b(x) \, dx \Big) \, ds . $$ {#eq:volt-gronwall}
2. Let $c \ge 0$ and $0 < \beta \le 1$, and let $g \ge 0$ be increasing, so $g(s) \le g(t)$ for $s \le t$. If $v(t) \le g(t) + c \int_0^t (t - s)^{\beta - 1} v(s) \, ds$, then
$$ v(t) \le g(t) \, E_\beta \big( c \, \Gamma(\beta) \, t^\beta \big) . $$ {#eq:volt-weak-gronwall}
:::

::: proof
*Part 1.* For $k(t, s) = b(s)$ put $r(t, s) = b(s) \exp \int_s^t b(x) \, dx$. For fixed $s$ the function $x \mapsto e^{\int_s^x b}$ has the derivative $b(x) e^{\int_s^x b}$. So $\int_s^t b(x) r(x, s) \, dx = b(s) (e^{\int_s^t b} - 1) = r(t, s) - b(s)$, and $r = k + k \circ r$. By part 4 of @thm:volt-resolvent, $r$ is the resolvent kernel, and @thm:volt-comparison gives the claim.

*Part 2.* Let $k(t, s) = c (t - s)^{\beta - 1}$. This is the kernel of @prop:volt-mittag-leffler with $\lambda = c \Gamma(\beta)$, and $r \ge 0$. Since $g(s) \le g(t)$ for $s \le t$, we have $v(t) \le g(t) + \int_0^t r(t, s) g(s) \, ds \le g(t) (1 + \int_0^t r(t, s) \, ds)$. The bracket is the solution for the right side 1, which is $E_\beta(\lambda t^\beta)$.
:::

Part 1 is @thm:dep-gronwall of N4, with another proof. For $g$ constant and $b = L$ it says $v \le g e^{Lt}$.

## How the solution depends on the data

Often $g$ and $k$ are known only with an error. How wrong is the solution then? We write $\lVert \cdot \rVert_\infty$ for the largest absolute value on $[0, T]$.

::: corollary cor:volt-stability (Small changes of the data) {lean="none: Mathlib has no Volterra equations"}
Let $0 < \beta \le 1$, let $k = m \cdot (t - s)^{\beta - 1}$ and $\tilde k = \tilde m \cdot (t - s)^{\beta - 1}$ with continuous $m$ and $\tilde m$ on $\Delta$, and let $|m| \le M$. Let $u, \tilde u \in C[0, T]$ be the solutions of $u = g + Ku$ and $\tilde u = \tilde g + \tilde K \tilde u$ with $g, \tilde g \in C[0, T]$. Then
$$ \lVert u - \tilde u \rVert_\infty \le \Big( \lVert g - \tilde g \rVert_\infty + \lVert \tilde u \rVert_\infty \max_{0 \le t \le T} \int_0^t |k(t, s) - \tilde k(t, s)| \, ds \Big) \, E_\beta \big( M \, \Gamma(\beta) \, T^\beta \big) . $$ {#eq:volt-stability}
For $\beta = 1$, the case of continuous kernels, the last factor is $e^{MT}$.
:::

::: proof
Subtract the equations: $u - \tilde u = (g - \tilde g) + (K - \tilde K) \tilde u + K(u - \tilde u)$. Let $\varepsilon$ be the large bracket in @eq:volt-stability. Then $v = |u - \tilde u|$ is continuous and satisfies $v(t) \le \varepsilon + M \int_0^t (t - s)^{\beta - 1} v(s) \, ds$. Apply part 2 of @cor:volt-gronwall with the constant $g = \varepsilon$ and $c = M$.
:::

::: example ex:volt-frozen (A bound that is far too large)
Let $u = 1 + \int_0^t u(s) \, ds$, so $u = e^t$ and $M = 1$. Let $\tilde u = 1 + 1.01 \int_0^t \tilde u(s) \, ds$, so $\tilde u = e^{1.01 t}$. For $T = 5$ the integral of $|k - \tilde k|$ is at most $0.05$, and the bound is $e^{5.05} \cdot 0.05 \cdot e^5 = 1158$. The true error is $e^{5.05} - e^5 = 7.6$. The bound is right, but it treats the error as if it had its largest size from the start.
:::

The factor $E_\beta(M \Gamma(\beta) T^\beta)$ grows fast with $T$. For long times such bounds say little, and @sec:volt-paley-wiener finds a way to say more.

::: check chk:volt-comparison
1. Let $v$ be continuous with $v(t) \le 2 + 3 \int_0^t v(s) \, ds$. Bound $v(t)$.
2. State @thm:volt-comparison for an inequality $v \ge g + Kv$ with $k \ge 0$. How do you prove it from the theorem?
3. Let $k \ge 0$ and $k \le \tilde k$, both continuous, and let $g \ge 0$. Show that the solutions satisfy $u \le \tilde u$.
:::
