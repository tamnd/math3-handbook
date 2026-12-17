---
title: Solutions
---

## Check yourself

::: answer chk:spm-opening
1. $n = 10^{6}$ and $\operatorname{nnz}(A) = k^{2} + 4k(k - 1) = 10^{6} + 3{,}996{,}000 = 4{,}996{,}000$.
2. $8 \cdot (4{,}996{,}000 + 4{,}996{,}000 + 10^{6} + 1) = 87{,}936{,}008$ bytes, about 88 MB. The dense array would take $8 \cdot 10^{12}$ bytes.
3. The nonzeros off the diagonal come in pairs $(i, j)$ and $(j, i)$, one of each pair in the lower triangle, and all $n$ diagonal entries are nonzero. So the lower triangle has $n + (\operatorname{nnz}(A) - n)/2 = (\operatorname{nnz}(A) + n)/2$ nonzeros.
:::

::: answer chk:spm-storage
1. `Val` $= (1, 2, 3)$, `Col` $= (0, 1, 2)$, `RowPtr` $= (0, 1, 2, 3)$.
2. $7 \cdot 10^{6}$ values and $7 \cdot 10^{6}$ column indices take $112{,}000{,}000$ bytes, and the $10^{6} + 1$ pointers take $8{,}000{,}008$ bytes: $120{,}000{,}008$ bytes in all.
3. The CSC form gives column 5 directly. The triplet form takes a new entry at the end of its arrays; CSR and CSC must move all the entries after it.
:::

::: answer chk:spm-graph
1. The graph is the path $1, 2, 3, 4, 5$. A path between $i$ and $j$ with $\lvert i - j \rvert \ge 2$ passes through the vertices between them, which are larger than $\min(i, j)$. So the only fill paths are the edges, and there is no fill.
2. The path $8, 1, 2, 3$ has the inner vertices 1 and 2, both below 3.
3. No. The neighbours of 6 are 5 and 7, both larger than 4, so every path from 6 to 4 has an inner vertex above 4. So $l_{64} = 0$, as @fig:spm-fill-path shows.
:::

::: answer chk:spm-etree
1. A diagonal matrix has $L$ diagonal, so no column has a parent. The tree is a forest of $n$ roots with no edges.
2. Row 8 of $A$ has nonzeros left of the diagonal in the columns 3, 6 and 7. The paths $3, 7, 8$ and $6, 7, 8$ give the columns 3, 6, 7 and 8. So row 8 of $L$ has the entries $l_{83}$, $l_{86}$, $l_{87}$ and $l_{88}$.
3. At least 12. A column can be computed only after all its descendants, and a path of 12 vertices from a leaf up to the root must be done one column after another.
:::

::: answer chk:spm-rcm
1. $f_1 = 1$ and $f_i = i - 1$ for $i \ge 2$. The envelope is $\{(i, i - 1) : 2 \le i \le n\}$, with $n - 1$ entries.
2. With the dense row first, $f_i = 1$ for all $i$, and the envelope has $\sum_i (i - 1) = n(n - 1)/2$ entries. With the dense row last, $f_i = i$ for $i < n$ and $f_n = 1$, and the envelope has the $n - 1$ entries of the last row.
3. The reverse order maps the numbers $i$ and $j$ to $n + 1 - i$ and $n + 1 - j$, with the same difference $\lvert i - j \rvert$.
:::

::: answer chk:spm-min-degree
1. The four corners have 2 neighbours, the fewest. With ties broken by the lowest number it takes the corner 1, whose neighbours 2 and 4 are not joined, so the fill edge is $\{2, 4\}$.
2. At a step with the pivot $a_{ij}$, the update changes only the entries $(s, t)$ with $a_{sj} \ne 0$ and $a_{it} \ne 0$, $s \ne i$, $t \ne j$. There are at most $r_i - 1$ such columns $t$ and $c_j - 1$ such rows $s$, so at most $(r_i - 1)(c_j - 1)$ entries can fill.
3. Vertex 1 has the neighbours 2, 5 and 8, and none of them are joined. So it would make the three fill edges $\{2, 5\}$, $\{2, 8\}$ and $\{5, 8\}$, the first step of @fig:spm-elimination.
:::

