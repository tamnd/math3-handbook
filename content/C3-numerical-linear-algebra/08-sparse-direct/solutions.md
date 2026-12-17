---
title: Solutions
---

## Check yourself

::: answer chk:spm-opening
1. $n = 10^{6}$ and $\operatorname{nnz}(A) = k^{2} + 4k(k - 1) = 10^{6} + 3{,}996{,}000 = 4{,}996{,}000$.
2. $8 \cdot (2 \cdot 4{,}996{,}000 + 10^{6} + 1) = 87{,}936{,}008$ bytes, against $8 \cdot 10^{12}$ bytes dense.
3. The nonzeros off the diagonal come in pairs $(i, j)$, $(j, i)$, and the diagonal is nonzero. So the lower triangle has $(\operatorname{nnz}(A) + n)/2$ nonzeros.
:::

::: answer chk:spm-storage
1. `Val` $= (1, 2, 3)$, `Col` $= (0, 1, 2)$, `RowPtr` $= (0, 1, 2, 3)$.
2. $8 \cdot (2 \cdot 7 \cdot 10^{6} + 10^{6} + 1) = 120{,}000{,}008$ bytes.
3. CSC gives column 5 directly. The triplet form takes a new entry at the end of its arrays.
:::

::: answer chk:spm-graph
1. The graph is the path $1, \dots, 5$. A path between $i < j$ with $j - i \ge 2$ passes through $i + 1 > i$. So the only fill paths are the edges, and there is no fill.
2. The path $8, 1, 2, 3$ has the inner vertices 1 and 2, both below 3.
3. No. The neighbours 5 and 7 of 6 are larger than 4, so $l_{64} = 0$.
:::

::: answer chk:spm-etree
1. $L$ is diagonal, so the tree is a forest of $n$ roots with no edges.
2. Row 8 of $A$ has nonzeros in the columns 3, 6 and 7 left of the diagonal. The paths $3, 7, 8$ and $6, 7, 8$ give row 8 of $L$ the columns 3, 6, 7 and 8.
3. At least 12, since the columns on a path from a leaf to the root must be done one after another.
:::

::: answer chk:spm-rcm
1. $f_i = i - 1$ for $i \ge 2$, and the envelope is the subdiagonal, with $n - 1$ entries.
2. First: $f_i = 1$, and the envelope has $n(n - 1)/2$ entries. Last: the envelope is the $n - 1$ entries of the last row.
3. It maps $i$ and $j$ to $n + 1 - i$ and $n + 1 - j$, with the same difference.
:::

::: answer chk:spm-min-degree
1. The corner 1, of degree 2, with the fill edge $\{2, 4\}$.
2. The step changes only the entries $(s, t)$ with $a_{sj} \ne 0$, $a_{it} \ne 0$, $s \ne i$ and $t \ne j$. There are at most $c_j - 1$ such rows and $r_i - 1$ such columns.
3. The three fill edges $\{2, 5\}$, $\{2, 8\}$ and $\{5, 8\}$ of @fig:spm-elimination.
:::

::: answer chk:spm-nested-dissection
1. The block $(1, 1)$ of $LL^{\mathsf T}$ gives $A_{11} = L_{11} L_{11}^{\mathsf T}$, and the Cholesky factor is unique. The same holds for $A_{22}$, since $L_{21} = 0$.
2. First the middle column, the points 2, 5 and 8. Then the two side columns are cut by their middle points 4 and 6.
3. $20 \cdot 21/2 + 20 \cdot 30 = 810$ numbers and one list of 50 row indices.
:::

## Exercises

::: solution exr:spm-csr-4x4
1. `Val` $= (5, 1, 2, 3, 4, 7, 6, 8)$, `Col` $= (0, 2, 1, 0, 2, 3, 1, 3)$, `RowPtr` $= (0, 2, 3, 6, 8)$.
2. $y = (6, 2, 14, 14)$, the row sums of $A$.
:::

::: solution exr:spm-five-point-count
1. The $(k - 2)^{2}$ inner points have 4 neighbours, the $4(k - 2)$ other side points 3, and the corners 2. The sum is $4k(k - 1)$, and the diagonal adds $k^{2}$.
2. By @chk:spm-opening the lower triangle has $(2k^{2} + 4k(k - 1))/2 = 3k^{2} - 2k$ nonzeros.
3. The fraction $(5k^{2} - 4k)/k^{4}$ decreases with $k$. It is about $1.09\%$ for $k = 21$ and $0.995\%$ for $k = 22$, so $k \ge 22$.
:::

::: solution exr:spm-arrow-orders
1. In the given order the first step joins 2, 3 and 4 in pairs: $L$ is full, with 10 nonzeros and 3 fill entries. In the order $2, 3, 4, 1$ there is no fill, and $L$ has 7 nonzeros.
2. $l_{11} = l_{22} = l_{33} = 2$, $l_{41} = l_{42} = l_{43} = 1/2$, and $l_{44} = \sqrt{4 - 3/4} = \sqrt{13}/2$.
:::

