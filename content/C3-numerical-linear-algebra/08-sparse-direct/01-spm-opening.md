---
title: A matrix that is mostly zeros
---

The model problem of C1 asks for $u$ on the unit square with $-\Delta u = f$ inside and $u = 0$ on the edge. Take a grid of $k \times k$ inner points with the spacing $h = 1/(k + 1)$, use the 5-point difference (@def:itm-discrete-laplacian), and multiply by $h^{2}$. The equation of the point $(r, c)$ is

$$4 u_{r,c} - u_{r-1,c} - u_{r+1,c} - u_{r,c-1} - u_{r,c+1} = h^{2} f_{r,c},$$ {#eq:spm-five-point}

where a value on the edge is 0 and drops out. In the natural order the point $(r, c)$ is the unknown $v = (r - 1)k + c$. The matrix $A$ has 4 on its diagonal and $-1$ for each pair of neighbours. We call it the 5-point matrix of the $k \times k$ grid. It is symmetric and positive definite.

An inner point has 4 neighbours, a point on a side 3 and a corner 2. So $A$ has $k^{2} + 4k(k - 1)$ nonzeros (@exr:spm-five-point-count). For $k = 100$ this is 49,600 out of $10^{8}$. A dense array takes 800 megabytes. The compressed sparse row form of @sec:spm-storage, with 8 bytes for each number and each index, takes $16 \cdot 49{,}600 + 8 \cdot 10{,}001 = 873{,}608$ bytes. The product $Ax$ costs $2 \cdot 49{,}600$ flops instead of $2 \cdot 10^{8}$.

Dense Cholesky costs about $n^{3}/3 \approx 3.3 \cdot 10^{11}$ flops. A sparse program computes only the nonzeros of $L$, and their number depends on the order of the unknowns. For the $100 \times 100$ grid the programs of this chapter count:

| Order | Nonzeros of $L$ | Flops | Section |
| --- | --- | --- | --- |
| natural | 1,000,099 | 100,666,897 | @sec:spm-graph |
| reverse Cuthill-McKee | 681,550 | 52,009,750 | @sec:spm-rcm |
| minimum degree | 221,032 | 15,328,720 | @sec:spm-min-degree |
| nested dissection | 258,661 | 15,561,079 | @sec:spm-nested-dissection |

The lower triangle of $A$ has 29,800 nonzeros. All four orders cost less than a thousandth of the dense factorization, but they differ by a factor of more than six. The difference grows with $k$: the natural order gives $k^{3} + k - 1$ nonzeros (@prop:spm-band-grid), nested dissection fewer than $8(k + 1)^{2} \log_2 (k + 1)$ (@thm:spm-nested-dissection-grid).

So the questions are: which entries of $L$ are nonzero, how do we compute $L$ in time proportional to its nonzeros, and which order makes $L$ sparse?

Example: for $k = 3$ the matrix has $9 + 24 = 33$ nonzeros, 21 of them in the lower triangle. The factor in the natural order has 29, so 8 entries are fill. @exr:spm-lean-count checks the count 33 in Lean.

::: check chk:spm-opening
1. How many nonzeros has the 5-point matrix of the $1{,}000 \times 1{,}000$ grid?
2. How many bytes does its compressed sparse row form take, with 8 bytes for each number and each index?
3. Why does the lower triangle of $A$, with the diagonal, have $(\operatorname{nnz}(A) + n)/2$ nonzeros?
:::
