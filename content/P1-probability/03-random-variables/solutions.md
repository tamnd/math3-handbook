---
title: Solutions
---

## Check yourself

::: answer chk:rv-random-variables
1. $\{X = 1\} = \{\mathrm{HTT}, \mathrm{THT}, \mathrm{TTH}\}$ and $\{Y = 2\} = \{\mathrm{THH}, \mathrm{THT}\}$. The event $\{X = Y\}$ is $\{\mathrm{TTT}, \mathrm{HTT}, \mathrm{THH}\}$, with the common values 0, 1 and 2, so $\mathbb{P}(X = Y) = \frac38$.
2. $X$ is not a random variable, because $\{X \le 1\} = \{1\}$ is not in $\mathcal{F}$. $Y$ takes the value 1 on $\{1, 2\}$ and 2 on $\{3, 4\}$, so each set $\{Y \le y\}$ is $\varnothing$, $\{1, 2\}$ or $\Omega$, and $Y$ is a random variable. The constant $Z$ is a random variable, since $\{Z \le z\}$ is $\varnothing$ or $\Omega$.
3. The one-point set $\{x\} = [x, x]$ is a closed interval, so a Borel set, and $\{X = x\} = X^{-1}(\{x\})$. Without Borel sets: $\{X = x\} = \{X \le x\} \setminus \bigcup_n \{X \le x - \frac1n\}$.
:::

::: answer chk:rv-distributions
1. $\mu_S(\{2, 3, 12\}) = \frac{1 + 2 + 1}{36} = \frac19$, and $\mu_S([0, 4.5]) = \mathbb{P}(S \le 4) = \frac{1 + 2 + 3}{36} = \frac16$.
2. $\mu_X([0.5, 1]) = \mathbb{P}(\frac14 \le \omega \le \frac12) = \frac14$ and $\mu_X([1, 5]) = \mathbb{P}(\omega \ge \frac12) = \frac12$. Yes: for each interval $I$, $\mu_X(I)$ is half the length of $I \cap [0, 2]$. So $\mu_X$ and the uniform probability on $[0, 2]$ have the same distribution function, and by @thm:cdf-determines-distribution they are equal.
3. For example $X(\omega) = \omega$ and $Y(\omega) = 7 - \omega$. Both are uniform on $\{1, \ldots, 6\}$, but $X(1) = 1$ and $Y(1) = 6$.
:::

::: answer chk:rv-distribution-functions
1. $F$ is 0 on $(-\infty, 1)$, $\frac12$ on $[1, 2)$, $\frac56$ on $[2, 4)$ and 1 on $[4, \infty)$. So $F(3) = \frac56$, $F(4) = 1$ and $F(4-) = \frac56$.
2. $\mathbb{P}(1 < T \le 2) = F(2) - F(1) = e^{-1} - e^{-2} \approx 0.233$. From $e^{-t} = \frac12$ we get $t = \ln 2 \approx 0.693$.
3. $G$ is one: it is continuous and increasing, with the limits 0 and 1. $H$ is not, because it decreases on $[\frac{\pi}{2}, \frac{3\pi}{2}]$ and has no limit at $\pm \infty$.
:::

::: answer chk:rv-discrete
1. $\sum_{k \ge 0} 3^{-k} = \frac32$, so $c = \frac23$. Then $\mathbb{P}(X \ge 2) = \frac23 \sum_{k \ge 2} 3^{-k} = \frac23 \cdot \frac19 \cdot \frac32 = \frac19$.
2. $\mathbb{P}(X \in \{0, 2, 4\}) = \frac{1 + 6 + 1}{16} = \frac12$.
3. $\max(X, \frac12)$ is not discrete. It has the value $\frac12$ with the probability $\frac12$, but each countable set $S$ has $\mathbb{P}(X \in S \cap (\frac12, 1]) = 0$, so $\mathbb{P}(\max(X, \frac12) \in S) \le \frac12$. The integer part $\lfloor 10X \rfloor$ is discrete, with the values $0, 1, \ldots, 10$.
:::

