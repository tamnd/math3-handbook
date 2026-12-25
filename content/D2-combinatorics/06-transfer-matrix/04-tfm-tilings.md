---
title: Domino tilings
---

The opening of the chapter asked for the tilings of a strip by dominoes. This section answers it for strips of height 2 and 3 by hand, and for any height $m$ by a transfer matrix of size $2^m$. The section ends with the formula of Kasteleyn, Temperley and Fisher for the board of any size, which we state without proof.

## Tilings and the states of a cut

::: definition def:tfm-domino-tiling (Domino tiling)
A domino is a rectangle of $1 \times 2$ or $2 \times 1$ unit squares. A **domino tiling** of a board of $m$ rows and $n$ columns of unit squares is a set of dominoes that covers each square of the board once. Each domino lies on two squares of the board that share a side.
:::

::: lean def:tfm-domino-tiling
:::

A tiling is a [[perfect-matching|perfect matching]] of the grid graph whose vertices are the squares, as in the exercises of D1 on matchings. A board with $mn$ odd has no tiling, since each domino covers two squares.

Number the rows $0, 1, \dots, m - 1$ and the columns $1, \dots, n$. Cut the board along the line between the columns $j$ and $j + 1$. A domino that lies flat may cross the cut, and the state of the cut is the set of rows in which a domino crosses it. We write a state as a word of $m$ bits, or as the number whose binary digits they are, with row $r$ as the bit of $2^r$. The cut before the first column and the cut after the last column have the state 0, since no domino leaves the board.

The tiling of column $j + 1$ depends only on the state $s$ of the cut before it. The rows in $s$ are covered from the left. Each other square of the column is covered by an upright domino with the square below it, or by a flat domino that crosses into the next column. Make a graph on the states with an edge $s \to t$ for each way to fill one column from the state $s$ so that the flat dominoes leaving it are in the rows of $t$. Then the tilings of the board are the walks of length $n$ from the state 0 to the state 0.

::: proposition prop:tfm-domino-2n (Tilings of a 2 by n strip) {lean="none: this library has only the powers of the transfer matrix, not the number of the tilings"}
The number of domino tilings of a $2 \times n$ strip is the Fibonacci number $F_{n+1}$.
:::

::: proof
From the state 0 a column is one upright domino, back to the state 0, or two flat dominoes, to the state 3. From the state 3 the column is full, and the next state is 0. The states 1 and 2 cannot be reached from 0. So the transfer matrix on the states 0 and 3 is the Fibonacci matrix of @sec:tfm-walks, and the entry $(0, 0)$ of its $n$-th power is $F_{n+1}$, by the inverse we found there.
:::

This is the count $d_n$ of @exr:rec-domino-strip, now found as walks.

## The strip of height 3

For $m = 3$ there are eight states. From the state 0 a column can be filled in three ways. Three flat dominoes lead to the state 7. An upright domino in the rows 0 and 1 and a flat one in row 2 lead to the state 4. A flat domino in row 0 and an upright one below it lead to the state 1. From 7 the column is full and the next state is 0. From 1 the rows 1 and 2 are free, and they take one upright domino, to 0, or two flat ones, to 6. From 6 only row 0 is free, and it takes a flat domino, to 1. The states 4 and 3 mirror 1 and 6. @fig:tfm-domino-states draws the graph.

::: figure fig:tfm-domino-states {fig=d2-tfm-domino-states width=0.95}
The six states of the cuts of a $3 \times n$ strip that can be reached from the state 0, and the ten edges between them. Each state is a column with the rows covered from the left coloured. A tiling of the $3 \times n$ strip is a closed walk of length $n$ at the state 0.
:::

The states 2 and 5 never appear, since from 2 the free rows 0 and 2 are not adjacent and both need flat dominoes, which gives 5, and from 5 the next state is 2.

