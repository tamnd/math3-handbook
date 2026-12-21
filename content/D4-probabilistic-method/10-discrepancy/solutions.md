---
title: Solutions
---

## Check yourself

::: answer chk:dsc-opening
1. The set $S_1$ has 3 points, so $\chi(S_1)$ is odd and the discrepancy is at least 1. The coloring $\chi = (1, -1, 1, -1, -1)$ gives $\chi(S_1) = 1$, $\chi(S_2) = -1$ and $\chi(S_3) = 0$. So $\operatorname{disc}(\mathcal{S}) = 1$.
2. The bound is $\sqrt{200 \ln 200} = 32.55$ to two places. A set of 100 points can have the sum 100, so the theorem cuts the largest possible sum to less than a third.
3. It uses $\lvert S \rvert \le n$ to replace $\exp(-2 s^2/(4 \lvert S \rvert))$ by $\exp(-s^2/(2n))$, one bound for all sets. If every set has at most $s$ points, the same proof gives $\sqrt{2 s \ln(2m)}$ (@exr:dsc-random-small-sets).
:::

::: answer chk:dsc-hadamard
1. The rows of $H_4$ are $(1, 1, 1, 1)$, $(1, -1, 1, -1)$, $(1, 1, -1, -1)$ and $(1, -1, -1, 1)$. So $S_1 = \{1, 2, 3, 4\}$, $S_2 = \{1, 3\}$, $S_3 = \{1, 2\}$ and $S_4 = \{1, 4\}$.
2. In the step $H^{\mathsf T} \mathbf{1} = n e_1$. The first column is $\mathbf{1}$, so its sum is $n$, and every other column is orthogonal to the first, so its sum is 0. This gives $(H x) \cdot \mathbf{1} = n x_1$ in @eq:dsc-hadamard-sum.
3. $(3/4)^{100} \approx 3.2 \cdot 10^{-13}$. So all random systems of 100 sets on 100 points, except a fraction less than $3.2 \cdot 10^{-13}$, have discrepancy more than $10/8$, that is, at least 2.
:::

::: answer chk:dsc-partial
1. $y = (0, 1, -1, 0)$. It has 2 colored points, the points where $\chi_1$ and $\chi_2$ differ, and $y(\{1, 2, 3\}) = 0$.
2. With $\Delta = 5/2$, @eq:dsc-box gives $B_1 = \lfloor 4/5 + 1/2 \rfloor = 1$ and $B_2 = \lfloor -3/5 + 1/2 \rfloor = -1$, so the box is $(1, -1)$. Color the points 1, 2, 3, 4 and 5 with $+1$ and the points 6 to 10 with $-1$. Then $\chi(S_1) = 5 - 1 = 4$ and $\chi(S_2) = 2 - 5 = -3$.
3. The bound is $4 \sqrt{100 \ln 20} = 69.2$, and @thm:dsc-random gives $\sqrt{200 \ln 2000} = 39.0$. Here the random bound is better. The partial coloring bound wins only in its order of growth, for large $n$ with $m/n$ fixed, and it colors only a part of the points.
:::

::: answer chk:dsc-spencer
1. Round $j$ has the same $m$ sets, cut down to $P_j$, and $n_j \le n \le m$ points.
2. After 10 rounds at most $0.9^{10} \cdot 1000 = 348.7$ points are left, so at most 348. Since $0.9^{66} \cdot 1000 = 0.955 < 1$, no point is left before round 66, and the proof stops within 66 rounds.
3. $120 + 78 \sqrt{\ln 100} = 287.4$. The bound of @thm:dsc-random is $\sqrt{2 \ln(2 \cdot 10^8)} = 6.18$, much smaller. Spencer's bound has the better order, but its constants are large (@pit:dsc-constants).
:::

::: answer chk:dsc-beck-fiala
1. For $t = 1$ the count gives $2a \le p$, so $a \le p/2 < p$ since $p \ge 1$. The theorem says $\operatorname{disc}(\mathcal{S}) \le 1$. Each point lies in at most one set, so the sets are disjoint. Color the points of each set alternately, $+1, -1, +1, \dots$; then each sum is 0 or 1.
2. Such a set is not active at the start, and $x(S) = 0$ there. The proof gives $\lvert \chi(S) \rvert < 2t$, so at most $2t - 1$. The set has at most $t$ points, so $\lvert \chi(S) \rvert \le \lvert S \rvert \le t$, a better bound for $t \ge 2$.
3. The sum of 3 odd numbers is odd, and $\lvert \chi(S) \rvert \le 3$. So the value is 1 or 3. The bound $2t - 1 = 7$ of the proof adds nothing here.
:::

