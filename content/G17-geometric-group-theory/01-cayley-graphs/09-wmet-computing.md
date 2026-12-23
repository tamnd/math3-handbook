---
title: Computing balls
---

A computer can list a ball if it can decide when two words name the same element. So we store each element in a normal form, for the groups of @sec:wmet-gallery a short list of integers.

::: algorithm alg:wmet-ball (The ball of radius n)
Input: a finite set $S$ of generators, a normal form for the elements, a program for the products $g s^{\pm 1}$, and $n$. Output: the length of each element of $B(n)$.

1. Give $1$ the length $0$. Let the list $S_0$ contain only $1$.
2. For $k = 1, \dots, n$ start an empty list $S_k$. For each $g$ in $S_{k-1}$ and each $s \in S$ compute $h = gs$ and $h = gs^{-1}$. If $h$ has no length yet, give it the length $k$ and put it on $S_k$.
:::

This is a breadth-first search in the Cayley graph. Each element of length $k$ is $gs^{\pm 1}$ for some $g$ of length $k - 1$, so by induction $S_k$ is the sphere of radius $k$. The number of products is at most $2|S| \, b(n - 1)$.

```go file=examples/G17/cayley/cayley.go region=ball
// Ball returns the length of each element of length at most n. The elements
// are normal forms, so equal elements are equal values. The list gens holds
// the generators and their inverses.
func Ball[E comparable](one E, gens []E, mul func(g, s E) E, n int) map[E]int {
    length := map[E]int{one: 0}
    sphere := []E{one}
    for k := 1; k <= n; k++ {
        var next []E
        for _, g := range sphere {
            for _, s := range gens {
                h := mul(g, s)
                if _, seen := length[h]; !seen {
                    length[h] = k
                    next = append(next, h)
                }
            }
        }
        sphere = next
    }
    return length
}
```

For the Heisenberg group the normal form is $(p, q, r)$. For $BS(1, 2)$ it is $(k, d)$, and the program writes $d = m/2^j$ with $j$ as small as possible. For the lamplighter group it is the set $A$, stored in the bits of one word, and the place $p$. The table shows $b(n)$ for the generators of @sec:wmet-gallery.

| $n$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $\mathbb{Z}^2$ | 1 | 5 | 13 | 25 | 41 | 61 | 85 |
| $F_2$ | 1 | 5 | 17 | 53 | 161 | 485 | 1457 |
| $H(\mathbb{Z})$ | 1 | 5 | 17 | 53 | 135 | 299 | 593 |
| $L_2$ | 1 | 4 | 10 | 22 | 44 | 84 | 155 |
| $BS(1, 2)$ | 1 | 5 | 17 | 43 | 93 | 191 | 375 |

Up to $n = 3$ the balls of $H(\mathbb{Z})$ and $F_2$ have the same size. So no reduced word with $1$ to $6$ letters is $1$ in $H(\mathbb{Z})$. The word $yxyx^{-1}y^{-1}xy^{-1}x^{-1}$ with $8$ letters is the reduced form of $[y, [x, y]]$, so it is $1$. At $n = 4$ the balls differ.

An element of $L_2$ with $20$ lit lamps is too far away for a search, but @prop:wmet-lamplighter-length gives its length at once. The file `examples/G17/cayley/lamp.go` has this formula, and its test compares it with the search for all elements of length at most $11$.

::: algorithm alg:wmet-lamplighter (Length in the lamplighter group)
Input: a finite set $A$ of lit lamps and the place $p$ of the man. Output: $|(A, p)|$.

1. Compute $l = \min(A \cup \{ 0, p \})$ and $r = \max(A \cup \{ 0, p \})$.
2. Return $|A| + (r - l) + \min(r - l - p, \ r - l + p)$.
:::

::: check chk:wmet-computing
1. How many products does @alg:wmet-ball compute for $F_2$ and $n = 3$?
2. Why is it not enough to store words in place of normal forms?
3. Use @alg:wmet-lamplighter for $A = \{ -1, 0, 5 \}$ and $p = -2$.
:::
