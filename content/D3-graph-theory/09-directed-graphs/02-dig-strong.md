---
title: Strong connectivity
---

In a graph, $u$ reaches $v$ exactly when $v$ reaches $u$. In a directed graph this fails, and connectivity splits into pieces that reach each other in one direction only.

## Strong components

::: definition def:dig-strongly-connected (Strongly connected directed graph)
A directed graph is **strongly connected**, or [strong]{.idx}, if each vertex reaches each other vertex.
:::

::: lean def:dig-strongly-connected
:::

Write $u \sim v$ when $u$ reaches $v$ and $v$ reaches $u$. This relation is reflexive and symmetric. It is transitive, since paths from $u$ to $v$ and from $v$ to $w$ form a walk from $u$ to $w$, which contains a path. So $\sim$ is an equivalence relation.

::: definition def:dig-strong-component (Strong component)
The **strong components** of a directed graph $D$ are the subgraphs of $D$ induced by the classes of the relation $\sim$.
:::

::: lean def:dig-strong-component
:::

Each strong component is strong. A path between two vertices of a class stays in the class, since each vertex on it reaches both ends and is reached from both. A vertex on no directed cycle is a strong component by itself.

::: definition def:dig-condensation (Condensation)
The **condensation** of a directed graph $D$ has one vertex for each strong component of $D$. It has an arc from the component $C$ to the component $C'$ when $C \ne C'$ and $D$ has an arc from a vertex of $C$ to a vertex of $C'$.
:::

::: lean def:dig-condensation
:::

::: theorem thm:dig-condensation (The condensation is acyclic)
The condensation of every directed graph is a directed acyclic graph.
:::

::: proof
Suppose the condensation has a directed cycle $C_1, C_2, \dots, C_k, C_1$ with $k \ge 2$. Take $u \in C_1$ and $v \in C_2$. The arc from $C_1$ to $C_2$ and the paths inside the components give a walk from $u$ to $v$. Going on around the cycle gives a walk from $v$ back to $u$. So $u \sim v$, and $C_1 = C_2$, a contradiction.
:::

::: lean thm:dig-condensation
:::

So every directed graph is a directed acyclic graph of strong components, as in @fig:dig-condensation. By @thm:dig-topological-order the condensation has a source component, which no arc enters, and a sink component, which no arc leaves. A directed graph is strong exactly when its condensation has one vertex.

::: figure fig:dig-condensation {fig=d3-dig-condensation width=0.9}
Left: a directed graph on nine vertices with its three strong components shaded. Right: its condensation, with one vertex for each component. The component $A$ is a source and $C$ is a sink.
:::

## Tarjan's algorithm

R. Tarjan found the strong components with one depth-first search in 1972 [@tarjan1972]. Depth-first search on a directed graph works as in D1 (@alg:dfs), but it follows arcs only forward, from tail to head. Number the vertices $1, 2, \dots$ in the order in which the search first reaches them, and call this number $\operatorname{index}(v)$. The search also keeps a stack of the vertices that it has reached but not yet put into a component.

::: algorithm alg:dig-tarjan (Strong components by depth-first search)
Input: a directed graph $D$. For each vertex $v$ not yet reached, call $\operatorname{visit}(v)$:

1. give $v$ the next index, set $\operatorname{low}(v) = \operatorname{index}(v)$, and push $v$ onto the stack
2. for each arc $vw$: if $w$ is not yet reached, call $\operatorname{visit}(w)$ and set $\operatorname{low}(v) = \min(\operatorname{low}(v), \operatorname{low}(w))$; else if $w$ is on the stack, set $\operatorname{low}(v) = \min(\operatorname{low}(v), \operatorname{index}(w))$
3. if $\operatorname{low}(v) = \operatorname{index}(v)$: pop the stack down to $v$, and output the popped vertices as a strong component
:::

The number $\operatorname{low}(v)$ is the least index that the search can see from the vertices below $v$ by one arc to a vertex on the stack. The search reaches the vertices of a strong component $C$ for the first time at one of them, which we call the [root]{.idx} of $C$. While $\operatorname{visit}(r)$ runs for the root $r$, every other vertex of $C$ can be reached from $r$ along vertices not yet reached. So every vertex of $C$ is reached inside $\operatorname{visit}(r)$, as a descendant of $r$ in the tree of the search.

