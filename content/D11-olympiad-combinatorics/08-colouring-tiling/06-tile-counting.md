---
title: Counting tilings
---

The earlier sections asked whether a board can be tiled. This section asks how many tilings it has. Let $T(m, n)$ be the number of domino tilings of the $m \times n$ board, with $T(m, 0) = 1$ for the empty board.

## Two rows

Look at the left end of a tiling of the $2 \times n$ board, as in @fig:tile-two-by-n. Either a vertical domino covers the column 0, and the rest is a tiling of a $2 \times (n - 1)$ board, or a horizontal domino covers the cell $(0, 0)$. In the second case the cell $(0, 1)$ above it must hold a horizontal domino too, and the rest is a tiling of a $2 \times (n - 2)$ board. So
$$ T(2, n) = T(2, n - 1) + T(2, n - 2) \quad (n \ge 2), $$
with $T(2, 0) = T(2, 1) = 1$. These are the [[fibonacci-number|Fibonacci numbers]], shifted by one: $T(2, n) = F_{n+1}$. This is @exr:rec-domino-strip of D1 Chapter 6.

::: figure fig:tile-two-by-n {fig=d11-tile-two-by-n}
All domino tilings of the $2 \times n$ board for $n = 1$ to 5. The shaded tilings start with a vertical domino, and there are $T(2, n - 1)$ of them. The others start with two horizontal dominoes, and there are $T(2, n - 2)$ of them. The counts are 1, 2, 3, 5 and 8.
:::

## Three rows

The $3 \times n$ board has $3n$ cells, so $T(3, n) = 0$ for odd $n$. For even $n$ the left end has more cases, and one of them leaves a board that is not a rectangle. So we count two kinds of boards at once. Let $f(n) = T(3, n)$, and let $g(n)$ be the number of domino tilings of the $3 \times n$ board less its top left cell $(0, 2)$.

::: proposition prop:tile-three-by-n (Three rows) {lean="none: this library has only the step from the two recurrences to the formula and the values, not the recurrences for the numbers of tilings"}
For $n \ge 2$, $f(n) = f(n - 2) + 2 g(n - 1)$, and for $n \ge 3$, $g(n) = f(n - 1) + g(n - 2)$, with $f(0) = 1$, $f(1) = 0$, $g(1) = 1$ and $g(2) = 0$. So
$$ T(3, n) = 4 \, T(3, n - 2) - T(3, n - 4) \quad (n \ge 4), $$
and $T(3, 0), T(3, 2), T(3, 4), \dots$ are $1, 3, 11, 41, 153, 571, 2131, \dots$
:::

::: proof
Look at the column 0 of the full board, as on the left of @fig:tile-three-by-n. If three horizontal dominoes cover it, they also cover the column 1, and a full board of $n - 2$ columns remains. Otherwise a vertical domino covers two cells of the column 0, either the rows 0 and 1 or the rows 1 and 2. The third cell holds a horizontal domino, and the rest is a board of $n - 1$ columns less a corner cell, at the top or at the bottom. A reflection in the middle row turns the bottom corner into the top corner, so both cases have $g(n - 1)$ tilings. This gives the first recurrence.

Now take the board less its top left cell, as on the right of @fig:tile-three-by-n. The column 0 has two cells, in the rows 0 and 1. Either one vertical domino covers them, and a full board of $n - 1$ columns remains, or two horizontal dominoes cover them and also the rows 0 and 1 of the column 1. Then the cell $(1, 2)$ can only hold a horizontal domino with $(2, 2)$, and a board of $n - 2$ columns less its top left cell remains. This gives the second recurrence. The start values come from the small boards: the $3 \times 1$ board less a cell is one vertical domino, and the $3 \times 2$ board less a cell has 5 cells.

The first recurrence gives $2 g(n - 1) = f(n) - f(n - 2)$, and with $n - 2$ in place of $n$ also $2 g(n - 3) = f(n - 2) - f(n - 4)$. The second recurrence for $n - 1$ gives $2 g(n - 1) - 2 g(n - 3) = 2 f(n - 2)$. Substitute: $f(n) - 2 f(n - 2) + f(n - 4) = 2 f(n - 2)$, which is the recurrence for $T(3, n)$. The values follow from $f(0) = 1$ and $f(2) = 3$.
:::

