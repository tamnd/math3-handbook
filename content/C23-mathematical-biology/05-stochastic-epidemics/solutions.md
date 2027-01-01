---
title: Solutions
---

## Check yourself

::: answer chk:epst-opening
1. The first person meets susceptible people at the rate 2 and recovers at the rate 1. Of two independent exponential times, the one of rate 1 comes first with the probability $1/(1 + 2)$. For the fixed time 1 the answer is the probability of no contact in a time 1 at the rate 2, which is $e^{-2} = 0.1353$.
2. $(0.5088 - 0.5)/0.005 = 1.76$.
3. By part 3 of @thm:epst-threshold, a major outbreak has $T/n$ near $z$. But a large run has a spread of about 29 (@eq:epst-clt-variance with $\mu = 0$, a case that this chapter does not prove), so the mean of $4\,912$ runs has a standard error of about $0.4$. The theorem gives no bound on the bias for a finite $n$.
:::

::: answer chk:epst-sellke
1. We need $0.25 (4.5 + I_5) \ge 1.60$, that is $I_5 \ge 1.9$.
2. The function $A_k$ is continuous and does not decrease, and $A_k(t_k) = A_{k-1}(t_k) = Q_{(k)}$. The thresholds are distinct, so $A_k$ reaches $Q_{(k+1)} > Q_{(k)}$ only after $t_k$.
3. The rule of @cor:epst-final-index compares $Q_{(k+1)}$ with $(\lambda/n) W_{k+m}$, and the change leaves each product unchanged. So $T'$ is the same for each outcome, and the corollary gives the law of $T$.
:::

::: answer chk:epst-exact-law
1. Here $\theta_0 = \lambda$ and $\theta_1 = 0$, so the rows say $P_0/\varphi(\lambda) = 1$ and $P_0 + P_1 = 1$. The infected person meets the one susceptible person at the rate $\lambda/1$. Given $I$, no contact happens with the probability $e^{-\lambda I}$, and its mean is $\varphi(\lambda)$.
2. $Q_{(\ell+1)} = \infty > c W_{\ell+m}$, so $k = \ell$ is in the set of the minimum. The proof uses optional stopping for bounded stopping times, since $M_k$ is not bounded: the factor $\varphi(\theta)^{-k}$ grows.
3. All thresholds and infectious times of the construction are independent. $T_{\mathcal S}$ and $A_{\mathcal S}$ are functions of the thresholds in $\mathcal S$ and of the $I_j$ only.
:::

::: answer chk:epst-threshold
1. $q = 1/3$, so the probability is $1 - q^2 = 8/9$.
2. $n Q^n_{(j)} = \sum_{i \le j} E_i \, n/(n - i + 1)$, and each factor $n/(n - i + 1)$ is at least 1. So if $\Gamma_{k+1} > \lambda W_{k+m}$, then also $n Q^n_{(k+1)} > \lambda W_{k+m}$. Hence $T_n \le T_\infty$ for each $n$ and each outcome: on this space the epidemic is never larger than its branching process.
3. For $\varepsilon > z$ the event $T_n \le \varepsilon n$ contains the major outbreaks, and $|T_n/n - z| < \varepsilon$ contains $T_n = 0$. Both probabilities then tend to 1.
:::

::: answer chk:epst-final-size-clt
1. Let $\varepsilon = R_0 - 1$. By @exr:sirm-near-one, $z \to 0$ and $\varepsilon/z \to 1/2$. Then $1 - R_0 \rho = R_0 z - \varepsilon = z (R_0 - \varepsilon/z)$ behaves like $z/2$. So $\sigma^2 \ge \rho z/(1 - R_0 \rho)^2$ behaves like $4/z \to \infty$. The cause is the factor $(1 - R_0 \rho)^{-2}$: the slope $h'(z)$ at the root tends to 0.
2. The rule does not stop at $T - 1$, so the $T$ smallest thresholds are at most $a_{T-1}$.
3. $\sigma^2 = (0.19653 \cdot 0.80347 + 4 \cdot 0.19653^2 \cdot 0.81347 \cdot 0.5)/0.60694^2 = 0.59924$, so the standard deviation is $\sqrt{10\,000 \, \sigma^2} = 77.41$.
:::

