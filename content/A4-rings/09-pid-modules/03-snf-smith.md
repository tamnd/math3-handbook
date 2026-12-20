---
title: The Smith normal form
---

## The form

Let $R$ be a principal ideal domain. Recall that $a \mid b$ means $b = ca$ for some $c \in R$, that every element divides $0$, and that $0$ divides only $0$.

::: definition def:snf-smith-form (Smith normal form)
An $n \times k$ matrix $D$ over $R$ is in **Smith normal form over a PID** when $d_{ij} = 0$ for $i \neq j$ and its diagonal entries $d_1 = d_{11}, \dots, d_m = d_{mm}$, with $m = \min(n, k)$, satisfy
$$ d_1 \mid d_2 \mid \dots \mid d_m . $$
:::

::: lean def:snf-smith-form
:::

Since $0$ divides only $0$, the zero entries of the diagonal come last. So $D = \operatorname{diag}(d_1, \dots, d_r, 0, \dots, 0)$ with $d_1, \dots, d_r$ nonzero, and we call $r$ the *rank* of $D$. Each $d_i$ may be replaced by an associate $u_i d_i$, with $u_i$ a unit, by multiplying row $i$ by $u_i$. Over $\mathbb{Z}$ we make the $d_i$ positive and get the form of @def:fab-smith-form in A3. Over $F[x]$ we make them monic and get the form of @def:rcf-smith-form in A2.

## The Bézout step

In a Euclidean domain, A2 and A3 replace an entry by a remainder of smaller size. In a principal ideal domain there may be no division with remainder, but there are gcds, and a gcd is a combination of the two elements (@prop:ufd-pid-bezout). One step with a $2 \times 2$ matrix puts the gcd in place.

::: lemma lem:snf-bezout-step (The Bézout step)
Let $a, b \in R$, not both $0$, and let $g = sa + tb$ be a gcd of $a$ and $b$, with $s, t \in R$. Then
$$ U = \begin{pmatrix} s & t \\ -b/g & a/g \end{pmatrix} \quad \text{has} \quad \det U = 1 \quad \text{and} \quad U \begin{pmatrix} a \\ b \end{pmatrix} = \begin{pmatrix} g \\ 0 \end{pmatrix} . $$
:::

::: proof
Since $g$ divides $a$ and $b$, the entries $a/g$ and $b/g$ lie in $R$. Then $\det U = s \cdot a/g + t \cdot b/g = (sa + tb)/g = 1$. The first entry of $U(a, b)$ is $sa + tb = g$, and the second is $-ba/g + ab/g = 0$.
:::

::: lean lem:snf-bezout-step
:::

To use $U$ on rows $i$ and $j$ of a matrix, take the identity matrix and put the entries of $U$ in the places $(i, i)$, $(i, j)$, $(j, i)$ and $(j, j)$. The result has determinant $1$, so it is invertible, and multiplying by it on the left replaces rows $i$ and $j$ by the combinations $s \cdot \text{row } i + t \cdot \text{row } j$ and $-b/g \cdot \text{row } i + a/g \cdot \text{row } j$. On the columns we multiply on the right by the transpose of $U$, which sends the row $(a \ \ b)$ to $(g \ \ 0)$. @fig:snf-bezout-step shows a Bézout step over $\mathbb{Z}$.

::: figure fig:snf-bezout-step {fig=a4-snf-bezout-step width=0.9}
A Bézout step over $\mathbb{Z}$. Left: the matrix $U$ with determinant $1$ sends the column $(4, 6)$ to $(2, 0)$, since $2 = (-1) \cdot 4 + 1 \cdot 6$. Right: on the number line, the multiples of $4$ and of $6$ are marked, and their combinations $4s + 6t$ are the multiples of $2$, the ideal $(4, 6) = (2)$.
:::

