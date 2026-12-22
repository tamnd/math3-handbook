---
title: Greedy choices
---

## Interval scheduling

We are given $n$ requests. Request $i$ is a half-open interval $[s_i, f_i)$ of time, with the start $s_i$ less than the finish $f_i$. Two requests are compatible if their intervals are disjoint, that is, if one finishes before or when the other starts. The problem of **interval scheduling** asks for a largest set of pairwise compatible requests. In @fig:grd-opening the answer has six requests.

A greedy rule picks one request, removes the requests that overlap it, and repeats. Several rules come to mind. The request that starts first can be long and block all the others. The shortest request can overlap two requests that are compatible with each other. @exr:grd-earliest-start and @exr:grd-shortest give small inputs where these two rules fail. The rule that works picks the request that finishes first. It leaves the hall free as early as possible for the rest.

::: algorithm alg:grd-interval-scheduling (Earliest finish time)
Input: intervals $[s_1, f_1), \dots, [s_n, f_n)$.

1. sort the intervals so that $f_1 \le f_2 \le \dots \le f_n$
2. set $A = \emptyset$ and $\ell = -\infty$, the finish time of the last interval in $A$
3. for $i = 1, \dots, n$:
4. $\quad$ if $s_i \ge \ell$: add $i$ to $A$ and set $\ell = f_i$
5. return $A$
:::

The sort takes $O(n \log n)$ steps and the loop $O(n)$ steps. Each interval in $A$ starts at or after the finish of the one before, so $A$ is pairwise compatible. The Go function `Schedule` runs the loop on the indices in the sorted order.

```go file=examples/D12/greedy/intervals.go region=schedule
var chosen []int
last := -1 << 62        // the finish time of the last chosen interval
for _, i := range idx { // the intervals by increasing finish time
    if iv[i].S >= last { // compatible with all chosen intervals
        chosen = append(chosen, i)
        last = iv[i].F
    }
}
```

## The greedy solution stays ahead

Why is $A$ as large as possible? Compare $A$ with any other compatible set $O$. List both sets by finish time. The greedy rule makes the $r$-th interval of $A$ finish no later than the $r$-th interval of $O$, for each $r$. So $A$ stays ahead of $O$ at each step, and $O$ cannot have an interval more than $A$. @fig:grd-stays-ahead shows two optimal sets of four intervals. The greedy set finishes one unit earlier at each step.

::: figure fig:grd-stays-ahead {fig=d12-grd-stays-ahead width=0.95}
The intervals $a = [0, 2)$, $b = [1, 3)$, $c = [2, 5)$, $d = [3, 6)$, $e = [5, 8)$, $f = [6, 9)$, $g = [8, 10)$ and $h = [9, 11)$. The earliest finish time picks $a, c, e, g$. The set $b, d, f, h$ is also optimal. The dashed lines join the $r$-th finish times, and the greedy one is never later.
:::

::: theorem thm:grd-interval-scheduling (The earliest finish time is optimal)
Let $A = \{i_1, \dots, i_k\}$ be the output of @alg:grd-interval-scheduling, with $f_{i_1} \le \dots \le f_{i_k}$, and let $O = \{j_1, \dots, j_m\}$ be any set of pairwise compatible intervals, with $f_{j_1} \le \dots \le f_{j_m}$. Then $f_{i_r} \le f_{j_r}$ for $r = 1, \dots, \min(k, m)$, and $m \le k$. So $A$ is a largest compatible set.
:::

::: proof
The intervals of $O$ are disjoint, so in the order by finish time each one starts at or after the finish of the one before: $s_{j_r} \ge f_{j_{r-1}}$.

We prove $f_{i_r} \le f_{j_r}$ by induction on $r$. For $r = 1$, the algorithm adds the first interval of the sorted list, which has the least finish time of all, so $f_{i_1} \le f_{j_1}$. Let $r \ge 2$ and assume $f_{i_{r-1}} \le f_{j_{r-1}}$. Then $s_{j_r} \ge f_{j_{r-1}} \ge f_{i_{r-1}}$, and so $f_{j_r} > s_{j_r} \ge f_{i_{r-1}}$. Thus $j_r$ comes after $i_{r-1}$ in the sorted order. When the loop reaches $j_r$, there are two cases. If the loop added an interval after $i_{r-1}$ and before $j_r$, this interval is $i_r$, and $f_{i_r} \le f_{j_r}$ by the sorted order. If not, then $\ell = f_{i_{r-1}} \le s_{j_r}$, so $j_r$ passes the test of line 4 and $i_r = j_r$. In both cases $i_r$ exists and $f_{i_r} \le f_{j_r}$.

The induction runs for $r = 1, \dots, m$, and it shows that $i_r$ exists for each of these $r$. So $m \le k$.
:::

::: lean thm:grd-interval-scheduling
:::

The proof shows more than the size. The greedy set finishes its $r$-th request as early as any compatible set can. This form of proof is a stays-ahead argument. We find a measure of progress, here the finish time of the $r$-th choice. Then we prove by induction that the greedy solution is ahead in this measure after each step.

## What a greedy algorithm is

A **greedy algorithm** builds a solution in steps. At each step it makes the choice that is best by a fixed local rule, and it never undoes a choice. D1 met one such algorithm in greedy colouring (@alg:greedy-coloring), which gives each vertex the least colour not yet used by its neighbours. It uses at most $\Delta + 1$ colours (@thm:greedy-bound), but it need not use the fewest. Kruskal's and Prim's algorithms (@alg:kruskal, @alg:prim) are greedy too, and they are optimal.

A proof that a greedy algorithm is optimal has two parts, in one form or another.

1. The greedy choice is safe: some optimal solution contains the first choice of the algorithm.
2. The rest is a smaller problem of the same kind: an optimal solution of the problem that remains after the first choice, together with that choice, is optimal for the whole problem.

For interval scheduling, the first part says that some optimal set contains the interval $i_1$ that finishes first. Indeed, in any optimal set $O$ we can replace $j_1$ by $i_1$: the interval $i_1$ finishes no later than $j_1$, so it is compatible with $j_2, \dots, j_m$. The second part says that the problem that remains is interval scheduling on the intervals with $s_i \ge f_{i_1}$. Induction on $n$ then proves @thm:grd-interval-scheduling a second time. The stays-ahead argument packs the two parts into one induction. The exchange arguments of @sec:grd-exchange prove the first part by a swap.

::: check chk:grd-greedy
1. Run @alg:grd-interval-scheduling on $[0, 3)$, $[1, 2)$, $[2, 6)$, $[3, 5)$, $[4, 7)$, $[5, 8)$. Which intervals does it pick?
2. Give three intervals for which the rule "pick the interval that starts last, and repeat" is optimal, and explain why this rule is always optimal.
3. In the proof of @thm:grd-interval-scheduling, where do we use that the intervals of $O$ are pairwise compatible?
:::
