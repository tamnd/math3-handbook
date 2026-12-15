---
title: How long it takes
---

A monovariant that proves a process stops often tells us more: how many steps it can take. If $f$ takes integer values, lies between $m$ and $M$, and falls by at least 1 at each step, then no run has more than $M - m$ steps. The pentagon stops within $f/(2S)$ steps (@prop:mono-pentagon), and the sign process within $(A - T_0)/2$ moves (@prop:mono-signs). These bounds are often far from the truth, but some monovariants count the steps exactly.

## Sorting by swaps

Put the numbers $1, \dots, n$ in a row in some order $p$. A move picks two neighbours that are in the wrong order, the larger one on the left, and swaps them. The process stops when the row is sorted.

Recall from Chapter 2 the inversions of $p$: the pairs of places $i < j$ with $p_i > p_j$, counted by $\operatorname{inv}(p)$. A swap of two neighbours in the wrong order removes the inversion that these two form, and it does not change the order of any other pair. So every move lowers $\operatorname{inv}$ by exactly 1. The row is sorted when $\operatorname{inv} = 0$, so every run takes exactly $\operatorname{inv}(p)$ moves, whatever moves we choose. The most is $\binom{n}{2}$, for the row $n, n - 1, \dots, 1$, where every pair is an inversion.

Here the monovariant falls by exactly 1 and the process stops exactly at 0, so the monovariant is the number of steps. In general we are not so lucky, and the number of steps needs its own argument.

## The coins of IMO 2019

::: example ex:mono-bath (IMO 2019, Problem 5)
Harry has $n$ coins in a row from left to right, each showing heads H or tails T. If exactly $k > 0$ coins show H, he turns over the $k$-th coin from the left. If all coins show T, he stops. For example, with $n = 3$ the start THT gives THT, HHT, HTT, TTT, which is three steps. Let $L(C)$ be the number of steps from the start $C$. Show that $L(C)$ is finite for every $C$, and find the average of $L(C)$ over all $2^n$ starts.
:::

This was Problem 5 at the olympiad held in Bath [@imo2019], where it was called the Bank of Bath. The number of heads is no monovariant: a step turns one coin, and the number of heads goes up or down by 1. @fig:mono-bath-graph shows all eight starts for $n = 3$. The longest run, from THH, takes 6 steps.

::: figure fig:mono-bath-graph {fig=d11-mono-bath-graph}
The state graph of the coins for $n = 3$. Each configuration has one arrow, to the next one, and the arrows end at TTT. The configurations stand in columns by their number of steps $L$, from 0 to 6.
:::

The state graph is a tree with all arrows pointing to TTT. This proves that the process stops for $n = 3$. For general $n$ we look at the last coin.

## The last coin

Write a start of $n$ coins as $C'X$, where $C'$ is the first $n - 1$ coins and $X$ is the last coin. For a row $C'$, let $\overline{C'}$ be the row read from right to left with every coin turned over. For example, if $C' = \mathrm{HHT}$, then $\overline{C'} = \mathrm{HTT}$.

::: proposition prop:mono-bath (The coins of the Bank of Bath)
For every row $C'$ of $n - 1$ coins,
$$ L(C'\mathrm{T}) = L(C') , \qquad L(C'\mathrm{H}) = L(\overline{C'}) + n , $$
where $L(C')$ and $L(\overline{C'})$ are the numbers of steps for rows of $n - 1$ coins. So $L(C)$ is finite for every start $C$, and the average of $L(C)$ over the $2^n$ starts is $n(n + 1)/4$.
:::

::: proof
First let the last coin show T. While it does, at most $n - 1$ coins show H, so Harry never turns the $n$-th coin. The first $n - 1$ coins then follow the process for $n - 1$ coins, and the last coin stays T. So $L(C'\mathrm{T}) = L(C')$.

