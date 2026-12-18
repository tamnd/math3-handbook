---
title: Solutions
---

## Check yourself

::: answer chk:indep-generators
1. Yes. $\mathbb{P}(X \text{ even}) = \frac12$ and $\mathbb{P}(X + Y = 7) = \frac16$, and the three outcomes $(2, 5)$, $(4, 3)$, $(6, 1)$ give $\mathbb{P}(\text{both}) = \frac{3}{36} = \frac12 \cdot \frac16$. The σ-algebras are also independent. Let $D = \{X + Y = 7\}$. For each event $E = \{X \in B\}$, exactly one outcome of $D$ has $X = x$ for each $x \in B$, so $\mathbb{P}(E \cap D) = \lvert B \rvert / 36 = \mathbb{P}(E) \cdot \frac16$. The product rule for $D^c$, $\varnothing$ and $\Omega$ follows.
2. The proof extends the product rule from $\mathcal{P}_i$ to $\sigma(\mathcal{P}_i)$ with the π-λ theorem, which needs a π-system. With the events of @ex:indep-xor, the classes $\{E_1, E_2\}$ and $\{E_3\}$ are independent, since $\mathbb{P}(E_1 \cap E_3) = \mathbb{P}(E_2 \cap E_3) = \frac14$. But $E_1 \cap E_2$ is in $\sigma(\{E_1, E_2\})$, and $\mathbb{P}(E_1 \cap E_2 \cap E_3) = 0 \ne \frac14 \cdot \frac12$. The class $\{E_1, E_2\}$ is not a π-system.
3. Yes. By @thm:indep-grouping, $\sigma(X_2, X_4, \ldots)$ and $\sigma(X_1, X_3, \ldots)$ are independent. The first sum is a limit of measurable functions of $X_2, X_4, \ldots$, so it is measurable for the first σ-algebra, and the second sum for the second one.
:::

::: answer chk:indep-products
1. By @prop:indep-product-law and Tonelli's theorem, $\mathbb{P}(X \le Y) = \int_0^\infty \int_x^\infty e^{-x} e^{-y} \, dy \, dx = \int_0^\infty e^{-2x} \, dx = \frac12$. This also follows from the symmetry of $(X, Y)$ and $\mathbb{P}(X = Y) = 0$.
2. $XY = X^3 = X$, so $\mathbb{E}[XY] = \mathbb{E}[X] = 0 = \mathbb{E}[X] \, \mathbb{E}[Y]$. But $\mathbb{P}(X = 0, Y = 1) = 0$, while $\mathbb{P}(X = 0) \, \mathbb{P}(Y = 1) = \frac13 \cdot \frac23$.
3. Yes. The first coordinate of a point of the diagonal is uniform on $[0, 1]$ under $\nu_2$, so $\nu_2$ maps to $\nu_1$. The sequence starts with $X_1$ uniform on $[0, 1]$ and $X_2 = X_1$.
:::

::: answer chk:indep-pairwise
1. Here $B_1 = 1$, $B_2 = 0$ and $B_3 = 1$. The bits are $Y_{\{1\}} = 1$, $Y_{\{2\}} = 0$, $Y_{\{1, 2\}} = 1$, $Y_{\{3\}} = 1$, $Y_{\{1, 3\}} = 0$, $Y_{\{2, 3\}} = 1$ and $Y_{\{1, 2, 3\}} = 0$. Four of them are $1$.
2. By @prop:indep-variance-pairwise, $\operatorname{Var}(\bar X_n) = \sigma^2 / n$, and Chebyshev's inequality gives $\mathbb{P}(\lvert \bar X_n - \mu \rvert \ge \varepsilon) \le \sigma^2 / (n \varepsilon^2)$.
3. Two vertices with the same mask always get the same colour. An edge between them is never cut, and the mean of the cut is then below $m / 2$. The proof of $m / 2$ uses that the two bits of an edge are independent, and this needs two distinct sets.
:::

