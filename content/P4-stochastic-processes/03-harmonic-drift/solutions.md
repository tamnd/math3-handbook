---
title: Solutions
---

## Check yourself

::: answer chk:drift-opening
1. From $0$ the mean is $\rho = 0.8$. From $7$ it is $7 - 1 + 0.8 = 6.8$.
2. The mean work that arrives in one unit of time is $2\rho$ units of service, so the load is $2\rho$. The line is stable only for $\rho < \frac12$.
3. The inequality bounds $X_n$ from below. For $\rho < 1$ the bound tends to $-\infty$, and it says nothing about $X_n \ge 0$.
:::

::: answer chk:drift-harmonic
1. The mean of $y_1 y_2$ over the four neighbours of $x$ is $\frac14 \big( (x_1 + 1) x_2 + (x_1 - 1) x_2 + x_1 (x_2 + 1) + x_1 (x_2 - 1) \big) = x_1 x_2$. So $x_1 x_2$ is harmonic. The mean of $y_1^2$ is $x_1^2 + \frac12$, so $x_1^2$ is not harmonic.
2. Here $r = \frac13$, so $h(2) = \frac19$. The return probability is $0.25 + 0.75 \cdot \frac13 = \frac12$.
3. $c = \mathbf{1}_{\{y\}}$ and $\varphi = 0$. Then the cost counts the times $k < \tau_A$ with $X_k = y$.
:::

::: answer chk:drift-superharmonic
1. $P \min(f, g) \le Pf \le f$ and $P \min(f, g) \le Pg \le g$. So $P \min(f, g) \le \min(f, g)$.
2. The function $(\frac23)^x$ is harmonic at $x \ge 1$. At $0$ its mean after one step is $0.4 + 0.6 \cdot \frac23 = 0.8 \le 1$.
3. The convergence of $f(X_n)$ needs a supermartingale that is bounded below. The function $f(x) = x$ is harmonic for the simple random walk on $\mathbb{Z}$, which is recurrent, and it is not constant. Here $f(X_n) = X_n$ does not converge.
:::

::: answer chk:drift-transience
1. $F = \{0\}$ and $f(x) = (\frac23)^x$. It is harmonic at $x \ge 1$, and $f(1) = \frac23 < 1 = f(0)$.
2. The proof needs an $\alpha$ with $0 < \alpha < d - 2$. For $d = 2$ there is none. The sum in @eq:drift-power-laplacian is $\alpha^2 |z|^{-\alpha - 2} > 0$, so $|x|^{-\alpha}$ is not superharmonic far out.
3. The constant function $f = 1$ is bounded and superharmonic for every chain, also for a recurrent one.
:::

::: answer chk:drift-recurrence
1. The drift is $p_x (2x + 1) + (1 - p_x)(1 - 2x) = 1 + 2x (2 p_x - 1) = 1 + 4c$.
2. At $x \ge 1$ it is $\mathbb{E}[(A_1 - 1)^2] = 1$, and at $0$ it is $\mathbb{E}[A_1^2] = 2$. Both are positive, so $x^2$ does not help.
3. The proof keeps the path in $\{V \le M\}$ and needs that a path in this set visits some state infinitely often. For $V = 1$ the set $\{V \le 1\}$ is $S$, and a transient path leaves each finite set.
:::

::: answer chk:drift-foster
1. The drift is $p - (1 - p) = -(1 - 2p)$ at $x \ge 1$. With $F = \{0\}$ and $\varepsilon = 1 - 2p$ we get $\mathbb{E}_x[\tau_0] \le x/(1 - 2p)$.
2. The drift is $1 + 4c$ at $x \ge x_0$. It is a negative constant for $c < -\frac14$.
3. $50/(1 - 0.95) = 1000$ steps on average.
:::

