---
title: Convergence of histograms
---

Let $S_n$ count the heads in $n$ tosses of a coin with the probability $p$ of heads, with $0 < p < 1$. The standardized count
$$ X_n = \frac{S_n - np}{\sqrt{np(1 - p)}} $$
takes the $n + 1$ values $(k - np)/\sqrt{np(1-p)}$, which lie $h_n = 1/\sqrt{np(1-p)}$ apart. By the theorem of de Moivre and Laplace (@thm:de-moivre-laplace), $X_n$ tends in distribution to a standard normal variable $Z$. This section asks in which sense the laws of $X_n$ converge, and fixes the answer as a definition.

## Means of bounded functions

::: example ex:wconv-binomial-means (Means under binomial laws)
Take $p = 0.3$. The Go program sums over the $n + 1$ atoms of $X_n$ to get exact means. For $f(x) = \cos x$ it gives:

| $n$ | $5$ | $20$ | $100$ | $1000$ | limit |
| --- | --- | --- | --- | --- | --- |
| $\mathbb{E}[\cos X_n]$ | $0.5989$ | $0.6046$ | $0.6062$ | $0.6065$ | $0.6065$ |
| $\mathbb{P}(X_n \le 1)$ | $0.8369$ | $0.8867$ | $0.8371$ | $0.8415$ | $0.8413$ |

The limit of the first row is $\mathbb{E}[\cos Z] = e^{-1/2}$, and the limit of the second row is $\Phi(1)$. The second row does not move steadily toward its limit. The indicator of $(-\infty, 1]$ is not continuous, and the value $\mathbb{P}(X_n \le 1)$ depends on where the lattice points fall near $1$. For $n = 20$ an atom of mass $0.1144$ sits at $0.976$, a little to the left of $1$, and it counts in full.
:::

The first row converges smoothly, since $\cos$ is continuous and changes little between nearby atoms. Probabilities of sets can behave much worse.

::: proposition prop:wconv-lattice (Set by set convergence fails)
Let $A$ be the set of all values $(k - np)/\sqrt{np(1-p)}$ for $n \ge 1$ and $0 \le k \le n$. Then $\mathbb{P}(X_n \in A) = 1$ for each $n$, but $\mathbb{P}(Z \in A) = 0$.
:::

::: proof
Each $X_n$ takes its values in $A$. The set $A$ is countable, and the normal law has a density, so it gives each point and hence each countable set the probability $0$.
:::

::: lean prop:wconv-lattice
:::

So the laws $\mu_n$ of $X_n$ do not converge to the normal law $\mu$ in the sense $\mu_n(B) \to \mu(B)$ for all Borel sets $B$. The means of bounded continuous functions are the right test.

## The definition

Let $(S, d)$ be a metric space with its Borel σ-algebra $\mathcal{B}(S)$. A law on $S$ is a probability measure on $\mathcal{B}(S)$. Write $C_b(S)$ for the bounded continuous functions $f : S \to \mathbb{R}$.