::: answer chk:dsc-hereditary
1. A restriction to $J$ is the one set $J$. Its discrepancy is 0 for $\lvert J \rvert$ even and 1 for $\lvert J \rvert$ odd. A set $J$ of one point gives 1, so $\operatorname{herdisc}(\mathcal{S}) = 1$.
2. Here $H = 1$. The entries $1/2$ are odd multiples of $2^{-1}$, so $J = \{1, 2\}$. The restriction is the one set $\{1, 2\}$, and $z = (1, -1, 0)$ gives $z(S_1 \cap J) = 0$. Then $w' = w + z/2 = (1, 0, 0)$. The case $k = 0$ keeps $x_1 = 1$ and colors $\{2, 3\}$ with discrepancy at most 1, for example $x = (1, 1, -1)$. Then $x(S_1) - w(S_1) = 1 - 1 = 0$, so $E(x, w) = 0 \le 3/2$.
3. The four sets of one point; $\{1, 2\}$, $\{2, 3\}$, $\{3, 4\}$, $\{1, 3\}$, $\{2, 4\}$, $\{1, 4\}$; $\{1, 2, 3\}$, $\{2, 3, 4\}$; and $\{1, 2, 3, 4\}$. That is $4 + 6 + 2 + 1 = 13$.
:::

::: answer chk:dsc-algorithms
1. For $c = 4 \sqrt{\ln 16}$ we have $c^2/16 = \ln 16$, so $n \exp(-c^2/16) = n/16$, with equality. And $c = 4 \sqrt{2.7726} = 6.66$.
2. At that point the coordinate $x_1$ is frozen and the set is tight. The vectors $(1, 0)$ and $(1, 1)$ span $\mathbb{R}^2$, so no direction of a step is left. The point $(1, -1/2)$ is a vertex of the polytope.
3. The step $\tau u$ is orthogonal to the vector $v_i$ of zeros and ones of each tight set. So $x(S_i) = x \cdot v_i$ does not change.
:::

## Exercises

::: solution exr:dsc-subsets-four
Let a coloring of $[n]$ have $p$ points with $+1$ and $n - p$ with $-1$. The set of the points with $+1$ has the sum $p$, and the set of the points with $-1$ has the sum $-(n - p)$. So the discrepancy is at least $\max(p, n - p) \ge \lceil n/2 \rceil$. For $p = \lceil n/2 \rceil$ each sum lies between $-(n - p)$ and $p$, so each $\lvert \chi(S) \rvert \le \lceil n/2 \rceil$. So the discrepancy is $\lceil n/2 \rceil$, and for $n = 4$ it is 2.
:::

::: solution exr:dsc-set-sums
The sums are $\chi(S_1) = 1 - 1 - 1 = -1$, $\chi(S_2) = -1 + 1 - 1 = -1$, $\chi(S_3) = 1 + 1 + 1 = 3$ and $\chi(S_4) = -1 + 1 - 1 = -1$. So $\operatorname{disc}(\mathcal{S}, \chi) = 3$. The coloring $(1, 1, -1, -1, 1, -1)$ gives the sums $1, -1, 1, -1$, so it has discrepancy 1. Each set has 3 points, so each sum is odd and never 0.
:::

::: solution exr:dsc-sylvester-four
$H_4$ has the rows $(1, 1, 1, 1)$, $(1, -1, 1, -1)$, $(1, 1, -1, -1)$ and $(1, -1, -1, 1)$. Each column has 4 entries $\pm 1$, so its squared length is 4, and two different columns agree in exactly 2 places, so their dot product is 0. Thus $H_4^{\mathsf T} H_4 = 4 I$.

The sets are $S_1 = \{1, 2, 3, 4\}$, $S_2 = \{1, 3\}$, $S_3 = \{1, 2\}$ and $S_4 = \{1, 4\}$. Each has an even number of points, so each sum is even. A sum 0 on $S_2$, $S_3$ and $S_4$ needs $x_3 = x_2 = x_4 = -x_1$, and then $\chi(S_1) = -2 x_1 \ne 0$. So the discrepancy is at least 2. The coloring $(1, -1, -1, -1)$ gives the sums $-2, 0, 0, 0$, so the discrepancy is 2. The theorem gives the bound $\sqrt{4}/2 = 1$.
:::

