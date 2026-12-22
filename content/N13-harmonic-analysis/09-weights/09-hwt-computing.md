---
title: Computing
---

## The characteristic of a table

In this section the dimension is $1$. A program knows $w$ and $v = w^{-1/(p-1)}$ from their means over $n$ equal cells of an interval. For each interval that is a union of cells the means over the cells give the exact mean.

::: algorithm alg:hwt-characteristic (Characteristic of a table)
Input: the means $w_0, \dots, w_{n-1}$ of $w$ and $v_0, \dots, v_{n-1}$ of $v$ over $n$ equal cells, and $p > 1$.

1. For each first cell $i$ let the last cell $j$ run from $i$ to $n - 1$.
2. Keep the sums of $w_i, \dots, w_j$ and of $v_i, \dots, v_j$. Each step adds one number to each sum.
3. Divide the sums by $j - i + 1$, and compute (mean of $w$)(mean of $v)^{p-1}$. The result is the largest value.
:::

```go file=examples/N13/weights/weights.go region=characteristic
for i := range w {
    sumW, sumV := 0.0, 0.0
    for j := i; j < len(w); j++ {
        sumW += w[j]
        sumV += v[j]
        m := float64(j - i + 1)
        c := sumW / m * math.Pow(sumV/m, p-1)
        if c > best {
            best, from, to = c, i, j
        }
    }
}
return best, from, to
```

The cost is $O(n^2)$, for all $\frac12 n(n+1)$ intervals. The result is a lower bound for $[w]_{A_p}$, and it cannot fall when we divide each cell into equal parts. For $|x|^{1/2}$ on $[0, 1]$ the program finds $\frac43$, and on $[-1, 1]$ with $2000$ cells $1.500000$. The best interval there is $[-0.070, 0.975]$, and the quotient of the two parts is $0.0718$ as in @ex:hwt-half. For the jump weight with $t = 9$ it finds $\frac{100}{36} = 2.778$.

A finite table never shows that $w \in A_p$, because $[w]_{A_p}$ is a supremum over all sizes. For $|x|$ and $p = 2$ the mean of $\frac{1}{|x|}$ over the first cell is infinite. If the program uses the values at the midpoints in place of the means, it finds finite numbers, and these grow like $\log n$.

## A majorant in $A_1$

::: algorithm alg:hwt-algorithm (Rubio de Francia algorithm for a table)
Input: a table $h \ge 0$, a sublinear operator $S$ on tables with $\lVert Sh \rVert_2 \le B \lVert h \rVert_2$, and a number of terms $N$.

1. Start with $g = h$ and the term $h$.
2. Repeat $N$ times: replace the term by $\frac{1}{2B} S(\text{term})$, and add it to $g$.
:::

```go file=examples/N13/weights/weights.go region=algorithm
g := append([]float64(nil), h...)
term := h
for k := 1; k <= terms; k++ {
    term = s(term)
    for i := range term {
        term[i] /= 2 * b
        g[i] += term[i]
    }
}
return g
```

For $S$ we take the maximal function of the table: $(Mh)_i$ is the largest mean of $h$ over the blocks of cells that contain the cell $i$. A finite union of intervals is the union of some of them that cover each point at most twice. So the sum of $h$ over $\{Mh > \alpha\}$ is at least $\frac\alpha2$ times the number of cells in this set. As in the proof of @thm:hmx-dyadic this gives $\lVert Mh \rVert_2 \le 2 \cdot 2 \lVert h \rVert_2$, and we take $B = 4$. The terms decay at least like $8^{-k}$ times the largest value of $h$. So $N = 20$ terms give @lem:hwt-algorithm up to rounding.

For $20$ random tables with $256$ cells the test finds $h \le g$, $\lVert g \rVert_2 \le 1.2 \lVert h \rVert_2$ and $Mg \le 8g$. The last bound is almost reached at cells where $h = 0$ and $Mh$ is small.

## How the norms grow

For $w = |x|^a$ on the line, $p = 2$ and $|a| < 1$, the largest product of the means over dyadic intervals is that over $[0, 1)$, which is $\frac{1}{1 - a^2}$. The program computes lower bounds for the norm of $M_d$ on $L^2(w)$. It uses functions that are constant on the intervals $[2^{-j-1}, 2^{-j})$, $0 \le j < 1500$. It replaces $M_d$ by the linear operator that uses the best interval at each point, makes one step of the power method, and repeats this.

| $a$ | $0.5$ | $0.8$ | $0.9$ | $0.95$ | $-0.5$ | $-0.9$ | $-0.95$ |
|---|---|---|---|---|---|---|---|
| $\frac{1}{1 - a^2}$ | $1.333$ | $2.778$ | $5.263$ | $10.256$ | $1.333$ | $5.263$ | $10.256$ |
| norm of $M_d$ | $3.142$ | $7.463$ | $14.65$ | $28.91$ | $1.394$ | $2.351$ | $3.213$ |

These are the points of @fig:hwt-growth. For $a \to 1$ the norm is about $2.8$ times the characteristic, and @thm:hwt-buckley allows $4$ times for dyadic cubes. For $a \to -1$ the same characteristic gives a much smaller norm, which grows like the square root. So $[w]_{A_2}$ gives the best bound for the whole class $A_2$, but not for each weight.

For the Hilbert transform see @exr:hwt-compute-hilbert. There the norm for $a$ and for $-a$ is the same, by duality.

::: check chk:hwt-computing
1. Compute by hand the result of @alg:hwt-characteristic for $p = 2$ and the table $w = 1, 4$ with $v = \frac1w$ in each cell.
2. Why can the result of @alg:hwt-characteristic not fall when each cell is divided into equal parts?
3. In @alg:hwt-algorithm, what happens if $B$ is chosen much larger than the norm of $S$?
:::
