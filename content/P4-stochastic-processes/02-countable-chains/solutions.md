---
title: Solutions
---

## Check yourself

::: answer chk:cmc-opening
1. Of the $530$ wet days with a next day, $265$ are followed by a wet day, a fraction of $\frac12$. This is much more than the fraction $0.1979$ of all days that are wet, so the days are not independent.
2. A dry spell lasts more than $14$ days when the $14$ days after its first day are dry. This has the probability $(1 - a)^{14} = (1879/2148)^{14} \approx 0.1536$.
3. At $0$, $\pi(0)(1 - p) + \pi(1)(1 - p) = 0.6 \big(\frac13 + \frac29\big) = \frac13 = \pi(0)$. At $1$, $\pi(0) p + \pi(2)(1 - p) = 0.4 \cdot \frac13 + 0.6 \cdot \frac{4}{27} = \frac{2}{15} + \frac{4}{45} = \frac29 = \pi(1)$.
:::

::: answer chk:cmc-hitting
1. $\{\tau_x^+ = n\} = \{X_1 \ne x, \ldots, X_{n-1} \ne x, X_n = x\}$ is in $\mathcal{F}_n$. The first visit to $x$ at a time $n \ge 1$ is $1$ plus the first visit to $x$ of the path $(X_{k+1})_{k \ge 0} = (X_k \circ \theta_1)_k$ at a time $n \ge 0$.
2. From a wet day, $\tau_0 > n$ means that the days $0$ to $n$ are wet, so $\mathbb{P}_1(\tau_0 > n) = (1 - b)^n = 2^{-n}$. Then $\mathbb{E}_1[\tau_0] = \sum_{n \ge 0} 2^{-n} = 2$.
3. The class $\{1, 2\}$ is closed, and it is recurrent, since the chain alternates between $1$ and $2$. The class $\{0\}$ is not closed, since $P(0, 1) > 0$. It is transient: $\mathbb{P}_0(\tau_0^+ < \infty) = \frac12$.
:::

::: answer chk:cmc-excursions
1. An excursion from $0$ has the length $1$ when the next day is dry, with the probability $1 - a$. Otherwise it ends after a wet spell, so its length $k \ge 2$ has the probability $a (1 - b)^{k-2} b$. The mean is $1 + a/b = 1 + 2a = 1343/1074$, which is $1/\pi(0)$.
2. Yes. A dry spell is a run of excursions of the length $1$ from the dry state, closed by one longer excursion. The spells are separated by the wet spells, and by @prop:cmc-excursions-iid applied at the state $0$, the lengths are i.i.d. and geometric with the mean $1/a$.
3. The excursions are defined only when the returns $\tau_x^{(k)}$ are finite. For a transient $x$, a return fails with a positive probability, and the path then has finitely many excursions.
:::

::: answer chk:cmc-invariant
1. $\lambda P = \lambda$ reads $a \lambda(0) = b \lambda(1)$. So the invariant measures are $c \, (b, a)$, or $c \, (1074, 269)$, with $c > 0$.
2. By @thm:cmc-invariant-measure and the recurrence of the walk, each invariant measure is a multiple of $\mu_0$, which is the counting measure. Its mass is infinite, so no multiple is a probability.
3. At $0$, @eq:cmc-invariant reads $\lambda(0) = 0$, since no state leads to $0$. At $k \ge 1$ it reads $\lambda(k) = \lambda(k - 1)$. So $\lambda = 0$, which is not an invariant measure.
:::

::: answer chk:cmc-positive
1. For $p = 0.25$, $\pi(k) = (1 - r) r^k$ with $r = p/(1 - p) = \frac13$, so $\pi(0) = \frac23$ and $m_0 = 1/\pi(0) = 1.5$. This agrees with @eq:cmc-reflected-m0: $(1 - p)/(1 - 2p) = 0.75/0.5$.
2. Here $w_k = p^k / q^k$, and $\sum_k w_k < \infty$ if and only if $p < q$.
3. $\mathbb{P}_0(\tau_0^+ > 200) = u_{100} \le 1/\sqrt{201} \approx 0.0705$.
:::