::: answer chk:epst-kurtz
1. $d = 1$, $E_n = \{0, \dots, n\}$, $L = \{1, -1\}$, $\beta_1(x) = \lambda x (1 - x)$, $\beta_{-1}(x) = x$ and $b(x) = \lambda x (1 - x) - x$.
2. The lemma needs a finite set of states, and its bound uses the largest rate on this set. The set $E_n$ may be infinite, and the bounds on the rates and the Lipschitz constant hold only on $K$.
3. With $\Delta_n(0) = 0$ and $\Lambda_n = 0$ the bound on $E \sup \Delta_n^2$ falls by the factor 100. As $E \sup \Delta_n \le (E \sup \Delta_n^2)^{1/2}$, the bound on $E \sup \Delta_n$ falls by the factor 10.
:::

::: answer chk:epst-sis
1. For $n = 2$ the sum is $1 + \lambda/4$. From 1, an infection comes at the rate $\lambda/2$ and a recovery at the rate 1. From 2 the chain returns to 1 after a mean time $1/2$. So $E_1 = 1/(1 + \lambda/2) + p (1/2 + E_1)$ with $p = \lambda/(2 + \lambda)$, and $E_1 = 1 + \lambda/4$.
2. The sum of $n$ terms is at most $n$ times its largest term. The factor adds $(\ln n)/n \to 0$ to $\frac1n \ln E_1 \tau_n$.
3. $\kappa(2) = \ln 2 - 1/2 = 0.19315$. The mean time gains the factor 10 for about $\ln 10/\kappa(2) = 11.9$, so about 12 more persons.
:::

## Exercises

::: solution exr:epst-nobody
The row $\ell = 0$ of @eq:epst-final-law gives $P_0 = \varphi(\lambda)^m$ with $\lambda = 2$. The exponential law gives $1/3$ and $1/9$, the constant law $e^{-2} = 0.1353$ and $e^{-4} = 0.0183$, and the gamma law $1/4$ and $1/16$. Each first person meets each of the $n$ persons at the rate $\lambda/n$, so at the total rate $\lambda$, whatever $n$ is.
:::

::: solution exr:epst-q-three
For the exponential law the equation is $1/(1 + 3(1 - s)) = s$, that is $3 s^2 - 4 s + 1 = (s - 1)(3 s - 1) = 0$, so $q = 1/3$. For the constant law the iteration increases to $q = 0.059520$, and $1 - q = 0.940480$ is the root of $1 - z = e^{-3 z}$, as part 2 of @cor:epst-extinction says. A major outbreak has the probability $2/3$ or $0.9405$.
:::

::: solution exr:epst-sellke-rule
1. Here $\lambda/n = 0.4$, and $W_1, \dots, W_5 = 1.0, 1.5, 2.25, 4.25, 4.5$. The pressures $0.4 W_{k+1}$ are $0.4$, $0.6$, $0.9$, $1.7$ and $1.8$. The thresholds $0.3$, $0.5$, $0.8$, $1.6$ lie below them, and $2.5 > 1.8$. So $T = 4$, and the person with the threshold $2.5$ escapes.
2. Now $W_4 = 2.75$ and $0.4 W_4 = 1.1 < 1.6$. So $T = 3$, and the thresholds $1.6$ and $2.5$ escape.
:::

::: solution exr:epst-seir-rates
$d = 3$, $L = \{(-1, 1, 0), (0, -1, 1), (0, 0, -1)\}$, $E_n = \{ (S, E, I) \in \mathbb{Z}^3 : S, E, I \ge 0, \ S + E + I \le n + m \}$, and $\beta_{(-1,1,0)} = \lambda s i$, $\beta_{(0,-1,1)} = \alpha e$, $\beta_{(0,0,-1)} = \gamma i$. The drift is $b = (-\lambda s i, \ \lambda s i - \alpha e, \ \alpha e - \gamma i)$. Part 2 applies with $D = \{ s, e, i \ge 0, \ s + e + i \le 2 \}$ for $n \ge m$: there the total rate is at most $\lambda + 2\alpha + 2\gamma$, the polynomial $b$ is Lipschitz, and $\Lambda_n = 0$.
:::

