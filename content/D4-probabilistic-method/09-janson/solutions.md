---
title: Solutions
---

## Check yourself

::: answer chk:jsn-opening
1. $\mu = 20/8 = 2.5$ and $\Delta = 3 \cdot 3 \cdot \frac14 \cdot 2.5 = 5.625$.
2. By @eq:jsn-triangle-delta, for $p > 0$ and $n \ge 4$ we have $\Delta \ge \mu$ exactly when $3(n - 3) p^2 \ge 1$. For $n = 3$ or $p = 0$, $\Delta = 0$, and $\Delta \ge \mu$ holds only for $p = 0$.
3. $\mathbb{P}(A_1) = \mathbb{P}(A_2) = 1/4$, so $\mu = 1/2$. The sets meet, and $\mathbb{P}(A_1 \cap A_2) = 1/8$, so $\Delta = 1/4$. Then $\mathbb{P}(A_1^c \cap A_2^c) = 1 - (1/4 + 1/4 - 1/8) = 5/8$.
:::

::: answer chk:jsn-janson
1. In the step $\mathbb{P}(A_i \cap I) = \mathbb{P}(A_i) \, \mathbb{P}(I)$, which gives $\mathbb{P}(I \mid A_i) = \mathbb{P}(I)$ and turns the bound with $\mathbb{P}(I)$ in the denominator into a bound with $\mathbb{P}(D \mid A_i)$.
2. By @chk:jsn-opening, $\mu = 1/2$, $\Delta = 1/4$ and the probability is $5/8 = 0.625$. The bound is $e^{-1/2 + 1/8} = e^{-3/8} \approx 0.687$, and $0.625 \le 0.687$.
3. For $q = 1$ the set $S$ is all of $[m]$, and the bound is $e^{-\mu + \Delta/2}$.
:::

::: answer chk:jsn-poisson
1. $S_1 = 1$ and $S_2 = 1/4$, and $\mathbb{P}(X = 0) = 1/4$. For $t = 0$, @eq:jsn-bonferroni reads $1 - 1 \le 1/4 \le 1$.
2. The cycle $C_4$ is strictly balanced, with $v = e = 4$ and $a_H = 8$. So $p = c/n$ and $\lambda = c^4/8$, and $\lambda = 1$ for $c = 8^{1/4} \approx 1.682$.
3. That graph $H$ is not strictly balanced: its $K_4$ has density $3/2 > 4/3$. Two copies that share the $K_4$ give $K_2 = K_4$, with $v_{K_2} = 4$ and $e_{K_2} = 6$, and the change of $\varphi$ is $-4 + \frac34 \cdot 6 = \frac12 > 0$. So $\varphi(F) < 0$ fails, and the sum $S''_2$ need not tend to $0$.
:::

::: answer chk:jsn-clique
1. The extended form, $e^{-\mu^2/(2\Delta)}$, since it is at most as large as $e^{-\mu + \Delta/2}$ when $\Delta \ge \mu$.
2. The complement holds a pair exactly when $G(n, 1/2)$ does not. So it holds each pair with probability $1/2$, independently, and this is the law of $G(n, 1/2)$.
3. By @eq:smm-clique-ratio the mean $f$ grows by a factor more than $n/(32 \log_2 n)$ at each step down from $k_0$. So $\mu = f(k_0 - 3)$ is more than $n^3/(32 \log_2 n)^3$, while $f(k_0)$ can be close to $1$. Both $\mu$ and $\mu^2/\Delta$ enter the exponent.
:::

::: answer chk:jsn-chromatic
1. A set $U$ with at least $m$ vertices contains an $m$-set $W$. An independent set of $G[W]$ is also independent in $G[U]$.
2. $m = \lfloor 2^{20}/400 \rfloor = 2621$, and $k = \lfloor 40 - 6 \log_2 20 - 7 \rfloor = 7$. The bound is $2^{20}/7 + 2621 \approx 152418$, while $n/(2 \log_2 n) \approx 26214$. The proof is far from sharp at this size.
3. No. In the path $a, b, c, d$ the set $\{a, d\}$ is a largest independent set. If the program takes it, the edge $bc$ is left and needs two more colors. The result has $3$ colors, while $\chi = 2$.
:::