::: answer chk:indep-borel-cantelli
1. Yes. By the integral test, $\sum_{n \ge 2} 1/(n \log n)$ diverges like $\log \log N$. The events are independent, so by @thm:borel-cantelli-second infinitely many happen, with probability $1$.
2. $N_n = n \mathbf{1}_A$, so $m_n = n/2$ and $\operatorname{Var}(N_n) = n^2 / 4$. The ratio $\operatorname{Var}(N_n) / m_n^2$ is $1$ for each $n$, so the hypothesis $\operatorname{Var}(N_n) / m_n^2 \to 0$ fails. Indeed $\mathbb{P}(\limsup_n A_n) = \mathbb{P}(A) = \frac12$.
3. $\log_2 10^9 \approx 29.9$, so about $30$ heads. The mean is close to $\log_2 n - \frac23 \approx 29.2$.
:::

::: answer chk:indep-tail
1. $\{X_n > 0 \text{ for all } n\}$ is not a tail event, since it depends on $X_1$. $\{X_n > 0 \text{ for all large } n\}$ is one. $\{\sup_n X_n < 1\}$ is not one, since $X_1 = 2$ makes it fail. $\{\sum_n X_n^2 < \infty\}$ is one, since a finite number of terms does not change the convergence.
2. Each event $\{X \in B\}$ is $\{X_{n+1} \in B\}$, so it lies in $\sigma(X_{n+1}, X_{n+2}, \ldots) = \sigma(X)$ for each $n$. So $\mathcal{T} = \sigma(X)$. There is no contradiction, since the $X_n$ are not independent, unless $X$ is constant almost surely.
3. For each $k$, $\limsup_n A_n = \bigcap_{m \ge k} \bigcup_{n \ge m} A_n$, since the unions decrease in $m$. This event lies in $\sigma(\mathbf{1}_{A_k}, \mathbf{1}_{A_{k+1}}, \ldots)$, so it is a tail event of the independent indicators. By @thm:indep-kolmogorov-01 its probability is $0$ or $1$.
:::

::: answer chk:indep-hewitt-savage
1. No for the first event. Take steps with $S_n > 0$ for $100 \le n \le 149$, $S_{149} = 1$, $x_{150} = -1$, $x_{151} = +1$, and steps $+1$ from then on. The only zero after place $100$ is at $n = 150$. The exchange of the places $150$ and $151$ gives $S_{150} = 2$, and the event fails. Yes for the second event: a finite permutation leaves $S_n$ unchanged for all $n$ beyond the largest place it moves.
2. The law is symmetric and not concentrated at $0$, so by part 3, $\limsup_n S_n = +\infty$ and $\liminf_n S_n = -\infty$ almost surely.
3. The event $A_n$ depends on the places $1, \ldots, n$. The proof needs an event $A'_n$ that depends on a block disjoint from these places, so that $A_n$ and $A'_n$ are independent. The exchange of the whole block $1, \ldots, n$ with $n + 1, \ldots, 2n$ gives this. A permutation that moves only the place $1$ leaves $A'_n$ dependent on the places $2, \ldots, n$.
:::

::: answer chk:indep-uses
1. It is not a tail event: a change of $\varepsilon_1$ changes the sum by $2$. Let $Z = \sum_n \varepsilon_n / n$. Its law is symmetric, so $\mathbb{P}(Z \le 1) \ge \mathbb{P}(Z \le 0) \ge \frac12$. Choose $k$ with $\sum_{n \le k} 1/n > 2$. The first $k$ signs are $+$ with the probability $2^{-k}$, and the rest $R_k = \sum_{n > k} \varepsilon_n / n$ is independent of them and symmetric, so $\mathbb{P}(R_k \ge 0) \ge \frac12$. On both events $Z > 2$, so $\mathbb{P}(Z > 1) \ge 2^{-k-1} > 0$.
2. If the four edges at $0$ are closed, the event fails, whatever the other edges are. Now take the configuration in which the edges from $(k, 0)$ to $(k + 1, 0)$ are open for $k \ge 1$ and all other edges are closed. The event fails, but it holds when the one edge from $0$ to $(1, 0)$ is opened. So a change of one edge changes the event, and it is not a tail event. Also, for $p_c < p < 1$ its probability $\theta(p)$ lies strictly between $0$ and $1$, which a tail event cannot do. The event "there is an infinite open cluster" is a tail event.
3. The tail σ-algebra of the binary digits $D_1, D_2, \ldots$ of $U$. Normality does not depend on a finite number of digits, and the digits are independent fair bits, so its probability is $0$ or $1$. Borel's theorem says that it is $1$.
:::

