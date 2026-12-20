---
title: Solutions
---

## Check yourself

::: answer chk:mkv-kernels
1. $Pf(x) = \frac{x^2}{4} + 1$, so $P^2 f(x) = \frac14 \big(\frac{x^2}{4} + 1\big) + 1 = \frac{x^2}{16} + \frac54$. Also $P^2(x, \cdot) = \mathcal{N}(\frac{x}{4}, \frac54)$, whose second moment is $\frac{x^2}{16} + \frac54$.
2. $(\pi P)(1) = \frac14 \cdot 0.5 + \frac12 \cdot 0.25 = \frac14$, $(\pi P)(2) = 0.5 \, (\frac14 + \frac12 + \frac14) = \frac12$, and $(\pi P)(3) = \frac14$ by symmetry.
3. Each $\delta_{2x}$ is a probability, and $x \mapsto \delta_{2x}(B) = \mathbf{1}_B(2x)$ is measurable since $x \mapsto 2x$ is. The chain is the sequence $X_n = 2^n X_0$, with no randomness after the start.
:::

::: answer chk:mkv-canonical
1. $\mathbb{P}(X_0 \in B_0, X_1 \in B_1, X_2 \in B_2) = \sum_{x_0 \in B_0} \sum_{x_1 \in B_1} \sum_{x_2 \in B_2} \mu(x_0) P(x_0, x_1) P(x_1, x_2)$.
2. $C = \{\omega : \omega_k \in B \text{ for some } k \ge 0\} = \bigcup_k \{X_k \in B\}$, since $X_k \circ \theta_5 = X_{k+5}$.
3. Each $\nu_{n+1}$ gives the mass $1$ to $S^{n+1}$, so the limit law gives the mass $1$ to each set $\{x_n \in S\}$. The set $S^{\mathbb{N}}$ is the countable intersection of these sets.
:::

::: answer chk:mkv-strong-markov
1. $\{\tau + 1 = n\} = \{\tau = n - 1\} \in \mathcal{F}_{n-1} \subseteq \mathcal{F}_n$, so $\tau + 1$ is a stopping time. In general $\tau - 1$ is not: $\{\tau - 1 = n\} = \{\tau = n + 1\}$ needs $X_{n+1}$. For the first visit to $3$, it is the event that the walk is at $2$ at the time $n$ and steps up next.
2. The walk starts below $3$ and moves by $\pm 1$, so it first reaches $3$ by a step up from $2$. After $\tau$ the walk starts afresh, so its next step is up with the probability $0.6$.
3. $\frac12 \big(\frac{i-1}{6} + \frac{i+1}{6}\big) = \frac{i}{6}$. The walk reaches $\{0, 6\}$ almost surely, so @prop:mkv-harmonic-hitting gives $\mathbb{P}_2(\text{reach } 6 \text{ before } 0) = \frac13$.
:::

::: answer chk:mkv-poisson
1. $\mathbb{P}(T_1 > t) = \mathbb{P}(G_1 > t) = e^{-\lambda t}$, and $\mathbb{P}(N_t = 0) = e^{-\lambda t}$. They agree, since $\{T_1 > t\} = \{N_t = 0\}$.
2. $\mathbb{E}[N_t N_s] = \mathbb{E}[N_s^2] + \mathbb{E}[N_s] \, \mathbb{E}[N_t - N_s] = \lambda s + \lambda^2 s^2 + \lambda s \cdot \lambda (t - s) = \lambda s + \lambda^2 s t$.
3. By @prop:mkv-order-statistics, given $N_1 = 1$ the time $T_1$ is uniform on $[0, 1]$. Given $N_1 = 2$, $T_1$ is the smaller of two independent uniform points, with $\mathbb{E}[T_1] = \int_0^1 (1 - u)^2 \, du = \frac13$.
:::