::: answer chk:rv-densities
1. $\int_{-\infty}^{\infty} e^{-2\lvert x \rvert} \, dx = 2 \cdot \frac12 = 1$, so $c = 1$. Then $\mathbb{P}(X > 1) = \int_1^\infty e^{-2x} \, dx = \frac{e^{-2}}{2} \approx 0.068$.
2. $f(x) = 3x^2$ on $[0, 1]$ and $f = 0$ elsewhere. $\mathbb{P}(\frac12 < X < 1) = 1 - \frac18 = \frac78$.
3. No. $\mathbb{P}(\min(T, 1) = 1) = \mathbb{P}(T \ge 1) = e^{-1} > 0$, and a random variable with a density gives each point the probability 0.
:::

::: answer chk:rv-transformations
1. $Y$ is uniform on $[2, 5]$, with the density $\frac13$ there and 0 elsewhere.
2. For $y \ge 0$, $\mathbb{P}(\sqrt{X} \le y) = \mathbb{P}(X \le y^2) = 1 - e^{-y^2}$. For $y < 0$ it is 0.
3. $p(0) = 0.2$, $p(1) = 0.1 + 0.3 = 0.4$ and $p(2) = 0.4$.
:::

::: answer chk:rv-quantiles
1. $F^{-1}(u) = a + (b - a) u$ for $0 < u < 1$.
2. $F_X^{-1}(u) = 1$ for $0 < u \le \frac12$, $F_X^{-1}(u) = 2$ for $\frac12 < u \le \frac56$, and $F_X^{-1}(u) = 4$ for $\frac56 < u < 1$. Each $m \in [1, 2]$ is a median: $\mathbb{P}(X \le m) \ge \frac12$ and $\mathbb{P}(X \ge m) \ge \frac12$. A number above 2 has $\mathbb{P}(X \ge m) \le \frac16$.
3. The $2n = 8$ numbers are $0.25 - 0.1$ and $0.1 - 0$ at $0.1$, $0.5 - 0.5$ and $0.5 - 0.25$ at $0.5$, $0.75 - 0.6$ and $0.6 - 0.5$ at $0.6$, $1 - 0.9$ and $0.9 - 0.75$ at $0.9$. The largest is $D_4 = 0.25$, immediately to the left of $0.5$.
:::

## Exercises

::: solution exr:rv-cdf-die
1. $F_X(x) = 0$ for $x < 1$, $F_X(x) = \frac{\lfloor x \rfloor}{6}$ for $1 \le x < 6$, and $F_X(x) = 1$ for $x \ge 6$. The graph is a staircase with six steps of height $\frac16$.
2. $\mathbb{P}(2 < X \le 4) = F(4) - F(2) = \frac13$. $\mathbb{P}(X < 3.5) = F(3.5) = \frac12$, since there is no jump at 3.5. $\mathbb{P}(X \ge 5) = 1 - F(5-) = 1 - \frac46 = \frac13$.
3. $Y$ takes the values 2, 1, 0, 1, 2, 3 for $X = 1, \ldots, 6$. So $p_Y(0) = \frac16$, $p_Y(1) = \frac26$, $p_Y(2) = \frac26$ and $p_Y(3) = \frac16$. $F_Y$ is 0 on $(-\infty, 0)$, $\frac16$ on $[0, 1)$, $\frac12$ on $[1, 2)$, $\frac56$ on $[2, 3)$ and 1 on $[3, \infty)$.
:::

::: solution exr:rv-density-constant
1. $\int_0^2 x^2 \, dx = \frac83$, so $c = \frac38$.
2. $F(x) = 0$ for $x < 0$, $F(x) = \frac{x^3}{8}$ for $0 \le x \le 2$, and $F(x) = 1$ for $x > 2$.
3. $\mathbb{P}(X > 1) = 1 - \frac18 = \frac78$. $\mathbb{P}(X = 1) = 0$, as for each point. The median solves $\frac{m^3}{8} = \frac12$, so $m = 4^{1/3} \approx 1.587$.
:::

