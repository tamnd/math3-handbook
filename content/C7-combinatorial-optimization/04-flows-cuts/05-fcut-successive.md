---
title: One shortest path after the other
---

You want to send 4 units from $s$ to $t$, as cheaply as possible. The first unit takes a cheapest path. What does the second one do? It takes a cheapest path in the residual network, where it can also push back what the first one did. This simple plan is correct. The work of this section is to see why, and to keep all searches free of negative costs.

## Three rounds by hand

| arc | $sa$ | $sb$ | $ab$ | $at$ | $bt$ |
| --- | --- | --- | --- | --- | --- |
| capacity | 2 | 2 | 2 | 2 | 3 |
| cost | 1 | 3 | 1 | 4 | 1 |

*Round 1.* The cheapest path is $s, a, b, t$ with the cost 3. It has room for 2 units.

*Round 2.* Now $sa$ and $ab$ are full. The path $s, b, t$ costs 4, and it has room for 1 unit, because $bt$ is full after it.

*Round 3.* The only way is $s, b, a, t$. It goes backward along $ab$, and costs $3 - 1 + 4 = 6$. It takes 1 unit away from $ab$ and sends it along $at$.

The total is $2 \cdot 3 + 1 \cdot 4 + 1 \cdot 6 = 16$. @fig:fcut-successive shows the rounds. The costs of the paths grow: 3, 4, 6. This is no accident, as we shall see. The reverse arc from $b$ to $a$ has the cost $-1$. So the algorithm of Dijkstra cannot run on $D_f$ as it is. The potentials of Chapter 3 repair this.

::: figure fig:fcut-successive {fig=c7-fcut-successive width=0.95}
The three rounds. The number at a vertex is its potential after the round, and the thick arcs are the path of the round. An arc with two numbers shows its flow after the round and its cost. Arcs without flow are dashed. In the third round the path goes backward along the arc $ab$. The potential of $t$ is the cost of the path: 3, 4 and 6.
:::

## The algorithm

::: algorithm alg:fcut-successive (Successive shortest paths) {lean="none: checked by the Go tests"}
Input: a digraph $D$ with capacities $0 \le u \le \infty$ and costs $c$, vertices $s \ne t$, an amount $k \ge 0$, and a function $\pi$ with $c_\pi(a) \ge 0$ for each arc $a$ with $u(a) > 0$.

1. Put $f = 0$.
2. While the value of $f$ is less than $k$:
   1. Find the distances $d(v)$ from $s$ in $D_f$ for the costs $c_\pi$ with @alg:dijkstra. If $d(t) = \infty$, stop: there is no flow of value $k$.
   2. Add $\min(d(v), d(t))$ to $\pi(v)$ for each vertex $v$.
   3. Send as much as possible along a shortest path from $s$ to $t$ that was found, but not more than what is missing to $k$.
3. Return $f$ and $\pi$.
:::

If all costs are nonnegative, start with $\pi = 0$. If there are negative costs and no negative cycle, one run of the algorithm of Bellman and Ford gives the first $\pi$ (@thm:gra-bellman-ford). In step 2.2 some vertices can have $d(v) = \infty$. They get $d(t)$ added, as in the proof of @thm:spst-duality.

::: theorem thm:fcut-successive (Successive shortest paths) {lean="none: Mathlib has no network flows; checked by the Go tests"}
After each round of @alg:fcut-successive the flow $f$ has the smallest cost among all flows from $s$ to $t$ with the same value, and $\pi$ is a feasible potential for $D_f$. The costs $c(P)$ of the paths never fall from one round to the next. If the capacities and $k$ are integers, then all flows are integral and there are at most $k$ rounds. With a simple form of @alg:dijkstra each round needs $O(n^2 + m)$ steps.
:::

::: proof
At the start $\pi$ is a feasible potential for $D_f = D_0$, which has only the arcs with $u(a) > 0$. Let $\pi$ be feasible for $D_f$ before a round. So $c_\pi \ge 0$, and Dijkstra's algorithm is correct. Let $d'(v) = \min(d(v), d(t))$ and $\pi' = \pi + d'$. The computation after @eq:spst-cut-off shows $d'(w) - d'(v) \le c_\pi(e)$ for each residual arc $e = (v, w)$. So $c_{\pi'}(e) = c_\pi(e) + d'(v) - d'(w) \ge 0$, and $\pi'$ is feasible for $D_f$ too.

On the shortest path $P$ all distances are at most $d(t)$, since $c_\pi \ge 0$. So $d' = d$ on $P$. Each arc $e = (v, w)$ of $P$ has $d(w) = d(v) + c_\pi(e)$, and hence $c_{\pi'}(e) = 0$. When we send flow along $P$, the only new residual arcs are the reverse arcs of the arcs of $P$. Their reduced cost is $-0 = 0$. So $\pi'$ is feasible for the new residual network. By @thm:fcut-optimality the new flow is cheapest for its value.