::: answer chk:spm-nested-dissection
1. The block $(1, 1)$ of $LL^{\mathsf T}$ is $L_{11} L_{11}^{\mathsf T}$, so $A_{11} = L_{11} L_{11}^{\mathsf T}$, and $L_{11}$ is lower triangular with a positive diagonal. The Cholesky factor is unique, so $L_{11}$ is the factor of $A_{11}$. The same holds for $A_{22}$, since $L_{21} = 0$.
2. The grid is as wide as it is high, so the first separator is the middle column, the points 2, 5 and 8. The two parts are single columns, three high, and each is cut by its middle point, 4 and 6.
3. The full triangle has $20 \cdot 21/2 = 210$ entries and the rectangle below it $20 \cdot 30 = 600$, so it stores 810 numbers and one list of $20 + 30 = 50$ row indices.
:::

## Exercises

::: solution exr:spm-csr-4x4
1. `Val` $= (5, 1, 2, 3, 4, 7, 6, 8)$, `Col` $= (0, 2, 1, 0, 2, 3, 1, 3)$, `RowPtr` $= (0, 2, 3, 6, 8)$.
2. Row 0 adds `Val[0]` and `Val[1]`, which gives $y_0 = 6$. Then $y_1 = 2$, $y_2 = 3 + 4 + 7 = 14$ and $y_3 = 6 + 8 = 14$. These are the row sums of $A$.
:::

::: solution exr:spm-five-point-count
1. The $(k - 2)^{2}$ inner points have 4 neighbours, the $4(k - 2)$ points on the sides without the corners have 3, and the 4 corners have 2. The sum is $4(k - 2)^{2} + 12(k - 2) + 8 = 4k^{2} - 4k = 4k(k - 1)$. Each neighbour gives one entry off the diagonal, and the diagonal adds $k^{2}$.
2. By @chk:spm-opening the lower triangle has $(k^{2} + 4k(k - 1) + k^{2})/2 = 3k^{2} - 2k$ nonzeros. For $k = 3$ this is $27 - 6 = 21$, and for $k = 30$ it is $2{,}700 - 60 = 2{,}640$.
3. The fraction is $(5k^{2} - 4k)/k^{4}$. For $k = 21$ it is $2{,}121/194{,}481 \approx 1.09\%$, and for $k = 22$ it is $2{,}332/234{,}256 \approx 0.995\%$. The fraction decreases with $k$, so the answer is $k \ge 22$.
:::

::: solution exr:spm-arrow-orders
1. In the given order the first step joins the vertices 2, 3 and 4 in pairs. So $L$ is full, with 10 nonzeros, and the 3 entries $l_{32}$, $l_{42}$ and $l_{43}$ are fill. In the order $2, 3, 4, 1$ each of the first three vertices has the one neighbour 1, and there is no fill: $L$ has the 7 nonzeros of the lower triangle of $A$.
2. In the new order the matrix has 4 on the diagonal and 1 in the last row and column. So $l_{11} = l_{22} = l_{33} = 2$ and $l_{41} = l_{42} = l_{43} = 1/2$. Then $l_{44} = \sqrt{4 - 3/4} = \sqrt{13}/2$.
:::

::: solution exr:spm-etree-tridiagonal
1. The graph is a path. By the answer of @chk:spm-graph there is no fill, so column $j < n$ has the one nonzero $l_{j+1, j}$ below the diagonal, and $\operatorname{parent}(j) = j + 1$.
2. In the new numbering the old points $1, 3, 5, 7, 2, 4, 6$ are $1, \dots, 7$. Eliminating an odd point joins its two even neighbours: the old point 3 joins 2 and 4, and 5 joins 4 and 6. So the fill is the edges $\{2, 4\}$ and $\{4, 6\}$ of the old points, and $L$ has $7 + 6 + 2 = 15$ nonzeros. In the old names the tree has the parents $\operatorname{parent}(1) = \operatorname{parent}(3) = 2$, $\operatorname{parent}(5) = \operatorname{parent}(2) = 4$, and $\operatorname{parent}(7) = \operatorname{parent}(4) = 6$, with the root 6. It has 4 levels, against 7 for the path.
3. The four odd columns do not depend on each other and can be computed at the same time, and so on up the tree. With enough processors the factorization takes 4 steps instead of 7. If the even points are ordered in the same way again, and so on, the result is cyclic reduction: for $n = 2^{p} - 1$ the tree has $p$ levels instead of $n$.
:::

