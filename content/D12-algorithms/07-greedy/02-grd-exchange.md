---
title: Exchange arguments
---

## Interval partitioning

Now the hall has many rooms, and every request must get one. Two requests in one room must be compatible. How many rooms are needed? The depth of a set of intervals is the largest number of intervals that contain one point of time. If $d$ intervals contain the time $t$, they need $d$ different rooms, so at least the depth is needed. The intervals of @fig:grd-opening have depth 4: the intervals $3, 5, 6, 7$ all contain the time $6.5$. A greedy rule meets this bound.

::: algorithm alg:grd-interval-partitioning (Interval partitioning)
Input: intervals $[s_1, f_1), \dots, [s_n, f_n)$.

1. sort the intervals so that $s_1 \le s_2 \le \dots \le s_n$, and let $H$ be an empty min-heap of rooms, keyed by the finish time of the last interval in the room
2. for $i = 1, \dots, n$:
3. $\quad$ if $H$ is not empty and its least key is at most $s_i$: remove that room from $H$, put $i$ in it, and insert it again with the key $f_i$
4. $\quad$ otherwise: open a new room, put $i$ in it, and insert it into $H$ with the key $f_i$
5. return the rooms
:::

::: proposition prop:grd-interval-partitioning (Rooms equal the depth) {lean="none: the proof follows the greedy assignment of rooms in the order of the start times, and it is long"}
@alg:grd-interval-partitioning gives each interval a room so that the intervals in each room are pairwise compatible. The number of rooms equals the depth $d$, which is the least possible. The algorithm runs in $O(n \log n)$ steps.
:::

::: proof
The key of a room is the finish of its last interval. On line 3 the new interval starts at or after this finish, so it is compatible with the last interval of the room. The earlier intervals of the room finish even earlier, since the room gets its intervals in increasing order of start time. So each room holds compatible intervals.

Suppose that line 4 opens the room number $k + 1$ for the interval $i$. Then all $k$ rooms have a key greater than $s_i$. The last interval of each room started at or before $s_i$, by the order of the starts, and it finishes after $s_i$. So these $k$ intervals and the interval $i$ all contain the time $s_i$, and $k + 1 \le d$. Thus the algorithm opens at most $d$ rooms. Each room holds compatible intervals, so it holds at most one of the $d$ intervals that contain a point of depth $d$. Thus there are at least $d$ rooms. The sort takes $O(n \log n)$ steps, and each step of the loop makes $O(1)$ heap operations of $O(\log n)$ steps each (@prop:dst-heap-ops).
:::

@fig:grd-rooms shows the four rooms for the intervals of @fig:grd-opening. In the Go function `Partition`, the heap holds pairs of a finish time and a room number.

::: figure fig:grd-rooms {fig=d12-grd-rooms width=0.95}
The rooms that @alg:grd-interval-partitioning gives to the twelve intervals of @fig:grd-opening, one row per room. The dashed line at the time $6.5$ meets four intervals, so the depth is 4, and the algorithm opens four rooms.
:::

```go file=examples/D12/greedy/intervals.go region=partition
assign := make([]int, len(iv))
h := &rooms{}
for _, i := range idx { // the intervals by increasing start time
    if h.Len() > 0 && (*h)[0].free <= iv[i].S { // the room that frees first is free
        r := heap.Pop(h).(room)
        assign[i] = r.id
        heap.Push(h, room{iv[i].F, r.id})
    } else { // open a new room
        assign[i] = h.Len()
        heap.Push(h, room{iv[i].F, h.Len()})
    }
}
```

Interval partitioning is the colouring of an interval graph: the vertices are the intervals, and two vertices are adjacent when the intervals overlap. The algorithm is greedy colouring (@alg:greedy-coloring) in the order of the starts, and the depth is the size of the largest clique. So interval graphs need only as many colours as their largest clique.

## Lateness

One machine must run $n$ jobs, one at a time and without breaks. Job $j$ needs the time $p_j > 0$ and has the deadline $d_j$. A schedule is an order of the jobs. It starts at time 0, and job $j$ finishes at the time $C_j$, the sum of the times of the jobs up to and including $j$.

::: definition def:grd-lateness (Lateness)
The lateness of job $j$ in a schedule is $L_j = \max(0, C_j - d_j)$. The maximum lateness of the schedule is $L_{\max} = \max_j L_j$. A pair of jobs is an inversion if $i$ runs before $j$ but $d_i > d_j$.
:::

::: lean def:grd-lateness
:::

The rule earliest deadline first (EDF) runs the jobs in increasing order of deadline, and it ignores the times $p_j$. It takes $O(n \log n)$ steps for the sort.

::: algorithm alg:grd-edf (Earliest deadline first)
Input: jobs with times $p_j$ and deadlines $d_j$.

