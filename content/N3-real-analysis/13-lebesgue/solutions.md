---
title: Solutions
---

## Check yourself

::: answer chk:leb-measure-zero
1. The interval $(0, \varepsilon/2)$ contains all the points $\frac1n$ with $n > 2/\varepsilon$. The other points are finitely many, say $m$ of them. Cover each by an open interval of length $\varepsilon / (2m + 2)$. The total length is less than $\varepsilon$.
2. Both sets are countable: $\mathbb{Z}$ is countable, and the second set is the image of the countable set of positive rationals under $q \mapsto \sqrt q$. Use @prop:leb-countable-union.
3. If $A$ has measure zero, so has each subset. Conversely, $A$ is the union of the sets $A \cap [-n, n]$, and @prop:leb-countable-union applies.
:::

::: answer chk:leb-oscillation
1. For $\lfloor x \rfloor$, each interval around $0$ contains the values $-1$ and $0$, so $\omega_f(0) = 1$. For $x \sin(1/x)$ we have $|f(x)| \le |x|$, so $f$ is continuous at $0$ and $\omega_f(0) = 0$.
2. The function is continuous at each point except $\frac12$, where it jumps by $1$. So $D_\varepsilon = \{ \frac12 \}$ for $0 < \varepsilon \le 1$.
3. By part 3 of @ex:leb-oscillations, $\omega_T = T$. So $D_{1/3}$ is the set of fractions with a denominator at most $3$: $\{0, \frac13, \frac12, \frac23, 1\}$.
:::

::: answer chk:leb-criterion
1. The function is bounded, and it is continuous at each point except $0$ and the points $\frac1n$. This set is countable, so it has measure zero, and the function is integrable.
2. The function is continuous at each point outside the Cantor set $C$, which is closed, and discontinuous at each point of $C$, since $C$ contains no interval. The set $C$ has measure zero (@ex:leb-cantor-null), so the function is integrable. Each piece of a partition contains points outside $C$, so the lower sums are $0$, and the integral is $0$.
3. The argument with @eq:leb-gap only counts the pieces whose interior contains a point of $D_{1/n}$. A point $x_i$ of $P$ can have the oscillation $\frac1n$ while the two pieces next to it each have a smaller oscillation. An example is a function that is $0$ to the left of $x_i$, $\frac{1}{2n}$ at $x_i$, and $\frac1n$ to the right. These finitely many points need their own intervals.
:::

::: answer chk:leb-consequences
1. Yes. The square root is continuous on $[0, 1]$, so $\sqrt T$ is integrable by @prop:leb-compositions. Each piece of a partition contains an irrational point, so the lower sums are $0$, and the integral is $0$.
2. A cover of the larger set is also a cover of the subset.
3. No. If $\mathbf 1_G = 1 - \mathbf 1_S$ were integrable, then $\mathbf 1_S = 1 - \mathbf 1_G$ would be integrable too, against @prop:leb-fat-cantor.
:::

::: answer chk:leb-almost-everywhere
1. No. Let $g$ be continuous on $[0, 1]$ with $g = f$ almost everywhere. Let $x \in (0, 1]$. The set where $g \ne f$ contains no interval, so there are points $y_k \to x$ with $g(y_k) = f(y_k)$. Both functions are continuous at $x$, so $g(x) = f(x)$. Then $g = \sin(1/x)$ on $(0, 1]$, and this function has no limit at $0$, so $g$ is not continuous at $0$.
2. Let $\varphi = c_i$ on the open piece $(x_{i-1}, x_i)$. Then $c_i \ge 0$ and $\sum_i c_i (x_i - x_{i-1}) = 0$, so each $c_i = 0$. So $\varphi = 0$ except at the points $x_i$.
3. We have $\varphi_0 = 1$ and $\varphi_k \le 1$, so $d_1(\varphi_0, \varphi_k) = 1 - (\frac12 + 2^{-k-1}) = \frac12 - 2^{-k-1}$.
:::

