---
title: Solutions
---

## Check yourself

::: answer chk:kext-opening
1. $\operatorname{Cov}(S_i, S_j) = \min(i, j)$, so the matrix has the rows $(1, 1, 1)$, $(1, 2, 2)$ and $(1, 2, 3)$. The difference $S_3 - S_1 = Z_2 + Z_3$ has the law $\mathcal{N}(0, 2)$.
2. Let $A$ have the rows $(1, 0, 0)$ and $(0, 0, 1)$. Then $(S_1, S_3) = A (S_1, S_2, S_3)$ has the law $\mathcal{N}(0, A K A^{\top})$, and $A K A^{\top}$ has the rows $(1, 1)$ and $(1, 3)$.
3. The single laws say nothing about the joint behaviour. The walk $S_n$ and the sequence $\sqrt{n} \, Z_1$ both have $S_n \sim \mathcal{N}(0, n)$ for each $n$. In the second sequence $S_2 - S_1$ is a multiple of $S_1$, so the two laws on $\mathbb{R}^{\mathbb{N}}$ differ.
:::

::: answer chk:kext-processes
1. $J = \{1, 2\}$ and the base is $(0, \infty)^2$: the event is $\pi_{\{1, 2\}}^{-1}((0, \infty)^2)$ for the walk seen as a random element of $\mathbb{R}^{\mathbb{N}}$.
2. For $J = T$ the map $\pi_T$ is the identity of $E^T$. So each $B \in \mathcal{E}^{\otimes T}$ is the cylinder $\pi_T^{-1}(B)$.
3. No. Suppose the set $\{\omega : \omega(n) > 0 \text{ for all } n\}$ is $\pi_J^{-1}(B)$ with a finite $J$. Let $N = \max J$. The path with $\omega(n) = 1$ for all $n$ is in it, and the path that is $1$ for $n \le N$ and $-1$ after $N$ agrees with it on $J$. So the second path is in $\pi_J^{-1}(B)$ but not in the set.
:::

::: answer chk:kext-projective
1. $\sum_{s, t} a_s a_t s t = (\sum_t a_t t)^2 \ge 0$. The process $X_t = t Z$ with a standard normal $Z$ has $\operatorname{Cov}(X_s, X_t) = st$.
2. $\nu_{t_1 t_2}(x_1, x_2) = p^{x_1 + x_2} (1 - p)^{2 - x_1 - x_2}$. The sum over $x_2 \in \{0, 1\}$ is $p^{x_1} (1 - p)^{1 - x_1} \, (p + 1 - p) = \nu_{t_1}(x_1)$.
3. The masses with $X_2 = 0$ are $0.81$ at $(0, 0)$, $0.02$ at $(1, 0)$ and $0$ at $(2, 0)$, with the sum $0.83$. Also $(\mu P^2)(0) = P^2(0, 0) = 0.9 \cdot 0.9 + 0.1 \cdot 0.2 = 0.83$.
:::

::: answer chk:kext-extension
1. All of them, since $S^J$ is finite. Ulam's lemma holds with $K = B$.
2. $\mu_0(A_n) = 2^{-n}$, and $\bigcap_n A_n$ is the set of paths with all coordinates positive, which is nonempty. Step 2 says that a decreasing sequence with $\mu_0(A_n) \ge \varepsilon > 0$ has a nonempty intersection. It says nothing when $\mu_0(A_n) \to 0$.
3. In Step 1: from $\pi_L^{-1}(B') = \pi_L^{-1}(C')$ it follows that $B' = C'$ only because $\pi_L$ is onto. It is onto when $S$ is nonempty: extend a point of $S^L$ by a fixed $s_0 \in S$ outside $L$. If $S$ is empty and $T$ is nonempty, there are no laws on $S^J$, so the theorem says nothing.
:::