::: solution exr:dsc-progression-count
In $[5]$ there are 5 sets of one point. With step 1 there are $4 + 3 + 2 + 1 = 10$ progressions of 2 to 5 points. With step 2 there are $\{1, 3\}$, $\{2, 4\}$, $\{3, 5\}$ and $\{1, 3, 5\}$. With step 3 there are $\{1, 4\}$ and $\{2, 5\}$, and with step 4 there is $\{1, 5\}$. The total is $5 + 10 + 4 + 2 + 1 = 22$. A set $\{a, b\}$ with $a < b$ is the progression with first point $a$, step $b - a$ and 2 points. So each of the $n(n - 1)/2$ sets of two points is in $\mathcal{P}_n$.
:::

::: solution exr:dsc-binary-numbers
$h(0.1) = 0.1 \log_2 10 + 0.9 \log_2 (10/9) = 0.469$ and $h(0.2) = 0.2 \log_2 5 + 0.8 \log_2 (5/4) = 0.722$, to three places. The inequality $0.6 n - 1 > 0.469 n$ is $0.131 n > 1$, so $n > 7.63$, and the least $n$ is 8. The ball of radius 2 in $\{-1, 1\}^{20}$ has $\binom{20}{0} + \binom{20}{1} + \binom{20}{2} = 1 + 20 + 190 = 211$ points. The bound is $2^{20 h(0.1)} = 2^{9.38} \approx 666$, about three times the count.
:::

::: solution exr:dsc-random-small-sets
Follow the proof of @thm:dsc-random with $t = \sqrt{2 s \ln(2m)}$. For a nonempty set $S$, Hoeffding's inequality gives $\mathbb{P}(\chi(S) \ge \sigma) \le \exp(-\sigma^2/(2 \lvert S \rvert)) \le \exp(-\sigma^2/(2s))$ for $\sigma > 0$. The integer step with $\sigma = \lfloor t \rfloor + 1 > t$ gives $\mathbb{P}(\lvert \chi(S) \rvert > t) < 2 e^{-t^2/(2s)} = 1/m$. The union bound over the $m$ sets finishes the proof.

For $m = 10^6$ and $s = 100$ the bound is $\sqrt{200 \ln(2 \cdot 10^6)} = 53.9$. For sets of any size on $n = 10^6$ points, @thm:dsc-random gives $\sqrt{2 \cdot 10^6 \ln(2 \cdot 10^6)} = 5387$, a hundred times more.
:::

::: solution exr:dsc-binomial-lower
Let $p_i = \binom{n}{i} \alpha^i (1 - \alpha)^{n - i}$ for $0 \le i \le n$. These numbers are positive and their sum is $(\alpha + 1 - \alpha)^n = 1$. For $i < n$,
$$ \frac{p_{i+1}}{p_i} = \frac{(n - i) \alpha}{(i + 1)(1 - \alpha)} , $$
and this is at least 1 exactly when $i \le n \alpha - (1 - \alpha) = k - 1 + \alpha$. So $p_{i+1} \ge p_i$ for $i \le k - 1$, and $p_{i+1} < p_i$ for $i \ge k$. Thus $p_k$ is the largest of the $n + 1$ numbers, and $p_k \ge 1/(n + 1)$. Since $\alpha^k (1 - \alpha)^{n - k} = 2^{n (\alpha \log_2 \alpha + (1 - \alpha) \log_2 (1 - \alpha))} = 2^{-h(\alpha) n}$, we get $\binom{n}{k} \ge 2^{h(\alpha) n}/(n + 1)$.

So for $\alpha \le 1/2$ the bound of @prop:dsc-binomial-sum is correct up to a factor $n + 1$. No smaller number than $h(\alpha)$ can replace $h(\alpha)$ in the exponent.
:::