::: answer chk:leb-riesz-integral
1. The function is $0$ almost everywhere, since the rationals have measure zero. So it is an upper function with $\varphi_n = 0$, and its integral is $0$.
2. Yes. If $\varphi_n \uparrow f$ almost everywhere with bounded integrals, then $\varphi_n - \varphi \uparrow f - \varphi$ almost everywhere, and the integrals $\int \varphi_n - \int \varphi$ are bounded.
3. A point $x = (2j + 1)/2^{n+1}$ is a point of $P_{n+1}$ but not of $P_n$. With the value $0$ at the points of the partitions, $s_{n+1}(x) = 0$, but $s_n(x)$ is the infimum of $f$ on a piece, which is positive. So $s_n \le s_{n+1}$ fails at these points.
:::

::: answer chk:leb-next
1. We have $x^n \to 0$ for $0 \le x < 1$, so almost everywhere, and $|x^n| \le 1$. The constant $1$ is integrable, so @thm:leb-dominated-convergence gives $\int_0^1 x^n \, dx \to 0$.
2. Such a $g$ would satisfy $g \ge f_n$ almost everywhere for each $n$. For $0 < x < 1$ let $n$ be the largest integer with $x < \frac1n$. Then $f_n(x) = n \ge \frac1x - 1$. So $g + 1 \ge \frac1x$ almost everywhere, and $g + 1$, hence $g$, is not integrable, by part 2 of @exr:leb-improper with $s = 1$.
3. The indicator function of the irrationals in $[0, 1]$ is equal to $1$ almost everywhere. So $\lambda = \int_0^1 1 = 1$.
:::

## Exercises

::: solution exr:leb-covers
1. The intervals $(-0.001, 0.001)$, $(0.499, 0.501)$ and $(0.999, 1.001)$ have total length $0.006$.
2. List the numbers by $n$ and then by $k$, and skip the numbers already listed: $0, 1, \frac12, \frac14, \frac34, \frac18, \frac38, \dots$. Cover the $j$-th number by an open interval of length $\varepsilon / 2^{j+1}$. The total length is $\varepsilon / 2$.
3. A polynomial that is not $0$ has finitely many roots. There are countably many polynomials with integer coefficients, and a countable union of finite sets is countable. So the set of roots is countable, and it has measure zero by @prop:leb-countable-union.
:::

::: solution exr:leb-oscillations-practice
1. The function jumps by $1$ at $1$ and at $2$. At the end $3$ the interval $J_\delta = (3 - \delta, 3]$ contains the values $2$ and $3$, so $\omega_f(3) = 1$. At all other points, $\omega_f = 0$.
2. The function is continuous at each $x \ne 0$, and $|f(x)| \le |x|$ gives continuity at $0$. So $\omega_f = 0$ everywhere.
3. Near $x$ the rationals give values close to $x$ and the irrationals give the value $0$. So $\omega_f(x) = |x|$.
4. Near $x$ the rationals give values close to $x$ and the irrationals give values close to $1 - x$. So $\omega_f(x) = |2x - 1|$, and $f$ is continuous only at $\frac12$.
:::

::: solution exr:leb-integrable-or-not
1. The function is discontinuous at each point of $(0, 1]$. This set does not have measure zero (@thm:leb-interval-not-null), so the function is not integrable.
2. The function is bounded, and it is continuous except at $0$ and the points $1/(k\pi)$. This set is countable, so the function is integrable.
3. It is integrable, as in @chk:leb-criterion.
4. It is not integrable, by @prop:leb-fat-cantor.
5. Each interval contains rationals with large denominators, where $f$ is small, and irrationals, where $f = 1$. So $f$ is discontinuous at each point: at an irrational point the values near it come close to $0$, and at a rational point $p/q$ with $q \ge 2$ the values near it include $1$. At $0$ and $1$ the value is $1$, and the values near them come close to $0$. The function is not integrable.
:::

