---
title: Concentration on low degrees
---

A table on $n$ bits has $2^n$ coefficients, and in general we need all of them to know the function. Many functions of interest put almost all of their Fourier weight on sets of small size. For such a function, a polynomial of low degree is a good approximation, and the polynomial has few coefficients. This section gives three conditions that force this concentration. @sec:tlrn-low-degree turns the concentration into an algorithm.

::: definition def:tlrn-concentration (Spectral concentration) {lean="none: planned for Math3/D9/Ch05Learning.lean, which is not written yet"}
Let $f \colon \{-1, 1\}^n \to \mathbb{R}$, let $\varepsilon \ge 0$, and let $\mathcal{F}$ be a family of subsets of $[n]$. The function $f$ is *$\varepsilon$-concentrated on $\mathcal{F}$* if

$$ \sum_{S \notin \mathcal{F}} \hat{f}(S)^2 \le \varepsilon . $$

For a real $d \ge 0$, $f$ is *$\varepsilon$-concentrated up to degree $d$* if it is $\varepsilon$-concentrated on $\{S : \lvert S \rvert \le d\}$. We call this property **spectral concentration**.
:::

Let $g = \sum_{S \in \mathcal{F}} \hat{f}(S) \chi_S$. By Parseval's identity, $\mathbb{E}[(f - g)^2] = \sum_{S \notin \mathcal{F}} \hat{f}(S)^2$. So concentration on $\mathcal{F}$ says that a combination of the $\chi_S$ with $S \in \mathcal{F}$ is close to $f$ in mean square. Every $f$ with $\mathbb{E}[f^2] \le 1$ is $1$-concentrated on the empty family, and every $f$ is $0$-concentrated up to degree $n$. The definition is of interest when $\varepsilon$ is small and $\mathcal{F}$ has few members. The family of the sets of size at most $d$ has $\sum_{j \le d} \binom{n}{j} \le (n + 1)^d$ members, for an integer $d \ge 0$. Indeed, $d$ choices, each from $[n]$ or "nothing", give every set of size at most $d$.

## Three conditions

::: proposition prop:tlrn-influence (Low total influence) {lean="none: planned for Math3/D9/Ch05Learning.lean, which is not written yet"}
Let $f \colon \{-1, 1\}^n \to \mathbb{R}$ and $\varepsilon > 0$. Then $f$ is $\varepsilon$-concentrated up to degree $\mathbf{I}[f] / \varepsilon$.
:::

::: proof
Let $d = \mathbf{I}[f] / \varepsilon$. If $d = 0$, then $\mathbf{I}[f] = \sum_S \lvert S \rvert \hat{f}(S)^2 = 0$ by @prop:infl-fourier, so $\hat{f}(S) = 0$ for all $S \ne \emptyset$, and the sum over $\lvert S \rvert > 0$ is $0$. If $d > 0$, then each $S$ with $\lvert S \rvert > d$ has $1 < \lvert S \rvert / d$, so

$$ \sum_{\lvert S \rvert > d} \hat{f}(S)^2 \le \frac{1}{d} \sum_{\lvert S \rvert > d} \lvert S \rvert \hat{f}(S)^2 \le \frac{\mathbf{I}[f]}{d} = \varepsilon . $$
:::

This is Markov's inequality (@thm:markov-inequality) for the size of a random set $S$ drawn with probability $\hat{f}(S)^2$, when $f$ is Boolean.

::: proposition prop:tlrn-noise (Low noise sensitivity) {lean="none: planned for Math3/D9/Ch05Learning.lean, which is not written yet"}
Let $f \colon \{-1, 1\}^n \to \{-1, 1\}$ and $0 < \delta \le \frac{1}{2}$. Then $f$ is $\varepsilon$-concentrated up to degree $1/\delta$, with

$$ \varepsilon = \frac{2}{1 - e^{-2}} \operatorname{NS}_\delta[f] \approx 2.3130 \operatorname{NS}_\delta[f] . $$
:::

::: proof
By @prop:nstb-stability, part 2, $\operatorname{NS}_\delta[f] = \frac{1}{2} \sum_k (1 - (1 - 2\delta)^k) W^k[f]$. Each term is at least $0$, since $0 \le 1 - 2\delta < 1$. For $k \ge 1/\delta$, the inequality $1 - t \le e^{-t}$ gives $(1 - 2\delta)^k \le e^{-2\delta k} \le e^{-2}$. Keep only these terms:

$$ \operatorname{NS}_\delta[f] \ge \frac{1 - e^{-2}}{2} \sum_{k \ge 1/\delta} W^k[f] . $$

So the weight on sets of size at least $1/\delta$ is at most $\varepsilon$. The weight above degree $1/\delta$ is part of it.
:::

The constant $\frac{2}{1 - e^{-2}}$ cannot be made smaller in a bound of this form, for all $\delta$ and $n$ (@exr:tlrn-constant). The parity $\chi_{[k]}$ with $\delta = \frac{1}{k}$ comes close. Its weight at size $k$ is $1$, and the ratio of $1$ to its noise sensitivity is $2.0000$ for $k = 2$, $2.0769$ for $k = 3$, $2.2406$ for $k = 10$, $2.3058$ for $k = 100$ and $2.3123$ for $k = 1000$.

