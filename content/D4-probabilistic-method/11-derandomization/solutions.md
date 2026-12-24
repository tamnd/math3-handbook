---
title: Solutions
---

## Check yourself

::: answer chk:drnd-opening
1. Here $m = 3$, and after two steps $c_2 = 0$ and $e_2 = 1$. So the conditional mean is $0 + (3 - 1)/2 = 1$.
2. $v_1$ goes to side 0, and $v_2$ to side 1. $v_3$ sees one placed neighbor on each side, a tie, so it goes to side 0. The cut has the 2 edges $v_1 v_2$ and $v_2 v_3$. No cut of a triangle has 3 edges, since the three vertices would need three different sides, so 2 is the best.
3. After the last step all sides are fixed, so the condition holds at exactly one outcome, and $X$ has one value on it. In @eq:drnd-cut-mean, $e_n = m$, so the mean is $c_n$, the size of the cut.
:::

::: answer chk:drnd-conditional
1. $(11/4 + 7/2)/2 = (11/4 + 14/4)/2 = 25/8$.
2. At least $(1 - 1/4) \cdot 3 = 9/4$, so at least 3 clauses, since the count is an integer. So it satisfies all 3.
3. The bound is $\binom{4}{3} 2^{1 - 3} = 1$. The algorithm guarantees at most 1 monochromatic triangle.
:::

::: answer chk:drnd-games
1. There are $\binom{5}{4} = 5$ winning sets with 6 edges each, so $\Phi_0 = 5/64 < 1/2$. The theorem applies, and Breaker wins.
2. Each of the two sets has 2 free points, $y$ and one other. So $w(y) = 1/4 + 1/4 = 1/2$.
3. A round pairs a move of Breaker with the next move of Maker. The first move of Maker has no move of Breaker before it, so it can raise $\Phi$ with nothing to pay for it. It at most doubles $\Phi_0$, and this is why the condition is $\Phi_0 < 1/2$.
:::

::: answer chk:drnd-pessimistic
1. It is an upper bound for itself, and it is the weighted average of its next values, so it does not increase for some choice. But $B$ is a union of $m$ events that depend on each other, and its conditional probability has no short formula. The estimator @eq:drnd-balance-estimator has one.
2. The sum is $(\cosh \lambda)^2 \sinh(2 \lambda) + \sinh(-\lambda)$. Since $\sinh(2 \lambda) > \sinh \lambda > 0$ and $\cosh \lambda \ge 1$, it is positive. So the point gets the sign $-1$.
3. $t = \sqrt{2 \cdot 16 \ln 16} = \sqrt{32 \ln 16} \approx 9.419$, and $\lambda = t/16 \approx 0.589$.
:::

::: answer chk:drnd-kwise
1. The rows $(B_1, B_2)$ give $(Y_{\{1\}}, Y_{\{2\}}, Y_{\{1, 2\}})$ as follows: $(0, 0)$ gives $(0, 0, 0)$, $(0, 1)$ gives $(0, 1, 1)$, $(1, 0)$ gives $(1, 0, 1)$, and $(1, 1)$ gives $(1, 1, 0)$.
2. There are $3^2 = 9$ points. $X_0 = a_0$ and $X_2 = a_0 + 2 a_1$, so $a_0 = 1$ and $2 a_1 = -1 = 2$, that is $a_1 = 1$. Exactly one point, $9 \cdot (1/3)^2 = 1$.
3. For a set $I$ of fewer than $k$ points, the proof adds points to get $k$ distinct elements of $\mathbb{F}_p$. This needs $p \ge k$.
:::

::: answer chk:drnd-lower
1. The bound is $\binom{7}{0} + \binom{7}{1} = 8$. The space for $b = 3$ has 8 points; its 7 bits are pairwise independent, and the bound for $k = 2$ is also 8.
2. Each $X_j$ must have a positive variance $\sigma_j^2$, since the proof divides by $\sigma_j$.
3. The mean of $W_S W_T$ involves the variables of $S \cup T$, and these are at most $2 \lfloor k/2 \rfloor \le k$. With larger sets, more than $k$ variables would appear, and $k$-wise independence would not apply.
:::

::: answer chk:drnd-limits
1. When the local lemma is needed, the mean number of bad events is often 1 or more, and the good event can have an exponentially small probability. The guarantee $X \le \mathbb{E} X$ of the method then gives nothing.
2. Spencer's theorem (@thm:dsc-spencer), or the partial colorings of Lovett and Meka (@prop:dsc-lovett-meka).
3. Weights that act as a pessimistic estimator.
:::

