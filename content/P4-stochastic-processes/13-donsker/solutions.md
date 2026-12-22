---
title: Solutions
---

## Check yourself

::: answer chk:dnsk-opening
1. The slope is $\sqrt n \, \xi_k / \sigma$. A typical slope grows like $\sqrt n$.
2. By @thm:brown-walk-reflection it is $\mathbb{P}(S_4 \ge 2) + \mathbb{P}(S_4 > 2) = \frac{5}{16} + \frac{1}{16} = 0.375$. This is larger than the limit.
3. By the strong law it tends to $+\infty$ for $m > 0$ and to $-\infty$ for $m < 0$, almost surely, like $m t \sqrt n$.
:::

::: answer chk:dnsk-space
1. Yes: it is an intersection of the closed sets $\{x(t) \le 1\}$. So $\limsup_n \mathbb{P}(X_n \in F) \le \mathbb{P}(X \in F)$ for this set $F$.
2. Yes, by part 1 of @ex:dnsk-functionals.
3. For instance $x(t) = \sin(2 \pi t)$. It has three zeros, and paths close to it have the same sign away from them.
:::

::: answer chk:dnsk-tightness
1. For the tents the second condition fails, since $\omega_{x_n}(\delta) = 1$ for $n \ge \frac1\delta$. For the constant paths the first one fails.
2. No. For $n \ge 5$ and $n \delta \ge \pi$ the interval $[0, 1]$ contains a maximum and a minimum of $\sin(nt)$ at a distance of at most $\delta$. So $\omega_{X_n}(\delta) = 2 \lvert Z \rvert$, and $\mathbb{P}(2 \lvert Z \rvert \ge \varepsilon)$ does not depend on $\delta$.
3. Yes. A compact set $K$ of paths is bounded, so $\max_t \lvert x(t) \rvert \le a$ on $K$ for some $a$.
:::

::: answer chk:dnsk-donsker
1. The last step. With the bound $L^{-2}$ in place of a bound that is $o(L^{-2})$ we get only $\frac{36}{\varepsilon^2}$ on the right side, and this does not tend to $0$.
2. The limit is $B_1 - 2 B_{1/2} = (B_1 - B_{1/2}) - B_{1/2}$. This is a sum of two independent variables with the law $N(0, \frac12)$, so the law is $N(0, 1)$.
3. To a Brownian motion, since the steps $\xi_k - m$ have the mean $0$ and the variance $1$.
:::

::: answer chk:dnsk-uses
1. The limit is $\mathbb{P}(\max_{t \le 1} \lvert B_t \rvert \ge 1)$. The functional $\max_t \lvert x(t) \rvert$ is continuous. Its law under $B$ has no atom at $1$, since $\max B$ and $\min B$ have densities.
2. $u_0 = 1$, $u_2 = \frac12$ and $u_4 = \frac38$. The probabilities are $\frac38, \frac14, \frac38$.
3. By the symmetry of the arcsine law the limit is the value at $\frac1{10}$, which is $0.2048$.
:::

::: answer chk:dnsk-skorokhod
1. $(U, V) = (-1, 3)$ with the probability $1$.
2. $\mathbb{E}[\tau] = \frac12$, the variance. With the probability $\frac12$ the levels are $(0, 0)$ and $\tau = 0$. Otherwise they are $(-1, 1)$, and the mean exit time is $1$.
3. The strong law for the sums $\tau_k$ needs it. If $\mathbb{E}[\tau] = \infty$, then $\frac{\tau_k}{k} \to \infty$ almost surely, and the walk is not near $B_k$.
:::

::: answer chk:dnsk-lil
1. They are $1$ and $\infty$, since $\psi(n) / \sqrt n \to \infty$.
2. The claim is about all large $n$ at once. Convergence in probability permits that $\tau_n$ is far from $n$ for infinitely many $n$, almost surely.
3. No. It is a statement on the law of each $\widetilde{W}_n$ for itself. The event of the theorem depends on all $n$ together.
:::

## Exercises