::: solution exr:dsc-hadamard-weak
With only $(s + x_1)^2 \ge 0$, @eq:dsc-hadamard-sum gives $\lVert 2 A x \rVert^2 \ge n^2 - n$. The largest of the $n$ squares $(2 (A x)_i)^2$ is at least the mean $n - 1$, so some set has $\lvert \chi(S_i) \rvert \ge \sqrt{n - 1}/2$. Next, $\sqrt{n - 1} \ge \sqrt{n} - 1$: for $n \ge 1$ both sides are at least 0, and the squares give $n - 1 \ge n - 2 \sqrt{n} + 1$, that is, $\sqrt{n} \ge 1$. For $H_8$, @thm:dsc-hadamard-lower gives $\operatorname{disc} \ge \sqrt{8}/2 = 1.41$. The discrepancy is an integer, so it is at least 2.
:::

::: solution exr:dsc-disc-lindisc
A coloring of $[n]$ has $\chi([n]) \equiv n \pmod 2$, and $\lvert \chi([n]) \rvert \le 1$ is possible. So $\operatorname{disc} = 0$ for $n$ even and $\operatorname{disc} = 1$ for $n$ odd. A restriction to $J$ is the one set $J$, with discrepancy 0 or 1, and a set $J$ of one point gives 1. So $\operatorname{herdisc} = 1$.

For $\operatorname{lindisc}$, let $w \in [-1, 1]^n$. The sums $\sum_j x_j$ take all the values $-n, -n + 2, \dots, n$, and $\sum_j w_j$ lies in $[-n, n]$. So some $x$ has $\lvert \sum_j (x_j - w_j) \rvert \le 1$, and $\operatorname{lindisc} \le 1$. For even $n$ we get $\operatorname{disc} = 0 < 1 = \operatorname{herdisc}$, and $\operatorname{lindisc} = 1$ by the next paragraph.

Let $S$ be a nonempty set of a system, with a point $j_0 \in S$. Let $w_{j_0} = 0$ and $w_j = 1$ for $j \ne j_0$. For every $x$,
$$ \sum_{j \in S} (x_j - w_j) = x_{j_0} + \sum_{j \in S, \, j \ne j_0} (x_j - 1) . $$
Each term $x_j - 1$ is 0 or $-2$, so the sum is odd and its absolute value is at least 1. So $\operatorname{lindisc}(\mathcal{S}) \ge 1$.
:::

::: solution exr:dsc-lindisc-start
Let $x_j = w_j$ where $w_j = \pm 1$. Let $J_1$ be the set of the $j$ with $w_j = \pm 1/2$. If $J_1$ is not empty, take a coloring $z$ of $\mathcal{S}|_{J_1}$ with discrepancy at most $H$, and let $w'_j = w_j + z_j/2$ for $j \in J_1$ and $w'_j = w_j$ otherwise. Then $w'_j \in \{-1, 0, 1\}$, and
$$ \Bigl\lvert \sum_{j \in S_i} (w'_j - w_j) \Bigr\rvert = \frac{\lvert z(S_i \cap J_1) \rvert}{2} \le \frac{H}{2} . $$
Let $x_j = w'_j$ where $w'_j = \pm 1$. Let $J_0$ be the set of the $j$ with $w'_j = 0$. If $J_0$ is not empty, color it by a coloring of $\mathcal{S}|_{J_0}$ with discrepancy at most $H$. Then $\lvert \sum_{j \in S_i} (x_j - w'_j) \rvert = \lvert x(S_i \cap J_0) \rvert \le H$. Together, $\lvert \sum_{j \in S_i} (x_j - w_j) \rvert \le H + H/2 = 3H/2$. This is the case $k = 1$ of the claim in the proof of @thm:dsc-lindisc.
:::

::: solution exr:dsc-lean-choose
```lean
import Mathlib.Data.Nat.Choose.Bounds
import Mathlib.Data.Nat.Choose.Sum
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic

open Nat Finset

/-- A binomial coefficient is at most `n ^ k / k!`, over the reals. -/
example (n k : ℕ) : (n.choose k : ℝ) ≤ (n : ℝ) ^ k / (k ! : ℝ) := by
  exact_mod_cast Nat.choose_le_pow_div k n

/-- In the natural numbers, a binomial coefficient is at most `n ^ k`. -/
example (n k : ℕ) : n.choose k ≤ n ^ k :=
  Nat.choose_le_pow n k

/-- The sum of the binomial coefficients up to `k` is at most the sum of `n ^ i / i!`. -/
example (n k : ℕ) :
    (∑ i ∈ range (k + 1), (n.choose i : ℝ)) ≤ ∑ i ∈ range (k + 1), (n : ℝ) ^ i / (i ! : ℝ) := by
  apply sum_le_sum
  intro i _
  exact_mod_cast Nat.choose_le_pow_div i n

/-- The number of points of the Hamming ball of radius 2 in a cube of dimension 20. -/
example : ∑ i ∈ range 3, (20 : ℕ).choose i = 211 := by
  decide
```