::: answer chk:cmc-ergodic
1. Take $f = \mathbf{1}_{\{3, 4, \ldots\}}$. The limit is $\pi(f) = \sum_{k \ge 3} \frac13 (\frac23)^k = (\frac23)^3 = \frac{8}{27}$.
2. The chain is irreducible, and $\pi = (\frac12, \frac12)$. The theorem says that the fraction of the times at $0$ tends to $\frac12$, which is clear since the path alternates. But $P^n(0, 0)$ is $1$ for even $n$ and $0$ for odd $n$, so it does not converge.
3. $\pi(f) = \frac13 \sum_k (\frac43)^k = \infty$, so $f$ is not $\pi$-integrable, and the theorem does not apply to $f$. It applies to $f \wedge M$ for each $M$, so the lower limit of the averages of $f$ is at least $\pi(f \wedge M)$, which tends to $\infty$. The averages tend to $\infty$.
:::

::: answer chk:cmc-convergence
1. $P^n(0, 1) - \pi(1) = -\lambda^n \pi(1)$ with $\lambda = 1 - a - b \approx 0.3748$. The bound $\lambda^n \pi(1) < 10^{-3}$ first holds at $n = 6$.
2. Aperiodicity makes the product chain irreducible (@lem:cmc-product-chain). Positive recurrence gives the stationary law $\pi$ and the law $\pi \otimes \pi$ of the product chain, so the product chain is recurrent and the coupling time is finite.
3. $4 \in C_2$, and $0 \in C_0$, so $P^{3n+1}(0, 4) = 0$ for each $n$. From $C_0$ the chain is in $C_2$ at the times $3n + 2$, and @eq:cmc-cyclic gives $P^{3n+2}(0, 4) \to 3 \pi(4) = 3 \cdot \frac{8}{42} = \frac47$.
:::

## Exercises

::: solution exr:cmc-rain-spells-law
1. From the first wet day, the spell goes on each day with the probability $1 - b$, by the Markov property. So the length $L$ has $\mathbb{P}(L = k) = (1 - b)^{k-1} b = 2^{-k}$ for $k \ge 1$, and $\mathbb{E}[L] = 1/b = 2$. The record has $1.97$.
2. The length is geometric with the parameter $a$, and the mean is $1/a = 2148/269 \approx 7.985$. The record has $7.17$. The record counts only the spells that start and end inside a winter, and a long spell is more likely to be cut by the end of a winter. So the complete spells of the record are biased to short ones (@exr:cmc-winters-compute).
3. $\mathbb{P}(L \ge 44) = (1 - a)^{43} \approx 0.0032$. Among $241$ spells the expected number is about $0.76$, so one spell of $44$ days is not surprising.
:::

::: solution exr:cmc-walk-transient
A path from $0$ to $0$ in $2n$ steps has $n$ steps up and $n$ steps down, so $P^{2n}(0, 0) = \binom{2n}{n} p^n q^n$, and $P^{2n+1}(0, 0) = 0$. Since $\binom{2n}{n} \le \sum_k \binom{2n}{k} = 4^n$, this is at most $(4pq)^n$. Also $4pq = 1 - (p - q)^2 < 1$, so $\sum_n P^n(0, 0) \le \sum_n (4pq)^n < \infty$, and $0$ is transient by P1, @thm:recurrence-criterion. The chain is irreducible, so each state is transient. The exact sum is $\sum_n \binom{2n}{n} (pq)^n = (1 - 4pq)^{-1/2} = 1/\lvert p - q \rvert$, by the series in the proof of @prop:cmc-srw-null. For $p = 0.6$ the walk visits $0$ on average $5$ times, and it returns with the probability $1 - \frac15 = 0.8$.
:::

