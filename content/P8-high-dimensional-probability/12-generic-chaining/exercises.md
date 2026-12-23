---
title: Exercises
---

::: exercise exr:gnc-two-points {level=1}
Let $T = \{s, t\}$ with $d(s, t) = a$. Find $\gamma_2(T, d)$. Compare it with $\mathbb{E} \max(X_s, X_t)$ for a centred Gaussian process with the canonical metric $d$, and find the ratio.
:::

::: exercise exr:gnc-sizes {level=1}
1. Compute $2^{2^n}$, $\sqrt{\log 2^{2^n}}$ and $2^{n/2}$ for $n = 0, 1, 2, 3, 4$.
2. Another sequence of sets has $\lvert V_n \rvert \le 2^n$, $V_n \subseteq V_{n+1}$ and the sum $d(t, V_0) + \sum_{n \ge 1} \sqrt n \, d(t, V_n)$. Take $2^k$ points with all distances equal to $1$. Of which order is the least possible supremum of this sum? Compare it with $\gamma_2(T, d)$.
:::

::: exercise exr:gnc-lipschitz {level=1}
Let $f : T \to T'$ satisfy $d'(f(s), f(t)) \le L \, d(s, t)$ for all $s, t \in T$. Show that $\gamma_2(f(T), d') \le L \, \gamma_2(T, d)$. What follows for the projection of a set $T \subset \mathbb{R}^n$ to a subspace?
:::

::: exercise exr:gnc-cardinality {level=1}
Let $T$ have $N \ge 2$ points. Show that $\gamma_2(T, d) \le 4.2 \, \Delta(T) \sqrt{\log N}$.
:::

::: exercise exr:gnc-dudley {level=2}
Prove @prop:gnc-dudley. Let $I$ be the entropy integral, let $I < \infty$, and let $\varepsilon_n$ be the infimum of all $\varepsilon > 0$ with $N(T, d, \varepsilon) \le 2^{2^n}$.

1. Show that $\Delta(T) \le 2I/\sqrt{\log 2}$.
2. Show that $\sum_{n \ge 0} 2^{n/2} \varepsilon_n \le (2 + \sqrt2) I/\sqrt{\log 2}$.
3. Build an admissible sequence from nets with radii a little larger than $\varepsilon_0, \varepsilon_1, \ldots$, and finish the proof.
:::

::: exercise exr:gnc-partitions {level=2}
Prove the right inequality of @prop:gnc-partitions. Let $T_0, T_1, \ldots$ be an admissible sequence with $S = \sup_t \sum_n 2^{n/2} d(t, T_n) < \infty$.

1. Put two points into the same cell of $\mathcal{B}_n$ if they have the same nearest point in $T_n$ (the first one in a fixed order) and the same number $j(t) = \min(n, \max\{ j \ge 0 : d(t, T_n) \le 2^{-j} \Delta(T) \})$. Show that the cell of $t$ has a diameter of at most $4 d(t, T_n) + 2 \cdot 2^{-n} \Delta(T)$.
2. Let $\mathcal{A}_0 = \mathcal{A}_1 = \{T\}$. For $n \ge 2$ two points are in the same part of $\mathcal{A}_n$ if they are in the same cell of each $\mathcal{B}_k$ with $k \le n - 2$. Show that this is an admissible sequence of partitions, and find $C$.
:::

::: exercise exr:gnc-equal {level=2}
Let $T$ have $N \ge 2$ points with $d(s, t) = a$ for $s \ne t$. Show that $\gamma_2(T, d) = a \sum_n 2^{n/2}$, where the sum is over $n = 0$ and all $n \ge 1$ with $2^{2^n} < N$. Deduce that $0.7 \, a \sqrt{\log N} \le \gamma_2(T, d) \le 4.2 \, a \sqrt{\log N}$.
:::

::: exercise exr:gnc-union {level=2}
Let $d$ be a distance on $T \cup S$, and let $T \cap S \ne \emptyset$. Show that $\gamma_2(T \cup S, d) \le (2 + \sqrt2) \max( \gamma_2(T, d), \gamma_2(S, d) )$. Why is a common point necessary?
:::

::: exercise exr:gnc-tail {level=2}
Prove @cor:gnc-tail. Take an admissible sequence as in the proof of @thm:gnc-upper, let $u \ge 0$, and let $m \ge 0$ be the least integer with $2^m \ge u^2$.

1. Use the threshold $K \sqrt{2^m + u^2} \, d(v, t_0)$ for the variables $X_v - X_{t_0}$ with $v \in T_m$, and the threshold $K \sqrt{3 \cdot 2^n} \, d(v, w)$ for the links of the levels $n > m$. Show that the exceptions have a total probability of at most $2e^{-u^2}$.
2. Add the links of one chain, and prove @eq:gnc-tail.
3. Integrate the tail to get the bound for $\mathbb{E} Y^2$.
:::

::: exercise exr:gnc-chevet {level=2}
Prove @cor:gnc-chevet. Let $X_{x,y} = \langle Ax, y \rangle$ on $T \times S$.

1. Show that $\lVert X_{x,y} - X_{x',y'} \rVert_{\psi_2} \le C K \big( r(S) \lvert x - x' \rvert + r(T) \lvert y - y' \rvert \big)$.
2. Compare with the Gaussian process after the corollary.
:::

::: exercise exr:gnc-subset {level=2}
Let $S \subseteq T$ be nonempty. An admissible sequence of $T$ can have points outside $S$, so it is not one of $S$.

1. Let $S$ be finite. Show that $\gamma_2(S, d) \le 2 \gamma_2(T, d)$.
2. Show with three points on a line that the factor $2$ is the best one.
3. Show for each $S$ that $\gamma_2(S, d) \le 5 \, \gamma_2(T, d)$.
:::

::: exercise exr:gnc-hull {level=3}
Prove @prop:gnc-hull. Let $d$ be the canonical metric, and take an admissible sequence with $\sup_t \sum_n 2^{n/2} d(t, T_n) \le 2 \gamma_2(T, d)$. Let $T_0' = \{t_0\}$ and $T_n' = T_{n-1} \cup \{t_0\}$ for $n \ge 1$.

1. Let $\pi_n(t)$ be a nearest point in $T_n'$. Show that $\sum_{n \ge 1} 2^{n/2} d(\pi_n(t), \pi_{n-1}(t)) \le \theta$ for all $t$, with a number $\theta \le CM$.
2. For $u \in T_n'$ and $v \in T_{n-1}'$ with $d(u, v) > 0$ take the variable $\theta \, 2^{-n/2} (X_u - X_v)/d(u, v)$. Put all these variables into one sequence and prove @eq:gnc-hull.
3. Write $X_t$ as the limit of convex combinations.
:::

::: exercise exr:gnc-measure {level=3}
Prove @prop:gnc-measure.

1. Right inequality: let $\mu$ be the mixture $\sum_n 2^{-n-1} \mu_n$, where $\mu_n$ is the uniform measure on $T_n$. Bound the integral for $t$ by the sum over the levels.
2. Left inequality: let $J$ be the supremum in @eq:gnc-measure for a measure $\mu$, let $J < \infty$, and let $r_n(t)$ be the infimum of all $\varepsilon > 0$ with $\mu(B(t, \varepsilon)) \ge 2^{-2^n}$. Show that $\Delta(T) \le 2J/\sqrt{\log 2}$ and $\sum_n 2^{n/2} r_n(t) \le (2 + \sqrt2) J/\sqrt{\log 2}$.
3. For $0 \le j \le n$ let $U_{n,j}$ be a maximal set of points $t$ with $r_n(t) \le 2^{-j} \Delta(T)$ and with mutual distances of at least $4 \cdot 2^{-j} \Delta(T)$. Bound the number of its points, and finish the proof.
:::

::: exercise exr:gnc-ellipsoid {level=3}
Prove the right inequality of @prop:gnc-ellipsoid without Gaussian variables. Let $\sigma^2 = \sum_i a_i^2$, let $I_k$ be the set of the $i \le n$ with $2^k \le i < 2^{k+1}$, and let $\alpha_k = a_{2^k}$, or $\alpha_k = 0$ if $2^k > n$.

1. Show that $\sum_k 2^k \alpha_k^2 \le 3 \sigma^2$. For $x \in \mathcal{E}$ let $x^{(k)}$ be its part with the coordinates in $I_k$. Show that $\lvert x^{(k)} \rvert \le \alpha_k c_k$ with numbers $c_k \ge 0$ that satisfy $\sum_k c_k^2 \le 1$.
2. Let $l \ge 0$. Build a set $V_l$ of at most $2^{2^{l+3}}$ points as follows. In a block $k < l$ round $c_k$ up to a number $2^{-j}$, $0 \le j \le l$, and use a net of the ball of radius $\alpha_k 2^{-j}$ with the radius $2^{-(l-k)} \alpha_k 2^{-j}$. In the blocks $k \ge l$ take $0$.
3. Bound $\sum_l 2^{l/2} d(x, V_l)$ by $C\sigma$, and finish the proof with @exr:gnc-subset.
:::

::: exercise exr:gnc-escape {level=3}
Let $A$ be a matrix as in @lem:gnc-increments, and let $T \subseteq S^{n-1}$ be closed and nonempty.

1. Show with @thm:gnc-deviation that there are universal constants $c, C > 0$ with this property: if $m \ge C K^4 (w(T) + 1)^2$, then $\mathbb{P}(\ker A \cap T \ne \emptyset) \le 2 \exp(-cm/K^4)$.
2. Compare the result with @thm:gcp-escape for a Gaussian matrix. What is better there, and what is better here?
3. Let $A$ have independent random signs and let $n \ge 2$. Which $T$ with two points has $\ker A \cap T \ne \emptyset$ with the probability $2^{1-m}$? So an exponent of the order $m$ is the best possible.
:::

::: exercise exr:gnc-bernoulli {level=4 source=bednorzlatala2014}
Let $T \subseteq \ell^2$ be nonempty, with $b(T)$ and $w(T)$ as in Section 12.8.

1. Prove @eq:gnc-bernoulli-easy. Show that $b(T) \le \sup_{t \in T_1} \sum_i \lvert t_i \rvert + \sqrt{\pi/2} \, w(T_2)$ if $T \subseteq T_1 + T_2$.
2. Suppose that @thm:gnc-bernoulli holds with a constant $C$ for each finite set of sequences with finitely many nonzero terms. Let $T = \{t^1, t^2, \ldots\}$ be countable with $b(T) < \infty$. Cut $t^1, \ldots, t^k$ after the coordinate $k$, take the decompositions of these finite sets, and find limits for a subsequence of the $k$. Prove the theorem for $T$ with the same $C$. Which theorem of Chapter 8 controls $w(T_2)$ in the limit?
3. Extend the result to all $T$.
:::

::: exercise exr:gnc-computing {level=2 compute=true}
Draw $50$ random sets. Each has between $10$ and $200$ standard Gaussian points in $\mathbb{R}^n$ with $1 \le n \le 30$, and each point is multiplied by $10^{-2U}$ with a uniform $U \in [0, 1]$. Compute $Q$ from @alg:gnc-partition and an estimate of $w(T)$ from $2{,}000$ samples. What are the least and the largest ratio $Q/w(T)$? Which ratio is impossible by @eq:gnc-computing?
:::

::: exercise exr:gnc-lean-sums {level=2 lean=true}
Prove the two counting facts of this chapter in Lean: the geometric sum of the weights, and the number of pairs of points of one level.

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

- **Teach a classmate.** Explain with @fig:gnc-two-sums why the sum of the largest numbers of the columns can be much larger than the largest sum of a row. Then say which of the two is the entropy bound.
- **Discuss.** The main theorem gives the right order for each Gaussian process, but its constant is large. For which questions is such a theorem useful, and for which is a simple union bound better?
- **Project.** Change @alg:gnc-partition so that a part is cut by the rule of @lem:gnc-cut, with estimates of $F(H)$ from samples. Compare the values with $Q$ for the sets of Section 12.9.
