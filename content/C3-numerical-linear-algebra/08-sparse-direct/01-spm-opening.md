---
title: A matrix that is mostly zeros
---

The model problem of C1 asks for a function $u$ on the unit square with $-\Delta u = f$ inside and $u = 0$ on the edge. Put a grid of $k \times k$ inner points with the spacing $h = 1/(k + 1)$, and replace $-\Delta u$ at each point by the 5-point difference (@def:itm-discrete-laplacian). Multiply by $h^{2}$. The equation of the point $(r, c)$ is then

$$4 u_{r,c} - u_{r-1,c} - u_{r+1,c} - u_{r,c-1} - u_{r,c+1} = h^{2} f_{r,c},$$ {#eq:spm-five-point}

where a value on the edge of the square is 0 and drops out. Number the points row by row, so the point $(r, c)$ is the unknown $v = (r - 1)k + c$ for $r, c = 1, \dots, k$. This is the natural order. The matrix $A$ of the system has 4 on its diagonal and $-1$ in the row of a point and the column of each of its neighbours. We call it the 5-point matrix of the $k \times k$ grid. It is $h^{2}$ times the matrix of the discrete Laplacian, so it is symmetric and positive definite.

Each row of $A$ has at most 5 nonzero entries. A point inside the grid has 4 neighbours, a point on a side has 3 and a corner has 2. So $A$ has $k^{2} + 4k(k - 1)$ nonzero entries (@exr:spm-five-point-count). For $k = 100$ this is $n = 10{,}000$ unknowns and 49,600 nonzero entries, out of $n^{2} = 10^{8}$.

The storage tells the first part of the story. A dense array of $10^{8}$ numbers of 8 bytes takes 800 megabytes. The compressed sparse row form of @sec:spm-storage stores each nonzero value with its column, and one pointer for each row. With 8 bytes for each number and each index, this is $16 \cdot 49{,}600 + 8 \cdot 10{,}001 = 873{,}608$ bytes, less than one megabyte. The product $Ax$ costs $2 \cdot 49{,}600$ flops instead of $2 \cdot 10^{8}$.

The factorization tells the second part. Dense Cholesky costs about $n^{3}/3 \approx 3.3 \cdot 10^{11}$ flops. A sparse Cholesky program stores and computes only the nonzero entries of the factor $L$. The cost depends on how many there are, and this depends on the order of the unknowns. The programs of this chapter count them for four orders on the $100 \times 100$ grid. The column "flops" counts the operations of the factorization; @sec:spm-graph shows that a column of $L$ with $c_j$ nonzeros costs $c_j^{2}$ flops.

| Order | Nonzeros of $L$ | Flops | Section |
| --- | --- | --- | --- |
| natural | 1,000,099 | 100,666,897 | @sec:spm-graph |
| reverse Cuthill-McKee | 681,550 | 52,009,750 | @sec:spm-rcm |
| minimum degree | 221,032 | 15,328,720 | @sec:spm-min-degree |
| nested dissection | 258,661 | 15,561,079 | @sec:spm-nested-dissection |

The lower triangle of $A$ has 29,800 nonzeros. In the natural order the factor has more than thirty times as many; in the best order it has about seven times as many. All four orders cost less than a thousandth of the dense factorization, but they differ by a factor of more than six among themselves. The difference grows with $k$. In the natural order the factor has $k^{3} + k - 1$ nonzeros (@prop:spm-band-grid). Nested dissection has fewer than $8(k + 1)^{2} \log_2 (k + 1)$ (@thm:spm-nested-dissection-grid).

The questions of the chapter are now clear. Which entries of $L$ are nonzero, and can we know them before we compute $L$? How do we store $L$ and compute it in time proportional to its nonzeros? And which order makes $L$ sparse? The answers use the graph of the matrix, a tree that comes from it, and separators of the graph.

Example: for $k = 3$ the matrix has $9 + 4 \cdot 3 \cdot 2 = 33$ nonzeros, with 21 in the lower triangle with the diagonal. Its factor in the natural order has 29, so 8 entries are fill. @exr:spm-lean-count checks the count 33 in Lean.

::: check chk:spm-opening
1. How many nonzeros has the 5-point matrix of the $1{,}000 \times 1{,}000$ grid?
2. How many bytes does its compressed sparse row form take, with 8 bytes for each number and each index?
3. Why is the number of nonzeros in the lower triangle of $A$, with the diagonal, equal to $(\operatorname{nnz}(A) + n)/2$?
:::
