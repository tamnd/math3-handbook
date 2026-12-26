---
title: The max-flow min-cut theorem
---

When the Ford-Fulkerson method stops, the residual network has no path from $s$ to $t$. The vertices that $s$ still reaches in $N_f$ then form one side of a cut, and this cut is full. This one observation proves the main theorem of the chapter.

## The theorem

A maximum flow exists for any real capacities. The flows form a closed and bounded set in the space $\mathbb{R}^{n^2}$ of functions on pairs, since the conditions of @def:flw-flow are finitely many inequalities and equations. The value $|f|$ is a continuous function on this set, so it reaches its largest value. The **max-flow min-cut theorem** says that this value is the least capacity of a cut.

::: theorem thm:flw-max-flow-min-cut (Max-flow min-cut) {lean="none: this library has only some of the implications, not that a maximum flow has a cut of the same value"}
For a flow $f$ in a network $N$, the following three conditions are equivalent.

1. $f$ is a maximum flow.
2. The residual network $N_f$ has no path from $s$ to $t$.
3. $|f| = c(S, T)$ for some cut $(S, T)$.

In particular, the largest value of a flow equals the least capacity of a cut.
:::

::: proof
1 implies 2. If $N_f$ had a path from $s$ to $t$, then augmenting along it would give a flow of larger value, by @prop:flw-augment. So $f$ would not be a maximum flow.

2 implies 3. Let $S$ be the set of vertices that $s$ reaches in $N_f$, and let $T = V \setminus S$. Then $s \in S$ and, by 2, $t \in T$, so $(S, T)$ is a cut. Let $u \in S$ and $v \in T$. Then $(u, v)$ is not an arc of $N_f$, or else $s$ would reach $v$. So
$$0 = c_f(u, v) = \bigl( c(u, v) - f(u, v) \bigr) + f(v, u).$$
Both terms in the sum are at least 0, so both are 0: $f(u, v) = c(u, v)$ and $f(v, u) = 0$. By @lem:flw-cut-flow, $|f| = f(S, T) - f(T, S) = c(S, T) - 0$.

3 implies 1. This is @prop:flw-weak-duality.

For the last claim, take a maximum flow $f$. By 1 and 3 some cut has the capacity $|f|$, and by @prop:flw-weak-duality no cut has less.
:::

The proof of "2 implies 3" is an algorithm. Once a flow has no augmenting path, one search in $N_f$ gives a minimum cut.

::: algorithm alg:flw-min-cut (A minimum cut from a maximum flow)
Input: a network $N$ and a maximum flow $f$.

1. search $N_f$ from $s$, by breadth or by depth
2. let $S$ be the set of vertices reached, and $T = V \setminus S$
3. return the cut $(S, T)$
:::

The search takes $O(n + m)$ steps. In Go, `MinCut` calls `Distances`, a breadth-first search over the arcs with positive residual capacity, and puts each vertex with a finite distance on the side of $s$.

```go file=examples/D12/flow/mincut.go region=min-cut
dist := g.Distances(s)
side := make([]bool, g.N())
for v, d := range dist {
    side[v] = d >= 0 // reachable from s in the residual network
}
return side
```

For the flow of @fig:flw-opening, the search from $s$ reaches $a$, $b$ and $d$. It stops there, since the arcs $ac$, $dc$ and $df$ are full and no arc with flow enters $\{s, a, b, d\}$ from outside. So the cut is the shaded one of the figure, with capacity 13. The tests of the Go package check on 500 random networks that `CutCapacity` of this cut equals the value of the flow, and that no cut found by search of all subsets is smaller.

## Integral flows

With integer capacities, the Ford-Fulkerson method stops at an integral flow, by @prop:flw-ford-fulkerson-integer, and the theorem shows that this flow is maximum. This is the **integrality theorem**. It is the reason why flows solve problems about whole objects, such as matchings and paths.

::: theorem thm:flw-integrality (Integrality) {lean="none: the proof needs the integer case of the Ford-Fulkerson method, which this library has not stated yet"}
If all capacities of $N$ are integers, then $N$ has a maximum flow $f$ in which each $f(u, v)$ is an integer, and the maximum value is an integer. The Ford-Fulkerson method finds such a flow, with any choice of augmenting paths.
:::

::: proof
By @prop:flw-ford-fulkerson-integer, the method stops at an integral flow $f$. It stops because $N_f$ has no path from $s$ to $t$. So $f$ is a maximum flow by @thm:flw-max-flow-min-cut.
:::

The theorem does not say that each maximum flow is integral. Take the arcs $sa$, $ab$, $ac$, $bt$ and $ct$, all of capacity 1. The flow with 1 on $sa$ and $\frac12$ on the other four arcs has the maximum value 1, but it is not integral. The theorem only says that an integral maximum flow exists, and that the method finds one.

Rational capacities reduce to integers. Multiply all capacities by a common denominator $D$, find a maximum flow, and divide it by $D$. So the method stops for rational capacities too. For irrational capacities it may not stop. L. R. Ford and D. R. Fulkerson gave a network with irrational capacities and a choice of augmenting paths for which the method runs forever [@ford1962]. Worse, the values of the flows converge, but to a limit below the maximum. U. Zwick found the smallest networks with this behaviour [@zwick1995]. The rule of @sec:flw-edmonds-karp avoids the problem: with shortest paths, the method stops after at most $nm$ augmentations for all real capacities.

## Consequences of the proof

By @prop:flw-weak-duality, each maximum flow fills the forward arcs of each minimum cut and leaves its backward arcs empty. The cut of @alg:flw-min-cut has the smallest side $S$ of all minimum cuts (@exr:flw-min-cut-from-flow). A flow and a cut of the same capacity form a short certificate, which anyone can check in $O(n + m)$ steps.

::: check chk:flw-mfmc
1. In the proof of "2 implies 3", why does $t \notin S$ hold?
2. A network has integer capacities and a maximum flow of value $7.5$. Why is this impossible?
3. Find all minimum cuts of the network of @fig:flw-augment.
:::
