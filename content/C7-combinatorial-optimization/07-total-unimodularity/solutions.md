---
title: Solutions
---

## Check yourself

::: answer chk:tuni-opening
1. The price of hour 4 is 2, so the bound is $57 + 2 = 59$. It is reached: hire 2, 1, 0, 0, 3, 3 people. This gives $2, 2, 3, 6, 4, 4, 3, 3$ people in the eight hours and costs $18 + 8 + 12 + 21 = 59$.
2. The rows 1 and 2 are equal, and so are the rows 7 and 8. The shifts that cover hour 1 also cover hour 2. So only the larger one of the two needs matters.
3. The value is $\frac{63}{4} + 30 = 45.75$. All whole points have whole values, so none has more than 45. The point $(3, 3)$ has the value $21 + 24 = 45$, and it satisfies both conditions, since $15 + 27 = 42$.
4. The linear program needs $\frac{3k}{2}$: each person covers two blocks, and $\frac k2$ people on each shift are enough. A whole plan needs at least $\lceil \frac{3k}{2} \rceil$ people. This is enough: for an odd $k$ take $\frac{k + 1}{2}$, $\frac{k + 1}{2}$ and $\frac{k - 1}{2}$.
:::

::: answer chk:tuni-integer-program
1. The integer points are 1, 2, 3, so $P_I = [1, 3]$. The largest values of $cx$ are $3c$ and $\frac72 c$ for $c > 0$, and $c$ and $\frac12 c$ for $c < 0$. They are equal only for $c = 0$.
2. $(1 - x_u) + (1 - x_v) + (1 - x_w) \ge 1$, that is, $x_u + x_v + x_w \le 2$.
3. The value of a whole point need not be an integer. For $x_1 \le 1$, $x_2 \le 0$ and $x \ge 0$ both values are $\frac12$, but $\lfloor \frac12 \rfloor = 0$.
4. Only for clauses with one literal or none. A clause with $k$ literals has the left side $\frac k2$, and this is at least 1 for $k \ge 2$.
:::

::: answer chk:tuni-unimodular
1. The first one has the determinant 2, so it is not. The second one has the entries 1 and the determinant 0, so it is.
2. Take $b = (1, 0)$. Both rows hold with equality at $(\frac12, \frac12)$.
3. The system is $Ax \le b$, $-Ax \le -b$, $x \le u$, $-x \le 0$. Its matrix comes from $A$ by the operations of @lem:tuni-operations, and its right side is an integer vector. So @lem:tuni-integral applies.
4. In the rule of Cramer: the numerators are determinants of matrices with a column of entries of $d$.
:::

::: answer chk:tuni-two-colors
1. The signs $+, -, +, -$ in this order. The sum of the rows is $a_1 - a_2 + a_5 - a_8 = (0, 1, 0, 0, 1, -1)$.
2. Give the vertices of $R$ on one side the sign 1 and those on the other side $-1$. The two ones of a column are on different sides. So the sum in $R$ is 0 if both are in $R$, and $\pm 1$ or 0 otherwise.
3. Yes. Each row has two ones, at positions $j$ and $j + 1$ in a cycle of four columns. So the transpose has two ones in each column and belongs to a cycle with four vertices, which is bipartite. Question 2 gives the good colorings.
4. In $yB \neq 0$ and in $q \neq 0$, and when we divide by $B$ in $y = \varepsilon e_1 B^{-1}$.
:::

::: answer chk:tuni-network
1. The path is $6, 4, 5$. It uses $a_5$ and $a_4$ forward, so the column is $(0, 0, 0, 1, 1)$.
2. The path uses $a_1$ backward and $a_2$ forward. It goes from 3 to 2 and then to 1. So the arc is $(3, 1)$.
3. $1 + (-1)^4 = 2$.
4. Part 1 says $0 = 0$, since $U = \{s\}$ has no arcs. Part 2 says that the empty matching and the empty cover have the size 0. In part 3 both numbers are 0: no chain is needed for the empty set.
:::