::: solution exr:cmc-two-step
By the Markov property at the time $2n$, $\mathbb{P}(X_{2n+2} = y \mid \mathcal{F}_{2n}) = P^2(X_{2n}, y)$. This holds also given the smaller $\sigma$-algebra of $Y_0, \ldots, Y_n$, so $Y$ is a Markov chain with the matrix $P^2$. From @eq:cmc-rain-chain,
$$ P^2(0, 1) = (1 - a) a + a (1 - b) = a (2 - a - b) \approx 0.1722 , \qquad P^2(1, 1) = b a + (1 - b)^2 \approx 0.3126 . $$
From $\pi P = \pi$ we get $\pi P^2 = \pi P = \pi$. The chain $Y$ is irreducible, since $P^2(0, 1) > 0$ and $P^2(1, 0) > 0$, so its stationary law is unique.
:::

::: solution exr:cmc-finite-recurrent
1. Let $X_0 = x$. The path makes infinitely many steps on the finite set $S$, so some state $y$ has $\sum_n \mathbf{1}_{\{X_n = y\}} = \infty$ with a positive probability. If each state were transient, each would be visited finitely often almost surely, by P1, @prop:markov-returns-geometric and the strong Markov property. So some state is recurrent.
2. A closed class $C$ is the state space of the chain restricted to $C$, which is a chain on a finite set. By part 1 it has a recurrent state, and by P1, @prop:markov-recurrence-class each state of $C$ is recurrent.
3. By P1, @thm:stationary-exists-unique an irreducible chain on $S$ has a stationary law. By @thm:cmc-positive-recurrence each state is positive recurrent.
:::

::: solution exr:cmc-reflected-walk
1. Let $\xi_1, \xi_2, \ldots$ be the steps $\pm 1$, i.i.d. with $\mathbb{P}(\xi_k = 1) = p$. Let $S_n = \xi_1 + \cdots + \xi_n$ and $X_{n+1} = \max(X_n + \xi_{n+1}, 0)$ with $X_0 = 0$. Then $X$ is the reflected walk. By induction $X_n \ge S_n$: if $X_n \ge S_n$, then $X_{n+1} \ge X_n + \xi_{n+1} \ge S_{n+1}$. By the strong law, $S_n / n \to p - q > 0$, so $X_n \to \infty$ almost surely and $0$ is visited finitely often. The walk is transient.
2. Let $x \ge 1$. Then $g(x \pm 1) = g(x) \pm 1$, and for $x \le -2$, $g(x \pm 1) = g(x) \mp 1$. In both cases $g(S_{n+1}) = g(S_n) \pm 1$, each with the probability $\frac12$. At $x = 0$ and $x = -1$, $g(x) = 0$, and the next value of $g$ is $0$ or $1$, each with the probability $\frac12$. These probabilities depend only on $g(S_n)$, and they are those of @eq:cmc-reflected-walk with $p = \frac12$. So $g(S_n)$ is the reflected walk.
3. The walk $S$ visits $0$ infinitely often (P1, @thm:polya-recurrence), and then $g(S_n) = 0$. So the reflected walk is recurrent. The counting measure $\lambda = 1$ satisfies @eq:cmc-invariant: at $0$ it reads $\frac12 + \frac12 = 1$, and at $y \ge 1$ it reads $\frac12 + \frac12 = 1$. By @thm:cmc-invariant-measure, $\mu_0 = \lambda$, so $m_0 = \sum_y \mu_0(y) = \infty$, and the walk is null recurrent.
:::

::: solution exr:cmc-ehrenfest
1. The chain is irreducible on $\{0, \ldots, N\}$, so it is positive recurrent (@exr:cmc-finite-recurrent), and @eq:cmc-kac gives $m_N = 2^N$ and $m_{N/2} = 2^N / \binom{N}{N/2}$.
2. For $N = 10$, $m_{10} = 1024$ and $m_5 = 1024/252 \approx 4.06$. The simulations give $1023.0$ and $4.06$.
3. $2^{100}$ seconds is about $4 \cdot 10^{22}$ years. A chain that starts with all balls in one urn returns there, but not in any time that we could observe.
:::