::: answer chk:drift-comparison
1. By @eq:drift-queue-x, $PV = V - (1 - \rho) \mathbf{1}_{\{x \ge 1\}} + \rho \mathbf{1}_{\{0\}}$. So $(1 - \rho)(1 - \pi(0)) \le \rho \, \pi(0)$, which is $\pi(0) \ge 1 - \rho$. By @eq:drift-queue-empty this is an equality.
2. $0.5 \cdot 1.5 / (2 \cdot 0.5) = 0.75$.
3. Take $V(x) = 0.8^{-x}$, $F = \{0\}$ and $\lambda = 0.8 \, e^{0.2} \approx 0.97712$. Then $\mathbb{P}_{10}(\tau_0 \ge 301) \le 0.8^{-10} \lambda^{301} \approx 0.0088$.
:::

## Exercises

::: solution exr:drift-two-servers
1. The next state has the mean $\max(x - 2, 0) + 1.5$. The drift is $1.5$ at $0$, $0.5$ at $1$ and $-0.5$ at $x \ge 2$.
2. The chain is irreducible: with no arrivals it goes down by $2$, or to $0$ from $1$ or $2$, and from $0$ it reaches each state in one step. The function $V(x) = x$ has the drift $\rho - 2 < 0$ off $F = \{0, 1\}$, and $PV$ is finite on $F$. @thm:drift-foster applies.
3. @thm:drift-foster gives $\mathbb{E}_{10}[\tau_F] \le 10/0.5 = 20$. Before $\tau_F$ the line has at least $2$ customers, so $X_{\tau_F} = 10 + \sum_{i \le \tau_F} (A_i - 2)$. Wald's identity gives $\mathbb{E}_{10}[X_{\tau_F}] = 10 - \frac12 \mathbb{E}_{10}[\tau_F]$. So $\mathbb{E}_{10}[\tau_F] = 2 (10 - \mathbb{E}_{10}[X_{\tau_F}])$. As $X_{\tau_F} \in \{0, 1\}$, this lies between $18$ and $20$.
:::

::: solution exr:drift-walk-numbers
Here $r = \frac37$. By @ex:drift-walk-minimal the walk hits $0$ from $4$ with the probability $(\frac37)^4 = \frac{81}{2401} \approx 0.0337$. It returns to $0$ with the probability $0.3 + 0.7 \cdot \frac37 = 0.6$. By the strong Markov property the number of returns is $k$ with the probability $0.6^k \cdot 0.4$. Its mean is $0.6/0.4 = 1.5$.
:::

::: solution exr:drift-maximum
1. Let $f$ be harmonic, with the maximum $M = f(x)$. Then $M = \sum_y P(x, y) f(y)$ is a mean of numbers that are at most $M$. So $f(y) = M$ for each $y$ with $P(x, y) > 0$. We repeat this along paths. As $P$ is irreducible, $f = M$ on $S$.
2. Let $f$ be superharmonic, with the minimum $m = f(x)$. Then $m \le Pf(x) \le f(x) = m$, so $f(y) = m$ for each $y$ with $P(x, y) > 0$, and again $f = m$ on $S$.
3. On an infinite set $f$ may have no largest or smallest value. For example, $f(x) = x$ is harmonic for the simple random walk on $\mathbb{Z}$.
:::

::: solution exr:drift-walk-mean
At $x \ge 1$ the drift of $x^2$ is $p(2x + 1) + (1 - p)(1 - 2x) = 1 - 2(1 - 2p) x$. At $0$ it is $p$. So @eq:drift-comparison holds with $g(x) = 2(1 - 2p) x$, $s(0) = p$ and $s(x) = 1$ for $x \ge 1$. The stationary law is $\pi(k) = (1 - r) r^k$ with $r = p/(1 - p)$, so $1 - \pi(0) = r$ and
$$ \pi(s) = p (1 - r) + r = p + (1 - p) r = 2p . $$
Hence $\sum_x x \pi(x) \le p/(1 - 2p)$. The exact mean is $r/(1 - r) = p/(1 - 2p)$, so the bound is an equality. For $p = 0.4$ both are $2$.
:::