## Exercises

::: solution exr:indep-two-events
1. The product rule is clear when one of the two events is $\varnothing$ or $\Omega$. For the others, $\mathbb{P}(A \cap B^c) = \mathbb{P}(A) - \mathbb{P}(A \cap B) = \mathbb{P}(A)(1 - \mathbb{P}(B)) = \mathbb{P}(A) \, \mathbb{P}(B^c)$. Apply this to $B$ and $A$ for $A^c \cap B$, and twice for $A^c \cap B^c$.
2. Each two of the events have $\mathbb{P}(E_i \cap E_j) = \frac14 = \mathbb{P}(E_i) \, \mathbb{P}(E_j)$, so part 1 gives the three pairs. The three σ-algebras are not independent, since $\mathbb{P}(E_1 \cap E_2 \cap E_3) = 0 \ne \frac18$.
:::

::: solution exr:indep-xor-family
1. The seeds $(B_1, B_2) = (0, 0), (1, 0), (0, 1), (1, 1)$ give $(Y_{\{1\}}, Y_{\{2\}}, Y_{\{1,2\}}) = (0, 0, 0), (1, 0, 1), (0, 1, 1), (1, 1, 0)$. In each two columns, each of the four pairs of values appears once.
2. Code the sets as masks from $1$ to $7$. The sets are $\{S, T, S \mathbin{\triangle} T\}$, with mask $s \oplus t$ for the third one. There are $7 \cdot 6$ ordered pairs $(S, T)$, and each set of three comes from $6$ of them, so there are $7$ sets. They are the masks $\{1, 2, 3\}$, $\{1, 4, 5\}$, $\{1, 6, 7\}$, $\{2, 4, 6\}$, $\{2, 5, 7\}$, $\{3, 4, 7\}$ and $\{3, 5, 6\}$, the seven lines of the Fano plane.
3. View the masks as vectors of $\{0, 1\}^k$ with addition modulo $2$. Three distinct nonzero masks with $u \ne s \oplus t$ are linearly independent. The map $x \mapsto (Y_S, Y_T, Y_U)$ is linear and has rank $3$, so it is onto $\{0, 1\}^3$, and each value has $2^{k-3}$ seeds. So the three bits are uniform on $\{0, 1\}^3$, and they are mutually independent.
:::