The code was checked with Lean 4.36.0 and Mathlib. The bound $\binom{n}{k} \le n^k/k!$ is weaker than @prop:dsc-binomial-sum for $k$ near $n/10$. For $n = 20$ and $k = 2$ it gives $1 + 20 + 200 = 221$, close to the count 211.
:::

::: solution exr:dsc-compute-walk
We drew the system with `RandomSystem(200, 200, 0.5, rng)` and the generator PCG seeded with $(2026, 1)$. Other seeds give other numbers.

1. Twenty random colorings, with the seeds $(s, 1)$ for $s = 1, \dots, 20$, had discrepancies with the mean $25.50$, the least 18 and the largest 42. The bound of @thm:dsc-random is $\sqrt{400 \ln 400} = 48.95$.
2. The greedy coloring had discrepancy 18.
3. The largest degree was $t = 123$, and the floating coloring had discrepancy 123, below its bound $2t - 1 = 245$. The bound of @thm:dsc-beck-fiala is weak for dense systems, and the coloring follows it.
4. The walk with $\gamma = 0.05$ and the seeds 1 to 5 gave the discrepancies 16, 19, 14, 16, 19 for $\delta = \sqrt{200}/2$ (mean $16.80$). They gave 17, 19, 21, 21, 13 for $\delta = \sqrt{200}$ (mean $18.20$), and 24, 30, 18, 20, 27 for $\delta = 2 \sqrt{200}$ (mean $23.80$).

The walk with the smallest $\delta$ was best on average, and the greedy coloring was close. Both were about a third of the bound of @thm:dsc-random. A large $\delta$ lets the sums grow before any set is tight, and the mean for $\delta = 2 \sqrt{200}$ was close to the mean of the random colorings.
:::

::: solution exr:dsc-box-count-r
Follow the proof of @prop:dsc-box-count with the same set $T$, so $\lvert T \rvert \le 2^{cn}$. Now $\mathbb{E}[L] \le cn/r$, and Markov's inequality gives $\mathbb{P}(B \notin T) \le \mathbb{P}(L \ge cn) \le 1/r$. So at least $(1 - 1/r) 2^n$ colorings have their box in $T$. For $r > 1$ this number is positive, so $T$ is not empty. By the pigeonhole principle some box in $T$ holds at least $(1 - 1/r) 2^n / 2^{cn} = (1 - 1/r) \, 2^{(1 - c) n}$ colorings. For $r = 2$ this is $2^{(1 - c) n - 1}$.
:::

::: solution exr:dsc-partial-fifth
Use the boxes with $\Delta = \lambda \sqrt{n}$ and the weights of the proof of @lem:dsc-partial-general. The bound on $\mathbb{E}[\log_2 (1/w(B_i))]$ there does not use @eq:dsc-partial-condition, so the sum over the $m$ sets is at most $n/10 = cn/2$ with $c = 1/5$. By @prop:dsc-box-count some box holds at least $2^{0.8 n - 1}$ colorings.

For $n \ge 13$ we have $0.078 n \ge 1.014 > 1$, so $0.8 n - 1 > 0.722 n > h(0.2) n$. Let $\chi_1$ be a coloring in the box. By @prop:dsc-binomial-sum with $\alpha = 1/5$, at most $2^{h(0.2) n}$ colorings lie at Hamming distance at most $n/5$ from $\chi_1$. The box holds more, so some $\chi_2$ in the box has $d_H(\chi_1, \chi_2) > n/5$. Then $y = (\chi_1 - \chi_2)/2$ colors more than $n/5$ points and has $\lvert y(S_i) \rvert < \lambda \sqrt{n}$ for each $i$.
:::

::: solution exr:dsc-beck-fiala-lindisc
Run the proof of @thm:dsc-beck-fiala from $x = w$. The points with $w_j = \pm 1$ are fixed at the start. The rule is: every active set has $x(S) = w(S)$, and it holds at the start. The count $a(t + 1) \le tp$ does not depend on $x$, so the homogeneous system has a solution $z \ne 0$, and each move keeps $z(S) = 0$ for the active sets. So the rule holds after each move, and after at most $n$ moves $x$ is a coloring.

