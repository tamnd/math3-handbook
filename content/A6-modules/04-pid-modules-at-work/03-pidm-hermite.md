---
title: The Hermite normal form
---

## Row moves only

The Smith normal form uses moves on rows and on columns. Row moves keep the subgroup spanned by the rows: if $H = UA$ with $U$ invertible over $\mathbb{Z}$, each row of $H$ is an integer combination of the rows of $A$, and each row of $A = U^{-1}H$ is an integer combination of the rows of $H$. With row moves only we cannot reach a diagonal matrix in general, but we can reach a staircase, and with one more rule the staircase is unique. A2 met the staircase over $F[x]$ in @sec:rcf-smith, and Chapter 8 of A4 used an unreduced one to find orders in @alg:modh-quotient-order.

::: definition def:pidm-hermite-form (Hermite normal form)
An $m \times n$ integer matrix $H$ is in **Hermite normal form** when, for some $r \geq 0$:

1. the rows $1, \dots, r$ are nonzero and the rows $r + 1, \dots, m$ are zero;
2. the first nonzero entry of row $i$, its pivot, lies in column $j_i$, with $j_1 < j_2 < \dots < j_r$;
3. each pivot is positive;
4. above each pivot the entries are reduced: $0 \leq h_{k j_i} < h_{i j_i}$ for $k < i$.
:::

Conditions 1 and 2 make a staircase, so the entries below each pivot are $0$. The integer $r$ is the rank of $H$, and the nonzero rows are linearly independent. Over a field, the same conditions with the pivots equal to $1$ give the reduced row echelon form of A1. Over $\mathbb{Z}$ a pivot cannot be made $1$ by row moves in general, and condition 4 replaces "the entries above a pivot are $0$" by "they are remainders modulo the pivot".

::: theorem thm:pidm-hermite (The Hermite normal form)
Let $A$ be an $m \times n$ integer matrix.

1. There is an invertible integer matrix $U$ such that $H = UA$ is in Hermite normal form.
2. $H$ is determined by the subgroup $\Lambda \subseteq \mathbb{Z}^n$ spanned by the rows of $A$. So two $m \times n$ matrices $A$ and $B$ have the same Hermite normal form exactly when $B = VA$ for an invertible integer matrix $V$.
:::

::: proof
1. We go through the columns from left to right and keep a count $r$ of the pivots found, starting with $r = 0$. In column $j$, look at the entries in the rows $r + 1, \dots, m$. If they are all $0$, go to the next column. Otherwise run Euclid's algorithm on them with row moves: move a row with the least nonzero $|h_{ij}|$ to row $r + 1$, and subtract from each lower row the multiple of row $r + 1$ given by division with remainder. Each round either ends with zeros below row $r + 1$ or makes the least nonzero absolute value smaller, so it stops. Change the sign of row $r + 1$ if its entry is negative. Then, for each $k \leq r$, subtract $\lfloor h_{kj} / h_{r+1, j} \rfloor$ times row $r + 1$ from row $k$, which puts $h_{kj}$ into $[0, h_{r+1, j})$, and add $1$ to $r$. These moves change the rows above only in the columns $j$ and later, so the work on the earlier pivots stays done. Each move is multiplication by an invertible matrix on the left, and $U$ is their product.

2. Let $H$ be in Hermite normal form with rows $h_1, \dots, h_m$ and pivots $p_i = h_{i j_i}$, and let $\Lambda$ be the span of its rows, which is also the span of the rows of $A$. Each $v \in \Lambda$ is $v = \sum_{i \leq r} c_i h_i$ with integers $c_i$. If $c_s$ is the first nonzero coefficient, the staircase shows that the first nonzero entry of $v$ is $c_s p_s$ in column $j_s$. So the pivot columns $j_1, \dots, j_r$ are the columns in which some vector of $\Lambda$ has its first nonzero entry, and $p_s$ is the least positive first entry of the vectors of $\Lambda$ that start in column $j_s$. Both depend on $\Lambda$ only.

