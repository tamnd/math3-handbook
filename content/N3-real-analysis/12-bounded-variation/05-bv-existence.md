---
title: Existence and properties
---

A step integrator needs $f$ to be continuous at its jumps, and a smooth integrator works with each Riemann integrable $f$. For a general integrator we ask for less of $\alpha$ and more of $f$: $\alpha$ of bounded variation and $f$ continuous. This pair is the setting of the rest of the chapter.

## Existence

::: theorem thm:bv-rs-exists (Existence of the integral)
Let $f$ be continuous on $[a, b]$, and let $\alpha \in BV[a, b]$. Then $\int_a^b f \, d\alpha$ exists.
:::

::: proof
First let $\alpha$ be increasing. Let $\omega(\delta)$ be the supremum of $|f(u) - f(v)|$ over $|u - v| \le \delta$, which tends to $0$ with $\delta$ by @thm:mcont-heine-cantor. On a piece of length at most $\delta$ we have $M_i - m_i \le \omega(\delta)$, so
$$ U(f, \alpha, P) - L(f, \alpha, P) = \sum_i (M_i - m_i) \Delta \alpha_i \le \omega(\operatorname{mesh}(P)) \big( \alpha(b) - \alpha(a) \big) . $$
This tends to $0$ with the mesh, and @prop:bv-darboux-criterion gives the integral. For $\alpha \in BV[a, b]$, @thm:bv-jordan writes $\alpha = \alpha(a) + p - n$ with $p$ and $n$ increasing. The integrals against $p$ and $n$ exist, a constant integrator gives $0$, and the sums are linear in the integrator. So $\int f \, d\alpha = \int f \, dp - \int f \, dn$ exists.
:::

The proof gives more for an increasing $\alpha$: the sums approach the integral within $\omega(\operatorname{mesh}(P)) (\alpha(b) - \alpha(a))$, whatever the tags.

## Bounds and the integral as a functional

::: proposition prop:bv-rs-bound (Bounds for the integral)
Let $f$ and $g$ be continuous on $[a, b]$, and let $\alpha \in BV[a, b]$.

1. $\big| \int_a^b f \, d\alpha \big| \le \lVert f \rVert_\infty \, V_a^b(\alpha)$.
2. If $\alpha$ is increasing and $f \le g$, then $\int_a^b f \, d\alpha \le \int_a^b g \, d\alpha$.
3. If $\alpha$ is increasing, there is $\xi \in [a, b]$ with $\int_a^b f \, d\alpha = f(\xi) \big( \alpha(b) - \alpha(a) \big)$.
:::

::: proof
1. Each sum satisfies $|S(f, \alpha, P, t)| \le \sum |f(t_i)| \, |\Delta \alpha_i| \le \lVert f \rVert_\infty V(\alpha, P) \le \lVert f \rVert_\infty V_a^b(\alpha)$, and so does the limit.
2. The sums of $g - f \ge 0$ against an increasing $\alpha$ are nonnegative, and so is their limit.
3. Let $m$ and $M$ be the minimum and the maximum of $f$. By part 2, $\int f \, d\alpha$ lies between $m (\alpha(b) - \alpha(a))$ and $M (\alpha(b) - \alpha(a))$. If $\alpha(b) = \alpha(a)$, any $\xi$ works. Otherwise the quotient $\int f \, d\alpha / (\alpha(b) - \alpha(a))$ lies in $[m, M]$, and the intermediate value theorem gives $\xi$.
:::

