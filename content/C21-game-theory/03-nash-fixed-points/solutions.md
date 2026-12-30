---
title: Solutions
---

## Check yourself

::: answer chk:nfix-opening
1. The numerators add up to $1 + \sum_{t'} g_{i t'}(\sigma)$, the denominator.
2. For the row player $g_{1 H} = 2 \cdot 0 \cdot 1 = 0$ and $g_{1 T} = 2 \max(0, -1) = 0$, so $p' = 1$. The column player gets $-1$ with heads and $1$ with tails, so her gains are $0$ and $2$, and $q' = (1 + 0)/(1 + 2) = \frac13$. So $\varphi(\sigma) = (1, \frac13)$.
:::

::: answer chk:nfix-sperner
1. The cells are the $k$ segments $\{ (k - j, j), (k - j - 1, j + 1) \}$. A facet of a segment is one point, and a door is a point with the label $0$.
2. Two. The doors are the facets with the labels $\{ 0, 1 \}$, and each of the two points with the label $0$ forms one with the point with the label $1$.
:::

::: answer chk:nfix-brouwer
1. $f(x) = (1 + x)/2$ maps $[0, 1)$ into $[\frac12, 1)$, and $f(x) = x$ only for $x = 1$. The set $[0, 1)$ is not closed.
2. The last step uses $\sum_i f_i(x) = 1 = \sum_i x_i$. For a map into a larger set, $f(x) = x/2$ has $f_i(x) \le x_i$ for all $i$ and all $x$.
:::

::: answer chk:nfix-nash
1. If $\sigma_i(s) = 0$, the fixed point equation at $s$ reads $0 = 0/(1 + G_i)$. It holds for every $G_i$ and says nothing.
2. $u_1(O, q) - u_1 = 2 q (1 - p) - (1 - p)(1 - q) = (1 - p)(3 q - 1)$, and $1 - p \ge 0$, so $g_{1 O} = (1 - p) \max(0, 3 q - 1)$.
:::

::: answer chk:nfix-correspondences
1. Both. If $x_k \to x$ and $0 \le y_k \le |x_k|$, a subsequence converges to some $y \in [0, |x|]$. For $y \in F(x)$ take $y_k = \min(y, |x_k|)$.
2. Here $m(\theta) = 0$ for $\theta \ne 0$ and $m(0) = 1$, so $m$ is not continuous.
:::

::: answer chk:nfix-kakutani
1. By Step 1 there is a $j$ with $|x - x_j| < \varepsilon$, and then $\psi_j(x) > 0$.
2. In Step 2, in the choice of the points $y_j \in F(x_j)$.
:::

::: answer chk:nfix-concave
1. It is increasing, so each set $\{ t : t^3 \ge \alpha \}$ is an interval, and $t^3$ is quasiconcave. It is not concave: $(\frac12)^3 = \frac18 < \frac12 = \frac12 (0^3 + 1^3)$.
2. Each best response is $\min(2, (9 - q_j)/2)$, and $q_j \le 2$ gives $(9 - q_j)/2 \ge \frac72 > 2$. So $q = (2, 2)$, at the price $6$.
:::

::: answer chk:nfix-complexity
1. $k + 1 = 4$, $z = (3, 3)$ and $\pi = (2, 1)$. The chain $(3, 3)$, $(3, 4)$, $(4, 4)$ gives the points $(3, 0, 1)$, $(3, 1, 0)$ and $(4, 0, 0)$. On the face $w_2 = 0$ the labels are $\mu(3, 1, 0) = 1$ and $\mu(4, 0, 0) = 0$.
2. The lower bound for the coordinate $i$ comes from the upper bounds for the $n$ other coordinates, through $\sum_j (f_j(x) - x_j) = 0$.
:::

::: answer chk:nfix-next
1. @thm:nfix-kakutani needs convex values. @thm:nfix-brouwer, and so the proof of @thm:nfix-nash by the Nash map, needs a continuous map.
2. The path of doors in the proof of @thm:nfix-sperner, the walk of @alg:nfix-door-walk, and the walk along the border between black and white in @exr:nfix-hex-no-draw.
:::

## Exercises