::: solution exr:spm-etree-arrow-star
1. Each vertex $j < n$ has the one neighbour $n$, which comes after it. Eliminating $j$ joins no pair, so there is no fill, and $\operatorname{parent}(j) = n$ for all $j < n$: a star.
2. The first step joins all of $2, \dots, n$ in pairs, so $L$ is full. Column $j$ has the nonzero $l_{j+1, j}$, so $\operatorname{parent}(j) = j + 1$, and the tree is a path.
3. In the first order row $n$ of $A$ has the nonzeros $1, \dots, n - 1$, and each path from $j$ up to $n$ is the edge $j, n$. Their union is all of $1, \dots, n$, as row $n$ of $L$ has. In the second order row $n$ of $A$ has the nonzero 1, and the path from 1 up to $n$ is $1, 2, \dots, n$, again the full row.
:::

::: solution exr:spm-half-bandwidth
1. The point $(i, j)$ has the number $v = (i - 1)k + j$. Its neighbours have the numbers $v \pm 1$ and $v \pm k$, so $\beta \le k$. The point $(1, 1)$ has the neighbour $(2, 1)$ with the number $k + 1$, so $\beta = k$.
2. Let $u$ and $w$ have the numbers 1 and $n = k^{2}$. A path from $u$ to $w$ with at most $2k - 2$ edges exists, since every two points are at most this far apart. Along each edge the number changes by at most $\beta$, so $k^{2} - 1 \le (2k - 2)\beta$, which gives $\beta \ge (k + 1)/2$.
3. Within each diagonal, take the points in the order of increasing $i$. The diagonal $i + j = s$ has $s - 1$ points for $s \le k + 1$ and $2k + 1 - s$ points after. A neighbour of a point on the diagonal $s$ lies on the diagonal $s + 1$. The difference of the numbers of $(i, j)$ and $(i + 1, j)$ is the number of points on the diagonal $s$ after $(i, j)$, plus the number on the diagonal $s + 1$ before $(i + 1, j)$, plus 1. This is $\min(s, 2k + 1 - s)$, and its largest value is $k$. So $\beta = k$ again. But the envelope is smaller: for $k = 10$, $L$ has 805 nonzeros in this order and 1,009 in the natural order.
:::

::: solution exr:spm-rcm-hand
1. The vertices 1 and 5 have degree 3, the others degree 2, so the search starts at 2. Its new neighbours are 3 (degree 2) and 1 (degree 3), in this order. The neighbour of 3 is 4, and the new neighbours of 1 are 8 and 5, in this order. Then 8 gives 7, and 5 gives 6. The levels are $\{2\}$, $\{3, 1\}$, $\{4, 8, 5\}$ and $\{7, 6\}$, and the Cuthill-McKee order is $2, 3, 1, 4, 8, 5, 7, 6$.
2. The reverse order is $6, 7, 5, 8, 4, 1, 3, 2$. In it the half-bandwidth is 3, the envelope has 14 entries, and $L$ has 22 nonzeros, with 5 fill entries.
3. In the natural order the half-bandwidth is 7, from the entry $(8, 1)$, the envelope has 16 entries, and $L$ has 24 nonzeros. In both orders $\operatorname{nnz}(L) = \lvert \operatorname{Env}(A) \rvert + 8$, so here $L$ fills its whole envelope, as @thm:spm-envelope-fill allows.
:::

::: solution exr:spm-min-degree-grid
1. The corners 1, 3, 7 and 9 come first, with the fill edges $\{2, 4\}$, $\{2, 6\}$, $\{4, 8\}$ and $\{6, 8\}$. Now 2, 4, 6 and 8 have 3 neighbours and 5 has 4. The program takes 2, whose neighbours 4, 5 and 6 get the fill edge $\{4, 6\}$. After that no step makes fill. The order is $1, 3, 7, 9, 2, 4, 5, 6, 8$, with 5 fill entries.
2. $L$ has the $21$ entries of the lower triangle of $A$ and 5 fill entries, 26 in all. The natural order gives 29, and the nested dissection order of @fig:spm-etree (b) also gives 26.
:::