::: solution exr:drift-uniqueness
Let $\mathbb{P}_x(\tau_A < \infty) = 1$ for all $x$. By P3, @prop:mkv-harmonic-hitting each solution is $f(x) = \mathbb{E}_x[\varphi(X_{\tau_A})]$, so there is at most one. This function is a solution. For $\varphi \ge 0$ this is @thm:drift-minimal-solution with $c = 0$, and in general we add a constant to $\varphi$.

Conversely, take $\varphi = 1$. The functions $1$ and $h(x) = \mathbb{P}_x(\tau_A < \infty)$ are both bounded, harmonic off $A$ and equal to $1$ on $A$. If the solution is unique, then $h = 1$.
:::

::: solution exr:drift-outward-bounded
1. A harmonic function $f$ satisfies $f(x) = p_x f(x + 1) + (1 - p_x) f(x - 1)$ with $0 < p_x < 1$. So $f(0)$ and $f(1)$ determine $f(2), f(3), \ldots$ and $f(-1), f(-2), \ldots$ in turn. Since $h(0) = \frac12$ and $h(1) = \frac23$ differ, there are $\alpha$ and $\beta$ with $\alpha + \beta h(0) = f(0)$ and $\alpha + \beta h(1) = f(1)$. The function $\alpha + \beta h$ is harmonic with the same two values, so it is $f$.
2. It is $h(-3) = \frac12 (\frac23)^3 = \frac{4}{27} \approx 0.148$.
3. The Liouville property is about bounded functions, and $(\frac23)^x$ is not bounded as $x \to -\infty$. The function shows again that the walk is transient, by @thm:drift-recurrence-superharmonic.
:::

::: solution exr:drift-least
1. $V(x) = \mathbb{E}_x[\tau_F]$ satisfies $V = 1 + PV$ off $F$, by @eq:drift-system with $c = 1$ and $\varphi = 0$. If $w \ge 0$ and $Pw \le w - 1$ off $F$, then $w \ge 0$ on $F$ and $w \ge 1 + Pw$ off $F$, so $w \ge V$ by @thm:drift-minimal-solution.
2. The function $5x$ has the drift $5 (0.4 - 0.6) = -1$ at each $x \ge 1$. The difference of two solutions is harmonic at each $x \ge 1$. So by @ex:drift-walk-minimal the solutions are $V(x) = 5x + \alpha + \beta (\frac32)^x$. As $x \to \infty$ we need $\beta \ge 0$, and at $0$ we need $\alpha + \beta \ge 0$. Under these two conditions $V(x) = 5x + (\alpha + \beta) + \beta \big( (\frac32)^x - 1 \big) \ge 5x$. So the smallest solution is $5x = \mathbb{E}_x[\tau_0]$, with $\alpha = \beta = 0$.
:::

::: solution exr:drift-general-arrivals
1. The proof of @cor:drift-queue for $\rho < 1$ uses only the mean of $A_1$, so the chain is positive recurrent and $\pi(0) = 1 - \rho$. For $V(x) = x^2$ the drift at $x \ge 1$ is $-2(1 - \rho) x + \mathbb{E}[(A_1 - 1)^2] = -2(1 - \rho) x + \sigma^2 + (1 - \rho)^2$, and at $0$ it is $\sigma^2 + \rho^2$. With $g(x) = 2(1 - \rho) x$, @thm:drift-comparison gives
$$ 2 (1 - \rho) \sum_x x \pi(x) \le (1 - \rho)(\sigma^2 + \rho^2) + \rho \big( \sigma^2 + (1 - \rho)^2 \big) = \sigma^2 + \rho (1 - \rho) . $$
2. For $x \ge 1$ the drift of $x^3$ is $-3 (1 - \rho) x^2 + 3 x \, \mathbb{E}[(A_1 - 1)^2] + \mathbb{E}[(A_1 - 1)^3]$. For all large $x$ this is at most $-(1 - \rho) x^2$. So @eq:drift-comparison holds with $g(x) = (1 - \rho) x^2$ and a function $s$ that is bounded and $0$ for large $x$. Hence $\pi(x^2) < \infty$. So $V(x) = x^2$ is $\pi$-integrable, and we may sum the identity $PV = V - g + s$ of part 1 against $\pi$ and cancel $\pi(PV) = \pi(V)$. This gives $\pi(g) = \pi(s)$.
3. Here $\rho = 0.8$ and $\sigma^2 = 1.6 - 0.64 = 0.96$. The mean line is $0.4 + 0.96/0.4 = 2.8$. For Poisson arrivals $\sigma^2 = 0.8$, and the mean is $2.4$. Arrivals in pairs vary more, and the line is longer at the same load.
:::