::: solution exr:nfix-sperner-line
The end points have the labels $0$ and $1$, and the three inner points each have the label $0$ or $1$, so there are $8$ labelings. A cell is a segment between neighbors, and it is fully labeled if the two labels differ. For the inner labels $000$, $001$, $010$, $011$, $100$, $101$, $110$, $111$ the counts are $1, 1, 3, 1, 3, 3, 3, 1$. All are odd.
:::

::: solution exr:nfix-ivt
Let $g(x) = f(x) - x$. It is continuous, $g(0) = f(0) \ge 0$ and $g(1) = f(1) - 1 \le 0$. By @thm:intermediate-value there is a $c \in [0, 1]$ with $g(c) = 0$, that is, $f(c) = c$.
:::

::: solution exr:nfix-disc-circle
On the open disc let $f(x) = (x + e_1)/2$. Then $|f(x)| \le (|x| + 1)/2 < 1$, and $f(x) = x$ only for $x = e_1$, which is not in the open disc. The disc is not closed. On the circle let $f(x) = -x$. It has no fixed point, and the circle is not convex.
:::

::: solution exr:nfix-pd-map
Here $u_1(C, q) = 3 q$ and $u_1(D, q) = 1 + 4 q$, so $u_1(C, q) - u_1 = -(1 - p)(1 + q) \le 0$ and $u_1(D, q) - u_1 = p (1 + q)$. By symmetry
$$ p' = \frac{p}{1 + p (1 + q)} , \qquad q' = \frac{q}{1 + q (1 + p)} . $$
So $p' = p$ means $p^2 (1 + q) = 0$, that is $p = 0$, and in the same way $q = 0$: the equilibrium $(D, D)$.
:::

::: solution exr:nfix-cube
Sorting the coordinates of $t$ gives a $\pi$ with $t \in T_\pi$. If $t \in T_\pi \cap T_{\pi'}$ and $j$ is the first index with $a = \pi(j) \ne \pi'(j) = b$, then $b$ comes after $a$ in $\pi$ and $a$ after $b$ in $\pi'$, so $t_a = t_b$.

The chain of $(0, \pi)$ is $y^j = e_{\pi(1)} + \dots + e_{\pi(j)}$. For $t \in T_\pi$ the numbers $s_0 = 1 - t_{\pi(1)}$, $s_j = t_{\pi(j)} - t_{\pi(j + 1)}$ and $s_n = t_{\pi(n)}$ are $\ge 0$, add up to $1$, and give $\sum_j s_j y^j = t$. So the convex set $T_\pi$ is the convex hull of the chain, a simplex, since the $y^j - y^0$ are linearly independent.
:::

::: solution exr:nfix-odd-count
Take $k = r$, the label $2$ where $v_2 \ge 1$, and the label $j \bmod 2$ at $(k - j, j, 0)$; since $k$ is odd, this is a Sperner labeling. A fully labeled cell has two points on the side $v_2 = 0$, and a chain raises $y_2$ only once, so these are neighbors with different labels. Each of the $k$ segments of the side lies in exactly one cell (@lem:nfix-kuhn-cells, part 3), whose third point has the label $2$. So there are $r$ fully labeled cells.
:::

::: solution exr:nfix-ball-radial
1. $p$ is a maximum of finitely many linear functions. If $x \ne 0$ and $p(x) \le 0$, then all $t x$, $t \ge 0$, lie in $P$, which is then not bounded.
2. $P = \{ p \le 1 \}$ and $|h(x)| = p(x)$. The map $g(y) = |y| \, y / p(y)$, $g(0) = 0$, has $p(g(y)) = |y|$, $h(g(y)) = y$ and $g(h(x)) = x$. By @thm:extreme-value-rn, $c = \min_{|u| = 1} p(u) > 0$, so $p(y) \ge c |y|$, and $|h(x)| \to 0$, $|g(y)| \le |y| / c \to 0$ at $0$.
3. The simplex $S$ of Step 2 is such a $P$, with all $b_i = M$. Pass from $S$ to the ball with $h$, as in Step 2.
:::

::: solution exr:nfix-continuum
Player 1's best reply to $y$ is $x = y$, and player 2's best replies to $x$ give $\max(x, 1 - x)^2 \ge \frac14$. So a pure equilibrium would have $x = y$ and the payoff $0$ for player 2, which is not a best reply.

Let $\nu$ give $0$ and $1$ the probability $\frac12$ each. Against $x = \frac12$, each $y$ gets $(\frac12 - y)^2 \le \frac14$, as much as $\nu$. Against $\nu$, the point $x$ gets $-\frac12 (x^2 + (1 - x)^2) \le -\frac14$, with equality at $x = \frac12$.
:::

::: solution exr:nfix-not-uhc
1. Let $(x_k, y_k) \to (x, y)$ in the graph. Either $x_k = 0$ infinitely often and $(x, y) = (0, 0)$, or $x_k = 1/y_k$ for large $k$; then $|y_k| \ge 1/(|x| + 1)$, so $y \ne 0$ and $x = 1/y$. The points $x_k = 1/k$, $y_k = k$ show that $F$ is not upper hemicontinuous at $0$.
2. If the condition fails for $U$, there are $x'_k \to x$ and $y_k \in F(x'_k) \setminus U$, and a subsequence converges to a point of $F(x) \subseteq U$, a contradiction since $U$ is open. Conversely, let $x_k \to x$ and $y_k \in F(x_k)$. With $U = \emptyset$ the case $F(x) = \emptyset$ is clear. Otherwise the open sets $\{ y : \operatorname{dist}(y, F(x)) < 1/m \}$ give $\operatorname{dist}(y_k, F(x)) \to 0$. By @cor:mcont-nearest-point there are $z_k \in F(x)$ at this distance from $y_k$, and if $z_{k_j} \to z \in F(x)$, then $y_{k_j} \to z$.
:::