::: solution exr:leb-interval-kinds
1. Let $[c_k, d_k]$ cover $A$ with total length less than $\varepsilon$. The open intervals $(c_k - \varepsilon 2^{-k-1}, d_k + \varepsilon 2^{-k-1})$ cover $A$, with a total length less than $2 \varepsilon$.
2. The same enlargement works for $[c_k, d_k)$.
3. An open interval $(c, d)$ is the union of the closed dyadic intervals $[k 2^{-n}, (k + 1) 2^{-n}]$ that lie in it and are not inside a larger such interval. These have disjoint interiors and total length $d - c$. Their interiors cover $(c, d)$ except the ends of the dyadic intervals, which lie in the closure. Do this for each interval of a cover of $A$ of total length less than $\varepsilon$.
:::

::: solution exr:leb-digit-seven
1. For each choice of $n$ digits $d_1, \dots, d_n$ other than $7$, take the interval of the numbers whose expansion starts with $0.d_1 \dots d_n$. It is $[0.d_1 \dots d_n, 0.d_1 \dots d_n + 10^{-n}]$. There are $9^n$ such choices, and they cover $A$.
2. The total length is $(9/10)^n$, which tends to $0$. By @exr:leb-interval-kinds closed intervals are allowed.
3. Map each sequence of digits $0$ and $2$ to the number with these decimal digits. Two different sequences give different numbers, since an expansion without the digits $9$ is unique. The sequences of $0$ and $2$ form an uncountable set, by the diagonal argument, so $A$ is uncountable.
:::

::: solution exr:leb-monotone-jumps
1. Let $x_1 < \dots < x_m$ be points where $f$ jumps by at least $\frac1n$. The jumps $f(x_j^+) - f(x_j^-)$ add up to at most $f(b) - f(a)$, so $m / n \le f(b) - f(a)$. At a discontinuity of an increasing function, $f(x^-) < f(x^+)$ (@prop:cont-monotone-one-sided). So the discontinuities form a countable union of finite sets. They are countable, and @thm:leb-criterion shows that $f$ is integrable.
2. Each term $2^{-k} \mathbf 1_{[r_k, 1]}$ is increasing, so $f$ is increasing. For $y < r_k$ we have $f(r_k) - f(y) \ge 2^{-k}$, so $f$ is not continuous from the left at $r_k$. It is integrable because it is monotone, and its discontinuities are countable.
:::

::: solution exr:leb-ae-examples
1. True. The set where $f \ne h$ lies in the union of the sets where $f \ne g$ and where $g \ne h$.
2. True. If $f(x) \ne g(x)$, then $f_n(x) \ne g_n(x)$ for some $n$. So the set where $f \ne g$ lies in a countable union of sets of measure zero.
3. True. The set where $f \ne 0$ is open in $[0, 1]$. If it is not empty, it contains an interval of positive length, which does not have measure zero.
4. False. The function $f = \mathbf 1_{\{1\}}$ is increasing and $0$ almost everywhere, but $f(1) = 1$.
5. True. The function $g \circ f$ is continuous at each point where $f$ is continuous.
:::

::: solution exr:leb-compute
1. The program gives $\beta_n(0.1) = 0.048$, $0.0048$ and $0.00048$. A cell is bad when it contains a fraction $p/q$ with $q \le 10$. For $n = 10^k$ with $k \ge 3$, no cell contains two such fractions. The ends $0$ and $1$ lie in one cell each. The $15$ fractions in $(0, 1)$ with $q \in \{2, 4, 5, 8, 10\}$ are ends of two cells. The other $16$ fractions lie inside one cell each. This gives $2 + 30 + 16 = 48$ bad cells.
2. The bad lengths are below.

| $n$ | $16$ | $64$ | $256$ | $1024$ | $4096$ | $16384$ | $65536$ |
|---|---|---|---|---|---|---|---|
| $\beta_n(\frac12)$ | $0.875$ | $0.71875$ | $0.61719$ | $0.56055$ | $0.53076$ | $0.51550$ | $0.50778$ |

They fit $\beta_n(\frac12) = \frac12 + 2/\sqrt n - 2/n$ exactly.