By @eq:spst-telescope, $c(P) = \pi'(t) - \pi'(s)$. The value $\pi(s)$ never changes, because $d(s) = 0$, and $\pi(t)$ never falls. So the costs $c(P)$ never fall.

If $d(t) = \infty$, then $D_f$ has no path from $s$ to $t$, and $f$ is a largest flow by @thm:flw-max-flow-min-cut. So no flow of value $k$ exists. For integral data all amounts are integers, so each round adds at least 1 to the value.
:::

In the example the potentials are $(0, 1, 2, 3)$ for $s, a, b, t$ after the first round, then $(0, 2, 3, 4)$ and $(0, 2, 3, 6)$. In the third round $a$ and $b$ do not move, although nothing is wrong with them: their distances for the reduced costs are 0, and only $t$ has the distance 2.

The theorem says more than we asked for. *One run gives a cheapest flow for each value on the way.* Let $\gamma(k)$ be the smallest cost of a flow of value $k$. The function $\gamma$ is linear during a round, with the slope $c(P)$, and the slopes never fall. So $\gamma$ is convex: each further truck is at least as expensive as the one before.

Here is one round in Go. The function `dijkstra` returns the distances for the reduced costs and the last arc on the way to each vertex.

```go file=examples/C7/flows/mincost.go region=successive
dist, last := r.dijkstra(s, pot) // distances for the reduced costs
if dist[t] == Infinite {
    break
}
for v := range pot {
    pot[v] += min(dist[v], dist[t])
}
x := value
for v := t; v != s; v, _ = r.Ends(last[v]) {
    x = min(x, r.Room[last[v]])
}
for v := t; v != s; v, _ = r.Ends(last[v]) {
    r.Push(last[v], x)
}
value -= x
```

::: pitfall pit:fcut-many-rounds (The number of rounds)
The bound of $k$ rounds is not polynomial, since $k$ has only about $\log_2 k$ digits. Take the network of @fig:flw-slow with all costs 0. All paths are shortest then. If the ties are broken badly, the algorithm needs $2C$ rounds for the capacities $C$ and 1. For real capacities it need not stop at all with bad ties. When the value is small, as in the next example, the bound is excellent.
:::

## Assignments

Three workers do three jobs, one each. The table has the hours that each worker needs.

| | job 1 | job 2 | job 3 |
| --- | --- | --- | --- |
| worker 1 | 3 | 1 | 4 |
| worker 2 | 5 | 2 | 6 |
| worker 3 | 4 | 4 | 8 |

If you always take the smallest number that is left, you choose 1, then 4 in the third row, and then 6. The sum is 11. Is there something better? In general let $C = (c_{ij})$ be an $n \times n$ matrix of real numbers. The *assignment problem* asks for a permutation $\sigma$ with the smallest sum $\sum_i c_{i\sigma(i)}$.

Build a network with an arc of capacity 1 and cost 0 from $s$ to each worker, an arc of capacity 1 and cost $c_{ij}$ from the worker $i$ to the job $j$, and an arc of capacity 1 and cost 0 from each job to $t$. The integral flows of value $n$ are exactly the assignments. By @thm:fcut-successive the algorithm finds a cheapest flow of value $n$, and it is integral. So it is a cheapest assignment. Each round adds exactly 1 to the value. *The assignment problem needs $n$ shortest paths,* and with the simple form of @alg:dijkstra this is $O(n^3)$ steps in total. The costs can be negative. We start with $\pi = 0$ at $s$ and the workers, with $\pi(j) = \min_i c_{ij}$ at the job $j$, and with $\pi(t) = \min_j \pi(j)$. All arcs have nonnegative reduced costs then.

::: example ex:fcut-assignment (Three workers)
The first round uses the cheapest entry, worker 1 for job 2, with the cost 1. In the second round worker 3 takes job 1, with the cost 4. In the third round worker 2 takes job 2, and worker 1 moves from job 2 to job 3. This path costs $2 - 1 + 4 = 5$. The sum is $1 + 4 + 5 = 10$: worker 1 does job 3, worker 2 does job 2 and worker 3 does job 1. The entries are $4 + 2 + 4$.

The final potentials prove that 10 is best. They are 1, 0, 0 for the workers and 4, 2, 5 for the jobs. For each entry $\pi(j) - \pi(i) \le c_{ij}$. An assignment uses each row and each column once, so its sum is at least $(4 + 2 + 5) - (1 + 0 + 0) = 10$.
:::

This certificate needs no flow at all: numbers for the rows and columns, one inequality for each entry, and one sum. Chapter 6 uses the same kind of certificate for matchings in graphs that are not bipartite.

::: check chk:fcut-successive
1. How much does it cost to send 3 units in the example with the three rounds? And why is there no flow of value 5?
2. In @ex:fcut-assignment worker 2 needs only 3 hours for job 1 now. What is the best sum, and which certificate proves it?
3. Why does step 2.2 of @alg:fcut-successive add $\min(d(v), d(t))$ and not $d(v)$? Give two reasons.
:::