::: solution exr:dnsk-separable
Let $x \in C[0, 1]$ and $\varepsilon > 0$. Choose $n$ with $\omega_x(\frac1n) \le \varepsilon$ and rational $q_k$ with $\lvert q_k - x(\frac kn) \rvert \le \varepsilon$. Let $p$ be the polygon with $p(\frac kn) = q_k$. For $t \in [\frac{k-1}{n}, \frac kn]$ both $q_{k-1}$ and $q_k$ differ from $x(t)$ by at most $2 \varepsilon$, and $p(t)$ lies between them. So $\lVert p - x \rVert_\infty \le 2 \varepsilon$. There are countably many such polygons.
:::

::: solution exr:dnsk-continuous
1. At each path, by @ex:dnsk-functionals. So $B$ is such a path.
2. It is continuous at $x$ if and only if $\max x \ne 1$. If $\max x = 1$, then $x - \frac1n$ gives $0$ and $x$ gives $1$. Since $\max B$ has the law of $\lvert B_1 \rvert$, $\mathbb{P}(\max B = 1) = 0$.
3. Suppose that $x$ has no zero in $[\frac12, 1]$, or that it takes a positive and a negative value there. Then all paths close to $x$ do the same, and $h$ is continuous at $x$. In the other case $x$ has a zero and one sign, and one of $x \pm \frac1n$ has no zero. This case needs $\min x = 0$ or $\max x = 0$ over $[\frac12, 1]$. For $B$ this has the probability $0$, as in the proof of @prop:dnsk-arcsine.
:::

::: solution exr:dnsk-minimum
The mean is $0$ and the variance is $\frac{(2 \sqrt 3)^2}{12} = 1$. Now $-S$ is a walk of the same kind, and $\min S_k = -\max(-S_k)$. By @prop:dnsk-maximum the limits are $2 \Phi(1) - 1 = 0.6827$ and $2 (1 - \Phi(2)) = 0.0455$.
:::

::: solution exr:dnsk-converse
1. $X_n(0) \Rightarrow X(0)$ on $\mathbb{R}$, so the start values are tight. For fixed $\delta$ the map $x \mapsto \omega_x(\delta)$ is continuous, so $\omega_{X_n}(\delta) \Rightarrow \omega_X(\delta)$, and
$$ \limsup_{n \to \infty} \mathbb{P}(\omega_{X_n}(\delta) \ge \varepsilon) \le \mathbb{P}(\omega_X(\delta) \ge \varepsilon) . $$
The right side tends to $0$ as $\delta \to 0$, since $X$ has continuous paths. Use @thm:dnsk-tightness.
2. For fixed times $\mathbb{P}(X_n(t_i) \ne 0 \text{ for some } i \le m) \le \frac{2m}{n} \to 0$, so the finite-dimensional laws converge to those of the path $0$. For $n \ge 2$ one of the times $T \pm \frac1n$ is in $[0, 1]$, and there $X_n$ is $0$, while $X_n(T) = 1$. So $\omega_{X_n}(\delta) = 1$ for $n \ge \max(2, \frac1\delta)$, and the sequence is not tight.
:::

::: solution exr:dnsk-half
1. The event is $\{\widetilde{W}_{2n}(\frac12) > 0, \, \widetilde{W}_{2n}(1) > 0\}$. The limit law has a density, so the probability tends to $\mathbb{P}(X > 0, \, X + Y > 0)$, where $X = B_{1/2}$ and $Y = B_1 - B_{1/2}$ are independent with the law $N(0, \frac12)$. The law of $(X, Y)$ is invariant under rotations. The two conditions describe a sector with the angle $135$ degrees, so the probability is $\frac{135}{360} = \frac38$.
2. The left side is $\frac1n \sum_{k=1}^n \widetilde{W}_n(\frac kn)^2$. With $\eta_n = \max_{k \le n} \lvert \xi_k \rvert / (\sigma \sqrt n)$ it differs from $\int_0^1 \widetilde{W}_n(t)^2 \, dt$ by at most $2 \eta_n \max_t \lvert \widetilde{W}_n(t) \rvert$. This tends to $0$ in probability, since $\eta_n$ does and the maximum converges in law. The functional $\int_0^1 x(t)^2 \, dt$ is continuous, so @cor:dnsk-functionals and Slutsky's lemma give the claim. The mean of the limit is $\int_0^1 t \, dt = \frac12$.
:::