We need a measure of size that falls when the gcd replaces an entry. By @thm:ufd-pid-ufd, $R$ is a unique factorization domain. For $a \neq 0$ let $\ell(a)$ be the number of irreducible factors of $a$, counted with their multiplicity, so that $\ell(a) = 0$ exactly when $a$ is a unit. If $b \mid a$, then $\ell(b) \leq \ell(a)$, with equality only when $b$ and $a$ are associates. Over $\mathbb{Z}$, $\ell(12) = 3$, since $12 = 2 \cdot 2 \cdot 3$.

## Existence

::: theorem thm:snf-smith (The Smith normal form over a principal ideal domain)
Every $n \times k$ matrix $A$ over a principal ideal domain $R$ is equivalent to a matrix in Smith normal form. The matrices $P$ and $Q$ with $PAQ$ in Smith normal form can be taken to be products of elementary matrices and of matrices of Bézout steps.
:::

::: proof
We use induction on $n + k$. If $A = 0$, it is in Smith normal form. Otherwise we change $A$ by the following steps, each of which is an elementary operation or a Bézout step.

1. Swap rows and columns to bring a nonzero entry to the place $(1, 1)$. Call it the corner $a$.
2. If $a$ does not divide some entry $a_{i1}$ of the first column, do a Bézout step on rows $1$ and $i$. The new corner is a gcd $g$ of $a$ and $a_{i1}$. Since $a \nmid a_{i1}$, $g$ is not an associate of $a$, so $\ell(g) < \ell(a)$. Do the same with the columns for an entry $a_{1j}$ of the first row. Repeat until $a$ divides every entry of the first row and the first column.
3. Subtract multiples of row $1$ from the other rows, and of column $1$ from the other columns, to make the rest of the first column and the first row $0$.
4. If $a$ does not divide some entry $a_{ij}$ with $i, j \geq 2$, add row $i$ to row $1$. The first row now holds $a_{ij}$ in place $(1, j)$, and $a \nmid a_{ij}$. Go back to step 2.