::: solution exr:cmc-dry-counter
1. Since $X_0 = 1$, each time has a last wet day at or before it, and $Z_n$ is a function of $X_0, \ldots, X_n$, and $Z_n = 0$ if and only if $X_n = 1$. So $Z_{n+1} = 0$ if $X_{n+1} = 1$, and $Z_{n+1} = Z_n + 1$ otherwise. Given the past, $X_{n+1} = 1$ has the probability $1 - b$ when $Z_n = 0$ and $a$ when $Z_n \ge 1$. This gives the stated matrix.
2. The equations $\pi(k) = (1 - a) \pi(k - 1)$ for $k \ge 2$ and $\pi(1) = b \, \pi(0)$ give $\pi(k) = \pi(0) \, b (1 - a)^{k-1}$ for $k \ge 1$. The equation at $0$ is then $\pi(0) = (1 - b) \pi(0) + a \sum_{k \ge 1} \pi(k) = (1 - b) \pi(0) + b \, \pi(0)$, which holds. The mass is $\pi(0) (1 + b/a) = 1$, so $\pi(0) = a/(a + b) = 269/1343$, the stationary probability of a wet day.
3. $\sum_k k \, \pi(k) = \pi(0) \, b \sum_{k \ge 1} k (1 - a)^{k-1} = \pi(0) \, b / a^2 \approx 6.39$ days.
:::

::: solution exr:cmc-all-invariant
The equation @eq:cmc-invariant reads $\lambda(y) = p \lambda(y - 1) + q \lambda(y + 1)$ for each $y \in \mathbb{Z}$. It is a linear recurrence of order two, so its solutions form a space of dimension two. The roots of $q t^2 - t + p = 0$ are $1$ and $p/q$, so the solutions are $\alpha + \beta (p/q)^y$. If $\alpha < 0$ and $p < q$, then $(p/q)^y \to 0$ as $y \to \infty$ and the solution is negative for large $y$; the case $p > q$ is the same with $y \to -\infty$. So $\alpha \ge 0$, and in the same way $\beta \ge 0$. For $p = \frac12$ the roots coincide, the solutions are $\alpha + \beta y$, and only the constants are nonnegative, as @thm:cmc-invariant-measure says for a recurrent chain.
:::

::: solution exr:cmc-lazy
1. The period of $x$ divides each $n$ with $P^n(x, x) > 0$, and $n = 1$ is one of them. By P1, @prop:markov-period-class all states have the period $1$.
2. $Q(x, y) \ge \frac12 P(x, y)$ for $x \ne y$, so each path of $P$ is a path of $Q$, and $Q$ is irreducible. $Q(x, x) \ge \frac12$, so $Q$ is aperiodic by part 1. Finally $\pi Q = \frac12 \pi + \frac12 \pi P$, which is $\pi$ if and only if $\pi P = \pi$.
3. $Q$ is irreducible and aperiodic with the stationary law $\pi$, so it is positive recurrent by @thm:cmc-positive-recurrence, and @thm:cmc-convergence gives $Q^n(x, y) \to \pi(y)$.
:::

::: solution exr:cmc-descent
1. The rule @eq:cmc-reflected-walk differs from the walk on $\mathbb{Z}$ only at $0$. Before $\tau_0$ the walk is not at $0$, so the two walks with the same steps agree up to the time $\tau_0$.
2. Let $S_n = k + \xi_1 + \cdots + \xi_n$ with the mean step $p - q < 0$, and let $T = \min\{n : S_n = 0\}$. Wald's identity at the bounded time $T \wedge n$ gives $\mathbb{E}[S_{T \wedge n}] = k + (p - q) \, \mathbb{E}[T \wedge n]$. Since $S_{T \wedge n} \ge 0$, $\mathbb{E}[T \wedge n] \le k/(q - p)$, and $\mathbb{E}[T] < \infty$ by monotone convergence. Now Wald's identity at $T$ gives $0 = k + (p - q) \mathbb{E}[T]$, so $\mathbb{E}_k[\tau_0] = k/(q - p) = k/(1 - 2p)$.
3. From $0$ the walk stays with the probability $1 - p$, and it goes to $1$ with the probability $p$. So $m_0 = (1 - p) \cdot 1 + p \, (1 + \mathbb{E}_1[\tau_0])$, which is @eq:cmc-reflected-m0. For $p = 0.4$ and $k = 40$, $40/(1 - 0.8) = 200$.
:::