::: solution exr:drift-tail
For $x \ge 1$ we have $PV(x) = \lambda V(x)$ with $\lambda = \rho \, e^{1 - \rho}$. At $0$, $PV(0) = \mathbb{E}[\rho^{-A_1}] = e^{1 - \rho}$. So $PV = \lambda V + b \mathbf{1}_{\{0\}}$ with $b = (1 - \rho) e^{1 - \rho}$. @thm:drift-comparison with $g = (1 - \lambda) V$ gives $(1 - \lambda) \pi(V) \le b \, \pi(0) = b (1 - \rho)$, which is the claim. Since $V(x) \ge \rho^{-k}$ for $x \ge k$, we have $\pi(\{k, k + 1, \ldots\}) \le \rho^k \pi(V)$. For $\rho = 0.8$ the bound on $\pi(V)$ is about $2.1355$, and $2.1355 \cdot 0.8^{20} \approx 0.0246$.
:::

::: solution exr:drift-plane
Let $g(z) = (\log |z|)^{1/2}$ for $|z| > 1$, and write $L = \log |z|$. For a function $\phi(\log |z|)$ on the plane the Laplacian is $\phi''(\log |z|)/|z|^2$. With $\phi(u) = u^{1/2}$ it is $-\frac14 L^{-3/2} |z|^{-2}$. A third partial derivative of $g$ is a sum of terms $\phi^{(k)}(L) q(z)$ with $k = 1, 2, 3$, where $q$ is homogeneous of degree $-3$. The derivatives $\phi^{(k)}$ are bounded on $[\log 2, \infty)$. So the third derivatives are at most $C |z|^{-3}$ for $|z| \ge 2$. As in the proof of @prop:drift-zd, for $|x| \ge 4$,
$$ PV(x) - V(x) = \frac14 \Big( -\frac{1}{4 |x|^2 (\log |x|)^{3/2}} + O(|x|^{-3}) \Big) . $$
Since $(\log |x|)^{3/2}/|x| \to 0$, this is negative for all large $|x|$. The function $V$ is nonnegative and tends to infinity on $\mathbb{Z}^2$. So the walk is recurrent by @prop:drift-recurrence-criterion.

The function $\log |z|$ is harmonic, so its main term is $0$, and the sign of the drift depends on the error. This is the trouble of @pit:drift-critical-power.
:::

::: solution exr:drift-green
1. By the strong Markov property at $\tau_y$, $G(x, y) = \mathbb{P}_x(\tau_y < \infty) \, G(y, y) \le G(y, y)$, which is finite since $y$ is transient (P1, @thm:recurrence-criterion). Also $\sum_z P(x, z) G(z, y) = \sum_{n \ge 0} P^{n+1}(x, y) = G(x, y) - \mathbf{1}_{\{x = y\}}$. So $G(\cdot, y)$ is harmonic off $y$, and at $y$ its drift is $-1$. A constant function has the drift $0$, so $G(\cdot, y)$ is not constant.
2. If $P$ is recurrent and $f$ is superharmonic with $|f| \le M$, then $f + M \ge 0$ is constant by @thm:drift-recurrence-superharmonic. If $P$ is transient, part 1 gives a bounded superharmonic function that is not constant. For harmonic functions the converse fails: the first walk of @ex:drift-outward is transient, and its bounded harmonic functions are constant.
3. For $x \le 0$ the walk hits $0$ almost surely. For $x > 0$ it hits $0$ with the probability $(\frac23)^x$. From $0$ it returns with the probability $0.6 \cdot \frac23 + 0.4 = 0.8$, so $G(0, 0) = 1/0.2 = 5$. Hence $G(x, 0) = 5$ for $x \le 0$ and $G(x, 0) = 5 (\frac23)^x$ for $x > 0$. At $0$ the drift is $0.6 \cdot \frac{10}{3} + 0.4 \cdot 5 - 5 = -1$.
:::

