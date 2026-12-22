---
title: Knapsack and subset sum
---

## The 0-1 knapsack

Chapter 7 showed that greedy by value per weight fails for the 0-1 knapsack, and that no exchange step repairs it (@sec:grd-failures). A table over the items and the weights solves it when the weights are integers.

::: definition def:dyp-knapsack (Knapsack problem)
In the **knapsack problem** the input is $n$ items, item $i$ with an integer weight $w_i \ge 1$ and a value $v_i \ge 0$, and an integer capacity $W \ge 0$. A set $S$ of items is *feasible* if $\sum_{i \in S} w_i \le W$. The goal is a feasible set with the largest value $\sum_{i \in S} v_i$.
:::

::: lean def:dyp-knapsack
:::

The subproblems use the first $i$ items and a smaller capacity. Let $K(i, w)$ be the largest value of a set of items among $1, \dots, i$ with total weight at most $w$, for $0 \le i \le n$ and $0 \le w \le W$.

::: theorem thm:dyp-knapsack (The knapsack table)
$K(0, w) = 0$ for all $w$. For $i \ge 1$, $K(i, w) = K(i - 1, w)$ if $w_i > w$, and otherwise
$$
K(i, w) = \max\bigl(K(i - 1, w),\ v_i + K(i - 1, w - w_i)\bigr).
$$
So @alg:dyp-knapsack finds the best value $K(n, W)$ and a best set in $O(nW)$ steps.
:::

::: proof
With no items, only the empty set is left, of value 0. Let $i \ge 1$ and let $S$ be a best set among $1, \dots, i$ for the capacity $w$. If $i \notin S$, then $S$ is a set among $1, \dots, i - 1$ for the capacity $w$, so its value is at most $K(i-1, w)$. If $i \in S$, then $w_i \le w$, and $S \setminus \{i\}$ is a set among $1, \dots, i - 1$ of weight at most $w - w_i$. So the value of $S$ is at most $v_i + K(i - 1, w - w_i)$. Conversely, a best set for $(i - 1, w)$ is feasible for $(i, w)$, and when $w_i \le w$ a best set for $(i - 1, w - w_i)$ together with item $i$ is feasible too. So $K(i, w)$ is the maximum of the allowed terms. The table has $(n + 1)(W + 1)$ entries, each found in $O(1)$ steps from two entries of the row above.
:::

::: lean thm:dyp-knapsack
:::

::: algorithm alg:dyp-knapsack (0-1 knapsack)
Input: weights $w_1, \dots, w_n \ge 1$, values $v_1, \dots, v_n \ge 0$ and a capacity $W$, all integers.

1. set $K(0, w) = 0$ for $w = 0, \dots, W$
2. for $i = 1, \dots, n$, for $w = 0, \dots, W$: compute $K(i, w)$ by @thm:dyp-knapsack
3. set $w = W$ and $S = \emptyset$; for $i = n, n - 1, \dots, 1$:
4. $\quad$ if $K(i, w) \ne K(i - 1, w)$: add $i$ to $S$ and set $w = w - w_i$
5. return $K(n, W)$ and $S$
:::

In step 4, a change of value from row $i - 1$ to row $i$ means that every best set for $(i, w)$ takes item $i$. So the walk back follows a best set, and it takes $O(n)$ steps.

@fig:dyp-knapsack shows the table for five items. The last row is $0, 4, 9, 13, 13, 13, 14, 18, 18, 19, 19$. Greedy by value per weight takes the items 2, 1 and 3, of weight 7, and then neither item 4 nor item 5 fits, so it stops at the value 18. The table finds 19. The Go function `Knapsack` fills the same table.

::: figure fig:dyp-knapsack {fig=d12-dyp-knapsack width=0.9}
The table $K(i, w)$ for five items with the weights and values $(1, 4)$, $(2, 9)$, $(4, 5)$, $(5, 3)$, $(6, 6)$ and the capacity 10. Darker cells hold larger values. The walk back from $(5, 10)$ takes an item at the cells in the accent colour, so the best set is items 1, 2 and 5, of weight 9 and value 19.
:::

```go file=examples/D12/dynprog/knapsack.go region=knapsack
k := make([][]int, n+1) // k[i][w] is the best value of the first i items within weight w
for i := range k {
    k[i] = make([]int, c+1)
}
for i := 1; i <= n; i++ {
    it := items[i-1]
    for w := 0; w <= c; w++ {
        k[i][w] = k[i-1][w] // leave item i out
        if it.W <= w {
            k[i][w] = max(k[i][w], k[i-1][w-it.W]+it.V) // or take it
        }
    }
}
```

## Subset sum

The **subset sum problem** asks, for positive integers $a_1, \dots, a_n$ and a target $t$, whether some subset of the $a_i$ has the sum $t$. It is the knapsack problem with $w_i = v_i = a_i$ and $W = t$, where the answer is yes exactly when $K(n, t) = t$. A table of truth values is enough. Let $R_i$ be the set of sums of the subsets of $a_1, \dots, a_i$ that are at most $t$. Then $R_0 = \{0\}$ and $R_i = R_{i-1} \cup \{s + a_i : s \in R_{i-1}\}$, cut at $t$. One array of $t + 1$ truth values holds $R_i$, if the loop over $s$ runs downwards: then each entry $s - a_i$ that it reads still belongs to $R_{i-1}$.

```go file=examples/D12/dynprog/knapsack.go region=subset-sum
reach := make([]bool, t+1) // reach[s] is true when some subset of the items so far sums to s
reach[0] = true
for _, x := range a {
    for s := t; s >= x; s-- { // downwards, so that each item is used once
        reach[s] = reach[s] || reach[s-x]
    }
}
```

For $3, 5, 7$ the sums up to 15 are $0, 3, 5, 7, 8, 10, 12, 15$, so the target 11 has the answer no.

## Pseudo-polynomial time

The bound $O(nW)$ looks like a polynomial, but it is not a polynomial in the size of the input. The capacity $W$ is written with about $\log_2 W$ bits. So an instance with $n$ items of weights below $W$ has a length of about $n \log_2 W$ bits, and $W$ can be exponential in that length. With 50 items and weights of 60 bits, the input has a few thousand bits, but the table has about $50 \cdot 2^{60}$ entries.

::: definition def:dyp-pseudo-polynomial (Pseudo-polynomial time)
Let the input of an algorithm contain integers, and let $U$ be the largest absolute value of these integers. The algorithm runs in **pseudo-polynomial time** if its number of steps is at most a polynomial in $U$ and the length of the input.
:::

::: lean def:dyp-pseudo-polynomial
:::

The knapsack table and the subset sum table run in pseudo-polynomial time. They run in polynomial time when the numbers are small, for example when $W \le n^2$, or when the numbers are written in unary. Chapter 12 proves that subset sum is NP-complete. So a polynomial algorithm for subset sum in the binary length of the input would give one for every problem in NP. The table does not contradict this, since its time grows with the value $t$, not with the number of its bits (@exr:dyp-subset-sum-pseudo).

::: check chk:dyp-knapsack
1. Fill the table $K(i, w)$ for the items $(2, 3)$, $(3, 4)$, $(4, 5)$ and the capacity 5.
2. In the subset sum array, what goes wrong if the loop over $s$ runs upwards? Try $a_1 = 2$ and $t = 4$.
3. Is the table of the Fibonacci numbers in @sec:dyp-subproblems polynomial in the length of the input $n$?
:::