::: solution exr:spm-transpose
1. Count the entries of each column in an array `cnt` of length $n$. Set `ColPtr[0]` $= 0$ and `ColPtr[j + 1]` $=$ `ColPtr[j]` $+$ `cnt[j]`. Copy `ColPtr` into `next`. Then visit the rows $i = 0, \dots, n - 1$ in order, and put each entry $(i, j, v)$ at the place `next[j]`, which then increases by 1. The three passes cost $O(n + \operatorname{nnz}(A))$. The rows are visited in increasing order, so the row indices in each column come out in increasing order.
2. `ColPtr` $= (0, 2, 4, 6, 8)$, `Row` $= (0, 2, 1, 3, 0, 2, 2, 3)$, `Val` $= (5, 3, 2, 6, 1, 4, 7, 8)$.
3. Both list the entries $a_{ij}$ grouped by $j$, with the index $i$ stored. In $A^{\mathsf T}$ the entry $a_{ij}$ is in row $j$ and column $i$, so this is the CSR form of $A^{\mathsf T}$.
:::

::: solution exr:spm-tree-order
1. We show by induction that each elimination graph is $T$ with the eliminated vertices removed. When the vertex $v$ is eliminated, its children in $T$ come before it and are gone. So $v$ has at most one neighbour left, its parent, and its elimination joins no pair. So there is no fill, the one nonzero below the diagonal of column $v$ is at its parent, and the elimination tree is $T$.
2. The root is joined to all other vertices. Eliminating it first joins all of them in pairs, so the rest of $L$ is full.
3. Every tree has a postorder, so it has an order without fill. A graph with one cycle has such an order if and only if the cycle is a triangle. Eliminate the tree parts first. If the cycle has at least 4 vertices, the first cycle vertex to be eliminated has two neighbours on the cycle that are not joined, and they fill.
:::

::: solution exr:spm-prove-fill-path
We prove both directions by induction on $j$; for $j = 1$ the sum is empty. Assume the theorem for all columns $t < j$.

Let $l_{ij} \ne 0$. Then $a_{ij} \ne 0$, and the edge $\{i, j\}$ is a fill path, or $l_{it} l_{jt} \ne 0$ for some $t < j$. By the hypothesis, there are fill paths from $i$ to $t$ and from $j$ to $t$, with inner vertices below $t$. Together they form a walk from $i$ to $j$ whose inner vertices are below $j$, and it contains a path with this property.

Let a path $i, v_1, \dots, v_r, j$ have all $v_s < j$. If $r = 0$, then $a_{ij} \ne 0$. Otherwise let $t$ be the largest $v_s$. The parts of the path from $i$ to $t$ and from $t$ to $j$ have their inner vertices below $t$, so $l_{it} \ne 0$ and $l_{jt} \ne 0$ by the hypothesis. In both cases the right side of the formula has a nonzero term, and without cancellation $l_{ij} \ne 0$.
:::

::: solution exr:spm-prove-etree-rows
1. This is @thm:spm-etree-rows: the paths from the $j < k$ with $a_{kj} \ne 0$ up to $k$ cover the row subtree of $k$, which is the set of $j \le k$ with $l_{kj} \ne 0$.
2. Let $j \in S$. It lies on a path from some $t$ up to $k$, so the path from $j$ up to $k$ is part of it and lies in $S \cup \{k\}$. By @cor:spm-etree-ancestor, $i$ is an ancestor of $j$. The ancestors of $j$ form one chain, and $i < k$, so $i$ is on the path from $j$ up to $k$, and $i \in S$.
3. A climb marks each vertex it passes and stops at a marked vertex or at $k$. So each vertex of $S$ is marked once, and each climb makes one more test. The time is $O(\lvert S \rvert + r)$, where $r \le \lvert S \rvert$ is the number of nonzeros of row $k$ of $A$ left of the diagonal.
:::

