---
title: Solutions
---

## Check yourself

::: answer chk:lll-opening
1. With no edges, each $J_i$ is $[n] \setminus \{i\}$. If the events are mutually independent, then $\mathbb{P}(A_i \cap \bigcap_{j \in K} C_j) = \mathbb{P}(A_i) \prod_{j \in K} \mathbb{P}(C_j) = \mathbb{P}(A_i) \, \mathbb{P}(\bigcap_{j \in K} C_j)$ by @prop:cp-independent-complements. Conversely, if each $A_i$ is mutually independent of the others, then for $T = \{i_1, \dots, i_r\}$ we get $\mathbb{P}(\bigcap_{j \in T} A_j) = \mathbb{P}(A_{i_1}) \, \mathbb{P}(\bigcap_{j \in T \setminus \{i_1\}} A_j)$, and induction on $r$ gives the product.
2. $A_1$ belongs to the top row. It shares a point with the two columns and the diagonal, and with no other row. So $A_1$ is mutually independent of $\{A_2, A_6\}$.
3. The four edges cover the 8 points on the boundary, and consecutive edges share a corner. So all four are monochromatic exactly when the 8 points have one color, with probability $2 \cdot 2^{-8} = 2^{-7}$. The product is $(1/4)^4 = 2^{-8}$, half of it. The events are not mutually independent.
:::

::: answer chk:lll-statement
1. The union bound needs $100/40 < 1$, and $100/40 = 2.5$, so it fails. @cor:lll-symmetric needs $e \cdot (1/40) \cdot 9 \le 1$, and $9e/40 \approx 0.61$, so it applies.
2. In the proof of (b) it divides by the factors $1 - x_j$, which must be positive. The same factors give $\mathbb{P}(C_S) > 0$ in (a), so that the conditional probabilities in (b) are defined. The last line uses it for the strict inequality in @eq:lll-product.
3. Then $\mathbb{P}(A \cup B) = 0.6$, so $\mathbb{P}(A \cap B) = 0$. Take 10 equally likely points, $A = \{1, 2, 3\}$ and $B = \{4, 5, 6\}$. With equal weights $x$ the condition is $0.3 \le x (1 - x)$, but $x (1 - x) \le 1/4$. So @thm:lll-general gives nothing, although $\mathbb{P}(A^c \cap B^c) = 0.4$.
:::

::: answer chk:lll-property-b
1. $e(d + 1) \le 32$ means $d + 1 \le 11.77$, so $d \le 10$.
2. The clause is violated when each of its $k$ literals is false. Each literal is false with probability $1/2$, and the $k$ variables are different, so these events are independent. A clause with $x_1$ and $\neg x_1$ is always true, so it can be deleted.
3. The union bound needs fewer than $2^{4} = 16$ edges, so @thm:fmm-property-b-lower does not apply. @thm:lll-property-b needs $e \cdot 5 \approx 13.6 \le 16$, so it applies.
:::

::: answer chk:lll-ramsey
1. For $k = 4$ and $n \ge 4$ we have $\binom{n}{2} \ge 6$, so the left side of @eq:lll-ramsey is at least $e \cdot 37 \cdot 2^{-5} \approx 3.1 > 1$.
2. There are $N = \binom{n}{k}$ events $B_S$, and each event has nearly all of them as neighbors. The factor $(1 - z)^N$ is close to $e^{-zN}$, so it stays away from 0 only when $z$ is of the order $1/N$ or less. The events $B_S$ are so rare that this small weight is still enough.
3. A progression with difference $r$ has $n - (k - 1) r$ possible first terms. With $R = \lfloor (n - 1)/(k - 1) \rfloor$ the number is $f(R) = R n - (k - 1) R (R + 1)/2$. As a function of a real $R$, $f$ has its maximum at $R = n/(k - 1) - 1/2$, and the maximum is $(n - (k - 1)/2)^2/(2(k - 1)) = n^2/(2(k - 1)) - n/2 + (k - 1)/8$. For $n > (k - 1)/4$ this is less than $n^2/(2(k - 1))$. So the mean number of monochromatic progressions is less than $n^2 2^{1 - k}/(2(k - 1)) = n^2/((k - 1) 2^k)$. For $n = \lfloor \sqrt{(k - 1) 2^k} \rfloor$ it is less than 1, so some coloring of $[n]$ has no monochromatic progression, and $W(k) > n$. Since $W(k)$ is an integer, $W(k) > \sqrt{(k - 1) 2^k}$.
:::

