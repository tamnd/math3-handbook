---
title: Hölder continuity by integrals
---

## The oscillation integral

A weak solution comes with integrals, not with values. So we want to see Hölder continuity in integrals. For a bounded measurable set $E$ of positive measure and $g \in L^2(E)$, with values in $\mathbb{R}$ or $\mathbb{R}^m$, let $g_E$ be the mean of $g$ over $E$ and
$$ J(g, E) = \int_E |g - g_E|^2 \, dx . $$ {#eq:esc-oscillation}
We call $J(g, E)$ the *oscillation integral*. Three rules make it easy to use:
$$ \begin{gathered} J(g, E) = \min_m \int_E |g - m|^2 \, dx , \qquad J(g, E) \le J(g, E') \ \text{ for } E \subset E' , \\ J(g + h, E) \le 2 J(g, E) + 2 J(h, E) . \end{gathered} $$ {#eq:esc-oscillation-rules}
The minimum runs over constants $m$. The first rule holds because $\int_E |g - m|^2 \, dx = J(g, E) + |E| \, |g_E - m|^2$. The second follows if we take $m = g_{E'}$ on the smaller set. The third is $|p + q|^2 \le 2|p|^2 + 2|q|^2$.

If $g$ is Hölder continuous with the seminorm $M$, then $|g - g(x)| \le M r^\gamma$ on $B_r(x)$, and the first rule gives $J(g, B_r(x)) \le \omega_n M^2 r^{n + 2\gamma}$. The surprise is the converse. @fig:esc-campanato shows $J$ for a function with two different exponents.

::: figure fig:esc-campanato {fig=n11-esc-campanato width=0.95}
A function and its oscillation at two points. (a) The function $u(x) = |x|^{1/2} + \frac12 |x - 1|$ with its mean values over three intervals around $0$. (b) The root of $J(u, B_r(x)) / |B_r|$ against $r$, on logarithmic scales, for $x = 0$ with the slope $\frac12$ and for $x = 1$ with the slope $1$.
:::

::: theorem thm:esc-campanato (Campanato's characterization)
Let $U \subset \mathbb{R}^n$ be open and $0 < \gamma \le 1$. Let $V \subset U$, $R_0 > 0$ and $\kappa > 0$ be such that the sets $U_r(x) = U \cap B_r(x)$ have $|U_r(x)| \ge \kappa r^n$ for $x \in V$ and $0 < r \le R_0$. Let $u \in L^2(U)$ and $M \ge 0$ with
$$ J(u, U_r(x)) \le M^2 \, r^{n + 2\gamma} \qquad \text{for all } x \in V , \ 0 < r \le R_0 . $$ {#eq:esc-campanato}
Then $u$ agrees almost everywhere in $V$ with a continuous function, which we call $u$ again, and
$$ |u(x) - u(y)| \le C M |x - y|^\gamma \ \text{ for } x, y \in V, \ |x - y| \le \tfrac12 R_0 , \qquad \sup_V |u| \le C \big( R_0^{-n/2} \lVert u \rVert_{L^2(U)} + R_0^\gamma M \big) . $$ {#eq:esc-campanato-result}
The constant $C$ depends only on $n$, $\gamma$ and $\kappa$.
:::

We call this **Campanato's characterization** of Hölder continuity. The condition on $\kappa$ holds with $V = U$ for each bounded convex set. If $d$ is its diameter and $r \le d$, then $U$ contains the set $\{ x + \frac rd (y - x) : y \in U \}$, which lies in $B_r(x)$ and has the measure $\frac{r^n}{d^n} |U|$. So $\kappa = |U| / d^n$ for all $r \le d$. For a ball this is $2^{-n} \omega_n$ and for a half-ball $2^{-n-1} \omega_n$.

::: proof
Write $u_r(x)$ for the mean of $u$ over $U_r(x)$.

*Means over halved balls.* Let $x \in V$ and $0 < r \le R_0$. On $U_{r/2}(x)$ we have $|u_r(x) - u_{r/2}(x)|^2 \le 2 |u - u_r(x)|^2 + 2 |u - u_{r/2}(x)|^2$. Integrate over $U_{r/2}(x)$, which has at least the measure $\kappa (r/2)^n$, and use @eq:esc-campanato:
$$ |u_r(x) - u_{r/2}(x)| \le C M r^\gamma . $$
Put $r 2^{-k}$ in place of $r$. The sum over $k \ge 0$ is a geometric series with the ratio $2^{-\gamma}$. So $\bar u(x) = \lim_k u_{r 2^{-k}}(x)$ exists, and $|u_r(x) - \bar u(x)| \le C M r^\gamma$ for all $0 < r \le R_0$. The same computation with any $\rho \in [\frac r2, r]$ in place of $\frac r2$ gives $|u_r(x) - u_\rho(x)| \le C M r^\gamma$. For another start $r'$ each $r 2^{-k}$ has a number $r' 2^{-j}$ in $[r 2^{-k-1}, r 2^{-k}]$. So the limit does not depend on the choice of $r$. For almost all $x \in V$ it is $u(x)$, by @thm:ldiff-lebesgue-differentiation.

*Two points.* Let $x, y \in V$ and $d = |x - y| \le \frac12 R_0$, $d > 0$. The set $U_d(x)$ lies in $U_{2d}(x)$ and in $U_{2d}(y)$. Integrate $|u_{2d}(x) - u_{2d}(y)|^2 \le 2|u - u_{2d}(x)|^2 + 2|u - u_{2d}(y)|^2$ over $U_d(x)$. This gives $\kappa d^n \, |u_{2d}(x) - u_{2d}(y)|^2 \le 4 M^2 (2d)^{n + 2\gamma}$. Hence
$$ |\bar u(x) - \bar u(y)| \le |\bar u(x) - u_{2d}(x)| + |u_{2d}(x) - u_{2d}(y)| + |u_{2d}(y) - \bar u(y)| \le C M d^\gamma . $$

*The supremum.* $|\bar u(x)| \le |u_{R_0}(x)| + C M R_0^\gamma$, and by the Cauchy-Schwarz inequality $|u_{R_0}(x)| \le (\kappa R_0^n)^{-1/2} \lVert u \rVert_{L^2(U)}$.
:::

## Two examples

::: example ex:esc-power-log (A power and a logarithm)
Let $u = |x|^\gamma$ on $\mathbb{R}^n$. By the scaling $x = ry$ we have $J(u, B_r) = r^{n + 2\gamma} J(u, B_1)$, as it must be at $0$. For $x \ne 0$ and $r < \frac12 |x|$ the function is smooth on $B_r(x)$, and there $J$ is of the smaller size $r^{n+2} |x|^{2\gamma - 2}$. The exponent of $J$ depends on the point, and the theorem needs the worst one.

Now let $u = \log |x|$. On $B_r$ we have $\log |ry| = \log r + \log |y|$, and a constant does not count. So $J(u, B_r) = r^n J(u, B_1)$: this is the condition @eq:esc-campanato with $\gamma = 0$. Around other points it holds too, with a constant that does not depend on the point (@chk:esc-campanato). But $\log |x|$ is not bounded. So the theorem is false for $\gamma = 0$. In the proof the series $\sum 2^{-k\gamma}$ diverges. Again the logarithm sits at the end of the scale.
:::

The functions with the condition for $\gamma = 0$ are important in harmonic analysis, and N13 studies them. For this chapter they are a warning.

The condition is stable under changes of $u$ on null sets and under $L^2$ limits. It asks for no derivative and for no value at a point. For this reason most proofs of Hölder continuity for solutions of elliptic equations, also those of Chapter 12 for systems, end with @thm:esc-campanato.

::: check chk:esc-campanato
1. Compute $J(u, B_r)$ for a linear function $u = p \cdot x$, and find its exponent.
2. Show $J(\log |x|, B_r(y)) \le C r^n$ with $C$ independent of $y$ and $r$. Treat $r < \frac12 |y|$ and $r \ge \frac12 |y|$ separately.
3. Let $J(u, B_r(x)) \le M^2 r^{n+2\gamma}$ for all balls in $\mathbb{R}^n$ with some $\gamma > 1$. What is $u$?
4. Why is the condition on $\kappa$ needed? Look at the point of a cusp.
:::