::: solution exr:drift-finite-range
Let $|\xi_1| \le K$, let $0 < \alpha < d - 2$ and $g(z) = |z|^{-\alpha}$. Let $f = g$ on $\mathbb{Z}^d \setminus \{0\}$ and $f(0) = 1$. For $|x| \ge 2K$ the segment from $x$ to $x + \xi_1$ lies in $\{|z| \ge |x|/2\}$, where the third derivatives of $g$ are at most $C' |x|^{-\alpha - 3}$. Taylor's formula at $x$ gives
$$ \mathbb{E}[g(x + \xi_1)] - g(x) = \sum_i \partial_i g(x) \, \mathbb{E}[\xi_{1,i}] + \frac12 \sum_{i,j} \partial_i \partial_j g(x) \, \mathbb{E}[\xi_{1,i} \xi_{1,j}] + O(|x|^{-\alpha - 3}) . $$
The first sum is $0$, and the second is $\sigma^2$ times the Laplacian. By @eq:drift-power-laplacian the right side is $\frac{\sigma^2}{2} \alpha (\alpha + 2 - d) |x|^{-\alpha - 2} + O(|x|^{-\alpha - 3})$, which is negative for $|x| \ge R$. As $f(x) \to 0$, @prop:drift-transience-criterion with $F = \{|x| < R\}$ shows that the walk is transient.
:::

::: solution exr:drift-reducible
1. Steps 1 and 2 of the proof of @thm:drift-foster do not use irreducibility. So the chain hits $F$ from each start and returns to it for ever, and the chain $Y$ on the finite set $F$ is defined. A finite chain has a closed class $D \subseteq F$. Let $a \in D$. The chain $Y$ on $D$ is finite and irreducible, so $\mathbb{E}_a[\kappa] < \infty$, and @eq:drift-foster-return gives $\mathbb{E}_a[\tau_a^+] < \infty$. So $a$ is positive recurrent for $X$. Its class is closed by @prop:cmc-recurrent-closed, and all its states are positive recurrent by @thm:cmc-positive-recurrence, applied to the chain on this class.
2. Let $C$ be a closed class. The chain from a state of $C$ stays in $C$ and hits $F$, so $C$ meets $F$. Different classes are disjoint, so there are at most $|F|$ closed classes. On $C$ the chain is irreducible, and it satisfies @eq:drift-foster with $F \cap C$ in place of $F$. So $C$ is positive recurrent by @thm:drift-foster.
3. From each start the chain hits $F$. The finite chain $Y$ enters one of its closed classes almost surely. By part 1 the states of this class lie in closed classes of $X$.
:::

::: solution exr:drift-log-correction
Let $V(x) = (\log x)^\beta$ for $x \ge 2$ with $\beta \ne 0$, and write $L = \log x$. The drift is $\frac12 (V(x + 1) + V(x - 1) - 2V(x)) + (p_x - \frac12)(V(x + 1) - V(x - 1))$. The derivatives of the order $3$ and $4$ of $V$ are $O(x^{-3} L^{\beta - 1})$ and $O(x^{-4} L^{\beta - 1})$. So the drift is
$$ \tfrac12 V''(x) + \Big( \frac{1}{2x} + \frac{2c}{xL} \Big) V'(x) + O(x^{-4} L^{\beta - 1}) . $$
With $V' = \beta L^{\beta - 1}/x$ and $V'' = \beta (\beta - 1) L^{\beta - 2}/x^2 - \beta L^{\beta - 1}/x^2$ the terms in $L^{\beta - 1}$ cancel, and the drift is
$$ \frac{\beta L^{\beta - 2}}{x^2} \Big( \frac{\beta - 1}{2} + 2c + O(x^{-2} L) \Big) . $$
Let $c < \frac14$, and take $0 < \beta < 1 - 4c$. The bracket tends to a negative number, so the drift is negative for large $x$. The function $V$, with any values $V(0), V(1) \ge 0$, tends to infinity, and the chain is recurrent by @prop:drift-recurrence-criterion.

