---
title: Partial, rook and complete pivoting
---

C1 defined two pivoting strategies (@sec:dls-pivoting). Partial pivoting searches one column at each step, about $n^{2}/2$ comparisons in all, and its growth factor $\rho_n$ can reach $2^{n - 1}$ (@prop:dls-growth-bound). [[complete-pivoting|Complete pivoting]] searches the whole active block, about $n^{3}/3$ comparisons, and Wilkinson's bound
$$ \rho_n \le f(n) = n^{1/2} \bigl( 2 \cdot 3^{1/2} \cdot 4^{1/3} \cdots n^{1/(n - 1)} \bigr)^{1/2} $$ {#eq:luc-complete-bound}
limits its growth [@wilkinson1961]. The bound gives $f(10) = 19.3$, $f(100) = 3570$ and $f(1000) = 8.65 \cdot 10^{6}$. This section adds a strategy between the two and compares all three.

## Rook pivoting

::: definition def:luc-rook (Rook pivoting)
At step $k$ of elimination, **rook pivoting** takes as the pivot an entry of the active block that is largest in absolute value in its row and also in its column of the block. It finds one by a search that alternates between columns and rows. Start with column $k$ and its largest entry. Then take the largest entry in the row of that entry, then the largest in the column of the new entry. Go on in this way until an entry is largest in both its row and its column. Rows and columns are exchanged to bring the pivot to position $(k, k)$. So the result is $PAQ = LU$ as for complete pivoting.
:::

The name comes from chess: the search moves like a rook, along a row or a column at a time. The entry with which the search stops need not be the largest of the block, but it is the largest in its row and in its column. So the multipliers in its column satisfy $\lvert l_{ik} \rvert \le 1$, as for partial pivoting, and the ratios $u_{kj}/u_{kk}$ in its row also have size at most 1.

The search stops, and its cost is bounded. Each move goes to an entry strictly larger than the last one. So the search never returns to a row or a column that it has scanned, because the largest entry of that row or column is smaller than the current one. So at step $k$ it scans at most the $n - k + 1$ rows and $n - k + 1$ columns of the block, and the worst case is about $\frac{2}{3} n^{3}$ comparisons in all. This is the order of complete pivoting. In practice the search stops after a few scans. The function `Factor` counts them:

```go file=examples/C3/lu/lu.go region=rook
for i := k + 1; i < n; i++ { // the largest entry of column k
    if math.Abs(F.At(i, k)) > math.Abs(F.At(r, k)) {
        r = i
    }
}
for {
    scans++
    c2 := c // the largest entry of row r
    for j := k; j < n; j++ {
        if math.Abs(F.At(r, j)) > math.Abs(F.At(r, c2)) {
            c2 = j
        }
    }
    if c2 == c {
        return r, c, scans // the largest in its row and in its column
    }
    c = c2
    scans++
    r2 := r // the largest entry of column c
    for i := k; i < n; i++ {
        if math.Abs(F.At(i, c)) > math.Abs(F.At(r2, c)) {
            r2 = i
        }
    }
    if r2 == r {
        return r, c, scans
    }
    r = r2
}
```

The test `TestRandomGrowth` factors random matrices with independent standard normal entries. On average rook pivoting scans 2.53 rows and columns per step for $n = 10$, 2.86 for $n = 50$, 3.02 for $n = 100$ and 3.14 for $n = 200$. Partial pivoting scans one column per step, and rook pivoting always scans at least the column and one row. So rook pivoting costs about three times the comparisons of partial pivoting. Its search stays within one row and one column at a time, which suits blocked algorithms better than a search of the whole block.

On Wilkinson's matrix, rook pivoting stops the growth. At step 1 every entry of column 1 has size 1, and the row search finds no larger entry, so the pivot is $w_{11}$. At step 2 the last column holds the entries of size 2 that step 1 created, so the row search moves the pivot there. From then on the doubling stops, and @fig:luc-growth-wilkinson shows the growth 2 for every $n$, as for complete pivoting.

For rook pivoting the worst case lies between the two others. The bound $\rho_n \le 1.5 \, n^{\frac{3}{4} \ln n}$ was proved in 1997 [@foster1997]. It grows a little faster than Wilkinson's bound @eq:luc-complete-bound, but much more slowly than $2^{n - 1}$.

## Growth in practice

::: proposition prop:luc-growth-order (Growth of the three strategies)
For every matrix and every $k$, the multipliers of all three strategies satisfy $\lvert l_{ik} \rvert \le 1$, so the active block at most doubles its largest entry at each step and $\rho_n \le 2^{n - 1}$. Complete pivoting satisfies @eq:luc-complete-bound, and rook pivoting satisfies $\rho_n \le 1.5 \, n^{\frac{3}{4} \ln n}$.
:::

::: proof
The first statement holds because each pivot is largest in its column of the active block, and the proof of @prop:dls-growth-bound uses only this. The bound for complete pivoting is Wilkinson's [@wilkinson1961]: it writes each pivot as a ratio of determinants of the remaining blocks and bounds the determinants by Hadamard's inequality. C1 asks for this proof in its exercises. The bound for rook pivoting uses the same idea with the weaker property of the rook pivot, and we refer to the paper [@foster1997].
:::

The bounds say little about the matrices of practice. @fig:luc-growth-random shows the mean growth factor of random matrices for the three strategies. Every strategy stays far below its bound, and the order is the same at every $n$: partial pivoting grows most, complete pivoting least, and rook pivoting lies between.

::: figure fig:luc-growth-random {fig=c3-luc-growth-random width=0.9}
The mean growth factor of elimination on random matrices with independent standard normal entries, for $n$ from 10 to 500, on scales of powers of ten. Partial pivoting (accent dots) grows from 1.49 to 12.1, rook pivoting (grey circles) from 1.17 to 6.88, and complete pivoting (black dots) from 1.07 to 4.84. The fitted lines have the slopes 0.55, 0.46 and 0.39.
:::

On scales of powers of ten the means lie near straight lines, so the growth behaves like a power $n^{\alpha}$, with $\alpha \approx 0.55$ for partial, $0.46$ for rook and $0.39$ for complete pivoting over this range. L. N. Trefethen and R. S. Schreiber measured larger matrices and found the rates of about $n^{2/3}$ for partial and $n^{1/2}$ for complete pivoting [@trefethenschreiber1990]. These rates are observations, not theorems. The test `TestRandomGrowth` finds the same order of the three strategies with its own random matrices, for example the means 5.5, 3.25 and 2.29 at $n = 100$.

For a dense system the choice is therefore partial pivoting, with its small search and its small growth in practice. Rook pivoting is the choice when a guarantee is needed at a small cost, and LAPACK uses a form of it for symmetric indefinite matrices (@sec:luc-symmetric). Complete pivoting is the choice when the factorization must also reveal the rank, a use that Chapter 4 takes up with QR.

::: check chk:luc-pivoting
1. Compute the growth factors of $\begin{pmatrix} 1 & 2 \\ 2 & 1 \end{pmatrix}$ under partial and under complete pivoting.
2. On the matrix $\begin{pmatrix} 1 & 3 \\ 2 & 1 \end{pmatrix}$, which entry does rook pivoting take as the first pivot, and after how many scans?
3. Evaluate $f(3)$ of @eq:luc-complete-bound.
:::