::: answer chk:tuni-chvatal-gomory
1. With $\frac13$ we get $x + \frac53 y \le \frac{11}{3}$, and the cut is $x + y \le 3$. With $\frac15$ the cut is $0x + y \le 2$.
2. We get $3x + 4y \le \lfloor 21.75 \rfloor = 21$. This is the sum of $x + y \le 6$ and $2x + 3y \le 15$.
3. For odd $k$. For even $k$ half of the sum of all vertex inequalities gives $x(E) \le \frac k2$, and the matching with $\frac k2$ edges shows that $\frac12 (k - 1)$ is not valid.
4. Then $P = P_I$ for a bounded $P$, and $P_I \subseteq P' \subseteq P$. In general, a valid inequality $wx \le \delta$ with integer $w$ has a maximum at an integer point, so the maximum is an integer, and rounding $\delta$ down cuts off nothing.
:::

::: answer chk:tuni-valid
1. The cover $\{1, 2, 3\}$: the sum is $\frac{19}{7} > 2$. For $\{2, 3, 5\}$ the sum is 2, and for the other covers it is smaller.
2. If we take the thing 5, there is room for 7. Then at most one of the things 1, 2, 3 fits, so the coefficient is $2 - 1 = 1$. The result is $x_1 + x_2 + x_3 + x_5 \le 2$.
3. If $a_j > b$, all points of $K$ have $x_j = 0$. Then the dimension is at most $n - 1$.
4. $x_1 + x_2 + x_3 \le 1$, since $k = 1$.
:::

::: answer chk:tuni-lagrangian
1. $L(2) = 77 - 2 = 75$, by the things 1 and 5.
2. For equations the term $\lambda(b - Ax)$ is 0 for each feasible $x$, whatever sign $\lambda$ has. So $L(\lambda) \ge \operatorname{opt}$ for all $\lambda$.
3. No. The cube is an integral polyhedron, so the best bound is $\operatorname{lp}$.
4. The slope is $-1$. It is the unused time $7 - 8$ of the set $\{1, 5\}$: this set needs one hour too many.
:::

::: answer chk:tuni-computing
1. The values of whole solutions are integers. So no solution below this node is better than $\lfloor v \rfloor$.
2. The first linear program has the solution $x_1 = \frac12$. The two new nodes have $x_1 = 0$ and $x_1 = 1$, and both have no solution. So the list becomes empty, and the answer is that there is no solution.
3. The best value was 77 already, from the node with $x_1 = 1$. Since $\lfloor 75.75 \rfloor = 75 \le 77$, step 4 ends this node.
4. Yes, it could, and no claim needs such a search. The proof uses only that each cut is valid and new. The program is correct even if the search finds nothing at all; then it is branch and bound.
:::

## Exercises

::: solution exr:tuni-three-by-four
Each column has at most one entry $1$ and at most one entry $-1$. So for each set $R$ of rows put all rows into the first class. The sum of the rows has only the entries $0, 1, -1$.
:::

::: solution exr:tuni-cycle-det
With the edges 12, 23, 34, 41 the matrix is
$$ \begin{pmatrix} 1 & 0 & 0 & 1 \\ 1 & 1 & 0 & 0 \\ 0 & 1 & 1 & 0 \\ 0 & 0 & 1 & 1 \end{pmatrix} , $$
and its determinant is $1 - 1 = 0$. The signs $+, -, +, -$ give the sum 0: each edge joins two vertices with different signs. For five vertices such signs would alternate around an odd cycle, which is impossible. Indeed the determinant is 2, so the rows are linearly independent.
:::

::: solution exr:tuni-hull-triangle
The integer points are $(0,0), (1,0), (2,0), (3,0)$, $(0,1), (1,1), (2,1)$ and $(0,2)$. The corners of the hull are $(0, 0)$, $(3, 0)$, $(2, 1)$ and $(0, 2)$. The inequalities are $x, y \ge 0$, $x + y \le 3$ and $x + 2y \le 4$. Both new ones are cuts: the weight $\frac12$ gives $x + \lfloor \frac32 \rfloor y \le \lfloor \frac72 \rfloor = 3$, and the weight $\frac23$ gives $\lfloor \frac43 \rfloor x + 2y \le \lfloor \frac{14}{3} \rfloor = 4$. So one round is enough.
:::