For a decision tree (@def:dsen-tree), the *size* is the number of its leaves. We assume, as we may, that no path asks for the same index twice. Let $P$ be a path from the root to a leaf of depth $\ell$, with the questions $i_1, \dots, i_\ell$ and the answers $b_1, \dots, b_\ell$. The input $x$ follows $P$ exactly when $x_{i_j} = b_j$ for all $j$, and its indicator is

$$ \mathbf{1}_P(x) = \prod_{j=1}^{\ell} \frac{1 + b_j x_{i_j}}{2} = 2^{-\ell} \sum_{J \subseteq [\ell]} \prod_{j \in J} b_j x_{i_j} . $$ {#eq:tlrn-path}

The indices are distinct, so this is a Fourier expansion: it has $2^\ell$ coefficients, each $\pm 2^{-\ell}$, on sets of size at most $\ell$. The probability that a uniform $x$ follows $P$ is $\mathbb{E}[\mathbf{1}_P] = 2^{-\ell}$. A tree with leaf values $v_P$ computes $f = \sum_P v_P \mathbf{1}_P$, since each $x$ follows exactly one path.

::: proposition prop:tlrn-tree (Small decision trees) {lean="none: planned for Math3/D9/Ch05Learning.lean, which is not written yet"}
Let $f \colon \{-1, 1\}^n \to \{-1, 1\}$ be computed by a decision tree of size $s$, and let $0 < \varepsilon \le 1$. Then $f$ is $\varepsilon$-concentrated up to degree $\log_2 (s / \varepsilon)$.
:::

::: proof
Let $d = \lfloor \log_2(s/\varepsilon) \rfloor$, an integer at least $0$ since $s \ge 1 \ge \varepsilon$. Let $g$ be the sum of $v_P \mathbf{1}_P$ over the paths $P$ of depth at most $d$. By @eq:tlrn-path, $\hat{g}(S) = 0$ for $\lvert S \rvert > d$. On an input whose path has depth at most $d$, $g(x) = f(x)$. On the other inputs $g(x) = 0$, so $(f - g)(x)^2 = 1$. Those inputs follow a path that passes through a vertex at depth $d + 1$. Each such vertex is reached with probability $2^{-d-1}$. There are at most $s$ such vertices, since each has a leaf below it and the leaves below different vertices at the same depth are different. So

$$ \sum_{\lvert S \rvert > d} \hat{f}(S)^2 = \sum_{\lvert S \rvert > d} (\hat{f}(S) - \hat{g}(S))^2 \le \mathbb{E}[(f - g)^2] \le s \, 2^{-d-1} < \varepsilon , $$

where the first inequality is Parseval's identity for $f - g$, and the last step uses $2^{d + 1} > s/\varepsilon$.
:::

## Three functions on twelve bits

@fig:tlrn-tail shows the tail $\sum_{\lvert S \rvert > k} \hat{f}(S)^2$ against $k$ for three functions on $12$ bits. The program computes the coefficients exactly.

- The halfspace $\operatorname{sgn}(2x_1 + x_2 + \dots + x_{12})$ has $\mathbf{I}[f] = 2.7070$ and a tail of $0.3338$ above degree $1$. It is an odd function, so its weight lies on odd sizes, and the tail falls only at odd $k$.
- The tribes function with four tribes of three bits each has $\mathbf{I}[f] = 2.0098$ and a tail of $0.0909$ above degree $3$.
- A random table, with the seed $(12, 2026)$, has $\mathbf{I}[f] = 5.9854$, close to $\frac{n}{2} = 6$, and a tail of $0.6069$ above degree $5$.

For the tribes function and $\varepsilon = 0.1$, @prop:tlrn-influence gives the degree $20.098$, which is larger than $n$ and says nothing. The true tail is below $0.1$ already above degree $3$. The bound of the proposition is crude, but it holds for every function, and it is the bound that we can prove for whole classes in @sec:tlrn-classes.

::: figure fig:tlrn-tail {fig=d9-tlrn-tail width=0.7}
The tail weight above degree $k$, for $k = 0, \dots, 12$, of three functions on $12$ bits: the halfspace $\operatorname{sgn}(2x_1 + x_2 + \dots + x_{12})$, the tribes function with four tribes of three bits, and a random table. The tribes function drops below $0.1$ above degree $3$. The tail of the halfspace falls slowly, and only at odd $k$. The random table keeps most of its weight above degree $4$.
:::

::: check chk:tlrn-concentration

1. A function $f$ on $20$ bits has $\mathbf{I}[f] = 3$. Up to which degree is it $0.1$-concentrated?
2. Why must the tree in @prop:tlrn-tree have no repeated index on a path for @eq:tlrn-path to be a Fourier expansion?
3. Is the parity $\chi_{[n]}$ concentrated up to degree $n - 1$, for any $\varepsilon < 1$?
:::
