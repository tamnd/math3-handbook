---
title: Solutions
---

## Check yourself

::: answer chk:ctq-opening
1. Two agents. In the long run all calls are served, so in each hour $120$ minutes of work are done, whatever the number of agents is.
2. $\operatorname{Exp}(2\mu)$ with $\mu = 20$ per hour, so the mean is $1.5$ minutes.
3. The rate from $k$ to $k - 1$ becomes $\mu \min(k, 4)$. The arrival rate stays the same.
:::

::: answer chk:ctq-construction
1. $P_t(x, x) = 1$, and $P_t(x, y) = 0$ for $y \ne x$.
2. For each $t > 0$. Some paths of the jump chain have $R < \infty$, and independent exponential times with a finite sum of means have a sum below $t$ with a positive probability.
3. $1 - e^{-0.2} \approx 0.181$.
:::

::: answer chk:ctq-explosion
1. The first explodes, since $\sum n^{-3/2} < \infty$. The second does not, since $\sum 1/(5n + 7) = \infty$.
2. From a state $0$ go with the rate $1$ to an absorbing state, and with the rate $1$ to the state $1$ of the pure birth chain with the rates $n^2$. Then $\mathbb{P}_0(\zeta < \infty) = \frac12$.
3. No, by the second case of @prop:ctq-nonexplosion.
:::

::: answer chk:ctq-kolmogorov
1. Write $u_t(x, n)$ for the entries. Backward: $\frac{d}{dt} u_t(1, n) = -u_t(1, n) + u_t(2, n)$. Forward: $\frac{d}{dt} u_t(1, n) = -n \, u_t(1, n) + (n - 1) u_t(1, n - 1)$.
2. It gives $\sum_z P_t(x, z) \sum_y q(z, y) = 0$, so constant row sums $1$. This is false for each explosive chain, so there the exchange of the sums is not allowed.
:::

::: answer chk:ctq-invariant
1. $\pi = (\frac34, \frac14)$, since $\frac34 \cdot 1 = \frac14 \cdot 3$. Further $m_1 = 1 + \frac13 = \frac43 = 1/(q(1) \pi(1))$. The jump chain alternates, and its stationary law is $(\frac12, \frac12)$.
2. The mean of $\min(H_0, \zeta)$ is finite, but this holds because $\zeta$ is finite. With a positive probability $H_0 = \infty$.
:::

::: answer chk:ctq-ergodic
1. The jump chain from $1$ is in $1$ at even times and in $2$ at odd times, so its law does not converge. The law of $X_t$ tends to $(\frac12, \frac12)$.
2. Positive recurrence includes recurrence, and a recurrent chain does not explode.
:::

::: answer chk:ctq-mmc
1. Here $\rho = \frac12$, so $1/\pi(0) = 1 + 1 + \frac12 \cdot 2 = 3$ and $C(2, 1) = \frac{1}{2 \cdot \frac12} \cdot \frac13 = \frac13$. The recursion gives $B_1 = \frac12$, $B_2 = \frac{1/2}{5/2} = \frac15$, and $C = \frac{1/5}{1 - \frac12 \cdot \frac45} = \frac13$.
2. The load is $\frac12$. With $B_4 = \frac{8/19}{4 + 8/19} = \frac{2}{21}$ we get $C(4, 2) = \frac{2/21}{1 - 19/42} = \frac{4}{23} \approx 0.174$. The mean wait is $\frac{4}{23} \cdot 1.5 \approx 0.26$ minutes.
:::

::: answer chk:ctq-networks
1. $\pi = (\frac13, \frac13, \frac13)$. The reversed rates are $\hat q(2, 1) = \hat q(3, 2) = \hat q(1, 3) = 1$.
2. $\rho = \frac34 < 1$, so the departures are a Poisson process of rate $3$, and the probability is $e^{-3} \approx 0.050$.
3. The traffic equations stay the same, so $\lambda_2 = 10$ equals $c_2 \mu_2$. The hypothesis $\lambda_2 < c_2 \mu_2$ fails, and the geometric law at station $2$ does not exist.
:::

## Exercises