::: solution exr:tuni-half-half
The sum is $3x + 5y \le 25.5$, and the cut is $3x + 5y \le 25$. At the corner the left side is $\frac{27}{4} + \frac{75}{4} = 25.5$. The line of the cut meets $x + y = 6$ at $(\frac52, \frac72)$, and there the value is $\frac{25}{2} + 28 = 40.5$. This is the optimum: one half of $x + y \le 6$ plus $\frac32$ of $3x + 5y \le 25$ is $5x + 8y \le 3 + 37.5 = 40.5$.
:::

::: solution exr:tuni-add-identity
Let $R$ be a set of rows of $(A, I)$. The same rows of $A$ have a good coloring. In a column of $I$ there is at most one 1, so its signed sum is $0$ or $\pm 1$ for each coloring. So the coloring is good for $(A, I)$ too. For the second question take $A = (1, -1)$. With the row $(1, 1)$ the determinant is $1 + 1 = 2$.
:::

::: solution exr:tuni-two-ones
Let $A$ be totally unimodular. Take a good coloring of all rows. In a column with two ones the signed sum is $2$, $-2$ or $0$, and only 0 is allowed. So the two ones are in different classes.

Now let the classes $R_1$ and $R_2$ be given. For any set $R$ of rows use the classes $R \cap R_1$ and $R \cap R_2$. In each column the signed sum has at most one term $1$ and at most one term $-1$. So the coloring is good, and $A$ is totally unimodular by @thm:tuni-ghouila-houri.
:::

::: solution exr:tuni-mixed-intervals
The transpose is an interval matrix, so it is totally unimodular by @cor:tuni-interval, and then so is the matrix by @lem:tuni-operations. For the second part take the rows $(1, 1, 0)$ and $(0, 1, 1)$ as the upper matrix and the row $(1, 0, 1)$ as the lower one. A matrix with only one row has intervals in all columns. The determinant is $1 \cdot 1 - 1 \cdot (0 - 1) = 2$.
:::

::: solution exr:tuni-dilworth-matching
*Chains.* Let $M$ be a matching with $k$ edges. If $v'w'' \in M$, let $w$ be the successor of $v$. Each element has at most one successor and is the successor of at most one element. Since $v < w$, there is no cycle. So the elements are split into chains. Each edge of $M$ joins two parts, so there are $n - k$ chains.

*An antichain.* By @thm:konig there is a vertex cover with $k$ vertices. Let $Z$ be the set of the elements $v$ for which neither $v'$ nor $v''$ is in the cover. Each vertex of the cover excludes at most one element, so $\lvert Z \rvert \ge n - k$. If $v < w$ were in $Z$, the edge $v'w''$ would not be covered. So $Z$ is an antichain. An antichain has at most one element in each of the $n - k$ chains, so $\lvert Z \rvert = n - k$, and both numbers are the best.
:::

::: solution exr:tuni-clique-rounds
We show by induction on $t$: on $P^{(t)}$ the inequality $x(S) \le 1$ holds for each $S \subseteq Q$ with at most $2^t + 1$ elements. For $t = 0$ these are the edges and single vertices of $Q$. A vertex $u$ has $x_u \le x_u + x_v \le 1$ for another $v \in Q$.

Let it hold for $t$, and put $p = 2^t + 1$. Let $S$ have $s$ elements with $p < s \le 2p - 1 = 2^{t + 1} + 1$. Add the inequalities of all $\binom{s}{p}$ subsets with $p$ elements. Each vertex is in $\binom{s - 1}{p - 1}$ of them. Divide by this number:
$$ x(S) \le \binom{s}{p} \Big/ \binom{s - 1}{p - 1} = \frac{s}{p} < 2 . $$
The coefficients are integers, so one more round gives $x(S) \le 1$. Now take $S = Q$: it is enough that $q \le 2^t + 1$.
:::