::: answer chk:mkv-poisson-operations
1. By @thm:mkv-thinning the long calls form a Poisson process of rate $1$ per hour. The probability of none in two hours is $e^{-2} \approx 0.135$.
2. $\mathbb{P}(N^1_1 = k \mid N_1 = 5) = \mathbb{P}(N^1_1 = k) \mathbb{P}(N^2_1 = 5 - k) / \mathbb{P}(N_1 = 5) = \binom{5}{k} r^k (1 - r)^{5-k}$ with $r = \lambda_1 / (\lambda_1 + \lambda_2)$. So it is $\operatorname{Bin}(5, r)$.
3. Use part 1 of @prop:mkv-inspection. With the probability $e^{-\lambda t}$ the age is $t$, and then $L_t > x$ means $R_t > x - t$. Otherwise the age $a < t$ has the density $\lambda e^{-\lambda a}$. So
$$ \mathbb{P}(L_t > x) = e^{-\lambda t} e^{-\lambda (x - t)} + \int_0^t \lambda e^{-\lambda a} e^{-\lambda (x - a)} \, da = (1 + \lambda t) e^{-\lambda x} . $$
This is less than $(1 + \lambda x) e^{-\lambda x}$ for $x > t$, because the age is at most $t$.
:::

::: answer chk:mkv-continuous-time
1. The rates out are $q = (3, 2, 3)$. The rows of the jump matrix are $(0, \frac23, \frac13)$, $(\frac12, 0, \frac12)$ and $(\frac13, \frac23, 0)$. The mean holding times are $\frac13$, $\frac12$ and $\frac13$.
2. $\mathbb{P}_1(X_t = 2) = \frac12 + e^{-4t} (0 - \frac12) = \frac12 - \frac12 e^{-4t}$. At $t = 0.5$ this is $\frac12 - \frac12 e^{-2} = 0.4323$.
3. For each $y$, $\sum_{x \ne y} \pi(x) q(x) \Pi(x, y) = \sum_{x \ne y} \pi(x) q(x, y) = \pi(y) q(y)$, by the column $y$ of $\pi Q = 0$. So $\tilde\pi$ is stationary for the jump matrix. Here $\pi(x) q(x) = (\frac34, 1, \frac34)$ and $\tilde\pi = (0.3, 0.4, 0.3)$, so $0.4$ of the jumps go to form $2$. Each visit to form $2$ lasts $\frac12$ on average against $\frac13$ for the others, so fewer visits give it half the time.
:::

::: answer chk:mkv-queue
1. $\sum_{k \ge 3} \frac13 (\frac23)^k = (\frac23)^3 = \frac{8}{27} \approx 0.296$.
2. $L = \rho / (1 - \rho)$ and $W = 1 / (\mu - \lambda)$ both tend to $\infty$. For $\rho = 0.9$, $L = 9$, and for $\rho = 0.99$, $L = 99$.
3. By @prop:mkv-little, $W = L / \lambda = 10 / 40$ hours, that is $15$ minutes.
:::

## Exercises

::: solution exr:mkv-ar1-square
1. Induction gives $P^n f(x) = a^{2n} x^2 + 1 + a^2 + \cdots + a^{2(n-1)}$, which is $a^{2n} x^2 + \frac{1 - a^{2n}}{1 - a^2}$ for $a^2 \ne 1$ and $x^2 + n$ for $a^2 = 1$. This is the squared mean plus the variance of $P^n(x, \cdot) = \mathcal{N}(a^n x, \frac{1 - a^{2n}}{1 - a^2})$.
2. With $\mathbb{E}[\varepsilon^2] = 1$, $\mathbb{E}[\varepsilon^4] = 3$ and the odd moments $0$, $Pg(x) = \mathbb{E}[(ax + \varepsilon)^4] = a^4 x^4 + 6 a^2 x^2 + 3$.
:::

::: solution exr:mkv-no-arrival
1. $N_{s+t} - N_s \sim \operatorname{Poisson}(\lambda t)$, so the probability is $e^{-\lambda t}$.
2. With $u = \lambda t$, $\mathbb{P}(N_t \ge 2) = 1 - e^{-u}(1 + u)$. This function of $u$ is $0$ at $u = 0$ and has the derivative $u e^{-u} \le u$, so it is at most $u^2 / 2$. Then $\mathbb{P}(N_t \ge 2) / t \le \lambda^2 t / 2 \to 0$.
:::