Part 1 says that for fixed $\alpha \in BV[a, b]$ the map
$$ \Lambda_\alpha(f) = \int_a^b f \, d\alpha $$ {#eq:bv-functional}
is a bounded linear map from $C[a, b]$ with the max norm to $\mathbb{R}$, with $\lVert \Lambda_\alpha \rVert \le V_a^b(\alpha)$ in the sense of @def:nsp-operator-norm. A bounded linear map is continuous, so $f_n \to f$ uniformly gives $\int f_n \, d\alpha \to \int f \, d\alpha$. @sec:bv-riesz shows that every bounded linear functional on $C[a, b]$ has this form.

::: proposition prop:bv-rs-additive (Additivity over intervals)
Let $f$ be continuous and $\alpha \in BV[a, b]$, and let $a < c < b$. Then
$$ \int_a^b f \, d\alpha = \int_a^c f \, d\alpha + \int_c^b f \, d\alpha . $$
:::

::: proof
By @prop:bv-additive, $\alpha$ has bounded variation on $[a, c]$ and on $[c, b]$, so the three integrals exist by @thm:bv-rs-exists. Take partitions $P$ of $[a, b]$ that contain $c$, with any tags, and with mesh tending to $0$. Each $S(f, \alpha, P, t)$ is the sum of a Riemann-Stieltjes sum on $[a, c]$ and one on $[c, b]$, with the same mesh bound. Take the limit.
:::

## Integration by parts

::: theorem thm:bv-parts (Integration by parts)
Let $f, \alpha \colon [a, b] \to \mathbb{R}$. If $\int_a^b f \, d\alpha$ exists, then $\int_a^b \alpha \, df$ exists, and
$$ \int_a^b f \, d\alpha + \int_a^b \alpha \, df = f(b) \alpha(b) - f(a) \alpha(a) . $$ {#eq:bv-parts}
:::

::: proof
Let $P = \{x_0, \dots, x_m\}$ with tags $t_i$, and put $t_0 = a$ and $t_{m+1} = b$. We collect the terms of $S(\alpha, f, P, t) = \sum_{i = 1}^{m} \alpha(t_i) \big( f(x_i) - f(x_{i-1}) \big)$ by the values $f(x_i)$, a summation by parts:
$$ f(b) \alpha(b) - f(a) \alpha(a) - S(\alpha, f, P, t) = \sum_{i = 0}^{m} f(x_i) \big( \alpha(t_{i+1}) - \alpha(t_i) \big) . $$
To check this, note that $f(x_0) = f(a)$ and $f(x_m) = f(b)$, and compare the coefficients of each $f(x_i)$ on both sides. The points $a = t_0 \le t_1 \le \dots \le t_{m+1} = b$ form a partition $Q$ of $[a, b]$, once we drop the repeated points, which give zero terms. The point $x_i$ lies in $[t_i, t_{i+1}]$, so it is a tag, and the right side is $S(f, \alpha, Q, x)$. Since $t_{i+1} - t_i \le x_{i+1} - x_{i-1}$ for $1 \le i \le m - 1$, while $t_1 - t_0 \le x_1 - x_0$ and $t_{m+1} - t_m \le x_m - x_{m-1}$, the mesh of $Q$ is at most twice the mesh of $P$. As the mesh of $P$ tends to $0$, so does that of $Q$, and the right side tends to $\int f \, d\alpha$. So the sums $S(\alpha, f, P, t)$ tend to $f(b) \alpha(b) - f(a) \alpha(a) - \int f \, d\alpha$.
:::

For increasing $f$ and $\alpha$ with $f(a) = \alpha(a) = 0$, the formula is a statement about areas (@fig:bv-parts). The curve $t \mapsto (\alpha(t), f(t))$ cuts the rectangle $[0, \alpha(b)] \times [0, f(b)]$ in two parts. The part below the curve has the area $\int f \, d\alpha$, and the part to its left has the area $\int \alpha \, df$.

::: figure fig:bv-parts {fig=n3-bv-parts width=0.6}
The curve $t \mapsto (\alpha(t), f(t))$ for $t \in [0, 2]$, with $\alpha(t) = 2t - t^2/2$ and $f(t) = t^2/2 + t/4$. The region below the curve has the area $\int_0^2 f \, d\alpha = 1$, and the region to its left has the area $\int_0^2 \alpha \, df = 4$. Together they fill the rectangle of area $\alpha(2) f(2) = 2 \cdot 2.5 = 5$.
:::

With @thm:bv-rs-exists the theorem gives a second case of existence: if $f$ has bounded variation and $\alpha$ is continuous, then $\int f \, d\alpha$ exists. For smooth $f$ and $\alpha$, @prop:bv-smooth-integrator turns @eq:bv-parts into the integration by parts of N1 (@thm:integration-by-parts).

## Change of variables

::: proposition prop:bv-change-variables (Change of variables)
Let $\varphi \colon [c, d] \to [a, b]$ be continuous, strictly increasing and onto. If $\int_a^b f \, d\alpha$ exists, then
$$ \int_c^d (f \circ \varphi) \, d(\alpha \circ \varphi) = \int_a^b f \, d\alpha . $$
:::

::: proof
A tagged partition $s_0 < \dots < s_m$ of $[c, d]$ with tags $\tau_i$ maps to the tagged partition $x_i = \varphi(s_i)$ of $[a, b]$ with tags $t_i = \varphi(\tau_i)$, and the two Riemann-Stieltjes sums are equal term by term. Since $\varphi$ is uniformly continuous, the mesh of the image tends to $0$ when the mesh of $s$ does. So the sums on $[c, d]$ tend to $\int_a^b f \, d\alpha$.
:::

An integrator is not tied to a parameter. Only the order of the points and the values of $\alpha$ matter, and an increasing change of the variable changes nothing.

::: check chk:bv-existence
1. Use @eq:bv-parts to compute $\int_0^3 \lfloor x \rfloor \, dx$ from @eq:bv-floor-sum.
2. Let $\alpha$ be increasing on $[0, 1]$ with $\alpha(1) - \alpha(0) = 2$. Show that $\big| \int_0^1 \sin(e^x) \, d\alpha \big| \le 2$.
3. Show that $\int_{-1}^{1} x \, d|x| = 1$ by @prop:bv-rs-additive and @prop:bv-smooth-integrator, and check the answer with @eq:bv-parts.
:::