::: answer chk:jsn-arithmetic
1. In $[6]$ there are four progressions with $d = 1$ and two with $d = 2$, so $N_3 = 6 = 6 \cdot 4/4$.
2. $\{2, 3, 4\}$ and $\{2, 4, 6\}$. The third candidate $\{0, 2, 4\}$ is not in $[7]$.
3. The empty set gives $\mathbb{P}(X = 0) \ge (1 - p)^n \ge e^{-2np}$ for $p \le 1/2$. For $p > n^{-1/2}$ we have $np < n^2 p^3$, so the probability is much larger than $e^{-n^2 p^3}$.
:::

::: answer chk:jsn-limits
1. $n^2 p = n^{5/3}$ and $n^2 p^2 \ln n = n^{4/3} \ln n$. The exponent of the upper tail is smaller by the factor $n^{1/3}/\ln n$, so the upper tail is far more likely.
2. $\binom{s}{3}$.
3. The inequality bounds the probability of $\bigcap_i A_i^c$, an intersection of decreasing events. The event $X \ge 2\mu$ is increasing and is not such an intersection, and the proof has no step for it.
:::

## Solutions and hints

::: solution exr:jsn-triangle-sums
$\mu = \binom{10}{3} \, 0.2^3 = 0.96$ and $\Delta = 3 \cdot 7 \cdot 0.04 \cdot 0.96 = 0.8064$. Since $\Delta < \mu$, @thm:jsn-extended does not apply. @thm:jsn-janson gives $e^{-0.96 + 0.4032} = e^{-0.5568} \approx 0.573$.
:::

::: solution exr:jsn-harris-20
$\mu = 1140 \cdot 0.001 = 1.14$ and $\Delta = 3 \cdot 17 \cdot 0.01 \cdot 1.14 = 0.5814$. Harris's bound is $0.999^{1140} = e^{-1.1406} \approx 0.3196$, and Janson's bound is $e^{-1.14 + 0.2907} \approx 0.4277$. The test `TestBoundsNumbers` checks these values.
:::

::: solution exr:jsn-k0-1000
$f(15) \approx 16.96$ and $f(16) \approx 0.0319$, so $k_0 = 15$, as in Chapter 3. Here $2 \log_2 1000 + 1 \approx 20.93$ and $20.93^8 \approx 3.68 \cdot 10^{10}$, so the exponent is $-10^6 / (2.21 \cdot 10^{11}) \approx -4.5 \cdot 10^{-6}$. The bound is about $0.999995$ and says nothing at $n = 1000$. The theorem is a statement for large $n$. The exact sums of @fig:jsn-tail give much better bounds at these sizes.
:::

::: solution exr:jsn-k4-pairs
A $4$-set $T$ that shares two vertices with $S$ is fixed by the $2$ common vertices, $\binom{4}{2} = 6$ choices, and the $2$ new vertices, $\binom{n-4}{2}$ choices. The two $K_4$ share one pair, so their union has $6 + 6 - 1 = 11$ pairs. For three common vertices there are $4$ choices of them and $n - 4$ of the new vertex, and the union has $6 + 6 - 3 = 9$ pairs.
:::

::: solution exr:jsn-c4
Use the setting with $\Omega$ the pairs and $B_C$ the four pairs of a $4$-cycle $C$. $K_n$ has $3\binom{n}{4}$ such cycles, so $\mu = 3\binom{n}{4} p^4$. Two distinct $4$-cycles that share a pair share one pair, with $6$ or $5$ vertices and $7$ pairs in the union, or two pairs, with $5$ or $4$ vertices and $6$ pairs. Three common pairs fix the cycle. So $\Delta = O(n^6 p^7 + n^5 p^6 + n^4 p^6)$ and $\Delta/\mu = O(n^2 p^3 + n p^2 + p^2) \to 0$. With $\varepsilon = p^4 \to 0$, @eq:jsn-two-sides gives $\ln \mathbb{P} = -(1 + o(1)) \mu$.
:::

::: solution exr:jsn-alpha-p
Let $k = \lceil 2 \log_b n + 1 \rceil$. The mean number of independent $k$-sets is $\binom{n}{k} (1 - p)^{\binom{k}{2}} \le (n \, b^{-(k-1)/2})^k / k! \le 1/k!$, since $b^{(k-1)/2} \ge n$. This tends to $0$, so $\alpha < k$ whp, and $\alpha \le k - 1 < 2 \log_b n + 1$.
:::