::: solution exr:mkv-order-mean
By @prop:mkv-order-statistics, $T_k$ is the $k$-th smallest of $n$ independent uniform points of $[0, t]$. The points cut $[0, t]$ into $n + 1$ spacings $D_1, \ldots, D_{n+1}$ with the sum $t$. The density $n! / t^n$ on the simplex is unchanged by each permutation of the spacings, which is an affine map of $(D_1, \ldots, D_n)$ with determinant $\pm 1$ that maps the simplex to itself. So the spacings have one law, each has the mean $t / (n + 1)$, and $\mathbb{E}[T_k] = \mathbb{E}[D_1 + \cdots + D_k] = k t / (n + 1)$.
:::

::: solution exr:mkv-two-state-q
$$ Q = \begin{pmatrix} -\alpha & \alpha \\ \beta & -\beta \end{pmatrix} , \qquad \Pi = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} . $$
The equation $\pi Q = 0$ reads $\alpha \pi(0) = \beta \pi(1)$, so $\pi = \big(\frac{\beta}{\alpha + \beta}, \frac{\alpha}{\alpha + \beta}\big)$.
:::

::: solution exr:mkv-ar1-stationary
1. The characteristic function of $P^n(x, \cdot)$ is $\exp\big(i s a^n x - \frac{s^2}{2} \frac{1 - a^{2n}}{1 - a^2}\big)$. It tends to $\exp\big(-\frac{s^2}{2(1 - a^2)}\big)$, the characteristic function of $\pi$, for each $s$. So $P^n(x, \cdot) \Rightarrow \pi$ by @thm:chf-levy-continuity.
2. Let $\nu$ be stationary, so $\nu = \nu P^n$. For bounded continuous $h$, $\int h \, d\nu = \int P^n h(x) \, \nu(dx)$. By part 1, $P^n h(x) \to \int h \, d\pi$ for each $x$, and $\lvert P^n h \rvert \le \sup \lvert h \rvert$. Dominated convergence gives $\int h \, d\nu = \int h \, d\pi$ for all bounded continuous $h$, so $\nu = \pi$.
3. For $a = 1$, $P^n(x, \cdot) = \mathcal{N}(x, n)$ and $P^n(x, [-K, K]) \le K / \sqrt{n}$, since the density of $\mathcal{N}(x, n)$ is at most $1 / (2 \sqrt{n})$. A stationary $\nu$ would have $\nu([-K, K]) = \int P^n(x, [-K, K]) \, \nu(dx) \le K / \sqrt{n}$ for each $n$, so $\nu([-K, K]) = 0$ for each $K$ and $\nu(\mathbb{R}) = 0$.
:::

::: solution exr:mkv-superposition-race
Let $S \sim \operatorname{Exp}(\lambda_2)$ be the first arrival of $N^2$. It is independent of $N^1$, and $K = N^1_S$. So
$$ \mathbb{P}(K = k) = \int_0^\infty \lambda_2 e^{-\lambda_2 s} e^{-\lambda_1 s} \frac{(\lambda_1 s)^k}{k!} \, ds = \frac{\lambda_2 \lambda_1^k}{(\lambda_1 + \lambda_2)^{k+1}} = r^k (1 - r) , $$
by $\int_0^\infty s^k e^{-cs} \, ds = k! / c^{k+1}$.
:::

::: solution exr:mkv-two-state-exp
A direct product gives $Q^2 = (\alpha + \beta) \begin{pmatrix} \alpha & -\alpha \\ -\beta & \beta \end{pmatrix} = -(\alpha + \beta) Q$. With $c = \alpha + \beta$, $Q^k = (-c)^{k-1} Q$ for $k \ge 1$, so
$$ e^{tQ} = I + \sum_{k \ge 1} \frac{t^k (-c)^{k-1}}{k!} Q = I + \frac{1 - e^{-ct}}{c} Q . $$
So $P_{00}(t) = 1 - \alpha \frac{1 - e^{-ct}}{c} = \frac{\beta + \alpha e^{-(\alpha + \beta) t}}{\alpha + \beta}$, which tends to $\pi(0) = \beta / (\alpha + \beta)$.
:::