::: solution exr:ctq-mm2-matrix
1. We list the entries that are not $0$. In $Q$, row $0$ has $-\lambda, \lambda$ at the states $0, 1$. Row $1$ has $\mu, -(\lambda + \mu), \lambda$ at $0, 1, 2$. Row $k = 2, 3$ has $2\mu, -(\lambda + 2\mu), \lambda$ at $k - 1, k, k + 1$. In the jump matrix, row $0$ has $1$ at the state $1$. Row $1$ has $\frac{\mu}{\lambda + \mu}$ at $0$ and $\frac{\lambda}{\lambda + \mu}$ at $2$. Row $k = 2, 3$ has $\frac{2\mu}{\lambda + 2\mu}$ at $k - 1$ and $\frac{\lambda}{\lambda + 2\mu}$ at $k + 1$.
2. By @eq:ctq-mmc-law with $a = 2\rho$, $\pi(k) = 2 \pi(0) \rho^k$ for $k \ge 1$. The sum is $\pi(0) \big(1 + \frac{2\rho}{1 - \rho}\big) = \pi(0) \frac{1 + \rho}{1 - \rho}$, so $\pi(0) = \frac{1 - \rho}{1 + \rho}$.
:::

::: solution exr:ctq-mean-holding
1. $q(k) = \frac23 + \frac13 \min(k, 3)$ per minute. So the mean holding times are $1.5$, $1$ and $0.75$ minutes in the states $0$, $1$ and $2$, and $0.6$ minutes in each state $k \ge 3$.
2. By the memoryless property the last four minutes do not matter. The mean time is $0.75$ minutes, and the chain goes up with the probability $\frac{2/3}{4/3} = \frac12$.
3. Each arrival is one jump up, at the rate $40$ per hour. In the long run the jumps down are as frequent, so there are $80$ jumps per hour. The sum $\sum_k \pi(k) q(k) = \frac43$ per minute agrees.
:::

::: solution exr:ctq-yule-geometric
Write $z = e^{-t}$ and $p_t(n) = z (1 - z)^{n-1}$, so $\frac{dz}{dt} = -z$ and $\frac{d}{dt} p_t(n) = z (1 - z)^{n-2} (nz - 1)$. The forward equation asks for $-n p_t(n) + (n - 1) p_t(n - 1) = z (1 - z)^{n-2} \big( -n(1 - z) + n - 1 \big)$, which is the same. At $t = 0$ we have $p_0(n) = \mathbf{1}\{n = 1\}$. The $p_t(n)$ are nonnegative with the sum $1$, and the Yule process does not explode. The argument of @prop:ctq-uniqueness for the row $1$ of the forward equation shows that $p_t(n)$ is the probability. A geometric law with the parameter $z$ has the mean $1/z$, so $\mathbb{E}[N_t] = e^t$.
:::

::: solution exr:ctq-nonexplosion
1. $\zeta = \sum_n E_n / q(Y_{n-1}) \ge \frac1M \sum_n E_n$. The $E_n$ are i.i.d. with the mean $1$, so $\frac1n \sum_{k \le n} E_k \to 1$ and the sum is infinite almost surely.
2. Let $n_1 < n_2 < \cdots$ be the times with $Y_{n-1} = x$, which are infinitely many. They depend on the jump chain only, so $E_{n_1}, E_{n_2}, \ldots$ are again i.i.d. with the law $\operatorname{Exp}(1)$. So $\zeta \ge \frac{1}{q(x)} \sum_i E_{n_i} = \infty$. If $q(x) = 0$, then $\zeta = \infty$ at once.
3. By the integral test $\sum_n \frac{1}{n (\ln(n + 1))^\beta}$ is finite exactly for $\beta > 1$. So the chain explodes exactly for $\beta > 1$.
:::

::: solution exr:ctq-uniformization
1. $Q = \begin{pmatrix} -2 & 2 \\ 1 & -1 \end{pmatrix}$ and $K = \begin{pmatrix} \frac13 & \frac23 \\ \frac13 & \frac23 \end{pmatrix}$. Both rows are $\pi = (\frac13, \frac23)$, so $K^n = K$ for $n \ge 1$. So $P_t = e^{-3t} I + (1 - e^{-3t}) K$.
2. Let $d_t = P_t(1, 1) - P_t(2, 1)$. The backward equation gives $\frac{d}{dt} P_t(1, 1) = -2 d_t$ and $\frac{d}{dt} P_t(2, 1) = d_t$, so $d_t = e^{-3t}$. Then $P_t(1, 1) = 1 - 2 \int_0^t e^{-3s} \, ds = \frac13 + \frac23 e^{-3t}$, as in part 1.
:::

