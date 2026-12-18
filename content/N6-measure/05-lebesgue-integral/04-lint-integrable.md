---
title: Integrable functions
---

A function with both signs has an area above the axis and an area below it. The integral should be the first minus the second. In @fig:lint-parts the function $f$ is split into the part above the axis and the part below it, each drawn as a nonnegative function. Each part has an integral by @sec:lint-nonnegative, and we subtract.

::: figure fig:lint-parts {fig=n6-lint-parts width=0.95}
Left: $f(x) = \cos x + 0.4$ on $[0, 2\pi]$. Middle: its positive part $f^+ = \max(f, 0)$. Right: its negative part $f^- = \max(-f, 0)$, drawn above the axis. Then $f = f^+ - f^-$ and $|f| = f^+ + f^-$.
:::

## The definition

For a measurable $f : X \to \overline{\mathbb{R}}$, the **positive part** of $f$ is $f^+ = \max(f, 0)$ and the **negative part** is $f^- = \max(-f, 0)$. Both are at least $0$, and they are measurable, since $\{f^+ > t\}$ is $\{f > t\}$ for $t \ge 0$ and $X$ for $t < 0$, and $f^- = (-f)^+$, and at each point one of them is $0$. So
$$ f = f^+ - f^- , \qquad |f| = f^+ + f^- . $$

::: definition def:lint-integrable (Integrable function)
A measurable $f : X \to \overline{\mathbb{R}}$ is an **integrable function** on $(X, \mathcal{A}, \mu)$ if $\int |f| \, d\mu < \infty$.
:::

::: definition def:lint-integral (Integral of an integrable function)
The integral of an integrable $f$ is
$$ \int f \, d\mu = \int f^+ \, d\mu - \int f^- \, d\mu . $$
:::

Both terms are at most $\int |f| \, d\mu < \infty$ by @thm:lint-additive, so the difference has a meaning. For $f \ge 0$ we have $f^- = 0$, and the integral is the one of @def:lint-nonnegative. On $\mathbb{N}$ with the counting measure, $a$ is integrable exactly when $\sum |a_n| < \infty$, and then $\int a = \sum a_n^+ - \sum a_n^- = \sum a_n$. So integrable sequences are the absolutely convergent series. The sequence $a_n = (-1)^n / n^2$ is integrable. The sequence $a_n = (-1)^{n+1} / n$ is not, although its series converges to $\log 2$: its positive and negative parts both have the sum $\infty$, and the integral gives no meaning to $\infty - \infty$.

## Linearity

::: theorem thm:lint-linear (Linearity and monotonicity)
Let $f$ and $g$ be integrable, with real values, and let $a, b \in \mathbb{R}$. Then $af + bg$ is integrable, and
$$ \int (af + bg) \, d\mu = a \int f \, d\mu + b \int g \, d\mu . $$
If $f \le g$, then $\int f \, d\mu \le \int g \, d\mu$. Also $\big| \int f \, d\mu \big| \le \int |f| \, d\mu$.
:::

::: proof
From $|af + bg| \le |a| |f| + |b| |g|$, @thm:lint-additive and the rule for constants, $af + bg$ is integrable. For $a \ge 0$, $(af)^\pm = a f^\pm$, and $(-f)^\pm = f^\mp$. So $\int af = a \int f$ for all real $a$. For the sum let $h = f + g$. Then $h^+ - h^- = f^+ - f^- + g^+ - g^-$, so
$$ h^+ + f^- + g^- = h^- + f^+ + g^+ . $$
Both sides are sums of nonnegative functions with finite integrals. @thm:lint-additive gives the same number on both sides, and moving the terms gives $\int h = \int f + \int g$. If $f \le g$, then $\int g - \int f = \int (g - f) \ge 0$. Last, $-|f| \le f \le |f|$ gives $-\int |f| \le \int f \le \int |f|$.
:::

The theorem needs real values, since $f + g$ has no meaning at a point where $f = \infty$ and $g = -\infty$. The next results show that such points form a null set, so they do no harm.

