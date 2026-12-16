---
title: Lebesgue's criterion
---

Riemann's criterion asks for a partition with a small gap $U(f, P) - L(f, P)$ (@thm:riemann-criterion). The gap is a sum of oscillations times lengths. Pieces where $f$ oscillates little contribute little. Pieces where $f$ oscillates much must have a small total length. Lebesgue's criterion says when this is possible.

## The criterion

::: theorem thm:leb-criterion (Lebesgue's criterion)
A bounded function $f \colon [a, b] \to \mathbb{R}$ is Riemann integrable if and only if the set $D$ of the points where $f$ is not continuous has measure zero.
:::

For a partition $P$ with points $a = x_0 < \dots < x_m = b$ and pieces $J_i = [x_{i-1}, x_i]$ of lengths $\Delta x_i$, the gap is
$$ U(f, P) - L(f, P) = \sum_{i = 1}^{m} \operatorname{osc}(f, J_i) \, \Delta x_i . $$ {#eq:leb-gap}

::: proof
Suppose first that $f$ is integrable. By @prop:leb-oscillation-closed and @prop:leb-countable-union it is enough to show that each set $D_{1/n}$ has measure zero. Fix $n$ and $\varepsilon > 0$, and choose a partition $P$ with $U(f, P) - L(f, P) < \varepsilon / n$. Call a piece $J_i$ bad if its interior $(x_{i-1}, x_i)$ contains a point $x$ of $D_{1/n}$. Then $J_i$ contains $J_\delta$ around $x$ for small $\delta$, so $\operatorname{osc}(f, J_i) \ge \omega_f(x) \ge 1/n$. By @eq:leb-gap,
$$ \frac1n \sum_{\text{bad } i} \Delta x_i \le U(f, P) - L(f, P) < \frac{\varepsilon}{n} , $$
so the bad pieces have total length less than $\varepsilon$. The other points of $D_{1/n}$ are among the $m + 1$ points $x_i$. Replace each bad piece by an open interval that contains it and has the length $\Delta x_i + \varepsilon / m$. Cover each $x_i$ by an open interval of length $\varepsilon / (m + 1)$. These open intervals cover $D_{1/n}$, and their total length is less than $3 \varepsilon$. So $D_{1/n}$ has measure zero.

Conversely, suppose that $D$ has measure zero, and let $|f| \le B$ on $[a, b]$. Let $\eta > 0$. The set $D_\eta$ is a subset of $D$, so it has measure zero, and it is closed and bounded, hence compact. Cover it by open intervals of total length less than $\eta$, and keep finitely many that still cover it. Their union $G$ is a union of finitely many disjoint open intervals, of total length less than $\eta$. The set $K = [a, b] \setminus G$ is a union of finitely many closed intervals, and $\omega_f(x) < \eta$ at each $x \in K$.

For each $x \in K$ choose $\delta_x > 0$ with $\operatorname{osc}(f, J_{\delta_x}) < \eta$. The open intervals $(x - \delta_x, x + \delta_x)$ cover the compact set $K$. Let $\delta$ be a Lebesgue number of this cover (@thm:cpt-lebesgue-number). Choose a partition $P$ that contains the ends of the intervals of $G$ that lie in $[a, b]$, and that cuts $K$ into pieces of length less than $\delta$. Each piece of $P$ lies in the closure of $G$ or in $K$.

The pieces in the closure of $G$ have total length at most $\eta$, and $\operatorname{osc}(f, J_i) \le 2 B$ on each. A piece $J_i$ in $K$ has diameter less than $\delta$, so it lies in some $(x - \delta_x, x + \delta_x)$, and $\operatorname{osc}(f, J_i) \le \eta$. By @eq:leb-gap,
$$ U(f, P) - L(f, P) \le 2 B \eta + \eta (b - a) . $$
This is less than any given $\varepsilon > 0$ for small $\eta$. So $f$ is integrable by Riemann's criterion.
:::

@fig:leb-criterion-proof shows the partition of the second half of the proof.

::: figure fig:leb-criterion-proof {fig=n3-leb-criterion-proof width=0.85}
The partition in the proof of @thm:leb-criterion for a function with two jumps. The two short intervals around the jumps have a small total length, and on them the oscillation is large. Elsewhere the pieces are short, and the band between the infimum and the supremum on each piece is thin. The gap $U(f, P) - L(f, P)$ is the total area of the bands.
:::

## Bad cells

The proof suggests a test. Cut $[a, b]$ into $n$ cells of length $h = (b - a)/n$, and add the lengths of the cells where the oscillation is at least $\varepsilon$.

::: algorithm alg:leb-bad-intervals (The bad cells of a partition)
1. given $a < b$, $n$, $\varepsilon > 0$ and the oscillations $\operatorname{osc}(f, J_i)$ of $f$ on the cells $J_i$
2. set $h = (b - a)/n$ and $\beta = 0$
3. for $i = 1, \dots, n$
4. | if $\operatorname{osc}(f, J_i) \ge \varepsilon$, set $\beta = \beta + h$
5. return $\beta$
:::

The program `oscillation` follows the algorithm, with the cells numbered from $0$. Steps 2 to 5 are these lines.

```go file=examples/N3/oscillation/oscillation.go region=bad
h := (b - a) / float64(n)
bad := 0.0
for i := 0; i < n; i++ {
    if osc(i) >= eps {
        bad += h
    }
}
return bad
```

::: proposition prop:leb-bad-length (Bad cells and integrability)
Let $f$ be bounded on $[a, b]$, and let $\beta_n(\varepsilon)$ be the output of @alg:leb-bad-intervals. Then $f$ is integrable if and only if $\beta_n(\varepsilon) \to 0$ as $n \to \infty$, for each $\varepsilon > 0$.
:::

::: proof
Let $P_n$ be the partition into the $n$ cells, and let $|f| \le B$. By @eq:leb-gap, the bad cells give $\varepsilon \beta_n(\varepsilon) \le U(f, P_n) - L(f, P_n)$, and all the cells together give $U(f, P_n) - L(f, P_n) \le 2 B \beta_n(\varepsilon) + \varepsilon (b - a)$. If $f$ is integrable, the gap tends to $0$ as the mesh tends to $0$, since the upper and the lower sums are the supremum and the infimum of the Riemann sums of $P_n$ (@thm:riemann-sums-converge). So $\beta_n(\varepsilon) \to 0$. Conversely, the second inequality and Riemann's criterion give integrability.
:::

The program computes the oscillation of Thomae's function on a cell exactly: it is $1/q$ for the smallest $q$ such that the cell contains a fraction $p/q$. For $\varepsilon = 0.1$ it gives $\beta_n = 0.44$, $0.048$ and $0.0048$ for $n = 100$, $1000$ and $10\,000$. The bad cells are those that contain one of the $33$ fractions of $[0, 1]$ with $q \le 10$, so $\beta_n$ falls like $1/n$. The next section explains why such a function is integrable.

::: check chk:leb-criterion
1. Use @thm:leb-criterion to show that the indicator function of $\{1, \frac12, \frac13, \dots\}$ is integrable on $[0, 1]$.
2. Use it to show that the indicator function of the Cantor set is integrable on $[0, 1]$. What is its integral?
3. In the first half of the proof, why do the points $x_i$ of the partition need a separate cover?
:::
