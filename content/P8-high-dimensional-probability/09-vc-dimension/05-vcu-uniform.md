---
title: The uniform law
---

Now we put the two parts together. Symmetrization replaces the error by signed sums over the sample. The growth function says that there are few different sums. A maximum of few sub-Gaussian variables is small.

::: theorem thm:vcu-uniform (Uniform law for a class of sets) {lean="none: Mathlib has no symmetrization and no bound for the mean of a maximum"}
Let $\mathcal{A}$ be a class of sets that follows the rule for suprema, with the growth function $\Pi$. Then for every law $P$ and every $N \ge 1$
$$ \mathbb{E} \sup_{A \in \mathcal{A}} \lvert P_N(A) - P(A) \rvert \le 2 \sqrt{\frac{2 \log(2 \Pi(N))}{N}} . $$ {#eq:vcu-uniform}
If $\mathcal{A}$ has the VC dimension $d$ and $N \ge d \ge 1$, then $\log(2 \Pi(N)) \le \log 2 + d \log(eN/d)$.
:::

::: proof
By @thm:vcu-symmetrization it is enough to show that
$$ \mathbb{E} \sup_{A \in \mathcal{A}} \Big\lvert \frac1N \sum_{i=1}^N \varepsilon_i \mathbf{1}_A(X_i) \Big\rvert \le \sqrt{\frac{2 \log(2\Pi(N))}{N}} . $$
The signs are independent of the sample, so we can keep the sample fixed and take the mean over the signs first. For a fixed sample the set $T$ of the vectors $t = (\mathbf{1}_A(X_1), \ldots, \mathbf{1}_A(X_N))$ is finite, with at most $\Pi(N)$ members. Put $V_t = \frac1N \sum_i \varepsilon_i t_i$. Since $\cosh u \le e^{u^2/2}$ and $t_i \in \{0, 1\}$,
$$ \mathbb{E} e^{\lambda V_t} = \prod_{i=1}^N \cosh\Big( \frac{\lambda t_i}{N} \Big) \le e^{\lambda^2/(2N)} \qquad (\lambda \in \mathbb{R}) . $$
So the second part of @prop:sgv-maximum with $\sigma = 1/\sqrt N$ gives $\mathbb{E} \max_{t \in T} \lvert V_t \rvert \le \sqrt{2 \log(2\Pi(N))/N}$. This holds for every sample, and the mean over the sample proves @eq:vcu-uniform. The last claim is @eq:vcu-sauer.
:::

The factor $2$ inside the logarithm comes from the absolute value. Without it, the first part of @prop:sgv-maximum gives
$$ R_N(\mathcal{A}) \le \sqrt{\frac{2 \log \Pi(N)}{N}} , $$ {#eq:vcu-one-sided}
where $R_N(\mathcal{A})$ is the Rademacher complexity of the indicators.

::: example ex:vcu-ten-thousand (Half-planes and 10,000 points)
Let $P$ be a law on $\mathbb{R}^2$ with a density, and $N = 10{,}000$. The sum in @eq:vcu-sauer with $d = 3$ is $1.67 \cdot 10^{11}$, and @eq:vcu-uniform gives $0.146$. With probability $1$ the sample is in general position. So in the proof we can use $c(N) = 99{,}990{,}002$ from @eq:vcu-count in place of $\Pi(N)$, and the bound becomes $0.124$. For the standard Gaussian law and $N = 1{,}000$ the bound with $c(N)$ is $0.341$. The mean over @@DR@@ simulated samples is @@M1000@@, about @@RATIO@@ times less. The order $\sqrt{(\log N)/N}$ is not far from the truth, but the constant is.
:::

By @prop:vcu-tail the same bound plus $\sqrt{2 \log(1/\delta)/N}$ holds for the error itself with a probability of at least $1 - \delta$. With $\delta = N^{-2}$ the first lemma of Borel and Cantelli (@thm:borel-cantelli-first) shows that the error tends to $0$ almost surely, for each class with a finite VC dimension. For half-lines this is the theorem of Glivenko and Cantelli again.

## Which classes have a uniform law?

The bound @eq:vcu-uniform does not contain the law $P$. We take this as the definition. A class $\mathcal{A}$ satisfies a **uniform law of large numbers** if
$$ \sup_P \, \mathbb{E} \sup_{A \in \mathcal{A}} \lvert P_N(A) - P(A) \rvert \to 0 \qquad (N \to \infty) , $$ {#eq:vcu-uniform-law}
where the first supremum is over all probability measures on $S$. So one rate holds for all $P$.

::: theorem thm:vcu-characterization (Finite dimension and uniform laws) {lean="none: Mathlib has no uniform law for a class of sets"}
Let $\mathcal{A}$ be a class of sets that follows the rule for suprema. It satisfies a uniform law of large numbers if and only if its VC dimension is finite. If the dimension is infinite, then the supremum over $P$ in @eq:vcu-uniform-law is equal to $1$ for every $N$.
:::

::: proof
Let the dimension $d$ be finite. If $d \ge 1$, then @eq:vcu-uniform is at most $2 \sqrt{2(\log 2 + d \log(eN/d))/N}$ for $N \ge d$, for every $P$, and this tends to $0$. If $d = 0$, then $\Pi(N) = 1$, and @eq:vcu-uniform tends to $0$ too.

Let the dimension be infinite. Fix $N$ and a number $M > N$. Some set $F$ of $M$ points is shattered. Let $P$ be the uniform law on $F$. For a sample from $P$ let $D \subset F$ be the set of the values $X_1, \ldots, X_N$. The class cuts out $D$, so there is $A \in \mathcal{A}$ with $A \cap F = D$. Then $P_N(A) = 1$ and $P(A) = \lvert D \rvert / M \le N/M$. So the largest error is at least $1 - N/M$ for every sample, and $M$ is arbitrary.
:::

The second part is the example of the finite sets in @sec:vcu-opening again: the class is so rich that a member can hold the sample and miss nearly everything else. With $M = 2N$ the error is at least $\frac12$.

For one law $P$ the class can be larger. Let $\mathcal{A}$ hold all subsets of $S = \{1, 2, \ldots\}$. Its dimension is infinite. For a law $P$ with the masses $p_k$ the largest error is $\frac12 \sum_k \lvert P_N(\{k\}) - p_k \rvert$, and the mean of the term $k$ is at most $\min(2p_k, \sqrt{p_k/N})$. So the mean of the largest error tends to $0$ for each $P$, by dominated convergence for the sum over $k$. But the rate depends on $P$, and no rate holds for all laws.

::: check chk:vcu-uniform
1. For which steps of the proof of @thm:vcu-uniform is it important that $\Pi(N)$ counts vectors at $N$ points and not sets in $\mathcal{A}$?
2. A class has the VC dimension $10$. Bound the mean of the largest error for $N = 10^6$.
3. Let $\mathcal{A}$ be the class of @ex:vcu-sine. Does the uniform law for one fixed $P$ with a density follow or fail by @thm:vcu-characterization?
:::