::: solution exr:indep-tail-examples
1. Each $\sigma(X_{n+1}, X_{n+2}, \ldots)$ is $\{\varnothing, \Omega\}$, so the tail σ-algebra is trivial.
2. $\mathcal{T} = \sigma(X)$, as in @chk:indep-tail.
3. The σ-algebra $\sigma(X_{n+1}, X_{n+2}, \ldots)$ is generated by the events $\{X > m\}$ for $m > n$. Each of its events either contains $\{X \le n + 1\}$ or does not meet it. Let $A$ be a tail event. If $A$ meets $\{X \le n\}$ for some $n$, then $A$ contains $\{X \le n'\}$ for each $n' \ge n$, so $A = \Omega$, since $X$ is finite. Otherwise $A = \varnothing$. So the tail σ-algebra is trivial.

The constants in part 1 are independent. In part 2 the $X_n$ are independent only when $X$ is constant almost surely. In part 3 they are not independent in general. If $\mathbb{P}(X \le 1) > 0$ and $\mathbb{P}(X > 2) > 0$, then $\mathbb{P}(X_1 = 0, X_2 = 1) = \mathbb{P}(X \le 1, X > 2) = 0$, while $\mathbb{P}(X_1 = 0) \, \mathbb{P}(X_2 = 1) > 0$. So a trivial tail σ-algebra does not give independence: the converse of the 0-1 law is false.
:::

::: hint exr:indep-tail-examples
In part 3, an event of $\sigma(X_{n+1}, \ldots)$ is $\{X \in B\}$ with $B$ a union of some of the sets $(0, n + 1]$, $(n + 1, n + 2]$, $(n + 2, n + 3]$, and so on.
:::

::: solution exr:indep-joint-cdf
1. The class $\mathcal{P}_X = \{\{X \le x\} : x \in \mathbb{R}\} \cup \{\Omega\}$ is a π-system, since $\{X \le x\} \cap \{X \le x'\} = \{X \le \min(x, x')\}$, and it generates $\sigma(X)$. The same holds for $Y$. The product rule with $\Omega$ is clear, and with the other events it is the hypothesis. So @thm:indep-pi-system gives the independence. The converse is the product rule for two events.
2. If $X$ and $Y$ are independent, their joint law is $\mu_X \otimes \mu_Y$ by @prop:indep-product-law. By Tonelli's theorem (@thm:fub-tonelli) this law has the density $g(x) h(y)$, and two densities of one law agree almost everywhere. Conversely, if $f = g h$ almost everywhere, then Tonelli's theorem gives $\mathbb{P}(X \le x, Y \le y) = \int_{-\infty}^x g \cdot \int_{-\infty}^y h$, and part 1 applies.
3. No. $F(x, y) = \min(x, y)$ is the distribution function of $(U, U)$ for $U$ uniform on $[0, 1]$, since $\mathbb{P}(U \le x, U \le y) = \min(x, y)$. It is not a product: $F(\frac12, \frac12) = \frac12 \ne \frac14$.
:::

::: solution exr:indep-pairwise-variance
1. $\mathbb{E}[Z] = 1023 / 2 = 511.5$, and $\operatorname{Var}(Z) = 1023 / 4 = 255.75$, the sum of the variances.
2. The event is $\lvert Z - 511.5 \rvert \ge 102.3$, so Chebyshev gives at most $255.75 / 102.3^2 \approx 0.0244$.
3. As in @ex:indep-sum-pairwise, $Z = 0$ for the seed $x = 0$, and $Z = 2^{k-1} = 512$ for each of the other $1023$ seeds. So $\mathbb{P}(Z = 0) = 2^{-10}$ and $\mathbb{P}(Z = 512) = 1 - 2^{-10}$. Since $512 / 1023 \approx 0.5005$, only $Z = 0$ is in the event, and its exact probability is $2^{-10} \approx 0.000977$. The bound is $25$ times larger. For $1023$ mutually independent fair bits, the binomial law gives about $1.6 \cdot 10^{-10}$.
:::

::: solution exr:indep-positive-io
1. Let $\pi$ be a finite permutation, and let $N$ be the largest place that it moves. The partial sums of $x \circ \pi$ and $x$ agree for $n \ge N$, so $S_n > 0$ for infinitely many $n$ in both or in neither.
2. Take $x = (-1, +1, -1, +1, \ldots)$, with partial sums $-1, 0, -1, 0, \ldots$, which are never positive. Change only the first step: $x' = (+1, +1, -1, +1, -1, \ldots)$ has the partial sums $1, 2, 1, 2, \ldots$, which are always positive. A tail event lies in $\sigma(X_2, X_3, \ldots)$, so it is $\{(X_2, X_3, \ldots) \in B\}$ for a set $B$, and it cannot separate $x$ from $x'$.
3. The steps have a symmetric law and are not $0$, so part 3 of @prop:indep-walk-return-01 gives $\limsup_n S_n = +\infty$ almost surely. So the probability is $1$.
:::

