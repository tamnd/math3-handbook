---
title: The algorithm with augmenting paths
---

In Section 8.1 the chain $g, d, f, a, e, b, h$ repaired the choice $I = \{a, b, c, d\}$. How do we find such a chain? For each step we need to know which exchanges keep the first rule, and which ones keep the second. For example, $I - d + f$ has no cycle, and $I - a + f$ has no color twice. So we make a list of all good exchanges. It is a directed graph, and a chain is a path in it.

## The exchange graph

Let $M_1$ and $M_2$ be matroids on $E$, and let $I$ be a common independent set. The [exchange graph]{.idx} of $I$ has the vertex set $E$. For $y \in I$ and $x \notin I$ it has

- the arc $y \to x$ if $I - y + x$ is independent in $M_1$;
- the arc $x \to y$ if $I - y + x$ is independent in $M_2$.

The *starts* are the elements $x \notin I$ for which $I + x$ is independent in $M_1$. The *ends* are the elements $x \notin I$ for which $I + x$ is independent in $M_2$. So a path from a start to an end goes in and out of $I$ by turns. The first and the last element are not in $I$. @fig:mati-exchange shows the graph for the opening example.

::: figure fig:mati-exchange {fig=c7-mati-exchange width=0.98}
The exchange graph of $I = \{a, b, c, d\}$ in the opening graph. The upper row is $I$. (a) The arcs of the first matroid: these exchanges give a forest. (b) The arcs of the second matroid: these exchanges give different colors. The arcs in color are the path $g, d, f, a, e, b, h$. The start $g$ and the end $h$ are filled, and the other start is $i$.
:::

We can read the chain in @fig:mati-exchange. The starts are $g$ and $i$, since $I + g$ and $I + i$ have no cycle. The only end is $h$. From $g$ the only arc of the second matroid goes to $d$, because both have the color 4. From $d$ an arc of the first matroid goes to $f$, then we go to $a$, to $e$, to $b$ and to $h$. No path from a start to $h$ is shorter.

If a start is also an end, the path has only one element, and we add it. This is the greedy step.

## Why the path must be a shortest one

A path uses several exchanges at once. Each of them is good, if we do it as the only one. Together they can be bad.

::: example ex:mati-shortcut (A path that fails)
@fig:mati-shortcut shows a graph with four vertices and five edges. The set $I = \{y_1, y_2\}$ is a path with the colors 1 and 2. The edge $x_0$ is a start, and $x_2$ is an end. The path $x_0, y_1, x_1, y_2, x_2$ is in the exchange graph. But its result $\{x_0, x_1, x_2\}$ contains two parallel edges. The reason is that $y_1 \to x_2$ is an arc too. It is a shortcut, and the path $x_0, y_1, x_2$ gives the set $\{x_0, y_2, x_2\}$. This is a tree with the colors 1, 2, 3.
:::

::: figure fig:mati-shortcut {fig=c7-mati-shortcut width=0.95}
(a) A graph with the colors of its edges. The thick edges are $I$. (b) The arcs of the exchange graph that matter here. The long path from $x_0$ to $x_2$ goes through $x_1$ and $y_2$. The arc $y_1 \to x_2$ is a shortcut.
:::

So we take a path with the fewest arcs. It has no shortcut. The next lemma says why this is enough. In a first reading you can go on after its statement.

::: lemma lem:mati-exchange (Many exchanges at once) {lean="none: not in Mathlib"}
Let $I$ be independent in a matroid. Let $Y \subseteq I$ and $X \subseteq E \setminus I$ have the same size. Join $y \in Y$ and $x \in X$ if $I - y + x$ is independent. If this bipartite graph has exactly one perfect matching, then $(I \setminus Y) \cup X$ is independent.
:::

::: proof
*An order.* We claim that some $x \in X$ has only one partner. Otherwise go from an $x$ to a partner $y$ that is not its mate in the perfect matching, then to the mate of $y$, and so on. At some time we come back to a vertex, and we get a cycle in which every second edge is in the matching. Exchange the edges on this cycle. This gives a second perfect matching, a contradiction.

