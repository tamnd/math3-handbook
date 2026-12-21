---
title: Solutions
---

## Check yourself

::: answer chk:expo-opening
1. Here $\sqrt{n - 1} = \sqrt{399} \approx 19.97$, so the interval is $\mathbb{E}[\chi(G)] \pm 39.95$. It holds with probability at least $1 - 2e^{-2} \approx 0.729$.
2. The mean is $\binom{400}{3} p^3$ with $p = 400^{-0.9}$, which is about $0.998$. A Poisson count with this mean is 0 with probability about $e^{-1} \approx 0.37$, so a large part of the samples should have no triangle. All 1000 samples have $\chi = 3$, so many of them need an odd cycle longer than a triangle.
3. The step $Y_i - Y_{i-1}$ is the mean over the unexposed part of the difference of $f$ at two graphs that differ only at the edges of vertex $i$. Each such difference is at most 1, so their mean is at most 1.
:::

::: answer chk:expo-exposure
1. $X_0$ is the mean of the two values of $X_1$, so $X_1 = 2 \cdot 151/64 - 81/32 = 35/16$.
2. No to both. An edge between two isolated vertices removes two of them. The edges from $v$ to $k$ isolated vertices remove $k + 1$ of them.
3. With $c_k = 1$ and $C = 100$, each tail is at most $e^{-2 \cdot 225/100} = e^{-4.5} \approx 0.0111$.
:::

::: answer chk:expo-chromatic
1. $Y(G) = 0$ means that $G$ itself has a coloring with $u$ colors, that is, $\chi(G) \le u$.
2. $\lambda = \sqrt{\ln(100)/2} \approx 1.517$, and $c = 2\lambda \approx 3.035$.
3. For $p = 1/2$, whp $G(n, 1/2)$ contains $K_4$, which is not 3-colorable.
:::

::: answer chk:expo-applications
1. $2e^{-2\lambda^2} = 0.05$ gives $\lambda = \sqrt{\ln(40)/2} \approx 1.358$, and the window is $\mathbb{E}\alpha(G) \pm 1.358 \sqrt{99} \approx \pm 13.5$.
2. For $\varepsilon = 1$ we get $\lambda = 0$ and $w = 0$, but @thm:expo-bounded-differences needs $t > 0$, and the strict inequality of the proof fails.
3. $A$ has measure about $0.01216 \ge 0.01$, so take $\varepsilon = 0.01$. The radius is $\sqrt{800 \ln 100} \approx 60.70$. A point of weight at least 238 has distance at least 61 from $A$, so these points have measure at most $0.01$. Their true measure is about $8.5 \cdot 10^{-5}$.
:::

::: answer chk:expo-talagrand
1. $U_A(x)$ has the one vector $u(x, y)$, so $V_A(x) = \{u(x, y)\}$, and its length is the square root of the number of its ones.
2. No, for $n \ge 3$. The value $f(y) \ge 1$ needs all $n - 1$ pairs at an isolated vertex to be absent, and a set $I$ with $|I| \le 1$ cannot fix them.
3. Yes: $s$ tosses that show heads certify $X \ge s$, and $X$ is Lipschitz with constant 1. For even $N$ the median is $m = N/2$, and $\mathbb{P}(X \le N/2 - t\sqrt{N/2}) \le 2e^{-t^2/4}$. Hoeffding's inequality gives $e^{-t^2}$ for the same event, so here the corollary has the right scale but a worse constant.
:::

::: answer chk:expo-lis
1. $100^{40}/(40!)^2 \approx 1.50 \cdot 10^{-16}$, and the weaker form gives $(e^2/16)^{40} \approx 3.79 \cdot 10^{-14}$.
2. The tails are $e^{-u^2/(4m)}$ and $e^{-u^2/(4(m + u))}$. To get a bound in $s = u/n^{1/4}$ that does not depend on $m_n$, the proof needs an upper bound for $m_n$ of the order $\sqrt{n}$.
3. $4e^{-s^2/16} = 0.01$ gives $s = 4\sqrt{\ln 400} \approx 9.791$, which is at most $n^{1/4} = 10$. The half width is $s n^{1/4} \approx 97.91$.
:::

