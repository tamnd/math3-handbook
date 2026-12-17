---
title: Storage
---

A program for sparse matrices stores only the entries that can be nonzero. The set of these positions is the **sparsity pattern** of the matrix: the pairs $(i, j)$ with $a_{ij} \ne 0$. We write $\operatorname{nnz}(A)$ for the number of these pairs. In a program the pattern is the set of stored entries, and an entry that is stored can still hold the value 0. The formats below differ in the order in which they store the pattern, and so in the operations that they make fast.

## Three formats

The coordinate format, or [triplet format]{.idx}, stores three arrays of length $\operatorname{nnz}(A)$: `Row`, `Col` and `Val`. The entry $t$ says that $a_{\mathrm{Row}[t], \mathrm{Col}[t]} = \mathrm{Val}[t]$. The entries can come in any order. This is the easiest format to build: a finite element program adds the contribution of each element as new triplets, and two triplets at the same position are added when the matrix is converted. But the coordinate format has no fast way to find a row or a column.

::: definition def:spm-csr (Compressed sparse row format)
Let $A$ be an $n \times n$ matrix, with rows and columns counted from 0. The **compressed sparse row format** of $A$ is three arrays. `Val` holds the stored values row by row, and `Col[p]` is the column of `Val[p]`. `RowPtr` has length $n + 1$, with `RowPtr[0]` $= 0$, and the entries of row $i$ are those with $\mathrm{RowPtr}[i] \le p < \mathrm{RowPtr}[i + 1]$. So `RowPtr[n]` $= \operatorname{nnz}(A)$. In each row the columns are in increasing order.
:::

The short name is CSR. The array `RowPtr` replaces the $\operatorname{nnz}(A)$ row indices of the coordinate format by $n + 1$ pointers. @fig:spm-csr shows the three arrays of a matrix of order 5.

::: figure fig:spm-csr {fig=c3-spm-csr width=0.95}
A matrix of order 5 with 13 nonzero entries and its compressed sparse row form, counting from 0. The arrays `Col` and `Val` list the entries row by row. The arrows from `RowPtr` $= (0, 2, 4, 7, 11, 13)$ point to the first entry of each row, and the last pointer is the number of entries.
:::

Example: the matrix of @fig:spm-csr has the rows $(4, 0, 0, 1, 0)$, $(2, 5, 0, 0, 0)$, $(0, 3, 6, 1, 0)$, $(1, 0, 2, 7, 3)$ and $(0, 9, 0, 0, 8)$. Its arrays are `Col` $= (0, 3, 0, 1, 1, 2, 3, 0, 2, 3, 4, 1, 4)$ and `Val` $= (4, 1, 2, 5, 3, 6, 1, 1, 2, 7, 3, 9, 8)$, with `RowPtr` $= (0, 2, 4, 7, 11, 13)$. Row 3 is the entries 7 to 10: the values 1, 2, 7, 3 in the columns 0, 2, 3, 4.

The **compressed sparse column format**, or CSC, stores the matrix by columns in the same way: `ColPtr`, `Row` and `Val`. The CSC form of $A$ is the CSR form of $A^{\mathsf T}$. For the matrix of @fig:spm-csr, `ColPtr` $= (0, 3, 6, 8, 11, 13)$, `Row` $= (0, 1, 3, 1, 2, 4, 2, 3, 0, 2, 3, 3, 4)$ and `Val` $= (4, 2, 1, 5, 3, 9, 6, 2, 1, 1, 7, 3, 8)$. A program converts one form into the other in $O(n + \operatorname{nnz}(A))$ operations: it counts the entries of each column, sums the counts to get `ColPtr`, and then puts each entry in its place (@exr:spm-transpose). For a symmetric matrix the two forms hold the same numbers. Sparse Cholesky programs store the lower triangle of $A$ and the factor $L$ by columns, because they compute $L$ column by column.

## The product with a vector

The most frequent operation on a sparse matrix is the product $y = Ax$. The iterative methods of Chapter 9 and Chapters 10 to 13 need nothing else from $A$.

::: algorithm alg:spm-csr-matvec (The product y = Ax in compressed sparse row form)
1. for $i = 0, \dots, n - 1$
2. | $s \leftarrow 0$
3. | for $p = \mathrm{RowPtr}[i], \dots, \mathrm{RowPtr}[i + 1] - 1$
4. | | $s \leftarrow s + \mathrm{Val}[p] \cdot x[\mathrm{Col}[p]]$
5. | $y[i] \leftarrow s$
:::