Let $c > \frac14$, and take $1 - 4c < \beta < 0$. The bracket tends to a positive number, and $\beta < 0$, so the drift is negative for large $x$. Now $V$ is bounded and falls to $0$. With $V(0) = V(1) = 1$ and $F = \{0, \ldots, R - 1\}$ for a large $R$, @prop:drift-transience-criterion shows that the chain is transient.
:::

::: solution exr:drift-foster-queue
1. As $a_0 > 0$, the chain steps down by $1$ from each $x \ge 1$ with a positive probability, so it reaches $0$ from everywhere. As $a_0 + a_1 < 1$, there is a $k \ge 2$ with $a_k > 0$, and from $x \ge 1$ the chain goes up by $k - 1 \ge 1$ with a positive probability, and from $0$ to $k$. So from $0$ it reaches arbitrarily large states, and by steps down every state. The chain is irreducible. The proof of @cor:drift-queue uses only the mean of $A_1$, so it applies.
2. The function $a(s) - s$ is convex on $[0, 1]$, with the value $0$ at $1$ and the left derivative $\rho - 1 < 0$ there. A convex function lies above its tangent, so $a(s) - s \ge (1 - \rho)(1 - s) > 0$ for $s < 1$. Let $\Pi(s) = \sum_x \pi(x) s^x$, and let $X_0$ have the law $\pi$. Then $X_1 = \max(X_0 - 1, 0) + A_1$ has the law $\pi$ too, and $A_1$ is independent of $X_0$. So for $0 < s < 1$
$$ \Pi(s) = a(s) \Big( \pi(0) + \frac{\Pi(s) - \pi(0)}{s} \Big) , \qquad \Pi(s) \, (a(s) - s) = \pi(0) \, (1 - s) \, a(s) . $$
By @eq:drift-queue-empty, $\pi(0) = 1 - \rho$. At $s = 0$ the formula reads $\pi(0) = 1 - \rho$. As a check, $(1 - s)/(a(s) - s) \to 1/(1 - \rho)$ as $s \to 1$, so $\Pi(1) = 1$.
3. $\pi(1)$ is the derivative of @eq:drift-generating at $0$. Its logarithmic derivative at $0$ is $-1 + \frac{a_1}{a_0} - \frac{a_1 - 1}{a_0} = \frac{1}{a_0} - 1$. So $\pi(1) = (1 - \rho) \big( \frac{1}{a_0} - 1 \big)$, which is $(1 - \rho)(e^\rho - 1)$ for the Poisson law. For $\rho = 0.8$ it is about $0.2451$.
:::

::: solution exr:drift-general-state
1. $\mathbb{E}[1 + (ax + \xi_1)^2] = 2 + a^2 x^2 = a^2 (1 + x^2) + 2 - a^2$.
2. Let $b = 2 - a^2$. On $C$ part 1 gives at most $\lambda V(x) + b$. Off $C$ we have $b < (\lambda - a^2) V(x)$, so $a^2 V(x) + b < \lambda V(x)$. The proof of @eq:drift-exponential-moment uses only the Markov property and $V \ge 1$, not that $S$ is countable, so it gives the second claim.
3. The set $C$ is an interval $[-R, R]$. For $|x| \le R$ the density of $X_1$ at $y$ is $\varphi(y - ax) \ge \varphi(|y| + |a| R)$, where $\varphi$ is the standard normal density, which decreases in the absolute value. Let $\delta = \int \varphi(|y| + |a| R) \, dy > 0$, and let $\nu$ have the density $\varphi(|y| + |a| R)/\delta$.
4. If $X_0$ has the law $\pi$, then $a X_0 + \xi_1$ is normal with the mean $0$ and the variance $a^2/(1 - a^2) + 1 = 1/(1 - a^2)$. From $x$ the law of $X_n$ is normal with the mean $a^n x$ and the variance $1 + a^2 + \cdots + a^{2(n - 1)} = (1 - a^{2n})/(1 - a^2)$. These tend to $0$ and $1/(1 - a^2)$, so the laws converge weakly to $\pi$. Here $\int V \, d\pi = 1 + 1/(1 - a^2) = (2 - a^2)/(1 - a^2)$. This is less than $(2 - a^2)/(1 - \lambda)$ for each $\lambda > a^2$, and the bound tends to it as $\lambda \to a^2$.
:::

