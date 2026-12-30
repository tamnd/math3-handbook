---
title: Computing
---

The filters of this chapter are infinite. But two of its tools are functions on natural numbers that a program can compute: the bookkeeping, and the almost disjoint family. The programs are in `examples/F9/martin`.

## A bookkeeping function on pairs of numbers

A task $(\beta, \gamma)$ appears at step $\beta$ and has the number $\gamma$ there. For $\kappa = \omega$ we can walk through the tasks along the sides of growing squares. The path for a number $m$ goes through all tasks with $\max(\beta, \gamma) = m$. It begins at $(0, m)$, goes to $(m, m)$, and from there to $(m, 0)$. Before it come the $m^2$ tasks of the smaller square.

::: algorithm alg:itma-bookkeeping (Bookkeeping on ω × ω)
Input: a turn $t \in \omega$. Output: the task $\pi(t) = (\beta, \gamma)$.

1. Let $m$ be the largest number with $m^2 \le t$, and let $j = t - m^2$. So $0 \le j \le 2m$.
2. If $j \le m$, give out $(j, m)$.
3. If $j > m$, give out $(m, 2m - j)$.
:::

*Why it is correct.* For fixed $m$ the values $j = 0, \dots, m$ give $(0, m), \dots, (m, m)$, and $j = m + 1, \dots, 2m$ give $(m, m - 1), \dots, (m, 0)$. So each task with $\max(\beta, \gamma) = m$ comes exactly once, and $\pi$ is a bijection from $\omega$ onto $\omega \times \omega$. The turn of $(\beta, \gamma)$ is
$$ t = \begin{cases} \gamma^2 + \beta & \text{if } \beta \le \gamma, \\ \beta^2 + 2 \beta - \gamma & \text{if } \beta > \gamma . \end{cases} $$ {#eq:itma-turn}
In both cases $\beta \le \beta^2 \le t$ or $\beta \le \gamma^2 + \beta = t$. So no task is treated before it appears, and $\pi$ has the two properties of @lem:itma-bookkeeping.

```go file=examples/F9/martin/martin.go region=task
// Task returns the task (beta, gamma) that is treated at turn t. The number t is at least 0.
func Task(t int) (beta, gamma int) {
    m := root(t)
    j := t - m*m
    if j <= m {
        return j, m
    }
    return m, 2*m - j
}

// Turn returns the turn at which the task (beta, gamma) is treated.
func Turn(beta, gamma int) int {
    if m := gamma; beta <= m {
        return m*m + beta
    }
    m := beta
    return m*m + 2*m - gamma
}
```

::: example ex:itma-turns (The first 25 turns)
The first turns treat $(0, 0)$, then $(0, 1), (1, 1), (1, 0)$, then $(0, 2), (1, 2), (2, 2), (2, 1), (2, 0)$. The table gives the turn of each task with $\beta, \gamma \le 4$.

| | $\gamma = 0$ | $1$ | $2$ | $3$ | $4$ |
|---|---:|---:|---:|---:|---:|
| $\beta = 0$ | 0 | 1 | 4 | 9 | 16 |
| $\beta = 1$ | 3 | 2 | 5 | 10 | 17 |
| $\beta = 2$ | 8 | 7 | 6 | 11 | 18 |
| $\beta = 3$ | 15 | 14 | 13 | 12 | 19 |
| $\beta = 4$ | 24 | 23 | 22 | 21 | 20 |

The task $(4, 0)$ appears at step $4$ and is treated at turn $24$. It waits $20$ steps. No other task of this square waits longer.
:::

## Branches as sets of numbers

In @lem:itma-branches the almost disjoint sets are subsets of the countable set $2^{<\omega}$. We number the nodes level by level: the root is $0$, and the node $a$ has the successors $2a + 1$ (for the entry $0$) and $2a + 2$ (for the entry $1$). Then a branch is a set of natural numbers:
$$ \begin{aligned} 00000\dots &: \ 0, 1, 3, 7, 15, 31, \dots \\ 11111\dots &: \ 0, 2, 6, 14, 30, 62, \dots \\ 01010\dots &: \ 0, 1, 4, 9, 20, 41, \dots \end{aligned} $$ {#eq:itma-branch-numbers}
The set $X$ of @ex:itma-ones is the set of the even numbers without $0$.

There are $16$ sequences of length $4$, so $120$ pairs of finite branches. If the first difference is at the place $k$, then the branches have $k + 1$ common nodes. There are $2^k$ common beginnings, and each rest has $3 - k$ free places on both sides. So there are
$$ 2^k \cdot 2^{3 - k} \cdot 2^{3 - k} = 2^{6 - k} $$
such pairs: $64$, $32$, $16$ and $8$ for $k = 0, 1, 2, 3$. The program counts the same numbers. So most pairs separate early, and some pairs stay together as long as we want. No number bounds all intersections of the family, although each of them is finite.

::: check chk:itma-computing
1. Which task is treated at turn $30$? At which turn is the task $(5, 2)$ treated?
2. A friend uses the walk along the diagonals $\beta + \gamma = 0, 1, 2, \dots$, from $(0, d)$ to $(d, 0)$. Is each task treated after it appears?
3. Which finite sequence is the node with the number $11$? What is the number of the next node on the branch that continues with zeros?
:::