::: solution exr:jsn-colorings
A map $V \to [k]$ with classes of sizes $n_1, \dots, n_k$ is proper with probability $2^{-\sum_j \binom{n_j}{2}}$. By convexity $\sum_j \binom{n_j}{2} \ge k \binom{n/k}{2} = n(n/k - 1)/2$. So the mean number of proper colorings is at most $k^n 2^{-n(n/k - 1)/2}$. With $n/k \ge 2 \log_2 n / (1 - \varepsilon)$ its $\log_2$ is at most $n \log_2 n - n \log_2 n/(1 - \varepsilon) + n/2 = -n \big( \frac{\varepsilon}{1 - \varepsilon} \log_2 n - \frac12 \big) \to -\infty$. By the first moment, $\chi > k$ whp.
:::

::: hint exr:jsn-degree-one
Let $A_u$ be the event that $u$ has degree $1$. For an $r$-set $I$, split the event that all $u \in I$ have degree $1$ by the pairs inside $I$ that are edges. If no such pair is an edge, each $u \in I$ has one neighbor outside $I$, with probability $\big( (n - r) p (1 - p)^{n - r - 1} \big)^r (1 - p)^{\binom{r}{2}}$. Show that the other cases add $o(1)$ to $S_r$, and that $\binom{n}{r} (np)^r e^{-rnp} \to e^{-cr}/r!$, since $np = \ln n + \ln \ln n + c$ and $np/\ln n \to 1$.
:::

::: solution exr:jsn-fixed-points
For an $r$-set $I \subseteq [n]$, the permutations that fix $I$ pointwise number $(n - r)!$. So $S_r = \binom{n}{r} (n - r)!/n! = 1/r!$ for $r \le n$, and $S_r = 0$ for $r > n$. For each fixed $r$, $S_r = 1/r!$ once $n \ge r$, and part 2 of @thm:jsn-brun with $\lambda = 1$ gives $\mathbb{P}(X_n = k) \to e^{-1}/k!$.
:::

::: solution exr:jsn-four-term
For a fixed $d$ there are $n - 3d$ progressions $\{a, \dots, a + 3d\}$, so $N_4 = \sum_{3d < n} (n - 3d) = (1 + o(1)) n^2/6$ and $\mu = (1 + o(1)) n^2 p^4/6$. A number lies in at most $4(n - 1)$ progressions of length $4$, and two numbers in at most $\binom{4}{2} = 6$, since their two positions fix $a$ and $d$. Two dependent progressions share $1$, $2$ or $3$ numbers and have $7$, $6$ or $5$ numbers in the union. So $\Delta \le \mu (16 n p^3 + 36 p^2 + 36 p)$, and $\Delta/\mu \to 0$ since $n p^3 \to 0$. With $\varepsilon = p^4$, @eq:jsn-two-sides ends the proof.
:::

::: solution exr:jsn-compute
The test `TestEstimateBetweenBounds` in `examples/D4/janson/janson_test.go` does this computation with the generator `rand.NewPCG(9, 9)`, and it checks that each estimate lies between the bounds up to three standard errors. The values are as follows.

| $p$ | Harris | estimate | Janson | standard error |
| --- | --- | --- | --- | --- |
| 0.003 | 0.9956 | 0.9961 | 0.9956 | 0.0004 |
| 0.006 | 0.9657 | 0.9655 | 0.9659 | 0.0013 |
| 0.009 | 0.8888 | 0.8907 | 0.8900 | 0.0022 |
| 0.012 | 0.7562 | 0.7574 | 0.7607 | 0.0030 |
| 0.015 | 0.5794 | 0.5923 | 0.5899 | 0.0035 |
| 0.018 | 0.3894 | 0.4052 | 0.4071 | 0.0035 |
| 0.021 | 0.2237 | 0.2452 | 0.2462 | 0.0030 |
| 0.024 | 0.1070 | 0.1242 | 0.1290 | 0.0023 |
| 0.027 | 0.0415 | 0.0540 | 0.0581 | 0.0016 |
| 0.030 | 0.0127 | 0.0203 | 0.0225 | 0.0010 |

Three estimates lie above Janson's bound, at $p = 0.003$, $0.009$ and $0.015$, and one lies below Harris's bound, at $p = 0.006$, each by less than $1.3$ standard errors. The gap between the bounds grows with $p$, and the estimate stays close to Janson's bound.
:::

::: solution exr:jsn-lean
Mathlib proves the inequality as `SimpleGraph.cliqueNum_le_chromaticNumber`. The clique number is a natural number and the chromatic number lies in `ℕ∞`, so the statement casts the first.

