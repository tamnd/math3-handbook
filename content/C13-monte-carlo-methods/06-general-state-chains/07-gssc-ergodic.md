---
title: The ergodic theorem
---

The table of @sec:gssc-opening shows averages along one path of the AR(1) chain that come near $\pi(f)$. We now prove that this happens for every integrable $f$ and from every start, under the hypotheses (H1), (H2) and (H3) of @sec:gssc-harris. Then we give a test for (H2) and (H3) with a function that decreases on average off $C$, and we apply it to the AR(1) chain.

::: theorem thm:gssc-ergodic-theorem (The ergodic theorem for Harris chains) {lean="none: the split chain and the cycles are not in Mathlib"}
Assume (H1), (H2) and (H3), and let $\pi$ be the invariant probability of @thm:gssc-invariant-from-cycles. Then for every $f \in L^1(\pi)$ and every law $\mu$ on $E$,
$$ \frac{1}{n} \sum_{k=0}^{n-1} f(X_k) \to \pi(f) \qquad \mathbb{P}_\mu\text{-almost surely.} $$ {#eq:gssc-ergodic}
:::

This is the **ergodic theorem for Harris chains**. For a countable chain and $C = \{x\}$, it is @thm:cmc-ergodic. The limit holds from every start, also from a point $x$ with $\pi(\{x\}) = 0$. The ergodic theorem of Birkhoff for stationary processes, the subject of the volume N16 on ergodic theory, gives the limit only for $\pi$-almost every start. Here the cycles after the first do not depend on the start, and this gives more.

::: proof
*Plan.* (i) Work on the split chain, where the regenerations come infinitely often. (ii) Cut the sum at the regeneration times into whole cycles and two pieces. (iii) The cycle sums are i.i.d. with the mean $m \pi(f)$ by the cycle formula, and the number of cycles up to $n$ grows like $n/m$ by the rate of a renewal process. (iv) For $f \ge 0$ the two pieces are squeezed between two sums of whole cycles.

*Step 1: reduction.* Write $f = f^+ - f^-$. Both parts are in $L^1(\pi)$, and @eq:gssc-ergodic for each part gives it for $f$. So let $f \ge 0$. Build the split chain $\check{\mathbb{P}}_{\check{\mu}}$ of @def:gssc-split-chain. The set of paths $x_0, x_1, \ldots$ in $E^{\mathbb{N}}$ along which the averages of $f(x_k)$ tend to $\pi(f)$ is measurable. By Part 1 of @thm:gssc-nummelin-split, $(X_n)$ has the law $\mathbb{P}_\mu$ under $\check{\mathbb{P}}_{\check{\mu}}$. So it is enough to prove @eq:gssc-ergodic under $\check{\mathbb{P}}_{\check{\mu}}$.

*Step 2: the cycle sums.* By Step 3 of the proof of @thm:gssc-invariant-from-cycles, the split chain visits $\alpha$ infinitely often, and @prop:gssc-cycles-iid applies. Let
$$ Z_k = \sum_{n = T_k}^{T_{k+1} - 1} f(X_n) , \qquad k \ge 0 , $$
the sum of $f$ over the cycle $\mathsf{C}_k$. Each $Z_k$ is a finite sum, so $Z_0 < \infty$ almost surely. The pairs $(L_k, Z_k)$ for $k \ge 1$ are i.i.d., with the law of $(T_1, Z_0)$ under $\check{\mathbb{P}}_{\check{\nu}}$. Let $\lambda = m \pi$ be the measure of Step 4 of that proof. For an indicator $f = \mathbf{1}_A$, the definition of $\lambda$ gives $\check{\mathbb{E}}_{\check{\nu}}[Z_0] = \lambda(A)$. By linearity this extends to simple functions, and by monotone convergence to every measurable $f \ge 0$. So
$$ \check{\mathbb{E}}[Z_1] = \check{\mathbb{E}}_{\check{\nu}}[Z_0] = m \pi(f) < \infty , \qquad \check{\mathbb{E}}[L_1] = m < \infty . $$

*Step 3: the number of cycles.* Let $N(n) = \max\{k \ge 0 : T_k \le n\}$, the number of regeneration times in $\{1, \ldots, n\}$. The times $S_j = L_1 + \cdots + L_j$ form a renewal process with the gaps $L_j \ge 1$ and the mean $m$ (@def:renw-process), and $T_{j+1} = T_1 + S_j$. Let $N'_t$ be its counting process @eq:renw-count. For $n \ge T_1$ we have $N(n) = 1 + N'_{n - T_1}$. Since $T_1$ is finite, @eq:renw-rate gives
$$ \frac{N(n)}{n} \to \frac{1}{m} \quad \text{almost surely.} $$
In particular $N(n) \to \infty$.

*Step 4: the squeeze.* By the definition of $N(n)$, we have $T_{N(n)} \le n < T_{N(n)+1}$. The sum $\sum_{k<n} f(X_k)$ contains all terms with $k < T_{N(n)}$, and no term with $k \ge T_{N(n)+1}$. Since $f \ge 0$,
$$ \sum_{j=0}^{N(n) - 1} Z_j \le \sum_{k=0}^{n-1} f(X_k) \le \sum_{j=0}^{N(n)} Z_j . $$ {#eq:gssc-squeeze}
By the strong law (@prop:slaw-iid-truncation), $\frac{1}{N} \sum_{j=1}^{N} Z_j \to m \pi(f)$ almost surely as $N \to \infty$. Since $N(n) \to \infty$ through all large whole numbers, Step 3 gives
$$ \frac{1}{n} \sum_{j=1}^{N(n)} Z_j = \frac{N(n)}{n} \cdot \frac{1}{N(n)} \sum_{j=1}^{N(n)} Z_j \to \frac{1}{m} \cdot m \pi(f) = \pi(f) , $$
and the same limit holds with $N(n) - 1$ in place of $N(n)$, since $(N(n) - 1)/n \to 1/m$ too. The delay gives $Z_0 / n \to 0$. So both bounds in @eq:gssc-squeeze, divided by $n$, tend to $\pi(f)$, and so does the middle.
:::

Step 4 is the almost sure half of renewal reward: the reward $Z_j$ of a cycle comes with its length $L_j$, and the reward per unit time tends to $\mathbb{E} Z_1 / \mathbb{E} L_1$. With $f = \mathbf{1}_A$, the theorem says that the fraction of the time before $n$ spent in $A$ tends to $\pi(A)$, from every start. For the AR(1) chain and $A = [-1, 1]$, the last row of the table in @sec:gssc-opening gives $0.6809$ after $10^6$ steps, against $\pi(A) = 0.682689$.

The bound (H3) is used only through $m < \infty$. Without it the cycles can still be i.i.d. while their mean length is infinite. Then $N(n)/n \to 0$, and the averages need not tend to the value of any invariant probability (@exr:gssc-null-recurrent). The theorem also needs no aperiodicity: a chain that alternates between two sets still has converging averages. @sec:gssc-next returns to this point.

## A test with a drift function

The conditions (H2) and (H3) speak about return times, which are hard to compute. The next lemma replaces them by one step of the kernel. It is the argument of Foster's criterion in P4, written for a general space.

::: lemma lem:gssc-return-time (A bound on the return time) {lean="none: Mathlib has no hitting times of chains on a general space"}
Let $C \in \mathcal{E}$, let $V : E \to [0, \infty)$ be measurable, and let $b > 0$. Assume that
$$ PV(x) \le V(x) - b \quad \text{for } x \notin C , \qquad K = \sup_{x \in C} PV(x) < \infty . $$ {#eq:gssc-drift}
Then $\mathbb{E}_x \tau_C \le V(x)/b$ for $x \notin C$, and $\mathbb{E}_x \tau_C^+ \le 1 + K/b$ for $x \in C$. In particular (H2) and (H3) hold, with $M \le 1 + K/b$.
:::

::: proof
Fix $x \notin C$ and write $\tau = \tau_C$. For $n \ge 0$ let
$$ a_n = \mathbb{E}_x\bigl[ V(X_{n \wedge \tau}) + b \, (n \wedge \tau) \bigr] \in [0, \infty] . $$
Split $a_{n+1}$ on the event $\{\tau \le n\}$ and its complement. On $\{\tau \le n\}$ the variable inside does not change from $n$ to $n + 1$. On $\{\tau > n\}$ we have $X_n \notin C$, and $\{\tau > n\} \in \mathcal{F}_n$. The Markov property for the function $V \ge 0$ and @eq:gssc-drift give
$$ \mathbb{E}_x[V(X_{n+1}) ; \tau > n] = \mathbb{E}_x[PV(X_n) ; \tau > n] \le \mathbb{E}_x[V(X_n) - b ; \tau > n] . $$
So $\mathbb{E}_x[V(X_{n+1}) + b(n + 1) ; \tau > n] \le \mathbb{E}_x[V(X_n) + bn ; \tau > n]$, and $a_{n+1} \le a_n$. Since $a_0 = V(x) < \infty$, all $a_n$ are at most $V(x)$. As $V \ge 0$, we get $b \, \mathbb{E}_x[n \wedge \tau] \le a_n \le V(x)$. Let $n \to \infty$: monotone convergence gives $\mathbb{E}_x \tau \le V(x)/b$.

For $z \in C$ we have $\tau_C = 0$ under $\mathbb{P}_z$, so $\mathbb{E}_z \tau_C \le V(z)/b$ holds for every $z \in E$. For $x \in C$, @eq:gssc-return-one-step gives
$$ \mathbb{E}_x \tau_C^+ = 1 + \int P(x, dz) \, \mathbb{E}_z \tau_C \le 1 + \frac{PV(x)}{b} \le 1 + \frac{K}{b} . $$
Finally, $\mathbb{E}_x \tau_C < \infty$ gives $\mathbb{P}_x(\tau_C < \infty) = 1$ for $x \notin C$, and this is trivial for $x \in C$. So (H2) and (H3) hold.
:::

The function $V$ is a *drift function*: off $C$ it decreases by at least $b$ on average at each step, and it cannot go below $0$. So the chain cannot stay off $C$ for long.

## The return time of the AR(1) chain

Take the AR(1) chain @eq:gssc-ar1 with $\rho \in (0, 1)$ and $s = \sqrt{1 - \rho^2}$, the set $C = [-1, 1]$, and $V(x) = |x|$. Let $Z$ be a standard normal variable. Then $PV(x) = \mathbb{E}|\rho x + s Z|$.

::: proposition prop:gssc-ar1-drift (A drift function for the AR(1) chain) {lean="none: a computation with the normal law, done in the text"}
Let $b = 1 - \mathbb{E}|\rho + sZ|$. Then $b > 0$, $PV(x) \le |x| - b$ for $|x| > 1$, and $\sup_{x \in C} PV(x) = 1 - b$. So the AR(1) chain satisfies (H1), (H2) and (H3) with $C = [-1, 1]$, and $\mathbb{E}_x \tau_C^+ \le 1 + (1 - b)/b = 1/b$ for $x \in C$.
:::

::: proof
The function $PV$ is even, since $-Z$ has the law of $Z$. It is convex, as the mean of the convex functions $x \mapsto |\rho x + s z|$. For $0 \le x < x'$, the triangle inequality gives $|\rho x' + sZ| - |\rho x + sZ| \le \rho (x' - x)$, so $PV(x') - PV(x) \le \rho (x' - x)$ and
$$ PV(x') - x' \le PV(x) - x - (1 - \rho)(x' - x) . $$
So $PV(x) - x$ decreases on $[0, \infty)$. For $x > 1$ it is at most $PV(1) - 1 = -b$, and by evenness the same holds for $x < -1$.

The variable $Y = \rho + sZ$ has $\mathbb{E} Y^2 = \rho^2 + s^2 = 1$. The Cauchy-Schwarz inequality gives $\mathbb{E}|Y| \le (\mathbb{E} Y^2)^{1/2} = 1$, with equality only if $|Y|$ is constant almost surely. A normal variable with a positive variance does not have a constant absolute value, so $\mathbb{E}|Y| < 1$ and $b > 0$. An even convex function on $[-1, 1]$ takes its largest value at $\pm 1$, so $\sup_C PV = PV(1) = 1 - b$. Now @lem:gssc-return-time gives (H2) and (H3), and @prop:gssc-ar1-small gives (H1).
:::

For $\rho = 0.9$ the program computes $PV(1) = \mathbb{E}|0.9 + sZ| = 0.90621$ from the formula $\mathbb{E}|a + sZ| = \frac{2s}{\sqrt{2\pi}} \, e^{-a^2/(2s^2)} + a (1 - 2\Phi(-a/s))$, so $b = 0.09379$. @lem:gssc-return-time gives $\mathbb{E}_3 \tau_C \le 3/b = 31.99$. A simulation of $10^5$ runs from $x = 3$ with the seed $(2026, 68)$ gives the mean $10.415$ with the standard error $0.019$. The bound holds, but it is loose: for $|x| \ge 2$ the drift is about $-(1 - \rho)|x| = -0.1|x|$, much stronger than $-b$. On $C$ the bound is $\mathbb{E}_x \tau_C^+ \le 1/b = 10.66$, and the same runs give $1.067 \pm 0.002$ from $x = 0$ and $2.623 \pm 0.011$ from $x = 1$. With $M \le 10.66$, @thm:gssc-invariant-from-cycles gives $m \le 2M/\varepsilon \le 547.5$, while the true mean cycle length is $37.61$. So the AR(1) chain satisfies @thm:gssc-ergodic-theorem for every $f \in L^1(\mathcal{N}(0, 1))$ and every start, and this explains the table of @sec:gssc-opening.

The quadratic function $V(x) = 1 + x^2$ seems more natural, since $PV(x) = 1 + \rho^2 x^2 + s^2$ is exact. But
$$ PV(x) - V(x) = -(1 - \rho^2)(x^2 - 1) , $$
which tends to $0$ as $|x| \downarrow 1$. So no fixed $b > 0$ works off $[-1, 1]$. Off the larger set $[-2, 2]$ the gap is at least $3(1 - \rho^2)$ (@exr:gssc-quadratic-drift). The choice of $V$ and the choice of $C$ go together.

::: check chk:gssc-ergodic

1. In the proof of @thm:gssc-ergodic-theorem, which step uses the start $\mu$, and why does the limit not depend on it?
2. For $f \ge 0$ with $\pi(f) = \infty$, what does the proof give?
3. For the AR(1) chain with $\rho = 0.9$, what does @lem:gssc-return-time give for $\mathbb{E}_5 \tau_C$ with $V(x) = |x|$?
:::