::: solution exr:ctq-mmc-loss
1. This is a birth and death chain on $\{0, \ldots, c\}$ with $\lambda_k = \lambda$ for $k < c$ and $\mu_k = k \mu$. On a finite set there is no explosion, and $\pi(k) = \frac{a^k / k!}{G_c}$ with $G_c = \sum_{j \le c} a^j / j!$ by P3, @prop:mkv-birth-death-stationary. There is no condition on $a$.
2. All calls form a Poisson process, so they come at the long run rate $\lambda$. By @thm:ctq-ergodic the accepted ones come at the rate $\sum_{k < c} \pi(k) \lambda = (1 - \pi(c)) \lambda$. So the lost fraction tends to $\pi(c) = b_c = B_c$, by part 3 of the proof of @prop:ctq-erlang-c.
3. $B_3 = \frac{4}{19} \approx 0.211$, against $C(3, 2) = \frac49$. Callers who go away do not form a line.
:::

::: solution exr:ctq-erlang-c
1. $B_1 = \frac{\rho}{1 + \rho}$, so $C(1, \rho) = \frac{\rho/(1 + \rho)}{1 - \rho/(1 + \rho)} = \rho$. For two servers and $a = 2\rho$, @exr:ctq-mm2-matrix gives $\pi(0) = \frac{1 - \rho}{1 + \rho}$, so $C(2, 2\rho) = \frac{(2\rho)^2}{2(1 - \rho)} \cdot \frac{1 - \rho}{1 + \rho} = \frac{2\rho^2}{1 + \rho}$.
2. With separate lines a caller waits with the probability $\rho$, and $\frac{2\rho}{1 + \rho} < 1$. The mean wait is $\frac{\rho}{\mu - \lambda}$ with separate lines, and $\frac{2\rho^2/(1 + \rho)}{2\mu - 2\lambda}$ with a common line. The ratio is $\frac{\rho}{1 + \rho} < \frac12$.
:::

::: solution exr:ctq-series
Let $X^1$ and $X^2$ be the numbers at the two stations, and let $D$ count the departures of the first. By @thm:ctq-burke, $D$ is a Poisson process of rate $\lambda$, and $(D_s)_{s \le t}$ is independent of $X^1_t$. The number $X^2_t$ is a function of $X^2_0$, the services at station $2$ and $(D_s)_{s \le t}$. The first two are independent of the whole first queue, so $X^2_t$ is independent of $X^1_t$. The second queue has Poisson arrivals that are independent of its start and its services, so it is a stationary M/M/$c_2$ queue.

The processes are not independent. Each departure from station $1$ is an arrival at station $2$ at the same moment.
:::

::: solution exr:ctq-explosion-drift
1. If $q(x) > 0$, then @eq:ctq-drift-condition divided by $q(x)$ says $\sum_y \Pi(x, y) V(y) \le \big(1 + \frac{c}{q(x)}\big) V(x) = \frac{q(x) + c}{q(x)} V(x)$. So the conditional mean of $V(Y_{n+1}) \frac{q(Y_n)}{q(Y_n) + c}$ given the past is at most $V(Y_n)$. If $q(Y_n) = 0$, the factor is $0$ and so is $M_{n+1}$. Multiply by the product up to $n - 1$, which is known at the time $n$.
2. By $1 + u \le e^u$, $\prod_k \big(1 + \frac{c}{q(Y_k)}\big)^{-1} \ge e^{-cR} > 0$. The supermartingale $M_n \ge 0$ converges almost surely to a finite limit (P3, @prop:mconv-supermartingale), so it is bounded along almost every path. So $V(Y_n) \le e^{cR} M_n$ is bounded as well.
3. On $\{R < \infty\}$ almost every path of the jump chain stays in a set $\{V \le K\}$, which is finite. There $q$ is bounded, so $R = \infty$. This contradiction shows that $R = \infty$ almost surely. By @thm:ctq-explosion the chain does not explode.
4. Take $V(k) = k + 1$. Then $\sum_y q(k, y) V(y) = \lambda_k - \mu_k \le c V(k)$, where $\mu_0 = 0$.
:::

::: solution exr:ctq-explosion-law
1. $\zeta$ is a sum of independent $S_n \sim \operatorname{Exp}(n^2)$ with the means $n^{-2}$ and the variances $n^{-4}$. So $\mathbb{E}[\zeta] = \pi^2/6$ and $\operatorname{Var}(\zeta) = \pi^4/90 \approx 1.082$.
2. The mean of $e^{-s S_n}$ is $\frac{n^2}{n^2 + s}$, and the product follows by independence and dominated convergence. With $s = 1/t$, $\mathbb{P}(\zeta \le t) \le e \, \mathbb{E}[e^{-\zeta/t}] \le e \prod_{n \le m} \frac{n^2 t}{n^2 t + 1} \le e \, (m!)^2 \, t^m$ for each $m$.
:::