::: solution exr:dnsk-etemadi
1. Let $A_k$ be the event that $k$ is the first index with $\lvert S_k \rvert \ge 3 \lambda$. On $A_k \cap \{\lvert S_n \rvert < \lambda\}$ we have $\lvert S_n - S_k \rvert > 2 \lambda$, and this event is independent of $A_k$. So
$$ \begin{aligned} \mathbb{P}\big(\max_{k \le n} \lvert S_k \rvert \ge 3 \lambda\big) &\le \mathbb{P}(\lvert S_n \rvert \ge \lambda) + \sum_{k=1}^n \mathbb{P}(A_k) \, \mathbb{P}(\lvert S_n - S_k \rvert > 2 \lambda) \\ &\le \mathbb{P}(\lvert S_n \rvert \ge \lambda) + \max_{k \le n} \mathbb{P}(\lvert S_n - S_k \rvert > 2 \lambda) . \end{aligned} $$
If $\lvert S_n - S_k \rvert > 2 \lambda$, then $\lvert S_n \rvert \ge \lambda$ or $\lvert S_k \rvert \ge \lambda$. So the last term is at most $2 \max_k \mathbb{P}(\lvert S_k \rvert \ge \lambda)$.
2. Let $\lambda = \frac13 L \sqrt n$. By the central limit theorem there is a $k_0$, which depends on $L$, with $\mathbb{P}(\lvert S_k \rvert \ge \frac L3 \sqrt k) \le \mathbb{P}(\lvert Z \rvert \ge \frac L3) + L^{-3}$ for $k \ge k_0$. For $k_0 \le k \le n$ the same bound holds for $\mathbb{P}(\lvert S_k \rvert \ge \lambda)$. For $k < k_0$ Chebyshev's inequality gives $\frac{9 k_0}{L^2 n}$, which tends to $0$ as $n \to \infty$. So the upper limit of $\mathbb{P}(\max_k \lvert S_k \rvert \ge L \sqrt n)$ is at most $3 \, \mathbb{P}(\lvert Z \rvert \ge \frac L3) + 3 L^{-3}$. Multiply by $L^2$ and let $L \to \infty$.
:::

::: solution exr:dnsk-joint
The map $x \mapsto (\max x, x(1))$ from $C[0, 1]$ to $\mathbb{R}^2$ is continuous. So $(M_n, S_n) / \sqrt n \Rightarrow (\max_{t \le 1} B_t, B_1)$. The limit has a density by @cor:ctm-maximum, so the boundary of the set $\{m \ge 1, \, x \le 0\}$ has the probability $0$. Part 1 of the corollary with $a = 1$ and $x = 0$ gives the limit $\mathbb{P}(B_1 \ge 2) = 0.0228$.
:::

::: solution exr:dnsk-uniform-embedding
1. Here $c = \int_0^1 \frac v2 \, dv = \frac14$. The density is $4 (v - u) \cdot \frac12 \cdot \frac12 = v - u$ on $[-1, 0] \times [0, 1]$. Its integral is $\int_0^1 v \, dv + \int_0^1 r \, dr = 1$.
2. The density of $V$ is $v + \frac12$. So $\mathbb{P}(V > \frac12) = \frac14 + \frac38 = \frac58$. The path reaches a far level less often than a near one, so the far levels must be offered more often.
3. $(U, V) \subseteq (-1, 1)$, so the path leaves it no later than $(-1, 1)$. $\mathbb{E}[\tau]$ is the variance $\frac13$.
:::

