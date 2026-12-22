---
title: The contraction theorem
---

Is there only one entropy solution, and does it depend continuously on the data? For smooth solutions one subtracts the two equations. Here the difference $u - v$ satisfies no useful equation. Kruzkov's idea is to use the freedom in $k$: in the inequality for $u$ take for $k$ a value of $v$, and in the inequality for $v$ a value of $u$ [@kruzkov1970].

::: theorem thm:pcs-kruzkov (Kruzkov's contraction theorem)
Let $f \in C^1(\mathbb{R})$, and let $u$ and $v$ be entropy solutions of @eq:pcs-law with the data $g$ and $h$. Let $|u|, |v| \le B$ almost everywhere, and let $M$ be the number @eq:pcs-speed-bound. Then for almost every $t > 0$ and all $a < b$
$$ \int_a^b |u(x, t) - v(x, t)| \, dx \le \int_{a - Mt}^{b + Mt} |g(x) - h(x)| \, dx . $$ {#eq:pcs-contraction}
If $g - h$ is integrable on $\mathbb{R}$, then for almost every $t > 0$
$$ \int_{-\infty}^\infty |u(x, t) - v(x, t)| \, dx \le \int_{-\infty}^\infty |g(x) - h(x)| \, dx . $$ {#eq:pcs-l1}
:::

So the solution on $[a, b]$ at the time $t$ depends only on the data in the base of a cone, whose sides have the speed $M$. In the mean, two solutions never move apart.

::: proof
The plan has four steps.

1. Doubling the variables: $|u - v|$ and $Q(u, v)$ satisfy the inequality
$$ \iint \big( |u - v| \, \varphi_t + Q(u, v) \, \varphi_x \big) \, dx \, dt \ge 0 \qquad \text{for each test function } \varphi \ge 0 . $$ {#eq:pcs-doubled}
2. A test function that is nearly the indicator of a cone shows that the integral of $|u - v|$ over the slices of the cone does not grow in the mean.
3. This holds for almost all pairs of times.
4. The earlier time tends to $0$, and the data come in.

Step 1. Write $v = v(y, s)$ in other variables. Let $\zeta_\delta \ge 0$ be a smooth even function on $\mathbb{R}$ with $\int \zeta_\delta = 1$ that is $0$ outside $[-\delta, \delta]$. We use
$$ \Psi(x, t, y, s) = \varphi(x, t) \, \zeta_\delta(x - y) \, \zeta_\delta(t - s) , $$
where $\delta$ is so small that the support of $\Psi$ lies in $t > 0$, $s > 0$. For fixed $(y, s)$ this is a test function of $(x, t)$, and we take $k = v(y, s)$ in the inequality for $u$. For fixed $(x, t)$ it is a test function of $(y, s)$, and we take $k = u(x, t)$ in the inequality for $v$. We integrate the first inequality over $(y, s)$ and the second one over $(x, t)$, and add. The integrands are bounded and measurable with compact support, so the order of the integrals does not matter (@thm:fub-fubini). Since $Q$ is symmetric,
$$ \iiiint \Big( |u(x, t) - v(y, s)| \, (\Psi_t + \Psi_s) + Q\big( u(x, t), v(y, s) \big) (\Psi_x + \Psi_y) \Big) \, dx \, dt \, dy \, ds \ge 0 . $$
The derivatives of $\zeta_\delta$ are large, but they cancel in the sums:
$$ \Psi_t + \Psi_s = \varphi_t(x, t) \, \zeta_\delta(x - y) \, \zeta_\delta(t - s) , \qquad \Psi_x + \Psi_y = \varphi_x(x, t) \, \zeta_\delta(x - y) \, \zeta_\delta(t - s) . $$
Put $y = x - z$ and $s = t - \tau$, and for small $z, \tau$ let
$$ J(z, \tau) = \iint \Big( |u(x, t) - v(x - z, t - \tau)| \, \varphi_t + Q\big( u(x, t), v(x - z, t - \tau) \big) \, \varphi_x \Big) \, dx \, dt . $$
The inequality says $\iint J(z, \tau)\zeta_\delta(z)\zeta_\delta(\tau) \, dz \, d\tau \ge 0$: a mean of $J$ over $|z|, |\tau| \le \delta$ is $\ge 0$. If $J$ is continuous at $(0, 0)$, then $\delta \to 0$ gives $J(0, 0) \ge 0$, which is @eq:pcs-doubled.

The functions $|u - k|$ and $Q(u, k)$ are Lipschitz in $k$ with the constants $1$ and $M$. So
$$ |J(z, \tau) - J(0, 0)| \le \big( \max |\varphi_t| + M \max |\varphi_x| \big) \iint_K |v(x - z, t - \tau) - v(x, t)| \, dx \, dt , $$
where $K$ is the support of $\varphi$. We may replace $v$ by $0$ outside a bounded neighborhood of $K$. Then $v$ is integrable on the plane, and the integral tends to $0$ as $(z, \tau) \to (0, 0)$ by the continuity of translation in $L^1$ (@prop:lsp-translation).

Step 2. Let $T > 0$ and $a < b$, let $c = \frac{a + b}{2}$ and $r = \frac{b - a}{2}$. Let $\lambda_\delta \in C^1(\mathbb{R})$ be nonincreasing, equal to $1$ for arguments $\le 0$ and to $0$ for arguments $\ge \delta$. Let $\chi \ge 0$ be a $C^1$ function with compact support in $(0, T)$, and
$$ \varphi(x, t) = \chi(t) \, \lambda_\delta(\rho) , \qquad \rho = |x - c| - r - M(T - t) . $$
Near $x = c$ we have $\rho < 0$ and $\lambda_\delta = 1$, so $\varphi$ is of class $C^1$. Its derivatives are $\varphi_t = \chi'\lambda_\delta(\rho) + M\chi\lambda_\delta'(\rho)$ and, up to the sign, $\varphi_x = \chi\lambda_\delta'(\rho)$. Since $\lambda_\delta' \le 0$ and $|Q(u, v)| \le M|u - v|$,
$$ |u - v| \, \varphi_t + Q(u, v) \, \varphi_x \le |u - v| \, \chi'(t) \, \lambda_\delta(\rho) + \chi \, |\lambda_\delta'(\rho)| \, \big( |Q(u, v)| - M|u - v| \big) \le |u - v| \, \chi'(t) \, \lambda_\delta(\rho) . $$
We insert this in @eq:pcs-doubled and let $\delta \to 0$. By dominated convergence
$$ \int_0^T \chi'(t) \, m(t) \, dt \ge 0 , \qquad m(t) = \int_{a - M(T - t)}^{b + M(T - t)} |u(x, t) - v(x, t)| \, dx . $$ {#eq:pcs-slices}

Step 3. The function $m$ is bounded and measurable on $(0, T)$, so almost every point is a Lebesgue point (@thm:ldiff-lebesgue-differentiation). Let $t_1 < t_2$ be Lebesgue points of $m$ in $(0, T)$. We take $\chi$ with $\chi'(t) = \zeta_\delta(t - t_1) - \zeta_\delta(t - t_2)$ and $\chi = 0$ near $0$. This $\chi$ rises from $0$ to $1$ at $t_1$ and goes back to $0$ at $t_2$. By @eq:pcs-slices the mean of $m$ with the weight $\zeta_\delta(t - t_1)$ is at least the mean with the weight $\zeta_\delta(t - t_2)$. If we choose $\zeta_\delta(t) = \frac1\delta \zeta_1(\frac t\delta)$, the weights are at most $\frac C\delta$ on intervals of length $2\delta$, and the means tend to $m(t_1)$ and $m(t_2)$. So $m(t_1) \ge m(t_2)$.

Step 4. Let $t_1 \to 0$ through Lebesgue points outside the null sets of part 2 of @def:pcs-entropy-solution for $u$ and for $v$. Since
$$ m(t_1) \le \int_{a - MT}^{b + MT} \big( |u(x, t_1) - g| + |g - h| + |h - v(x, t_1)| \big) \, dx , $$
we get $m(t) \le \int_{a - MT}^{b + MT} |g - h| \, dx$ for almost every $t < T$. The interval in $m(t)$ contains $[a, b]$. So for almost every $t$ the integral of $|u - v|$ over $[a, b]$ is at most this number, for all rational $T > t$ and all rational $a < b$. We let $T$ decrease to $t$ and approximate real $a, b$ by rational ones. The integrals depend continuously on their ends, and @eq:pcs-contraction follows. For @eq:pcs-l1 let $a \to -\infty$ and $b \to \infty$.
:::

::: corollary cor:pcs-unique (Uniqueness and comparison)
Let $f \in C^1(\mathbb{R})$.

1. For each bounded measurable $g$, the problem @eq:pcs-law has at most one entropy solution, up to changes on a set of measure $0$.
2. If $u$ and $v$ are entropy solutions with the data $g$ and $h$, and $g \le h$ almost everywhere, then $u \le v$ almost everywhere. In particular $c \le g \le C$ implies $c \le u \le C$.
:::

::: proof
Part 1 is @eq:pcs-contraction with $g = h$. For part 2 recall that $u$ and $v$ are integral solutions, so $\iint \big( (u - v)\varphi_t + (f(u) - f(v))\varphi_x \big) = 0$. We add this to @eq:pcs-doubled and divide by $2$. Then $|u - v|$ is replaced by $(u - v)^+ = \max(u - v, 0)$, and $Q(u, v)$ by $f(u) - f(v)$ where $u > v$ and $0$ elsewhere. This is at most $M(u - v)^+$ in absolute value, so Steps 2 to 4 give
$$ \int_a^b (u - v)^+(x, t) \, dx \le \int_{a - Mt}^{b + Mt} (g - h)^+ \, dx = 0 . $$ {#eq:pcs-comparison}
Constants are entropy solutions, and this gives the last claim.
:::

What does this say about a well-posed problem (@def:pcl-well-posed)? The data are the bounded integrable functions, with the distance $\int |g - h| \, dx$. The solutions are the entropy solutions, with the distance $\int |u - v| \, dx$ at almost every time. Then there is at most one solution, and it depends on the data with the constant $1$. It remains to show that a solution exists. For uniformly convex $f$ the next section gives it by a formula. For general $f \in C^1(\mathbb{R})$ existence is true too. It is proved with the limit $\varepsilon \to 0$ in @eq:pcs-viscous-law [@kruzkov1970; @dafermos2016, Chapter 6], and we do not use it.

The maximum of $|u - v|$ is not contracted. For the shocks from the data $1$ and $1 + \delta$ on the left and $0$ on the right, the difference is as large as $1 + \delta$ on the strip between the two shocks, for every small $\delta$. The strip is narrow, and the mean does not see it.

::: check chk:pcs-contraction
1. Let $g = h$ on $[-1, 1]$ and $|u|, |v| \le 1$, with $f(u) = \frac12 u^2$. Where in the $(x, t)$ plane are $u$ and $v$ equal?
2. Compute $\int |u - v| \, dx$ at the time $t$ for Burgers' equation, if $u$ and $v$ start with $1$ for $x < 0$ and $x < d$, and with $0$ on the right.
3. In which step does the proof use that $u$ satisfies the inequality for all $k$, and not only for one?
:::