Take a set $S$ and the first moment at which it is not active. At that moment $x(S) = w(S)$. From then on only the at most $t$ floating points of $S$ change, each by less than 2. So $\lvert \sum_{j \in S} (x_j - w_j) \rvert < 2t$. This holds for every $w$, and the maximum in @eq:dsc-lindisc is attained, so $\operatorname{lindisc}(\mathcal{S}) < 2t$.

Each restriction $\mathcal{S}|_J$ has every point in at most $t$ sets. So @thm:dsc-beck-fiala gives $\operatorname{herdisc}(\mathcal{S}) \le 2t - 1$, and @thm:dsc-lindisc gives $\operatorname{lindisc}(\mathcal{S}) \le 4t - 2$. The direct bound is better: $2t < 4t - 2$ for $t \ge 2$, and for $t = 1$ the direct bound is strict.
:::

::: solution exr:dsc-intervals
Let $P_0 = 0$, and suppose that $P_{k-1} \in [-1, 1]$. Then $P_{k-1} - w_k \in [-2, 2]$. If $P_{k-1} - w_k \le 0$, let $x_k = 1$, so that $P_k = P_{k-1} - w_k + 1 \in [-1, 1]$. Otherwise let $x_k = -1$, so that $P_k \in (-1, 1]$. So every $P_k$ lies in $[-1, 1]$. The interval $\{a, \dots, b\}$ has
$$ \sum_{j=a}^{b} (x_j - w_j) = P_b - P_{a-1} \in [-2, 2] . $$
So the minimum in @eq:dsc-lindisc is at most 2 for each $w$, and $\operatorname{lindisc}(\mathcal{S}) \le 2$. For $w = 0$ the interval $\{1\}$ has $\lvert x_1 - w_1 \rvert = 1$ for every $x$, so $\operatorname{lindisc}(\mathcal{S}) \ge 1$.
:::

::: hint exr:dsc-six
Let $f(\lambda) = e^{-\lambda^2/2} (\lambda^2/\ln 2 + 6)$. Its derivative is $\lambda e^{-\lambda^2/2} (2/\ln 2 - \lambda^2/\ln 2 - 6) < 0$, so $f$ decreases, and $f(2) = 1.59$. For $m = n$ and $t = n_j/n \le 1$, the condition of @exr:dsc-partial-fifth in round $j$ is $f(\lambda) \le t/10$. Let $\lambda(t)$ be the root of $f(\lambda) = t/10$; then $\lambda(t) > 2$ and $\lambda(1) = 3.277$. Round $j$ adds less than $\lambda(t_j) \sqrt{n_j} = F(t_j) \sqrt{n}$ to each sum, with $F(t) = \lambda(t) \sqrt{t}$.

Run the rounds while $n_j \ge 13$. Then $n_{j+1} \le 0.8 n_j$ and $t_j \le 0.8^j$. With $u = \lambda^2$, the relation $\ln f = \ln t - \ln 10$ gives $t \, du/dt = -1/(1/2 - 1/(u + 6 \ln 2))$, which is at least $-2.7$ for $u \ge 4$. So $d(u t)/dt = u + t \, du/dt > 0$, and $F$ increases. A computer sum gives $\sum_{j \ge 0} F(0.8^j) = 36.33$. When at most 12 points are left, color them in any way; this changes each sum by at most 12. The total is less than $36.33 \sqrt{n} + 12$, which is less than $40 \sqrt{n}$ for $n \ge 11$.
:::

::: hint exr:dsc-beck-fiala-matrix
Run the floating coloring from $x = w$. Call a row $i$ active if $\sum_{j \in F} \lvert a_{ij} \rvert > 1$, where $F$ is the set of floating points, and keep $(A (x - w))_i = 0$ for the active rows. The sum of $\lvert a_{ij} \rvert$ over the active rows and $j \in F$ is more than $a$ and at most $p$, so $a < p$, and a move exists as in the proof of @thm:dsc-beck-fiala. After a row stops being active, its floating points carry a total weight at most 1, and each changes by less than 2. So the row changes by less than 2. For the theorem, apply this to the incidence matrix divided by $t$, with $w = 0$. Then $\lvert \chi(S) \rvert < 2t$ [@beckfiala1981].
:::