Now let $H'$ be a second matrix in Hermite normal form with rows $h'_i$ that span $\Lambda$. It has the same pivot columns and pivots. Suppose that $h_i \neq h'_i$ for some $i \leq r$. The difference $d = h_i - h'_i$ lies in $\Lambda$, and it is $0$ in the columns up to $j_i$, since both rows start with $p_i$ there. Write $d = \sum c_k h_k$. By the last paragraph the first nonzero coefficient is some $c_s$ with $s > i$, and the entry of $d$ in column $j_s$ is $c_s p_s \neq 0$. But both $h_{i j_s}$ and $h'_{i j_s}$ lie in $[0, p_s)$ by condition 4, so their difference has absolute value less than $p_s$. This is a contradiction, so $H = H'$.

If $B = VA$, the rows of $A$ and of $B$ span the same $\Lambda$, so they have the same Hermite normal form. Conversely, if $UA = H = U'B$, then $B = U'^{-1}UA$.
:::

The theorem gives a normal form for subgroups of $\mathbb{Z}^n$, since every subgroup is spanned by finitely many vectors (@thm:fab-subgroup-free). Two finite lists of vectors span the same subgroup exactly when the nonzero rows of their Hermite normal forms agree. The Smith normal form cannot do this: it describes the quotient $\mathbb{Z}^n / \Lambda$ up to isomorphism, and many different subgroups have isomorphic quotients.

::: example ex:pidm-hermite-circulant (The circulant)
Take the rows of the circulant of @ex:pidm-circulant. Column $1$ has least entry $2$ in row $2$. Swap $R_1$ and $R_2$, then $R_2 - 2R_1$ and $R_3 - 3R_1$:
$$ \begin{pmatrix} 4 & 6 & 2 \\ 2 & 4 & 6 \\ 6 & 2 & 4 \end{pmatrix} \to \begin{pmatrix} 2 & 4 & 6 \\ 0 & -2 & -10 \\ 0 & -10 & -14 \end{pmatrix} \to \begin{pmatrix} 2 & 4 & 6 \\ 0 & -2 & -10 \\ 0 & 0 & 36 \end{pmatrix} \to \begin{pmatrix} 2 & 0 & -14 \\ 0 & 2 & 10 \\ 0 & 0 & 36 \end{pmatrix} \to \begin{pmatrix} 2 & 0 & 22 \\ 0 & 2 & 10 \\ 0 & 0 & 36 \end{pmatrix} . $$
The second step is $R_3 - 5R_2$. The third changes the sign of $R_2$ and reduces $4$ above the new pivot $2$ with $R_1 - 2R_2$. The last reduces the entries above $36$: $-14 = (-1) \cdot 36 + 22$, so $R_1 + R_3$, and $10$ is already in $[0, 36)$. The product of the pivots is $2 \cdot 2 \cdot 36 = 144 = \det A$.
:::

## The algorithm

::: algorithm alg:pidm-hermite (The Hermite normal form)
Input: an $m \times n$ integer matrix $A$. Output: $H$ in Hermite normal form and an invertible $U$ with $H = UA$, and the rank $r$.

1. $H \gets A$, $U \gets I_m$, $r \gets 0$
2. for $j = 1, 2, \dots, n$ while $r < m$
3. | repeat: among the rows $i > r$ with $h_{ij} \neq 0$, move one with the least $|h_{ij}|$ to row $r + 1$, and subtract $\operatorname{quo}(h_{ij}, h_{r+1, j})$ times row $r + 1$ from each row $i > r + 1$, until $h_{ij} = 0$ for all $i > r + 1$
4. | if $h_{r+1, j} = 0$, go to the next $j$
5. | if $h_{r+1, j} < 0$, change the sign of row $r + 1$
6. | for $k = 1, \dots, r$: subtract $\lfloor h_{kj} / h_{r+1, j} \rfloor$ times row $r + 1$ from row $k$
7. | $r \gets r + 1$
8. return $H$, $U$, $r$

Each move on $H$ is made on $U$ too. Every number that the algorithm writes is an entry of a product of invertible integer matrices with $A$, but these entries can grow fast for large matrices.
:::

The steps 5 to 7 in `examples/A6/pidwork`, which keeps $U$ next to $H$:

```go file=examples/A6/pidwork/pidwork.go region=hermite
if h[r][j].Sign() < 0 { // make the pivot positive
    for k := range h[r] {
        h[r][k].Neg(h[r][k])
    }
    for k := range u[r] {
        u[r][k].Neg(u[r][k])
    }
}
for i := 0; i < r; i++ {
    q := new(big.Int).Div(h[i][j], h[r][j]) // floor, as h[r][j] > 0
    subRow(h, i, r, q)
    subRow(u, i, r, q)
}
r++
```