3. The estimates are $0.11$, $0.034$, $0.0108$ and $0.00346$ for $n = 10^2, \dots, 10^5$, and $\sqrt n \, \beta_n(0.5)$ is $1.10$, $1.08$, $1.08$ and $1.09$. A cell $[x, x + h]$ with $x > 0$ has a large oscillation when $1/x$ changes by about $1$ or more on it, that is, when $h / x^2$ is at least about $1$. So the bad cells lie in $[0, c\sqrt h]$ for a constant $c$, and $\beta_n$ is of the order $1/\sqrt n$. The estimate is the largest minus the smallest of some values of $f$ on the cell, so it is at most the oscillation. For $n = 10^5$ the exact value is $0.00354$.
:::

::: solution exr:leb-lean
The set of the rationals is a range of a map from a countable type, so it is countable. For the irrationals, removing a set of measure zero does not change the measure.

```lean
import Mathlib

open Set MeasureTheory

theorem rationals_null : volume (range ((↑) : ℚ → ℝ)) = 0 :=
  (countable_range _).measure_zero volume

theorem irrationals_unit :
    volume (Icc (0 : ℝ) 1 \ range ((↑) : ℚ → ℝ)) = 1 := by
  rw [measure_sdiff_null rationals_null, Real.volume_Icc]
  simp
```
:::

::: solution exr:leb-bad-length
1. On a cell $J$, the infimum of $T$ is $0$ and the supremum is $1/q$ for the smallest denominator $q$ of a fraction in $J$. So $J$ is bad exactly when it contains a fraction with $1/q \ge \varepsilon$. Each such fraction lies in at most two cells, so there are at most $2 N(\varepsilon)$ bad cells, each of length $1/n$.
2. A cell that meets $S$ is not inside $S$, so the oscillation of $\mathbf 1_S$ on it is $1 \ge \varepsilon$. The bad cells cover $S$. Enlarge them a little to open intervals, with $\eta$ more total length. Together with the removed intervals they cover $[0, 1]$, so $\beta_n + \eta + \frac12 \ge 1$ by @thm:leb-interval-not-null. Let $\eta \to 0$.
3. Let $c_1, \dots, c_m$ be the discontinuities, let $|f| \le B$ and let $\eta > 0$. Let $G$ be the union of the intervals $(c_j - \eta, c_j + \eta)$, and let $K = [a, b] \setminus G$. For each $x \in K$ some $\delta_x$ gives $\operatorname{osc}(f, J_{\delta_x}) < \varepsilon$. Let $\delta$ be a Lebesgue number of this cover of $K$, as in the proof of @thm:leb-criterion. For $h < \delta$, a bad cell meets $G$, and the cells that meet $G$ have total length at most $m (2\eta + 2h)$. So $\limsup \beta_n(\varepsilon) \le 2 m \eta$ for each $\eta$.
:::

::: solution exr:leb-fat-cantor-general
1. After $k - 1$ stages each interval has the length $L_{k-1} = \big( 1 - \sum_{j < k} 2^{j-1} r_j \big) / 2^{k-1}$. This is $\big( 1 - c + \sum_{j \ge k} 2^{j-1} r_j \big) / 2^{k-1} > r_k$, so stage $k$ is possible. The rest is the proof of @prop:leb-fat-cantor, with $L_k \le 2^{-k}$, and with $\frac12$ replaced by $c$ and $1 - c$.
2. The indicator of the union $G$ of the removed intervals is an upper function with the integral $c$, as in @sec:leb-riesz-integral. So $\lambda(S) = \int_0^1 (1 - \mathbf 1_G) = 1 - c$.
3. Let $F_m$ be the set for $c = 1/m$, and let $E = \bigcup_m F_m$. For each $m$ the set $[0, 1] \setminus E$ lies in the complement of $F_m$, which is covered by the removed open intervals of total length $1/m$. So $[0, 1] \setminus E$ has measure zero. Each $F_m$ is closed with no interior points, so $E$ is a countable union of nowhere dense sets, of first category in the sense of Chapter 9.
:::

