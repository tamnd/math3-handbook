---
title: Subset sum, knapsack and partition
---

## Digits as gadgets

The [[subset-sum-problem|subset sum problem]] of Chapter 8 asks whether some of the positive integers $a_1, \dots, a_k$ have the sum $t$. Its gadgets are digits. The reduction from 3-SAT writes numbers in base 10, with one digit for each variable and one for each clause. Let $\varphi$ have the variables $x_1, \dots, x_n$ and the clauses $C_1, \dots, C_m$.

1. For each variable $x_i$ there are two numbers, $y_i$ for $x_i = 1$ and $z_i$ for $x_i = 0$. Both have the digit 1 in the place of $x_i$. In addition, $y_i$ has the digit 1 in the place of each clause that contains $x_i$, and $z_i$ in the place of each clause that contains $\neg x_i$.
2. For each clause $C_j$ there are two slack numbers $g_j$ and $h_j$, with the digit 1 in the place of $C_j$.
3. The target $t$ has the digit 1 in the place of each variable and 3 in the place of each clause.

All other digits are 0. In each place at most five numbers have the digit 1: two for a variable, and three literals and two slacks for a clause. So no sum of these numbers carries from one place to the next, and a sum equals $t$ exactly when it equals $t$ in every place. @fig:ckl-subset-sum shows the numbers for the first two clauses of the running example.

::: figure fig:ckl-subset-sum {fig=d12-ckl-subset-sum width=0.85}
The numbers for $C_1 = (x_1 \vee \neg x_2 \vee x_3)$ and $C_2 = (\neg x_1 \vee x_2 \vee x_3)$, one digit for each variable and each clause. The highlighted rows, for $x_1 = x_2 = 1$ and $x_3 = 0$, together with all four slack numbers, sum to the target 11133.
:::

::: theorem thm:ckl-subset-sum (Subset sum is NP-complete) {lean="none: the proof is a reduction from 3-SAT with numbers written digit by digit, and it is long"}
$\varphi$ is satisfiable if and only if some of the numbers above sum to $t$. So SUBSET-SUM is NP-complete.
:::

::: proof
SUBSET-SUM is in NP by Chapter 11. Let an assignment satisfy $\varphi$. Choose $y_i$ if $x_i = 1$ and $z_i$ if $x_i = 0$. Each variable place then has the sum 1. The place of $C_j$ has the sum equal to the number of true literals of $C_j$, which is 1, 2 or 3. Add 2, 1 or 0 of the slack numbers of $C_j$ to reach 3.

Conversely, let a set of the numbers sum to $t$. There are no carries, so each place has the sum given by $t$. The place of $x_i$ has the sum 1, so the set holds exactly one of $y_i$ and $z_i$, and this defines an assignment. The place of $C_j$ has the sum 3, and the slack numbers give at most 2 of it. So at least one chosen $y_i$ or $z_i$ has the digit 1 in the place of $C_j$, which means that the assignment makes a literal of $C_j$ true.

There are $2n + 2m$ numbers of $n + m$ digits each, so the instance has $O((n + m)^2)$ digits and is written in polynomial time.
:::

```go file=examples/D12/sat/reduce.go region=three-sat-to-subset-sum
n, m := f.N, len(f.Clauses)
pow := make([]int64, n+m) // the clause j has the digit j, the variable i the digit m+i
pow[0] = 1
for d := 1; d < n+m; d++ {
    pow[d] = 10 * pow[d-1]
}
var nums []int64
var target int64
for i := range n {
    yes, no := pow[m+i], pow[m+i] // x_i true, x_i false
    for j, c := range f.Clauses {
        for _, l := range c {
            if l == Pos(i) {
                yes += pow[j]
            }
            if l == Neg(i) {
                no += pow[j]
            }
        }
    }
    nums = append(nums, yes, no)
    target += pow[m+i]
}
for j := range m {
    nums = append(nums, pow[j], pow[j]) // two slack numbers for each clause
    target += 3 * pow[j]
}
return nums, target
```

The tests check the reduction with a search over all subsets. Note the size of the target: it has $n + m$ digits, so $t \ge 10^{n+m-1}$. On these instances the table of Chapter 8, with $O(kt)$ steps, takes exponential time. So @thm:ckl-subset-sum does not contradict the [[pseudo-polynomial-time|pseudo-polynomial]] algorithm (@def:dyp-pseudo-polynomial). Hardness needs numbers with many digits. If the numbers are written in unary, or are bounded by a polynomial in $k$, the table runs in polynomial time. @fig:ckl-pseudo-polynomial compares the two kinds of bound.

::: figure fig:ckl-pseudo-polynomial {fig=d12-ckl-pseudo-polynomial width=0.85}
The steps of the subset sum table, $n \cdot 2^b$ for $n = 20$ numbers of $b$ bits, against the size $n b$ of the input and its square, on a logarithmic scale. The table is fast while $b$ is about $\log_2 n$ and slow once $b$ grows like $n$.
:::

The other problems of this chapter stay NP-complete when all numbers in them are small. Such problems are called NP-complete in the strong sense [@garey1979]. Subset sum is not of this kind, unless $\mathrm{P} = \mathrm{NP}$, since its table runs in polynomial time for small numbers.

## Knapsack and partition

The **partition problem** asks whether positive integers $a_1, \dots, a_k$ can be split into two sets with equal sums.

::: corollary cor:ckl-knapsack-partition (Knapsack and partition) {lean="none: the proof needs the NP-completeness of subset sum, which this library has not stated yet"}
The decision form of the [[knapsack-problem|knapsack problem]] (@def:dyp-knapsack), "is there a feasible set of value at least $V$?", and PARTITION are NP-complete.
:::

::: proof
Both are in NP. For knapsack, map an instance $a_1, \dots, a_k$, $t$ of SUBSET-SUM to the items with $w_i = v_i = a_i$, the capacity $W = t$ and $V = t$. A feasible set of value at least $t$ has weight at most $t$ and value at least $t$, and weight equals value, so its sum is $t$.

For partition, let $S = a_1 + \dots + a_k$. If $t > S$, the answer is no, so map the instance to the fixed no instance $1, 2$. Otherwise add the two numbers $p = 2S - t$ and $q = S + t$. The new total is $4S$, so each side of a partition has the sum $2S$. Since $p + q = 3S > 2S$, the numbers $p$ and $q$ are on different sides. The side of $p$ has the sum $2S$ exactly when its other numbers sum to $t$. So the new instance has a partition if and only if some of the $a_i$ sum to $t$.
:::

::: check chk:ckl-subset-sum
1. Write the numbers and the target for the single clause $(x_1 \vee x_2 \vee \neg x_3)$.
2. Why does the construction use base 10 and not base 2?
3. Apply the reduction to partition to the numbers 3, 5, 7 and the target 10.
:::
