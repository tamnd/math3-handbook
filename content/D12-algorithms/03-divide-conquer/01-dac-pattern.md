---
title: The pattern and its recursion tree
---

A divide and conquer algorithm has three steps. It divides the input into smaller parts, it solves each part by a call to itself, and it combines the answers of the parts into the answer for the input. Small inputs are solved directly. Merge sort (@alg:merge-sort) divides an array into two halves, sorts each half and merges the two sorted halves. This section draws the calls of such an algorithm as a tree, reads the [[running-time|running time]] from the tree, and uses merge sort to count inversions.

## The recursion tree

Let an algorithm on an input of size $n$ make calls on inputs of sizes $n_1, \dots, n_a$ and do $f(n)$ further steps to divide and to combine. Its worst-case cost then satisfies a recurrence
$$
T(n) = T(n_1) + \dots + T(n_a) + f(n) ,
$$
with $T(n) = \Theta(1)$ for the small sizes. A tree shows where the cost of the recurrence comes from.

::: definition def:dac-recursion-tree (Recursion tree)
The **recursion tree** of the recurrence above, for the size $n$, is a rooted tree whose nodes are labelled by sizes. The root has the size $n$. A node of size $m$ that is not small has one child of each size $m_1, \dots, m_a$ of the calls on $m$, and a node of a small size is a leaf. The cost of a node of size $m$ is $f(m)$, and the cost of a leaf is $T(m)$.
:::

::: lean def:dac-recursion-tree
:::

By [[strong-induction|strong induction]] on $n$, $T(n)$ is the sum of the costs of all the nodes of the tree. The tree of the root is the root with the trees of its children below it, and the costs add up as the recurrence does. The sum is best taken level by level. Level $j$ holds the nodes at depth $j$, and the level sum is the sum of the costs of these nodes.

For $T(n) = aT(n/b) + f(n)$ and $n = b^k$, level $j$ has $a^j$ nodes of size $n/b^j$ for $j < k$, and level $k$ has $a^k$ leaves. The level sums are $a^j f(n/b^j)$ and $a^k T(1)$. For the recurrence $T(n) = 3T(n/2) + n$ of @fig:dac-opening, the level sum is $3^j \cdot n/2^j = (\frac32)^j n$. The level sums form a [[geometric-series|geometric sum]] with the ratio $\frac32$, so the last level dominates, and $T(n) = \Theta(3^k) = \Theta(n^{\log_2 3})$.

The master theorem of D1 (@thm:master-theorem) solves $T(n) = aT(n/b) + cn^d$ in this way. The level sum is $c n^d r^j$ with $r = a/b^d$, as in @eq:asy-master-sum. If $r < 1$, the sums fall geometrically and the root dominates: $T(n) = \Theta(n^d)$. If $r = 1$, the $\log_b n$ levels do the same work: $T(n) = \Theta(n^d \log n)$. If $r > 1$, the sums grow geometrically and the leaves dominate: $T(n) = \Theta(n^{\log_b a})$. The tree is useful when no theorem applies. It gives a guess, and a proof by induction then confirms the guess.

## Counting inversions

An inversion of a sequence $a_1, \dots, a_n$ is a pair $i < j$ with $a_i > a_j$ (@def:srt-inversion). Two lists of preferences, for example two rankings of the same films, can be compared by the number of inversions of one ranking in the order of the other. A count by all pairs takes $\Theta(n^2)$ steps. Merge sort counts them in $O(n \log n)$ steps.

Split the sequence into a left half $L$ and a right half $R$. Each inversion has both entries in $L$, both in $R$, or one in each. The calls count the first two kinds. The third kind is counted in the merge. When the merge moves an entry $y$ of $R$ to the output, the entries of $L$ that are still waiting are exactly the entries of $L$ larger than $y$. So $y$ forms an inversion with each of them.

::: algorithm alg:dac-count-inversions (Count inversions)
1. given an array $a_1, \dots, a_n$; the algorithm sorts it and returns its number of inversions
2. if $n \le 1$, return 0
3. let $m = \lfloor n/2 \rfloor$, $L = a_1, \dots, a_m$ and $R = a_{m+1}, \dots, a_n$
4. let $c$ be the sum of the counts of $L$ and of $R$, which sorts both
5. merge $L$ and $R$ into $a$, and take the entry of $L$ when two entries are equal
6. | each time an entry of $R$ moves while $t$ entries of $L$ wait, add $t$ to $c$
7. return $c$
:::

```go file=examples/D12/divide/inversions.go region=count-inversions
func CountInversions(a []int) int {
    if len(a) < 2 {
        return 0
    }
    m := len(a) / 2
    left, right := slices.Clone(a[:m]), slices.Clone(a[m:])
    c := CountInversions(left) + CountInversions(right)
    i, j := 0, 0
    for k := range a {
        if j == len(right) || (i < len(left) && left[i] <= right[j]) {
            a[k] = left[i]
            i++
        } else {
            // right[j] is less than the len(left)-i keys left[i:]
            a[k] = right[j]
            j++
            c += len(left) - i
        }
    }
    return c
}
```

::: proposition prop:dac-inversions (Inversions by merge sort) {lean="none: this library has not stated merge sort with a count of the inversions as a program with a count of its steps"}
@alg:dac-count-inversions returns the number of inversions of its input and sorts it in $O(n \log n)$ steps.
:::

::: proof
Use strong induction on $n$. For $n \le 1$ there is no inversion. Otherwise the calls return the inversions inside $L$ and inside $R$, by induction, and leave both halves sorted. A pair with $x$ in $L$ and $y$ in $R$ is an inversion exactly when $x > y$. Line 5 takes $x$ before $y$ if $x \le y$, so $x$ still waits when $y$ moves exactly when $x > y$. So line 6 adds each such pair once, and the sorting does not change the pairs across the halves. The steps satisfy $T(n) = T(\lfloor n/2 \rfloor) + T(\lceil n/2 \rceil) + \Theta(n)$, as for merge sort, so $T(n) = O(n \log n)$ by @prop:asy-merge-cost.
:::

For $2, 4, 1, 3, 5$ the halves are $2, 4$ and $1, 3, 5$, with no inversions inside. The merge moves 1 while 2 and 4 wait, and 3 while 4 waits, so the count is 3: the pairs $(2, 1)$, $(4, 1)$ and $(4, 3)$.

::: check chk:dac-pattern
1. Write the level sums of $T(n) = 2T(n/2) + n^2$ for $n = 2^k$. Which level dominates?
2. How many leaves has the recursion tree of $T(n) = 4T(n/2) + n$ for $n = 2^k$?
3. Run @alg:dac-count-inversions on $3, 1, 2$. Which entries wait when each entry of $R$ moves?
:::
