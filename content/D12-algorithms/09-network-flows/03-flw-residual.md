---
title: Residual networks and augmenting paths
---

A natural way to build a flow is greedy: find a path from $s$ to $t$ whose arcs are not full, send as much as the path allows, and repeat. The left panel of @fig:flw-residual shows where this fails. The network has five arcs, and greedy first sends 2 units along the path $s, a, b, t$. Then each path from $s$ to $t$ has a full arc, and greedy stops at the value 2. Yet the cut $\{s\}$ has capacity 3, and a flow of value 3 exists. Greedy made a bad choice on the arc $ab$, and it cannot take it back.

The cure is to allow a path to cancel flow. Sending a unit back along $ab$, from $b$ to $a$, removes a unit from $ab$. This frees the unit that arrives at $a$ to go along $at$, while the unit that arrives at $b$ from $s$ takes over the old route along $bt$. The residual network records both kinds of change.

::: definition def:flw-residual (Residual network)
Let $f$ be a flow in $N$. The residual capacity of a pair of vertices is
$$c_f(u, v) = c(u, v) - f(u, v) + f(v, u).$$
The **residual network** $N_f$ has the vertices $V$ and an arc $(u, v)$ for each pair with $c_f(u, v) > 0$, with the capacity $c_f(u, v)$. An augmenting path for $f$ is a path from $s$ to $t$ in $N_f$, and its residual capacity $\delta$ is the least residual capacity of its arcs.
:::

::: lean def:flw-residual
:::

The residual capacity has two parts. The part $c(u, v) - f(u, v)$ is the room left on the arc $(u, v)$, and $f(v, u)$ is the flow on the reverse arc that we can cancel. An arc of $N_f$ is a forward arc when $f(u, v) < c(u, v)$, and a backward arc when it points against an arc with positive flow. If both arcs $(u, v)$ and $(v, u)$ exist, the two parts add. The residual network has at most $2m$ arcs, since each arc $(u, v)$ of $N$ gives at most the pairs $(u, v)$ and $(v, u)$.

::: figure fig:flw-residual {fig=d12-flw-residual width=0.95}
Left: a network with the flow of value 2 along $s, a, b, t$, as flow/capacity. Each path from $s$ to $t$ has a full arc. Right: its residual network. The dashed arcs $as$, $ba$ and $tb$ point against the arcs with flow, and the path $s, b, a, t$ has residual capacity 1.
:::

In the right panel of @fig:flw-residual the arc $(s, b)$ has room 1 and the arc $(b, a)$ can cancel 2 units of flow on $ab$. The path $s, b, a, t$ is an augmenting path, with $\delta = \min(1, 2, 1) = 1$.

## Augmenting a flow

To augment $f$ along a path $P$ of $N_f$ by an amount $0 < \delta' \le \delta$, treat each arc $(u, v)$ of $P$ in turn. Let $a = \min(\delta', f(v, u))$. Lower $f(v, u)$ by $a$ and raise $f(u, v)$ by $\delta' - a$. So the path first cancels flow on the reverse arc and uses the room on $(u, v)$ for the rest. In both cases the net flow $f(u, v) - f(v, u)$ from $u$ to $v$ grows by exactly $\delta'$.

::: proposition prop:flw-augment (Augmenting raises the value) {lean="none: this library has augmenting paths, but not the flow after an augmentation"}
Let $P$ be an augmenting path for $f$ with residual capacity $\delta$, and let $0 < \delta' \le \delta$. Augmenting $f$ along $P$ by $\delta'$ gives a flow $f'$ with $|f'| = |f| + \delta'$. Its residual capacities are $c_{f'}(u, v) = c_f(u, v) - \delta'$ and $c_{f'}(v, u) = c_f(v, u) + \delta'$ for each arc $(u, v)$ of $P$, and they do not change on the other pairs.
:::