::: solution exr:mkv-mm1-line
The number who wait is $(Q - 1)^+$, so $L_q = L - \mathbb{P}(Q \ge 1) = \frac{\rho}{1 - \rho} - \rho = \frac{\rho^2}{1 - \rho}$. The time in the system is the wait plus a service of the mean $1 / \mu$, so $W_q = \frac{1}{\mu - \lambda} - \frac{1}{\mu} = \frac{\lambda}{\mu (\mu - \lambda)}$. Then $\lambda W_q = \frac{\lambda^2}{\mu (\mu - \lambda)} = \frac{\rho^2}{1 - \rho} = L_q$, which is Little's law for the line. For $\lambda = 2$ and $\mu = 3$, $L_q = \frac43$ and $W_q = \frac23$.
:::

::: solution exr:mkv-expected-exit
Let $H = H_A$. For $k < H$, $(Pg - g)(X_k) = -1$, so the martingale of @prop:mkv-chain-martingale stopped at $H$ is $g(X_{n \wedge H}) - g(i) + n \wedge H$. A stopped martingale is a martingale (@thm:mart-transform), so $\mathbb{E}_i[n \wedge H] = g(i) - \mathbb{E}_i[g(X_{n \wedge H})] \le 2 \sup \lvert g \rvert$. By monotone convergence $\mathbb{E}_i[H] < \infty$, so $H < \infty$ almost surely. Then $g(X_{n \wedge H}) \to g(X_H) = 0$ boundedly, and $g(i) = \mathbb{E}_i[H]$.

The equation is $0.4 \, g(i+1) + 0.6 \, g(i-1) - g(i) = -1$. A particular solution is $5i$, since $q - p = 0.2$, and the solutions of the equation with $0$ in place of $-1$ are $A + B \cdot 1.5^i$. The boundary values give
$$ g(i) = 5i - 30 \, \frac{1.5^i - 1}{1.5^6 - 1} = 5 \big(i - 6 f(i)\big) , $$
with $f$ the probability of reaching $6$ first. So $g(3) = 15 - 30 \cdot \frac{8}{35} = \frac{57}{7} \approx 8.14$.
:::

::: solution exr:mkv-inspection-limit
1. By part 3 of @prop:mkv-inspection, $\mathbb{P}(L_t \le x) = \int_0^x \lambda^2 y e^{-\lambda y} \, dy$ as soon as $t \ge x$. So the distribution functions converge at each $x$, and @prop:wconv-cdf gives the convergence in law.
2. $\int_0^\infty y g(y) \, dy = 1 / \lambda$, and $x g(x) \lambda = \lambda^2 x e^{-\lambda x}$. Over a long stretch of time, the gaps of length near $x$ cover a part of the time proportional to their number times $x$. A fixed time far out falls in such a gap with a probability proportional to $x g(x)$. This is the size bias of the gap that covers a fixed time.
:::

::: solution exr:mkv-restart-route
For $n \ge 0$ let $A_n = A \cap \{\tau = n, X_n = y\}$. Since $A \in \mathcal{F}_\tau$, the event $A \cap \{\tau = n\}$ depends only on $X_0, \ldots, X_n$, and so does $A_n$, with $A_n \subseteq \{X_n = y\}$. If $\mathbb{P}(A_n) > 0$, P1, @prop:markov-restart gives
$$ \mathbb{P}(A_n, X_{n+i} = z_i \text{ for } 1 \le i \le m) = \mathbb{P}(A_n) \, \mathbb{P}_y(X_i = z_i \text{ for } 1 \le i \le m) , $$
and both sides are $0$ if $\mathbb{P}(A_n) = 0$. On $A_n$, $X_{\tau + i} = X_{n+i}$. Sum over $n$: the events $A_n$ are disjoint with the union $A \cap \{\tau < \infty, X_\tau = y\}$. The argument uses only that $\tau$ is a stopping time, so it covers $H_B$.
:::