## Markov's inequality

A nonnegative function with a small integral cannot be large on a big set. @fig:lint-markov shows the reason: the rectangle of height $t$ over the set $\{f \ge t\}$ lies under the graph of $f$.

::: figure fig:lint-markov {fig=n6-lint-markov width=0.7}
The function $f(x) = x^2$ on $[0, 2]$ and the height $t = 1$. The set $\{f \ge 1\}$ is $[1, 2]$, and the shaded rectangle $t \cdot m\{f \ge t\} = 1$ lies under the graph. So it is at most $\int_0^2 x^2 \, dx = \frac83$.
:::

::: proposition prop:lint-markov (Markov's inequality)
Let $f$ be measurable and $t > 0$. Then
$$ \mu\{|f| \ge t\} \le \frac1t \int |f| \, d\mu . $$
:::

::: proof
The simple function $t \mathbf{1}_{\{|f| \ge t\}}$ is at most $|f|$, so its integral $t \, \mu\{|f| \ge t\}$ is at most $\int |f| \, d\mu$.
:::

This is **Markov's inequality** for a measure. The case of a probability is the inequality of P1, and N3 used the same bound for step functions (@eq:leb-chebyshev).

::: proposition prop:lint-finite-ae (Integrable functions are finite almost everywhere)
If $f$ is integrable, then $\mu\{|f| = \infty\} = 0$.
:::

::: proof
For each $n$, $\{|f| = \infty\} \subseteq \{|f| \ge n\}$, so its measure is at most $\frac1n \int |f| \, d\mu$ by @prop:lint-markov. Let $n \to \infty$.
:::

## Null sets do not count

::: proposition prop:lint-zero-ae (Zero integral)
1. Let $f \ge 0$ be measurable. Then $\int f \, d\mu = 0$ if and only if $f = 0$ almost everywhere.
2. Let $f$ and $g$ be measurable with $f = g$ almost everywhere. If $f, g \ge 0$, then $\int f \, d\mu = \int g \, d\mu$. If $f$ is integrable, then $g$ is integrable and $\int g \, d\mu = \int f \, d\mu$.
:::

::: proof
1. If $\int f = 0$, then $\mu\{f \ge 1/n\} \le n \int f = 0$ for each $n$ by @prop:lint-markov, and $\{f > 0\}$ is the union of these sets. Conversely, let $\mu\{f > 0\} = 0$ and let $0 \le \varphi \le f$ be simple. Each nonzero value of $\varphi$ is taken on a subset of $\{f > 0\}$, so $\int \varphi = 0$. So $\int f = 0$.

2. Let $N$ be a null set with $f = g$ off $N$. First let $f, g \ge 0$. Then $f = f \mathbf{1}_{N^c} + f \mathbf{1}_N$, and $f \mathbf{1}_N = 0$ off $N$, so its integral is $0$ by part 1. By @thm:lint-additive, $\int f = \int f \mathbf{1}_{N^c} = \int g \mathbf{1}_{N^c} = \int g$. In general, $f^\pm = g^\pm$ off $N$. So $\int |g| = \int |f| < \infty$, and we apply the first case to the parts.
:::

So we can change an integrable function on a null set, or leave it undefined there, and the integral does not change. With @prop:lint-finite-ae, each integrable function is equal almost everywhere to a function with real values, and @thm:lint-linear applies to those. In particular $\int |f| \, d\mu = 0$ if and only if $f = 0$ almost everywhere. Chapter 8 turns this into the space $L^1$, whose elements are classes of functions that agree almost everywhere.

::: check chk:lint-integrable
1. Find $f^+$ and $f^-$ for $f(x) = x^3 - x$ on $[-2, 2]$.
2. Is $f(x) = 1/x$ integrable on $[1, \infty)$ with Lebesgue measure? Is $1/x^2$?
3. Let $\int |f| \, dm = 5$. Give an upper bound for $m\{|f| \ge 10\}$.
:::