::: definition def:wconv-weak (Weak convergence)
Laws $\mu_n$ on $S$ *converge weakly* to a law $\mu$, written $\mu_n \Rightarrow \mu$, if
$$ \int_S f \, d\mu_n \to \int_S f \, d\mu \qquad \text{for each } f \in C_b(S) . $$ {#eq:wconv-weak}
Random elements $X_n$ and $X$ of $S$ *converge in law*, written $X_n \Rightarrow X$, if their laws converge weakly: $\mathbb{E}[f(X_n)] \to \mathbb{E}[f(X)]$ for each $f \in C_b(S)$.
:::

::: lean def:wconv-weak
:::

The variables $X_n$ may live on different probability spaces, since only their laws enter. N6 defines the weak convergence of finite measures in the same way (@def:rmk-weak-convergence). The name "weak" comes from functional analysis: it is the convergence of $\mu_n$ tested against the functions $f$ one at a time.

The limit is unique. If $\mu_n \Rightarrow \mu$ and $\mu_n \Rightarrow \nu$, then $\int f \, d\mu = \int f \, d\nu$ for each $f \in C_b(S)$. For a closed set $F$ the functions $f_k(x) = \max(0, 1 - k \, d(x, F))$ are bounded and continuous, and they decrease to $\mathbf{1}_F$ as $k \to \infty$. By dominated convergence (@thm:mct-dominated), $\mu(F) = \nu(F)$. The closed sets form a π-system that generates $\mathcal{B}(S)$, so $\mu = \nu$ by @thm:pspace-law-unique.

## On the line it is convergence in distribution

P1 defined $X_n \xrightarrow{d} X$ by the distribution functions (@def:convergence-in-distribution): $F_n(x) \to F(x)$ at each point $x$ where $F$ is continuous. The two definitions agree.

::: proposition prop:wconv-cdf (Weak convergence on the line)
Let $\mu_n$ and $\mu$ be laws on $\mathbb{R}$ with the distribution functions $F_n$ and $F$. Then $\mu_n \Rightarrow \mu$ if and only if $F_n(x) \to F(x)$ at each point $x$ where $F$ is continuous.
:::

::: proof
Suppose that $\mu_n \Rightarrow \mu$, and let $F$ be continuous at $x$. For $\delta > 0$ let $f$ be $1$ on $(-\infty, x]$, $0$ on $[x + \delta, \infty)$ and linear in between. Then $\mathbf{1}_{(-\infty, x]} \le f \le \mathbf{1}_{(-\infty, x + \delta]}$, so
$$ \limsup_n F_n(x) \le \lim_n \int f \, d\mu_n = \int f \, d\mu \le F(x + \delta) . $$
Let $\delta \downarrow 0$: $\limsup_n F_n(x) \le F(x)$ by right continuity. Let $g$ be $1$ on $(-\infty, x - \delta]$, $0$ on $[x, \infty)$ and linear in between. In the same way $\liminf_n F_n(x) \ge F(x - \delta)$, and $F(x - \delta) \to F(x)$ as $\delta \downarrow 0$, since $F$ is continuous at $x$.

Conversely, suppose that $F_n(x) \to F(x)$ at each point of the set $D$ where $F$ is continuous. The function $F$ has at most countably many jumps, so $D$ is dense. Let $f \in C_b(\mathbb{R})$ with $|f| \le M$, and let $\varepsilon > 0$. Choose $a < b$ in $D$ with $F(a) < \varepsilon$ and $1 - F(b) < \varepsilon$. The function $f$ is uniformly continuous on $[a, b]$, so there are points $a = x_0 < x_1 < \cdots < x_k = b$ in $D$ with $|f(x) - f(x_i)| \le \varepsilon$ for $x_{i-1} < x \le x_i$. Let
$$ g = \sum_{i=1}^k f(x_i) \, \mathbf{1}_{(x_{i-1}, x_i]} , \qquad \int g \, d\mu_n = \sum_{i=1}^k f(x_i) \big( F_n(x_i) - F_n(x_{i-1}) \big) . $$
The right side tends to $\int g \, d\mu$, since each $x_i$ lies in $D$. On $(a, b]$ we have $|f - g| \le \varepsilon$, and outside it $|f - g| = |f| \le M$. So
$$ \Big| \int f \, d\mu_n - \int g \, d\mu_n \Big| \le \varepsilon + M \big( F_n(a) + 1 - F_n(b) \big) , $$
and the same holds for $\mu$. As $n \to \infty$ the right side tends to $\varepsilon + M(F(a) + 1 - F(b)) < \varepsilon + 2M\varepsilon$. Hence $\limsup_n |\int f \, d\mu_n - \int f \, d\mu| \le 2\varepsilon(1 + 2M)$. Since $\varepsilon$ was arbitrary, $\int f \, d\mu_n \to \int f \, d\mu$.
:::

::: lean prop:wconv-cdf
:::

So all the results of P1 on convergence in distribution hold for weak convergence on the line, and the reverse. The central limit theorem (@thm:clt) is a statement on weak convergence. In P1, @prop:clt-polya showed that the convergence of $F_n$ is uniform when $F$ is continuous. The size of this uniform gap, the Kolmogorov distance, comes back in @sec:wconv-slutsky.

::: pitfall pit:wconv-densities (Weak convergence says nothing about sets of measure zero)
Weak convergence allows the laws $\mu_n$ to give mass to sets that $\mu$ ignores, as @prop:wconv-lattice shows. Each $\mu_n$ may be discrete while $\mu$ has a density: the uniform laws on $\{1/n, 2/n, \ldots, 1\}$ converge weakly to the uniform law on $[0, 1]$. The reverse also occurs: the uniform laws on $[0, 1/n]$ converge weakly to $\delta_0$. Densities need not converge either, as P1 noted in @pit:clt-no-density.
:::

::: check chk:wconv-histograms
1. For $p = \frac12$ and $n$ even, $X_n$ has an atom at $0$. Does $\mathbb{P}(X_n \le 0) \to \frac12$ follow from @prop:wconv-cdf? What about $\mathbb{P}(X_n < 0)$?
2. Let $\mu_n$ be the uniform law on $[0, 1/n]$. To which law does $\mu_n$ converge weakly? Compute $\mu_n(\{0\})$ and the value of the limit at $\{0\}$.
3. Why does the proof of @prop:wconv-cdf need the points $x_i$ in $D$?
:::