::: answer chk:lll-colorings
1. $|L(v)| \ge 6e \approx 16.3$, so lists of 17 colors are enough.
2. Deleting arcs does not increase the in-degrees, and it can make each out-degree exactly $\delta$. A cycle in the smaller graph is a cycle of $D$.
3. Both events depend on the color of $u$. If $\delta = 1$, $N^+(v) = \{u\}$ and $N^+(u) = \{v\}$, then $A_v$ and $A_u$ are the same event "$u$ and $v$ have one color", with probability $1/2$, and $\mathbb{P}(A_v \cap A_u) = 1/2 \ne 1/4$.
:::

::: answer chk:lll-moser-tardos
1. With $x_i = 1/21$ the bound @eq:lll-moser-tardos is $5000 \cdot (1/21)/(20/21) = 5000/20 = 250$ resamplings on average.
2. $A_4$ is near the root $A_3$, so step 7 becomes a child of the root at depth 1. The rest of the tree changes too: step 4 now goes below this new vertex, at depth 2.
3. Two equal labels are near, since $i \in \Gamma(i) \cup \{i\}$. By fact 2, vertices at the same depth have labels that are not near.
:::

::: answer chk:lll-beyond
1. An event for two cells is not mutually independent of the events far from it, so a dependency graph of events must join any two events. Its degree is far too large.
2. Yes: $(100 - 1)/(4e) \approx 9.1 \ge 9$.
3. The values $\pi(1), \dots, \pi(n)$ of a random permutation are not independent variables, and @def:lll-resampling needs independent variables.
:::

## Solutions and hints

::: solution exr:lll-symmetric-numbers
Here $e \cdot 101/2^9 \approx 0.536 \le 1$. The theorem allows $d + 1 \le 2^9/e \approx 188.4$, so $d \le 187$. For $k = 11$, $d + 1 \le 2^{10}/e \approx 376.7$, so $d \le 375$.
:::

::: solution exr:lll-3sat-dependencies
@eq:lll-ksat asks $e(d + 1) \le 8$, so $d + 1 \le 2.94$ and $d \le 1$. If each clause shares a variable with at most one other clause, the clauses fall into groups of one or two, and different groups have no common variable. For one clause, make one of its literals true. For two clauses $C$ and $C'$, make a literal of $C$ true. This fixes one variable, and $C'$ has three different variables, so one of its literals is on a free variable; make it true. The choices for different groups do not interact.
:::

::: solution exr:lll-union-fails
The union bound needs $m \, 2^{1 - k} < 1$, but $m \, 2^{1 - k} \ge 1$. For the local lemma, $e (2^{k - 3} + 1) \le 2^{k - 1}$ means $e (1/4 + 2^{1 - k}) \le 1$, and for $k \ge 5$ the left side is at most $e (1/4 + 1/16) \approx 0.85$. For $d = 2^{k - 2}$ we get $e (2^{k - 2} + 1)/2^{k - 1} > e/2 > 1$.
:::

::: solution exr:lll-ramsey-numbers
A direct search gives $n = 96$ for $k = 10$ and $n = 7739$ for $k = 20$. @ex:lll-ramsey-twenty gives 104 and 7753. The count $\binom{k}{2} \binom{n}{k - 2}$ counts a set that shares $i$ vertices with the given one $\binom{i}{2}$ times. So it is larger than the exact $d$, and the largest $n$ is smaller.
:::

