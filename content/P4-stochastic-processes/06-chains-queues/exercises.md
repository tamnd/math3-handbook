---
title: Exercises
---

::: exercise exr:ctq-mm2-matrix {level=1}
Two servers with the rate $\mu$ each serve customers who arrive at the rate $\lambda$.

1. Write the first four rows of the Q-matrix of the M/M/2 queue, and the first four rows of its jump matrix.
2. Find the stationary law for $\rho = \lambda/(2\mu) < 1$ in terms of $\rho$ only.
:::

::: exercise exr:ctq-mean-holding {level=1}
For the help desk of Section 6.1, count the time in minutes.

1. Find the mean holding time in each state $k$.
2. The number of callers has been $2$ for the last four minutes. What is the mean time until it changes, and with which probability does it go up?
3. In the long run, how many jumps does the chain make per hour? Use $\pi(0) = \frac19$ and $\pi(1) = \pi(2) = \frac29$.
:::

::: exercise exr:ctq-yule-geometric {level=1}
Let $N$ be the Yule process of rate $1$ from $1$. Show with the forward equation that $\mathbb{P}(N_t = n) = e^{-t} (1 - e^{-t})^{n-1}$ for $n \ge 1$. Say why a check of the equation is a proof. Find $\mathbb{E}[N_t]$.
:::

::: exercise exr:ctq-nonexplosion {level=2}
@prop:ctq-nonexplosion follows from @thm:ctq-explosion. This exercise gives a direct proof and some limits of the conditions.

1. Let $q(y) \le M$ for all $y$. Show $\zeta = \infty$ almost surely with the strong law for the clocks $E_n = q(Y_{n-1}) S_n$ only.
2. Let $x$ be recurrent for the jump chain. Show $\zeta = \infty$ in the same way.
3. For which $\beta \ge 0$ does the pure birth chain with the rates $b_n = n (\ln (n + 1))^\beta$ explode?
:::

::: exercise exr:ctq-uniformization {level=2}
Let $S = \{1, 2\}$ with $q(1, 2) = 2$ and $q(2, 1) = 1$.

1. Compute $K = I + Q/3$ and its powers, and find $P_t$ from @eq:ctq-uniformization.
2. Find $P_t$ from the backward equation, and compare.
3. For a general $Q$ with rates at most $\theta$, show that the matrix with the first $n$ terms of @eq:ctq-uniformization is entrywise a lower bound of $P_t$, and that the row sums of the error are $\mathbb{P}(\operatorname{Poisson}(\theta t) \ge n)$.
:::

::: exercise exr:ctq-mmc-loss {level=2}
A desk with $c$ agents has no line: a caller who finds all agents busy goes away. Calls arrive at the rate $\lambda$, and each service has the rate $\mu$. Let $a = \lambda/\mu$.

1. Find the stationary law of the number of busy agents, for each $a > 0$.
2. Show that the fraction of callers who are lost tends to the number $B_c$ of @prop:ctq-erlang-c.
3. Compute this fraction for $c = 3$ and $a = 2$. Explain why it is smaller than $C(3, 2)$.
:::

::: exercise exr:ctq-erlang-c {level=2}
Two agents each get their own calls at the rate $\lambda$ and serve at the rate $\mu$, with $\rho = \lambda/\mu < 1$. They think about a common line.

1. Check that $C(1, \rho) = \rho$, and find $C(2, 2\rho)$.
2. Show that with a common line a caller waits with a smaller probability, and that the mean wait is less than half of the mean wait with separate lines.
:::

::: exercise exr:ctq-series {level=2}
Customers arrive at the rate $\lambda$ at a station with $c_1$ servers of the rate $\mu_1$. After the service they go to a second station with $c_2$ servers of the rate $\mu_2$, and then they leave. Let $\lambda < c_i \mu_i$ for $i = 1, 2$. Let the first queue be stationary, and let the second start with its stationary law, independently of the first. Show with Burke's theorem, and without @prop:ctq-jackson, that the two numbers of customers at a fixed time $t$ are independent. Are the two processes independent?
:::

::: exercise exr:ctq-explosion-drift {level=3}
Let $V \ge 0$ satisfy @eq:ctq-drift-condition with $c > 0$, and let $\{V \le M\}$ be finite for each $M$. We complete the proof of non-explosion.

1. Show that $M_n = V(Y_n) \prod_{k=0}^{n-1} \frac{q(Y_k)}{q(Y_k) + c}$ is a nonnegative supermartingale for the jump chain from $x$.
2. Let $R = \sum_k 1/q(Y_k) < \infty$. Show that the products in $M_n$ stay above a positive number, and that $V(Y_n)$ is bounded along almost every such path.
3. Conclude with @thm:ctq-explosion.
4. Show that a birth and death chain with birth rates $\lambda_k \le c (k + 1)$ does not explode, whatever the death rates are.
:::

::: exercise exr:ctq-explosion-law {level=3}
Let $\zeta = \sum_{n \ge 1} S_n$ with independent $S_n \sim \operatorname{Exp}(n^2)$. This is the explosion time of the pure birth chain with the rates $n^2$ from $1$.