::: proposition prop:dig-tarjan (Tarjan's algorithm is correct) {lean="none: a statement about Tarjan's algorithm, and Mathlib has no model of it"}
Step 3 outputs exactly the strong components of $D$. A vertex $v$ is popped as the last vertex of a component exactly when $v$ is the root of its component, and the vertices popped with it are the other vertices of the component.
:::

::: proof
We use induction on the order in which the calls reach step 3, and we assume the statement for the earlier calls. Then each vertex $u$ on the stack lies in a component whose root is in a call that has not finished. Indeed, if the call of the root had finished, it would have popped the whole component, with $u$.

Let $\operatorname{visit}(v)$ reach step 3. First let $v$ not be a root, and let $r$ be the root of its component. A path from $v$ to $r$ leaves the subtree of $v$, since $r$ was reached before $v$. Let $xw$ be its first arc that leaves the subtree. Then $w$ was reached before $v$, since a vertex first reached from $x$ lies below $x$. Also $w$ lies in the component of $v$, because $w$ reaches $r$. That component is not output yet, so $w$ is on the stack. So $\operatorname{low}(v) \le \operatorname{index}(w) < \operatorname{index}(v)$, and step 3 does nothing.

Now let $v$ be the root of its component $C$. Suppose that an arc $xw$ with $x$ below $v$ ends at a vertex $w$ on the stack with $\operatorname{index}(w) < \operatorname{index}(v)$. The root $r'$ of the component of $w$ is in a call that has not finished, so $r'$ lies above $v$ in the tree, and $r'$ reaches $v$. Also $v$ reaches $w$, and $w$ reaches $r'$. So $r'$ lies in $C$, against the choice of $v$ as the root. So $\operatorname{low}(v) = \operatorname{index}(v)$, and step 3 pops. The vertices above $v$ on the stack were reached inside $\operatorname{visit}(v)$. The root of the component of such a vertex $u$ is in a call that has not finished, so it is $v$ or lies above $v$. If it lies above $v$, it reaches $v$, and $v$ reaches $u$, so it lies in $C$, which is again impossible. So the popped vertices lie in $C$. Conversely, each vertex of $C$ is reached inside $\operatorname{visit}(v)$ and is not output yet, so it is popped with $v$.
:::

The search looks at each arc once, so Tarjan's algorithm runs in time proportional to $n + m$. It outputs the sink components first: when $C$ is popped, every component that an arc from $C$ enters is already out. So the reverse of the output order is a topological order of the condensation. In `examples/D3/digraph` the function `Strong` numbers the components in the output order.

```go file=examples/D3/digraph/digraph.go region=tarjan
var visit func(v int)
visit = func(v int) {
    t++
    index[v], low[v] = t, t
    stack = append(stack, v)
    onStack[v] = true
    for _, w := range out[v] {
        if index[w] == 0 {
            visit(w)
            low[v] = min(low[v], low[w])
        } else if onStack[w] { // w is in a component that is not finished
            low[v] = min(low[v], index[w])
        }
    }
    if low[v] == index[v] { // v is the first vertex of its component: pop the component
        for {
            w := stack[len(stack)-1]
            stack = stack[:len(stack)-1]
            onStack[w] = false
            comp[w] = k
            if w == v {
                break
            }
        }
        k++
    }
}
```

The test compares the result with reachability: $u$ and $v$ get the same number exactly when a search from $u$ reaches $v$ and a search from $v$ reaches $u$.

## Strong orientations

The roads of a town are two-way. Can we make all of them one-way and still drive from each place to each other place? H. E. Robbins answered this in 1939 [@robbins1939].

::: definition def:dig-strong-orientation (Strong orientation)
A **strong orientation** of a graph $G$ is an orientation of $G$ (@def:lcol-orientation) that is strongly connected.
:::

::: lean def:dig-strong-orientation
:::

::: theorem thm:dig-robbins (Robbins's theorem) {lean="none: the Digraph library of Mathlib has no walks and no strong connectivity"}
A graph with at least two vertices has a strong orientation if and only if it is 2-edge-connected.
:::

::: proof
Let $G$ have a strong orientation $D$. Then $G$ is connected. Let $uv$ be an edge, oriented from $u$ to $v$ in $D$. Then $D$ has a directed path from $v$ to $u$, and it does not use the arc $uv$. So $G - uv$ is still connected, and $G$ has no bridge.

Conversely, let $G$ be 2-edge-connected. By @thm:kcon-closed-ears it has a closed-ear decomposition $P_0, P_1, \dots, P_k$, where $P_0$ is a cycle. Orient $P_0$ around the cycle. Orient each later ear as a directed path from one end to the other, and each closed ear around its cycle. Let $H$ be the union of the parts oriented so far, and suppose $H$ is strong. An ear $P$ from $a$ to $b$ adds new inner vertices. Each of them is reached from $a$ along $P$ and reaches $b$ along $P$, so $H \cup P$ is strong. A closed ear at $a$ works in the same way, with $b = a$. At the end the whole of $G$ is oriented, and the orientation is strong.
:::

@fig:dig-robbins shows the proof at work. Depth-first search gives a second proof and a fast algorithm: orient each tree edge away from the root and each other edge toward the root. The function `Orient` in `examples/D3/digraph` does this, and @exr:dig-robbins-dfs asks for the proof.

::: figure fig:dig-robbins {fig=d3-dig-robbins width=0.8}
A strong orientation built ear by ear. The cycle $P_0$ is oriented around, the ear $P_1$ from $a$ to $b$ as a directed path, and the closed ear $P_2$ at $c$ around its cycle. The colors mark the three parts.
:::

::: check chk:dig-strong
1. The arcs are $12$, $23$, $31$, $34$, $45$, $54$ and $56$. Find the strong components and the condensation.
2. Show that a directed graph is strong if and only if for every set $X$ with $\varnothing \ne X \ne V$ some arc leaves $X$.
3. Which of the graphs $K_4$, $K_{2,3}$ and the path $P_4$ have a strong orientation?
:::