::: solution exr:lll-even-cycle-regular
The condition is $e (\delta^2 + 1) 2^{-\delta} \le 1$. For $\delta = 8$ it is $e \cdot 65/256 \approx 0.69$. For $\delta = 7$ it is $e \cdot 50/128 \approx 1.06$, and for $\delta = 1, \dots, 6$ the values are $2.72$, $3.40$, $3.40$, $2.89$, $2.21$ and $1.57$. So the least $\delta$ is 8.
:::

::: solution exr:lll-erdos-lovasz-condition
Since $d \ge 1$, $p \le 1/4$ and $x = 2p \le 1/2 < 1$. Each $\Gamma(i)$ has at most $d$ elements, so by Bernoulli's inequality
$$ x \prod_{j \in \Gamma(i)} (1 - x) \ge 2p (1 - 2p)^d \ge 2p (1 - 2pd) \ge 2p \cdot \frac{1}{2} = p \ge \mathbb{P}(A_i) . $$
So @eq:lll-general holds, and @thm:lll-general gives the claim.
:::

::: solution exr:lll-property-b-degree
Each of the $k$ vertices of an edge lies in at most $\Delta - 1$ other edges, so each edge meets at most $k(\Delta - 1)$ others. Apply @thm:lll-property-b with $d = k (\Delta - 1)$. For $k = 10$ the condition is $10 \Delta - 9 \le 512/e \approx 188.4$, so $\Delta \le 19$.
:::

::: solution exr:lll-ksat-variable-degree
Let each variable appear in at most $\ell \le 2^k/(ek)$ clauses. Each of the $k$ variables of a clause lies in at most $\ell - 1$ other clauses, so $d \le k (\ell - 1)$. Then $e (d + 1) \le e \, k \ell \le 2^k$, and @thm:lll-ksat applies. For $k = 2$ and $k = 3$ the bound $2^k/(ek)$ is less than 1, so no variable appears and the formula has no clauses; it is satisfiable.
:::

::: solution exr:lll-vdw-colors
Let $n$ be the integer on the right, and color $[n]$ with $r$ colors, independently and uniformly. A progression is monochromatic with probability $r \cdot r^{-k} = r^{1 - k}$. The count of the proof of @prop:lll-van-der-waerden does not depend on the colors, so $d + 1 < k^2 n/(k - 1)$, and
$$ e \, r^{1 - k} (d + 1) < \frac{e k^2 n}{r^{k - 1} (k - 1)} \le 1 . $$
@cor:lll-symmetric gives a coloring of $[n]$ with no monochromatic $k$-term progression.
:::

::: solution exr:lll-sharpness
Take the uniform probability on $[d + 1]$ and $A_i = \{i\}$. The complete graph on $[d + 1]$ is a dependency graph of events with maximum degree $d$, and $\mathbb{P}(A_i) = 1/(d + 1)$. One of the events always happens, but $p (d + 1) = 1$. So the condition $p (d + 1) \le 1$ is not enough.
:::

::: solution exr:lll-resample-compute
The test `TestResampleScan` in `examples/D4/locallemma/locallemma_test.go` does this computation. For each $m$ it builds one hypergraph with `RandomHypergraph(2m, m, 8, 6, rng)` and the generator `rand.NewPCG(m, 0)`. It runs `ColorHypergraph` with the generators `rand.NewPCG(seed, 0)` for the seeds 1 to 100. It checks that $d \le 40$, so that $e \cdot 2^{-7} (d + 1) \le e \cdot 41/128 \approx 0.87 \le 1$, that each coloring is proper, and that the mean is below $m/d$. The output is as follows.

| $m$ | $d$ | mean | $m/128$ | $m/d$ |
| --- | --- | --- | --- | --- |
| 100 | 34 | 0.90 | 0.78 | 2.94 |
| 200 | 35 | 1.77 | 1.56 | 5.71 |
| 400 | 37 | 3.08 | 3.13 | 10.81 |
| 800 | 38 | 6.34 | 6.25 | 21.05 |
| 1600 | 40 | 13.71 | 12.50 | 40.00 |