Now let the last coin show H, and let $h$ be the number of heads in $C'$. Harry turns coin $h + 1$, counted from the left. In $\overline{C'}$ there are $(n - 1) - h$ heads, so its process turns its coin number $(n - 1) - h$ from the left. Reading backwards, this is the coin number $h + 1$ of $C'$. So the step on $C'\mathrm{H}$ and the step on $\overline{C'}$ turn the same coin, read in the two directions. After the step, the last coin still shows H, and the first $n - 1$ coins are again the row $\overline{D}$, where $D$ is the row that the process makes from $\overline{C'}$ in one step. This goes on step by step as long as $h + 1 \le n - 1$, that is, as long as $C'$ is not all H, or $\overline{C'}$ is not all T.

So after $L(\overline{C'})$ steps, $\overline{C'}$ is all T, and Harry has the row $\mathrm{H}^n$ of $n$ heads. The next step turns coin $n$ and gives $\mathrm{H}^{n-1}\mathrm{T}$. By the first part, this row behaves like $\mathrm{H}^{n-1}$, and from $\mathrm{H}^m$ the process turns the coins $m, m - 1, \dots, 1$ in turn and takes $m$ steps. In all, $L(C'\mathrm{H}) = L(\overline{C'}) + 1 + (n - 1)$.

Finiteness follows by [[proof-by-induction|induction]] on $n$: for $n = 1$, $L(\mathrm{T}) = 0$ and $L(\mathrm{H}) = 1$, and the two formulas give $L$ for $n$ coins from $L$ for $n - 1$ coins.

For the average, let $E_n$ be the average of $L$ over the $2^n$ rows of $n$ coins. Half of the rows end in T and half in H. As $C'$ runs over all rows of $n - 1$ coins, so does $\overline{C'}$, since reversing and turning over is undone by doing it again. So the rows ending in T have average $E_{n-1}$, and the rows ending in H have average $E_{n-1} + n$. Then
$$ E_n = \tfrac12 E_{n-1} + \tfrac12 (E_{n-1} + n) = E_{n-1} + \frac{n}{2} . $$
With $E_0 = 0$, this gives $E_n = \frac12 (1 + 2 + \dots + n) = n(n + 1)/4$.
:::

For $n = 3$ the average is 3, and the values in @fig:mono-bath-graph, $0, 1, 2, 3, 3, 4, 5, 6$, add up to 24. For $n = 4$ the average is 5, and @fig:mono-bath-steps shows all sixteen values. The rows that end in H have the values of the rows of three coins, plus 4.

::: figure fig:mono-bath-steps {fig=d11-mono-bath-steps}
The number of steps $L(C)$ for each of the 16 starts with $n = 4$ coins, with the letters of each start written under its bar. The darker bars belong to the starts that end in H. The values add up to 80, and the dashed line marks the average 5. The longest run starts at TTHH and takes 10 steps.
:::

Where is the monovariant? Let $r$ be the number of coins showing T at the right end of the row, after the last H. While these $r$ coins show T, at most $n - r$ coins show H, so Harry never turns them. So $r$ never falls, and it is a monovariant. It does not rise at every step, and the proof above is what bounds the time between two rises: the induction is a monovariant argument with a measured wait at each level.

The program examples/D11/process checks the average for every $n$ up to 12. It keeps the number of heads $k$ as it goes, so each step costs one turn of a coin.

```go file=examples/D11/process/process.go region=coins
c = append([]bool(nil), c...)
k := 0 // the number of heads
for _, h := range c {
    if h {
        k++
    }
}
steps := 0
for k > 0 {
    c[k-1] = !c[k-1] // turn over the k-th coin
    if c[k-1] {
        k++
    } else {
        k--
    }
    steps++
}
return steps
```

The same recursion gives the longest run. The largest value of $L$ for $n$ coins is $n(n + 1)/2$, and one start reaches it, as @exr:mono-bath-max asks you to prove. For $n = 4$ it is TTHH, with 10 steps.

::: check chk:mono-how-long
1. Run the coin process from THH and from HTHT, and count the steps. Check the first answer with the formula $L(C'\mathrm{H}) = L(\overline{C'}) + n$.
2. Show that every row of the sorting process with $n = 4$ and $\operatorname{inv}(p) = 6$ is the row $4, 3, 2, 1$.
3. Use the formulas of @prop:mono-bath to find the average of $L$ for $n = 2$, and check it with the four starts.
:::