::: solution exr:rv-events-preimage
1. For $\omega = 1, \ldots, 6$ the values are 4, 1, 0, 1, 4, 9. So $p_X(0) = \frac16$, $p_X(1) = \frac13$, $p_X(4) = \frac13$ and $p_X(9) = \frac16$.
2. $\{X \le 1\} = \{2, 3, 4\}$, with the probability $\frac12$. $\{X = 4\} = \{1, 5\}$, with the probability $\frac13$. $\{X \in (0.5, 5)\} = \{1, 2, 4, 5\}$, with the probability $\frac23$.
3. $B = \{4\}$ works. There is no Borel set, and no set at all, with $\{X \in B\} = \{1\}$: if $\{X \in B\}$ contains 1, then $4 \in B$, and so it contains 5 too. A set of the form $\{X \in B\}$ is a union of the sets $\{3\}$, $\{2, 4\}$, $\{1, 5\}$ and $\{6\}$.
:::

::: solution exr:rv-cdf-check
1. Yes. It is continuous and increasing, with the limits 0 and 1. It has no jumps, and its derivative $\frac{e^{-x}}{(1 + e^{-x})^2}$ is a density.
2. No. At 0 it is not continuous from the right: $F(0) = 0$ but $F(x) = 1$ for all $x > 0$. With $F(0) = 1$ it would be the distribution function of the constant 0.
3. Yes. It has no jumps, and $\frac{1}{\pi(1 + x^2)}$ is a density.
4. Yes. It is nondecreasing and continuous from the right, with the limits 0 and 1. It jumps by $\frac14$ at 0 and by $1 - \frac12 = \frac12$ at 1. Because of the jumps it has no density.
5. Yes. As $x \to -\infty$, $e^{-x} \to \infty$ and $F(x) \to 0$; as $x \to \infty$, $F(x) \to e^0 = 1$. It is increasing and continuous, and $e^{-x} e^{-e^{-x}}$ is a density.
:::

::: solution exr:rv-pmf-constant
1. The partial sums telescope: $\sum_{k=1}^{n} \big(\frac1k - \frac{1}{k+1}\big) = 1 - \frac{1}{n+1} \to 1$. So $c = 1$.
2. In the same way $\mathbb{P}(X \ge n) = \sum_{k \ge n} \big(\frac1k - \frac{1}{k+1}\big) = \frac1n$.
3. $\mathbb{P}(X \le n) = 1 - \frac{1}{n+1} \ge 0.99$ holds when $n + 1 \ge 100$, so $n = 99$.
:::

::: solution exr:rv-linear-density
1. Since $a < 0$, dividing by $a$ turns the inequality around: $\{aX + b \le y\} = \{X \ge \frac{y - b}{a}\}$. So $F_Y(y) = 1 - \mathbb{P}(X < \frac{y - b}{a}) = 1 - F_X\big(\frac{y - b}{a} -\big)$, by part 4 of @thm:cdf-properties.
2. For $a > 0$ this is @ex:rv-linear. For $a < 0$, $F_X$ is continuous, so $F_Y(y) = 1 - F_X(\frac{y - b}{a})$. By part 3 of @prop:rv-density-facts and the chain rule, $F_Y$ has the continuous derivative $-\frac1a f_X(\frac{y - b}{a}) = \frac{1}{\lvert a \rvert} f_X(\frac{y - b}{a})$ everywhere, and the converse in @prop:rv-density-facts makes it a density.
3. By part 1 with $a = -1$ and $b = 0$, and since $F$ is continuous, $F_{-X}(y) = 1 - F(-y) = \int_{-y}^{\infty} f(t) \, dt$. The substitution $t = -s$ turns this into $\int_{-\infty}^{y} f(-s) \, ds = \int_{-\infty}^{y} f(s) \, ds = F(y)$. So $-X$ has the distribution function $F$, and by @thm:cdf-determines-distribution the same distribution as $X$.
:::

