---
title: Ramsey numbers
---

The party problem asks for three friends or three strangers. Ask for $s$ mutual friends or $t$ mutual strangers. Is there always a party size that forces one of the two? The proof of @thm:r33 looked at the neighbours of one vertex. The same idea, used with induction, answers the question.

## Existence

We say that $K_n$ has the property $(s, t)$ if every coloring of its edges in red and blue has a red $K_s$ or a blue $K_t$. If $K_n$ has the property $(s, t)$ and $m \ge n$, then $K_m$ has it too. A coloring of $K_m$ colors the edges between any $n$ of its vertices, and these $n$ vertices contain the red $K_s$ or the blue $K_t$.

::: lemma lem:ram-split (The split at a vertex)
Let $s, t \ge 2$. Suppose that $K_a$ has the property $(s - 1, t)$ and $K_b$ has the property $(s, t - 1)$. Then $K_{a + b}$ has the property $(s, t)$.
:::

::: proof
Take a coloring of the edges of $K_{a + b}$ and a vertex $v$. Let $A$ be the set of the vertices joined to $v$ by a red edge, and $B$ the set of the vertices joined to $v$ by a blue edge. Each of the other $a + b - 1$ vertices lies in exactly one of $A$ and $B$, so $|A| + |B| = a + b - 1$. Then $|A| \ge a$ or $|B| \ge b$, since otherwise $|A| + |B| \le a + b - 2$.

Suppose $|A| \ge a$. The edges inside $A$ contain a red $K_{s-1}$ or a blue $K_t$. A blue $K_t$ is what we want. A red $K_{s-1}$ inside $A$, together with $v$, is a red $K_s$, since every edge from $v$ to $A$ is red. The case $|B| \ge b$ is the same with the colors swapped: a blue $K_{t-1}$ inside $B$ and $v$ form a blue $K_t$.
:::

::: lean lem:ram-split
:::

@fig:ramsey-recursion shows the split. The proof of @thm:r33 is this lemma with $s = t = 3$ and $a = b = 3$: $K_3$ has the property $(2, 3)$, since a coloring of a triangle has a red edge or is a blue triangle.

::: figure fig:ramsey-recursion {fig=d1-ramsey-recursion width=0.85}
The split in the proof of @lem:ram-split. The red edges from $v$ go to the set $A$ and the blue edges to the set $B$. If $A$ holds a red $K_{s-1}$, then $v$ completes it to a red $K_s$. If $B$ holds a blue $K_{t-1}$, then $v$ completes it to a blue $K_t$.
:::