::: solution exr:dnsk-last-zero
1. We have $S_j \ge 0$ for all $j \le 2m$ if and only if all $2m$ edges are above the axis. By @eq:dnsk-discrete-arcsine with $k = n = m$ this has the probability $u_{2m} u_0 = u_{2m}$. All of $S_1, \ldots, S_{2m}$ are positive if and only if $S_1 = 1$ and the walk after the first step does not go below its start in $2m - 1$ steps. After $2m - 1$ steps its distance to the start is odd. So if it is not negative, it is at least $1$, and the step number $2m$ cannot make it negative. Hence the probability is $\frac12 u_{2m}$. By symmetry the probability of no zero is $u_{2m}$.
2. The last zero is at $2k$ if $S_{2k} = 0$ and the walk after $2k$ has no zero in $2n - 2k$ steps. The two events are independent.
:::

::: solution exr:dnsk-bounded-steps
1. Take $\delta = \frac1r$ with a whole number $r$. This is enough, since $\omega_x(\delta)$ is increasing in $\delta$. Use @eq:dnsk-block-bound with the $r$ blocks of the length $\frac1r$:
$$ \mathbb{P}(\omega_{X_n}(\delta) \ge \varepsilon) \le \frac1\delta \sup_s \mathbb{P}\big(\max_{s \le t \le s + \delta} \lvert X_n(t) - X_n(s) \rvert \ge \tfrac\varepsilon3\big) . $$
So the laws have a uniformly small modulus, and @thm:dnsk-tightness applies.
2. *Tightness.* Let $n \ge \frac1\delta$ and $i = \lfloor ns \rfloor$. The block $[s, s + \delta]$ lies in the time of the $m = \lceil n \delta \rceil + 1 \le 3 n \delta$ steps after $i$. So the maximum over the block is at most $\frac{2}{\sqrt n} \max_{j \le m} \lvert S_{i+j} - S_i \rvert$. The proof of part 1 of @lem:dnsk-maximal uses only independence and the variances. Since $\mathbb{E}[\xi_k^4] \le c^2$, we have $\mathbb{E}[(S_{i+m} - S_i)^4] \le c^2 m + 3 m^2$. For $\lambda = \frac14 \varepsilon \sqrt n$ and $96 \delta \le \varepsilon^2$ we have $\lambda^2 \ge 2m$, so the probability in part 1 is at most
$$ 2 \, \mathbb{P}(\lvert S_{i+m} - S_i \rvert \ge \lambda) \le \frac{2 \cdot 256 \, (3 c^2 n \delta + 27 n^2 \delta^2)}{\varepsilon^4 n^2} $$
for all $s$. Its upper limit in $n$ is a constant times $\delta^2 / \varepsilon^4$, which is small compared with $\delta$.

   *Finitely many times.* In the proof of @lem:dnsk-fdd replace the central limit theorem by the theorem of Lindeberg and Feller (@thm:lind-lindeberg-feller). Its condition holds, since the steps are bounded and the variance of a block tends to infinity. The largest step over $\sqrt n$ is at most $c / \sqrt n$. Now use @prop:dnsk-fdd-tight.
:::

::: solution exr:dnsk-exponential-ks
1. The density of $(T_1, \ldots, T_{n+1})$ is $e^{-t_{n+1}}$ for $0 < t_1 < \cdots < t_{n+1}$. For a given $T_{n+1} = s$ it is constant in the other variables. So given $T_{n+1} = s$ the vector $(T_1, \ldots, T_n) / s$ is uniform on $0 < u_1 < \cdots < u_n < 1$, which is the law of the order statistics. This law does not depend on $s$.
2. We have $D_n = \max_i \max\big(\frac in - U_{(i)}, \, U_{(i)} - \frac{i-1}{n}\big)$. Also $0 \le \frac in - \frac{i}{n+1} = \frac{i}{n(n+1)} \le \frac{1}{n+1}$, and $0 \le \frac{i}{n+1} - \frac{i-1}{n} = \frac{n+1-i}{n(n+1)} \le \frac{1}{n+1}$. So each inner maximum differs from $\lvert U_{(i)} - \frac{i}{n+1} \rvert$ by at most $\frac{1}{n+1}$.
3. Let $S_i = T_i - i$. This is a walk with the steps $E_i - 1$. Let $\widetilde{W}_{n+1}$ be its polygon. Then
$$ \sqrt{n+1} \, \Big(\frac{T_i}{T_{n+1}} - \frac{i}{n+1}\Big) = \frac{n+1}{T_{n+1}} \Big( \widetilde{W}_{n+1}\big(\tfrac{i}{n+1}\big) - \tfrac{i}{n+1} \widetilde{W}_{n+1}(1) \Big) . $$
The functional $x \mapsto \max_t \lvert x(t) - t x(1) \rvert$ is continuous, and for a polygon the maximum is at a corner. The factor tends to $1$ almost surely. By @thm:dnsk-donsker and Slutsky's lemma the maximum over $i$ of the absolute values tends in law to $\max_t \lvert B_t - t B_1 \rvert$. By part 2 the same holds for $\sqrt n \, D_n$.
:::