::: solution exr:indep-limsup-tail
1. For each $m$, $\limsup_n X_n = \limsup_{n \ge m} X_n$ is measurable for $\sigma(X_m, X_{m+1}, \ldots)$. For the means, $S_n / n = S_{m-1} / n + (S_n - S_{m-1}) / n$, and the first term tends to $0$, since $S_{m-1}$ is finite. So $\limsup_n S_n / n = \limsup_n (S_n - S_{m-1}) / n$, which is measurable for $\sigma(X_m, X_{m+1}, \ldots)$.
2. The same proof works, since $S_{m-1} / \sqrt{n} \to 0$.
3. Take $X_1$ a fair bit and $X_n = 0$ for $n \ge 2$. Then $\limsup_n S_n = X_1$, while the tail σ-algebra is trivial, so $X_1$ is not a tail variable. In general, a finite permutation leaves $S_n$ unchanged for large $n$, so each event $\{\limsup_n S_n > a\}$ is $\{X \in B\}$ with a symmetric set $B$, and it is exchangeable.
4. For i.i.d. steps, @prop:indep-tail-constant makes the variables of parts 1 and 2 constant almost surely. @thm:indep-hewitt-savage makes $\limsup_n S_n$ constant almost surely, as in @prop:indep-walk-return-01.
:::

::: solution exr:indep-max-cut
1. Let $\{a, b\}$ be an edge. The masks $a + 1$ and $b + 1$ differ and lie between $1$ and $2^k - 1$, so by @prop:indep-xor the two bits are independent fair bits, and they differ with the probability $\frac12$. The cut is the sum of the indicators of the $m$ edges, so its mean over the uniform seed is $m / 2$. The seed is uniform on the $2^k$ seeds, so this is the exact mean over the seeds.
2. With the vertices $0, \ldots, 4$ and the edges $\{j, j + 1 \bmod 5\}$, the seeds $0, \ldots, 7$ give the cuts $0, 4, 2, 2, 2, 4, 2, 4$. Their mean is $20 / 8 = 2.5 = 5/2$. The best one is $4$. An odd cycle has no cut with all $5$ edges, since the colours would alternate around the cycle. So $4$ is a largest cut.
:::

::: solution exr:indep-radius-laws
1. By the tail formula (@prop:fub-tail-formula), $\mathbb{E}[\log^+ \lvert X_1 \rvert] = \int_0^\infty \mathbb{P}(\lvert X_1 \rvert > e^u) \, du$. For the Cauchy law $\mathbb{P}(\lvert X_1 \rvert > t) \le 2 / (\pi t)$, so the integral is finite and $R = 1$ almost surely.
2. $\mathbb{E}[\log^+ \lvert X_1 \rvert] \ge \int_1^\infty \mathbb{P}(\lvert X_1 \rvert > e^u) \, du = \int_1^\infty \frac{du}{u} = \infty$, so $R = 0$ almost surely.
3. $\log^+ \lvert X_1 \rvert = 0$, and $X_1$ is not almost surely $0$, so $R = 1$ almost surely. Most coefficients are $0$, but infinitely many are $1$.
:::

::: solution exr:indep-infinite-mean
1. For $Y \ge 0$, $\mathbb{E}[Y] \le \sum_{n \ge 0} \mathbb{P}(Y > n)$, since $Y \le \sum_{n \ge 0} \mathbf{1}\{Y > n\}$. Take $Y = \lvert X_1 \rvert / K$. Then $\sum_{n \ge 0} \mathbb{P}(\lvert X_1 \rvert > Kn) = \infty$, and the $X_n$ have one law, so $\sum_{n \ge 1} \mathbb{P}(\lvert X_n \rvert > Kn) = \infty$.
2. The events $\{\lvert X_n \rvert > Kn\}$ are independent, so by @thm:borel-cantelli-second infinitely many happen, with probability $1$. Then $\limsup_n \lvert X_n \rvert / n \ge K$ almost surely. Take $K = 1, 2, \ldots$ and intersect the countably many events.
3. On the event that $S_n / n \to c$ with $c$ finite, the hint gives $X_n / n \to c - c = 0$. By part 2 this event has the probability $0$.
:::

