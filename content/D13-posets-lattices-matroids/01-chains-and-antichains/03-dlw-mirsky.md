---
title: Mirsky's theorem
---

The four antichains of @eq:dlw-four-antichains were not a lucky guess. Each number has a level, the number of elements of a longest chain that ends at it, and the numbers of one level form an antichain. This section proves that the levels give a least antichain cover of each finite poset.

::: definition def:dlw-level (Levels) {lean="none: planned for Math3/D13/Ch01Dilworth.lean, which is not written yet"}
Let $P$ be a finite poset and $x \in P$. The *height* $h(x)$ of $x$ is the largest number of elements of a chain of $P$ whose greatest element is $x$. For $k \ge 1$, the *level* $L_k$ is the set of the elements $x$ with $h(x) = k$.
:::

The height of $x$ is the height of the poset $\{y \in P : y \le x\}$, so the two uses of the letter $h$ agree. The chain $\{x\}$ shows that $h(x) \ge 1$, and $h(x) \le h(P)$. The elements of $L_1$ are the minimal elements of $P$. This construction is also the content of @exr:mob-mirsky in D2.

::: theorem thm:dlw-mirsky (Mirsky's theorem) {lean="none: Mathlib has no theorem of Mirsky at commit fc4f59e577f; planned for Math3/D13/Ch01Dilworth.lean"}
Let $P$ be a finite poset. The least size of an antichain cover of $P$ is $h(P)$. The levels $L_1, \dots, L_{h(P)}$ are nonempty antichains, and they form an antichain partition of $P$.
:::

::: proof
First, $x < y$ implies $h(x) < h(y)$. Take a chain $C$ with $h(x)$ elements and the greatest element $x$. Each element $z$ of $C$ has $z \le x < y$, so $C \cup \{y\}$ is a chain with $h(x) + 1$ elements and the greatest element $y$. So $h(y) \ge h(x) + 1$.

So each level is an antichain: two different elements of $L_k$ have the same height, so neither is below the other. Each element has a height between $1$ and $h(P)$, so the levels $L_1, \dots, L_{h(P)}$ cover $P$, and they are pairwise disjoint.

Each of these levels is nonempty. Let $x_1 < x_2 < \dots < x_h$ be a longest chain, with $h = h(P)$. The chain $x_1, \dots, x_k$ gives $h(x_k) \ge k$. If $h(x_k) > k$, then a chain with more than $k$ elements ends at $x_k$, and $x_{k+1}, \dots, x_h$ extend it to a chain with more than $h$ elements. This is impossible, so $h(x_k) = k$ and $x_k \in L_k$.

So the levels form an antichain partition of size $h(P)$. By @prop:dlw-easy, no antichain cover has fewer than $h(P)$ members. If $P$ is empty, then $h(P) = 0$ and the empty family is the cover.
:::

This is **Mirsky's theorem**, published by L. Mirsky in 1971 [@mirsky1971]. The proof uses each pair $x < y$ only once, and the heights are easy to compute. Take the elements one at a time, each one after all elements below it, and give it the height one more than the largest height below it. The function `Levels` of `examples/D13/chaincover` does exactly this:

```go file=examples/D13/chaincover/chaincover.go region=levels
h := make([]int, p.N)
done := NewSet(p.N)
for range p.N {
    // take an element whose lower elements are all done; its height is one more than theirs
    for x := range p.N {
        if done.Has(x) {
            continue
        }
        ready, best := true, 0
        for y := range p.N {
            if p.Less(y, x) {
                if !done.Has(y) {
                    ready = false
                    break
                }
                best = max(best, h[y])
            }
        }
        if ready {
            h[x] = best + 1
            done.Add(x)
            break
        }
    }
}
var levels [][]int
for x, k := range h {
    for len(levels) < k {
        levels = append(levels, nil)
    }
    levels[k-1] = append(levels[k-1], x)
}
```

A finite poset always has an element whose lower elements are all done, namely a minimal element of the elements not yet done. So each round of the outer loop gives one more element its height.

::: example ex:dlw-ten-levels (The levels of the numbers 1 to 10)
@fig:dlw-levels shows the heights. The number $1$ has height $1$. The primes $2, 3, 5, 7$ have only $1$ below them, so they have height $2$. The numbers $4, 6, 9, 10$ each have a prime below them and $1$ below that, and no longer chain ends at them, so they have height $3$. Only $8$ has height $4$, with the chain $1, 2, 4, 8$. So the levels are the four antichains of @eq:dlw-four-antichains.
:::

::: figure fig:dlw-levels {fig=d13-dlw-levels width=0.7}
The numbers 1 to 10 in their levels. The number in a box at the left is the height $h(x)$ of the elements in its row. The chain $1, 2, 4, 8$ meets each level once.
:::

::: pitfall pit:dlw-levels-small (A level need not be a maximum antichain)
The levels of the numbers 1 to 10 have the sizes $1, 4, 4, 1$, but the width is $5$. A least antichain partition is a statement about the height. It says nothing about the width, and none of its members needs to be a maximum antichain.
:::

Turn the order upside down: $x \le^{*} y$ when $y \le x$. The chains and the antichains stay the same, so the theorem applied to the new order gives a second least antichain partition. Its levels are the sets of elements with the same number of elements on a longest chain that starts at them. @exr:dlw-two-level-partitions asks you to compare the two partitions.

Together with the pigeonhole principle, Mirsky's theorem gives a bound on the size of a poset by its width and its height.

::: corollary cor:dlw-chain-or-antichain (A long chain or a large antichain) {lean="none: planned for Math3/D13/Ch01Dilworth.lean, which is not written yet"}
Let $r, s \ge 1$ be integers. A finite poset with at least $rs + 1$ elements has a chain with $r + 1$ elements or an antichain with $s + 1$ elements. Equivalently, each finite poset $P$ has $\lvert P \rvert \le w(P) \, h(P)$.
:::

::: proof
Let $P$ be a finite poset. By @thm:dlw-mirsky, $P$ is the union of $h(P)$ antichains, each with at most $w(P)$ elements. So $\lvert P \rvert \le w(P) \, h(P)$.

Now let $\lvert P \rvert \ge rs + 1$, and suppose that $h(P) \le r$. The levels put the elements of $P$ into at most $r$ boxes. By the general pigeonhole principle (@thm:pigeonhole-general), some level has at least $\lceil (rs + 1)/r \rceil = s + 1$ elements, and it is an antichain.
:::

The bound is sharp. The disjoint union of $s$ chains, each with $r$ elements, has $rs$ elements, the height $r$ and the width $s$. The words "$r + 1$ elements" count elements, not steps.

::: check chk:dlw-mirsky

1. Compute the levels of the divisors of $12$ under divisibility.
2. What are the levels of a chain with $n$ elements, and of an antichain with $n$ elements?
3. Why does @cor:dlw-chain-or-antichain need $rs + 1$ elements and not $rs$?
:::