::: solution exr:rv-square-density
1. For $y \ge 0$, $\{X^2 \le y\} = \{-\sqrt y \le X \le \sqrt y\}$, and $\mathbb{P}(-\sqrt y \le X \le \sqrt y) = F_X(\sqrt y) - F_X(-\sqrt y)$, because $\mathbb{P}(X = -\sqrt y) = 0$.
2. For $y > 0$ the chain rule and part 3 of @prop:rv-density-facts give
$$ F_Y'(y) = f_X(\sqrt y) \cdot \frac{1}{2\sqrt y} - f_X(-\sqrt y) \cdot \Big( -\frac{1}{2\sqrt y} \Big) = \frac{f_X(\sqrt y) + f_X(-\sqrt y)}{2\sqrt y} , $$
and this is continuous on $(0, \infty)$. $F_Y$ is continuous, and 0 on $(-\infty, 0]$. By the converse in @prop:rv-density-facts, with the one exceptional point 0, the formula is a density. For $X$ uniform on $[-1, 1]$, with $f_X = \frac12$ there, it gives $\frac{1}{2\sqrt y}$ for $0 < y < 1$ and 0 for $y > 1$, as in @ex:rv-square. That $f_X$ has jumps at $\pm 1$ only adds the exceptional point $y = 1$.
3. For $y > 0$, $f_T(\sqrt y) = e^{-\sqrt y}$ and $f_T(-\sqrt y) = 0$, so $f_{T^2}(y) = \frac{e^{-\sqrt y}}{2\sqrt y}$. The derivative of $F_Y$ at $y > 0$ uses $f_T$ only near $\pm \sqrt y$, which are not 0, and $f_T$ is continuous there.
:::

::: solution exr:rv-max-uniforms
1. The maximum is at most $x$ exactly when each $U_i$ is at most $x$. By independence, $F_M(x) = \mathbb{P}(U_1 \le x) \cdots \mathbb{P}(U_n \le x) = x^n$ for $0 \le x \le 1$, with $F_M = 0$ to the left and $F_M = 1$ to the right. A density is $n x^{n-1}$ on $[0, 1]$.
2. $\{L > x\} = \{U_1 > x\} \cap \cdots \cap \{U_n > x\}$. The complements of independent events are independent (@prop:cp-independent-complements), so $\mathbb{P}(L > x) = (1 - x)^n$ and $F_L(x) = 1 - (1 - x)^n$ on $[0, 1]$. A density is $n (1 - x)^{n-1}$ on $[0, 1]$.
3. $\mathbb{P}(M > 0.9) = 1 - 0.9^{10} \approx 0.651$ and $\mathbb{P}(L > 0.1) = 0.9^{10} \approx 0.349$.
4. The densities $1$, $2x$ and $5x^4$ put more and more of the probability near 1. The maximum of many uniform points is close to 1 with a high probability.
:::

::: solution exr:rv-products
1. For $y < 0$, $\{X^2 \le y\} = \varnothing$. For $y \ge 0$, $\{X^2 \le y\} = \{X \le \sqrt y\} \setminus \{X < -\sqrt y\}$, and $\{X < x\} = \bigcup_n \{X \le x - \frac1n\}$ is an event. So $X^2$ is a random variable by @prop:rv-halflines.
2. By @prop:rv-sums, $X + Y$ and $X - Y = X + (-1) Y$ are random variables. By part 1, so are their squares, and @prop:rv-sums again gives the random variable $\frac14 \big( (X + Y)^2 - (X - Y)^2 \big) = XY$.
3. Let $g(t) = \frac1t$ for $t \ne 0$ and $g(0) = 0$. It is continuous except at one point, so $g(Y)$ is a random variable, as remarked after @prop:rv-function-of-rv. Then $X / Y = X \cdot g(Y)$ is a random variable by part 2.
:::