::: solution exr:nfix-kakutani-convex
The graph is $[0, \frac12] \times \{ 1 \} \cup [\frac12, 1] \times \{ 0 \}$, a union of two closed segments, so it is closed. All values are nonempty. A fixed point $x < \frac12$ would need $x = 1$, a fixed point $x > \frac12$ would need $x = 0$, and $\frac12 \notin \{ 0, 1 \}$. The value $F(\frac12)$ is not convex.
:::

::: solution exr:nfix-door-walk-compute
The coordinates of $f(x)$ are $\ge 0$ and add up to $(\sum_i x_i + \sum_i x_i^2)/(1 + |x|^2) = 1$, and at the center each is $(\frac13 + \frac19)/\frac43 = \frac13$. The test `TestExercise` gives the table. The point is the one with the label $0$, and the error is the largest $|f(x) - x|_\infty$ at the points of the cell.

| $k$ | steps | evaluations | point | error |
| --- | --- | --- | --- | --- |
| $10$ | $19$ | $15$ | $(0.3, 0.3, 0.4)$ | $0.0765$ |
| $100$ | $169$ | $120$ | $(0.33, 0.33, 0.34)$ | $0.00827$ |
| $1000$ | $1669$ | $1170$ | $(0.333, 0.333, 0.334)$ | $0.000833$ |

The error falls like $1/k$, and the steps grow like $k$, far below the bound $2 (k + 1)^2$. Points with $w_2 = 0$ need no evaluation.
:::

::: solution exr:nfix-hex-no-draw
Add a frame of cells with $a$ or $b$ in $\{ 0, m + 1 \}$: the cells $(0, b)$ and $(m + 1, b)$, $1 \le b \le m$, are black, the others white. Cut each unit square into the triangles $\{ z, z + e_1, z + e_1 + e_2 \}$ and $\{ z, z + e_2, z + e_1 + e_2 \}$, whose edges join neighbors. An edge lies in two triangles, or in one if it is on the border.

An edge is mixed if its ends have different colors. A triangle has $0$ or $2$ mixed edges, and on the border the mixed edges are the four corner edges, such as $\{ (0, 0), (0, 1) \}$. Walk from this edge through triangles and mixed edges. As for doors, the walk never returns, so it ends at another corner edge. The two mixed edges of a triangle have black ends that are equal or neighbors, and the same holds for white. So the black ends form a black chain, and the white ends a white chain.

If the walk ends at $\{ (m + 1, 0), (m + 1, 1) \}$, the black chain joins $a = 0$ to $a = m + 1$. Its part after the last visit to $a = 0$ and before the first visit to $a = m + 1$ is a black chain on the board from $a = 1$ to $a = m$. If it ends at a top corner edge, the white chain gives in the same way a white chain from $b = 1$ to $b = m$.
:::