::: solution exr:indep-grouping-proof
1. Let $\mathcal{P}_k$ be the class of the finite intersections $A_{i_1} \cap \cdots \cap A_{i_r}$ with distinct $i_j \in I_k$ and $A_{i_j} \in \mathcal{F}_{i_j}$. An intersection of two such sets is again one, since two events of one $\mathcal{F}_i$ meet in an event of $\mathcal{F}_i$. So $\mathcal{P}_k$ is a π-system. It contains each $\mathcal{F}_i$ with $i \in I_k$ and lies in $\mathcal{G}_k$, so it generates $\mathcal{G}_k$. For distinct $k_1, \ldots, k_s$ and $C_j \in \mathcal{P}_{k_j}$, the sets of indices of the $C_j$ are disjoint, since the $I_k$ are disjoint. The independence of the $\mathcal{F}_i$ gives $\mathbb{P}(C_1 \cap \cdots \cap C_s)$ as the product of the probabilities of all the events $A_i$ in the $C_j$, which is $\mathbb{P}(C_1) \cdots \mathbb{P}(C_s)$. Now @thm:indep-pi-system applies.
2. Take the blocks $\{1, 2\}$, $\{3, 4, 5\}$ and $\{6, 7, \ldots\}$. The map $\omega \mapsto (X_6(\omega), X_7(\omega), \ldots)$ is measurable from $\sigma(X_6, X_7, \ldots)$ to the product σ-algebra, so $h(X_6, X_7, \ldots)$ is measurable for $\mathcal{G}_3$. In the same way $f(X_1, X_2)$ is measurable for $\mathcal{G}_1$ and $g(X_3, X_4, X_5)$ for $\mathcal{G}_2$. Part 1 gives the independence.
3. Take the bits $B_1$, $B_2$ and $B_3 = B_1 \oplus B_2$ of @ex:indep-xor, which are pairwise independent. The blocks $\{1, 2\}$ and $\{3\}$ are disjoint, but $B_3$ is a function of $(B_1, B_2)$, and it is not constant. So $\sigma(B_1, B_2)$ and $\sigma(B_3)$ are not independent.
:::

::: solution exr:indep-kochen-stone
1. By the Cauchy-Schwarz inequality, $\mathbb{E}[Z]^2 = \mathbb{E}[Z \mathbf{1}\{Z > 0\}]^2 \le \mathbb{E}[Z^2] \, \mathbb{P}(Z > 0)$.
2. Fix $k$ and take $Z = N_n - N_{k-1}$, the number of $A_j$ with $k \le j \le n$ that happen. Then $\{Z > 0\} = \bigcup_{j=k}^n A_j$, $\mathbb{E}[Z] = m_n - m_{k-1}$, and $0 \le Z \le N_n$ gives $\mathbb{E}[Z^2] \le \mathbb{E}[N_n^2]$. So
$$ \mathbb{P}\Big( \bigcup_{j \ge k} A_j \Big) \ge \frac{(m_n - m_{k-1})^2}{\mathbb{E}[N_n^2]} = \Big(1 - \frac{m_{k-1}}{m_n}\Big)^2 \frac{m_n^2}{\mathbb{E}[N_n^2]} $$
for each $n \ge k$. Since $m_n \to \infty$, the first factor tends to $1$, so the left side is at least $\limsup_n m_n^2 / \mathbb{E}[N_n^2]$. Let $k \to \infty$: the unions decrease to $\limsup_n A_n$.
3. $\mathbb{E}[N_n^2] = \operatorname{Var}(N_n) + m_n^2$, so $m_n^2 / \mathbb{E}[N_n^2] = 1 / (1 + \operatorname{Var}(N_n) / m_n^2) \to 1$. Part 2 gives $\mathbb{P}(\limsup_n A_n) = 1$.
:::

::: solution exr:indep-hewitt-savage-iid
1. Constant variables are independent of each other and of $X_1$. The set $B = \{x : x_n = 1 \text{ for some } n\}$ is symmetric, so the event $\{X \in B\} = \{X_1 = 1\}$ is exchangeable, and its probability is $\frac12$. The variables do not have one law.
2. The proof uses that the permutation $\pi$ that exchanges the blocks leaves the law of the sequence unchanged. This gives $\mathbb{P}(A \mathbin{\triangle} A'_n) = \mathbb{P}(A \mathbin{\triangle} A_n)$ and $\mathbb{P}(A'_n) = \mathbb{P}(A_n)$. Here the exchange moves $X_1$ to the place $n + 1$, and the law changes.
3. A finite permutation leaves $S_n$ unchanged for $n$ beyond the largest place that it moves, so the event is exchangeable. By @thm:indep-hewitt-savage its probability is $0$ or $1$.
:::