::: theorem thm:ramsey-finite (Ramsey's theorem for two colors)
For all integers $s, t \ge 1$ there is an $n$ such that $K_n$ has the property $(s, t)$.
:::

::: proof
We use induction on $s + t$. If $s = 1$, then $n = 1$ works: one vertex is a red $K_1$. If $t = 1$, then $n = 1$ works in the same way. Now let $s, t \ge 2$, and suppose the claim holds for all pairs with a smaller sum. Then some $K_a$ has the property $(s - 1, t)$ and some $K_b$ has the property $(s, t - 1)$. By @lem:ram-split, $K_{a + b}$ has the property $(s, t)$.
:::

::: lean thm:ramsey-finite
:::

## The Ramsey number

::: definition def:ramsey-number (Ramsey number)
Let $s, t \ge 1$. The **Ramsey number** $R(s, t)$ is the least $n$ such that every coloring of the edges of $K_n$ in red and blue has a red $K_s$ or a blue $K_t$.
:::

::: lean def:ramsey-number
:::

By @thm:ramsey-finite such an $n$ exists, so the least one exists too. To prove $R(s, t) \le n$, you show that every coloring of $K_n$ has a red $K_s$ or a blue $K_t$. To prove $R(s, t) > n$, you give one coloring of $K_n$ with neither. By @thm:r33 and @ex:ram-k5, $R(3, 3) = 6$.

In the language of graphs, $R(s, t)$ is the least $n$ such that every graph on $n$ vertices has a clique of size $s$ or an independent set of size $t$.

::: proposition prop:ram-small (First values)
Let $s, t \ge 1$.

1. $R(s, t) = R(t, s)$.
2. $R(1, t) = 1$ and $R(2, t) = t$.
:::

::: proof
1. Swap the two colors in every coloring. A red $K_s$ or a blue $K_t$ becomes a blue $K_s$ or a red $K_t$.
2. A single vertex is a red $K_1$, so $R(1, t) = 1$. For $R(2, t)$, color the edges of $K_t$. If some edge is red, it is a red $K_2$. If no edge is red, all of $K_t$ is a blue $K_t$. So $R(2, t) \le t$. For $t \ge 2$, the coloring of $K_{t-1}$ with all edges blue has no red $K_2$ and no blue $K_t$, so $R(2, t) > t - 1$. For $t = 1$, $R(2, 1) = 1$ by part 1.
:::

::: lean prop:ram-small
:::

## An upper bound

::: theorem thm:ramsey-upper-bound (Upper bounds for Ramsey numbers)
Let $s, t \ge 2$. Then
$$ R(s, t) \le R(s - 1, t) + R(s, t - 1) , $$ {#eq:ram-recursion}
and for all $s, t \ge 1$,
$$ R(s, t) \le \binom{s + t - 2}{s - 1} . $$ {#eq:ram-binomial}
:::

::: proof
For @eq:ram-recursion, let $a = R(s - 1, t)$ and $b = R(s, t - 1)$. Then $K_a$ has the property $(s - 1, t)$ and $K_b$ has the property $(s, t - 1)$. By @lem:ram-split, $K_{a + b}$ has the property $(s, t)$, so $R(s, t) \le a + b$.

For @eq:ram-binomial we use induction on $s + t$. If $s = 1$, the right side is $\binom{t - 1}{0} = 1 = R(1, t)$. If $t = 1$, it is $\binom{s - 1}{s - 1} = 1 = R(s, 1)$. For $s, t \ge 2$, @eq:ram-recursion, the induction hypothesis and Pascal's rule give
$$ R(s, t) \le \binom{s + t - 3}{s - 2} + \binom{s + t - 3}{s - 1} = \binom{s + t - 2}{s - 1} . $$
:::

::: lean thm:ramsey-upper-bound
:::

The recursion gives $R(3, 4) \le R(2, 4) + R(3, 3) = 4 + 6 = 10$ and $R(4, 4) \le 10 + 10 = 20$. The true values are $R(3, 4) = 9$ and $R(4, 4) = 18$. A parity argument improves the recursion by one when both terms on the right are even (@exr:ram-r34).

For $s = t = k$, the bound @eq:ram-binomial is the central binomial coefficient $\binom{2k - 2}{k - 1}$. It is less than $4^{k-1}$, since the whole row $2k - 2$ of Pascal's triangle sums to $2^{2k-2}$ (@cor:bin-row-sum). So
$$ R(k, k) < 4^{k - 1} . $$ {#eq:ram-four-k}

## The known values

@fig:ramsey-table collects what is known for small $s$ and $t$. Each exact value needs two proofs: a coloring for the lower bound, and an argument that every larger coloring fails. For $R(4, 5) = 25$, the second part was a large computer search [@radziszowski2026].

::: figure fig:ramsey-table {fig=d1-ramsey-table width=0.9}
The known Ramsey numbers $R(s, t)$ for $3 \le s \le t$. A single number is the exact value, a range gives the best known bounds, and a question mark marks a value that is not known. The grey numbers are the binomial bounds of @eq:ram-binomial, which grow much faster than the true values.
:::

A computer can find good colorings by backtracking. It colors the edges one at a time, in a fixed order. After each step it checks whether the new edge completes a red $K_s$ or a blue $K_t$, and if so it tries the other color or goes back.

::: algorithm alg:ramsey-search (Backtracking search for a coloring)
Input: integers $n$, $s$ and $t$. Output: a coloring of the edges of $K_n$ with no red $K_s$ and no blue $K_t$, or the answer that there is none.

1. List the edges $\{i, j\}$ with $i < j$ in the order of $j$, and for equal $j$ in the order of $i$.
2. Go through the list. Give the current edge the color red, and check the vertex sets that contain this edge and only edges already colored. If one of them is a red $K_s$, change the color to blue and check for a blue $K_t$.
3. If both colors fail, go back to the previous edge. If it is red, change it to blue and check again. If it is blue, go back one more edge. If you go back past the first edge, report that there is no coloring.
4. If all edges are colored, report the coloring.
:::

::: lean alg:ramsey-search
:::

The Go function `Search` in `examples/D1/ramsey` implements @alg:ramsey-search. When it colors the edge $\{i, j\}$, the colored edges at $j$ are those from the vertices $0, \dots, i - 1$. So a new clique of the color $c$ through $\{i, j\}$ consists of $i$, $j$ and a clique of the color $c$ among the common neighbours $w < i$ of $i$ and $j$ in that color:

```go file=examples/D1/ramsey/ramsey.go region=search
size := [2]int{s, t} // the forbidden clique size of each color
var place func(e int) bool
place = func(e int) bool {
    if e == len(edges) {
        return true // all edges are colored
    }
    i, j := edges[e][0], edges[e][1]
    for _, c := range []int{Red, Blue} {
        col[i][j], col[j][i] = c, c
        if !closes(col, i, j, c, size[c]) && place(e+1) {
            return true
        }
    }
    return false // both colors fail: go back
}
```

On $K_5$ with $s = t = 3$, the search finds a coloring like the one of @ex:ram-k5, and on $K_6$ it proves that none exists. On $K_8$ with $s = 3$ and $t = 4$ it finds a coloring in a fraction of a second, which shows $R(3, 4) > 8$. The same search for $R(4, 4)$ on $K_{17}$ did not finish within five minutes on our server, and @exr:ram-search uses a construction instead.

::: check chk:ram-numbers
1. Use @eq:ram-recursion and @prop:ram-small to bound $R(3, 5)$ and $R(4, 5)$.
2. Compute the bound @eq:ram-binomial for $R(5, 5)$ and compare it with @fig:ramsey-table.
3. Explain in the language of graphs why $R(s, t) = R(t, s)$.
:::
