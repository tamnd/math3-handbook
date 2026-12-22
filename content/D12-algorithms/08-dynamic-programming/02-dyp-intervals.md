---
title: Weighted interval scheduling
---

## Values on the requests

Chapter 7 chose a largest set of disjoint intervals by the earliest finish time (@alg:grd-interval-scheduling). Now each request $j$ has a value $v_j > 0$, such as the rent that it pays, and the hall wants the largest total value. The input is $n$ half-open intervals $[s_j, f_j)$ with values $v_j$, and the goal is a set of pairwise disjoint intervals with the largest sum of values.

No greedy rule is known to work. @fig:dyp-weighted-intervals shows eight requests. The earliest finish time takes the requests 1, 4 and 6, with the value $7 + 6 + 3 = 16$. The largest value first takes 2 and then 8, again 16. The best set is $\{1, 4, 8\}$ with the value 20. A choice that looks good early can block a later request of high value, and only a comparison of the two cases settles it.

::: figure fig:dyp-weighted-intervals {fig=d12-dyp-weighted-intervals width=0.95}
Eight requests, numbered by finish time, with the values $v_j$. A dashed line joins the start of request $j$ to the end of request $p(j)$, the last request that finishes by $s_j$. The columns give $v_j$, $p(j)$ and $\mathrm{OPT}(j)$. The best set $\{1, 4, 8\}$, in the accent colour, has the value 20.
:::

## The recurrence

Number the requests so that $f_1 \le f_2 \le \dots \le f_n$. For each $j$, let $p(j)$ be the largest $i < j$ with $f_i \le s_j$, or 0 if there is none. The requests $1, \dots, p(j)$ are exactly the requests before $j$ that finish by the start of $j$, since the finish times increase. Let $\mathrm{OPT}(j)$ be the largest value of a set of disjoint requests among $1, \dots, j$, with $\mathrm{OPT}(0) = 0$. The subproblems are the $n + 1$ prefixes.

::: proposition prop:dyp-weighted-intervals (The recurrence for weighted intervals)
For $j = 1, \dots, n$,
$$
\mathrm{OPT}(j) = \max\bigl(\mathrm{OPT}(j - 1),\ v_j + \mathrm{OPT}(p(j))\bigr).
$$
:::

::: proof
Both terms are values of sets among $1, \dots, j$. A set for $\mathrm{OPT}(j - 1)$ is one. A best set among $1, \dots, p(j)$, together with $j$, is another, since all its requests finish by $s_j$. So $\mathrm{OPT}(j)$ is at least the maximum.

For the other direction, let $O$ be a best set among $1, \dots, j$. If $j \notin O$, then $O$ lies in $1, \dots, j - 1$, and its value is at most $\mathrm{OPT}(j - 1)$. If $j \in O$, take any other request $i \in O$. Then $i < j$, so $f_i \le f_j$. The two are disjoint, so $f_i \le s_j$ or $f_j \le s_i$. The second would give $f_j \le s_i < f_i \le f_j$, which is false. So $f_i \le s_j$ and $i \le p(j)$. Thus $O \setminus \{j\}$ is a set among $1, \dots, p(j)$, its value is at most $\mathrm{OPT}(p(j))$, and the value of $O$ is at most $v_j + \mathrm{OPT}(p(j))$.
:::

::: lean prop:dyp-weighted-intervals
:::

The proof has the form of all proofs in this chapter. The last request is either in an optimal solution or not. In each case the rest of the solution is a solution of a subproblem, and it must be an optimal one, or a better one could replace it.

::: algorithm alg:dyp-weighted-intervals (Weighted interval scheduling)
Input: requests $[s_j, f_j)$ with values $v_j > 0$.

1. sort the requests so that $f_1 \le \dots \le f_n$
2. for $j = 1, \dots, n$: find $p(j)$ by binary search for $s_j$ among $f_1, \dots, f_{j-1}$
3. set $M[0] = 0$, and for $j = 1, \dots, n$ set $M[j] = \max(M[j-1], v_j + M[p(j)])$
4. set $j = n$ and $A = \emptyset$; while $j > 0$:
5. $\quad$ if $v_j + M[p(j)] \ge M[j - 1]$: add $j$ to $A$ and set $j = p(j)$
6. $\quad$ else set $j = j - 1$
7. return $M[n]$ and $A$
:::

The sort and the $n$ binary searches take $O(n \log n)$ steps. The table and the walk back take $O(n)$ steps, since each entry uses two earlier entries. In @fig:dyp-weighted-intervals the table is $7, 9, 9, 13, 13, 16, 18, 20$. The walk back starts at $j = 8$: $v_8 + M[4] = 7 + 13 = 20 \ge 18$, so request 8 is in and $j = p(8) = 4$. Then $6 + M[1] = 13 \ge 9$, so 4 is in and $j = 1$, and $7 + 0 \ge 0$ puts 1 in. The set is $\{1, 4, 8\}$.

The Go function `WeightedIntervals` sorts the indices by finish time and finds $p(j)$ with `sort.Search`. The listing is the table and the walk back.

```go file=examples/D12/dynprog/intervals.go region=weighted-intervals
opt := make([]int, n+1) // opt[j] is the best value of the first j jobs
for j := 1; j <= n; j++ {
    opt[j] = max(opt[j-1], jobs[idx[j-1]].V+opt[p[j]])
}
var chosen []int
for j := n; j > 0; { // walk back through the table
    if jobs[idx[j-1]].V+opt[p[j]] >= opt[j-1] { // job j is in an optimal set
        chosen = append(chosen, idx[j-1])
        j = p[j]
    } else {
        j--
    }
}
```

The walk back is correct because of the proof of @prop:dyp-weighted-intervals. If $v_j + M[p(j)] \ge M[j-1]$, then some best set among $1, \dots, j$ contains $j$, and the rest of it is a best set among $1, \dots, p(j)$. Otherwise no best set contains $j$. So a second table of choices is not needed: the walk compares the same two numbers again.

## Segmented least squares

The same subproblems solve a problem of fitting. Points $(x_1, y_1), \dots, (x_n, y_n)$ with $x_1 < \dots < x_n$ are to be fitted by a curve made of line segments. Each segment fits a run of consecutive points by least squares and adds a penalty $c > 0$. With $e(i, j)$ the least squared error of one line through the points $i, \dots, j$, the best cost of the first $j$ points satisfies
$$
\mathrm{OPT}(j) = \min_{1 \le i \le j} \bigl(e(i, j) + c + \mathrm{OPT}(i - 1)\bigr), \qquad \mathrm{OPT}(0) = 0,
$$
since the last segment covers the points $i, \dots, j$ for some $i$. Here each subproblem looks at $j$ choices, not two. Once the $n(n+1)/2$ errors $e(i, j)$ are known, the table takes $O(n^2)$ steps by @prop:dyp-memo-cost.

::: check chk:dyp-intervals
1. Requests $[0, 3)$, $[2, 5)$, $[4, 7)$, $[6, 9)$ have the values $2, 5, 3, 5$. Find $p(j)$, the table and a best set.
2. Why does @alg:dyp-weighted-intervals sort by finish time and not by start time?
3. With all values $v_j = 1$, does the walk back give the same set as @alg:grd-interval-scheduling?
:::
