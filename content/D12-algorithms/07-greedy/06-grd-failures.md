---
title: Where greedy fails
---

## Change with coins

A cashier pays an amount with as few coins as possible. The greedy rule takes the largest coin that fits, again and again. With the coins $1, 5, 10, 25$ the rule is optimal for every amount (@exr:grd-coins-us). With the coins $1, 3, 4$ it is not. For the amount 6 it pays $4 + 1 + 1$, three coins, but $3 + 3$ uses two. @fig:grd-coins compares the greedy count with the least count for the amounts 1 to 30. The greedy rule loses one coin at the seven amounts $6, 10, 14, 18, 22, 26, 30$.

::: figure fig:grd-coins {fig=d12-grd-coins width=0.95}
The number of coins for the amounts 1 to 30 with the coins $1, 3, 4$: the greedy rule (circles) and the least number (dots). The two differ at the seven amounts $6, 10, 14, \dots, 30$, where greedy uses one coin more.
:::

The first step of the greedy rule is not safe. For 6, no optimal way to pay uses the coin 4. The Go function `FewestCoins` finds the least number for each amount from the least numbers for the smaller amounts. This is dynamic programming, the subject of Chapter 8.

## Knapsacks

A thief can carry the weight $W$. Item $i$ has the value $v_i \ge 0$ and the weight $w_i > 0$. In the 0-1 knapsack problem each item is taken whole or not at all, and the goal is the largest value within the weight $W$. A natural greedy rule takes the items in decreasing order of the value per weight $v_i / w_i$, as long as they fit. It fails. Let $W = 50$ and let the items have the values $60, 100, 120$ and the weights $10, 20, 30$, with the ratios $6, 5, 4$. Greedy takes the first two items, with the value 160. The last two have the value 220.

In the fractional knapsack problem the thief may take any part $x_i \in [0, 1]$ of item $i$, for the weight $x_i w_i$ and the value $x_i v_i$. Now the same greedy rule is optimal. It takes the items in decreasing order of $v_i / w_i$, each one whole while it fits, and then the part of the next item that fills the knapsack.

::: proposition prop:grd-fractional-knapsack (Fractional knapsack) {lean="none: the proof is an exchange argument on fractions of items, and it is long"}
The greedy rule by decreasing $v_i / w_i$ gives a largest value $\sum_i x_i v_i$ under the constraints $0 \le x_i \le 1$ and $\sum_i x_i w_i \le W$. It runs in $O(n \log n)$ steps.
:::

::: proof
Number the items so that $r_1 \ge r_2 \ge \dots \ge r_n$ for the ratios $r_i = v_i / w_i$, and set $r_{n+1} = 0$. For a feasible choice $x$, let $y_i = x_i w_i$ be the weight taken of item $i$, and let $Y_k = y_1 + \dots + y_k$. The value is
$$\sum_{i=1}^n r_i y_i = \sum_{k=1}^n (r_k - r_{k+1}) Y_k,$$
by summation by parts. Each factor $r_k - r_{k+1}$ is at least 0. Each $Y_k$ is at most $\min(W, w_1 + \dots + w_k)$, since $y_i \le w_i$ and the total is at most $W$. The greedy choice makes each $Y_k$ equal to this bound, since it fills the knapsack with the items $1, 2, \dots$ in turn. So it maximizes each term of the sum, and so the value. The sort dominates the time.
:::

The fractional problem has a safe greedy step because a part of an item can always be exchanged for a part of a better item. In the 0-1 problem, a large item cannot be split, and the exchange fails. The 0-1 knapsack problem is NP-hard (Chapter 11), and Chapter 8 solves it by dynamic programming in $O(nW)$ steps for integer weights.

## Set cover

A family of sets $S_1, \dots, S_m$ covers a set $U$ of $n$ elements. The set cover problem asks for the fewest sets of the family whose union is $U$. The greedy rule picks the set that covers the most elements not yet covered, and repeats until all of $U$ is covered. It need not be optimal. For $U = \{1, \dots, 6\}$ and the sets $A = \{1, 2, 3\}$, $B = \{4, 5, 6\}$ and $C = \{1, 2, 4, 5\}$, greedy picks $C$ first and then needs $A$ and $B$ as well, three sets in all. The two sets $A$ and $B$ cover $U$ by themselves.

But greedy is never far from optimal. If an optimal cover has $k$ sets, the greedy cover has at most $H_n k$ sets, where $H_n = 1 + \frac12 + \dots + \frac1n \le 1 + \ln n$ (@prop:harmonic-log). The bound holds also with weights on the sets [@chvatal1979]. Set cover is NP-hard, and Chapter 11 shows the reason. No algorithm in polynomial time can guarantee a much better ratio than $\ln n$, unless P = NP. C7 Combinatorial Optimization and D25 treat this approximation and others.

Three questions help to judge a greedy rule. Is the first choice safe, by an exchange argument? Does the problem that remains have the same form? Is the structure a matroid? When the answer is no, the next tools are dynamic programming (Chapter 8) and approximation.

::: check chk:grd-failures
1. Find the greedy and the least number of coins for the amount 10 with the coins $1, 3, 4$.
2. Solve the fractional knapsack with $W = 50$ and the three items of the text.
3. Give the greedy cover of $U = \{1, 2, 3, 4\}$ by $\{1, 2, 3\}$, $\{1, 4\}$, $\{2, 4\}$ and $\{3\}$.
:::