```lean
import Mathlib.Combinatorics.SimpleGraph.Coloring.Vertex

open SimpleGraph

example {V : Type*} (G : SimpleGraph V) : (G.cliqueNum : ℕ∞) ≤ G.chromaticNumber :=
  G.cliqueNum_le_chromaticNumber
```

The code was checked with Lean 4.36.0 and Mathlib.
:::

::: hint exr:jsn-lower-tail
Let $\Psi(s) = \mathbb{E} e^{-sX}$ for $s \ge 0$. Write $X = Y_i + Z_i$, where $Y_i$ counts the events $A_j$ with $j = i$ or $j \sim i$. Given $A_i$, use @thm:corr-harris to show $\mathbb{E}[\mathbf{1}_{A_i} e^{-sX}] \ge \mathbb{P}(A_i) \, \mathbb{E}[e^{-sY_i} \mid A_i] \, \Psi(s)$. Then Jensen's inequality gives $-(\ln \Psi)'(s) \ge \mu \, e^{-s(\mu + \Delta)/\mu}$. Integrate from $0$ to $s$, apply Markov's inequality to $e^{-sX}$, and choose $s$.
:::

::: hint exr:jsn-k4-extended
For $p \ge n^{-2/5}$ we have $3np^2 \ge 4$ for large $n$. So the term $6\binom{n-4}{2} p^{11}$ of $\Delta$ in @ex:jsn-k4 dominates, $\Delta \ge \mu$, and $\Delta \le 6 n^2 \binom{n}{4} p^{11}$. Then $\mu^2/(2\Delta) \ge \binom{n}{4} p / (12 n^2) \ge c n^2 p$. For the lower bound use the graph with no edges: $(1 - p)^{\binom{n}{2}} \ge e^{-n^2 p}$ for $p \le 1/2$.
:::

::: hint exr:jsn-clique-p
Follow the proof of @thm:jsn-clique-tail with $2$ replaced by $1/p$. First redo @prop:smm-clique-k0 and the proof of @lem:smm-clique-variance for $f(k) = \binom{n}{k} p^{\binom{k}{2}}$: now $k_0 = 2 \log_{1/p} n - O(\log \log n)$, and $h(i)$ carries the factor $p^{-\binom{i}{2}}$. The constants change, but $\Delta/\mu^2 = O(k^8/n^2)$ and $\mu \ge n^{3 - o(1)}$ hold again.
:::

::: hint exr:jsn-chromatic-p
The lower bound comes from @exr:jsn-alpha-p and $\chi \ge n/\alpha$. For the upper bound, the independent sets of $G(n, p)$ are the cliques of its complement, which has the law of $G(n, 1 - p)$. Apply @exr:jsn-clique-p with $1 - p$ in every set of $\lfloor n/(\log n)^2 \rfloor$ vertices, and follow the proof of @thm:jsn-chromatic.
:::

::: hint exr:jsn-bollobas
Choose a random family of $k$-cliques: keep each clique with a probability $q$, and remove both cliques of each kept pair that shares two or more vertices. The mean number of cliques left is at least $q\mu - q^2\Delta$. The proof of @thm:jsn-clique-tail, with $k_0 - 4$ in place of $k_0 - 3$, gives $\Delta/\mu^2 = O(k^8/n^2)$ and $\Delta \ge \mu$. With $q = \mu/(2\Delta)$ the mean is $\mu^2/(4\Delta) = \Omega(n^2/k^8)$. Changing one edge changes $Y$ by at most $1$, and @cor:expo-graph-lipschitz with $\lambda = \mathbb{E} Y / \sqrt{N}$ gives $\mathbb{P}(Y = 0) \le e^{-2 (\mathbb{E} Y)^2 / N}$, where $N = \binom{n}{2}$.
:::

::: hint exr:jsn-laplace
Follow the hint of @exr:jsn-lower-tail up to $-(\ln \Psi)'(s) \ge \mu \, e^{-s(\mu + \Delta)/\mu}$. Integrate from $0$ to $s$ to get $\ln \Psi(s) \le -\frac{\mu^2}{\mu + \Delta} \big( 1 - e^{-s(\mu + \Delta)/\mu} \big)$, and let $s \to \infty$, since $\Psi(s) \to \mathbb{P}(X = 0)$. For the comparison, $\mu + \Delta \le 2 \max(\mu, \Delta)$.
:::