## Solutions and hints

::: solution exr:drnd-cycle-hand
Let the cycle be $v_1 v_2 v_3 v_4 v_5$, with $m = 5$. $v_1$ goes to side 0, and the mean stays $5/2$. $v_2$ sees $v_1$ on side 0 and goes to side 1, and the mean is 3. $v_3$ goes to side 0, with the mean $7/2$, and $v_4$ to side 1, with the mean 4. $v_5$ sees $v_4$ on side 1 and $v_1$ on side 0, a tie, so it goes to side 0, and the mean stays 4. The sides are $0, 1, 0, 1, 0$, and the cut has the 4 edges other than $v_5 v_1$. A cut with all 5 edges would give the odd cycle a proper coloring with two colors, which does not exist. So 4 is the largest.
:::

::: solution exr:drnd-sat-hand
For $x_1$, the clauses $x_1 \lor x_2$ and $x_1 \lor \neg x_2$ give $w_+ = 1/2 + 1/2 = 1$, and the other two give $w_- = 1$. A tie sets $x_1$ true. Then the first and third clauses are satisfied. For $x_2$, the clause $\neg x_1 \lor x_2$ has $u = 0$ and gives $w_+ = 1$, and $\neg x_1 \lor \neg x_2$ gives $w_- = 1$. So $x_2$ is true, and 3 clauses are satisfied. An assignment $(a, b)$ makes exactly one of the four clauses false: the clause whose two literals are false at $(a, b)$. So every assignment satisfies exactly 3 clauses, which is $(1 - 2^{-2}) \cdot 4$.
:::

::: solution exr:drnd-tic-tac-toe
$\Phi_0 = 8 \cdot 2^{-3} = 1$. After Maker claims the center, the 4 lines through it have 2 free points and the other 4 have 3. So $\Phi = 4/4 + 4/8 = 3/2$. The theorem needs $\Phi_0 < 1/2$.

Number the cells $1, 2, 3$ in the top row, $4, 5, 6$ in the middle and $7, 8, 9$ at the bottom. Maker claims 5. If Breaker claims an edge cell, by symmetry 2, Maker claims 1. Breaker must claim 9. Then Maker claims 7 and threatens both 3 and 4, and Breaker cannot block both. If Breaker claims a corner, by symmetry 1, Maker claims 6. Breaker must claim 4. Then Maker claims 3 and threatens both 7 and 9. In both cases Maker wins.
:::

::: solution exr:drnd-ramsey-small
The bound is $\binom{5}{3} 2^{-2} = 10/4 = 5/2$, so the method gives at most 2 monochromatic triangles. Color the cycle $0, 1, 2, 3, 4$ red and the other five edges blue. The blue edges form the cycle $0, 2, 4, 1, 3$. A cycle of length 5 has no triangle, so neither color has one. For $n = 6$ the bound is $\binom{6}{3}/4 = 5$.
:::

::: solution exr:drnd-poly-size
The space has $7^3 = 343$ points. The bound for $n = 7$ and $k = 3$ is $\binom{7}{0} + \binom{7}{1} = 8$.
:::

::: solution exr:drnd-greedy-bad
We show that $x_i$ and $y_i$ go to side 0 for odd $i$ and to side 1 for even $i$. Assume this for the indices less than $i$. The placed neighbors of $x_i$ are $y_1, \dots, y_{i-1}$, and those of $y_i$ are $x_1, \dots, x_{i-1}$. Among $1, \dots, i - 1$ there are $\lceil (i-1)/2 \rceil$ odd and $\lfloor (i-1)/2 \rfloor$ even indices. For odd $i$ the counts are equal, so the tie sends both vertices to side 0. For even $i$ side 0 has one more, so both go to side 1.

An edge $x_i y_j$, with $i \ne j$, is cut exactly when $i$ and $j$ have different parity. There are $t/2$ odd and $t/2$ even indices, so $2 (t/2)^2 = t^2/2$ edges are cut. The graph is bipartite, so the cut between $\{x_i\}$ and $\{y_i\}$ has all $t(t - 1)$ edges. The ratio $t/(2(t-1))$ tends to $1/2$.
:::