::: solution exr:mkv-grid-route
1. The increments over the intervals $(t_{i-1}, t_i]$ count the successes in disjoint sets of slots, so they are independent with the laws $\operatorname{Bin}(n_i, \lambda / m)$. Here $n_i$ is the number of slots inside $(t_{i-1}, t_i]$, with $\lvert n_i - m (t_i - t_{i-1}) \rvert \le 1$, so $n_i \lambda / m \to \lambda (t_i - t_{i-1})$. P1, @thm:poisson-limit gives the limit of each factor of the joint probability function, and the limit is a product of Poisson laws.
2. The gaps $G^{(m)}_1, G^{(m)}_2, \ldots$ between the slot numbers of the successes are independent and geometric with the parameter $\lambda / m$, and $\mathbb{P}(G^{(m)}_1 / m > x) = (1 - \lambda / m)^{\lfloor m x \rfloor} \to e^{-\lambda x}$. So $G^{(m)}_1 / m \Rightarrow E$ with $E \sim \operatorname{Exp}(\lambda)$ (@prop:wconv-cdf), and the characteristic functions converge. For $s \in \mathbb{R}^K$, the characteristic function of $\sum_j s_j G^{(m)}_j / m$ is the product of those of the terms, so it tends to that of $\sum_j s_j E_j$ with $E_1, \ldots, E_K$ independent copies of $E$. By @thm:chf-levy-continuity and @thm:chf-cramer-wold, $(G^{(m)}_j / m)_{j \le K}$ converges in law to $(E_j)_{j \le K}$. The partial sums are a continuous map, so @thm:wconv-mapping gives the claim.
3. Fix $n_1, \ldots, n_k \ge 0$, let $s_i = n_1 + \cdots + n_i$ and $K = s_k + 1$. The event that the increments equal $n_1, \ldots, n_k$ is $\{T_{s_i} \le t_i < T_{s_i + 1} \text{ for each } i\}$, with $T_0 = 0$, for $N$ and in the same way for $N^{(m)}$. It is $\{(T_1, \ldots, T_K) \in D\}$ for a set $D$ whose boundary lies in the union of the sets $\{T_j = t_i\}$. These have the probability $0$, since $T_j$ has a density. By @thm:wconv-portmanteau and part 2 the probability for $N^{(m)}$ tends to the probability for $N$. By part 1 it also tends to the product of the Poisson probabilities. This proves parts 2 and 3.
:::

::: solution exr:mkv-colouring
Fix $0 = t_0 < \cdots < t_k$, let $\Delta_j = t_j - t_{j-1}$, and let $a_{jc} \ge 0$ with $n_j = \sum_c a_{jc}$. Given the counts $n_j$ of $N$ in the intervals, the colours of the points in interval $j$ form a block of the independent colours. So the counts of the colours there are multinomial, independently over $j$. Thus the probability that interval $j$ holds $a_{jc}$ points of colour $c$ for each $j$ and $c$ is
$$ \prod_{j=1}^{k} e^{-\lambda \Delta_j} \frac{(\lambda \Delta_j)^{n_j}}{n_j!} \cdot \frac{n_j!}{\prod_c a_{jc}!} \prod_c p_c^{a_{jc}} = \prod_{j=1}^{k} \prod_{c=1}^{m} e^{-p_c \lambda \Delta_j} \frac{(p_c \lambda \Delta_j)^{a_{jc}}}{a_{jc}!} , $$
since $\sum_c p_c = 1$. So the $mk$ increments are independent and Poisson with the means $p_c \lambda \Delta_j$. Each colour process counts a part of the points of $N$, so it satisfies part 1 of @def:mkv-poisson-process. The finite-dimensional laws of the $m$ processes are products, so the processes are independent.
:::