::: solution exr:cmc-pairs
1. $Y$ moves from $(x, y)$ to $(y, z)$ with the probability $P(y, z)$, which depends only on $Y_k$. From $(x, y)$ to $(u, v)$ in $S_2$: take a path of $P$ from $y$ to $u$, then the step from $u$ to $v$. So $Y$ is irreducible. Also $\sum_x \pi(x) P(x, y) P(y, z) = \pi(y) P(y, z)$, so $\pi_2$ is stationary.
2. By @thm:cmc-positive-recurrence the chain $Y$ is positive recurrent, and @thm:cmc-ergodic for $Y$ and the bounded function $g$ gives the limit $\pi_2(g)$, from each initial law of $Y_0 = (X_0, X_1)$.
3. Take $g = \mathbf{1}_{\{(x, y)\}}$ and $g = \mathbf{1}_{\{x\} \times S}$. Then $N_n(x, y)/n \to \pi(x) P(x, y)$ and $N_n(x)/n \to \pi(x) > 0$, and the ratio tends to $P(x, y)$. The estimate $a = 269/2148$ is $N(0, 1)/N(0)$ for the record. If the days were one long path of the chain, it would tend to the true $P(0, 1)$ as the record grows.
4. $\pi_2(0, 0) = \pi(0) (1 - a) = \frac{1074}{1343} \cdot \frac{1879}{2148} \approx 0.6996$, and the record has $1879/2678 \approx 0.7016$. The two numbers are close by construction: $a$ and $b$ are fitted to the same pairs, so the comparison does not test the model. A test needs a quantity that the fit does not fix, such as the lengths of the spells in @exr:cmc-winters-compute.
:::

::: solution exr:cmc-birth-death-recurrence
1. $\varphi(k + 1) - \varphi(k) = \rho_k$ and $p_k \rho_k = q_k \rho_{k-1}$. So $P\varphi(k) - \varphi(k) = p_k \rho_k - q_k \rho_{k-1} = 0$.
2. Let $T = \tau_0 \wedge \tau_n$. The chain leaves the finite set $\{1, \ldots, n - 1\}$ almost surely, since each state of it leads out of it with a positive probability, so $T < \infty$. By part 1, $M_m = \varphi(X_{m \wedge T})$ is a bounded martingale under $\mathbb{P}_k$, so $\mathbb{E}_k[M_m] = \varphi(k)$. Let $m \to \infty$: $\varphi(k) = \varphi(n) \, \mathbb{P}_k(\tau_n < \tau_0)$, since $\varphi(0) = 0$.
3. The chain moves by at most $1$, so $\tau_n \ge n - 1$ under $\mathbb{P}_1$, and $\mathbb{P}_1(\tau_0 < \infty) = \lim_n \mathbb{P}_1(\tau_0 < \tau_n) = 1 - \lim_n 1/\varphi(n)$. This is $1$ if and only if $\varphi(n) = \sum_{j < n} \rho_j \to \infty$. Finally $\mathbb{P}_0(\tau_0^+ < \infty) = 1 - p_0 + p_0 \, \mathbb{P}_1(\tau_0 < \infty)$, which is $1$ under the same condition.
4. For the reflected walk, $\rho_j = (q/p)^j$, and $\sum_j \rho_j = \infty$ if and only if $p \le \frac12$. This agrees with @sec:cmc-positive and @exr:cmc-reflected-walk.
:::