1. For distinct rates $q_1, \ldots, q_m$ show that $\mathbb{P}(S_1 + \cdots + S_m > t) = \sum_{k=1}^{m} e^{-q_k t} \prod_{j \ne k} \frac{q_j}{q_j - q_k}$.
2. Show that for $q_k = k^2$ the product is $2 (-1)^{k-1} \frac{(m!)^2}{(m - k)! \, (m + k)!}$.
3. Conclude that $\mathbb{P}(\zeta > t) = 2 \sum_{k=1}^{\infty} (-1)^{k-1} e^{-k^2 t}$ for $t > 0$, and compute $\mathbb{P}(\zeta \le 2)$.
:::

::: exercise exr:ctq-yule-limit {level=3}
Prove @prop:ctq-yule.

1. Show that the chain from $n$ has the law of the sum of $n$ independent Yule processes from $1$. Conclude that for each $h > 0$ the variables $M_k = e^{-kh} N_{kh}$ form a martingale.
2. Show that $M_k$ converges almost surely, that the limit does not depend on $h$ for $h = 1/m$, and that $e^{-t} N_t$ converges along all real $t$.
3. Find the law of the limit from @exr:ctq-yule-geometric.
:::

::: exercise exr:ctq-backward-many {level=3}
Let $Q$ be explosive, and let $g_t(x) = \mathbb{P}_x(\zeta \le t)$.

1. Show that $g_0 = 0$ and $\frac{d}{dt} g_t(x) = \sum_y q(x, y) g_t(y)$.
2. Let $\nu$ be any law on $S$. Show that $u_t(x, y) = P_t(x, y) + g_t(x) \nu(y)$ solves the backward equation, with all row sums equal to $1$.
3. Conclude that the backward equation has exactly one solution among the nonnegative matrices with row sums at most $1$ if and only if $Q$ is non-explosive.
:::

::: exercise exr:ctq-invariant {level=3}
The clocks can change the type of recurrence. Use birth and death chains on $\{0, 1, 2, \ldots\}$ whose jump chain goes from $0$ to $1$, and from $k \ge 1$ up with the probability $p$ and down with the probability $1 - p$.

1. Let $p = \frac13$, so that the jump chain is positive recurrent. Find rates $q(k)$ for which $X$ is null recurrent.
2. Let $p = \frac12$, so that the jump chain is null recurrent. Show that $X$ is positive recurrent for $q(k) = (k + 1)^2$, and find $m_0$.
3. In part 2 the rates are unbounded. Why does the chain not explode?
:::

::: exercise exr:ctq-burke {level=3}
1. An M/M/1 queue starts empty. Show that $\mathbb{P}(D_h \ge 1) \le \lambda \mu h^2$. Conclude that $D$ is not a Poisson process of rate $\lambda$. Which hypothesis of @thm:ctq-burke fails?
2. In the stationary M/M/1 queue with $\rho < 1$, let $D'$ be the number of departures in $(t, t + h]$. Show that $\mathbb{P}(D' \ge 1 \mid X_t = 0) < \mathbb{P}(D' \ge 1)$ for small $h$.
3. Customers arrive in a park as a Poisson process of rate $\lambda$, and each stays for an independent time with the law $\operatorname{Exp}(\mu)$. The park is in equilibrium. In the last hour $90$ people left. What does this say about the number of people in the park now?
:::

::: exercise exr:ctq-feller {level=4 source=feller1940}
Consider the pure birth chain on $\{1, 2, \ldots\}$ with the rates $n^2$. At the explosion time we now put the chain back to $1$, where it starts again with new clocks. We do this at each explosion. Let $\tilde P_t(x, y)$ be the transition probabilities of the new process $\tilde X$.

1. Show that the explosion times $\zeta_1 < \zeta_2 < \cdots$ of $\tilde X$ tend to $\infty$, so that all row sums of $\tilde P_t$ are $1$.
2. Show that $\tilde P$ solves the backward equation, that $\tilde P_{s+t} = \tilde P_s \tilde P_t$, and that $\tilde P \ne P$.
3. Show that $\tilde P$ does not solve the forward equation. Look at the column $y = 1$.
:::

::: exercise exr:ctq-jackson {level=4 source=jackson1957}
Let a Jackson network satisfy the hypotheses of @prop:ctq-jackson, and let it be stationary.

1. Show that the reversed chain is the chain of the Jackson network with the rates $\hat \alpha_i$, $\hat r_{ij}$, and that this network is open.
2. Let $D^i_t$ be the number of customers who leave the network from station $i$ in $(0, t]$. Show that $D^1, \ldots, D^N$ are independent Poisson processes with the rates $\lambda_i r_{i0}$, and that their values up to $t$ are independent of $X_t$.
3. In the network of @ex:ctq-jackson all outside rates are multiplied by the same factor $\gamma$. For which $\gamma$ does @prop:ctq-jackson apply? Which stations are the first to reach their limit?
:::

::: exercise exr:ctq-agents {level=2 compute=true}
A help desk gets $100$ calls an hour, and the mean service time is $3$ minutes. At most $20$ percent of the callers should have to wait.

1. Compute the smallest number of agents with Erlang's formula.
2. Simulate the desk with this number of agents, and with one agent fewer. Compare the fractions of callers who wait with the formula.
3. The number of calls grows by the factor $4$. By which factor must the number of agents grow?
:::

::: exercise exr:ctq-lean-semigroup {level=2 lean=true}
Let $Q$ be a real matrix over a finite index set. Prove in Lean that $e^{(s + t) Q} = e^{sQ} e^{tQ}$ for real $s$ and $t$. Use `Matrix.exp_add_of_commute`. Where does the proof use that $Q$ is the same in both factors?
:::