::: proof
Fix an arc $(u, v)$ of $P$ and let $a = \min(\delta', f(v, u))$. The new value $f(v, u) - a$ is at least 0 and at most the old one. For $(u, v)$, if $a = \delta'$ the flow does not change. Otherwise $a = f(v, u)$, and the new flow is $f(u, v) + \delta' - f(v, u) \le f(u, v) + c_f(u, v) - f(v, u) = c(u, v)$. So the capacity condition holds.

For conservation, note that a path visits each vertex at most once, and only the pairs of $P$ and their reverses change. Let $w \ne s, t$ be a vertex of $P$. The path enters $w$ along one arc $(x, w)$ and leaves it along one arc $(w, y)$. The net flow from $x$ to $w$ grows by $\delta'$, which raises the inflow of $w$ minus its outflow by $\delta'$. The net flow from $w$ to $y$ grows by $\delta'$, which lowers this difference by $\delta'$. So conservation holds at $w$. The vertex $s$ is the first vertex of $P$, and its net outflow grows by $\delta'$, so $|f'| = |f| + \delta'$. The residual capacities follow from $c_f(u, v) = c(u, v) - \bigl( f(u, v) - f(v, u) \bigr)$, since the net flow from $u$ to $v$ grows by $\delta'$.
:::

@fig:flw-augment shows the augmentation by $\delta = 1$ along $s, b, a, t$. The flow on $ab$ falls from 2 to 1, and the new flow has value 3. It equals the capacity of the cut $\{s\}$, so it is a maximum flow by @prop:flw-weak-duality.

::: figure fig:flw-augment {fig=d12-flw-augment width=0.95}
Left: the augmenting path $s, b, a, t$ in the residual network of @fig:flw-residual. Right: the flow after the augmentation by 1. The flow on $ab$ fell from 2 to 1, the value is 3, and the cut $\{s\}$ shows that this is the most possible.
:::

## The Ford-Fulkerson method

The **Ford-Fulkerson method** augments by the full residual capacity of a path until no augmenting path is left [@ford1956]. It is a method rather than an algorithm, since it leaves open which path to take.

::: algorithm alg:flw-ford-fulkerson (The Ford-Fulkerson method)
Input: a flow network $N$ with the source $s$ and the sink $t$.

1. set $f(u, v) = 0$ for all pairs
2. while $N_f$ has a path from $s$ to $t$:
3. $\quad$ choose such a path $P$, and let $\delta$ be its residual capacity
4. $\quad$ augment $f$ along $P$ by $\delta$
5. return $f$
:::

A search from $s$ in $N_f$, by depth or by breadth, finds a path or reports that there is none, in $O(n + m)$ steps. By @prop:flw-augment, each step of the loop keeps $f$ a flow and raises its value. For integer capacities this proves that the loop stops.

::: proposition prop:flw-ford-fulkerson-integer (Integer capacities) {lean="none: the proof needs the augmentation along a path, which this library has not stated yet"}
If all capacities are integers, then @alg:flw-ford-fulkerson stops. All flows that it computes take integer values. If $f^*$ is the flow it returns, it makes at most $|f^*|$ augmentations, in $O((n + m) |f^*|)$ steps.
:::

::: proof
By induction on the number of augmentations, the flow takes integer values. The start is the zero flow. If $f$ is integral, then each $c_f(u, v)$ is an integer, so $\delta$ is a positive integer, and the augmented flow is integral. Each augmentation raises the value by $\delta \ge 1$. The value starts at 0 and never exceeds the capacity of the cut $\{s\}$, by @prop:flw-weak-duality. So the loop runs at most $|f^*|$ times, and each pass takes $O(n + m)$ steps.
:::

The Go function `FordFulkerson` finds the path by depth-first search. The recursive method `augment` looks for a path from `u` to `t` among the vertices not yet seen, and carries the least residual capacity found so far in `limit`. When it reaches `t`, the calls return the amount and push it along each arc of the path on the way back.

```go file=examples/D12/flow/fordfulkerson.go region=ford-fulkerson
if u == t {
    return limit
}
seen[u] = true
for _, i := range g.Out[u] {
    a := g.Arcs[i]
    if r := a.Cap - a.Flow; r > 0 && !seen[a.To] { // an arc of the residual network
        if d := g.augment(a.To, t, min(limit, r), seen); d > 0 {
            g.push(i, d) // the flow on the reverse arc falls by d
            return d
        }
    }
}
return 0
```

In Go, the backward arcs of $N_f$ come for free. An arc with flow $x$ has a partner with capacity 0 and flow $-x$, so the partner has the residual capacity $x$. If both $(u, v)$ and $(v, u)$ are arcs of the network, the program keeps two pairs, and the residual capacities of the two arcs from $u$ to $v$ add up to $c_f(u, v)$.

::: check chk:flw-residual
1. Draw the residual network of the flow of @fig:flw-opening. Is there a path from $s$ to $t$?
2. Start from the zero flow in the network of @fig:flw-residual. Augment along $s, a, t$ and then along $s, b, t$. What is the value now, and is there a third augmenting path?
3. Why is the residual capacity of $(u, v)$ never negative?
:::