::: solution exr:spm-etree-tridiagonal
1. The graph is a path, with no fill by @chk:spm-graph. So $\operatorname{parent}(j) = j + 1$.
2. Eliminating the odd points joins their even neighbours, which gives the fill $\{2, 4\}$ and $\{4, 6\}$ in the old names. So $L$ has $7 + 6 + 2 = 15$ nonzeros. The parents are 2 for 1 and 3, 4 for 5 and 2, and 6 for 7 and 4. The tree has 4 levels.
3. The odd columns are independent, so 4 parallel steps suffice instead of 7. Repeated on the even points, this is cyclic reduction: for $n = 2^{p} - 1$ the tree has $p$ levels.
:::

::: solution exr:spm-etree-arrow-star
1. Each $j < n$ has the one neighbour $n$, so there is no fill and $\operatorname{parent}(j) = n$.
2. The first step makes $L$ full, so $\operatorname{parent}(j) = j + 1$.
3. Last: the edges $j, n$ cover row $n$. First: the path from 1 up to $n$ covers it.
:::

::: solution exr:spm-half-bandwidth
1. The neighbours of the point numbered $v$ have the numbers $v \pm 1$ and $v \pm k$, and $v + k$ occurs.
2. A path of at most $2k - 2$ edges joins the points numbered 1 and $k^{2}$. Each edge changes the number by at most $\beta$. So $k^{2} - 1 \le (2k - 2)\beta$, and $\beta \ge (k + 1)/2$.
3. A neighbour of a point on the diagonal $s$ is on the diagonal $s \pm 1$. The largest difference of numbers is $\min(s, 2k + 1 - s) \le k$, so $\beta = k$. For $k = 10$ this order gives 805 nonzeros, against 1,009.
:::

::: solution exr:spm-rcm-hand
1. The search starts at 2. The levels are $\{2\}$, $\{3, 1\}$, $\{4, 8, 5\}$ and $\{7, 6\}$, and the order is $2, 3, 1, 4, 8, 5, 7, 6$.
2. The reverse $6, 7, 5, 8, 4, 1, 3, 2$ has the half-bandwidth 3, the envelope 14, and $\operatorname{nnz}(L) = 22$.
3. The natural order has the half-bandwidth 7, the envelope 16 and 24 nonzeros. In both orders $\operatorname{nnz}(L) = \lvert \operatorname{Env}(A) \rvert + 8$: $L$ fills its envelope.
:::

::: solution exr:spm-min-degree-grid
1. The corners 1, 3, 7, 9 come first, with the fill $\{2, 4\}$, $\{2, 6\}$, $\{4, 8\}$, $\{6, 8\}$. Then 2 adds $\{4, 6\}$, and the rest adds none. The order is $1, 3, 7, 9, 2, 4, 5, 6, 8$.
2. $21 + 5 = 26$ nonzeros, against 29 for the natural order and 26 for nested dissection.
:::

::: solution exr:spm-transpose
1. Count the entries of each column, and set `ColPtr` to the running sums. Then visit the rows in increasing order and put each entry at the next free place of its column. The passes cost $O(n + \operatorname{nnz}(A))$, and the rows come out in increasing order.
2. `ColPtr` $= (0, 2, 4, 6, 8)$, `Row` $= (0, 2, 1, 3, 0, 2, 2, 3)$, `Val` $= (5, 3, 2, 6, 1, 4, 7, 8)$.
:::

::: solution exr:spm-tree-order
1. When $v$ is eliminated its children are gone, so $v$ has at most one neighbour left, its parent. So there is no fill, and $\operatorname{parent}(v)$ is the parent in $T$.
2. Only if the cycle is a triangle. Eliminate the tree parts first. If the cycle is longer, its first eliminated vertex $v$ has two cycle neighbours that come later and are not joined. The path through $v$ is a fill path.
:::

::: solution exr:spm-prove-fill-path
Induction on $j$. Let $l_{ij} \ne 0$. Then $a_{ij} \ne 0$, or $l_{it} l_{jt} \ne 0$ for some $t < j$. In the second case the hypothesis gives fill paths from $i$ and $j$ to $t$, with inner vertices below $t$. They contain a path from $i$ to $j$ with inner vertices below $j$.

Conversely, let $i, v_1, \dots, v_r, j$ have all $v_s < j$, with $r \ge 1$. Let $t$ be the largest $v_s$. The two parts of the path at $t$ give $l_{it} \ne 0$ and $l_{jt} \ne 0$ by the hypothesis. Without cancellation, $l_{ij} \ne 0$.
:::

