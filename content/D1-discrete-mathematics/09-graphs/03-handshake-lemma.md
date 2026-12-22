---
title: The handshake lemma
---

Chapter 1 counted handshakes at a meeting and found that the counts add up to an even number. In the words of graphs the people are the vertices, the handshakes are the edges, and the counts are the degrees. This section states the result for graphs, draws its consequences, and then asks the converse question: which lists of numbers are the degrees of a graph?

## The degree sum

::: theorem thm:handshake (Handshake lemma)
In every graph $G = (V, E)$,
$$ \sum_{v \in V} \deg(v) = 2 \lvert E \rvert . $$ {#eq:graph-handshake}
:::

::: proof
Count the pairs $(v, e)$ with $v \in V$, $e \in E$ and $v \in e$, as in @fig:handshake. For a fixed vertex $v$ there are $\deg(v)$ such edges, so the number of pairs is the sum of the degrees. For a fixed edge $e$ there are 2 such vertices, its two ends, so the number of pairs is $2 \lvert E \rvert$. The two counts agree by [[double-counting|double counting]]. This is the proof of @prop:handshake-count with other words.
:::

::: lean thm:handshake
:::

::: figure fig:handshake {fig=d1-handshake width=0.6}
Each edge has two ends, marked by the short thick pieces. A vertex of degree $d$ carries $d$ ends, and the number next to each vertex is its degree. The degrees add up to $2 + 3 + 2 + 2 + 4 + 1 = 14$, twice the number 7 of edges. The two vertices of odd degree are hollow.
:::

::: theorem thm:odd-degree-even (Odd degrees come in pairs)
In every graph the number of vertices of odd degree is even.
:::

::: proof
Split the sum @eq:graph-handshake into the vertices of even degree and the vertices of odd degree. The total is even, and the part over the even degrees is even, so the part over the odd degrees is even. A sum of odd numbers is even only when it has an even number of terms.
:::

::: lean thm:odd-degree-even
:::

These two results give quick tests that a graph does not exist. A graph with the degrees $3, 3, 3, 3, 3, 3, 3$ would have $21/2$ edges, so there is no 3-regular graph on 7 vertices. In general, a $k$-regular graph on $n$ vertices has $nk/2$ edges, so $nk$ must be even.

::: corollary cor:graph-average-degree (The average degree)
A graph with $n \ge 1$ vertices and $m$ edges has the average degree $2m/n$, and $\delta(G) \le 2m/n \le \Delta(G)$.
:::

::: proof
The average of the $n$ degrees is their sum divided by $n$, which is $2m/n$ by @thm:handshake. An average lies between the smallest and the largest of the numbers.
:::

::: lean cor:graph-average-degree
:::

::: example ex:graph-polyhedron-faces (Corners of a solid)
A solid has 12 corners, and at each corner 5 edges meet. The graph of its corners and edges is 5-regular on 12 vertices, so it has $12 \cdot 5 / 2 = 30$ edges. This is the icosahedron. A solid with 7 corners and 3 edges at each corner does not exist, by the count above.
:::

## Degree sequences

A list $(d_1, d_2, \dots, d_n)$ of integers with $d_1 \ge d_2 \ge \dots \ge d_n \ge 0$ is [graphic]{.idx} when it is the degree sequence of some graph. The handshake lemma gives one condition: the sum must be even. A second condition is $d_1 \le n - 1$, since a vertex has at most $n - 1$ neighbours. These two conditions are not enough. The list $(3, 3, 1, 1)$ has an even sum and no entry above 3, but it is not graphic. The two vertices of degree 3 are adjacent to all others, so each of the last two vertices has at least 2 neighbours, not 1.

Havel in 1955 and Hakimi in 1962 found a test that always works [@havel1955; @hakimi1962]. The idea is to take away a vertex of the largest degree and to see what the other degrees must become.

::: theorem thm:graph-havel-hakimi (Havel-Hakimi)
Let $d_1 \ge d_2 \ge \dots \ge d_n \ge 0$ with $n \ge 2$ and $d_1 \le n - 1$. Let $d'$ be the list of $n - 1$ numbers that we get from $(d_2, \dots, d_n)$ when we subtract 1 from each of the first $d_1$ entries $d_2, \dots, d_{d_1 + 1}$. Then $d$ is graphic if and only if $d'$ is graphic.
:::

::: proof
Suppose $d'$ is graphic, the degree sequence of a graph $H$ on vertices $v_2, \dots, v_n$, where $v_i$ has the degree $d_i - 1$ for $2 \le i \le d_1 + 1$ and $d_i$ for $i > d_1 + 1$. Add a new vertex $v_1$ and join it to $v_2, \dots, v_{d_1 + 1}$. The new graph has the degrees $d_1, d_2, \dots, d_n$.

Conversely, suppose $d$ is graphic. Among all graphs on the vertices $v_1, \dots, v_n$ with $\deg(v_i) = d_i$ for all $i$, choose one, $G$, in which $v_1$ has as many neighbours as possible in the set $S = \{v_2, \dots, v_{d_1 + 1}\}$. We show that $N(v_1) = S$. If not, then since $\lvert N(v_1) \rvert = d_1 = \lvert S \rvert$, there is a vertex $v_i \in S$ that is not a neighbour of $v_1$, and a vertex $v_j \notin S$, $j \ge 2$, that is a neighbour of $v_1$. Since $i < j$, we have $d_i \ge d_j$.

Let $A = N(v_i) \setminus \{v_j\}$ and $B = N(v_j) \setminus \{v_i\}$. If $v_i v_j$ is an edge, each of the two sets loses one element, and otherwise neither loses one. In both cases $\lvert A \rvert - \lvert B \rvert = d_i - d_j \ge 0$. The vertex $v_1$ is in $B$ and not in $A$. A set $A$ with at least as many elements as $B$ cannot be a subset of $B$ when $B$ has an element outside $A$. So there is a vertex $w \in A \setminus B$: it is adjacent to $v_i$, not adjacent to $v_j$, and different from $v_1$ and $v_j$.

Now remove the edges $v_1 v_j$ and $v_i w$, and add the edges $v_1 v_i$ and $v_j w$. The two new edges were not edges before, so the result is a graph. Each of $v_1, v_i, v_j, w$ loses one edge and gains one, so all degrees stay the same. But $v_1$ now has one more neighbour in $S$. This contradicts the choice of $G$. So $N(v_1) = S$, and $G - v_1$, the graph without $v_1$ and its edges, has the degree sequence $d'$ after sorting.
:::

::: lean thm:graph-havel-hakimi
:::

The theorem turns into an algorithm. Sort the list, take away the first entry $k$, subtract 1 from the next $k$ entries, and repeat. The list is graphic when we reach a list of zeros, and it is not when an entry becomes negative or when $k$ is larger than the number of entries left.

::: algorithm alg:havel-hakimi (Is a list graphic?)
1. repeat:
2. $\quad$ sort the list in decreasing order
3. $\quad$ if the list is empty or its first entry is 0, stop: the list is graphic
4. $\quad$ remove the first entry $k$; if fewer than $k$ entries are left, stop: not graphic
5. $\quad$ subtract 1 from each of the first $k$ entries; if one becomes negative, stop: not graphic
:::

::: lean alg:havel-hakimi
:::

```go file=examples/D1/havelhakimi/havelhakimi.go region=havel-hakimi
for {
    sort.Sort(sort.Reverse(sort.IntSlice(d))) // the largest degree first
    if len(d) == 0 || d[0] == 0 {
        return true // no degree is left: the graph with no edges
    }
    k := d[0]
    d = d[1:] // take away a vertex of the largest degree k
    if k > len(d) {
        return false // too few other vertices
    }
    for i := 0; i < k; i++ {
        d[i]-- // join it to the k vertices of the next largest degrees
        if d[i] < 0 {
            return false
        }
    }
}
```

::: example ex:graph-hh-run (Two runs)
Take $(3, 3, 2, 2, 2)$. Remove 3 and subtract 1 from the next three entries: $(2, 1, 1, 2)$, sorted $(2, 2, 1, 1)$. Remove 2: $(1, 0, 1)$, sorted $(1, 1, 0)$. Remove 1: $(0, 0)$. All zeros, so the list is graphic. Now take $(4, 4, 4, 1, 1)$. Remove 4: $(3, 3, 0, 0)$. Remove 3: three entries must lose 1, and two of them are 0, so each becomes $-1$. The list is not graphic.
:::

The function `Realize` in `examples/D1/havelhakimi` follows the same steps but keeps the names of the vertices. Each step adds the edges from the removed vertex to the $k$ vertices that lose 1, so the first part of the proof builds the graph. The tests compare the answer with a list of all graphs for $n \le 6$, and with the test of Erdős and Gallai of @exr:graph-erdos-gallai for $n \le 9$.

::: pitfall pit:graph-sort-each-step (Sort at each step)
The theorem takes away a vertex of the largest degree and lowers the next largest degrees. After one step the list may be out of order, as $(2, 1, 1, 2)$ above, and it must be sorted again. Lowering the wrong entries can turn a graphic list into a list that is not graphic.
:::

::: check chk:graph-handshake
1. A graph has the degrees $4, 3, 3, 2, 2, 2$. How many edges does it have?
2. Is there a graph with 5 vertices of degree 3 and some vertices of degree 2?
3. Run @alg:havel-hakimi on $(3, 3, 3, 3)$ and on $(3, 3, 1, 1)$.
:::