::: answer chk:kext-canonical
1. $\{X_1 = X_2\} = \{\omega : \omega(1) = \omega(2)\} = \pi_{\{1, 2\}}^{-1}(\{(0, 0), (1, 1)\})$, with the probability $\frac14 + \frac14 = \frac12$.
2. $\Phi = g \circ \pi_{\{1, 2, 3\}}$ with $g(x) = \max(x_1, x_2, x_3)$. By @thm:pexp-change-variables, $\mathbb{E}\, \Phi(Y) = \int g \, d\mu_{\{1, 2, 3\}}$.
3. The canonical process lives on $(S^T, \mathcal{B}(S)^{\otimes T}, \mu)$, and $\mu$ comes from @thm:kext-extension, which needs a projective family. Its finite-dimensional distributions are then the $\mu_J$, and they are projective by @eq:kext-proj-compose.
:::

::: answer chk:kext-countable
1. The set is $\bigcap_q \{\omega(q) > 0\}$ over the rationals $q \in [0, 1]$, a countable intersection of cylinders. $T_0 = \mathbb{Q} \cap [0, 1]$ works.
2. $B'_t - B_t = \mathbf{1}_{\{t = U\}}$, whose supremum over $t$ is $1$ for each $\omega$. So the probability is $1$, although $\mathbb{P}(B'_t - B_t = 1) = 0$ for each fixed $t$.
3. Let $T_0$ be countable and $s \in [0, 1] \setminus T_0$. The path $\mathbf{1}_{\{s\}}$ agrees with $0$ on $T_0$ but is not in $\{0\}$. This contradicts @thm:kext-countable-coordinates.
:::

::: answer chk:kext-ionescu
1. $\mathbb{P}(X_0 \in B_0, X_1 \in B_1) = \int_{B_0} \varphi(x_0) \int_{B_1} \varphi(x_1 - x_0) \, dx_1 \, dx_0$ with the standard normal density $\varphi$. So $X_1 = X_0 + Z$ with $Z \sim \mathcal{N}(0, 1)$ independent of $X_0$. The pair is Gaussian with mean $0$, $\operatorname{Var} X_0 = 1$, $\operatorname{Cov}(X_0, X_1) = 1$ and $\operatorname{Var} X_1 = 2$.
2. $\frac12 \cdot \frac23 \cdot \frac34 \cdot \frac45 = \frac15$.
3. Only in Step 2, through @thm:kext-extension and so through Ulam's lemma. Steps 1, 3 and 4 hold for each measurable space $E$.
:::

::: answer chk:kext-uses
1. By exchangeability any two draws have the law of the first two. $\mathbb{P}(\text{red}, \text{red}) = \frac12 \cdot \frac23 = \frac13$, while each draw is red with the probability $\frac12$, and $\frac13 \ne \frac14$.
2. $(X_1, \ldots, X_n)$ has the law $\frac12 \lambda_1^{\otimes n} + \frac12 \lambda_2^{\otimes n}$. Both product laws do not change when we permute the coordinates, so neither does the mixture.
3. Take a Borel $B$ with $\lambda_1(B) \ne \lambda_2(B)$, and the event that $\frac1n \sum_{k \le n} \mathbf{1}_B(X_k) \to \lambda_1(B)$. A finite permutation does not change the limit, so the event is in $\mathcal{E}_X$. By the strong law it has the probability $1$ given the choice $\lambda_1$, and $0$ given $\lambda_2$.
:::

::: solution exr:kext-coin-cylinders
1. The complement of $\{(\omega(1), \ldots, \omega(n)) \in B\}$ is the cylinder with the base $\{0, 1\}^n \setminus B$. A cylinder over $n$ coordinates is also one over $m \ge n$ coordinates, with the base $B \times \{0, 1\}^{m - n}$. So two cylinders are cylinders over the same $m$, and their union is the cylinder with the union of the bases.
2. The set is $\bigcup_k \{\omega(k) = 1\}$. Suppose it is a cylinder over $\{1, \ldots, n\}$. The path $0$ is not in it, and the path $\mathbf{1}_{\{n + 1\}}$ is in it. They agree on $\{1, \ldots, n\}$, which is a contradiction.
:::