::: proposition prop:tfm-domino-3n (Tilings of a 3 by n strip) {lean="none: needs a transfer matrix for the `3 × n` strip, long"}
Let $t_n$ be the number of domino tilings of a $3 \times n$ strip. Then
$$ \sum_{n \ge 0} t_n x^n = \frac{1 - x^2}{1 - 4x^2 + x^4} , $$ {#eq:tfm-domino-3n}
so $t_n = 0$ for odd $n$, and $t_n = 4 t_{n-2} - t_{n-4}$ for even $n \ge 4$, with $t_0 = 1$ and $t_2 = 3$.
:::

::: proof
Let $T(x)$ be the generating function of the walks from 0 to 0, and $U(x)$ that of the walks from 1 to 0. By the mirror, $U(x)$ also counts the walks from 4 to 0. A walk from 0 to 0 of length at least 1 starts with $0 \to 7 \to 0$, or with the step to 1, or with the step to 4. A walk from 1 to 0 starts with the step $1 \to 0$, or with $1 \to 6 \to 1$. So
$$ T = 1 + x^2 T + 2x U , \qquad U = x T + x^2 U . $$
The second equation gives $U = xT/(1 - x^2)$. Put it in the first and multiply by $1 - x^2$:
$$ T \bigl( (1 - x^2)^2 - 2x^2 \bigr) = 1 - x^2 , $$
and $(1 - x^2)^2 - 2x^2 = 1 - 4x^2 + x^4$. The recurrence is the denominator read as in @thm:gf-rational.
:::

The full matrix of the eight states gives $\det(I - xA) = (1 - 4x^2 + x^4)(1 - x^2)^2$, and the extra factor cancels, as in the words with odd runs. The roots of $y^2 - 4y + 1$ are $2 \pm \sqrt 3$, so $t_{2k}$ grows like $(2 + \sqrt 3)^k$, and you will find the exact formula in @exr:tfm-domino-three-formula.

## Boards of any height

For a board of height $m$ the transfer matrix $T_m$ has size $2^m$. Its row for the state $s$ is found by filling the column from the top. At each free row $r$ we either put a flat domino, which adds $r$ to the next state, or an upright domino on the rows $r$ and $r + 1$, if row $r + 1$ is free too.

::: algorithm alg:tfm-domino (The transfer matrix of domino tilings)
1. input: the height $m$; output: the $2^m \times 2^m$ matrix $T_m$
2. for each state $s = 0, 1, \dots, 2^m - 1$: call $\mathrm{fill}(s, 0, 0)$
3. $\mathrm{fill}(s, r, t)$:
4. | if $r = m$: add 1 to the entry $(s, t)$ and return
5. | if row $r$ is in $s$: $\mathrm{fill}(s, r + 1, t)$ and return
6. | $\mathrm{fill}(s, r + 1, t \cup \{r\})$
7. | if $r + 1 < m$ and row $r + 1$ is not in $s$: $\mathrm{fill}(s, r + 2, t)$
:::

The function `DominoMatrix` of `examples/D2/transfer` follows the steps, with the states as bit masks:

```go file=examples/D2/transfer/transfer.go region=domino
var fill func(r, next int)
fill = func(r, next int) {
    switch {
    case r == m:
        T[s][next]++
    case s&(1<<r) != 0: // covered from the left
        fill(r+1, next)
    default:
        // a horizontal domino reaches into the next column
        fill(r+1, next|1<<r)
        // a vertical domino covers the rows r and r + 1
        if r+1 < m && s&(1<<(r+1)) == 0 {
            fill(r+2, next)
        }
    }
}
fill(0, 0)
```

The function `Domino(m, n)` multiplies the vector of the state 0 by $T_m$ $n$ times and reads the entry of the state 0, which takes about $4^m n$ operations. For the chessboard it gives $\texttt{Domino}(8, 8) = 12\,988\,816$. The tests check that $T_3$ gives the numbers of @prop:tfm-domino-3n, and that `DetIMinusXA` of $T_3$ is the polynomial above.

For a fixed height $m$ the generating function of the tilings of the $m \times n$ boards is rational, by @thm:tfm-transfer, with a denominator of degree at most $2^m$. The degree grows fast with $m$, and for the square $n \times n$ boards the transfer matrix gives no closed form. Kasteleyn, and Temperley and Fisher, found one in 1961 by a different method, which writes the count as a determinant of a signed matrix of the grid graph.

::: theorem thm:tfm-kasteleyn (Kasteleyn, Temperley and Fisher) {lean="none: Kasteleyn matrices and their eigenvalues, long"}
The number of domino tilings of a board of $m$ rows and $n$ columns is
$$ \prod_{j=1}^{\lceil m/2 \rceil} \prod_{k=1}^{\lceil n/2 \rceil} \Bigl( 4 \cos^2 \frac{j \pi}{m + 1} + 4 \cos^2 \frac{k \pi}{n + 1} \Bigr) . $$ {#eq:tfm-kasteleyn}
:::

We do not prove the theorem. When $m$ and $n$ are both odd, the factor with $j = (m + 1)/2$ and $k = (n + 1)/2$ is 0, as it must be. For $m = n = 2$ the product is the single factor $4 \cdot \tfrac14 + 4 \cdot \tfrac14 = 2$. For $m = n = 8$ it is $12\,988\,816$, the count of the transfer matrix, and @fig:tfm-kasteleyn draws one of these tilings. The tests of `examples/D2/transfer` compare @eq:tfm-kasteleyn with `Domino` for all $m, n \le 8$.

::: figure fig:tfm-kasteleyn {fig=d2-tfm-kasteleyn width=0.55}
One of the 12,988,816 domino tilings of the $8 \times 8$ board. The flat dominoes are coloured in one colour and the upright ones in another.
:::

::: check chk:tfm-tilings
1. Draw the 3 tilings of the $3 \times 2$ strip, and give the walk of states for each.
2. Use @prop:tfm-domino-3n to find $t_8$ and $t_{10}$.
3. Evaluate @eq:tfm-kasteleyn for $m = 2$ and $n = 3$, and compare with @prop:tfm-domino-2n.
:::