::: solution exr:leb-composition-fails
1. The function $f$ has one discontinuity, and $T$ is integrable by @sec:leb-consequences. Since $T > 0$ exactly on the rationals, $f \circ T$ is $1$ on the rationals and $0$ on the irrationals. This is Dirichlet's function, which is not integrable.
2. The distance to a set is $1$-Lipschitz, so $g$ is continuous. Since $S$ is closed, $g(x) = 0$ exactly when $x \in S$. So $f \circ g = \mathbf 1_G = 1 - \mathbf 1_S$, which is not integrable by @chk:leb-consequences.
:::

::: solution exr:leb-zero-integral
1. Let $f$ be continuous at $x$ with $f(x) > 0$. Then $f > f(x)/2$ on an interval $J \subseteq [a, b]$ of length $\ell > 0$. Since $f \ge 0$, the integral is at least $\ell f(x)/2 > 0$. So $f(x) = 0$ at each point of continuity, and these points form the complement of a set of measure zero by @thm:leb-criterion.
2. Apply part 1 to $|f - g|$, which is integrable. The converse is @prop:leb-ae-zero-integral.
3. The function is an upper function with $\varphi_n = 0$, and its integral is $0$. Take $u = f$ and $v = 0$.
:::

::: solution exr:leb-upper-not-symmetric
1. Let $\varphi = c_i$ on the open piece $(x_{i-1}, x_i)$. The piece is not inside $S$, so it meets the open set $G$ in an open interval of positive length. This interval does not have measure zero, so it contains a point where $\varphi \le -\mathbf 1_G = -1$. So $c_i \le -1$.
2. Suppose that $\varphi_n \uparrow -\mathbf 1_G$ almost everywhere. An increasing sequence lies below its limit, so $\varphi_n \le -\mathbf 1_G$ almost everywhere. By part 1, $\varphi_n \le -1$ except on a countable set $Q$. Then the limit is at most $-1$ outside $Q$ and outside a set of measure zero. But $-\mathbf 1_G = 0$ on $S$, and $S$ does not have measure zero, so the sequence fails to converge to $-\mathbf 1_G$ on a set that does not have measure zero.
3. No. If $\varphi_n \uparrow \mathbf 1_S$, then $\varphi_n - 1 \uparrow -\mathbf 1_G$, against part 2.
:::

::: solution exr:leb-improper
1. Use the step functions $s_n$ of @ex:leb-unbounded with $k^{-s}$ in place of $k^{-1/2}$. With $N = 2^n$, the comparison with $\int t^{-s} \, dt$ gives
$$ \frac{(N + 1)^{1 - s} - 1}{(1 - s) N^{1 - s}} \le \int_0^1 s_n = N^{s - 1} \sum_{k=1}^{N} k^{-s} \le \frac{1}{1 - s} , $$
and the left side tends to $1/(1 - s)$.
2. The function $\min(f, N)$ is bounded and continuous except at $0$, so it is Riemann integrable. Its integral is $1 + \ln N$ for $s = 1$, and $N^{1 - 1/s} + (N^{1 - 1/s} - 1)/(s - 1)$ for $s > 1$. Both tend to $\infty$. If $f$ were Lebesgue integrable, then $\int_0^1 f \ge \int_0^1 \min(f, N)$ for all $N$, which is impossible.
3. Let $\delta_n \to 0$. The function $f_n = f \mathbf 1_{[\delta_n, 1]}$ is bounded, since $f$ is continuous on $[\delta_n, 1]$, and it has at most one discontinuity. So it is Riemann integrable, with the integral $\int_{\delta_n}^1 f$. Also $f_n \to f$ on $(0, 1]$ and $|f_n| \le |f|$. By @thm:leb-dominated-convergence, $\int_{\delta_n}^1 f \to \int_0^1 f$.
:::

