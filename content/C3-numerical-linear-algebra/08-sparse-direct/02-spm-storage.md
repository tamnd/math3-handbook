---
title: Storage
---

A sparse program stores only the entries that can be nonzero. The set of their positions $(i, j)$ is the **sparsity pattern** of the matrix, and $\operatorname{nnz}(A)$ is their number. A stored entry can still hold the value 0.

## Three formats

The coordinate format, or [triplet format]{.idx}, stores three arrays `Row`, `Col` and `Val` of length $\operatorname{nnz}(A)$, in any order. It is the easiest format to build, since a finite element program adds each contribution as a new triplet. But it has no fast way to find a row or a column.

::: definition def:spm-csr (Compressed sparse row format)
Let $A$ be an $n \times n$ matrix, with rows and columns counted from 0. The **compressed sparse row format** of $A$ is three arrays. `Val` holds the stored values row by row, and `Col[p]` is the column of `Val[p]`. `RowPtr` has length $n + 1$, with `RowPtr[0]` $= 0$, and the entries of row $i$ are those with $\mathrm{RowPtr}[i] \le p < \mathrm{RowPtr}[i + 1]$. So `RowPtr[n]` $= \operatorname{nnz}(A)$. In each row the columns are in increasing order.
:::

::: lean def:spm-csr
:::

The short name is CSR. @fig:spm-csr shows the arrays of a matrix of order 5.

::: figure fig:spm-csr {fig=c3-spm-csr width=0.95}
A matrix of order 5 with 13 nonzero entries and its compressed sparse row form, counting from 0. The arrays `Col` and `Val` list the entries row by row. The arrows from `RowPtr` $= (0, 2, 4, 7, 11, 13)$ point to the first entry of each row, and the last pointer is the number of entries.
:::

Example: in @fig:spm-csr, row 3 is $(1, 0, 2, 7, 3)$. It is the entries 7 to 10 of the arrays: the values 1, 2, 7, 3 in the columns 0, 2, 3, 4.

The **compressed sparse column format**, or CSC, stores the matrix by columns in the same way, with `ColPtr`, `Row` and `Val`. It is the CSR form of $A^{\mathsf T}$. A program converts one form into the other in $O(n + \operatorname{nnz}(A))$ operations by counting the entries of each column (@exr:spm-transpose). Sparse Cholesky programs store the lower triangle of $A$ and the factor $L$ by columns.

## The product with a vector

The product $y = Ax$ is the most frequent operation on a sparse matrix. The iterative methods of Chapters 9 to 13 need nothing else from $A$.

::: algorithm alg:spm-csr-matvec (The product y = Ax in compressed sparse row form)
1. for $i = 0, \dots, n - 1$
2. | $s \leftarrow 0$
3. | for $p = \mathrm{RowPtr}[i], \dots, \mathrm{RowPtr}[i + 1] - 1$
4. | | $s \leftarrow s + \mathrm{Val}[p] \cdot x[\mathrm{Col}[p]]$
5. | $y[i] \leftarrow s$
:::

```go file=examples/C3/sparse/sparse.go region=csr-matvec
for i := 0; i < A.N; i++ {
    s := 0.0
    for p := A.RowPtr[i]; p < A.RowPtr[i+1]; p++ {
        s += A.Val[p] * x[A.Col[p]]
    }
    y[i] = s
}
```

::: proposition prop:spm-csr-matvec (Cost of the product) {lean="none: a count of flops and of stored numbers, and the book has no model of the cost of an algorithm in Lean"}
@alg:spm-csr-matvec computes $y = Ax$. It reads each stored entry once and costs $2 \operatorname{nnz}(A)$ flops. The compressed sparse row form takes $\operatorname{nnz}(A)$ numbers, $\operatorname{nnz}(A)$ column indices and $n + 1$ pointers.
:::

::: proof
The ranges $\mathrm{RowPtr}[i] \le p < \mathrm{RowPtr}[i + 1]$ cut the indices $0, \dots, \operatorname{nnz}(A) - 1$ into disjoint pieces, one for each row. So the inner loop visits each stored entry once, for its own row, and adds $a_{ij} x_j$. The other entries of the row are 0, so $s = (Ax)_i$. Each visit costs one multiplication and one addition.
:::

The access to $x$ goes through `Col`, so each flop needs a value and an index from memory. This makes the product much slower per flop than dense operations.

## The picture of a pattern

A **spy plot** of a matrix has a dot at the place $(i, j)$ for each stored entry, with row $i$ counted from the top. @fig:spm-opening is an example. It shows the structure, such as a band, blocks or dense rows, but not the values.

The simplest structure is a band. For a symmetric matrix with $a_{ij} = 0$ for $\lvert i - j \rvert > \beta$ we call $\beta$ the half-bandwidth (@def:dls-band). Cholesky keeps the band (@prop:dls-band-lu), so the factor fits in $n(\beta + 1)$ numbers and costs about $n \beta^{2}$ flops.

Example: the 5-point matrix of the $k \times k$ grid in the natural order has $\beta = k$, since the neighbour below the point $v$ is $v + k$ (@exr:spm-half-bandwidth). The band Cholesky stores about $k^{3}$ numbers and costs about $k^{4}$ flops. But a row of $A$ has only 5 nonzeros among its $2k + 1$ places in the band. The rest of the chapter asks which entries of the band fill, and how other orders do better.

::: pitfall pit:spm-insert
Do not build a CSR matrix by inserting entries one at a time. Each insertion moves all the later entries, so $\operatorname{nnz}(A)$ insertions can cost $O(\operatorname{nnz}(A)^{2})$ operations. Collect triplets, and convert them once at the end.
:::

::: check chk:spm-storage
1. Write the CSR arrays of the diagonal matrix $\operatorname{diag}(1, 2, 3)$, counting from 0.
2. A matrix of order $10^{6}$ has 7 nonzeros in each row. How many bytes does its CSR form take, with 8 bytes for each number and each index?
3. Which of the three formats would you use to find all the entries of column 5? Which to add a new entry?
:::