::: solution exr:spm-prove-etree-rows
1. This is @thm:spm-etree-rows.
2. The path from $j$ up to $k$ lies in $S \cup \{k\}$. By @cor:spm-etree-ancestor, $i$ is an ancestor of $j$, and $i < k$. The ancestors of $j$ form one chain, so $i$ is on this path.
3. A climb stops at a marked vertex, so each vertex of $S$ is marked once. Each nonzero of row $k$ of $A$ adds one more test, and there are at most $\lvert S \rvert$ of them.
:::

::: solution exr:spm-prove-envelope
Forward substitution gives $x_r = (a_r - \sum_{s < r} l_{rs} x_s)/l_{rr}$. For $r < f_i$, $a_r = 0$, and by induction $x_r = 0$. For $r = f_i$ the sum vanishes, and $x_{f_i} = a_{i f_i}/l_{f_i f_i} \ne 0$.
:::

::: solution exr:spm-prove-nd-grid
1. A box of sides $a \le b \le c$ is cut by a plane of $ab \le m^{2}$ points. Its border is at most its surface, $2(ab + bc + ca) \le 6m^{2}$.
2. A cube of side $m$ is cut three times before its 8 smaller cubes appear. A separator of $s$ points with the border $b$ gives at most $s(s + b)$ nonzeros and $s(s + b)^{2}$ flops. So a cube gives at most $21m^{4}$ nonzeros and $147m^{6}$ flops. Summed over the levels,
$$\operatorname{nnz}(L) < 42 (k + 1)^{4}, \qquad W < 168 (k + 1)^{6},$$
which are $O(n^{4/3})$ and $O(n^{2})$.
3. Two points of the first separator are joined through one half of the cube, whose points come earlier. So the last block of $L$ is full, of order $k^{2}$, and costs about $k^{6}/3 = n^{2}/3$ flops.
:::

::: solution exr:spm-compute-orders
1. The package gives these counts.

| $k$ | natural | reverse Cuthill-McKee | minimum degree | nested dissection |
| --- | --- | --- | --- | --- |
| 10, nnz | 1,009 | 805 | 656 | 778 |
| 10, work | 10,687 | 7,075 | 5,152 | 7,146 |
| 30, nnz | 27,029 | 19,315 | 10,351 | 13,699 |
| 30, work | 828,067 | 459,825 | 198,771 | 316,301 |
| 50, nnz | 125,049 | 87,025 | 38,269 | 48,619 |
| 50, work | 6,333,447 | 3,377,375 | 1,272,379 | 1,688,887 |
| 100, nnz | 1,000,099 | 681,550 | 221,032 | 258,661 |
| 100, work | 100,666,897 | 52,009,750 | 15,328,720 | 15,561,079 |

2. From $k = 50$ to $100$ the exponents are $\alpha = 3.00$, $2.97$, $2.53$ and $2.41$. The band orders follow $k^{3}$. For $k^{2} \log k$ the exponent between 50 and 100 is about 2.24, so nested dissection is still above its limit.
3. Minimum degree is best for all four $k$. But the exponents of the work are $3.99$, $3.94$, $3.59$ and $3.20$, so nested dissection gets ahead for larger grids.
:::

::: solution exr:spm-lean-count
Both statements are about finitely many entries, so `decide` checks them:

```lean
/-- The 5-point matrix of the 3 by 3 grid, points numbered row by row from 0. -/
def gridA : Matrix (Fin 9) (Fin 9) ℤ := fun i j =>
  if i = j then 4
  else if (i.val / 3 = j.val / 3 ∧ (i.val + 1 = j.val ∨ j.val + 1 = i.val))
      ∨ i.val + 3 = j.val ∨ j.val + 3 = i.val then -1
  else 0

example : (Finset.univ.filter (fun p : Fin 9 × Fin 9 => gridA p.1 p.2 ≠ 0)).card = 33 := by
  decide

example : gridA.IsSymm := by
  have h : ∀ p ∈ (Finset.univ : Finset (Fin 9 × Fin 9)), gridA p.2 p.1 = gridA p.1 p.2 := by
    decide
  exact Matrix.IsSymm.ext fun i j => h (i, j) (Finset.mem_univ _)
```

For the symmetry, `decide` checks the 81 equations $a_{ji} = a_{ij}$ as a statement over a finite set, and `Matrix.IsSymm.ext` turns them into `gridA.IsSymm`.
:::

::: hint exr:spm-half-bandwidth
For part 2, compare the numbers 1 and $n$ along a shortest path.
:::

::: hint exr:spm-prove-fill-path
Take the largest inner vertex of the path.
:::

::: hint exr:spm-hmr
The remaining points next to the eliminated set are joined in pairs by fill paths.
:::

::: hint exr:spm-planar
Contract the levels inside the middle part to one vertex, triangulate, and use a cycle formed by a non-tree edge and two tree paths.
:::
