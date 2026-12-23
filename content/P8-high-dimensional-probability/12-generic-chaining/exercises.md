---
title: Exercises
---

::: exercise exr:gnc-two-points {level=1}
Let $T = \{s, t\}$ with $d(s, t) = a$. Find $\gamma_2(T, d)$. Compare it with $\mathbb{E} \max(X_s, X_t)$ for a centred Gaussian process with the canonical metric $d$.
:::

::: exercise exr:gnc-sizes {level=1}
1. Compute $2^{2^n}$, $\sqrt{\log 2^{2^n}}$ and $2^{n/2}$ for $n \le 4$.
2. Another sequence of increasing sets has $\lvert V_n \rvert \le 2^n$ and the sum $d(t, V_0) + \sum_{n \ge 1} \sqrt n \, d(t, V_n)$. Take $2^k$ points with all distances equal to $1$. Of which order is the least supremum of this sum? Compare it with $\gamma_2(T, d)$.
:::

::: exercise exr:gnc-lipschitz {level=1}
Let $f : T \to T'$ satisfy $d'(f(s), f(t)) \le L \, d(s, t)$ for all $s, t \in T$. Show that $\gamma_2(f(T), d') \le L \, \gamma_2(T, d)$. What follows for the projection of a set $T \subset \mathbb{R}^n$ to a subspace?
:::

::: exercise exr:gnc-cardinality {level=1}
Let $T$ have $N \ge 2$ points. Show that $\gamma_2(T, d) \le 4.2 \, \Delta(T) \sqrt{\log N}$.
:::

::: exercise exr:gnc-dudley {level=2}
Prove @prop:gnc-dudley. Let $I < \infty$ be the entropy integral, and let $\varepsilon_n$ be the infimum of all $\varepsilon > 0$ with $N(T, d, \varepsilon) \le 2^{2^n}$.

1. Bound $\Delta(T)$ and $\sum_{n \ge 0} 2^{n/2} \varepsilon_n$ by a constant times $I$.
2. Build an admissible sequence from nets with radii a little larger than $\varepsilon_0, \varepsilon_1, \ldots$
:::

::: exercise exr:gnc-partitions {level=2}
Prove the right inequality of @prop:gnc-partitions. Take an admissible sequence $(T_n)$ with $S = \sup_t \sum_n 2^{n/2} d(t, T_n) < \infty$.

1. Cut $T$ into cells by the nearest point of $T_n$ and by the size of $d(t, T_n)$ up to the factor $2$. All distances below $2^{-n} \Delta(T)$ are in one class. Show that the cell of $t$ has a diameter of at most $4 d(t, T_n) + 2 \cdot 2^{-n} \Delta(T)$.
2. Build an admissible sequence of partitions from these cells, and find $C$.
:::

::: exercise exr:gnc-equal {level=2}
Let $T$ have $N \ge 2$ points with $d(s, t) = a$ for $s \ne t$. Show that $\gamma_2(T, d) = a \sum_n 2^{n/2}$, where the sum is over $n = 0$ and all $n \ge 1$ with $2^{2^n} < N$. Deduce that $0.7 \, a \sqrt{\log N} \le \gamma_2(T, d) \le 4.2 \, a \sqrt{\log N}$.
:::

::: exercise exr:gnc-union {level=2}
Let $d$ be a distance on $T \cup S$, and let $T \cap S \ne \emptyset$. Show that $\gamma_2(T \cup S, d) \le (2 + \sqrt2) \max( \gamma_2(T, d), \gamma_2(S, d) )$. Why is a common point necessary?
:::

::: exercise exr:gnc-tail {level=2}
Prove @cor:gnc-tail. For $u \ge 0$ let $m \ge 0$ be the least integer with $2^m \ge u^2$.

1. Replace the links of the levels $n \le m$ by one link from $t_0$ to each point of $T_m$, and prove @eq:gnc-tail.
2. Integrate the tail to get the bound for $\mathbb{E} Y^2$.
:::

::: exercise exr:gnc-chevet {level=2}
Prove @cor:gnc-chevet. Let $X_{x,y} = \langle Ax, y \rangle$ on $T \times S$.

1. Show that $\lVert X_{x,y} - X_{x',y'} \rVert_{\psi_2} \le C K \big( r(S) \lvert x - x' \rvert + r(T) \lvert y - y' \rvert \big)$.
2. Compare with the Gaussian process after the corollary.
:::

::: exercise exr:gnc-subset {level=2}
An admissible sequence of $T$ can have points outside a subset $S$.

1. Let $S \subseteq T$ be finite and nonempty. Show that $\gamma_2(S, d) \le 2 \gamma_2(T, d)$.
2. Show with three points on a line that the factor $2$ is the best one.
:::

::: exercise exr:gnc-hull {level=3}
Prove @prop:gnc-hull with an admissible sequence that is optimal up to the factor $2$.

1. Show that the links of the chain of $t$ satisfy $\sum_{n \ge 1} 2^{n/2} d(\pi_n(t), \pi_{n-1}(t)) \le \theta$ with a number $\theta \le CM$.
2. Scale the links of the level $n$ to the $L^2$ norm $\theta \, 2^{-n/2}$, put them into one sequence and prove @eq:gnc-hull.
3. Write $X_t$ as the limit of convex combinations.
:::

::: exercise exr:gnc-measure {level=3}
Prove @prop:gnc-measure.

1. For the right inequality mix the uniform measures on the sets $T_n$ with the weights $2^{-n-1}$.
2. For the left inequality let $r_n(t)$ be the infimum of all $\varepsilon > 0$ with $\mu(B(t, \varepsilon)) \ge 2^{-2^n}$. Bound $\sum_n 2^{n/2} r_n(t)$ by the supremum in @eq:gnc-measure.
3. Take maximal sets of points $t$ with $r_n(t) \le 2^{-j} \Delta(T)$ and with mutual distances of at least $4 \cdot 2^{-j} \Delta(T)$, and finish the proof.
:::

::: exercise exr:gnc-ellipsoid {level=3}
Prove the right inequality of @prop:gnc-ellipsoid without Gaussian variables. Put the coordinates into the blocks $2^k \le i < 2^{k+1}$, and let $x^{(k)}$ be the part of $x$ in the block $k$.

1. Let $\alpha_k = a_{2^k}$. Bound $\sum_k 2^k \alpha_k^2$ and the lengths $\lvert x^{(k)} \rvert$ for $x \in \mathcal{E}$.
2. For each $l$ build a set $V_l$ from nets in the blocks $k < l$. The radius of the net can depend on the size of $\lvert x^{(k)} \rvert$.
3. Bound $\sum_l 2^{l/2} d(x, V_l)$, and finish the proof with @exr:gnc-subset.
:::

::: exercise exr:gnc-escape {level=3}
Let $A$ be a matrix as in @lem:gnc-increments, and let $T \subseteq S^{n-1}$ be closed and nonempty.

1. Show with universal constants $c, C > 0$: if $m \ge C K^4 (w(T) + 1)^2$, then $\mathbb{P}(\ker A \cap T \ne \emptyset) \le 2 \exp(-cm/K^4)$.
2. Compare this with @thm:gcp-escape for a Gaussian matrix.
3. Let $A$ have independent random signs and let $n \ge 2$. Find a set $T$ with two points for which the probability in part 1 is $2^{1-m}$.
:::

::: exercise exr:gnc-bernoulli {level=4 source=bednorzlatala2014}
Let $T \subseteq \ell^2$ be nonempty.

1. Prove @eq:gnc-bernoulli-easy, and show that $b(T) \le \sup_{t \in T_1} \sum_i \lvert t_i \rvert + \sqrt{\pi/2} \, w(T_2)$ if $T \subseteq T_1 + T_2$.
2. Suppose that @thm:gnc-bernoulli holds with a constant $C$ for all finite sets of finite sequences. Prove it with the same $C$ for a countable set $T = \{t^1, t^2, \ldots\}$ with $b(T) < \infty$. Cut $t^1, \ldots, t^k$ after the coordinate $k$, and find a limit of the decompositions.
3. Extend the result to all $T$.
:::

::: exercise exr:gnc-computing {level=2 compute=true}
Draw $50$ random sets of $10$ to $200$ standard Gaussian points in $\mathbb{R}^n$ with $1 \le n \le 30$, and multiply each point by $10^{-2U}$ with a uniform $U \in [0, 1]$. Compute $Q$ from @alg:gnc-partition and an estimate of $w(T)$ from $2{,}000$ samples. What are the extreme values of $Q/w(T)$? Which values are impossible by @eq:gnc-computing?
:::

::: exercise exr:gnc-lean-sums {level=2 lean=true}
Prove the two counting facts of this chapter in Lean.

```lean
open Finset

example (m : ℕ) :
    ∑ n ∈ range (m + 1), (√2 : ℝ) ^ n ≤ 4 * √2 ^ m := by
  sorry

example {α : Type*} (T : Finset α) (n : ℕ) (h : #T ≤ 2 ^ 2 ^ n) :
    #(T ×ˢ T) ≤ 2 ^ 2 ^ (n + 1) := by
  sorry
```
:::

## Talk about it

- **Teach a classmate.** Explain with @fig:gnc-two-sums why the sum of the column maxima can be much larger than the largest row sum.
- **Discuss.** The constant of the main theorem is large. For which questions is such a theorem useful?
- **Project.** Change @alg:gnc-partition so that a part is cut by the rule of @lem:gnc-cut, with estimates of $F(H)$ from samples. Compare the results.