::: solution exr:rv-broken-stick
1. The shorter piece is $S = \min(U, 1 - U)$. For $0 \le s \le \frac12$, $\{S \le s\} = \{U \le s\} \cup \{U \ge 1 - s\}$, with the probability $2s$. So $S$ is uniform on $[0, \frac12]$. For $\frac12 \le x \le 1$, $\mathbb{P}(L \le x) = \mathbb{P}(S \ge 1 - x) = 1 - 2(1 - x) = 2x - 1$, so $L$ is uniform on $[\frac12, 1]$.
2. The map $s \mapsto \frac{s}{1 - s}$ is increasing on $[0, \frac12]$, and $\frac{s}{1 - s} \le r$ means $s \le \frac{r}{1 + r}$. So for $0 \le r \le 1$,
$$ F_R(r) = \mathbb{P}\Big(S \le \frac{r}{1 + r}\Big) = \frac{2r}{1 + r} , $$
with $F_R = 0$ for $r < 0$ and $F_R = 1$ for $r > 1$. A density is $\frac{2}{(1 + r)^2}$ on $[0, 1]$.
3. $\frac{2r}{1 + r} = \frac12$ gives $r = \frac13$. The medians of $S$ and $L$ are $\frac14$ and $\frac34$, with the ratio $\frac13$ too. The reason is that $R$, $S$ and $L$ are monotone functions of one random variable $S$. In general the median of a ratio is not the ratio of the medians.
:::

::: solution exr:rv-lean-cdf-limits
The first statement is the pair of the two Mathlib theorems. In the file `Mathlib/Probability/CDF.lean` the measure is an explicit argument. For the second, the limit at $\infty$ says that $\frac12 < F(x)$ holds for all large $x$, since $(\frac12, \infty)$ is a neighbourhood of 1, and a property that holds for all large $x$ holds for some $x$.

```lean
open MeasureTheory ProbabilityTheory Filter Topology

example (μ : Measure ℝ) [IsProbabilityMeasure μ] :
    Tendsto (cdf μ) atTop (𝓝 1) ∧ Tendsto (cdf μ) atBot (𝓝 0) :=
  ⟨tendsto_cdf_atTop μ, tendsto_cdf_atBot μ⟩

example (μ : Measure ℝ) [IsProbabilityMeasure μ] :
    ∃ x : ℝ, 1 / 2 < cdf μ x :=
  ((tendsto_cdf_atTop μ).eventually (lt_mem_nhds (by norm_num : (1 / 2 : ℝ) < 1))).exists
```

Here `lt_mem_nhds` says that the points above $\frac12$ form a neighbourhood of 1, and `Filter.Eventually.exists` takes one point from "for all large $x$". By @prop:rv-quantile-switch with $u = \frac12$, any $x$ with $\frac12 \le F(x)$ has $F^{-1}(\frac12) \le x$.
:::

::: solution exr:rv-ecdf-compute
The two regions of the package in @sec:rv-quantiles do the work.

1. The tests give the table of @sec:rv-quantiles: $D_n$ goes to 0 at about the speed $\frac{1}{\sqrt n}$. Other seeds give other numbers of the same size.
2. With $-\frac12 \ln(1 - u)$ the points have the distribution function $G(x) = 1 - e^{-2x}$, by @thm:quantile-transform. Then $F_n$ comes close to $G$ and not to $F$, and $D_n$ tends to $\sup_x (G(x) - F(x)) = \sup_x (e^{-x} - e^{-2x})$. With $t = e^{-x}$ this is the largest value of $t - t^2$, which is $\frac14$ at $t = \frac12$. The test `TestWrongQuantile` measured $D_n = 0.2762$ for $n = 1000$ and $D_n = 0.2502$ for $n = 10^5$.
3. Between two sorted sample points, $F_n$ is constant and $F$ is nondecreasing. So $F_n - F$ is largest at the left end, where $F_n$ has jumped up, and $F - F_n$ is largest at the right end, immediately before the next jump. Left of the first point and right of the last one, the same holds with $F_n = 0$ and $F_n = 1$.
:::

::: hint exr:rv-cdf-determines
1. Each interval probability is $F(b) - F(a)$, $F(b) - F(a-)$, $F(b-) - F(a)$ or $F(b-) - F(a-)$, with $a = -\infty$ or $b = \infty$ allowed, and all these numbers depend only on $F$.
2. A finite union of intervals is a finite disjoint union of intervals. Use additivity.
3. An open set is a countable union of open intervals with rational ends. List them as $I_1, I_2, \ldots$, let $A_n = I_1 \cup \cdots \cup I_n$, and use continuity from below.
:::