::: solution exr:dnsk-embedding-rate
1. Let the levels $u < 0 < v$ be fixed. The process $B_t^4 - 6 t B_t^2 + 3 t^2$ is a martingale (@exr:ctm-second-moment). Stop it at $\rho = \tau \wedge T$. With $a = \mathbb{E}[\rho^2]$ and $b = \mathbb{E}[B_\rho^4]$ we get $3a \le b + 3a = 6 \, \mathbb{E}[\rho B_\rho^2] \le 6 \sqrt{ab}$, so $a \le 4b$. Let $T \to \infty$: $a$ increases to $\mathbb{E}[\tau^2]$, and $b \to \mathbb{E}[B_\tau^4]$ since $B_\rho$ is bounded. For $u = v = 0$ both sides are $0$. The mean over the levels gives the claim.
2. Let $D = 4 \, \mathbb{E}[\xi_1^4]$, so that $\operatorname{Var}(\tau_n) \le nD$ and $\mathbb{E}[\tau_n] = n$. Choose $K$ with $\frac{D}{K^2} \le \frac\eta2$. Then $\lvert \tau_n - n \rvert \le K \sqrt n$ up to a probability $\frac\eta2$. In this case $\lvert B_{\tau_n} - B_n \rvert$ is at most the maximum of $\lvert B_r - B_n \rvert$ over the times $r \ge 0$ with $\lvert r - n \rvert \le K \sqrt n$. Forwards and backwards from $n$ the increments form Brownian motions. So the maximum exceeds $C n^{1/4}$ with a probability of at most $8 \, \mathbb{P}(B_1 \ge C / \sqrt K)$, which is at most $\frac\eta2$ for a large $C$.
:::

::: solution exr:dnsk-limit-points
Let $a_n = S_n / (\sigma \psi(n))$. By @thm:dnsk-hartman-wintner almost surely all limit points lie in $[-1, 1]$, and $\pm 1$ are limit points. For $\varepsilon > 0$ we have $\sum_n \mathbb{P}(\lvert \xi_n \rvert > \varepsilon \sqrt n) \le \mathbb{E}[\xi_1^2] / \varepsilon^2 < \infty$. So almost surely $\xi_n / \sqrt n \to 0$ by the lemma of Borel and Cantelli. Hence
$$ \lvert a_{n+1} - a_n \rvert \le \frac{\lvert \xi_{n+1} \rvert}{\sigma \psi(n+1)} + \lvert a_n \rvert \Big(1 - \frac{\psi(n)}{\psi(n+1)}\Big) \to 0 . $$
Let $-1 < c < 1$. The sequence is below $c$ infinitely often and above $c$ infinitely often. So it passes $c$ infinitely often, with steps that tend to $0$. Hence $c$ is a limit point.
:::

::: solution exr:dnsk-donsker-paper
This is a reading task. Look for the class of functionals, for the moments that he assumes, and for the way from the finitely many times to the whole path. In our proof the central limit theorem at finitely many times and the bound for the maximum of a block are separate. Try to find the place of each in the paper.
:::