1. sort the jobs so that $d_1 \le d_2 \le \dots \le d_n$
2. run the jobs in this order from time 0, without breaks
:::

```go file=examples/D12/greedy/lateness.go region=edf
order := make([]int, len(jobs))
for i := range order {
    order[i] = i
}
slices.SortStableFunc(order, func(a, b int) int { return jobs[a].D - jobs[b].D })
```

The proof that EDF is optimal uses a new method. Take any optimal schedule. Change it, step by step, into the greedy schedule. Each step swaps two jobs, and no step makes the schedule worse. At the end the greedy schedule is as good as the optimal one. A proof of this form is an **exchange argument**.

::: theorem thm:grd-lateness (Earliest deadline first is optimal) {lean="none: this library has lateness and inversions, but not the exchange argument that removes the inversions"}
The schedule of @alg:grd-edf has the least maximum lateness among all schedules.
:::

::: proof
We need two facts. First, all schedules without inversions have the same maximum lateness. Such schedules differ only in the order of jobs with equal deadlines. The jobs with one deadline $d$ run in one block, and the block finishes at the same time in each order. The largest lateness in the block is that of its last job, $\max(0, C - d)$ for the end $C$ of the block. So $L_{\max}$ is the same.

Second, if a schedule has an inversion, it has an inversion of two adjacent jobs. Indeed, if the deadlines do not decrease at any step between $i$ and $j$, then $d_i \le d_j$. Let $i$ run directly before $j$ with $d_i > d_j$, and swap them. The other jobs keep their finish times. The job $j$ now finishes earlier, so its lateness does not grow. The job $i$ now finishes at the old time $C_j$, so its new lateness is $\max(0, C_j - d_i) \le \max(0, C_j - d_j)$, the old lateness of $j$. So $L_{\max}$ does not grow, and the number of inversions falls by one.

Now start with an optimal schedule and swap adjacent inversions until none is left. This takes at most $\binom{n}{2}$ swaps, and the result is still optimal. It has no inversions, and neither has the EDF schedule. By the first fact the two have the same maximum lateness.
:::

@fig:grd-lateness shows one swap. The job $x$ with the deadline 6 runs before the job $y$ with the deadline 4. After the swap, $y$ is on time and $x$ finishes at the old finish of $y$, which is within its deadline.

::: figure fig:grd-lateness {fig=d12-grd-lateness width=0.95}
The jobs $a$, $x$ and $y$ have the times $1, 3, 2$ and the deadlines $2, 6, 4$, marked above each row. In the order $a, x, y$ the pair $x, y$ is an inversion, and $y$ is late by 2. After the swap the order is $a, y, x$, and no job is late.
:::

## Smith's rule

Now each job has a weight $w_j > 0$, and the goal is the least weighted sum $\sum_j w_j C_j$ of the finish times. With all weights 1, this is the mean time a job waits for its result, and the shortest job should run first. In general, the ratio $p_j / w_j$ decides.

::: proposition prop:grd-smith (Smith's rule) {lean="none: the proof needs an exchange argument on schedules with weights, which this library has not stated yet"}
A schedule has the least weighted sum $\sum_j w_j C_j$ exactly when it runs the jobs in increasing order of $p_j / w_j$, with any order among jobs of equal ratio.
:::

::: proof
Let $i$ run directly before $j$ in a schedule, and swap them. The jobs before and after the pair keep their finish times. The finish of $i$ grows by $p_j$ and the finish of $j$ falls by $p_i$. So the sum changes by $w_i p_j - w_j p_i$. This is negative exactly when $p_i / w_i > p_j / w_j$.

So an optimal schedule has no adjacent pair with $p_i / w_i > p_j / w_j$, and therefore it runs the jobs in increasing order of the ratio. Two schedules in this order differ only within the blocks of equal ratio. A swap of two adjacent jobs of equal ratio does not change the sum, and such swaps turn one order of a block into any other. So all schedules in this order have the same sum, which is then the least.
:::

The Go function `SmithOrder` compares $p_a w_b$ with $p_b w_a$, so it needs no division. EDF and Smith's rule are both exchange arguments on adjacent pairs, but the two rules look at different data. EDF ignores the times, and Smith's rule ignores the deadlines. @exr:grd-smith-exchange applies the same swap to other goals.

::: check chk:grd-exchange
1. Find the depth of $[0, 4)$, $[1, 3)$, $[2, 5)$, $[3, 6)$, $[5, 7)$ and the rooms that @alg:grd-interval-partitioning gives.
2. Three jobs have the times $2, 1, 3$ and the deadlines $4, 2, 3$. Find the EDF schedule and its maximum lateness.
3. Two jobs have $p = 3, w = 1$ and $p = 1, w = 2$. Which runs first by Smith's rule, and what is the weighted sum?
:::
