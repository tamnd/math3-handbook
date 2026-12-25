---
title: Connected graphs and components
---

A road map can have islands: towns that no road joins to the rest. This section makes the idea exact. Two vertices are in the same piece when a walk joins them, and this relation splits the vertices into the pieces of the graph.

## Reachability

::: definition def:connected (Connected)
Let $G$ be a graph. A vertex $v$ is [reachable]{.idx} from a vertex $u$ when $G$ has a walk from $u$ to $v$. The graph $G$ is **connected** when it has at least one vertex and each vertex is reachable from each other vertex.
:::

::: lean def:connected
:::

By @prop:walk-contains-path, $v$ is reachable from $u$ exactly when there is a path from $u$ to $v$. The graphs $K_n$, $P_n$, $C_n$ and $K_{p,q}$ with $p, q \ge 1$ are connected. The empty graph on two or more vertices is not.

::: proposition prop:conn-reachability (Reachability is an equivalence relation)
In every graph $G = (V, E)$, the relation "$v$ is reachable from $u$" is an [[equivalence-relation|equivalence relation]] on $V$.
:::

::: proof
It is reflexive: the walk $(u)$ of length 0 goes from $u$ to $u$. It is symmetric: if $(v_0, \dots, v_k)$ is a walk from $u$ to $v$, then $(v_k, \dots, v_0)$ is a walk from $v$ to $u$, since each edge $v_{i-1} v_i$ is also the edge $v_i v_{i-1}$. It is transitive: a walk $(u, \dots, v)$ and a walk $(v, \dots, w)$ together give the walk $(u, \dots, v, \dots, w)$, with $v$ written once.
:::

::: lean prop:conn-reachability
:::

The proof of transitivity is the reason to work with walks. Two paths put together need not be a path, since they may share vertices, but two walks put together are always a walk.

## Components

::: definition def:connected-component (Connected component)
The [[equivalence-class|equivalence classes]] of reachability are the vertex sets of the components of $G$. A **connected component**, or **component**, of $G$ is the induced subgraph $G[S]$ for one such class $S$.
:::

::: lean def:connected-component
:::

Each component is connected, and each edge of $G$ lies in exactly one component, since its two ends reach each other. So $G$ is the union of its components, with no edge between two of them. A graph is connected exactly when it has one component. @fig:components shows a graph with three components. A vertex of degree 0 is an [isolated vertex]{.idx}, and it forms a component by itself.

::: figure fig:components {fig=d1-components width=0.8}
A graph with ten vertices and three components, each inside a dashed frame. No edge goes from one frame to another. The vertex on the right is isolated.
:::

A component is a maximal connected subgraph. If a connected subgraph $H$ of $G$ contains a vertex of the component $G[S]$, then all vertices of $H$ are in $S$, and $H$ is a subgraph of $G[S]$. The number of components is an invariant: isomorphic graphs have the same number of components, since an isomorphism maps walks to walks.

## Edges and components

Each new edge joins at most two components into one. This fact gives a lower bound on the number of edges of a connected graph.

::: proposition prop:conn-edges-components (Edges and components)
Let $G$ be a graph with $n$ vertices, $m$ edges and $c$ components. Then $c \ge n - m$. In particular, a connected graph with $n$ vertices has at least $n - 1$ edges.
:::

::: proof
Start from the graph on $V$ with no edges, which has $n$ components, and add the edges of $G$ one at a time. Suppose an edge $uv$ goes into a graph $H$. If $u$ and $v$ are in one component of $H$, the components stay the same. If not, the components of $u$ and $v$ become one component of $H + uv$, and the others stay the same. Indeed, a walk in $H + uv$ that uses the new edge passes from the component of $u$ to that of $v$. Walks that do not use it are walks of $H$. So each edge lowers the number of components by at most 1, and after $m$ edges at least $n - m$ components are left. For a connected graph, $1 \ge n - m$.
:::

::: lean prop:conn-edges-components
:::

A graph with $n - 1$ edges can be connected, as $P_n$ is. Such graphs are the trees of Chapter 11. A graph with many edges is connected for a different reason: two vertices of large degree must have a common neighbour.

::: example ex:conn-large-degree (Large degrees force connection)
Let $G$ have $n$ vertices and $\delta(G) \ge (n - 1)/2$. Take two vertices $u$ and $v$ that are not adjacent. They have at least $n - 1$ neighbours together, and all these lie among the $n - 2$ other vertices. By the [[pigeonhole-principle|pigeonhole principle]] some vertex is a neighbour of both, and $(u, w, v)$ is a path. So $G$ is connected. The bound is the best of its kind: two disjoint copies of $K_k$ form a graph with $n = 2k$ and $\delta = k - 1 = n/2 - 1$ that is not connected.
:::

::: check chk:conn-components
1. A graph has the vertices $1, \dots, 8$ and the edges $12$, $23$, $31$, $45$, $67$. List its components. How many are there?
2. A graph has 20 vertices and 15 edges. What is the smallest number of components it can have?
3. Show that the complement of a graph that is not connected is connected.
:::