::: solution exr:epst-p0-p1
1. The row $\ell = 0$ is $P_0/\varphi_0^m = 1$. The row $\ell = 1$ is $n P_0/\varphi_1^m + P_1/\varphi_1^{m+1} = n$, so $P_1 = \varphi_1^{m+1} (n - n \varphi_0^m/\varphi_1^m) = n \varphi_1 (\varphi_1^m - \varphi_0^m)$.
2. $n = 2$, $m = 1$, $\varphi_1 = \varphi(1) = 1/2$ and $\varphi_0 = 1/3$ give $2 \cdot \frac12 (\frac12 - \frac13) = \frac16$.
3. For $\theta > 0$, dominated convergence gives $\varphi'(\theta) = -E[I e^{-\theta I}]$, since $x e^{-\theta x} \le 1/(e \theta)$. So $n(\varphi(\lambda - \lambda/n) - \varphi(\lambda)) \to -\lambda \varphi'(\lambda)$, and $\varphi_1 \to \varphi(\lambda)$. Also $P(\xi = 1) = E[\lambda I e^{-\lambda I}] = -\lambda \varphi'(\lambda)$ and $P(\xi = 0) = \varphi(\lambda)$. By part 1 of @thm:epst-threshold, $P_1 \to P(N = 2)$, and $N = 2$ means that the ancestor has one child and the child has none.
:::

::: solution exr:epst-household-list
From $(2, 1)$ the rates are 2 for an infection and 1 for a removal. So $(2, 0)$ comes with the probability $1/3$, and then $T = 0$. Otherwise the chain goes to $(1, 2)$, with the rates 2 and 2. From there it goes to $(0, 3)$ or to $(1, 1)$, with the probability $1/2$ each. From $(1, 1)$, with the rates 1 and 1, it goes to $(0, 2)$ or to $(1, 0)$. Once $S = 0$, no infection follows. So $P_0 = 1/3$, $P_1 = \frac23 \cdot \frac12 \cdot \frac12 = \frac16$ and $P_2 = \frac23 \cdot \frac12 + \frac16 = \frac12$.
:::

::: solution exr:epst-reed-frost
1. By @def:epst-standard, $\tau_i$ is finite exactly when some path from a first person has all its numbers $w$ finite.
2. $w(j, i) < \infty$ exactly when $E_{j,i} < c$. The $E_{j,i}$ are independent and exponential of rate $\lambda/n$, so the arrows are independent, each with the probability $p$. In the Reed-Frost model, draw the coins of all ordered pairs at the start. An infective person $j$ uses its coins only once, in its own generation, so the infected persons are those that a path of arrows reaches. The two sets of arrows have the same law, so the two final sizes have the same law.
3. With the coins drawn at the start, induction over $g$ shows that the generation $g$ is the layer $g$.
4. Let $c = 1$ and $m = 1$, with the first person 0. Let $E_{0,A} = 0.1$, $E_{0,i} = 0.8$ and $E_{A,i} = 0.3$. Then $A$ and $i$ are in the layer 1. But $i$ is infected at $\min(0.8, \ 0.1 + 0.3) = 0.4$, by $A$. So in time, $i$ belongs to the second generation of infections.
:::

::: solution exr:epst-latent
Part 1 of @exr:epst-reed-frost holds without change: $T$ is the number of persons $i \le n$ that a path of arrows reaches from the first persons. Given all pairs $(\Lambda^{(j)}, I^{(j)})$, the arrow $j \to i$ is present when $\Pi_{j,i}$ has a point in an interval of the length $I^{(j)}$. The processes are independent, so the arrows are independent given the pairs, with the probabilities $1 - e^{-\lambda I^{(j)}/n}$. These are the probabilities without latent times. So the graph of arrows, and hence $T$, has the same law in both models.
:::

::: solution exr:epst-monotone
Use the same $Q_{(k)}$ and $I_j$ for $\lambda$ and $\lambda'$. For $k < T(\lambda)$ we have $Q_{(k+1)} \le (\lambda/n) W_{k+m} \le (\lambda'/n) W_{k+m}$, so the rule for $\lambda'$ does not stop before $T(\lambda)$. Thus $T(\lambda) \le T(\lambda')$ for each outcome, and the inequality for the laws follows.
:::

::: solution exr:epst-float
The test `TestFloatFails` of the package finds the first failure at $n = 60$. The sum still passes, but the smallest number is $-0.00159$. Another order of the operations rounds in another way and gives another wrong number. For $n = 40$ all numbers pass. The exact fractions for $n = 60$ add up to 1 and are all positive. So the failure comes from the cancellation of large terms, not from the system.
:::

::: solution exr:epst-travellers
The probability is $q^5$. For the exponential law $q = 2/3$ and $q^5 = 0.1317$. For the constant law $q = 1 - z$ with $1 - z = e^{-1.5 z}$, which gives $z = 0.582812$, $q = 0.417188$ and $q^5 = 0.01264$. The condition $q^m < 0.01$ means $m > \ln 100/\ln(1/q)$, that is $m > 11.36$ or $m \ge 12$ for the exponential law, and $m > 5.27$ or $m \ge 6$ for the constant law.
:::