::: solution exr:tuni-coloring-system
Let $x_{vi} = 1$ mean that the vertex $v$ has the color $i$, and $y_i = 1$ that the color $i$ is used. The program is
$$ \min \sum_{i=1}^k y_i, \qquad \sum_{i=1}^k x_{vi} = 1 \ (v \in V), \qquad x_{ui} + x_{vi} \le y_i \ (uv \in E), \qquad x_{vi} \le y_i , $$
with all unknowns 0 or 1. The last inequalities are needed for vertices without edges. A coloring with at most $k$ colors gives a solution, and a solution gives a coloring with the colors $i$ with $y_i = 1$.

In the relaxation put $x_{vi} = \frac1k$ and $y_i = \frac2k \le 1$. All conditions hold, and the value is 2. So the relaxation says almost nothing about graphs that need many colors.
:::

::: solution exr:tuni-two-parts
Let $Z = X \times Y$, and write the problem as $\max \{cx : x - y = 0, \ (x, y) \in Z\}$. The set $Z$ is finite, and its hull is $\operatorname{conv} X \times \operatorname{conv} Y$. For if $x = \sum_i \alpha_i x_i$ and $y = \sum_j \beta_j y_j$, then $(x, y) = \sum_{i, j} \alpha_i \beta_j (x_i, y_j)$. This hull is a rational polyhedron $Q$ with integer corners, so $Q_I = Q$. It can contain more integer points than $Z$, but they do not change the maximum $L(\lambda)$ of a linear function. So @thm:tuni-geoffrion for equations gives
$$ \min_\lambda L(\lambda) = \max \{cx : x = y, \ x \in \operatorname{conv} X, \ y \in \operatorname{conv} Y\} , $$
and this is the claim. Here $L(\lambda) = \max_{x \in X} (c - \lambda)x + \max_{y \in Y} \lambda y$: two easy problems.
:::

::: solution exr:tuni-ratio
Let $n \ge 2r$ and $n \ge 2$, and take $\max x_1 + \dots + x_n$ with $x_i + x_j \le 1$ for all $i < j$. A whole solution has at most one 1, so $\operatorname{opt} = 1$. The point with all entries $\frac12$ gives $\operatorname{lp} \ge \frac n2 \ge r$. With a totally unimodular matrix and integer right sides this cannot happen: then $\operatorname{lp} = \operatorname{opt}$ by @cor:tuni-both-integer.
:::

::: solution exr:tuni-inverse
Let $A$ have $n$ rows. Then $\det A = \pm 1$, and $(A, I)$ is totally unimodular. We have $A^{-1}(A, I) = (I, A^{-1})$. Let $S$ be the submatrix of $A^{-1}$ with the rows $I_0$ and the columns $J_0$, where $\lvert I_0 \rvert = \lvert J_0 \rvert = k$. In $(I, A^{-1})$ choose the $n - k$ unit columns $e_i$ with $i \notin I_0$ and the columns $J_0$ of $A^{-1}$. They form a square matrix $C$. Expand its determinant along the unit columns. What remains is $\det C = \pm \det S$. Let $B$ be the matrix with the same columns of $(A, I)$. Then $C = A^{-1}B$, so $\det S = \pm \det B / \det A$. Since $\det B \in \{0, 1, -1\}$ and $\det A = \pm 1$, we are done.
:::

::: solution exr:tuni-odd-cycles
Let $C$ be a cycle with $2k + 1$ vertices. Each vertex is in two edges of $C$, so its length is $(2k + 1) - 2x(V(C))$. This is below 1 exactly if $x(V(C)) > k$. The lengths are not negative because of the edge inequalities.