::: solution exr:mkv-finite-queue
1. Sum the columns $y \in C$ of $\pi Q = 0$: $\sum_{y \in C} \sum_x \pi(x) q(x, y) = 0$. For $x \in C$, the rows sum to $0$, so $\sum_{y \in C} q(x, y) = -\sum_{y \notin C} q(x, y)$. The sum becomes $-\sum_{x \in C, y \notin C} \pi(x) q(x, y) + \sum_{x \notin C, y \in C} \pi(x) q(x, y) = 0$. For a birth and death chain and $C = \{0, \ldots, k\}$, only the rates $q(k, k+1) = \lambda_k$ and $q(k+1, k) = \mu_{k+1}$ cross the cut, which gives @eq:mkv-detailed-balance. The converse is the last step of the proof of @prop:mkv-birth-death-stationary.
2. Here $\lambda_k = \lambda$ for $k < N$, $\lambda_N = 0$ and $\mu_k = \mu$. So $\pi_N(k) = \rho^k (1 - \rho) / (1 - \rho^{N+1})$ for $\rho \ne 1$. An arrival is turned away when the queue holds $N$. The arrivals come at the rate $\lambda$ whatever the state, so in the stationary regime an arrival finds $N$ with the probability $\pi_N(N) = \rho^N (1 - \rho) / (1 - \rho^{N+1})$. For $\rho < 1$, $\pi_N(k) \to (1 - \rho) \rho^k$, the law of @thm:mkv-mm1. For $\lambda = \mu$ the law is uniform on $\{0, \ldots, N\}$.
:::

::: solution exr:mkv-erlang1909
Erlang assumes that the calls come independently of each other, spread evenly over time, with a fixed mean number per unit time. He finds that the number of calls in an interval of a fixed length has a Poisson law, with the mean proportional to the length. In our terms, the calls form a Poisson process: the count in an interval of length $t$ is $\operatorname{Poisson}(\lambda t)$, by part 3 of @def:mkv-poisson-process, and counts in disjoint intervals are independent, by part 2. @thm:mkv-poisson-increments shows that exponential gaps between the calls give the same model.
:::

::: solution exr:mkv-kolmogorov1931
Kolmogorov starts from transition probabilities $P(s, x; t, A)$ that satisfy the Chapman-Kolmogorov equation for $s < u < t$. For finitely many states he assumes that the transition probabilities over short times have derivatives, the rates of passage from one state to another. Under these conditions he derives two systems of equations, one in the later time and one in the earlier time. For rates that do not depend on the time, these are $P'(t) = P(t) Q$ and $P'(t) = Q P(t)$ of @prop:mkv-forward-backward. For states in $\mathbb{R}$ he assumes that the first two moments of small displacements behave linearly in the time, and he finds the equations of diffusion.
:::

::: solution exr:mkv-gillespie-compute
1. With seed $s = 1, \ldots, 5$ and $T = 10^4$ the fractions are $(0.2485, 0.4988, 0.2527)$, $(0.2487, 0.4998, 0.2515)$, $(0.2509, 0.4987, 0.2504)$, $(0.2486, 0.5011, 0.2503)$ and $(0.2541, 0.4936, 0.2523)$. The largest error is $0.0064$.
2. The runs make $2.5068$, $2.5099$, $2.5213$, $2.5342$ and $2.5402$ jumps per unit time, against $\sum_x \pi(x) q(x) = \frac34 + 1 + \frac34 = 2.5$.
3. With seed $1$ the largest errors are $0.0391$, $0.0144$, $0.0027$ and $0.0018$ for $T = 10^2$, $10^3$, $10^4$ and $10^5$. They fall roughly like $1 / \sqrt{T}$, the rate that the central limit theorem suggests for time averages.
:::

::: solution exr:mkv-lean-poisson-sum
Apply the Mathlib theorem, and evaluate the law of the sum at $\{k\}$ with `HasLaw.measureReal_eq` and `poissonMeasure_real_singleton`.

```lean
open MeasureTheory ProbabilityTheory Real
open scoped NNReal Nat

example {Ω : Type*} [MeasurableSpace Ω] {P : Measure Ω} {X Y : Ω → ℕ}
    (hXY : IndepFun X Y P) (hX : HasLaw X Po(2) P) (hY : HasLaw Y Po(3) P) (k : ℕ) :
    P.real {ω | X ω + Y ω = k} = exp (-5) * 5 ^ k / k ! := by
  have h := hXY.hasLaw_add_poissonMeasure hX hY
  have e := h.measureReal_eq (p := fun n => n = k) (measurableSet_singleton k)
  simp only [Pi.add_apply] at e
  rw [e, Set.ofPred_eq_eq_singleton, poissonMeasure_real_singleton]
  norm_num
```
:::