Call this element $x_1$ and its partner $y_1$. Take them away, and repeat this with the rest. In the end $X = \{x_1, \dots, x_m\}$ and $Y = \{y_1, \dots, y_m\}$, where $x_i$ and $y_i$ are partners, and $y_j$ is not a partner of $x_i$ for $j > i$.

*The set is independent.* Suppose that $(I \setminus Y) \cup X$ contains a circuit $C$. Let $i$ be the largest number with $x_i \in C$. It exists, since $I$ contains no circuit. The other elements of $C$ are in $I - y_i$, or they are some $x_l$ with $l < i$. The element $y_i$ is not a partner of $x_l$, so the set $I - y_i + x_l$ is dependent. This means that $x_l$ does not raise the rank of $I - y_i$. By @lem:mati-no-gain the set $(I - y_i) \cup (C - x_i)$ has the rank $\lvert I \rvert - 1$. The element $x_i$ does not raise the rank of $C - x_i$, so it does not raise the rank of a larger set. Hence $(I - y_i) \cup C$ has the rank $\lvert I \rvert - 1$. But it contains $I - y_i + x_i$, which is independent with $\lvert I \rvert$ elements. This is a contradiction.
:::

::: lemma lem:mati-path (Augmenting along a shortest path) {lean="none: not in Mathlib"}
Let $x_0, y_1, x_1, \dots, y_m, x_m$ be a path with the fewest arcs from a start to an end in the exchange graph of $I$. Then the set $I' = (I \setminus \{y_1, \dots, y_m\}) \cup \{x_0, \dots, x_m\}$ is independent in both matroids, and $\lvert I' \rvert = \lvert I \rvert + 1$.
:::

::: proof
*The second matroid.* Its arcs on the path are $x_{i-1} \to y_i$ for $i = 1, \dots, m$. There is no arc $x_i \to y_j$ with $j > i + 1$, because it would make the path shorter. So the bipartite graph of the pairs between $\{x_0, \dots, x_{m-1}\}$ and $\{y_1, \dots, y_m\}$ has exactly one perfect matching: $y_m$ can only go with $x_{m-1}$, then $y_{m-1}$ only with $x_{m-2}$, and so on. By @lem:mati-exchange the set $J = I' - x_m$ is independent in $M_2$. It has $\lvert I \rvert$ elements.

Now we add $x_m$. No $x_i$ with $i < m$ is an end, since the path would stop there. So $x_i$ does not raise the rank of $I$ in $M_2$, and $W = I \cup \{x_0, \dots, x_{m-1}\}$ has the rank $\lvert I \rvert$ (@lem:mati-no-gain). Thus $J$ is a maximal independent subset of $W$. The set $W + x_m$ contains $I + x_m$, so its rank is $\lvert I \rvert + 1$. If $J + x_m$ were dependent, then $J$ would be maximal in $W + x_m$ too, and the rank would be $\lvert I \rvert$. So $I' = J + x_m$ is independent in $M_2$.

*The first matroid.* Its arcs on the path are $y_i \to x_i$. There is no arc $y_i \to x_j$ with $j > i$, and no $x_i$ with $i > 0$ is a start. By the same argument $I' - x_0$ is independent in $M_1$, and then $I'$ is.
:::

## The algorithm and its certificate

::: algorithm alg:mati-intersection (Matroid intersection)
**Input.** Two matroids $M_1$, $M_2$ on $E$, given by the answers to the question: is this set independent?

**Output.** A largest common independent set $I$, and a set $S$ with $\lvert I \rvert = r_1(S) + r_2(E \setminus S)$.

1. Start with $I = \emptyset$.
2. Search in the exchange graph of $I$ from all starts, in the order of the distance, until an end is reached or nothing new is found.
3. If an end is reached, go back along the search to a start. For each element of this path, put it into $I$ if it is not in $I$, and take it out if it is in $I$. Go to step 2.
4. If no end is reached, let $R$ be the set of the reached elements. Stop with $I$ and $S = E \setminus R$.
:::

The listing shows the search. The exchange graph is never written down. We ask for an arc when the search needs it. The function `Exchange(I, y, x)` returns $I - y + x$, and $-1$ stands for no element.