::: solution exr:kext-coins-consistent
Permuting the list permutes the factors of the product, so @eq:kext-permute holds. For @eq:kext-remove, sum over $x_k \in \{0, 1\}$. The factor of $t_k$ gives $p_{t_k} + (1 - p_{t_k}) = 1$, and the other factors give $\nu_{t_1 \ldots t_{k-1}}$.
:::

::: solution exr:kext-walk-positive
$S_1 = Z_1$ and $S_2 = Z_1 + Z_2$. In the plane of $(Z_1, Z_2)$, $\{Z_1 > 0\}$ is the sector of the angles in $(-\frac{\pi}{2}, \frac{\pi}{2})$, and $\{Z_1 + Z_2 > 0\}$ is the sector of the angles in $(-\frac{\pi}{4}, \frac{3\pi}{4})$. Their intersection is the sector $(-\frac{\pi}{4}, \frac{\pi}{2})$ of the angle $\frac{3\pi}{4}$. The law of $(Z_1, Z_2)$ does not change under rotations, so the probability is $\frac{3\pi/4}{2\pi} = \frac38$. The Go test `TestWalkCylinder` checks $0.375$.
:::

::: solution exr:kext-sup-not-measurable
Suppose the set $A$ is in the σ-algebra, with the countable $T_0$ of @thm:kext-countable-coordinates. Choose $s \in [0, 1] \setminus T_0$. The path $0$ is in $A$, and $2 \cdot \mathbf{1}_{\{s\}}$ agrees with it on $T_0$. So $2 \cdot \mathbf{1}_{\{s\}} \in A$, but its supremum is $2$.
:::

::: solution exr:kext-cylinder-product
1. $E^T = \pi_J^{-1}(E^J)$ and $E^T \setminus \pi_J^{-1}(B) = \pi_J^{-1}(E^J \setminus B)$. Let $\pi_J^{-1}(B)$ and $\pi_K^{-1}(C)$ be cylinders, and $L = J \cup K$. By @eq:kext-proj-compose, $\pi_J^{-1}(B) = \pi_L^{-1}(\pi_{LJ}^{-1}(B))$, and $\pi_{LJ}^{-1}(B) \in \mathcal{E}^{\otimes L}$ since $\pi_{LJ}$ is measurable. The same holds for $C$. So the union is $\pi_L^{-1}(\pi_{LJ}^{-1}(B) \cup \pi_{LK}^{-1}(C))$, a cylinder.
2. Let $T = \{1, 2\}$ and $A \in \mathcal{E}$ with $A \ne \varnothing, E$. Choose $a \in A$ and $b \notin A$. The set $U = (A \times E) \cup (E \times A)$ is a union of two one-point cylinders. It contains $(b, a)$ but not $(b, b)$, so it is not of the form $B \times E$. By symmetry it is not of the form $E \times B$ either. The boxes $\pi_{t_1}^{-1}(B_1) \cap \cdots \cap \pi_{t_n}^{-1}(B_n)$ form a π-system, and they generate $\mathcal{E}^{\otimes T}$ since the one-point cylinders do (@def:fub-product-sigma).
:::

::: solution exr:kext-gaussian-consistent
1. For finite $J$ and real $a_t$, $\sum_{s, t \in J} a_s a_t K(s, t) = \operatorname{Var}(\sum_{t \in J} a_t X_t) \ge 0$. A Gaussian vector has the law $\mathcal{N}(m, C)$ with its mean $m$ and its covariance $C$ (@def:lind-gaussian-vector), so $(X_t)_{t \in J}$ has the law $\mathcal{N}(m_J, K_J)$.
2. $\operatorname{Cov}(X_s, X_t) = \cos s \cos t + \sin s \sin t = \cos(s - t)$. Each vector $(X_t)_{t \in J}$ is a linear image of $(Z_1, Z_2)$, so it is Gaussian (@prop:lind-gaussian-linear). By part 1 the function $\cos(s - t)$ is positive semidefinite.
:::

