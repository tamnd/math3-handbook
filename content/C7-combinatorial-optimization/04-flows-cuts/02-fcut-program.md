---
title: The flow program
---

Here is a small network with four vertices, and a list of heights.

| arc | $s \to a$ | $s \to b$ | $a \to b$ | $a \to t$ | $b \to t$ |
| --- | --- | --- | --- | --- | --- |
| capacity | 4 | 2 | 2 | 1 | 3 |
| rise of the height | $0.4$ | $0.7$ | $0.3$ | $0.6$ | $0.3$ |

The heights are 0 at $s$, $0.4$ at $a$, $0.7$ at $b$ and 1 at $t$. Let a flow of value $k$ go from $s$ to $t$. Each unit climbs from the height 0 to the height 1. All together the flow climbs $k$. But the arc $s \to a$ can lift at most 4 units by $0.4$, and so on. So
$$ k \le 4 \cdot 0.4 + 2 \cdot 0.7 + 2 \cdot 0.3 + 1 \cdot 0.6 + 3 \cdot 0.3 = 5.1 . $$
Heights give a bound for each flow. This section asks which heights give the best bound, and the answer is: heights that are only 0 and 1. They are cuts.

## Networks with names for the arcs

In this chapter $D = (V, A)$ is a finite digraph with $n$ vertices and $m$ arcs. Each arc $a$ has a capacity $u(a) \ge 0$. From @sec:fcut-costs on it also has a cost $c(a)$. D12 writes $c$ for the capacities (@def:flw-network). *In C7 the letter $c$ always means costs, and $u$ means capacities.* Parallel arcs, loops, and arcs in both directions between two vertices are allowed. We name the arcs and not the pairs of vertices, because two parallel arcs can have different costs.