```go file=examples/C7/matroid/intersection.go region=search
for e := range n {
    from[e] = -2
    if !slices.Contains(I, e) && m1.Independent(Exchange(I, -1, e)) {
        from[e], queue = -1, append(queue, e)
    }
}
for k := 0; k < len(queue); k++ {
    e := queue[k]
    inside := slices.Contains(I, e)
    if !inside && m2.Independent(Exchange(I, -1, e)) {
        for v := e; v >= 0; v = from[v] {
            path = append([]int{v}, path...)
        }
        return path, nil
    }
    for f := range n {
        if from[f] != -2 || slices.Contains(I, f) == inside {
            continue
        }
        if inside && m1.Independent(Exchange(I, e, f)) || !inside && m2.Independent(Exchange(I, f, e)) {
            from[f], queue = e, append(queue, f)
        }
    }
}
```

::: theorem thm:mati-algorithm (Correctness and number of questions) {lean="none: checked by the Go tests"}
@alg:mati-intersection finds a largest common independent set $I$ and a set $S$ with $\lvert I \rvert = r_1(S) + r_2(E \setminus S)$. Let $r = \lvert I \rvert$ at the end. The algorithm makes $r + 1$ searches, and it asks at most $(r + 1)(r + 2) \lvert E \rvert$ questions. For $r \ge 1$ this is $O(r^2 \lvert E \rvert)$.
:::

::: proof
By @lem:mati-path each search except the last one makes $I$ larger by one element, and $I$ stays independent in both matroids. So there are $r + 1$ searches.

*The certificate.* In the last search let $R$ be the set of the reached elements, and $S = E \setminus R$. We show that $I \cap S$ is a maximal subset of $S$ that is independent in $M_1$. Let $x \in S \setminus I$. It is not reached, so it is not a start, and $I + x$ contains a circuit $C$ of $M_1$. For each $y \in C - x$ the arc $y \to x$ exists (@lem:mati-unique-circuit). So $y$ is not reached either, and $C \subseteq (I \cap S) + x$. Hence $\lvert I \cap S \rvert = r_1(S)$.

In the same way let $x \in R \setminus I$. It is reached and not an end, so $I + x$ contains a circuit $C$ of $M_2$. For each $y \in C - x$ the arc $x \to y$ exists, so $y$ is reached, and $C \subseteq (I \cap R) + x$. Hence $\lvert I \cap R \rvert = r_2(R)$. Together $\lvert I \rvert = r_1(S) + r_2(E \setminus S)$, and by @eq:mati-weak no common independent set is larger.

*The questions.* Let $\lvert I \rvert = i$ in a search. We ask at most twice for each $x \notin I$ if $I + x$ is independent, once for each matroid. We ask at most twice for each pair of $y \in I$ and $x \notin I$. These are at most $2(i + 1) \lvert E \rvert$ questions. The sum over $i = 0, \dots, r$ is $(r + 1)(r + 2) \lvert E \rvert$.
:::

This is a second proof of @thm:mati-intersection, and it does not use the first one.

::: example ex:mati-run (The last search)
Let the edge $f$ have the color 4 again. The algorithm adds $a$, $b$, $c$ and $d$ as in the greedy choice. In the fifth search the starts are $g$ and $i$. Both have the color 4, so their only arc of the second matroid goes to $d$. From $d$ we reach $f$, $g$ and $i$. The edge $f$ has the color 4 too, and it only leads back to $d$. So $R = \{d, f, g, i\}$, and no end is reached: the only end is $h$. The certificate is $S = \{a, b, c, e, h\}$. This is the set of @fig:mati-certificate, and now we know how it was found.
:::

For the two partition matroids of a bipartite graph (@ex:mati-bipartite) the path of the algorithm is an augmenting path of the matching, as in D1.

::: check chk:mati-algorithm
1. In @fig:mati-exchange, which path do you get from the start $i$? Which set does it give?
2. Let $M_1 = M_2$. What do the starts and the ends look like, and how long are the paths?
3. The element $x$ is a loop of $M_1$ and not in $I$. Which arcs enter it?
4. Why does the algorithm stop after at most $\lvert E \rvert + 1$ searches, if we know nothing about the matroids?
:::