::: solution exr:kext-markov-chain
1. The laws @eq:kext-markov-fdd form a projective family by @ex:kext-markov-family. @thm:kext-extension gives a probability on $\mathbb{N}^{\mathbb{N}}$ with these images, and the canonical process has the laws @eq:kext-markov-fdd.
2. Let $A = \{X_0 = x_0, \ldots, X_n = x_n\}$. By @eq:kext-markov-fdd, $\mathbb{P}(A \cap \{X_{n+1} = y\}) = \mathbb{P}(A) P(x_n, y) = \mathbb{E}[\mathbf{1}_A P(X_n, y)]$. Each set of $\mathcal{F}_n = \sigma(X_0, \ldots, X_n)$ is a countable disjoint union of such sets $A$, so the identity holds for each $A \in \mathcal{F}_n$.
3. $X_1 = 1$, so $\mathbb{P}(X_2 = 0) = 1 - p$. The paths to $0$ at the time $4$ are $0, 1, 0, 1, 0$ and $0, 1, 2, 1, 0$, so $\mathbb{P}(X_4 = 0) = (1 - p)^2 + p (1 - p)^2 = (1 - p)^2 (1 + p)$.
:::

::: solution exr:kext-polya
1. For $n = 0$ the value is $1$. After $n$ draws with $k$ red the urn holds $n + 2$ balls, $k + 1$ of them red. A red draw multiplies the probability by $\frac{k + 1}{n + 2}$ and gives $\frac{(k + 1)! \, (n - k)!}{(n + 2)!}$. A black draw multiplies it by $\frac{n - k + 1}{n + 2}$ and gives $\frac{k! \, (n + 1 - k)!}{(n + 2)!}$. The value depends on the order only through $k$, so the draws are exchangeable.
2. There are $\binom{n}{k}$ orders, and $\binom{n}{k} \frac{k! \, (n - k)!}{(n + 1)!} = \frac{1}{n + 1}$.
3. After $n$ draws the fraction is $R_n = \frac{1 + K_n}{n + 2}$ with $K_n$ uniform on $\{0, \ldots, n\}$. So $\mathbb{P}(R_n \le x) \to x$ for $x \in [0, 1]$. Almost sure convergence gives convergence in law, so the limit is uniform.
4. The Go test `TestPolya` with seed $1$ gives the distance $0.0353$ for $10^3$ runs of $10^3$ draws, and $0.0057$ for $10^4$ runs of $10^5$ draws. For $N$ independent uniform points the mean distance is close to $\sqrt{\pi / 2} \, \ln 2 / \sqrt{N}$, so both values have the typical size. The bias from stopping at $10^3$ draws is of the order $10^{-3}$, and it does not show.
:::

::: solution exr:kext-not-measurable-sets
In each part, suppose the set $A$ is measurable, and take the countable $T_0$ of @thm:kext-countable-coordinates. The set $[0, 1] \setminus T_0$ is uncountable. We give $\omega$ and $\omega'$ that agree on $T_0$, with one in $A$ and one not.

1. $\omega = 1$ is not in $A$. $\omega' = 1 - \mathbf{1}_{\{s\}}$ with $s \notin T_0$ is in $A$.
2. $\omega = 0$ is increasing. $\omega' = \mathbf{1}_{\{s\}}$ with $s \in [0, 1) \setminus T_0$ is not.
3. $\omega = 0$ is bounded. Choose distinct $s_1, s_2, \ldots \notin T_0$, and let $\omega'(s_k) = k$ and $\omega' = 0$ elsewhere. It is not bounded.
4. $\omega = 0$ is Borel. $V \setminus T_0$ is not Borel, since $T_0$ is countable, so $\omega' = \mathbf{1}_{V \setminus T_0}$ is not a Borel function.
:::

::: solution exr:kext-bridge
1. $\operatorname{Cov}(B_s - s B_1, B_t - t B_1) = \min(s, t) - t s - s t + s t = \min(s, t) - st$. A covariance is positive semidefinite, as in @exr:kext-gaussian-consistent.
2. Part 2 of @cor:kext-existence with $m = 0$ gives the process. Its variance at the time $t$ is $t - t^2 = t (1 - t)$, which is largest at $t = \frac12$, with the value $\frac14$.
:::