The function `Div` of `math/big` rounds toward $-\infty$ when the divisor is positive, which is the floor of step 6. The tests run the function on $300$ random matrices, check $H = UA$, $\det U = \pm 1$ and the conditions of @def:pidm-hermite-form, and check part 2 of the theorem: for a random invertible $V$, the matrices $A$ and $VA$ give the same $H$.

## Sublattices of the plane

A subgroup $\Lambda \subseteq \mathbb{Z}^2$ of finite index $n$ has rank $2$. Its Hermite normal form has two nonzero rows, and by the staircase it is
$$ \begin{pmatrix} a & b \\ 0 & d \end{pmatrix}, \qquad a, d > 0, \quad 0 \leq b < d , $$
with $ad = n$, since the index is the absolute value of the determinant (@prop:fab-index-det). By @thm:pidm-hermite each $\Lambda$ has exactly one such basis. This is the list of @prop:snf-sublattice-count, so A4 had already written the Hermite normal form in the plane, and its count $\sigma(n) = \sum_{d \mid n} d$ is the number of these matrices. @fig:pidm-hermite shows a subgroup with two of its bases, and @fig:pidm-sublattices the seven lattices of index $4$ of @ex:snf-index-four.

::: figure fig:pidm-hermite {fig=a6-pidm-hermite width=0.9}
The subgroup $\Lambda \subseteq \mathbb{Z}^2$ of index $8$ spanned by $(3, 1)$ and $(1, 3)$. Left: the cell of this basis. Right: the cell of its Hermite basis $(1, 3)$, $(0, 8)$, the only basis of the form $(a, b)$, $(0, d)$ with $0 \leq b < d$. Both cells have area $8$, and $\Lambda$ is the set of $(x, y)$ with $y \equiv 3x \pmod 8$.
:::

::: figure fig:pidm-sublattices {fig=a6-pidm-sublattices width=0.95}
The seven subgroups of index $4$ in $\mathbb{Z}^2$, each with its Hermite basis $(a, b)$, $(0, d)$ and its quotient. Six quotients are $\mathbb{Z}/4$; the subgroup $2\mathbb{Z}^2$ in the middle has quotient $\mathbb{Z}/2 \oplus \mathbb{Z}/2$.
:::

In $\mathbb{Z}^3$ the same count works with upper triangular matrices. @exr:pidm-hermite-count counts the subgroups of index $p$.

## Linear systems over the integers

The Smith normal form solves linear equations in integers. Let $R$ be a principal ideal domain, $A$ an $m \times n$ matrix over $R$ and $b \in R^m$. We look for all $x \in R^n$ with $Ax = b$.

::: theorem thm:pidm-integer-systems (Linear systems over a principal ideal domain)
Let $D = PAQ$ be the Smith normal form of $A$, with nonzero diagonal entries $d_1, \dots, d_r$, and let $c = Pb$.