::: answer chk:expo-limits
1. $\sqrt{10^6} = 1000$, and $10^6/(2 \log_2 10^6) \approx 25086$. The window is about 4 percent of the value, so it does not give the value.
2. A pair lies in $n - 2$ triangles of $K_n$, and each is present with probability $p^2 = 1/n$ given the pair. So the mean is $(n - 2)/n < 1$, but the worst case is $n - 2$.
:::

## Solutions and hints

::: solution exr:expo-triangles
A pair lies in $n - 2$ triangles of $K_n$, and a vertex lies in $\binom{n - 1}{2}$, so $c = n - 2$ and $c' = \binom{n - 1}{2}$. The graph $K_n$ against $K_n$ without one edge, or without the edges at one vertex, shows that both are attained. Edge exposure has $N = \binom{n}{2}$ coordinates and gives a window of the size $(n - 2)\sqrt{N}$. Vertex exposure has $n - 1$ coordinates, the pairs from vertex $i$ to $[i - 1]$ for $2 \le i \le n$, and gives $\binom{n - 1}{2} \sqrt{n - 1}$. The ratio of the second to the first is $(n - 1)/\sqrt{2n}$, which is above 1 for $n \ge 4$. So edge exposure gives the smaller window for $n \ge 4$, and vertex exposure for $n = 3$.
:::