::: solution exr:kext-ulam
1. If $B \cap V = B' \cap V$, then the Borel set $D = B \triangle B'$ misses $V$. So $V \subseteq [0, 1] \setminus D$ and $\lambda([0, 1] \setminus D) \ge \lambda^*(V) = 1$. So $\lambda(D) = 0$ and $\lambda(B) = \lambda(B')$. If the sets $B_k \cap V$ are disjoint, the same argument gives $\lambda(B_j \cap B_k) = 0$ for $j \ne k$. So $\lambda(\bigcup_k B_k) = \sum_k \lambda(B_k)$, and $\mu(V) = \lambda([0, 1]) = 1$.
2. A compact $K \subseteq V$ is compact in $[0, 1]$, so it is Borel. The Borel set $[0, 1] \setminus K$ contains $[0, 1] \setminus V$, so $\lambda([0, 1] \setminus K) \ge 1$. So $\mu(K) = \lambda(K) = 0$, and no compact $K \subseteq V$ has $\mu(V \setminus K) < 1$.
3. The first step gives a set $K_0$ that is closed in $V$ and totally bounded, with $\mu(V \setminus K_0) \le \varepsilon$. Since $V$ is not complete, @cor:cpt-closed-totally-bounded does not apply, and by part 2 such a $K_0$ is never compact. The second step, with the closed and the open sets, works in each metric space.
:::

::: solution exr:kext-extension-from-it
1. Let $Y = (Y_0, \ldots, Y_n)$, which has the law $\lambda_n$. By @thm:cexp-regular-exists, $Y_{n+1}$ has a regular conditional law $P_n$ given $Y$ (@def:cexp-regular), a kernel from $\mathbb{R}^{n+1}$ to $\mathbb{R}$. For Borel $A \subseteq \mathbb{R}^{n+1}$ and $B \subseteq \mathbb{R}$,
$$ \lambda_{n+1}(A \times B) = \mathbb{E}[\mathbf{1}_A(Y) \, P_n(Y, B)] = \int_A P_n(x, B) \, \lambda_n(dx) . $$
So $\lambda_{n+1}$ and the right side of @eq:kext-it-step agree on boxes. Both are probabilities, so they agree on $\mathcal{B}(\mathbb{R}^{n+2})$ by @thm:pspace-law-unique.
2. Let $(\mu_J)$ be a projective family on the spaces $\mathbb{R}^J$, $J \subseteq \mathbb{N}$ finite, and $\lambda_n = \mu_{\{0, \ldots, n\}}$. By @eq:kext-remove, $\lambda_{n+1}(C \times \mathbb{R}) = \lambda_n(C)$. With $\mu = \lambda_0$ and the kernels of part 1, @thm:mkv-ionescu-tulcea gives a probability $\mathbb{P}$ on $\mathbb{R}^{\mathbb{N}}$. By @eq:kext-it-fdd and part 1, by induction, the law of $(X_0, \ldots, X_n)$ under $\mathbb{P}$ is $\lambda_n$. For a finite $J$ and $n \ge \max J$, $\mu_J$ is the image of $\lambda_n$ by @eq:kext-projective. So $\mathbb{P}$ has the images $\mu_J$, and it is unique by @prop:kext-fdd-determine.
:::

::: solution exr:kext-countable-functions
1. For each rational $q$, $\{f < q\} \in \mathcal{E}^{\otimes T}$, so by @thm:kext-countable-coordinates it depends only on a countable $T_q$. Let $T_0 = \bigcup_q T_q$, which is countable. If $\omega$ and $\omega'$ agree on $T_0$, then $f(\omega) < q$ exactly when $f(\omega') < q$, for each rational $q$. So $f(\omega) = f(\omega')$.
2. A continuous path on $[0, 1]$ has the same supremum over the rationals of $[0, 1]$, so $\sup_t X_t = \sup_q X_q$, a countable supremum of random variables. The map $\omega \mapsto \sup_q \omega(q)$ is measurable on $\mathbb{R}^{[0, 1]}$, and it can differ from $\omega \mapsto \sup_t \omega(t)$ off the continuous paths. Here $X$ takes values only in continuous paths, where the two maps agree.
:::

::: solution exr:kext-uncountable-coins
1. Part 1 of @cor:kext-existence with $S = \{0, 1\}$ and $T = [0, 1]$.
2. For each countable $T_0$ choose $s \notin T_0$. The paths $0$ and $\mathbf{1}_{\{s\}}$ agree on $T_0$, and only the second is in the set. So the set is not measurable, by @thm:kext-countable-coordinates. It contains $\bigcup_q \{\omega(q) = 1\}$ over the rationals $q$, which has the probability $1 - \lim_n 2^{-n} = 1$.
3. The map $(t, \omega) \mapsto (X_t(\omega) - \frac12)(X_s(\omega) - \frac12)$ is bounded and measurable on $A \times A \times \Omega$, so by Fubini's theorem
$$ \mathbb{E}\Big[\Big(\int_A (X_t - \tfrac12) \, dt\Big)^2\Big] = \int_A \int_A \mathbb{E}\big[(X_s - \tfrac12)(X_t - \tfrac12)\big] \, ds \, dt . $$
The integrand is $\frac14$ for $s = t$ and $0$ for $s \ne t$, by independence. The diagonal has the area $0$, so the value is $0$. So, almost surely, $\int_A (X_t - \frac12) \, dt = 0$ for all intervals $A$ with rational ends. The finite signed measure $(X_t(\omega) - \frac12) \, dt$ is then $0$ on a π-system that generates $\mathcal{B}[0, 1]$, so it is $0$, and $X_t(\omega) = \frac12$ for almost every $t$. But $X_t \in \{0, 1\}$.
:::

::: solution exr:kext-doob1953
Doob treats the Daniell-Kolmogorov theorem in Chapter I, and Section 1 of Chapter II builds a process from a consistent family of finite-dimensional laws. Section 2 of Chapter II meets the problem of @sec:kext-countable. Check there which state spaces he allows, and which condition plays the part of the compact sets of @lem:kext-ulam.

1. If $B \cap A_n = B' \cap A_n$, then the Borel set $D = B \triangle B'$ misses $A_n$. So $A_n \subseteq D^c$ and $\lambda(D^c) \ge \lambda^*(A_n) = 1$, since $A_n \supseteq V_n$. So $\lambda(D) = 0$ and $\lambda(B) = \lambda(B')$. If the sets $B_k \cap A_n$ are disjoint, the same argument gives $\lambda(B_j \cap B_k) = 0$ for $j \ne k$. So $\lambda(\bigcup_k B_k) = \sum_k \lambda(B_k)$, and $P_n$ is countably additive.
2. Since $A_n \subseteq A_k$ for $k \le n$, the diagonal map sends $A_n$ into $A_1 \times \cdots \times A_n$. Let $C = D \cap (A_1 \times \cdots \times A_n)$ with a Borel $D \subseteq [0, 1]^n$, and $D' = \{x : (x, \ldots, x) \in D\}$, a Borel set. Then $\mu_n(C) = P_n(D' \cap A_n) = \lambda(D')$, and $\mu_{n+1}(C \times A_{n+1}) = P_{n+1}(D' \cap A_{n+1}) = \lambda(D')$. So the $\mu_n$ are consistent.
3. The set $C_n = \{\omega_1 = \cdots = \omega_n\}$ is in the product σ-algebra: its complement is the union over $k < n$ and rational $q$ of the sets $\{\omega_k < q < \omega_{k+1}\}$ and $\{\omega_{k+1} < q < \omega_k\}$. A probability $\mu$ with the images $\mu_n$ has $\mu(C_n) = \mu_n(\text{diagonal}) = 1$ for each $n$, so $\mu(\bigcap_n C_n) = 1$. A path in $\bigcap_n C_n$ is constant, with a value $x \in A_n$ for each $n$. But $\bigcap_n A_n = \varnothing$, since the $V_k$ are disjoint. So $\bigcap_n C_n = \varnothing$, which is a contradiction.
:::

::: solution exr:kext-daniell1919
The reading part is for the reader. Daniell works with integrals of functions in place of measures of sets, as parts 2 and 3 do.

1. With $\rho(\omega, \omega') = \sum_k 2^{-k} \min(d(\omega(k), \omega'(k)), 1)$, the space $S^{\mathbb{N}}$ is a metric space with the product topology. It is compact by @thm:tych-tychonoff.
2. $g \circ \pi_J + h \circ \pi_K = (g \circ \pi_{LJ} + h \circ \pi_{LK}) \circ \pi_L$ with $L = J \cup K$, and the same holds for products. So $\mathcal{C}$ is an algebra, and it contains the constants. If $\omega(k) \ne \omega'(k)$, the function $x \mapsto d(x, \omega(k))$ on $S^{\{k\}}$ separates $\omega$ and $\omega'$. So $\mathcal{C}$ is dense, by @thm:sw-stone-weierstrass.
3. If $g \circ \pi_J = h \circ \pi_K$, then $g \circ \pi_{LJ} = h \circ \pi_{LK}$ since $\pi_L$ is onto, and @eq:kext-projective gives $\int g \, d\mu_J = \int g \circ \pi_{LJ} \, d\mu_L = \int h \, d\mu_K$. So $\Lambda$ is well defined, and it is positive and linear, with $\lvert \Lambda f \rvert \le \lVert f \rVert_\infty$. It extends by uniform continuity to a positive linear functional on $C(S^{\mathbb{N}})$ with $\Lambda 1 = 1$. By @thm:rmk-riesz there is a probability $\mu$ with $\Lambda f = \int f \, d\mu$. So $\int g \, d(\mu \circ \pi_J^{-1}) = \int g \, d\mu_J$ for each continuous $g$, and the image of $\mu$ under $\pi_J$ is $\mu_J$. Since $S$ is separable, the Borel sets of $S^{\mathbb{N}}$ are the sets of $\mathcal{B}(S)^{\otimes \mathbb{N}}$.
:::

::: solution exr:kext-brownian-grid
1. Let $L_{ij} = \sqrt{1/1000}$ for $j \le i$ and $0$ otherwise. Then $(L L^{\top})_{ij} = \min(i, j) / 1000 = \min(t_i, t_j)$. The Cholesky factor with a positive diagonal is unique, so this is the factor that `Cholesky` returns. The Go test `TestCholeskyMin` checks it.
2. The Go test `TestIncrementVariances` gives the mean $0.9998 \cdot 10^{-3}$, the smallest value $0.9137 \cdot 10^{-3}$ and the largest $1.0951 \cdot 10^{-3}$. These are simulated values from seed $1$.
3. For $2000$ normal values with the variance $\sigma^2$, the sample variance $s^2$ has $1999 \, s^2 / \sigma^2$ with the chi-squared law of $1999$ degrees of freedom. So $s^2 / \sigma^2$ has the standard deviation $\sqrt{2 / 1999} \approx 0.0316$. Among $1000$ values, the extremes lie about three standard deviations from $1$, as the values of part 2 do.
:::

::: solution exr:kext-lean-unique
Both measures are projective limits of the family of images of $\mu$. The images of a probability are finite measures, and `IsProjectiveLimit.unique` gives $\mu = \nu$.

```lean
open MeasureTheory

example {ι : Type*} {α : ι → Type*} [∀ i, MeasurableSpace (α i)]
    (μ ν : Measure (∀ i, α i)) [IsProbabilityMeasure μ]
    (h : ∀ I : Finset ι, μ.map I.restrict = ν.map I.restrict) : μ = ν := by
  have hμ : IsProjectiveLimit μ (fun I => μ.map I.restrict) := fun I => rfl
  have hν : IsProjectiveLimit ν (fun I => μ.map I.restrict) := fun I => (h I).symm
  exact hμ.unique hν
```

The instance that each image is finite comes from `IsProbabilityMeasure μ`, since `Measure.map` keeps finite measures.
:::
