---
title: Computing
---

## Borders of balls

Let $S$ be a finite list of generators that contains the inverse of each of its elements. The ball $B_n$ is the set of all products of at most $n$ elements of $S$. If $x$ has the length $n$, that is, if $x \in B_n \setminus B_{n-1}$, then $sx$ has a length of at most $n + 1$. So the multiplication by $s$ takes only elements of the length $n$ out of $B_n$.

::: algorithm alg:flr-ball-growth (Sizes and borders of balls)
*Input:* the product of $\Gamma$, the list $S$, and a radius $R$. *Output:* for $n \le R$ the number $\lvert B_n \rvert$, and $\lvert sB_n \setminus B_n \rvert$ for each $s \in S$.

1. Give the unit the length $0$. Do Steps 2 and 3 for $n = 0, \dots, R$.
2. The number of all elements with a length is $\lvert B_n \rvert$.
3. For each $x$ of the length $n$ and each $s \in S$ compute $y = sx$. If $y$ has no length yet, give it the length $n + 1$. If $y$ has the length $n + 1$ now, count one for $s$.
:::

```go file=examples/N16/groups/groups.go region=growth
// BallGrowth returns the number size[n] of the elements of the ball of
// radius n, for n from 0 to max, and the number out[n][i] of the x in this
// ball for which gens[i] times x is outside. The list gens must contain the
// inverse of each of its elements.
func BallGrowth[G comparable](one G, mul func(a, b G) G, gens []G, max int) (size []int, out [][]int) {
    length := map[G]int{one: 0}
    sphere := []G{one}
    for n := 0; n <= max; n++ {
        size = append(size, len(length))
        count := make([]int, len(gens))
        var next []G
        for _, x := range sphere {
            for i, g := range gens {
                y := mul(g, x)
                d, seen := length[y]
                if !seen {
                    length[y] = n + 1
                    next = append(next, y)
                }
                if !seen || d == n+1 {
                    count[i]++
                }
            }
        }
        out = append(out, count)
        sphere = next
    }
    return size, out
}
```

The share of the change is $2\lvert sB_n \setminus B_n \rvert / \lvert B_n \rvert$, since $sB_n$ and $B_n$ have the same size. @fig:flr-shares shows it for four groups. In $\mathbb{Z}^2$ the ball for the two unit vectors and their inverses has $2n^2 + 2n + 1$ points. For the lamplighter group take $t$, $t^{-1}$ and $a$. All three give the same number:

| Radius $n$ | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Points | $1$ | $4$ | $10$ | $22$ | $44$ | $84$ | $155$ |
| Share | $2$ | $1$ | $\frac45$ | $\frac8{11}$ | $\frac7{11}$ | $\frac{13}{21}$ | $\frac{18}{31}$ |

::: figure fig:flr-shares {fig=n16-flr-shares width=0.8}
The share of the ball that one step changes, against the radius, for four groups. For $\mathbb{Z}$ and $\mathbb{Z}^2$ it tends to $0$. For the free group it tends to $1$. The balls of the lamplighter group are not a Følner sequence, although the group is amenable.
:::

For the lamplighter group and the radius $12$ the share is $0.5073$. No finite table can tell us that an infinite group is amenable. Here the sets of @eq:flr-lamp-folner show it.

## A point of Ledrappier's system

::: algorithm alg:flr-ledrappier (A square of a point)
*Input:* $n$ bits for the bottom row, and $n - 1$ bits for the rest of the right column. *Output:* the only $n \times n$ square with these bits in which each small triangle has an even sum.

1. For $j = 1, \dots, n - 1$ compute the row $j$: put $x_{i,j} = x_{i,j-1} + x_{i+1,j-1}$ modulo $2$ for $i < n - 1$, and take $x_{n-1,j}$ from the input.
:::

```go file=examples/N16/groups/groups.go region=ledrappier
// Ledrappier returns the only square x[j][i] with 0 <= i, j < n of a point
// of Ledrappier's system that has the row bottom for j = 0 and the entries
// right[j-1] at the end of the rows j = 1, ..., n-1.
func Ledrappier(bottom, right []int) [][]int {
    n := len(bottom)
    x := [][]int{bottom}
    for j := 1; j < n; j++ {
        row := make([]int, n)
        for i := 0; i < n-1; i++ {
            row[i] = x[j-1][i] ^ x[j-1][i+1]
        }
        row[n-1] = right[j-1]
        x = append(x, row)
    }
    return x
}
```

If the input bits are independent and fair, then the square has the law that $\mu$ gives. For the bits of $x$ at the places $(i, 0)$ and $(n - 1, j)$ are independent and fair (@exr:flr-ledrappier-patterns). So we made @fig:flr-ledrappier. A test checks the triangles of the sides $1, 2, 4, \dots, 64$ in a square of side $65$.

::: check chk:flr-computing
1. Do the steps of the first algorithm by hand for the lamplighter group and $n \le 1$, and check the numbers $1$, $4$ and $10$ of the table.
2. Why does the first algorithm need the inverse of each generator in the list?
:::