Each Bézout step lowers $\ell$ of the corner, and $\ell$ is a nonnegative integer. So there are finitely many Bézout steps, and between two of them there are finitely many other steps. So the process ends, with a matrix
$$ \begin{pmatrix} a & 0 \\ 0 & A' \end{pmatrix} $$
in which $a \neq 0$ divides every entry of the $(n - 1) \times (k - 1)$ matrix $A'$. By induction there are invertible $P'$ and $Q'$ with $P'A'Q'$ in Smith normal form. Each entry of $P'A'Q'$ is a combination of entries of $A'$ with coefficients in $R$, so it is a multiple of $a$. So $\operatorname{diag}(a, P'A'Q')$ is in Smith normal form, and it is equivalent to $A$.
:::

The Bézout step is the only new tool. In a Euclidean domain it is not needed: Euclid's algorithm runs on two entries with operations of type 3 and swaps, and it ends with the gcd in one place and $0$ in the other. In a principal ideal domain that is not Euclidean we do not know how to find $s$ and $t$ by divisions, and the proof uses only that they exist. The theorem was first proved for integer matrices by Smith [@smith1861], and for matrices of integers and of polynomials by Frobenius [@frobenius1879].

## The gcds of the minors

A *$k \times k$ minor* of a matrix is the determinant of the matrix that we get by keeping $k$ of its rows and $k$ of its columns. Let $\Delta_k(A)$ be a gcd of all the $k \times k$ minors of $A$, and $\Delta_k(A) = 0$ when they are all $0$. It is defined up to a unit factor. We write $a \sim b$ when $a$ and $b$ are associates.

::: proposition prop:snf-minors (The Smith normal form from the minors)
Let $A$ be an $n \times k$ matrix over $R$.

1. If $P$ and $Q$ are invertible, then $\Delta_j(PAQ) \sim \Delta_j(A)$ for each $j$.
2. If $A$ is equivalent to $D = \operatorname{diag}(d_1, \dots, d_r, 0, \dots, 0)$ in Smith normal form with $d_1, \dots, d_r \neq 0$, then $d_1 d_2 \cdots d_j \sim \Delta_j(A)$ for $j \leq r$, and $\Delta_j(A) = 0$ for $j > r$.

So the rank $r$ and the diagonal entries $d_1, \dots, d_r$, up to units, are determined by $A$.
:::

::: proof
Part 1. Each row of $PA$ is a combination of the rows of $A$ with coefficients in $R$. Take a $j \times j$ minor of $PA$, and write each of its rows as such a combination. The determinant is linear in each row, so the minor is a combination of determinants whose rows are rows of $A$, cut down to the chosen $j$ columns. Each of these is $0$ when a row repeats, and otherwise it is a $j \times j$ minor of $A$ up to sign. So $\Delta_j(A)$ divides every $j \times j$ minor of $PA$, and $\Delta_j(A) \mid \Delta_j(PA)$. Since $A = P^{-1}(PA)$, also $\Delta_j(PA) \mid \Delta_j(A)$, and the two are associates. The same argument with columns gives $\Delta_j(AQ) \sim \Delta_j(A)$.

Part 2. By part 1, $\Delta_j(A) \sim \Delta_j(D)$. A $j \times j$ minor of $D$ is $0$ unless its rows and its columns are the same indices $i_1 < \dots < i_j$, and then it is $d_{i_1} \cdots d_{i_j}$. For $j > r$ such a product contains a zero entry. For $j \leq r$ we have $d_l \mid d_{i_l}$ for each $l$, so every such product is a multiple of $d_1 \cdots d_j$, which is itself a minor. So $\Delta_j(D) \sim d_1 \cdots d_j$. Then $r$ is the largest $j$ with $\Delta_j(A) \neq 0$, $d_1 \sim \Delta_1(A)$, and $d_j \sim \Delta_j(A)/\Delta_{j-1}(A)$ for $2 \leq j \leq r$, since $R$ is a domain.
:::

So the Smith normal form of a matrix is unique up to units, and unique when we make the $d_i$ positive over $\mathbb{Z}$ or monic over $F[x]$. We call $d_1, \dots, d_r$ the *invariant factors of the matrix* $A$. @fig:snf-minors shows the computation for the matrix of @fig:snf-opening. The minors give the form with no row operations, but a matrix has many minors, so this is a check rather than a method.

::: figure fig:snf-minors {fig=a4-snf-minors width=0.95}
The Smith normal form of the matrix $A$ of @fig:snf-opening from its minors. Left: the nine entries, with gcd $\Delta_1 = 1$. Middle: the nine $2 \times 2$ minors, with gcd $\Delta_2 = 2$. Right: the determinant $-24$, so $\Delta_3 = 24$. Below: the quotients $d_1 = 1$, $d_2 = 2/1 = 2$ and $d_3 = 24/2 = 12$.
:::

## The algorithm over a Euclidean domain

For $\mathbb{Z}$ and $F[x]$ we compute with division with remainder, as in A2 and A3. The proof of @thm:snf-smith becomes the following algorithm, where the size of an element is its absolute value or its degree.

::: algorithm alg:snf-smith (Smith normal form over a Euclidean domain)
Input: an $n \times k$ matrix $A$ over a Euclidean domain. Output: $D$ in Smith normal form, and invertible $P$ and $Q$ with $D = PAQ$.

1. $D \gets A$, $P \gets I_n$, $Q \gets I_k$
2. for $t = 1, 2, \dots, \min(n, k)$
3. | if the entries $d_{ij}$ with $i, j \geq t$ are all $0$, stop
4. | move one of them of least size to the place $(t, t)$ by a swap of rows and a swap of columns
5. | for each $i > t$: divide $d_{it} = q d_{tt} + r$, and subtract $q$ times row $t$ from row $i$; if $r \neq 0$, swap rows $t$ and $i$ and repeat step 5
6. | for each $j > t$: do the same with columns $t$ and $j$ and the entry $d_{tj}$
7. | if $d_{tt}$ does not divide some $d_{ij}$ with $i, j > t$, add row $i$ to row $t$ and go to step 5
8. | multiply row $t$ by a unit to make $d_{tt}$ positive or monic
9. return $D$, $P$ and $Q$
:::

Each operation on the rows of $D$ is done to $P$ as well, and each operation on the columns to $Q$. Then $D = PAQ$ holds at every stage. A remainder in step 5 or 6 is smaller than the corner, and a step 7 leads to such a remainder. So the size of the corner falls each time a step returns, and the algorithm stops.

The Go package `examples/A4/smith` runs the algorithm over every Euclidean domain that implements an interface. It gives the ring $\mathbb{Z}$ with the integers of `math/big`, which cannot overflow, and the ring $\mathbb{Q}[x]$ with rational coefficients. Chapter 10 uses the second for the matrices $xI - A$.

```go file=examples/A4/smith/domain.go region=domain
// Domain is a Euclidean domain whose elements have the type T. DivMod(a, b)
// returns q and r with a = q b + r, where r is zero or Less(r, b): Less
// compares the Euclidean sizes, the absolute value over Z and the degree over
// Q[x]. Normal(a) returns a unit u such that u a is the chosen representative
// of the associates of a: positive over Z, monic over Q[x]. It returns One for
// a = 0. The functions do not change their arguments.
type Domain[T any] interface {
    Zero() T
    One() T
    IsZero(a T) bool
    Equal(a, b T) bool
    Add(a, b T) T
    Sub(a, b T) T
    Mul(a, b T) T
    DivMod(a, b T) (q, r T)
    Less(a, b T) bool
    Normal(a T) T
    String(a T) string
}
```

The algorithm itself reads as follows. The matrices are stored by rows, and row $t$ of the book is row $t - 1$ in Go.

```go file=examples/A4/smith/smith.go region=smith
// Smith returns the Smith normal form of a, with D = P a Q.
func Smith[T any](R Domain[T], a [][]T) Result[T] {
    n := len(a)
    k := 0
    if n > 0 {
        k = len(a[0])
    }
    d, p, q := clone(a), identity(R, n), identity(R, k)
    t := 0
    for ; t < n && t < k; t++ {
        // Move a nonzero entry of least size to the corner (t, t).
        bi, bj := -1, -1
        for i := t; i < n; i++ {
            for j := t; j < k; j++ {
                if !R.IsZero(d[i][j]) && (bi < 0 || R.Less(d[i][j], d[bi][bj])) {
                    bi, bj = i, j
                }
            }
        }
        if bi < 0 {
            break // the rest of the matrix is zero
        }
        d[t], d[bi] = d[bi], d[t]
        p[t], p[bi] = p[bi], p[t]
        colSwap(d, t, bj)
        colSwap(q, t, bj)
        for {
            // Clear column t and row t by division. A nonzero
            // remainder is smaller than the corner and replaces it.
            moved := false
            for i := t + 1; i < n && !moved; i++ {
                if R.IsZero(d[i][t]) {
                    continue
                }
                c, r := R.DivMod(d[i][t], d[t][t])
                rowSub(R, d, i, t, c)
                rowSub(R, p, i, t, c)
                if !R.IsZero(r) {
                    d[t], d[i] = d[i], d[t]
                    p[t], p[i] = p[i], p[t]
                    moved = true
                }
            }
            for j := t + 1; j < k && !moved; j++ {
                if R.IsZero(d[t][j]) {
                    continue
                }
                c, r := R.DivMod(d[t][j], d[t][t])
                colSub(R, d, j, t, c)
                colSub(R, q, j, t, c)
                if !R.IsZero(r) {
                    colSwap(d, t, j)
                    colSwap(q, t, j)
                    moved = true
                }
            }
            if moved {
                continue
            }
            // Row t and column t are clear. If the corner does not
            // divide some entry, add that row to row t and go on.
            bad := -1
            for i := t + 1; i < n && bad < 0; i++ {
                for j := t + 1; j < k; j++ {
                    if _, r := R.DivMod(d[i][j], d[t][t]); !R.IsZero(r) {
                        bad = i
                        break
                    }
                }
            }
            if bad < 0 {
                break
            }
            for j := range d[t] {
                d[t][j] = R.Add(d[t][j], d[bad][j])
            }
            for j := range p[t] {
                p[t][j] = R.Add(p[t][j], p[bad][j])
            }
        }
        u := R.Normal(d[t][t])
        for j := range d[t] {
            d[t][j] = R.Mul(u, d[t][j])
        }
        for j := range p[t] {
            p[t][j] = R.Mul(u, p[t][j])
        }
    }
    return Result[T]{D: d, P: p, Q: q, Rank: t}
}
```

The tests check $PAQ = D$, $\det P$ and $\det Q$ units, the chain $d_1 \mid d_2 \mid \dots$, and $d_1 \cdots d_j \sim \Delta_j(A)$ by @prop:snf-minors, on hundreds of random matrices over $\mathbb{Z}$ and over $\mathbb{Q}[x]$. They also compare the order $d_1 \cdots d_n$ with the order that `examples/A4/zmodule` of Chapter 8 finds. Over $\mathbb{Q}[x]$ they check that the product of the invariant factors of $xI - A$ is $\det(xI - A)$.

::: example ex:snf-run (A run of the algorithm)
Let $A = \begin{pmatrix} 4 & 6 & 2 \\ 6 & 4 & 8 \end{pmatrix}$ over $\mathbb{Z}$. @fig:snf-steps shows the run. The entry of least size is $2$, so we swap columns $1$ and $3$. The corner divides $8$, $6$ and $4$, so the first row and column are cleared with no remainder. The entries $-20$ and $-10$ that are left are multiples of $2$. In the second round the corner is $-10$, after a swap of columns $2$ and $3$, and a sign change makes it $10$. So $D = \operatorname{diag}(2, 10)$, with
$$ P = \begin{pmatrix} 1 & 0 \\ 4 & -1 \end{pmatrix}, \qquad Q = \begin{pmatrix} 0 & 1 & -2 \\ 0 & 0 & 1 \\ 1 & -2 & 1 \end{pmatrix}, \qquad PAQ = \begin{pmatrix} 2 & 0 & 0 \\ 0 & 10 & 0 \end{pmatrix} . $$
The minors agree: the entries have gcd $2$, and the $2 \times 2$ minors $-20$, $20$ and $40$ have gcd $20 = 2 \cdot 10$. So $\mathbb{Z}^2 / A\mathbb{Z}^3 \cong \mathbb{Z}/2 \oplus \mathbb{Z}/10$.
:::

::: figure fig:snf-steps {fig=a4-snf-steps width=1.0}
The run of @alg:snf-smith on a $2 \times 3$ matrix of integers. Each frame comes from the one before by the operations written above it: $C_i$ is column $i$ and $R_i$ is row $i$. The shaded cells are the entries off the diagonal that are not yet $0$.
:::

::: check chk:snf-smith
1. Find the matrix $U$ of a Bézout step for $(a, b) = (10, 4)$ over $\mathbb{Z}$, and check that $\det U = 1$ and $U(10, 4) = (2, 0)$.
2. Find the Smith normal form of $\operatorname{diag}(2, 3)$ over $\mathbb{Z}$. Which step of the proof of @thm:snf-smith does the work?
3. Use @prop:snf-minors to find the Smith normal form of $\begin{pmatrix} 6 & 4 & 0 \\ 0 & 10 & 15 \end{pmatrix}$.
4. Explain why the Smith normal form of $xI - A$ over $F[x]$ has no zero on its diagonal, for every $n \times n$ matrix $A$ over $F$.
:::
