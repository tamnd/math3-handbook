---
title: The Smith form over the integers
---

Euclid's algorithm (@thm:division-algorithm, @thm:bezout) finds $\gcd(12, 42)$ by repeated division with remainder. We run it on the row $\begin{pmatrix} 12 & 42 \end{pmatrix}$, as operations on columns. Subtract 3 times the first column from the second, then 2 times the second from the first, then swap:
$$ \begin{pmatrix} 12 & 42 \end{pmatrix} \to \begin{pmatrix} 12 & 6 \end{pmatrix} \to \begin{pmatrix} 0 & 6 \end{pmatrix} \to \begin{pmatrix} 6 & 0 \end{pmatrix} . $$
Each step is a multiplication on the right by an [[elementary-matrix|elementary matrix]] (@def:elementary-matrix) with integer entries. If we do the same steps to the identity matrix, we get their product
$$ Q = \begin{pmatrix} -3 & 7 \\ 1 & -2 \end{pmatrix}, \qquad \begin{pmatrix} 12 & 42 \end{pmatrix} Q = \begin{pmatrix} 6 & 0 \end{pmatrix}, \qquad \det Q = -1 . $$
The first column of $Q$ gives Bézout's identity $12 \cdot (-3) + 42 \cdot 1 = 6$. This section runs the same algorithm on a whole matrix, on rows and columns at once.

## Operations over the integers

An *integer row operation* on a matrix of integers is one of the following:

1. swap two rows;
2. multiply a row by $-1$;
3. add an integer multiple of one row to another row.

Integer column operations are defined in the same way. Over a field we may also divide a row by a nonzero number; over $\mathbb{Z}$ the only numbers that we may divide by are $1$ and $-1$. Each operation on the rows of an $m \times n$ matrix $A$ is the product $EA$ with an $m \times m$ elementary matrix $E$ (@prop:row-operation-product), and each operation on the columns is a product $AE$. The matrix $E$ has integer entries and determinant $\pm 1$, and its inverse undoes the operation and is of the same kind. So a sequence of integer row operations multiplies $A$ on the left by a unimodular matrix $P$, and a sequence of column operations multiplies it on the right by a unimodular matrix $Q$.

::: definition def:fab-smith-form (Smith form)
An $m \times n$ matrix $D$ of integers is in **Smith form** when $d_{ij} = 0$ for $i \neq j$, the diagonal entries $d_1 = d_{11}, \dots, d_r = d_{rr}$, with $r = \min(m, n)$, are at least $0$, and
$$ d_1 \mid d_2 \mid \dots \mid d_r . $$
:::

::: lean def:fab-smith-form
:::

Since every integer divides $0$ and $0$ divides only $0$, the zero entries of the diagonal come last. For example, $\operatorname{diag}(1, 2, 6, 0)$ is in Smith form, and $\operatorname{diag}(2, 3)$ is not, since $2$ does not divide $3$.

::: theorem thm:fab-smith (Smith form)
For every $m \times n$ matrix $A$ of integers there are unimodular matrices $P$, of size $m \times m$, and $Q$, of size $n \times n$, such that $D = PAQ$ is in Smith form.
:::

::: proof
We use induction on $m + n$. If $A = 0$ there is nothing to do. Otherwise we repeat the following steps.

1. Move a nonzero entry of least absolute value to place $(1, 1)$ by swapping two rows and two columns. Call it the pivot $a = a_{11}$.
2. For each $i > 1$ divide $a_{i1} = q a + s$ with $|s| < |a|$ (@thm:division-algorithm), and subtract $q$ times row 1 from row $i$. This leaves $s$ in place $(i, 1)$. Do the same with the columns for the entries $a_{1j}$. If a remainder $s$ is not $0$, go back to step 1. The least absolute value of a nonzero entry is now $|s| < |a|$.
3. Now $a$ is the only nonzero entry of the first row and of the first column. If $a$ does not divide some entry $a_{ij}$ with $i, j > 1$, add row $i$ to row 1 and go back to step 2. The entry $a_{1j}$ is now not a multiple of $a$, so step 2 leaves a remainder smaller than $|a|$ and returns to step 1.