::: solution exr:drnd-weighted-cut
Let $a$ and $b$ be the total weights of the edges from $v_j$ to placed neighbors on side 0 and on side 1, and put $v_j$ on side 1 if $a > b$. Let $X$ be the weight of a random cut. Then $\mathbb{E} X = C/2$, and as in @eq:drnd-cut-mean, $\mathbb{E}[X \mid s(v_1), \dots, s(v_j)] = c_j + (C - e_j)/2$, where $c_j$ and $e_j$ are now total weights. Side 1 gives a mean larger by $a - b$ than side 0, so the rule is the method, and @eq:drnd-end gives a cut of weight at least $C/2$.
:::

::: solution exr:drnd-breaker-first
Pair each move of Breaker with the next move of Maker. As in the proof of @thm:drnd-erdos-selfridge, no round raises $\Phi$, and a last move of Breaker only lowers it. There is no first move of Maker outside a round. So $\Phi \le \Phi_0 < 1$ after every move, and Maker never owns a winning set. For the sum 1, take two points $u, v$ and the winning sets $\{u\}$ and $\{v\}$. Breaker claims one, and Maker claims the other and wins.
:::

::: solution exr:drnd-property-b
Color each vertex red or blue by a fair coin, and let $X$ be the number of monochromatic edges. Then $\mathbb{E} X = m 2^{1-k} < 1$. Fix the colors of some vertices. For an edge with $f$ free vertices, its conditional probability to be monochromatic is 0 if it has both colors, $2^{-f}$ if it has one color, and $2^{1-f}$ if it has none, as in @eq:drnd-clique-mean. Color the vertices in turn, each with the color that gives the smaller sum over its edges. By the method the coloring has $X \le \mathbb{E} X < 1$, so $X = 0$. With the counts of each edge kept, a vertex of degree $d$ needs $O(d)$ operations, so the time is $O(n + km)$ for $n$ vertices and $m$ edges.
:::

::: solution exr:drnd-small-sets
Let $t = \sqrt{2 s \ln(2m)}$ and $\lambda = t/s$, and use the same $Z$ and $U_j$. At the start $r_i = \lvert S_i \rvert \le s$, so
$$ U_0 \le 2m \, e^{-\lambda t} (\cosh \lambda)^s < 2m \, e^{-\lambda t + \lambda^2 s/2} = 2m \, e^{-t^2/(2s)} = 1 . $$
The rest of the proof does not change.
:::

::: solution exr:drnd-lean-step
```lean
import Mathlib

open Finset
open scoped BigOperators

/-- One step of the method of conditional expectations: a weighted average
of two values with equal weights is at most one of them. -/
theorem drnd_step_two (a x y : ℝ) (h : a ≤ (x + y) / 2) : a ≤ x ∨ a ≤ y := by
  by_contra hc
  push Not at hc
  linarith [hc.1, hc.2]

/-- The step for a finite set of equally likely choices. -/
theorem drnd_step {ι : Type*} (s : Finset ι) (hs : s.Nonempty) (f : ι → ℝ) (a : ℝ)
    (h : a ≤ 𝔼 i ∈ s, f i) : ∃ i ∈ s, a ≤ f i :=
  Finset.exists_le_of_le_expect hs h

/-- The root of the tree in the figure is the average of its children. -/
example : (25 : ℚ) / 8 = (11 / 4 + 7 / 2) / 2 := by norm_num
```
The code was checked with Lean 4.36.0 and Mathlib.
:::

::: solution exr:drnd-compute-cut
A run with the generator PCG of Go, seeded with $(2026, 1)$, gave graphs with 94.0 edges in the mean and largest cuts of 63.8 edges in the mean. The largest cut needs a search of $2^{19}$ cuts, since the side of one vertex can be fixed. As fractions of the largest cut, `MaxCut` reached 0.944 in the mean and 0.844 at the lowest. `EnumerationCut` reached 0.886 and 0.828, and the best of 20 random cuts 0.857 and 0.793. All methods are far above the guarantee $m/2$, which is about $0.74$ of the largest cut here. The method of conditional expectations does best, and the search of the pairwise independent space does better than 20 random cuts.
:::

::: solution exr:drnd-three-wise
Let $S, T, U$ be distinct sets that contain 1. For a nonempty part of $\{S, T, U\}$, the sum modulo 2 of its bits is $Y_R$, where $R$ is the set of indices in an odd number of its members. One set gives $R = S$. Two distinct sets give a nonempty $R$. All three give $R \ni 1$. So $R$ is never empty, and $Y_R$ is uniform by the proof of @prop:drnd-pairwise-bits.