::: hint exr:rv-probability-integral
1. The set $\{F = u\}$ is not empty by the intermediate value theorem, closed because $F$ is continuous, and bounded above because $F \to 1$. Let $x$ be its largest point. Then $F(X) \le u$ exactly when $X \le x$, because $F$ is nondecreasing and $F > u$ to the right of $x$.
2. Also $\mathbb{P}(F(X) \le 0) = \mathbb{P}(F(X) = 0) = 0$ by the same argument with small $u$, and $F(X) \le 1$ always.
3. $F(0) = \frac12$ and $F(1) = 1$, so $F(X)$ takes the values $\frac12$ and 1, each with the probability $\frac12$.
:::

::: hint exr:rv-jumps-countable
1. If $x_1 < \cdots < x_m$ are jumps of size more than $\frac1n$, then the jumps add up to at most $F(x_m) - F(x_1 -) \le 1$, so $\frac{m}{n} < 1$.
2. The set of all jumps is the union over $n$ of the finite sets of part 1.
3. List the rationals as $q_1, q_2, \ldots$ and let $F(x) = \sum_{n \,:\, q_n \le x} 2^{-n}$. This is the distribution function of a random variable with $\mathbb{P}(X = q_n) = 2^{-n}$.
:::

::: hint exr:rv-halflines-other
1. In the proof of @prop:rv-halflines, replace the family of half-lines. From $\{X < x\}$ you get $\{X \le x\} = \bigcap_n \{X < x + \frac1n\}$.
2. $\{X > x\}$ is the complement of $\{X \le x\}$.
3. For each real $x$, $\{X \le x\} = \bigcap_n \{X \le q_n\}$ for rationals $q_n \downarrow x$.
:::

::: hint exr:rv-quantile-properties
1. For $u \le v$ the set $\{F \ge v\}$ lies in $\{F \ge u\}$. For continuity from the left, let $u_n \uparrow u$ and $q = \lim F^{-1}(u_n)$. By the switching rule $u_n \le F(q)$ for all $n$, so $u \le F(q)$ and $F^{-1}(u) \le q$.
2. Apply @prop:rv-quantile-switch to $u = F(x)$. For a strict inequality, take $x = 3$ in @fig:rv-quantile: $F^{-1}(F(3)) = F^{-1}(0.8) = 2$.
3. If $F$ jumps at $x$ from $a$ to $b$, each $u \in (a, b)$ has $F^{-1}(u) = x$ and $F(F^{-1}(u)) = b > u$. If $F$ is continuous, $q = F^{-1}(u)$ has $F(y) < u$ for $y < q$, so $F(q) = F(q -) \le u$.
4. $F^{-1}(F(x)) < x$ happens only when $F$ is constant on an interval $[y, x]$ with $y < x$. Such intervals, taken as large as possible, are disjoint, so there are countably many, and each has the probability 0.
:::

::: hint exr:rv-cantor
1. The partial sums $X_n$ are random variables, they increase to $X$, and $\{X \le x\} = \bigcap_n \{X_n \le x\}$.
2. Given the first $n$ tosses, $X$ lies in an interval $[x, x + 3^{-n}]$ with $x = \sum_{k \le n} 2 B_k 3^{-k}$, since the rest of the sum is at most $\sum_{k > n} 2 \cdot 3^{-k} = 3^{-n}$. These are the $2^n$ intervals of $C_n$.
3. $X = x$ forces the first $n$ tosses, which has the probability $2^{-n}$, for each $n$.
4. If $f$ were a density, bounded by $K$ near $C_n$, then $1 = \mathbb{P}(X \in C_n) = \int_{C_n} f \le K (\frac23)^n \to 0$. For an $f$ that is unbounded near finitely many points, first cut out small intervals around those points.
5. $X \le x$ holds when the toss sequence comes before $(b_k)$ in the order of words, up to a set of probability 0. Count with @thm:cp-coin-tossing. The source is the construction of Cantor [@cantor1884], and the probabilistic view of the Cantor set goes back to Lebesgue [@lebesgue1904].
:::
