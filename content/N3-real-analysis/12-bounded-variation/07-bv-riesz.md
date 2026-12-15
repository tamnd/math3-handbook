---
title: The Riesz representation theorem
---

By @eq:bv-functional, each $\alpha \in BV[a, b]$ gives a bounded linear functional $\Lambda_\alpha(f) = \int_a^b f \, d\alpha$ on $C[a, b]$, with $\lVert \Lambda_\alpha \rVert \le V_a^b(\alpha)$. Frigyes Riesz proved in 1909 that there are no other bounded linear functionals [@riesz1909]. This section proves his theorem. A linear functional is a linear map from $C[a, b]$ to $\mathbb{R}$, and it is bounded in the sense of @def:nsp-bounded-operator.

## Two examples

The evaluation $\Lambda(f) = f(c)$ at a point $c \in (a, b)$ is linear, and $|f(c)| \le \lVert f \rVert_\infty$. The step integrator $\alpha = \mathbb{1}_{[c, b]}$ has one jump, of size $1$ at $c$, so @prop:bv-step-integrator gives $\int_a^b f \, d\alpha = f(c)$. The functional that integrates against a continuous weight $g$, $\Lambda(f) = \int_a^b f g \, dx$, comes from the integrator $\alpha(t) = \int_a^t g \, dx$, by @prop:bv-smooth-integrator. In both cases we can find $\alpha$ from $\Lambda$: the value $\alpha(t)$ is the value of $\Lambda$ on the indicator function of $[a, t]$. This indicator is not continuous, so the proof below approximates it from above by continuous functions.

## Positive functionals

A linear functional $\Lambda$ on $C[a, b]$ is a [positive functional]{.idx} if $\Lambda(f) \ge 0$ for each $f \ge 0$. Then $f \le g$ gives $\Lambda(f) \le \Lambda(g)$. Since $-\lVert f \rVert_\infty \le f \le \lVert f \rVert_\infty$, we get $|\Lambda(f)| \le \Lambda(1) \lVert f \rVert_\infty$, so $\Lambda$ is bounded with $\lVert \Lambda \rVert = \Lambda(1)$.