::: solution exr:epst-variance-limit
1. Let $h_\mu(x) = 1 - e^{-R_0 (x + \mu)} - x$, with the root $z(\mu)$. The function $h_0$ changes its sign at $z_0$, so for small $\mu$ also $h_\mu(z_0 - \delta) > 0 > h_\mu(z_0 + \delta)$, and $z(\mu) \to z_0$. Insert it into @eq:epst-clt-variance with $\lambda^2 \operatorname{Var} I = R_0^2 r^2$. Strict concavity gives $1 - R_0 \rho = -h_0'(z_0) > 0$.
2. Let $\varepsilon = R_0 - 1$. As in the answer to the check of @sec:epst-final-size-clt, $z/(2\varepsilon) \to 1$ and $1 - R_0 \rho$ behaves like $z/2$, while $\rho \to 1$. So the limit of part 1 behaves like $z(1 + r^2)/(z^2/4) = 4(1 + r^2)/z$, that is like $2(1 + r^2)/\varepsilon$. The exponential law has $r^2 = 1$, and the constant law $r^2 = 0$.
3. By @eq:epst-slope, $1 - R_0 \rho \ge h(0)/z \ge 1 - e^{-\mu}$ for $R_0 \ge 1$. The numerator is at most $1 + R_0^2 (1 + \mu) r^2$. So $\sigma^2$ stays bounded for $R_0 \in [1, 2]$. A fixed fraction $\mu$ of first cases starts the epidemic at once, and the growth near the threshold plays no role. The blow-up of part 2 belongs to an epidemic from a few cases.
:::

::: solution exr:epst-critical-mean
1. $P(\xi = j) = \int_0^\infty e^{-x} e^{-x} x^j/j! \, dx = 2^{-j-1}$. A sum $S_j$ of $j$ copies takes the value $k$ in $\binom{k + j - 1}{j - 1}$ ways, each of the probability $2^{-k-j}$. Dwass's formula with $k = j - 1$ gives the law of $N$.
2. $N = \sum_{k \ge 0} Z_k$, and each generation has the mean $E Z_k = R_0^k = 1$. Monotone convergence gives $E N = \infty$.
3. Part 2 of @thm:epst-threshold gives $T_n \Rightarrow N - 1$. For each $K$, $E T_n \ge \sum_{k \le K} k P(T_n = k) \to \sum_{k \le K} k P(N - 1 = k)$. As $K \to \infty$ the right side tends to $\infty$, so $E T_n \to \infty$.
4. The limit is $P(N \le 11) = \sum_{j=1}^{11} \binom{2j-2}{j-1}/(j \, 2^{2j-1}) = 0.8318$. By Stirling's formula $P(N = j)$ behaves like $j^{-3/2}/(2\sqrt\pi)$, so $P(N > K)$ falls only like $K^{-1/2}$. The mean depends on this tail, which reaches further as $n$ grows.
5. For $I = 1$ the offspring law is Poisson with the mean 1, and $N$ has the Borel law of @cor:brp-borel with $m = 1$, $P(N = j) = e^{-j} j^{j-1}/j!$.
:::

::: solution exr:epst-kurtz-competitors
1. $d = 2$, $E_n = \mathbb{Z}^2_{\ge 0}$, $L = \{(\pm 1, 0), (0, \pm 1)\}$, $\beta_{(1,0)} = x$, $\beta_{(-1,0)} = x(x + a y)$, $\beta_{(0,1)} = \rho y$ and $\beta_{(0,-1)} = \rho y (y + b x)$. A death has the rate 0 when its species is absent. The drift is $(x - x(x + a y), \ \rho y - \rho y (y + b x))$.
2. Take $U = \mathbb{R}^2$. The solution exists by @thm:lvco-two-competitors. The drift is a polynomial, the rates are continuous, and they do not depend on $n$, so $\Lambda^K_n = 0$. Part 2 needs one bound $B$ on all of $E_n/n$, but the death rates grow like $x^2$.
3. From $(0, 0)$ all rates are 0. From $(X, Y)$, a sequence of $X + Y$ deaths leads to $(0, 0)$, and each of them has a positive probability in the jump chain. The theorem holds on a fixed interval $[0, t_1]$ and says nothing about later times, as in @pit:epst-sis-forever.
:::