::: solution exr:expo-independence-lipschitz
Let $H'$ be $H$ with one more edge $\{a, b\}$. An independent set of $H'$ is independent in $H$, so $\alpha(H') \le \alpha(H)$. If $I$ is independent in $H$, then $I \setminus \{a\}$ is independent in $H'$, so $\alpha(H') \ge \alpha(H) - 1$. For two vertices, the empty graph has $\alpha = 2$ and $K_2$ has $\alpha = 1$. For $\chi$, a coloring of $H'$ colors $H$, and a coloring of $H$ with a new color on $a$ colors $H'$, so $\chi(H) \le \chi(H') \le \chi(H) + 1$. The same two graphs have $\chi = 1$ and $\chi = 2$.
:::

::: solution exr:expo-azuma-hundred
Part 1 of @prop:mart-azuma gives $e^{-s^2/200}$, and $e^{-s^2/200} \le 0.01$ for $s \ge \sqrt{200 \ln 100} \approx 30.35$. @thm:expo-bounded-differences with $c_k = 1$ gives $e^{-2s^2/100}$, which is at most $0.01$ for $s \ge \sqrt{50 \ln 100} \approx 15.17$, half of the first value.
:::

::: solution exr:expo-clique-three
The clique number is 1 for the empty graph, 3 for the triangle and 2 for the other 6 graphs, so $X_0 = (1 + 12 + 3)/8 = 2$. If the first pair is an edge, the other two pairs give $2, 2, 2, 3$, so $X_1 = 9/4$. If not, they give $1, 2, 2, 2$, so $X_1 = 7/4$. The mean of $9/4$ and $7/4$ is 2.
:::

::: solution exr:expo-which-lipschitz
Let $n \ge 2$. The number of edges changes by exactly 1. The number of isolated vertices changes by at most 2, and an edge between two isolated vertices attains 2. Each degree changes by at most 1, so the maximum degree does, and the empty graph and $K_2$ differ by 1. An edge joins at most two components into one, so the number of components changes by at most 1, and the same two graphs attain it. So $c = 1, 2, 1, 1$.
:::

::: solution exr:expo-vertex-edges
Let $G_i$ be the subgraph of $G$ induced on $[i]$. Given the pairs inside $[i]$, the other $N - \binom{i}{2}$ pairs are edges with probability $p$ each, so $Y_i = e(G_i) + (N - \binom{i}{2}) p$. Then $Y_i - Y_{i-1} = d_i - (i - 1)p$, where $d_i$ is the number of edges from $i$ to $[i - 1]$. Since $0 \le d_i \le i - 1$, the step lies in $[-(i - 1)p, (i - 1)(1 - p)]$, an interval of length $i - 1$. @thm:expo-bounded-differences on the vertex coordinates, with $c_i = i - 1$, gives $C = \sum_{i=1}^{n-1} i^2 = (n - 1) n (2n - 1)/6$, a window of the size $n^{3/2}$. Edge exposure gives $\sqrt{N}$, of the size $n$, which is better.
:::

::: solution exr:expo-from-azuma
The step $M_k - M_{k-1}$ is a mean over $x \in \Omega_k$ of $g_k(\xi_1, \dots, \xi_k) - g_k(\xi_1, \dots, \xi_{k-1}, x)$, and each term is at most $c_k$ in absolute value. So $|M_k - M_{k-1}| \le c_k$, and part 1 of @prop:mart-azuma gives $\mathbb{P}(Z - \mathbb{E}Z \ge t) \le e^{-t^2/(2C)}$. At $t = \lambda\sqrt{C}$ this is $e^{-\lambda^2/2}$, against $e^{-2\lambda^2}$ in @eq:expo-bounded-differences. For a level $\varepsilon$ the first needs $\lambda = \sqrt{2 \ln(1/\varepsilon)}$ and the second $\sqrt{\ln(1/\varepsilon)/2}$, half of it.
:::

::: solution exr:expo-clique-windows
The clique number is edge Lipschitz and vertex Lipschitz. Part 1 of @cor:expo-graph-lipschitz gives $\mathbb{P}(|\omega - \mathbb{E}\omega| \ge \lambda\sqrt{N}) \le 2e^{-2\lambda^2}$, a window of the size $n/\sqrt{2}$, larger than $n$ for $\lambda > \sqrt{2}$ and useless since $\omega \le n$. Part 2 gives $\lambda\sqrt{n - 1}$, still much larger than $\omega \approx 2\log_2 n$. @thm:smm-clique-two-point puts $\omega$ on two values with probability tending to 1. Here the second moment method wins, because it uses the exact law of the clique counts.
:::

::: solution exr:expo-distinct-values
If $X(y) \ge s$, choose $s$ positions with distinct values of $y$. Each $z$ that agrees with $y$ there has at least $s$ distinct values, so $X$ is certifiable. A change of $\xi_i$ removes at most one value and adds at most one, so $X$ changes by at most 1. For an integer median $m \ge 1$, @cor:expo-median gives $\mathbb{P}(X \le m - t\sqrt{m}) \le 2e^{-t^2/4}$, and $\mathbb{P}(X \ge b) \le 2e^{-t^2/4}$ for $b - t\sqrt{b} \ge m$. Since $X \le K$, the scale is at most $\sqrt{K}$, while @thm:expo-bounded-differences gives $\sqrt{N}$. The first is better when $K$ is much smaller than $N$.
:::

::: solution exr:expo-lis-compute
The test `TestScan` in `examples/D4/lis/lis_test.go` does this computation with `Stats(n, 400, n)`. The sample $k$ uses the generator `rand.NewPCG(n, k)`, so the seed is $n$. The test checks the means, medians and spreads below, that the spread divided by $n^{1/4}$ falls, and that the spread divided by $n^{1/6}$ lies between $0.7$ and $1$.

| $n$ | mean | median | sd | sd$/n^{1/4}$ | sd$/n^{1/6}$ |
| --- | --- | --- | --- | --- | --- |
| $10^3$ | 57.875 | 58 | 2.52 | 0.448 | 0.796 |
| $10^4$ | 192.2425 | 192 | 4.14 | 0.414 | 0.892 |
| $10^5$ | 621.245 | 621 | 6.34 | 0.356 | 0.930 |

The ratio to $n^{1/4}$ falls, and the ratio to $n^{1/6}$ stays between $0.79$ and $0.93$. So the scale $n^{1/6}$ of Baik, Deift and Johansson fits the samples, and the window of @thm:expo-lis is too large. The means are below $2\sqrt{n}$, which is $63.25$, $200$ and $632.46$.
:::

::: solution exr:expo-lean-azuma
Mathlib proves the inequality with a parameter $c_i$ for each step. With the constant $c_i = c$ the sum of the parameters is $nc$, and `simp` rewrites the sum.

```lean
import Mathlib.Probability.Moments.SubGaussian

open MeasureTheory ProbabilityTheory Real
open scoped NNReal

/-- Azuma-Hoeffding with the same parameter `c` at each step: if `Y 0` and each later increment,
given the past, have a sub-Gaussian mgf with parameter `c`, then the sum of the first `n` terms is
at least `ε` with probability at most `exp (-ε ^ 2 / (2 * (n * c)))`. -/
example {Ω : Type*} {mΩ : MeasurableSpace Ω} [StandardBorelSpace Ω] {μ : Measure Ω}
    [IsProbabilityMeasure μ] {ℱ : Filtration ℕ mΩ} {Y : ℕ → Ω → ℝ} {c : ℝ≥0}
    (h_adapted : StronglyAdapted ℱ Y) (h0 : HasSubgaussianMGF (Y 0) c μ) (n : ℕ)
    (h_subG : ∀ i < n - 1, HasCondSubgaussianMGF (ℱ i) (ℱ.le i) (Y (i + 1)) c μ)
    {ε : ℝ} (hε : 0 ≤ ε) :
    μ.real {ω | ε ≤ ∑ i ∈ Finset.range n, Y i ω} ≤ exp (-ε ^ 2 / (2 * ((n : ℝ) * c))) := by
  have h := measure_sum_ge_le_of_hasCondSubgaussianMGF (cY := fun _ ↦ c) h_adapted h0 n h_subG hε
  simpa [Finset.sum_const, Finset.card_range, nsmul_eq_mul] using h
```

The code was checked with Lean 4.36.0 and Mathlib.
:::

::: solution exr:expo-cube-half
The map $x \mapsto (1 - x_1, \dots, 1 - x_n)$ takes the points with more than $n/2$ ones to points with fewer than $n/2$ ones, so they are at most half of the cube, and $A$ has at least $2^{n-1}$ points. To reach $A$ from $x$ with $|x| > n/2$, at least $|x| - n/2$ ones must become zeros, and that many suffice. So $d_H(\xi, A) \ge r$ with $r > 0$ means $|\xi| - n/2 \ge r$, and @thm:hoeffding gives $e^{-2r^2/n}$. This is at most $\varepsilon$ for $r = \sqrt{n \ln(1/\varepsilon)/2}$. @thm:expo-cube applies for $\varepsilon \le 1/2$ and gives $\sqrt{2n \ln(1/\varepsilon)}$, twice as large. For $\varepsilon = 1/2$ and $n = 100, 400, 10^4$ the two radii are $11.77$ and $5.89$, $23.55$ and $11.77$, and $117.74$ and $58.87$.
:::

::: hint exr:expo-five-values
A minimal set $T$ that is not $k$-colorable has $t \ge k + 1$ vertices and minimum degree at least $k$, so at least $kt/2$ edges. Follow the proof of @lem:expo-three-colorable. The base of the $t$-th power is at most a constant times $n t^{k/2 - 1} p^{k/2} \le c' n^{1/2 + k/4 - \alpha k/2}$, and the exponent is negative for $\alpha > 1/2 + 1/k$. With $k = 4$, use 4 new colors in the proof of @thm:expo-shamir-spencer.
:::

::: hint exr:expo-talagrand-hamming
Use @lem:expo-weights with $a_i = 1/\sqrt{N}$. Then $\mathbb{P}(A) \, \mathbb{P}(d_H(\xi, A) \ge r) \le e^{-r^2/(4N)}$. For $\mathbb{P}(A) \ge \varepsilon$ this is at most $\varepsilon$ when $r = \sqrt{8N \ln(1/\varepsilon)}$, twice the radius of @thm:expo-cube.
:::

::: hint exr:expo-lcs-talagrand
In the proof of @thm:expo-certifiable, $|I| \le rb$ and $k \ge t\sqrt{rb}$ give $k/\sqrt{|I|} \ge t$. A common subsequence of length $s$ is certified by its $2s$ letters, and a change of one letter changes the length by at most 1. The length has the order $n$, so the scale $\sqrt{rb}$ is again of the order $\sqrt{n}$, as in P3.
:::

::: hint exr:expo-matching
The $s$ pairs of $s$ disjoint edges certify $\nu \ge s$. For $p = n^{-3/2}$ the mean number of edges is about $\sqrt{n}/2$, and few of them meet. So the median of $\nu$ has the order $\sqrt{n}$, and the window of @cor:expo-median has the order $n^{1/4}$, against $\sqrt{N}$, of the order $n$.
:::

::: hint exr:expo-bounded-values
The paper shows a bound on the number of values that depends on $\alpha$. Compare the step that colors the small set $S$ with @exr:expo-five-values.
:::

::: hint exr:expo-talagrand-general
The paper proves the inequality by the same induction on the dimension. Look for the distance to the convex hull, and for the lemma of calculus that the induction uses.
:::
