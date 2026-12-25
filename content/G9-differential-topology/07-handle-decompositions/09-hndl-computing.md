---
title: Computing
---

The matrices $D_1, \dots, D_n$ contain the homology of a manifold with handles. A program computes it with exact integers. It can also say which combination of handles is a generator, and which slides lead to a simple decomposition.

## Homology with generators

@thm:shom-snf-homology gives the groups from the Smith normal forms of the matrices. Its proof gives more: if we keep the row operations, we get cycles that generate the groups.

::: algorithm alg:hndl-homology (Homology and cycles of a handle decomposition)
Input: the matrices $D_1, \dots, D_n$ of @eq:hndl-complex, with $D_0 = 0$ and $D_{n+1} = 0$. For each $\lambda = 0, \dots, n$ do the following.

1. Compute $U D_{\lambda+1} V = S$, the Smith normal form, with invertible matrices $U$ and $V$. Apply the inverse of each row operation to the columns of a matrix $P$ that starts as the identity, so that $P = U^{-1}$. Let $d_1, \dots, d_r$ be the nonzero entries of $S$ and $e_1, \dots, e_c$ the columns of $P$.
2. For each $i \leq r$ with $d_i > 1$ return the summand $\mathbb{Z}/d_i$ with the cycle $e_i$.
3. Let $P'$ be the matrix with the columns $e_{r+1}, \dots, e_c$. Compute $U' (D_\lambda P') V' = S'$, and let $r'$ be the number of nonzero entries of $S'$.
4. For each column of $P'V'$ after the first $r'$ columns return a summand $\mathbb{Z}$ with this column as the cycle.
:::

*Why it is correct.* By the proof of @thm:shom-snf-homology the image of $D_{\lambda+1}$ has the basis $d_1e_1, \dots, d_re_r$. The kernel of $D_\lambda$ is the sum of the span of $e_1, \dots, e_r$ and of the kernel in the span of $e_{r+1}, \dots, e_c$. The second kernel is $P'$ applied to the kernel of $D_\lambda P'$, and this one has the last columns of $V'$ as a basis.

The function `Smith` keeps $U$, $P$ and $V$. It takes an entry with the least absolute value as the pivot, and a pass that leaves a remainder makes the least value smaller. So it ends.

```go file=examples/G9/handles/smith.go region=smith
// Form is the Smith normal form S = U D V of an integer matrix D. P is the
// inverse of U, and Rank is the number of entries of S that are not 0.
type Form struct {
    S, U, P, V *Matrix
    Rank       int
}

// Smith computes the normal form of d.
func Smith(d *Matrix) *Form {
    f := &Form{S: d.Copy(), U: Identity(d.Rows), P: Identity(d.Rows), V: Identity(d.Cols)}
    for {
        t := f.Rank
        r, c := f.S.least(t, nil, nil)
        if r < 0 {
            return f
        }
        f.S.swapRows(t, r)
        f.U.swapRows(t, r)
        f.P.swapCols(t, r)
        f.S.swapCols(t, c)
        f.V.swapCols(t, c)
        if f.clear(t) {
            f.Rank++
        }
    }
}

// row adds x times row j != i to row i of S and keeps S = U D V and U P = 1.
func (f *Form) row(i, j int, x *big.Int) {
    f.S.addRow(i, j, x)
    f.U.addRow(i, j, x)
    f.P.addCol(j, i, new(big.Int).Neg(x))
}

// clear uses the pivot at (t, t) on its column, its row and the block behind
// it. It returns false if an entry with a smaller absolute value appeared.
func (f *Form) clear(t int) bool {
    s, done := f.S, true
    for i := t + 1; i < s.Rows; i++ {
        f.row(i, t, minus(s.A[i][t], s.A[t][t]))
        done = done && s.A[i][t].Sign() == 0
    }
    for j := t + 1; j < s.Cols; j++ {
        q := minus(s.A[t][j], s.A[t][t])
        s.addCol(j, t, q)
        f.V.addCol(j, t, q)
        done = done && s.A[t][j].Sign() == 0
    }
    for i := t + 1; done && i < s.Rows; i++ {
        for j := t + 1; j < s.Cols; j++ {
            if new(big.Int).Rem(s.A[i][j], s.A[t][t]).Sign() != 0 {
                f.row(t, i, big.NewInt(1)) // the next pass finds a remainder in row t
                return false
            }
        }
    }
    if done && s.A[t][t].Sign() < 0 {
        x := big.NewInt(-2) // the factor 1 - 2 = -1, which is its own inverse
        s.addRow(t, t, x)
        f.U.addRow(t, t, x)
        f.P.addCol(t, t, x)
    }
    return done
}
```

The entries of $U$ and $V$ can become large, so the program uses integers of any size. The second function follows the algorithm.

```go file=examples/G9/handles/smith.go region=homology
// Group is a homology group: Z^Free and the cyclic groups of the orders in
// Torsion. Column i of Cycles is a cycle that generates the summand i, where
// the summands of finite order come first.
type Group struct {
    Free    int
    Torsion []*big.Int
    Cycles  *Matrix
}

// Homology returns the groups H_0, ..., H_n of the complex with the matrices
// d[1], ..., d[n]. The entry d[0] has no rows and one column for each 0-handle.
func Homology(d []*Matrix) []Group {
    groups := make([]Group, len(d))
    for k := range d {
        next := Zero(d[k].Cols, 0)
        if k+1 < len(d) {
            next = d[k+1]
        }
        f := Smith(next)
        rest := f.P.columns(f.Rank)
        g := Smith(d[k].Times(rest))
        free := rest.Times(g.V).columns(g.Rank)
        h := Group{Free: free.Cols, Cycles: free}
        for i := f.Rank - 1; i >= 0; i-- {
            if a := f.S.A[i][i]; a.Cmp(big.NewInt(1)) > 0 {
                h.Torsion = append([]*big.Int{a}, h.Torsion...)
                h.Cycles = before(f.P, i, h.Cycles)
            }
        }
        groups[k] = h
    }
    return groups
}
```

For $L(5, 2)$ with the matrices $(0)$, $(5)$, $(0)$ it returns $\mathbb{Z}$, $\mathbb{Z}/5$, $0$, $\mathbb{Z}$, as in @ex:hndl-lens-matrices. For the Klein bottle of @ex:hndl-slide-klein it finds $H_1 = \mathbb{Z}/2 \oplus \mathbb{Z}$. The cycle of order $2$ is $e_1 = h_1 + h_2$, the curve that runs once through both strips. The attaching circle of the lid is twice this cycle in $C_1$.

## A record of slides

The Smith normal form mixes three things: slides, new numbers for the handles and new orientations. We now use slides only, and we do not ask for $d_1 \mid d_2 \mid \cdots$. We stop at a matrix with at most one nonzero entry in each row and each column.

::: algorithm alg:hndl-slides (Reduction by slides)
Input: the matrix $D = D_{\lambda+1}$ of a decomposition. Its rows belong to the handles $g_1, \dots, g_a$ of index $\lambda$ and its columns to the handles $h_1, \dots, h_c$ of index $\lambda + 1$.

1. Among the rows and columns that are not marked, find an entry $d_{rs} \neq 0$ with the least absolute value. If there is none, stop.
2. For each column $j \neq s$ let $q$ be the quotient $d_{rj}/d_{rs}$, rounded towards $0$. Slide $h_j$ over $h_s$, $-q$ times. Column $j$ becomes column $j$ minus $q$ times column $s$.
3. For each row $i \neq r$ let $q$ be the quotient $d_{is}/d_{rs}$, rounded towards $0$. Slide $g_r$ over $g_i$, $q$ times. Row $i$ becomes row $i$ minus $q$ times row $r$.
4. If all other entries of row $r$ and column $s$ are $0$, mark this row and this column. Go to step 1.

Output: the matrix and the list of slides.
:::

*Why it is correct.* The effect of a slide on the matrix is @eq:hndl-slide-action. For step 3 see also @pit:hndl-slide-row. A marked row and column have only the pivot, so later steps do not change them. In step 2 the column $s$ has the entry $0$ in the marked rows, and in step 3 the row $r$ has the entry $0$ in the marked columns. If an entry in step 4 is not $0$, its absolute value is less than $|d_{rs}|$. So the least absolute value in step 1 falls, until a row and a column are marked. The algorithm stops after finitely many steps.

```go file=examples/G9/handles/slides.go region=slides
// Slide says that the handle From slides over the handle Over, M times with
// the sign of M. Upper tells which side of the matrix moves: the handles of
// the columns if it is true, the handles of the rows if it is false.
type Slide struct {
    Upper      bool
    From, Over int
    M          *big.Int
}

// Do changes the matrix as the slide does. For a column handle the column
// From changes. For a row handle the row Over changes, with the other sign.
func (s Slide) Do(d *Matrix) {
    if s.Upper {
        d.addCol(s.From, s.Over, s.M)
    } else {
        d.addRow(s.Over, s.From, new(big.Int).Neg(s.M))
    }
}

// Reduce finds slides after which each row and each column of d has at most
// one entry that is not 0. It returns the new matrix and the slides in order.
func Reduce(d *Matrix) (*Matrix, []Slide) {
    d = d.Copy()
    var list []Slide
    do := func(s Slide) {
        if s.M.Sign() != 0 {
            s.Do(d)
            list = append(list, s)
        }
    }
    rowDone, colDone := make([]bool, d.Rows), make([]bool, d.Cols)
    for {
        r, c := d.least(0, rowDone, colDone)
        if r < 0 {
            return d, list
        }
        zero := true
        for j := 0; j < d.Cols; j++ {
            if j != c {
                do(Slide{true, j, c, minus(d.A[r][j], d.A[r][c])})
                zero = zero && d.A[r][j].Sign() == 0
            }
        }
        for i := 0; i < d.Rows; i++ {
            if i != r {
                do(Slide{false, r, i, new(big.Int).Quo(d.A[i][c], d.A[r][c])})
                zero = zero && d.A[i][c].Sign() == 0
            }
        }
        rowDone[r], colDone[c] = zero, zero
    }
}
```

::: example ex:hndl-reduction (Two handles over two handles)
Let two $\lambda$-handles $g_1$, $g_2$ and two $(\lambda+1)$-handles $h_1$, $h_2$ have the matrix $\begin{pmatrix} 2 & 3 \\ 4 & 8 \end{pmatrix}$. The program returns this list:

| Step | Slide | Times | New matrix |
| --- | --- | --- | --- |
| 1 | $h_2$ over $h_1$ | $-1$ | $\begin{pmatrix} 2 & 1 \\ 4 & 4 \end{pmatrix}$ |
| 2 | $g_1$ over $g_2$ | $2$ | $\begin{pmatrix} 2 & 1 \\ 0 & 2 \end{pmatrix}$ |
| 3 | $h_1$ over $h_2$ | $-2$ | $\begin{pmatrix} 0 & 1 \\ -4 & 2 \end{pmatrix}$ |
| 4 | $g_1$ over $g_2$ | $2$ | $\begin{pmatrix} 0 & 1 \\ -4 & 0 \end{pmatrix}$ |

So after seven slides $h_2$ runs over $g_1$ once, counted with signs, and $h_1$ runs over $g_2$ four times. The cokernel is $\mathbb{Z}/4$, in agreement with the determinant $16 - 12 = 4$.
:::

*Which lists are motions?* By part 3 of @prop:hndl-slide each step is a real motion of handles if $2 \leq \lambda$ and $\lambda + 1 \leq n - 2$ and the upper boundaries are connected. So the dimension is at least $5$. In low dimensions the list is only algebra.

*Two different problems.* For the matrix $E_8$ of @ex:hndl-e8 the program finds the determinant $1$ with a second method, and the reduction ends with eight entries $\pm 1$ after 25 lines of the list. So the cokernel is $0$. Here the program changes rows and columns independently. A slide of the 2-handles of $W_L$ changes both together, by @eq:hndl-slide-form. With such steps $E_8$ never becomes diagonal with entries $\pm 1$: all diagonal entries $n_i$ are even, and $n_i + n_j \pm 2\operatorname{lk}(K_i, K_j)$ is even again.

*The tests.* For $200$ random matrices the test multiplies out $U D V = S$ and $UP = I$. For $200$ random complexes with four groups it computes the homology again after each line of the list, 860 times in all, and it is always the same.

::: check chk:hndl-computing
1. Find $H_1$ and a generator of finite order for $D_1 = 0$ and $D_2 = \begin{pmatrix} 3 \\ 6 \end{pmatrix}$ by hand.
2. In step 3 of @alg:hndl-slides, which row changes if $g_1$ slides over $g_2$? Which sign does it have?
3. The reduced matrix has an entry $\pm 1$. Are the two handles a standard pair?
:::