::: solution exr:indep-longest-run-biased
Put $\ell(n) = \log_{1/p} n$, so that $p^{\ell(n)} = 1/n$. Fix $\varepsilon \in (0, 1)$.

The upper bound. Let $A_k$ be the event that the tosses $k, \ldots, k + r_k - 1$ are all heads, with $r_k = \lceil (1 + \varepsilon) \ell(k) \rceil$. Then $\mathbb{P}(A_k) = p^{r_k} \le k^{-(1 + \varepsilon)}$, which has a finite sum, so by @thm:borel-cantelli-first only finitely many $A_k$ happen. As in the proof of @prop:indep-longest-run, $L_n \ge (1 + \varepsilon) \ell(n)$ for infinitely many $n$ would give infinitely many $A_k$.

The lower bound. Let $m = \lceil (1 - \varepsilon) \ell(n) \rceil$ and cut the first $n$ tosses into $\lfloor n/m \rfloor$ blocks of length $m$. Then $p^m \ge p \, n^{-(1 - \varepsilon)}$, and
$$ \mathbb{P}(L_n < m) \le (1 - p^m)^{\lfloor n/m \rfloor} \le \exp\big( - p \, n^{-(1 - \varepsilon)} \lfloor n/m \rfloor \big) \le \exp\Big( - \frac{p \, n^{\varepsilon}}{2m} \Big) $$
for large $n$. Since $m$ grows like $\log n$, these bounds have a finite sum. By @thm:borel-cantelli-first, $L_n \ge (1 - \varepsilon) \ell(n)$ for all large $n$, almost surely. Take $\varepsilon = 1/j$ for $j = 2, 3, \ldots$.
:::

::: solution exr:indep-grundbegriffe
The appendix states the law for a function $f(x_1, x_2, \ldots)$ of independent variables, such that the conditional probability of an event about $f$, given $x_1, \ldots, x_n$, equals its probability, for each $n$. In the language of this chapter, the event is independent of $\sigma(X_1, \ldots, X_n)$ for each $n$, and the conclusion is that its probability is $0$ or $1$. A tail event has this property by @thm:indep-grouping, so @thm:indep-kolmogorov-01 is a case of it. Both arguments end in the same way: the event is independent of each event that depends on finitely many variables, so, by approximation or by @thm:indep-pi-system, it is independent of itself, and $\mathbb{P}(A) = \mathbb{P}(A)^2$.

The event that $\sum_n X_n$ converges does not change when a finite number of terms change, so it lies in $\sigma(X_{m+1}, X_{m+2}, \ldots)$ for each $m$. It is a tail event, and its probability is $0$ or $1$.
:::

::: solution exr:indep-hewitt-savage-1955
The proof of @thm:indep-hewitt-savage approximates the event by an event of finitely many places and exchanges two blocks. This short proof is the one of the later textbooks, for example [@durrett2019, Section 4.1]. Hewitt and Savage argue in another way, through convex sets of measures. The symmetric laws on the product space form a convex set, and its extreme points are exactly the product laws $\nu^{\mathbb{N}}$. Let $A$ be a symmetric set with $0 < \nu^{\mathbb{N}}(A) < 1$. Then the laws of $X$ given $A$ and given $A^c$ are symmetric, and $\nu^{\mathbb{N}}$ is a mixture of them with the weights $\nu^{\mathbb{N}}(A)$ and $\nu^{\mathbb{N}}(A^c)$. These two laws are different, so $\nu^{\mathbb{N}}$ is not extreme, which is false. So the 0-1 law comes out of the structure theorem, while the approximation proof uses only independence and one law for all terms.

For bits, the theorem of de Finetti, which Hewitt and Savage extend, reads as follows. If $X_1, X_2, \ldots$ is an exchangeable sequence of bits, then there is a law $\mu$ on $[0, 1]$ with
$$ \mathbb{P}(X_1 = x_1, \ldots, X_n = x_n) = \int_0^1 \theta^{s} (1 - \theta)^{n - s} \, \mu(d\theta), \quad s = x_1 + \cdots + x_n , $$
for each $n$ and each $x \in \{0, 1\}^n$. So the sequence is i.i.d. given a random parameter $\Theta$ with the law $\mu$.