```go file=examples/C3/sparse/sparse.go region=csr-matvec
@@csr-matvec@@
```

::: proposition prop:spm-csr-matvec (Cost of the product)
@alg:spm-csr-matvec computes $y = Ax$. It reads each stored entry once and costs $2 \operatorname{nnz}(A)$ flops. The compressed sparse row form takes $\operatorname{nnz}(A)$ numbers, $\operatorname{nnz}(A)$ column indices and $n + 1$ pointers.
:::

::: proof
The ranges $\mathrm{RowPtr}[i] \le p < \mathrm{RowPtr}[i + 1]$ for $i = 0, \dots, n - 1$ cut the indices $0, \dots, \operatorname{nnz}(A) - 1$ into disjoint pieces, one for each row. So the inner loop visits each stored entry once, for its own row. For row $i$ it adds the products $a_{ij} x_j$ over the stored entries of the row, and the other entries of the row are 0. So $s = \sum_j a_{ij} x_j = (Ax)_i$. Each visit costs one multiplication and one addition. The storage follows from @def:spm-csr.
:::

The access to $x$ is indirect, through `Col`, and this is the price of the format. On a modern processor the product runs at a small fraction of the speed of dense operations, because each flop needs a value and an index from memory. Programs for special patterns, such as a band or the 5-point stencil, avoid the index array.

The product $y = A^{\mathsf T} x$ with the CSR form of $A$ goes through the same entries in the same order. Entry $p$ of row $i$ now adds $\mathrm{Val}[p] \cdot x[i]$ to $y[\mathrm{Col}[p]]$. This scatters the results instead of gathering them, but the cost is again $2 \operatorname{nnz}(A)$ flops.

## The picture of a pattern

A **spy plot** of a matrix is a picture with a dot at the place $(i, j)$ for each stored entry, with row $i$ counted from the top. @fig:spm-opening is the spy plot of the 5-point matrix of the $10 \times 10$ grid and of its factor. The plot shows the structure that a program can use: a band, blocks, or a few dense rows. It does not show the values. A spy plot of a large matrix draws many entries as one dot, so it shows where the entries are, not how many.

The simplest structure is a band. Recall from C1 that $A$ has lower bandwidth $p$ and upper bandwidth $q$ when $a_{ij} = 0$ for $i - j > p$ and for $j - i > q$ (@def:dls-band). For a symmetric matrix the two are equal, and we call $\beta = p = q$ the half-bandwidth. Elimination without pivoting keeps the band: $L$ has lower bandwidth $p$ and $U$ has upper bandwidth $q$ (@prop:dls-band-lu). So the Cholesky factor of a band matrix fits in an array of $n(\beta + 1)$ numbers, and it costs about $n \beta^{2}$ flops.

Example: the 5-point matrix of the $k \times k$ grid in the natural order has the half-bandwidth $\beta = k$, since the neighbour below the point $v$ is $v + k$ (@exr:spm-half-bandwidth). With $n = k^{2}$, the band Cholesky stores about $k^{3}$ numbers and costs about $k^{4}$ flops. For $k = 100$ this is $10^{6}$ numbers and $10^{8}$ flops, the first row of the table of @sec:spm-opening. Most of the band is 0 in $A$: a row has 5 nonzeros among its $2k + 1$ places. The band order is simple, but it wastes most of what it stores. The rest of the chapter asks which entries of the band really fill, and how other orders do better.

::: pitfall pit:spm-insert
Do not build a matrix in compressed sparse row form by inserting its entries one at a time. Each insertion into the middle of `Col` and `Val` moves all the later entries, so $\operatorname{nnz}(A)$ insertions can cost $O(\operatorname{nnz}(A)^{2})$ operations. Collect the entries as triplets, and convert them once at the end by counting the entries of each row.
:::

::: check chk:spm-storage
1. Write the CSR arrays of the diagonal matrix $\operatorname{diag}(1, 2, 3)$, counting from 0.
2. A matrix of order $10^{6}$ has 7 nonzeros in each row. How many bytes does its CSR form take, with 8 bytes for each number and each index?
3. Which of the three formats would you use to find all the entries of column 5? Which to add a new entry?
:::