The mean is close to $m/128$, the mean number of monochromatic edges at the start, and about one third of the bound. @fig:lll-resample-count uses the random numbers of Python, so its hypergraphs and means differ a little.
:::

::: solution exr:lll-lean-exp
Mathlib has `Real.one_sub_le_exp_neg`. With $x = -1/d$ it gives $1 + 1/d \le e^{1/d}$. Both sides are positive, so the $d$-th powers keep the order, and $(e^{1/d})^d = e$.

```lean
import Mathlib.Analysis.Complex.Exponential

open Real

example (x : ℝ) : 1 - x ≤ exp (-x) :=
  one_sub_le_exp_neg x

example (d : ℕ) (hd : 0 < d) : (1 + 1 / (d : ℝ)) ^ d ≤ exp 1 := by
  have h : 1 + 1 / (d : ℝ) ≤ exp (1 / d) := by
    simpa using one_sub_le_exp_neg (-(1 / (d : ℝ)))
  calc (1 + 1 / (d : ℝ)) ^ d ≤ exp (1 / d) ^ d := by gcongr
    _ = exp 1 := by
      rw [← exp_nat_mul]
      congr 1
      field_simp
```

The code was checked with Lean 4.36.0 and Mathlib.
:::

::: hint exr:lll-conditional
Let $R = [n] \setminus T$, and write $C_S$ as in the proof of @thm:lll-general. Then $\mathbb{P}(B \mid C_{[n]}) \le \mathbb{P}(B \cap C_R)/\mathbb{P}(C_{[n]}) = \mathbb{P}(B) \, \mathbb{P}(C_R)/\mathbb{P}(C_{[n]})$. Bound $\mathbb{P}(C_{[n]} \mid C_R)$ from below by the multiplication rule and statement (b) of the proof.
:::

::: hint exr:lll-list-coloring-resampling
Use the events of the proof of @thm:lll-list-coloring, with lists cut to $\ell = \lceil 2ed \rceil$ colors. There are at most $n \ell d/2$ events, and each has at most $D = 2\ell d - 2$ neighbors. With $x_i = 1/(D + 1)$, @eq:lll-moser-tardos gives at most $(n \ell d/2)/D$ resamplings on average, and $\ell d \ge 2$ gives $D \ge \ell d$.
:::

::: hint exr:lll-even-cycle-mod-k
Color the vertices with $\mathbb{Z}_k$, and let $A_v$ be the event that no out-neighbor of $v$ has the color $c(v) + 1$. It has probability $(1 - 1/k)^\delta$, and the dependency graph of the proof of @prop:lll-even-cycle still works. If no $A_v$ happens, walk along arcs on which the color goes up by 1. A cycle of this walk has a length divisible by $k$.
:::

::: hint exr:lll-witness-path
There is no other event, so $\tau(t)$ is a path of $t$ vertices labeled $A$. Each resampling draws fresh values, so the number $N$ of resamplings has $\mathbb{P}(N \ge r) = p^r$, and $\mathbb{E} N = p/(1 - p)$. With $x = p$ the condition @eq:lll-general holds, and the bound $x/(1 - x)$ is the same. For two events on disjoint variables, the resamplings of one do not change the other, and the bound is exact again.
:::

::: hint exr:lll-erdos-lovasz-paper
The form of @exr:lll-erdos-lovasz-condition, $4 p d \le 1$, with $p = 2^{1 - k}$ gives $d \le 2^{k - 3}$. @thm:lll-property-b allows $d \le 2^{k - 1}/e - 1$, which is larger by a factor close to $4/e$.
:::

::: hint exr:lll-moser-tardos-paper
The proofs of @lem:lll-witness-tree and @thm:lll-moser-tardos do not use the rule, only that it does not look at future draws. In the parallel form, each round resamples a maximal set of holding events, no two of them near. Show that an event resampled in round $t$ has a witness tree of depth at least $t - 1$. Then a condition with some slack makes trees of large depth unlikely.
:::