Take two vertices $v^+$ and $v^-$ for each vertex $v$, and for each edge $uv$ the edges $u^+v^-$ and $u^-v^+$ with the length of $uv$. A path from $v^+$ to $v^-$ is a closed walk with an odd number of edges through $v$. Such a walk contains an odd cycle: if a vertex comes twice, we split the walk into two closed walks, and one of them is odd. The other parts have length at least 0, so the odd cycle is not longer than the walk. Conversely an odd cycle through $v$ gives a path from $v^+$ to $v^-$ of the same length. So compute for each $v$ a shortest path from $v^+$ to $v^-$ with Dijkstra's algorithm. If the smallest length is below 1, its walk contains a violated cycle. Otherwise all odd cycle inequalities hold.
:::

::: solution exr:tuni-long-triangle
For $0 < x \le k$ the points $(x, y)$ of $P_k$ have $\frac{x}{2k} \le y \le 1 - \frac{x}{2k}$, so $0 < y < 1$. So $(0, 0)$ and $(0, 1)$ are the only integer points, and the hull is the segment between them.

Each cut comes from an inequality $\alpha x + \beta y \le \delta$ that holds on $P_k$ and has integers $\alpha$ and $\beta$. We must show $(k - 1)\alpha + \frac{\beta}{2} \le \lfloor \delta \rfloor$. From the corners we know $\delta \ge 0$, $\delta \ge \beta$ and $\delta \ge k\alpha + \frac{\beta}{2}$. If $\alpha \ge 1$, the left side is at most $\delta - \alpha \le \delta - 1 < \lfloor \delta \rfloor$. If $\alpha \le 0$, it is at most $\frac{\beta}{2} \le \max(0, \beta)$, and this is an integer that is at most $\delta$.

The corners $(0, 0)$ and $(0, 1)$ stay in all closures. So $P_k'$ contains $P_{k-1}$. If $P \subseteq Q$, then $P' \subseteq Q'$. So $P_k^{(i)}$ contains $P_{k - i}$ for $i < k$, and $P_k^{(k - 1)}$ contains $(1, \frac12)$, which is not in the hull. So at least $k$ rounds are needed.
:::

::: solution exr:tuni-cube-rounds
*Part 1.* A cut of $P$ holds on $F$ as a cut of $F$, so $F' \subseteq P' \cap F$. Let $ux \le \gamma$ hold on $F$ with an integer row $u$. By duality there is a $\lambda$ as in the hint; since $wx \le \delta$ on $P$, each larger $\lambda$ is good too, so we can choose an integer. If $F$ is empty, choose $\lambda$ so large that the inequality holds for any $\gamma$. After rounding, $(u + \lambda w)x \le \lfloor \gamma \rfloor + \lambda \delta$ holds on $P'$. On $P' \cap F$ this says $ux \le \lfloor \gamma \rfloor$.

*Part 2.* For $n = 1$ we have $\varepsilon \le x_1 \le 1 - \varepsilon$ on $P$ for some $\varepsilon > 0$, or $P$ is empty. One round gives $x_1 \ge 1$ and $x_1 \le 0$. For $n \ge 2$ the part $F$ of $P$ with $x_n = 0$ lies in a cube of the dimension $n - 1$ and has no integer point. So $F^{(n-1)} = \emptyset$, and by part 1, used $n - 1$ times, $P^{(n-1)}$ has no point with $x_n = 0$. The same holds for $x_n = 1$. So $\varepsilon \le x_n \le 1 - \varepsilon$ on $P^{(n - 1)}$, and one more round makes it empty.

*Part 3.* Let $F$ be the part of $P^{(s)}$ with $ux = \delta$. It has no integer point, since $\delta > \gamma$. By part 2 its closure after $n$ rounds is empty, so by part 1 there is no point with $ux = \delta$ in $P^{(s + n)}$. So the maximum of $ux$ on this polytope is below $\delta$, and one more round gives $ux \le \delta - 1$.

*Part 4.* If $P_I = \emptyset$, then $t = n$ is enough. Otherwise $P_I$ has finitely many inequalities $ux \le \gamma$ with integer data. On the cube $ux$ is at most the sum $u^+$ of the positive entries of $u$. So $(n + 1)(u^+ - \gamma)$ rounds are enough for this inequality, and $t$ is the largest of these numbers.
:::