For $X_n = B$, with one fair bit $B$, the sequence is exchangeable, and $\mu$ puts $\frac12$ at $0$ and $\frac12$ at $1$. The set $\{x : x_n = 1 \text{ for all } n\}$ is symmetric, and its event $\{B = 1\}$ has the probability $\frac12$. For the urn of Pólya, which starts with one red and one black ball and adds a ball of the drawn colour, $\mu$ is the uniform law. The event that the limit of the fraction of red draws is at most $\frac12$ is exchangeable, and its probability is $\frac12$. So an exchangeable sequence that is not i.i.d. can have exchangeable events with a probability strictly between $0$ and $1$.
:::

::: solution exr:indep-longest-run-compute
The test `TestLongestRunCompute` gives, for the seeds $2, \ldots, 11$, these values of $L_n - \log_2 n$.

| $n$ | smallest | largest |
|---|---|---|
| $10^3$ | $-1.97$ | $1.03$ |
| $10^4$ | $-3.29$ | $3.71$ |
| $10^5$ | $-2.61$ | $3.39$ |
| $10^6$ | $-2.93$ | $5.07$ |
| $10^7$ | $-3.25$ | $8.75$ |

The largest value at $10^7$ is the run of $32$ of seed $2$ from @ex:indep-longest-run-numbers. Without it the largest value is $1.75$. The exact means are $\mathbb{E}[L_{1000}] = 9.3001$, $\mathbb{E}[L_{10^4}] = 12.6206$ and $\mathbb{E}[L_{10^5}] = 15.9424$, within $0.001$ of $\log_2 n - \frac23$.

The spread does not grow with $n$: the law of $L_n - \log_2 n$ stays of the same width, a few units, apart from rare long runs. So $L_n / \log_2 n - 1$ is of the order $1 / \log_2 n$, and the convergence is slow. At $n = 10^7$ a difference of $2$ is still $0.09$ in the ratio.
:::

::: solution exr:indep-lean
```lean
open MeasureTheory ProbabilityTheory Filter

example {Ω : Type*} {m0 : MeasurableSpace Ω} (μ : Measure Ω) [IsProbabilityMeasure μ]
    {m : ℕ → MeasurableSpace Ω} (h_le : ∀ n, m n ≤ m0) (h_indep : iIndep m μ)
    {t : Set Ω} (ht : MeasurableSet[limsup m atTop] t) :
    μ t = 0 ∨ μ t = 1 :=
  measure_eq_zero_or_one_of_indepSet_self
    ((indep_limsup_atTop_self h_le h_indep).indepSet_of_measurableSet ht ht)

example {Ω : Type*} {m0 : MeasurableSpace Ω} (μ : Measure Ω) [IsProbabilityMeasure μ]
    {s : ℕ → Set Ω} (hs : ∀ n, MeasurableSet (s n)) (h : iIndepSet s μ) :
    μ (limsup s atTop) = 0 ∨ μ (limsup s atTop) = 1 := by
  by_cases hsum : ∑' n, μ (s n) = ⊤
  · exact Or.inr (measure_limsup_eq_one hs h hsum)
  · exact Or.inl (measure_limsup_atTop_eq_zero hsum)
```

The first proof is the proof of @thm:indep-kolmogorov-01: `indep_limsup_atTop_self` says that the tail σ-algebra is independent of itself, and `measure_eq_zero_or_one_of_indepSet_self` turns $\mathbb{P}(A) = \mathbb{P}(A)^2$ into the two values. Mathlib has the whole statement as `measure_zero_or_one_of_measurableSet_limsup_atTop`. The second proof uses the two lemmas of Borel and Cantelli, `measure_limsup_atTop_eq_zero` and `measure_limsup_eq_one`, and splits on the sum of the probabilities. A proof through the first example needs the fact that $\limsup_n A_n$ is measurable for the tail σ-algebra of the events, as in @chk:indep-tail.
:::