::: solution exr:dnsk-strassen
1. Let $a_k = \lvert S_k - B_k \rvert$. By @eq:dnsk-strong-approximation $a_k / \psi(k) \to 0$ almost surely. The function $\psi$ increases to $\infty$. For $3 \le k_0 < n$
$$ \frac{1}{\psi(n)} \max_{k \le n} a_k \le \frac{1}{\psi(n)} \max_{k \le k_0} a_k + \sup_{k > k_0} \frac{a_k}{\psi(k)} . $$
Let $n \to \infty$ and then $k_0 \to \infty$.
2. This is a reading task. Part 1 shows that it is enough to answer the question for Brownian motion. The answer that is usually quoted is the set of the absolutely continuous paths $x$ with $x(0) = 0$ and $\int_0^1 x'(t)^2 \, dt \le 1$. For a check, look at the time $1$. By the Cauchy-Schwarz inequality these paths have $\lvert x(1) \rvert \le 1$, and the paths $x(t) = ct$ with $\lvert c \rvert \le 1$ reach each value of $[-1, 1]$.
:::

::: solution exr:dnsk-distance
The Go test uses the exact law of the maximum (@thm:brown-walk-reflection) for the steps $\pm 1$, and $20000$ runs with seed $4$ for the steps $E - 1$.

| | $n = 10$ | $n = 100$ | $n = 1000$ |
| --- | --- | --- | --- |
| steps $\pm 1$ | 0.2461 | 0.0796 | 0.0252 |
| steps $E - 1$ | 0.247 | 0.081 | 0.024 |

The distance is close to $0.8 / \sqrt n$. It is attained at $a = 0$ or close to it. The maximum of the walk is $0$ with a positive probability, and the limit law has no atom. For the steps $\pm 1$ this probability is $\mathbb{P}(S_n = 0) + \mathbb{P}(S_n = 1)$, which is asymptotically $\sqrt{2 / (\pi n)}$ by Stirling's formula.
:::

::: solution exr:dnsk-lean
Mathlib proves the two directions as `isCompact_closure_of_isTightMeasureSet` and `isTightMeasureSet_of_isCompact_closure`. The second one needs a complete separable metric space. Lean finds these properties of $C[0, 1]$ from the imports.

```lean
import Mathlib.MeasureTheory.Measure.Prokhorov
import Mathlib.MeasureTheory.Constructions.BorelSpace.ContinuousMap
import Mathlib.Topology.ContinuousMap.Compact
open MeasureTheory

example [MeasurableSpace C(unitInterval, ℝ)] [BorelSpace C(unitInterval, ℝ)]
    (S : Set (ProbabilityMeasure C(unitInterval, ℝ))) :
    IsTightMeasureSet {((μ : ProbabilityMeasure C(unitInterval, ℝ)) :
      Measure C(unitInterval, ℝ)) | μ ∈ S} ↔ IsCompact (closure S) :=
  ⟨isCompact_closure_of_isTightMeasureSet, isTightMeasureSet_of_isCompact_closure⟩
```
:::

::: solution exr:dnsk-change-point
1. If we subtract the mean from each $x_i$, then $S_k - \frac kn S_n$ does not change. So let the mean be $0$. With the true $\sigma$ in place of $\hat\sigma$ the statistic is $h(\widetilde{W}_n)$ for the continuous functional $h(x) = \max_t \lvert x(t) - t x(1) \rvert$, since the maximum of a polygon is at a corner. @cor:dnsk-functionals gives the limit. By the strong law $\hat\sigma \to \sigma$ almost surely, and Slutsky's lemma gives the claim.
2. The mean gap is $213.4$ days and the standard deviation is $312.7$ days. The statistic is $R_{190} = 2.836$ at $k = 124$. This gap ends with the disaster of $10$ March $1890$, the date of the change in @ex:ppp-coal. The limit law is the one of @exr:dnsk-exponential-ks, with the distribution function $K(a) = 1 - 2 \sum_{k \ge 1} (-1)^{k-1} e^{-2 k^2 a^2}$. It gives the p-value $2.1 \cdot 10^{-7}$. So the gaps do not have one law. The gaps become longer after $1890$.
:::