Each return to step 1 lowers the least absolute value of the nonzero entries, which is a positive integer. So after finitely many steps we reach a matrix
$$ \begin{pmatrix} a & 0 \\ 0 & A' \end{pmatrix} $$
in which $a$ divides every entry of the smaller matrix $A'$. By induction there are unimodular $P'$ and $Q'$ with $P' A' Q'$ in Smith form. An integer combination of multiples of $a$ is a multiple of $a$, so every entry of $P' A' Q'$ is still a multiple of $a$. Multiply row 1 by $-1$ if $a < 0$. The result is in Smith form, and every step was an integer row or column operation.
:::

The proof is an algorithm. In the form below it also records $P$ and $Q$. It does each row operation on a copy of the identity matrix of size $m$, and each column operation on a copy of the identity matrix of size $n$.

::: algorithm alg:fab-smith (Smith form over the integers)
Input: an $m \times n$ matrix $A$ of integers. Output: unimodular $P$ and $Q$ and the Smith form $D = PAQ$.

1. Put $D = A$, $P = I_m$ and $Q = I_n$.
2. For $k = 1, \dots, \min(m, n)$:
   | repeat: choose a nonzero entry of least absolute value in rows and columns $k$ and later, and swap it to place $(k, k)$; if there is none, stop. Clear the rest of column $k$ and of row $k$ by division with remainder. If a remainder is not $0$, repeat. If some later entry is not a multiple of $d_{kk}$, add its row to row $k$ and repeat. Otherwise leave the loop.
   | If $d_{kk} < 0$, multiply row $k$ by $-1$.
3. Return $P$, $D$ and $Q$. Each operation on the rows of $D$ is done to $P$ as well, and each operation on the columns of $D$ is done to $Q$.
:::

The package `smith` stores the entries as values of `math/big`, so the numbers cannot overflow. The loop for one diagonal place reads as follows; the helpers `addRow` and `addCol` add a multiple of one row or column to another, in $D$ and in $P$ or $Q$.

```go file=examples/A3/smith/smith.go region=pivot
for {
    i, j := smallest(d, k)
    if i < 0 {
        return p, d, q // the rest of d is 0
    }
    d[k], d[i], p[k], p[i] = d[i], d[k], p[i], p[k]
    for _, m := range []Matrix{d, q} {
        for _, row := range m {
            row[k], row[j] = row[j], row[k]
        }
    }
    if !reduce(d, p, q, k) {
        continue // a remainder is smaller than the pivot
    }
    bad := -1
    for i := k + 1; i < len(d) && bad < 0; i++ {
        for j := k + 1; j < len(d[i]); j++ {
            if r.Rem(d[i][j], d[k][k]).Sign() != 0 {
                bad = i
                break
            }
        }
    }
    if bad < 0 {
        break // the pivot divides every entry below and right of it
    }
    addRow(d, p, k, bad, one)
}
```

## A worked example

Let
$$ A = \begin{pmatrix} 2 & 4 & 4 \\ -6 & 6 & 12 \\ 10 & -4 & -16 \end{pmatrix} . $$
@fig:fab-smith-steps shows the steps. The pivot $2$ divides every entry of the first row and column. In step (1) we add 3 times row 1 to row 2, subtract 5 times row 1 from row 3, and subtract 2 times column 1 from columns 2 and 3. The rest of the matrix is
$$ A' = \begin{pmatrix} 18 & 24 \\ -24 & -36 \end{pmatrix} , $$
and every entry is even. The entry of least absolute value in $A'$ is $18$, and $-24 = (-2) \cdot 18 + 12$, so the first division leaves a remainder. It is faster to add row 2 to row 3, step (2), which gives the entry $-6$. In step (3) we add 3 times row 3 to row 2, which clears place $(2, 2)$, and swap rows 2 and 3. In step (4) we subtract 2 times column 2 from column 3 and change the signs of rows 2 and 3. The result is
$$ D = \operatorname{diag}(2, 6, 12) , $$
with $2 \mid 6 \mid 12$.