::: solution exr:cmc-product-walks
1. The pair moves from $(x, y)$ to $(x \pm 1, y \pm 1)$, with the four sign choices each of the probability $\frac14$, by independence. This depends only on the present pair. The two walks are at $0$ at the time $2n$ independently, so the probability is $u_n^2$.
2. By @eq:cmc-srw-tail, $u_n^2 \ge \frac{1}{4n}$, and $\sum_n \frac{1}{4n} = \infty$. By P1, @thm:recurrence-criterion the state $(0, 0)$ is recurrent.
3. Now the return probability at the time $2n$ is $u_n^3 \le (2n + 1)^{-3/2}$, and the sum is finite. So $(0, 0, 0)$ is transient, and so is its class.
4. Each step changes $x + y$ by $-2$, $0$ or $2$, so $x + y$ stays even. The steps $(1, 1)$ and $(1, -1)$ and their negatives reach each point with $x + y$ even. The class of $(0, 0)$ is $\{(x, y) : x + y \text{ even}\}$, and the class of $(1, 0)$ is the rest.
5. Let $C$ be the class of $(0, 0)$. The pair chain on $C$ is irreducible by part 4, and recurrent by part 2, since $\sum_n u_n^2 = \infty$. Each point of $C$ has four neighbours $(x \pm 1, y \pm 1)$ in $C$, and each of them steps to it with the probability $\frac14$. So the counting measure on $C$ is invariant. By @thm:cmc-invariant-measure each invariant measure is a multiple of it, so none has the total mass $1$. The chain has no stationary law, and by @thm:cmc-positive-recurrence it is null recurrent. Two independent copies of it from $(0, 0)$ are four independent simple walks. Their product chain is at its start at the time $2n$ with the probability $u_n^4 \le (2n + 1)^{-2}$, and $\sum_n (2n + 1)^{-2} < \infty$. By P1, @thm:recurrence-criterion the start is transient, and so is the class of the product chain that contains it.
:::

::: solution exr:cmc-ratio-limit
1. Let $W_j(y)$ be the number of visits to $y$ in the excursion $E_j$. By @prop:cmc-excursions-iid the $W_j(y)$ are i.i.d. with the mean $\mu_x(y) < \infty$, so $\frac1k \sum_{j \le k} W_j(y) \to \mu_x(y)$ by the strong law. For $\tau_x^{(k-1)} < n \le \tau_x^{(k)}$ we have $V_x(n) = k$ and
$$ \sum_{j < k} W_j(y) \le V_y(n) \le \sum_{j \le k} W_j(y) . $$
Divide by $k$ and let $n \to \infty$, so that $k \to \infty$.
2. By the text after @prop:cmc-transient-invariant, $\mu_0(y) = 1$ for each $y$. The walk is null recurrent, so $V_y(n)/n \to 0$ by @prop:cmc-null-fraction.
3. Let $M > 0$. Since $\sum_y \mu_x(y) = m_x = \infty$, there is a finite set $F$ with $\sum_{y \in F} \mu_x(y) > M$. Since $n \ge \sum_{y \in F} V_y(n)$,
$$ \frac{V_x(n)}{n} \le \frac{V_x(n)}{\sum_{y \in F} V_y(n)} \to \frac{1}{\sum_{y \in F} \mu_x(y)} < \frac1M . $$
So the upper limit of $V_x(n)/n$ is $0$.
:::

::: solution exr:cmc-doeblin1938
One form of the coupling argument on a finite set is this. Run two copies of the chain independently, $X$ from $x$ and $Y$ from $\pi$, until the time $T$ when they are first in the same state at the same time, and let them move together from then on. The second copy keeps the law $\mathbb{P}_\pi$, so it has the law $\pi$ at each time, and the two copies agree after $T$. As in the proof of @thm:cmc-convergence, $d_{TV}(P^n(x, \cdot), \pi) \le \mathbb{P}(T > n)$. Let $\delta$ be the least entry of $P^m$, which is positive since the set is finite, and fix a state $z$. From each pair of states $(u, v)$, the independent copies are both at $z$ at the time $m$ with a probability at least $\delta^2 = \varepsilon$, so they meet within $m$ steps with at least this probability. By the Markov property of the pair at the times $m, 2m, \ldots$, they fail to meet in $km$ steps with a probability at most $(1 - \varepsilon)^k$. So $\mathbb{P}(T > n) \le (1 - \varepsilon)^{\lfloor n/m \rfloor}$, and the convergence is geometric. The least entry $\delta$ is positive because the set is finite, and this step needs the finite state space. The proof of @thm:cmc-convergence replaces it by the recurrence of the product chain, which gives a finite meeting time but no rate.
:::

