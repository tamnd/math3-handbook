---
title: As close as you want
---

## Five things and a limit

You may carry 15 kilograms, and there are five things.

| Thing | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| value | 36 | 23 | 29 | 14 | 41 |
| weight | 7 | 4 | 6 | 3 | 8 |

Which things give the largest value? This is a small [[knapsack-problem|knapsack problem]] (@def:dyp-knapsack). Of the 32 subsets, 19 fit. The things 1 and 5 have the weight 15 and the value 77. The things 2, 4 and 5 have the same weight and the value 78, and this is the best.

The problem is NP-hard (@cor:ckl-knapsack-partition). D12 solves it with a table over the weights $0, 1, \dots, W$ in $O(nW)$ steps (@thm:dyp-knapsack). This is fast only if the limit $W$ is a small number. Here we turn the table around. We let the *values* run through the table, and then we make the values small.

## A table over the values

Let the things have weights $w_i \ge 0$ and integer values $v_i \ge 0$, and let $s = v_1 + \dots + v_n$. For $0 \le i \le n$ and $0 \le p \le s$, let $L(i, p)$ be the least weight of a set of the first $i$ things with the value exactly $p$. If there is no such set, let $L(i, p) = \infty$. Then $L(0, 0) = 0$, $L(0, p) = \infty$ for $p > 0$, and for $i \ge 1$
$$
L(i, p) = \min \bigl( L(i - 1, p),\ w_i + L(i - 1, p - v_i) \bigr) ,
$$ {#eq:gopt-value-table}
where the second term counts only if $p \ge v_i$. The reason is the usual one for [[dynamic-programming|dynamic programming]]. A set of the first $i$ things with the value $p$ either omits the thing $i$, or it consists of the thing $i$ and a set of the first $i - 1$ things with the value $p - v_i$. The best value for the limit $W$ is the largest $p$ with $L(n, p) \le W$. A walk back through the table finds the things: thing $i$ is in the set if $L(i, p) \ne L(i - 1, p)$, and then $p$ goes down by $v_i$.

```go file=examples/C7/bruteforce/knapsack.go region=value-table
least := make([][]int, n+1) // least[i][p]: the least weight of value p from the first i things
for i := range least {
    least[i] = make([]int, sum+1)
    for p := range least[i] {
        least[i][p] = None
    }
    least[i][0] = 0
}
for i, t := range things {
    for p := range least[i] {
        least[i+1][p] = least[i][p]
        if p >= t.Value {
            least[i+1][p] = min(least[i][p], least[i][p-t.Value]+t.Weight)
        }
    }
}
best := sum
for least[n][best] > limit {
    best--
}
```

The table has $(n + 1)(s + 1)$ entries, and each one needs at most one addition and one comparison. So it takes $O(n(s + 1))$ steps. This is short if all values are small integers, and the size of the weights does not matter.

## Rounding the values

The five values have the sum 143, so the table has 144 columns. Now divide each value by 4.1 and round down. We get 8, 5, 7, 3 and 10 with the sum 33, and 34 columns are enough. The rounded values do not tell the full truth. For them the things 1 and 5 have the value 18, and the things 2, 4 and 5 have the value 18 too. The table finds one of the two sets. In the true values this costs at most 1 of 78.

Where does 4.1 come from? Rounding with the unit $K$ loses less than $K$ for each thing, so less than $nK$ in total. We want to lose at most $\varepsilon \operatorname{opt}$. The most valuable thing that fits is a feasible set, so its value $v_{\max}$ is at most $\operatorname{opt}$. Hence $nK = \varepsilon v_{\max}$ is a good choice. For $\varepsilon = \frac12$ this gives $K = \frac12 \cdot \frac{41}{5} = 4.1$.

::: algorithm alg:gopt-knapsack-scheme (Knapsack with rounded values)
Input: $n$ things with rational values $v_i \ge 0$ and weights $w_i \ge 0$, a limit $W \ge 0$, and a rational $\varepsilon$ with $0 < \varepsilon \le 1$.

1. delete each thing with $w_i > W$; if no thing is left or all values are 0, return the empty set
2. let $n$ be the number of the things that are left, $v_{\max}$ their largest value, and $K = \varepsilon v_{\max} / n$
3. compute $v'_i = \lfloor v_i / K \rfloor$ for each thing
4. fill the table @eq:gopt-value-table for the values $v'_i$ and the true weights
5. return a set $S$ with the largest rounded value among the sets of weight at most $W$
:::

::: definition def:gopt-fptas (Fully polynomial time approximation scheme) {lean="none: Mathlib has no approximation algorithms"}
Consider a maximization problem with nonnegative costs. A **fully polynomial time approximation scheme** is an algorithm that gets an instance with a feasible set and a rational number $\varepsilon$ with $0 < \varepsilon \le 1$. It returns a feasible set of cost at least $(1 - \varepsilon) \operatorname{opt}$, and its number of steps is at most a polynomial in the size of the input, which is the instance and $\varepsilon$, and in $1 / \varepsilon$. For a minimization problem the cost is at most $(1 + \varepsilon) \operatorname{opt}$.
:::

So you choose the percentage and pay with time. A scheme with $n^{1/\varepsilon}$ steps is polynomial for each fixed $\varepsilon$, but it is not *fully* polynomial.

::: theorem thm:gopt-knapsack-fptas (A scheme for the knapsack problem) {lean="none: Mathlib has no knapsack problem and no approximation schemes"}
@alg:gopt-knapsack-scheme returns a set $S$ of weight at most $W$ and of value at least $(1 - \varepsilon) \operatorname{opt}$. It takes $O(n^3 / \varepsilon)$ arithmetic steps. So the knapsack problem has a fully polynomial time approximation scheme.
:::

::: proof
*Part 1: the value.* A thing with $w_i > W$ is in no feasible set, so step 1 does not change the problem. If no thing is left or all values are 0, then $\operatorname{opt} = 0$ and the empty set is optimal. Otherwise $v_{\max} > 0$ and $K > 0$. By the choice of $v'_i$,
$$
K v'_i \le v_i < K v'_i + K .
$$
Let $O$ be an optimal set. The set $S$ has the largest rounded value among all feasible sets, and $O$ is one of them. So
$$
v(S) \ge K v'(S) \ge K v'(O) \ge v(O) - \lvert O \rvert K \ge \operatorname{opt} - nK = \operatorname{opt} - \varepsilon v_{\max} .
$$
Here $v(S)$ is the sum of the values of the things in $S$, and $v'(S)$ the sum of the rounded values. The most valuable thing fits, so $v_{\max} \le \operatorname{opt}$. Hence $v(S) \ge (1 - \varepsilon) \operatorname{opt}$.

*Part 2: the steps.* Each rounded value is at most $v_{\max} / K = n / \varepsilon$. So the sum $s$ of the rounded values is at most $n^2 / \varepsilon$, and the table takes $O(n (s + 1)) = O(n^3 / \varepsilon)$ steps. The search for the best column and the walk back take $O(s + n)$ steps more. A binary search finds the integer $v'_i$ between 0 and $n / \varepsilon$ with $O(\log(n / \varepsilon) + 1)$ comparisons of $v_i$ with multiples of $K$. For all things together this is less than the time for the table, up to a constant factor.

The numbers in the table are sums of weights, so they are short. The numbers $K$ and $v'_i$ are short too. Hence the running time is a polynomial in the size of the input and $1 / \varepsilon$.
:::

@fig:gopt-knapsack shows the example. The theorem promises at least half of the best value, so at least 39, and both sets that the table can return have more than 98 percent of it. The bound counts a loss of nearly $K$ for each of the five things, and the best sets have only two or three. For $\varepsilon = \frac{1}{100}$ the unit is $K = 0.082$, and the rounded values are larger than the true ones. Then you should use the true values.

::: figure fig:gopt-knapsack {fig=c7-gopt-knapsack width=0.95}
Left: the values of the five things (hollow bars) and their rounded values times $K = 4.1$ (filled bars). The difference is less than 4.1 for each thing. Right: the least weight for each rounded value that occurs, from the last row of the table. The dashed line is the limit 15. The largest rounded value on or below the line is 18, marked by a square.
:::

Why do we round the values and not the weights? A rounded weight can turn a set that is too heavy into one that seems to fit. A rounded value can only choose a feasible set that is a little worse.

The first algorithm of this kind for the knapsack problem is due to Ibarra and Kim [@ibarrakim1975]. If P is not equal to NP, some NP-hard problems have no such scheme. In @exr:gopt-small-values you show: if the optimal values of a problem are small integers, then a fully polynomial scheme would solve it exactly. The problem of the largest independent set is of this kind.

::: check chk:gopt-knapsack
1. Compute the rounded values of the five things for $\varepsilon = 1$. How many columns has the table?
2. A sixth thing has the value 1000 and the weight 16. What goes wrong if step 1 of @alg:gopt-knapsack-scheme does not delete it?
3. Why may the weights be arbitrary rational numbers, while the table needs integer values?
:::