The map from $(B_1, \dots, B_{b+1})$ to $(Y_S, Y_T, Y_U)$ is linear over $\mathbb{F}_2$. If its image were not all of $\mathbb{F}_2^3$, it would lie in a subspace of dimension 2, and some nonzero $c \in \mathbb{F}_2^3$ would have $c_1 Y_S + c_2 Y_T + c_3 Y_U = 0$ always. This sum is a $Y_R$ as above, which is not always 0. So the map is onto, and each value has $2^{b+1-3}$ preimages. Hence $(Y_S, Y_T, Y_U)$ is uniform on $\{0, 1\}^3$, and the three bits are independent.

There are $n = 2^b$ bits on $2^{b+1} = 2n$ points, and the bound for $k = 3$ is $1 + n$.
:::

::: solution exr:drnd-biased
Let $\Phi = \sum_{A \text{ alive}} (1 + q)^{-f(A)}$, and let the weight of a free point be the sum of the terms of the alive sets through it. A move of Maker at $x$ multiplies the terms through $x$ by $1 + q$, so it raises $\Phi$ by $q$ times the weight of $x$. A move of Breaker at $y$ lowers $\Phi$ by the weight of $y$.

The first move of Maker raises $\Phi$ by at most $q \Phi_0$, so then $\Phi \le (1 + q) \Phi_0 < 1$. In a later round Breaker claims $y_1, \dots, y_q$, each of largest weight at its time, and then Maker claims $x$. Weights only fall during the moves of Breaker. So the weight of $x$ before Maker's move is at most its weight before the move $y_i$, which is at most the weight of $y_i$ then. Summing over $i$, Maker's rise is at most Breaker's fall. Hence $\Phi < 1$ after every move. A winning set of Maker would add 1 to $\Phi$, so Breaker wins.
:::

::: solution exr:drnd-kwise-sat
A clause has 3 different variables. Their values are independent and uniform, so the clause is false with probability $1/8$. By linearity the mean number of satisfied clauses is $7m/8$, and some point of the space reaches it. Let $b \ge 2$ be least with $2^b \ge n$, and give the variables distinct bits $Y_S$ of @exr:drnd-three-wise. The space has $2^{b+1}$ points, fewer than $4n$ for $n \ge 3$ and 8 otherwise. A test of all points takes time $O(n (n \log n + m))$.
:::

::: solution exr:drnd-full-independence
Pick for each $j$ a value $v_j$ of positive probability. By independence $\mathbb{P}(X_1 = v_1, \dots, X_n = v_n) = \prod_j \mathbb{P}(X_j = v_j) > 0$, so the event holds at some point of positive probability. Different choices give disjoint events. So there are at least $s_1 \cdots s_n \ge 2^n$ points. @thm:drnd-sample-lower with $k = n$ gives $\sum_{i \le n/2} \binom{n}{i}$, which lies between $2^{n-1}$ and $2^n$. So the direct count is better for full independence.
:::

::: hint exr:drnd-lattice
Let $q_j = 1$ with probability $p_j$, independently, and $D_i = \sum_j a_{ij} (q_j - p_j)$. Each term has mean 0 and values in an interval of length $a_{ij} \le 1$, so $\mathbb{E} e^{\pm \lambda a_{ij} (q_j - p_j)} \le e^{\lambda^2/8}$. Use $Z = \sum_i e^{-\lambda t} (e^{\lambda D_i} + e^{-\lambda D_i})$. Its conditional mean is a sum of products of exact factors $p e^{\lambda a (1-p)} + (1-p) e^{-\lambda a p}$, so it can be computed. With $t = \sqrt{n \ln(4m)/2}$ and $\lambda = 4t/n$, $U_0 \le 2m \, e^{-\lambda t + \lambda^2 n/8} = 2m \, e^{-2t^2/n} = 1/2$. Then @prop:drnd-estimator gives $q$.
:::

::: hint exr:drnd-cube-lines
Write a line as a sequence of $k$ points. Each coordinate is constant, with $k$ choices, or runs up from 1 to $k$, or runs down from $k$ to 1, and not all coordinates are constant. This gives $(k+2)^d - k^d$ sequences, and each line comes from two of them, one the reverse of the other. Breaker wins if the number of lines times $2^{-k}$ is less than $1/2$. For $d = 2$ the condition is $4k + 4 < 2^k$, first true at $k = 5$. For $d = 3$ it is $6k^2 + 12k + 8 < 2^k$, first true at $k = 10$.
:::