::: solution exr:epst-sis-from-n
$E_n \tau_n = D_1 + \dots + D_n$. The term $j = i$ of $D_i$ is $1/d_i = 1/i$, so $E_n \tau_n \ge H_n$. As $b_k \le \lambda k$, the term $j$ is at most $\lambda^{j-i} \, i (i + 1) \cdots (j - 1)/(i (i + 1) \cdots j) = \lambda^{j-i}/j \le \lambda^{j-i}/i$. So $D_i \le 1/(i (1 - \lambda))$, and the sum gives the upper bound.
:::

::: solution exr:epst-sis-quasi
1. Order the states as $0, 1, \dots, n$. The row of 0 in $Q$ is zero, so every power $Q^k$ has the block $Q_T^k$ on $\{1, \dots, n\}$. By @thm:mkv-matrix-exponential, the transition matrix $e^{tQ}$ has the block $e^{tQ_T}$. As 0 is absorbing, $\tau_n > t$ exactly when $I(t) \ge 1$. So $P_\pi(I(t) = j, \ \tau_n > t) = (\pi e^{tQ_T})_j$. From $\pi Q_T^k = (-\theta)^k \pi$ the series gives $\pi e^{tQ_T} = e^{-\theta t} \pi$.
2. Sum over $j$, and divide.
3. The rows of $Q_T$ for $i \ge 2$ add up to 0, since these states do not jump to 0. The row of 1 adds up to $-d_1 = -1$. So the sum of the entries of $\pi Q_T$ is $-\pi_1$, and it is also $-\theta$. Finally $E_\pi \tau_n = \int_0^\infty e^{-\theta t} \, dt = 1/\pi_1$. Here $\pi_1 > 0$, since $\theta = 0$ would give $P_\pi(\tau_n > t) = 1$ for all $t$, against @prop:epst-sis-exact.
:::

::: solution exr:epst-max-peak
Let $t^*$ be the time of the peak, so $s(t^*) = 1/\lambda$ and $s < 1/\lambda$ after it. As in @ex:epst-sir-kurtz, part 2 of @thm:epst-kurtz gives $\sup_{t \le t_1} \Delta_n(t) \to 0$ in probability for each $t_1$. So $M_n \ge I(t^*)/n \ge i_{\max} - \Delta_n(t^*)$ gives the lower bound.

For the upper bound fix $\eta > 0$ and $t_1 > t^*$ with $i(t_1) < \eta \, i_{\max}$. Fix $\varepsilon > 0$ with $s(t_1) + \varepsilon < 1/\lambda$, and let $G_n = \{ \sup_{t \le t_1} \Delta_n < \varepsilon \}$. On $G_n$, the maximum of $I/n$ on $[0, t_1]$ is below $i_{\max} + \varepsilon$, and $S(t)/n < 1/\lambda$ for all $t \ge t_1$, since $S$ does not increase. In the jump chain after $t_1$, $I$ goes up with the probability $\lambda (S/n)/(\lambda (S/n) + 1) < 1/2$. So $I$, stopped at the first time $\sigma$ at which it reaches $a = n \, i_{\max}$, has a mean that does not grow along the jumps. Hence $a \, P(\sigma < \infty, G_n) \le E[I(t_1) 1_{G_n}] \le n(\eta \, i_{\max} + \varepsilon)$. So $\limsup_n P(M_n > i_{\max} + \varepsilon) \le \eta + \varepsilon/i_{\max}$. A smaller $\varepsilon$ only lowers this bound, and then $\eta \to 0$ gives the claim.
:::

::: solution exr:epst-lean-choose
Choose $\mathcal I$ first, in $\binom nk$ ways, and then the $\ell - k$ other elements of $\mathcal S$, in $\binom{n-k}{\ell-k}$ ways. Or choose $\mathcal S$ first, in $\binom n\ell$ ways, and then $\mathcal I \subset \mathcal S$, in $\binom \ell k$ ways. In Mathlib, `Nat.choose_mul` states $\binom nk \binom ks = \binom ns \binom{n-s}{k-s}$ for $s \le k$ [@mathlib2026, `Mathlib/Data/Nat/Choose/Basic.lean`]. With $k, \ell$ in the places of $s, k$, it is our identity read backwards. The file was checked against Mathlib; it uses only the axioms `propext`, `Classical.choice` and `Quot.sound`.

```lean
import Mathlib

theorem epst_choose (n k l : ℕ) (hkl : k ≤ l) :
    n.choose k * (n - k).choose (l - k) = n.choose l * l.choose k :=
  (Nat.choose_mul hkl).symm
```
:::