::: solution exr:tuni-random-tests
The functions `ByDeterminants` and `ByColors` of the package `examples/C7/integer` do the two tests. In our run 117 of the 1000 matrices were totally unimodular, and the tests agreed on all of them, as @thm:tuni-ghouila-houri says. Your number will be near this one. In a larger matrix there are more square submatrices, and each of them can fail. So the part of the totally unimodular matrices becomes smaller.
:::

::: solution exr:tuni-lean-incidence
The proof is an induction on the size of the submatrix. If some column has at most one entry that is not 0, expand along it. Otherwise each column has a $1$ and a $-1$, so the sum of the rows is 0, and the determinant is 0.

```lean
import Mathlib

open Matrix in
/-- The incidence matrix of a directed graph, with -1 at the tail and 1 at the head. -/
theorem incidence_isTotallyUnimodular {V E : Type*} [DecidableEq V] (tail head : E → V) :
    (Matrix.of fun (v : V) (e : E) =>
      (if head e = v then (1 : ℤ) else 0) - (if tail e = v then 1 else 0)).IsTotallyUnimodular := by
  set A : Matrix V E ℤ := Matrix.of fun v e =>
    (if head e = v then (1 : ℤ) else 0) - (if tail e = v then 1 else 0) with hA
  intro k
  induction k with
  | zero => intro f g _ _; exact ⟨1, by simp⟩
  | succ k ih =>
    intro f g hf hg
    by_cases h : ∃ j, ∃ i₀, ∀ i, i ≠ i₀ → A (f i) (g j) = 0
    · -- a column with at most one entry that is not 0
      obtain ⟨j, i₀, h0⟩ := h
      rw [det_succ_column _ j, Finset.sum_eq_single i₀
        (fun i _ hi => by simp [h0 i hi]) (by simp)]
      obtain ⟨s, hs⟩ := ih (f ∘ i₀.succAbove) (g ∘ j.succAbove)
        (hf.comp Fin.succAbove_right_injective) (hg.comp Fin.succAbove_right_injective)
      have hm : ((A.submatrix f g).submatrix i₀.succAbove j.succAbove).det = s := by
        rw [submatrix_submatrix]; exact hs.symm
      rw [hm, submatrix_apply]
      have ha : A (f i₀) (g j) = 0 ∨ A (f i₀) (g j) = 1 ∨ A (f i₀) (g j) = -1 := by
        simp only [hA, of_apply]; split_ifs <;> simp
      rcases neg_one_pow_eq_or ℤ (i₀ + j : ℕ) with hp | hp <;> rw [hp] <;>
        rcases ha with ha | ha | ha <;> rw [ha]
      · exact ⟨0, by simp⟩
      · exact ⟨s, by simp⟩
      · exact ⟨-s, by simp⟩
      · exact ⟨0, by simp⟩
      · exact ⟨-s, by simp⟩
      · exact ⟨s, by simp⟩
    · -- each column has a 1 and a -1, and the sum of the rows is 0
      push Not at h
      have hd : (A.submatrix f g).det = 0 := by
        rw [← exists_vecMul_eq_zero_iff]
        refine ⟨fun _ => 1, fun h1 => by simpa using congrFun h1 0, ?_⟩
        funext j
        obtain ⟨i₁, -, h₁⟩ := h j 0
        obtain ⟨i₂, h₂₁, h₂⟩ := h j i₁
        have hne : f i₂ ≠ f i₁ := fun e => h₂₁ (hf e)
        have key : (∃ i, head (g j) = f i) ∧ ∃ i, tail (g j) = f i := by
          simp only [hA, of_apply] at h₁ h₂
          split_ifs at h₁ h₂ <;> simp_all
        obtain ⟨⟨a, ha⟩, ⟨b, hb⟩⟩ := key
        simp [vecMul, dotProduct, hA, ha, hb, hf.eq_iff, Finset.sum_sub_distrib]
      exact ⟨0, by simp [hd]⟩
```

The definition in Mathlib asks only for submatrices with different rows and columns, and here this matters: `hf` says that the rows are different.
:::