::: solution exr:leb-volterra
1. For $x > 0$, $h'(x) = 2x \sin(1/x) - \cos(1/x)$, so $|h'(x)| \le 2x + 1 \le 3$ on $(0, 1]$. At $0$, $h(x)/x = x \sin(1/x) \to 0$, so $h'(0) = 0$. At the points $1/(k\pi)$ the value of $h'$ is $\mp 1$, so the oscillation at $0$ is $2$.
2. The function $h'$ changes sign on each interval $[1/((k+1)\pi), 1/(k\pi)]$, so it has zeros in $(0, \ell/2]$. Their supremum $c$ is positive, and it is a zero by continuity. At $\alpha + c$ the left derivative is $h'(c) = 0$, which is the right derivative of the constant part, and $\beta - c$ is the same. At $\alpha$ and $\beta$ the one-sided derivatives are $h'(0) = 0$. The bound on $\psi'$ comes from part 1. Since $|h(t)| \le t^2$, the bound on $\psi$ holds on the outer parts, and on the middle part $|h(c)| \le c^2 \le \min(x - \alpha, \beta - x)^2$.
3. Let $x \in S$ and $y \in [0, 1]$. If $y \in S$, then $V(y) = 0$. If $y$ lies in a removed interval $(\alpha, \beta)$, then $x$ does not, so $|y - x| \ge \min(y - \alpha, \beta - y)$, and part 2 gives $|V(y)| \le |y - x|^2$. So $|V(y) - V(x)| / |y - x| \le |y - x| \to 0$. Inside the removed intervals, $V$ is differentiable by part 2.
4. Let $\alpha$ be the left end of a removed interval. Then $V'(\alpha) = 0$, and $V'(x) = h'(x - \alpha)$ for $x$ a little to the right of $\alpha$, which takes values close to $1$ and to $-1$. So $\omega_{V'}(\alpha) \ge 2$, and the right ends are the same. Each interval around a point of $S$ meets $G$, so it contains an end of a removed interval. So the ends are dense in $S$, and the closed set $D_2$ of $V'$ contains $S$ (@prop:leb-oscillation-closed). The derivative is bounded by $3$, and its set of discontinuities contains $S$, which does not have measure zero. By @thm:leb-criterion, $V'$ is not Riemann integrable.
:::

::: solution exr:leb-l1-complete
1. For each $k$ there is $N_k$ with $d_1(f_m, f_l) < 2^{-k}$ for $m, l \ge N_k$. Take $n_k = \max(N_1, \dots, N_k) + k$.
2. The $g_m$ increase and are Lebesgue integrable, and $\int g_m \le \int |f_{n_1}| + \sum_k 2^{-k} \le \int |f_{n_1}| + 1$. So @thm:leb-monotone-convergence applies.
3. Where $g(x)$ is finite, the series $f_{n_1}(x) + \sum_k \big( f_{n_{k+1}}(x) - f_{n_k}(x) \big)$ converges absolutely. Its partial sums are the $f_{n_m}(x)$, so they converge to a limit $f(x)$, and $|f_{n_m}(x)| \le g_m(x) \le g(x)$. Let $f = 0$ on the set of measure zero where $g = \infty$. Then $|f| \le g$, @thm:leb-dominated-convergence shows that $f$ is integrable, and the bound $|f_{n_k} - f| \le 2g$ with $|f_{n_k} - f| \to 0$ almost everywhere gives $d_1(f_{n_k}, f) \to 0$.
4. Let $\varepsilon > 0$. For $n$ and $k$ large, $d_1(f_n, f_{n_k}) < \varepsilon$ and $d_1(f_{n_k}, f) < \varepsilon$. So $d_1(f_n, f) < 2 \varepsilon$.
5. Since $\varphi_n \le u$ almost everywhere, $d_1(\varphi_n, u) = \int (u - \varphi_n) = \int u - \int \varphi_n \to 0$. A Lebesgue integrable $f = u - v$ is then within $\varepsilon$ of $\varphi - \psi$, for step functions $\varphi$ and $\psi$ within $\varepsilon/2$ of $u$ and $v$.
:::