1. The system $Ax = b$ has a solution in $R^n$ exactly when $d_i \mid c_i$ for $i \leq r$ and $c_i = 0$ for $r < i \leq m$.
2. In that case the solutions are
$$ x = Q y, \qquad y = (c_1/d_1, \dots, c_r/d_r, t_{r+1}, \dots, t_n), \qquad t_{r+1}, \dots, t_n \in R \text{ arbitrary} , $$ {#eq:pidm-solutions}
so they form $x_0 + Rq_{r+1} + \dots + Rq_n$, where $x_0 = Q(c_1/d_1, \dots, c_r/d_r, 0, \dots, 0)$ and $q_{r+1}, \dots, q_n$ are the last $n - r$ columns of $Q$.
3. These columns form a basis of the module $\{x \in R^n : Ax = 0\}$.
:::

::: proof
Since $Q$ is invertible over $R$, the map $y \mapsto Qy$ is a bijection of $R^n$ onto itself. Since $P$ is invertible, $Ax = b$ holds exactly when $PAx = Pb$. So $x = Qy$ solves $Ax = b$ exactly when $Dy = c$. Row $i$ of $Dy = c$ says $d_i y_i = c_i$ for $i \leq r$ and $0 = c_i$ for $i > r$. These equations have a solution exactly under the conditions of part 1, since $R$ is a domain, and then $y_i = c_i / d_i$ for $i \leq r$ while $y_{r+1}, \dots, y_n$ are free. This is part 2. For part 3 take $b = 0$, so $c = 0$: the solutions are the $Qy$ with $y = (0, \dots, 0, t_{r+1}, \dots, t_n)$, that is, the combinations $\sum t_k q_k$. The $q_k$ are linearly independent, since they are columns of the invertible matrix $Q$.
:::

For a square $A$ with $\det A \neq 0$ the theorem gives the test of @exr:fab-smith-1861 in A3.

::: example ex:pidm-system (A system of two equations in three unknowns)
Solve $2x_1 + 4x_2 + 6x_3 = b_1$, $4x_1 + 6x_2 + 8x_3 = b_2$ in integers. The moves $C_2 - 2C_1$, $C_3 - 3C_1$, $R_2 - 2R_1$, $C_3 - 2C_2$ and $-R_2$ give
$$ PAQ = \begin{pmatrix} 2 & 0 & 0 \\ 0 & 2 & 0 \end{pmatrix}, \qquad P = \begin{pmatrix} 1 & 0 \\ 2 & -1 \end{pmatrix}, \qquad Q = \begin{pmatrix} 1 & -2 & 1 \\ 0 & 1 & -2 \\ 0 & 0 & 1 \end{pmatrix} . $$
Here $c = Pb = (b_1, 2b_1 - b_2)$. By part 1 there is a solution exactly when $b_1$ and $2b_1 - b_2$ are even, that is, when $b_1$ and $b_2$ are both even. For $b = (4, 2)$, $c = (4, 6)$ and $y = (2, 3, t)$, so
$$ x = Q y = (-4, 3, 0) + t\,(1, -2, 1), \qquad t \in \mathbb{Z} . $$
Over $\mathbb{Q}$ the system has a solution for every $b$, since $A$ has rank $2$. Over $\mathbb{Z}$ the right side $b = (1, 0)$ has none, as $2x_1 + 4x_2 + 6x_3$ is even.
:::

::: algorithm alg:pidm-solve (Integer solutions of a linear system)
Input: an $m \times n$ integer matrix $A$ and $b \in \mathbb{Z}^m$. Output: "no solution", or $x_0$ and a basis $q_{r+1}, \dots, q_n$ of the solutions of $Ax = 0$, as in @eq:pidm-solutions.

1. compute $D = PAQ$ with @alg:snf-smith, and its rank $r$
2. $c \gets Pb$
3. for $i = 1, \dots, m$: if $i > r$ and $c_i \neq 0$, or $i \leq r$ and $d_i \nmid c_i$, return "no solution"
4. $y \gets (c_1/d_1, \dots, c_r/d_r, 0, \dots, 0)$
5. return $x_0 = Qy$ and the columns $r + 1, \dots, n$ of $Q$
:::

Step 3 in `examples/A6/pidwork`, with the Smith normal form of `examples/A4/smith`:

```go file=examples/A6/pidwork/pidwork.go region=solve
for i := range c {
    if i >= s.Rank {
        if c[i].Sign() != 0 {
            return Solution{}, ErrNoSolution // the row 0 = c_i
        }
        continue
    }
    q, r := new(big.Int).QuoRem(c[i], s.D[i][i], new(big.Int))
    if r.Sign() != 0 {
        return Solution{}, ErrNoSolution // d_i does not divide c_i
    }
    y[i] = q
}
```

The tests check @ex:pidm-system with the matrices $P$ and $Q$ found by hand. On a few more systems they check that $x_0$ solves the system and that $A$ kills each vector of the kernel basis, and on $200$ random systems of size $2 \times 2$ with nonzero determinant they compare the answer with a search for solutions in a box.

::: check chk:pidm-hermite
1. Find the Hermite normal form of $\begin{pmatrix} 4 & 6 \\ 6 & 4 \end{pmatrix}$.
2. Do the rows $(1, 2), (3, 4)$ and the rows $(1, 0), (0, 2)$ span the same subgroup of $\mathbb{Z}^2$?
3. Find all integer solutions of $4x + 6y = 10$.
:::