For $t \in [a, b]$ and $n \ge 1$, let
$$ h_{t, n}(x) = \min\big(1, \max(0, 1 - n (x - t))\big) , \qquad x \in [a, b] . $$ {#eq:bv-riesz-ramp}
This function is $1$ on $[a, t]$, it is $0$ for $x \ge t + 1/n$, and it is linear between. It decreases in $n$, it increases in $t$, and it converges to the indicator function of $[a, t]$ as $n \to \infty$.

::: proposition prop:bv-riesz-positive (Positive functionals)
Let $\Lambda$ be a positive linear functional on $C[a, b]$. Let $\alpha(a) = 0$, $\alpha(b) = \Lambda(1)$, and
$$ \alpha(t) = \lim_{n \to \infty} \Lambda(h_{t, n}) , \qquad a < t < b . $$
Then $\alpha$ is increasing, $V_a^b(\alpha) = \Lambda(1) = \lVert \Lambda \rVert$, and $\Lambda(f) = \int_a^b f \, d\alpha$ for each $f \in C[a, b]$.
:::

::: proof
The numbers $\Lambda(h_{t, n})$ decrease in $n$ and lie in $[0, \Lambda(1)]$, so the limit exists and lies in $[0, \Lambda(1)]$. For $s < t$ we have $h_{s, n} \le h_{t, n}$, so $\alpha(s) \le \alpha(t)$. With $\alpha(a) = 0$ and $\alpha(b) = \Lambda(1)$, the function $\alpha$ is increasing on $[a, b]$, and $V_a^b(\alpha) = \alpha(b) - \alpha(a) = \Lambda(1)$.

Let $f \in C[a, b]$, and let $\omega(\delta) = \sup \{ |f(x) - f(y)| : |x - y| \le \delta \}$. By @thm:mcont-heine-cantor, $\omega(\delta) \to 0$ as $\delta \to 0$. Take a partition $P = \{x_0, \dots, x_m\}$ of $[a, b]$ with mesh $\delta$ and tags $t_i \in [x_{i-1}, x_i]$. Fix $n$ with $1/n \le \delta$, and put $H_0 = 0$, $H_m = 1$ and $H_i = h_{x_i, n}$ for $0 < i < m$. The functions $\varphi_i = H_i - H_{i-1}$ for $i = 1, \dots, m$ are continuous and nonnegative, and their sum is $H_m - H_0 = 1$. For $i > 1$ both $H_i$ and $H_{i-1}$ are $1$ on $[a, x_{i-1}]$, and for $i < m$ both are $0$ on $[x_i + 1/n, b]$. So $\varphi_i(x) = 0$ for $x$ outside $[x_{i-1}, x_i + 1/n]$, and each point of this interval lies within $2 \delta$ of $t_i$. Thus $|f(x) - f(t_i)| \le \omega(2 \delta)$ where $\varphi_i(x) > 0$, and
$$ \Big| f - \sum_{i = 1}^{m} f(t_i) \varphi_i \Big| = \Big| \sum_{i = 1}^{m} \big( f - f(t_i) \big) \varphi_i \Big| \le \omega(2 \delta) \sum_{i = 1}^{m} \varphi_i = \omega(2 \delta) . $$
Apply the positive functional $\Lambda$ to the two functions on each side of this bound:
$$ \Big| \Lambda(f) - \sum_{i = 1}^{m} f(t_i) \big( \Lambda(H_i) - \Lambda(H_{i-1}) \big) \Big| \le \omega(2 \delta) \Lambda(1) . $$
Now let $n \to \infty$ with $P$ and the tags fixed. Then $\Lambda(H_i) \to \alpha(x_i)$ for $0 < i < m$, and $\Lambda(H_0) = 0 = \alpha(a)$ and $\Lambda(H_m) = \Lambda(1) = \alpha(b)$. So $|\Lambda(f) - S(f, \alpha, P, t)| \le \omega(2 \delta) \Lambda(1)$. The integral $\int_a^b f \, d\alpha$ exists by @thm:bv-rs-exists, and the sums tend to it as $\delta \to 0$. The bound tends to $0$, so $\Lambda(f) = \int_a^b f \, d\alpha$.
:::

For the evaluation at $c \in (a, b)$, the proposition gives $\alpha(t) = \lim_n h_{t, n}(c)$, which is $1$ for $t \ge c$ and $0$ for $t < c$. This is the integrator $\mathbb{1}_{[c, b]}$ of the first example.

## The general case

A bounded functional need not be positive. Riesz's theorem splits it into the difference of two positive functionals, as @thm:bv-jordan splits a function of bounded variation.

::: theorem thm:bv-riesz (Riesz representation theorem)
Let $\Lambda$ be a bounded linear functional on $C[a, b]$. Then there is $\alpha \in BV[a, b]$ with $V_a^b(\alpha) = \lVert \Lambda \rVert$ and
$$ \Lambda(f) = \int_a^b f \, d\alpha \qquad \text{for each } f \in C[a, b] . $$ {#eq:bv-riesz}
:::

::: proof
For $f \ge 0$ let $\Lambda^+(f) = \sup \{ \Lambda(g) : g \in C[a, b], \ 0 \le g \le f \}$. The choice $g = 0$ and the bound $\Lambda(g) \le \lVert \Lambda \rVert \lVert f \rVert_\infty$ give $0 \le \Lambda^+(f) \le \lVert \Lambda \rVert \lVert f \rVert_\infty$, and $\Lambda^+(f) \ge \Lambda(f)$. Also $\Lambda^+(c f) = c \Lambda^+(f)$ for $c \ge 0$.

We show that $\Lambda^+(f_1 + f_2) = \Lambda^+(f_1) + \Lambda^+(f_2)$ for $f_1, f_2 \ge 0$. If $0 \le g_1 \le f_1$ and $0 \le g_2 \le f_2$, then $0 \le g_1 + g_2 \le f_1 + f_2$, and this gives the inequality $\ge$. For the inequality $\le$, let $0 \le g \le f_1 + f_2$, and put $g_1 = \min(g, f_1)$ and $g_2 = g - g_1$. Both are continuous, $0 \le g_1 \le f_1$ and $0 \le g_2 \le f_2$. So $\Lambda(g) = \Lambda(g_1) + \Lambda(g_2) \le \Lambda^+(f_1) + \Lambda^+(f_2)$.

For a general $f \in C[a, b]$, choose a constant $c$ with $f + c \ge 0$, and put $\Lambda^+(f) = \Lambda^+(f + c) - c \Lambda^+(1)$. The additivity shows that this does not depend on $c$, and that $\Lambda^+$ is a linear functional. It is positive. So is $\Lambda^- = \Lambda^+ - \Lambda$, since $\Lambda^+(f) \ge \Lambda(f)$ for $f \ge 0$.

By @prop:bv-riesz-positive there are increasing functions $\alpha^+$ and $\alpha^-$ that represent $\Lambda^+$ and $\Lambda^-$. Then $\alpha = \alpha^+ - \alpha^-$ satisfies @eq:bv-riesz, by the linearity of the integral in the integrator. Its variation is at most $\Lambda^+(1) + \Lambda^-(1) = 2 \Lambda^+(1) - \Lambda(1)$. For $0 \le g \le 1$ we have $\lVert 2 g - 1 \rVert_\infty \le 1$, so
$$ 2 \Lambda^+(1) - \Lambda(1) = \sup_{0 \le g \le 1} \Lambda(2 g - 1) \le \lVert \Lambda \rVert . $$
So $V_a^b(\alpha) \le \lVert \Lambda \rVert$. The reverse inequality is part 1 of @prop:bv-rs-bound.
:::

The bounded linear functionals on $C[a, b]$ form a normed space with the norm of @def:nsp-operator-norm, the [dual space]{.idx} of $C[a, b]$. The theorem identifies it with $BV[a, b]$ and the norm given by the variation, once we fix the free choices in $\alpha$. The integral does not see a constant added to $\alpha$, and it does not see the value of $\alpha$ at an interior jump. @exr:bv-riesz shows that $\alpha$ is unique if we ask for $\alpha(a) = 0$ and for continuity from the right on $(a, b)$.

::: check chk:bv-riesz
1. Find an integrator for the functional $\Lambda(f) = f(0) - 2 f(1) + \int_0^2 f \, dx$ on $C[0, 2]$, and compute $\lVert \Lambda \rVert$.
2. Let $\Lambda(f) = f(a)$. Compute $\alpha$ by @prop:bv-riesz-positive.
3. Show that $\Lambda(f) = f'(0)$ is linear on the continuously differentiable functions on $[-1, 1]$, but that it is not bounded for the max norm.
:::