::: solution exr:drift-compute
1. The exact mean is $50/0.05 = 1000$. With $10^4$ runs and the seed $3$ of the test the mean is $1009.0$, with the standard error $6.4$.
2. Let $M_n = \sum_{i \le n} (A_i - \rho)$, a martingale with $\mathbb{E}[M_{n \wedge \tau_0}^2] = \rho \, \mathbb{E}_x[n \wedge \tau_0] \le \rho \, \mathbb{E}_x[\tau_0] < \infty$. So $M_{n \wedge \tau_0}$ is bounded in $L^2$ and converges in $L^2$ to $M_{\tau_0}$ (P3, @exr:mconv-l2-cauchy), and $\mathbb{E}_x[M_{\tau_0}^2] = \rho x/(1 - \rho)$. Since $0 = x + \sum_{i \le \tau_0} (A_i - 1)$, we have $M_{\tau_0} = (1 - \rho) \tau_0 - x = (1 - \rho) (\tau_0 - \mathbb{E}_x[\tau_0])$. So $(1 - \rho)^2$ times the variance of $\tau_0$ is $\rho x/(1 - \rho)$. For $\rho = 0.95$ and $x = 50$ the variance is $380\,000$, and the standard deviation is about $616$. The standard error of the mean of $10^4$ runs is about $6.2$. The difference $9.0$ is about $1.5$ standard errors, which is typical.
3. We need $616^2 \approx 3.8 \cdot 10^5$ runs.
:::

::: solution exr:drift-lean-supermartingale
The process $-f$ is a submartingale. For nonnegative $f_n$ the $L^1$ norm is the integral, which is at most $\int f_0$ by the supermartingale property on the whole space. So `Submartingale.exists_ae_tendsto_of_bdd` applies to $-f$, and we change the sign of the limit.

```lean
import Mathlib.Probability.Martingale.Convergence
open MeasureTheory Filter Topology

example {Ω : Type*} {m0 : MeasurableSpace Ω} {μ : Measure Ω} [IsFiniteMeasure μ]
    {ℱ : Filtration ℕ m0} {f : ℕ → Ω → ℝ} (hf : Supermartingale f ℱ μ)
    (h0 : ∀ n ω, 0 ≤ f n ω) :
    ∀ᵐ ω ∂μ, ∃ c, Tendsto (fun n => f n ω) atTop (𝓝 c) := by
  have hb : ∀ n, eLpNorm ((-f) n) 1 μ ≤ ENNReal.ofReal (∫ ω, f 0 ω ∂μ) := by
    intro n
    have hm : ∫ ω, f n ω ∂μ ≤ ∫ ω, f 0 ω ∂μ := by
      simpa using hf.setIntegral_le (Nat.zero_le n) MeasurableSet.univ
    rw [Pi.neg_apply, eLpNorm_neg,
      eLpNorm_one_eq_lintegral_eNorm (hf.integrable n).aestronglyMeasurable,
      ← ofReal_integral_norm_eq_lintegral_eNorm (hf.integrable n)]
    simp only [Real.norm_of_nonneg (h0 n _)]
    exact ENNReal.ofReal_le_ofReal hm
  have hs := (iSup_le hb).trans_lt ENNReal.ofReal_lt_top
  filter_upwards [hf.neg.exists_ae_tendsto_of_bdd hs] with ω ⟨c, hc⟩
  exact ⟨-c, by simpa using hc.neg⟩
```
:::