::: solution exr:spm-prove-envelope
Row $i$ of $L$ left of the diagonal is the solution $x$ of $L_{11} x = a$, where $a$ holds $a_{i1}, \dots, a_{i,i-1}$. Forward substitution gives $x_r = (a_r - \sum_{s < r} l_{rs} x_s)/l_{rr}$. For $r < f_i$ we have $a_r = 0$, and by induction on $r$ also $x_s = 0$ for all $s < r$, so $x_r = 0$. So $l_{ij} = 0$ for $j < f_i$, and the nonzeros of row $i$ are in the envelope. For $r = f_i$ the sum vanishes, and $x_{f_i} = a_{i f_i}/l_{f_i f_i} \ne 0$.
:::

::: solution exr:spm-prove-nd-grid
1. A box of sides $a \le b \le c$ is cut across $c$ by a plane of $ab \le m^{2}$ points. The border of the box is at most its surface, $2(ab + bc + ca) \le 6m^{2}$.
2. A cube of side $m$ is cut three times before its 8 cubes of side $(m - 1)/2$ appear. At each of these levels the separators have at most $m^{2}$ points in all, and each has a border of at most $6m^{2}$. A separator of $s$ points with the border $b$ gives at most $s(s + b)$ nonzeros and $s(s + b)^{2}$ flops, as in the proof of @thm:spm-nested-dissection-grid. So a cube of side $m$ gives at most $3 \cdot 7m^{4} = 21m^{4}$ nonzeros and $3 \cdot 49m^{6} = 147m^{6}$ flops. At the level $\ell$ there are $8^{\ell}$ cubes of side less than $2^{p-\ell}$. So
$$\operatorname{nnz}(L) < 21 \cdot 16^{p} \sum_{\ell} 2^{-\ell} < 42 (k + 1)^{4}, \qquad W < 147 \cdot 64^{p} \sum_{\ell} 8^{-\ell} < 168 (k + 1)^{6}.$$
With $(k + 1)^{3} < 8n$ this is $O(n^{4/3})$ and $O(n^{2})$.
3. Any two points of the first separator are joined by a path through one half of the cube, whose points come earlier. By @thm:spm-fill-path the last block of $L$ is full, with $k^{2}(k^{2} + 1)/2 > n^{4/3}/2$ nonzeros, and its Cholesky factorization costs about $k^{6}/3 = n^{2}/3$ flops.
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

2. From $k = 50$ to $k = 100$ the exponents are $\alpha = 3.00$, $2.97$, $2.53$ and $2.41$. The band orders follow $k^{3}$. For $k^{2} \log k$ the exponent between 50 and 100 is about 2.24, so nested dissection is still above its limit. The grids here are not of the form $2^{p} - 1$, and the logarithm grows slowly, so the exponent comes down slowly.
3. Minimum degree has the fewest nonzeros and the least work for all four $k$. But the exponents of the work are $3.99$, $3.94$, $3.59$ and $3.20$, so nested dissection, close at $k = 100$, gets ahead for larger grids.
:::

::: solution exr:spm-lean-count
Define the matrix by a rule on the indices. Both statements are about finitely many entries, so `decide` checks them:

```lean
@@lean@@
```

For the symmetry, `Matrix.IsSymm.ext` reduces the goal to the 81 equations $a_{ji} = a_{ij}$, which `decide` checks one by one.
:::

::: hint exr:spm-half-bandwidth
For part 2, compare the numbers 1 and $n$ along a shortest path.
:::

::: hint exr:spm-prove-fill-path
Take the largest inner vertex of the path.
:::

::: hint exr:spm-prove-etree-rows
The ancestors of a vertex form one chain.
:::

::: hint exr:spm-prove-nd-grid
Count one cube of side $m$ with its three levels of separators, as in the proof for the plane.
:::

::: hint exr:spm-hmr
Consider the time when the first full row or column of the grid has been eliminated. The points not yet eliminated next to the eliminated set are joined in pairs by fill paths.
:::

::: hint exr:spm-planar
In the proof of R. J. Lipton and R. E. Tarjan the two levels cut the graph into a middle part of small radius. Contract the inner levels to one vertex, triangulate, and use a cycle formed by a non-tree edge and two tree paths.
:::