A [[network-flow|flow]] from $s$ to $t$ is a function $f$ on the arcs with $0 \le f(a) \le u(a)$ and with conservation at each vertex $v \ne s, t$. For any function $f$ on the arcs, let $f(B)$ be the sum of $f$ over a set $B$ of arcs. The *excess* of $v$ is what arrives minus what leaves:
$$ \operatorname{ex}_f(v) = f(\delta^-(v)) - f(\delta^+(v)) . $$ {#eq:fcut-excess}
Conservation says $\operatorname{ex}_f(v) = 0$, and the value of a flow is $-\operatorname{ex}_f(s) = \operatorname{ex}_f(t)$. The capacity of an $s$-$t$ cut $U$, with $s \in U$ and $t \notin U$, is $u(\delta^+(U))$. If you delete the loops and add up parallel arcs, you have a network of D12 with the same values and the same cuts. So the theorems of D12 hold here.

The [[residual-network|residual network]] $D_f$ also uses names. For each arc $a = (v, w)$ with $f(a) < u(a)$ it has the *forward arc* $a$ from $v$ to $w$ with the room $u(a) - f(a)$. For each arc $a$ with $f(a) > 0$ it has the *reverse arc* $\bar a$ from $w$ to $v$ with the room $f(a)$. To send $x$ units along a forward arc means to raise $f(a)$ by $x$, and to send them along $\bar a$ means to lower $f(a)$ by $x$. D12 adds the room of all arcs from $v$ to $w$ (@def:flw-residual). We keep them apart.

## The dual

Write the largest flow as a linear program, with one unknown $f(a)$ for each arc:
$$ \max\ f(\delta^+(s)) - f(\delta^-(s)) \quad \text{subject to} \quad \operatorname{ex}_f(v) = 0 \ (v \ne s, t), \quad 0 \le f \le u . $$ {#eq:fcut-primal}
Assume that all capacities are finite. The rules of @prop:pldy-duality give an unknown $y(a) \ge 0$ for each capacity and a free unknown $p(v)$ for each inner vertex. Put $\pi(v) = 1 - p(v)$ for the inner vertices, $\pi(s) = 0$ and $\pi(t) = 1$. Then the constraint for the arc $a = (v, w)$ is $\pi(w) - \pi(v) \le y(a)$, and the dual is
$$ \min\ \sum_{a \in A} u(a)\, y(a) \quad \text{subject to} \quad y \ge 0, \quad \pi(s) = 0, \ \pi(t) = 1, \quad \pi(w) - \pi(v) \le y(a) . $$ {#eq:fcut-dual}
So $\pi$ is a feasible potential for the lengths $y$, and it lifts $t$ by 1 over $s$. By @thm:spst-duality we can also say it without $\pi$: *choose lengths $y \ge 0$ so that each path from $s$ to $t$ has at least the length 1, and make $\sum u(a) y(a)$ small.* We call a feasible pair $(\pi, y)$ a *fractional cut*. An $s$-$t$ cut $U$ is a special case: put $\pi = 0$ on $U$ and $\pi = 1$ outside, and $y(a) = 1$ for the arcs that leave $U$.

In the example $y$ is the rise of the height, and the value is $5.1$. Now cut the network at a height $\theta$. Below $\theta$ is the set $U_\theta$ of the vertices with $\pi(v) < \theta$.

| height | set $U_\theta$ | arcs that leave it | capacity |
| --- | --- | --- | --- |
| $0 < \theta \le 0.4$ | $\{s\}$ | $sa$, $sb$ | 6 |
| $0.4 < \theta \le 0.7$ | $\{s, a\}$ | $sb$, $ab$, $at$ | 5 |
| $0.7 < \theta \le 1$ | $\{s, a, b\}$ | $at$, $bt$ | 4 |

If $\theta$ is a random height, uniform between 0 and 1, then the expected capacity is $0.4 \cdot 6 + 0.3 \cdot 5 + 0.3 \cdot 4 = 5.1$. This is the value of the fractional cut. One of the three cuts must be at most as expensive as the mean, and here it is the last one with 4. @fig:fcut-threshold shows the heights.

::: figure fig:fcut-threshold {fig=c7-fcut-threshold width=0.75}
The fractional cut of the example. The vertical position of a vertex is its height $\pi(v)$, and the number at an arc is its capacity. The dashed line at the height $0.55$ separates $s$ and $a$ from $b$ and $t$. The three thick arcs cross it upward, and their capacities add up to 5.
:::

::: theorem thm:fcut-lp-duality (A cut from a fractional cut) {lean="none: Mathlib has no network flows; checked by the Go tests"}
Let $D$ be a digraph with finite capacities $u \ge 0$, and let $s \ne t$. Let $(\pi, y)$ be a fractional cut, and let $\theta$ be uniform in $(0, 1]$. Then $U_\theta = \{ v : \pi(v) < \theta \}$ is always an $s$-$t$ cut, and
$$ \mathbb{E}\, u(\delta^+(U_\theta)) \le \sum_{a \in A} u(a)\, y(a) . $$
So for some $\theta$ the cut $U_\theta$ is not more expensive than $(\pi, y)$. The dual @eq:fcut-dual has an optimal solution that is a cut, and its value is the largest value of a flow.
:::

::: proof
Since $0 < \theta \le 1$, the set $U_\theta$ contains $s$ and does not contain $t$. The arc $a = (v, w)$ leaves $U_\theta$ exactly if $\pi(v) < \theta \le \pi(w)$. The numbers $\theta$ with this property form an interval of length at most $\max(0, \pi(w) - \pi(v)) \le y(a)$. So $a$ leaves $U_\theta$ with a probability of at most $y(a)$. Multiply by $u(a)$ and add over all arcs. This is the inequality. A random number is at most its expected value for some outcome, so a cut $U_\theta$ with $u(\delta^+(U_\theta)) \le \sum u(a) y(a)$ exists.

There are finitely many cuts. Let $U$ be a cheapest one. By what we proved, no fractional cut is cheaper than $U$, so $U$ is optimal for the dual. The program @eq:fcut-primal is feasible, since $f = 0$ is a flow, and its value is at most $u(\delta^+(s))$. By @prop:pldy-duality both programs have optimal solutions with the same value. Hence the largest value of a flow is $u(\delta^+(U))$.
:::

This proves @thm:flw-max-flow-min-cut again, by duality and without augmenting paths. The two proofs give different things. The algorithms of D12 find the flow and the cut. The new proof shows that *each* fractional cut can be rounded without a loss. This is rare. In Chapter 3 the cut relaxation of the spanning tree loses up to a factor of 2 (@prop:spst-cut-gap).

What if there is no path from $s$ to $t$? Then the largest value is 0. The set of the vertices that $s$ reaches is a cut that no arc leaves, with the capacity 0. And what if some capacities are infinite? If each path from $s$ to $t$ has an arc with finite capacity, some cut has finite capacity $K$, and we can replace $\infty$ by $K + 1$ without a change of the largest flow or the smallest cut. Otherwise there is a path with only infinite capacities, and the value has no upper bound.

## Flows are made of paths and cycles

A flow is a list of numbers on arcs. A driver wants something else: a list of routes. The following theorem translates. D12 has it as an exercise for networks without arcs into $s$ or out of $t$ (@exr:flw-decomposition). Here nothing is assumed.

::: theorem thm:fcut-decomposition (Flow decomposition) {lean="none: Mathlib has no network flows; checked by the Go tests"}
Let $f \ge 0$ be a function on the arcs of $D$ with $\operatorname{ex}_f(v) = 0$ for all $v \ne s, t$ and with a value $k \ge 0$. Let $m'$ be the number of the arcs with $f(a) > 0$. Then there are at most $m'$ paths from $s$ to $t$ and cycles, each with a positive amount, so that $f(a)$ is the sum of the amounts of those that contain $a$. The amounts of the paths add up to $k$. If $f$ is integral, the amounts can be integers. If the excess is 0 at all vertices, cycles are enough.
:::

::: proof
In this proof an arc with $f(a) > 0$ is called a flow arc. *First take out the cycles.* As long as the flow arcs contain a cycle $C$, let $x$ be the smallest $f(a)$ on $C$, note $C$ with the amount $x$, and subtract $x$ from $f$ on $C$. All excesses stay the same, so the value stays $k$. At least one flow arc of $C$ becomes empty.

*Now the flow arcs contain no cycle.* If no flow arc is left, then $k = 0$ and we are done. Otherwise start with any flow arc and go forward. At a vertex $v \ne s, t$ something arrives, so something leaves, and we can go on. No vertex comes twice, since there is no cycle. So the walk ends in $s$ or in $t$. In the same way we go backward from the first arc and end in $s$ or in $t$. The two ends are different, again since there is no cycle. So each flow arc is on a path of flow arcs from $s$ to $t$ or from $t$ to $s$. Both kinds cannot occur together, because a path from $s$ to $t$ and a path from $t$ to $s$ contain a cycle.

Take such a path $P$, let $x$ be the smallest $f(a)$ on it, note it, and subtract. Again a flow arc becomes empty, and no new one appears. Repeat this until $f = 0$. All paths have the same direction. If they went from $t$ to $s$, the value $k$ would be minus the sum of the amounts, which is negative. So all paths go from $s$ to $t$, and their amounts add up to $k$.

Each step empties at least one of the $m'$ flow arcs, so there are at most $m'$ parts. All amounts are values of $f$ or differences of them, so they are integers if $f$ is integral. If all excesses are 0, then $k = 0$, and after the cycles nothing is left.
:::

This list of paths and cycles is a **flow decomposition** of $f$. It is easy to compute. Each vertex remembers the first of its outgoing arcs that still has flow. Then finding a cycle or a path takes $O(n)$ steps, apart from the steps over empty arcs. An empty arc never gets flow back, so these are $O(m)$ in total. Together this is $O(nm)$.

::: example ex:fcut-decomposition (Four parts for nine arcs)
A flow of value 4 has the amounts $sa$ 3, $sb$ 1, $ac$ 2, $ad$ 1, $bc$ 2, $cd$ 1, $db$ 1, $ct$ 3 and $dt$ 1. The arcs $c \to d$, $d \to b$ and $b \to c$ form a cycle. Take it out with the amount 1. The rest is the path $s, a, c, t$ with the amount 2, the path $s, a, d, t$ with 1 and the path $s, b, c, t$ with 1. The amounts of the paths add up to 4. @fig:fcut-decomposition shows the parts. The decomposition is not unique. The same flow is the sum of the paths $s, a, d, b, c, t$ and $s, a, c, d, t$ and $s, a, c, t$ and $s, b, c, t$ with the amount 1 each, without any cycle.
:::

::: figure fig:fcut-decomposition {fig=c7-fcut-decomposition width=0.95}
Left: a flow of value 4. The number on an arc is its flow. Right: the same flow as a sum of one cycle, drawn dotted, with the amount 1, and three paths. The thick solid path $s, a, c, t$ has the amount 2. The thin solid path $s, a, d, t$ and the dashed path $s, b, c, t$ have the amount 1 each.
:::

The theorem has many uses. A cycle in the flow moves goods around in a circle. If costs are positive, we can delete it and save money. In a decomposition of a largest flow of value $k > 0$ some path has at least the amount $k / m$. And in @sec:fcut-costs the theorem will be used for the *difference* of two flows.

::: check chk:fcut-program
1. Change the height of $b$ in the example to $0.4$, and leave the others. What is the value of the fractional cut, and which cuts does it contain?
2. Where does the proof of @thm:fcut-lp-duality use that $\theta = 0$ is not allowed?
3. A flow has the value 0 and is not zero. What does its decomposition look like?
:::