::: figure fig:tile-three-by-n {fig=d11-tile-three-by-n}
The cases of @prop:tile-three-by-n. Left: the three ways to cover the left column of the full $3 \times n$ board, which leave $f(n - 2)$, $g(n - 1)$ and $g(n - 1)$ tilings. Right: the two ways to cover the left column of the board less its top left cell, which leave $f(n - 1)$ and $g(n - 2)$ tilings.
:::

The recurrence for $T(3, 2k)$ is a [[linear-recurrence|linear recurrence]] in $k$ with the characteristic polynomial $x^2 - 4x + 1$, whose roots are $2 \pm \sqrt3$. So $T(3, 2k)$ grows like a constant times $(2 + \sqrt3)^k$, and @exr:tile-three-closed finds the constant. Each extra pair of columns multiplies the number of tilings by about 3.73.

## A program for every board

For more rows the cases at the left end multiply, and a program can list them. Fill the board one column at a time, from left to right. When a column is done, some horizontal dominoes stick out into the next column. The set of rows in which they stick out is the profile, and it is all that the rest of the filling needs to know. Store a profile as an integer whose bit $r$ is 1 when the row $r$ is already covered.

::: algorithm alg:tile-count (Domino tilings column by column)
1. set $\mathrm{ways}[0] = 1$ and $\mathrm{ways}[p] = 0$ for every other profile $p$
2. for each of the $n$ columns, start a new table $\mathrm{next}$ of zeros
3. for each profile $p$ with $\mathrm{ways}[p] > 0$, cover the free cells of the column in every possible way by vertical dominoes and left halves of horizontal dominoes. For each way, let $q$ be the rows of the horizontal dominoes, and add $\mathrm{ways}[p]$ to $\mathrm{next}[q]$
4. replace $\mathrm{ways}$ by $\mathrm{next}$
5. return $\mathrm{ways}[0]$, the tilings in which nothing sticks out past the last column
:::

The program `examples/D11/tiling` carries out this algorithm. The function `Fill` lists the profiles $q$ that one column can leave when the profile $p$ comes in, and the main loop is

```go file=examples/D11/tiling/tiling.go region=count
ways := make([]int64, 1<<m)
ways[0] = 1
for col := 0; col < n; col++ {
    next := make([]int64, 1<<m)
    for p, w := range ways {
        if w == 0 {
            continue
        }
        for _, q := range Fill(m, p) {
            next[q] += w // fill this column from p, leaving q
        }
    }
    ways = next
}
return ways[0]
```

There are $2^m$ profiles, so the work is about $n \cdot 2^m$ times the number of ways to fill one column. The tests check the program against $T(2, n) = F_{n+1}$ for $n \le 40$ and against @prop:tile-three-by-n for $n \le 30$. They also check $T(m, n) = T(n, m)$ and the formula below for all $m \le 8$ and $n \le 10$. The table $\mathrm{ways}$ goes from one column to the next by a linear map, and the matrix of this map is a transfer matrix, which D2 studies.

## The formula of Kasteleyn, Temperley and Fisher

In 1961 P. W. Kasteleyn [@kasteleyn1961], and independently H. N. V. Temperley and M. E. Fisher [@temperley1961], found a closed formula for every board. Both worked on dimers, molecules that cover two neighbouring sites of a crystal, which is the physics name for dominoes. The formula is
$$ T(m, n) = \prod_{j=1}^{\lceil m/2 \rceil} \prod_{k=1}^{\lceil n/2 \rceil} \left( 4 \cos^2 \frac{\pi j}{m + 1} + 4 \cos^2 \frac{\pi k}{n + 1} \right). $$ {#eq:tile-kasteleyn}
Each factor is a real number, and the product is an integer, although no single factor needs to be one. For the chessboard it gives $T(8, 8) = 12{,}988{,}816$, and the program of this section finds the same number. The proofs write $T(m, n)$ as a determinant, a method beyond this chapter. For $m = 2$ the formula gives a product form of the Fibonacci numbers, and @exr:tile-kasteleyn-two checks it for small $n$.

::: check chk:tile-counting
1. Find $T(2, 7)$ and $T(3, 8)$ from the recurrences.
2. List the profiles that one column of height 3 can leave when the profile $\{1\}$ comes in, that is, when the middle row is already covered.
3. Evaluate @eq:tile-kasteleyn for $m = n = 2$.
:::