::: figure fig:fab-smith-steps {fig=a3-fab-smith-steps width=1.0}
The Smith form of a $3 \times 3$ matrix. Each arrow is a group of integer row and column operations. The shaded cells are the nonzero entries off the diagonal. The diagonal form $\operatorname{diag}(2, 6, 12)$ is reached after four steps.
:::

## The Smith form is unique

The matrices $P$ and $Q$ depend on the choices of the algorithm, but $D$ does not. The proof uses the gcds of the minors. A *$k \times k$ minor* of $A$ is the determinant of the matrix that we get from $A$ by keeping $k$ of its rows and $k$ of its columns. Write $\Delta_k(A)$ for the greatest common divisor of all the $k \times k$ minors of $A$, with $\Delta_k(A) = 0$ when they are all $0$.

::: proposition prop:fab-smith-minors (The Smith form from the minors)
Let $P$ and $Q$ be unimodular. Then $\Delta_k(PAQ) = \Delta_k(A)$ for each $k$. If $D = \operatorname{diag}(d_1, \dots, d_r)$ is a Smith form of $A$, then
$$ d_1 d_2 \cdots d_k = \Delta_k(A) \qquad (1 \leq k \leq r) . $$
So the Smith form of $A$ is unique.
:::

::: proof
Each row of $PA$ is an integer combination of the rows of $A$. Take a $k \times k$ minor of $PA$, and write each of its rows as such a combination. The determinant is linear in each row (@def:determinant), so the minor is an integer combination of determinants of $k \times k$ matrices whose rows are rows of $A$, cut down to the chosen $k$ columns. Each of these is a $k \times k$ minor of $A$, or $0$ when a row repeats, or a minor of $A$ up to sign when the rows come in another order. So $\Delta_k(A)$ divides every $k \times k$ minor of $PA$, and $\Delta_k(A) \mid \Delta_k(PA)$. Since $A = P^{-1}(PA)$ and $P^{-1}$ is unimodular, also $\Delta_k(PA) \mid \Delta_k(A)$. Both are at least $0$, so they are equal. The same argument with columns gives $\Delta_k(AQ) = \Delta_k(A)$.

For $D$ in Smith form, a $k \times k$ minor is $0$ unless its rows and columns are the same $k$ indices $i_1 < \dots < i_k$, and then it is $d_{i_1} \cdots d_{i_k}$. Since $d_j \mid d_{i_j}$ for each $j$, every such product is a multiple of $d_1 \cdots d_k$, which is itself a minor. So $\Delta_k(D) = d_1 \cdots d_k$. If $D$ and $D'$ are two Smith forms of $A$, then $d_1 \cdots d_k = d'_1 \cdots d'_k$ for every $k$. Going up in $k$, either both products are $0$ from some $k$ on, or $d_k = d'_k$ by division. In both cases $D = D'$.
:::

For the example above, the entries of $A$ have $\gcd$ $2$, so $d_1 = 2$. The $2 \times 2$ minors have $\gcd$ $12$, and $\det A = -144$. So $d_2 = 12/2 = 6$ and $d_3 = 144/12 = 12$, as found. For $\begin{pmatrix} 2 & 4 \\ 6 & 8 \end{pmatrix}$ the minors give $d_1 = 2$ and $d_1 d_2 = |16 - 24| = 8$, so the Smith form is $\operatorname{diag}(2, 4)$ with no computation of $P$ and $Q$. The minors are a good check, but they are slow for large matrices, since there are many minors.

::: check chk:fab-smith
1. Find the Smith form of $\begin{pmatrix} 2 & 4 \\ 6 & 8 \end{pmatrix}$ by row and column operations, and compare with the minors.
2. Find the Smith form of the $1 \times 3$ matrix $\begin{pmatrix} 6 & 10 & 15 \end{pmatrix}$.
3. Explain why the Smith form of a unimodular matrix is the identity matrix.
:::