::: solution exr:ctq-yule-limit
1. Let $n$ independent Yule processes run from $1$. When their total is $k$, the first of $k$ independent clocks with the law $\operatorname{Exp}(1)$ rings after a time with the law $\operatorname{Exp}(k)$, and then the total grows by $1$. So it is the pure birth chain from $n$. By @exr:ctq-yule-geometric its mean at the time $h$ is $n e^h$. With the Markov property, $\mathbb{E}[N_{(k+1)h} \mid \mathcal{F}_{kh}] = e^h N_{kh}$, so $(M_k)$ is a martingale.
2. The martingale $M_k \ge 0$ converges almost surely (P3, @thm:mconv-doob). For $h = 1/m$ the times $kh$ contain the integers, so the limit is the limit $W$ along the integers. For $kh \le t \le (k + 1)h$ the monotone $N$ gives $e^{-h} M_k \le e^{-t} N_t \le e^h M_{k+1}$. So the limits inferior and superior of $e^{-t} N_t$ lie in $[e^{-h} W, e^h W]$. This holds for all $h = 1/m$, so $e^{-t} N_t \to W$.
3. For $w \ge 0$, $\mathbb{P}(N_t > w e^t) = (1 - e^{-t})^{n}$ with $n = \lfloor w e^t \rfloor$. This tends to $e^{-w}$. So $e^{-t} N_t$ converges in law to $\operatorname{Exp}(1)$, and $W$ has this law.
:::

::: solution exr:ctq-backward-many
1. By @eq:ctq-row-sum, $g_t(x) = 1 - \sum_y P_t(x, y)$, and $g_0 = 0$ since $\zeta > 0$. The first jump gives @eq:ctq-first-jump with $g_t(x)$ and $g_{t-s}(z)$ in place of $P_t(x, y)$ and $P_{t-s}(z, y)$, and without the first term. By @lem:ctq-markov, $1 - g_{t+h}(x) = \sum_z P_h(x, z) (1 - g_t(z))$. As in the proof of @eq:ctq-continuity, $|g_{t+h}(x) - g_t(x)| \le 1 - e^{-q(x) h}$, so $g$ is continuous in $t$. Now Step 2 of the proof of @thm:ctq-backward applies word for word.
2. The equation is linear, and it acts on $x$ only. So $g_t(x) \nu(y)$ satisfies it with the start $0$, and $u$ satisfies it with the start $I$. The row sums are $1 - g_t(x) + g_t(x) = 1$.
3. If $Q$ is non-explosive, @prop:ctq-uniqueness gives one solution. If $Q$ is explosive, then $g_t(x) > 0$ for some $x$ and $t$, so $P$ and $u$ are two solutions.
:::

::: solution exr:ctq-invariant
Let $\nu$ be invariant for the jump chain. By the theorem and its proof, a recurrent $X$ is positive recurrent exactly when $\sum_k \nu(k)/q(k) < \infty$. In all parts the jump chain is recurrent, so $X$ is recurrent and does not explode. This answers part 3.

1. The balance $\nu(0) = \frac23 \nu(1)$ and $\frac13 \nu(k) = \frac23 \nu(k + 1)$ gives $\nu(k) = 3 \cdot 2^{-k}$ for $k \ge 1$, with $\nu(0) = 1$. For $q(k) = 2^{-k}$ the sum of $\nu(k)/q(k)$ is infinite, so $X$ is null recurrent.
2. Now $\nu(0) = 1$ and $\nu(k) = 2$ for $k \ge 1$. The sum is $1 + \sum_{k \ge 1} \frac{2}{(k + 1)^2} = 1 + 2 \big(\frac{\pi^2}{6} - 1\big) = \frac{\pi^2}{3} - 1$, so $X$ is positive recurrent. Since $\nu(0) = 1$, we have $\nu = \mu_0$, and by @eq:ctq-occupation the sum is $m_0 = \frac{\pi^2}{3} - 1 \approx 2.290$.
:::