::: solution exr:nfix-kkm
For $v \in V_k$, the point $v / k$ lies in the hull of the $e_i$, $i \in \operatorname{supp} v$, so in some $C_i$ with $i \in \operatorname{supp} v$; let $\lambda(v)$ be such an $i$. By @thm:nfix-sperner there are points $x^{k, i} \in C_i$ within $1/k$ of each other. As in Step 1 of @thm:nfix-brouwer, along a subsequence all $x^{k, i}$ converge to one $x$, and $x$ lies in every $C_i$, since the $C_i$ are closed.
:::

::: solution exr:nfix-kakutani-brouwer
1. $F(x) = \{ f(x) \}$ has nonempty convex values, and its graph is closed, since $(x_k, f(x_k)) \to (x, y)$ gives $y = f(x)$. A point $x \in F(x)$ is a fixed point of $f$.
2. A Nash equilibrium $(x^*, y^*)$ of $(A, -A)$ has $x^{\mathsf T} A y^* \le x^{*\mathsf T} A y^* \le x^{*\mathsf T} A y$ for all $x$ and $y$. So it is a saddle point, and @prop:zsum-saddle gives the value and optimal strategies.
:::

::: solution exr:nfix-hex-brouwer
Let $f$ have no fixed point. By @thm:extreme-value-rn, $|f(x) - x|_\infty \ge \varepsilon > 0$ on the square, and by @thm:uniform-continuity-rn there is an $m$ with $1/(m - 1) < \varepsilon / 2$ and $|f(x) - f(x')|_\infty < \varepsilon / 2$ for $|x - x'|_\infty \le 1/(m - 1)$. Give the cell $(a, b)$ the point $x = (a - 1, b - 1)/(m - 1)$, and color it black if $|f_1(x) - x_1| \ge \varepsilon$; if it is white, then $|f_2(x) - x_2| \ge \varepsilon$.

If neighbors $x$, $x'$ are black with $f_1(x) - x_1 \ge \varepsilon$ and $f_1(x') - x'_1 \le -\varepsilon$, then $2 \varepsilon \le (f_1(x) - f_1(x')) - (x_1 - x'_1) < \varepsilon$. So $f_1 - x_1$ has one sign along a black chain. But it is $\ge 0$ where $x_1 = 0$ and $\le 0$ where $x_1 = 1$. So there is no black chain from $a = 1$ to $a = m$, and with $f_2$ no white chain from $b = 1$ to $b = m$, against part 1.
:::

::: solution exr:nfix-sperner-lean
From $n$ to $n + 1$ the set gains the index $n$ exactly when $f(n) \ne f(n + 1)$; then check the eight cases. Lean 4 with Mathlib accepts this file.
```lean
import Mathlib

/-- The parity of the number of label changes along a path. -/
theorem changes_parity (f : ℕ → Bool) (n : ℕ) :
    ((Finset.range n).filter (fun i => f i ≠ f (i + 1))).card % 2 = 1 ↔ f 0 ≠ f n := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.range_add_one, Finset.filter_insert]
    have hn : n ∉ (Finset.range n).filter (fun i => f i ≠ f (i + 1)) := by simp
    generalize ((Finset.range n).filter (fun i => f i ≠ f (i + 1))) = s at ih hn ⊢
    by_cases h : f n ≠ f (n + 1)
    · rw [ite_eq_left_of_eq_true _ _ (eq_true h), Finset.card_insert_of_notMem hn]
      revert ih h
      generalize f 0 = a
      generalize f n = b
      generalize f (n + 1) = c
      cases a <;> cases b <;> cases c <;> simp <;> omega
    · rw [ite_eq_right_of_eq_false _ _ (eq_false h)]
      revert ih h
      generalize f 0 = a
      generalize f n = b
      generalize f (n + 1) = c
      cases a <;> cases b <;> cases c <;> simp

/-- Sperner's lemma in dimension one: a path whose ends carry the labels
`false` and `true` has an odd number of steps where the label changes. -/
theorem sperner_one (f : ℕ → Bool) (n : ℕ) (h0 : f 0 = false) (hn : f n = true) :
    Odd ((Finset.range n).filter (fun i => f i ≠ f (i + 1))).card := by
  rw [Nat.odd_iff, changes_parity, h0, hn]
  decide
```
:::