::: solution exr:cmc-kac1947
1. Let $b_0 = 1$. By stationarity, $b_n = \mathbb{P}(X_1 \notin A, \ldots, X_n \notin A)$, and
$$ \mathbb{P}(X_0 \in A, \, X_1 \notin A, \ldots, X_n \notin A) = b_n - b_{n+1} \quad (n \ge 0) . $$
The left side is $\mathbb{P}(X_0 \in A, \, r > n)$. Sum over $n \ge 0$: $\mathbb{E}[r; X_0 \in A] = \sum_{n \ge 0} \mathbb{P}(X_0 \in A, \, r > n) = 1 - \lim_n b_n$. The limit of $b_n$ is the probability that no $X_n$ is in $A$, which is $0$ by the assumption. So $\mathbb{E}[r; X_0 \in A] = 1$, and we divide by $\mathbb{P}(X_0 \in A)$. The proof uses stationarity, not the Markov property.
2. Let $X_n = \xi$ for all $n$, with $\mathbb{P}(\xi = 0) = \mathbb{P}(\xi = 1) = \frac12$. The sequence is stationary, and $\mathbb{P}(X_0 \in A) = \frac12$. Given $X_0 = 1$, $r = 1$, so $\mathbb{E}[r \mid X_0 \in A] = 1 \ne 2$. The paths with $\xi = 0$ never visit $A$, and the sum of part 1 gives $1 - \lim_n b_n = \frac12$.
3. Let $P$ be irreducible and positive recurrent, and start it from $\pi$. The sequence is stationary, and almost every path visits $x$ by @prop:cmc-recurrent-closed. Given $X_0 = x$, the sequence is the chain from $x$, so $\mathbb{E}[r \mid X_0 = x] = m_x$, and part 1 gives $m_x = 1/\pi(x)$, which is @eq:cmc-kac. For the Ehrenfest model with $N$ balls, $\pi(k) = \binom{N}{k} 2^{-N}$, so the mean return time to $k$ is $2^N / \binom{N}{k}$. It is enormous for $k$ far from $N/2$ and large $N$. For $k = N/2$ it is of the order $\sqrt{N}$: for $N = 10$, $2^{10}/\binom{10}{5} \approx 4.06$, and Stirling's formula gives $\sqrt{\pi N / 2} \approx 3.96$.
:::

::: solution exr:cmc-winters-compute
1. The $1000$ means of the complete dry spells have the mean $7.31$ and the standard deviation $0.41$.
2. A fraction $0.383$ of the sets has a mean of at most $7.17$. The record is a typical draw from the model.
3. A spell counts only if it starts and ends inside a winter of about $90$ days. A spell of the length $\ell$ fits in about $90 - \ell$ places, so the long spells are cut more often, and the complete ones are biased to short lengths. The same effect makes the mean of the complete wet spells $1.98$, a little less than $1/b = 2$.
:::

::: solution exr:cmc-lean-reversible
`Kernel.IsReversible.invariant` gives `κ.Invariant π`, which says `π.bind κ = π`. The invariance of the composite kernel follows with `Kernel.Invariant.comp`. For the integral, `Measure.bind_apply` writes `(π.bind κ) s` as the integral of `κ x s` against `π`.

```lean
import Mathlib.Probability.Kernel.Invariance
open MeasureTheory ProbabilityTheory

example {α : Type*} [MeasurableSpace α] (κ : Kernel α α) [IsMarkovKernel κ] (π : Measure α)
    (h : κ.IsReversible π) : (κ ∘ₖ κ).Invariant π := by
  have hi := h.invariant
  exact hi.comp hi

example {α : Type*} [MeasurableSpace α] (κ : Kernel α α) [IsMarkovKernel κ] (π : Measure α)
    (h : κ.IsReversible π) (s : Set α) (hs : MeasurableSet s) : ∫⁻ x, κ x s ∂π = π s := by
  rw [← Measure.bind_apply hs κ.aemeasurable, h.invariant.def]
```
:::