::: solution exr:ctq-burke
1. A departure in $(0, h]$ needs an arrival and then the end of a service. So two independent variables with the laws $\operatorname{Exp}(\lambda)$ and $\operatorname{Exp}(\mu)$ have a sum of at most $h$, and both are at most $h$. The probability is at most $\lambda h \cdot \mu h$. For a Poisson process of rate $\lambda$ it is $1 - e^{-\lambda h}$, which is close to $\lambda h$ and larger for small $h$. The queue does not start with its stationary law.
2. By part 1 the left side is at most $\lambda \mu h^2$. By @thm:ctq-burke the right side is $1 - e^{-\lambda h}$, which is larger for small $h$.
:::

::: solution exr:ctq-feller
1. After $\zeta_1$ the gaps $\zeta_{k+1} - \zeta_k$ are i.i.d. with the law of the explosion time from $1$. Their mean is $\pi^2/6 > 0$, so $\zeta_k \to \infty$ by the strong law (P3, @prop:slaw-iid-truncation). So $\tilde X_t$ is a state for each $t$.
2. The restart uses new clocks, and the clocks have no memory, so $\tilde X$ is a Markov process and $\tilde P_{s+t} = \tilde P_s \tilde P_t$. After its first jump $\tilde X$ starts again from the new state. So $\tilde P$ satisfies @eq:ctq-first-jump, and it is continuous in $t$ as in @eq:ctq-continuity. Step 2 of the proof of @thm:ctq-backward then gives the backward equation. The row sums of $\tilde P_t$ are $1$, and those of $P_t$ are $\mathbb{P}_x(\zeta > t) < 1$ for $t > 0$.
3. No state has a positive rate into $1$. So the forward equation for the entry $(1, 1)$ would be $\frac{d}{dt} \tilde P_t(1, 1) = -\tilde P_t(1, 1)$, with the solution $e^{-t} = P_t(1, 1)$. But $\tilde P_t(1, 1)$ is larger, since the chain can explode before $t$ and be in $1$ again at $t$. The equation misses the flow that comes back from infinity.
:::

::: solution exr:ctq-jackson
1. Equation @eq:ctq-kelly says that $\hat q$ is the reversed Q-matrix of @def:ctq-reversal. It has the form @eq:ctq-jackson-rates with $\hat \alpha$ and $\hat r$. Since $\lambda_i > 0$, there is a path $j_1, \ldots, j_m = i$ with $\alpha_{j_1} > 0$ and positive routing probabilities. In the reversed network a customer can follow it from $i$ back to $j_1$ and leave there, since $\hat r_{j_1 0} = \alpha_{j_1}/\lambda_{j_1} > 0$. So this network is open.
2. In each state the arrivals from outside into station $i$ of the reversed network have the rate $\hat \alpha_i = \lambda_i r_{i0}$. As in @lem:ctq-arrivals, one clock for each $i$ shows that these arrivals form independent Poisson processes that are independent of $\hat X_0$. A customer who leaves the original network from $i$ at the time $s$ is an arrival from outside into $i$ at the time $T - s$ in the reversed network. Now argue as for @thm:ctq-burke.
3. The solution of the traffic equations is $\gamma (40, 10, 8)$. The loads of an agent are $\frac23 \gamma$, $\frac23 \gamma$ and $\frac12 \gamma$, so the condition is $0 < \gamma < \frac32$. Stations $1$ and $2$ reach their limits at the same time.
:::

::: solution exr:ctq-agents
1. The offered load is $a = 100 \cdot \frac{3}{60} = 5$. The function `ErlangC` gives $C(6, 5) \approx 0.5875$, $C(7, 5) \approx 0.3241$ and $C(8, 5) \approx 0.1673$. So eight agents are enough.
2. The function `CallCentre` ran each desk for $2 \cdot 10^5$ mean service times, with about a million calls. For $c = 8$ and seed $8$ the fraction of callers who wait was $0.1663$, and for $c = 7$ and seed $7$ it was $0.3241$.
:::

::: solution exr:ctq-lean-semigroup
The two matrices $sQ$ and $tQ$ are multiples of the same matrix, so they commute.

```lean
import Mathlib.Analysis.Normed.Algebra.MatrixExponential

example {n : Type*} [Fintype n] [DecidableEq n] (Q : Matrix n n ℝ) (s t : ℝ) :
    NormedSpace.exp ((s + t) • Q) = NormedSpace.exp (s • Q) * NormedSpace.exp (t • Q) := by
  rw [add_smul]
  exact Matrix.exp_add_of_commute _ _ (((Commute.refl Q).smul_left s).smul_right t)
```
:::
