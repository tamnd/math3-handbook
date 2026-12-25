---
title: Flow networks
---

A network has places and links between them, and each link carries goods in one direction up to a limit. One place produces the goods and another place consumes them. All other places pass the goods on and keep nothing. The next two definitions make this exact.

::: definition def:flw-network (Flow network)
A **flow network** $N = (V, E, c, s, t)$ is a directed graph $(V, E)$ (@def:gra-digraph) with a capacity $c(u, v) \ge 0$ for each arc $(u, v) \in E$ and two different vertices, the source $s$ and the sink $t$. We set $c(u, v) = 0$ for each pair $(u, v)$ that is not an arc.
:::

::: lean def:flw-network
:::

We write $n = |V|$ and $m = |E|$, as in Chapter 6. Both arcs $(u, v)$ and $(v, u)$ may be present, each with its own capacity. The capacities are real numbers, and from @sec:flw-mfmc on they are often integers. For two sets $A, B \subseteq V$ and a function $g$ on pairs of vertices we write
$$g(A, B) = \sum_{u \in A} \sum_{v \in B} g(u, v).$$
For one vertex we write $g(v, B)$ for $g(\{v\}, B)$.

::: definition def:flw-flow (Flow)
A **flow** in $N$ is a function $f$ on the pairs of vertices with these two properties.

1. Capacity: $0 \le f(u, v) \le c(u, v)$ for all $u, v$.
2. Conservation: $f(V, v) = f(v, V)$ for each vertex $v \ne s, t$.

The **value of the flow** is $|f| = f(s, V) - f(V, s)$, the flow out of $s$ minus the flow into $s$.
:::

::: lean def:flw-flow
:::

The capacity condition gives $f(u, v) = 0$ when $(u, v)$ is not an arc, so a flow is a number on each arc. Conservation says that each vertex other than $s$ and $t$ passes on all it receives. The zero flow, with $f(u, v) = 0$ for all pairs, is a flow of value 0. The value counts what $s$ sends out, net of what comes back to $s$. Most networks of this chapter have no arc into $s$, and then $|f| = f(s, V)$.

The sink receives the value. To see this, add up the difference between outflow and inflow over all vertices. Each pair $(u, v)$ appears once with a plus sign, at $u$, and once with a minus sign, at $v$:
$$\sum_{v \in V} \bigl( f(v, V) - f(V, v) \bigr) = f(V, V) - f(V, V) = 0.$$
The terms of the vertices other than $s$ and $t$ are 0, so $|f| + f(t, V) - f(V, t) = 0$, and $f(V, t) - f(t, V) = |f|$.

The flow of @fig:flw-opening sends 6 units along $sa$ and 7 along $sb$, so its value is 13. At the vertex $a$ the arcs $sa$ and $ba$ bring $6 + 1 = 7$ units, and the arcs $ac$ and $ad$ take $4 + 3 = 7$ units. At $d$ the inflow is $3 + 6 = 9$ and the outflow is $3 + 6 = 9$. The other vertices check in the same way. The flow into $t$ is $7 + 6 = 13$, the value, as it must be.

## Where networks come from

The first study of the problem came from railways. In 1955 T. E. Harris and F. S. Ross wrote a report for the US Air Force on the railway network from the Soviet Union to Eastern Europe [@schrijver2002]. They wanted the most that the network could carry, and the cheapest set of lines whose loss would cut the traffic. These are the two sides of the theorem of @sec:flw-mfmc. A. Schrijver tells its story.

## Networks in Go

The Go package keeps the network as a list of arcs, as in Chapter 6, with one change. Each arc of the network comes with a reverse arc of capacity 0, and the two are stored side by side. The flow on the reverse arc is always minus the flow on the arc. @sec:flw-residual explains why the reverse arcs help.

```go file=examples/D12/flow/network.go region=network
// Arc is an arc of the residual network, with its capacity and its flow.
type Arc struct {
    From, To  int
    Cap, Flow int
}

// Network is a flow network on the vertices 0, ..., n-1. The arcs come in pairs: arc 2k
// is an arc of the network, and arc 2k+1 is its reverse, with capacity 0. A push of d
// along one arc of a pair adds -d to the flow of the other, so the flow of arc 2k+1 is
// always minus the flow of arc 2k. The residual capacity of arc i is Cap - Flow.
type Network struct {
    Arcs []Arc
    Out  [][]int // the indices of the arcs that leave each vertex, reverse arcs included
}
```

The method `AddArc(u, v, c)` adds the arc as number $2k$ and its reverse as number $2k + 1$, so the partner of arc $i$ is $i \oplus 1$, the index with its last bit flipped. The method `push(i, d)` adds $d$ to the flow of arc $i$ and subtracts $d$ from the flow of its partner. The method `Value(s)` returns $|f|$, from the arcs that leave and enter $s$.

::: check chk:flw-networks
1. In @fig:flw-opening, check conservation at $c$, $e$ and $f$.
2. Change the flow on $sa$ to 5 and leave the rest. Which condition of @def:flw-flow fails, and where?
3. A network has $n$ vertices and an arc between each ordered pair of different vertices. How large is $m$?
:::
