---
title: Several arborescences at once
---

The source $r$ wants two independent networks. If one arc fails, the message still arrives over the other one. So we look for two arborescences, as in @sec:spst-arborescences, with the root $r$ and no common arc. Take the digraph with the arcs $r \to 1$, $r \to 2$, $1 \to 2$, $2 \to 1$, $1 \to 3$, $2 \to 3$. It has six arcs, and two arborescences on four vertices need exactly six. Take the arcs $r \to 1$ and $r \to 2$ first, because they look safe. Then only $1 \to 2$, $2 \to 1$, $1 \to 3$ and $2 \to 3$ are left. None of them enters $\{1, 2, 3\}$, and there is no second arborescence. But $\{r \to 1, 1 \to 2, 1 \to 3\}$ and $\{r \to 2, 2 \to 1, 2 \to 3\}$ work, as @fig:spst-disjoint shows.

::: figure fig:spst-disjoint {fig=c7-spst-disjoint width=0.95}
Left: two arborescences with the root $r$ and no common arc, one solid and one dashed. Right: the same digraph. Exactly two arcs enter each of the sets in the closed curves. These are the sets $\{1\}$, $\{2\}$, $\{3\}$, $\{1, 2\}$ and $\{1, 2, 3\}$. So there is no third arborescence, and no arc can be wasted.
:::

## The condition

Each arborescence has an arc into each nonempty set $U \subseteq V \setminus \{r\}$. So $k$ arborescences without a common arc need at least $k$ arcs into each such set. This obvious condition is enough.

::: theorem thm:spst-disjoint-arborescences (Edmonds: disjoint arborescences) {lean="none: Mathlib has no packing theorem for arborescences; checked by the Go tests"}
Let $r$ be a vertex of a digraph $D = (V, A)$, and let $k \ge 1$. The following are equivalent.

1. There are $k$ arborescences with the root $r$ such that no two of them have a common arc.
2. $\lvert \delta^-(U) \rvert \ge k$ for each nonempty set $U \subseteq V \setminus \{r\}$.
:::

For $k = 1$ the condition says that each vertex is reachable from $r$. The proof below is by Lovász [@lovasz1976]. It grows one arborescence arc by arc, and takes care that the rest stays good enough for $k - 1$ others. It needs one inequality. For any set $B$ of arcs write $\delta_B^-(U) = \delta^-(U) \cap B$. Then
$$ \lvert \delta_B^-(U \cap U') \rvert + \lvert \delta_B^-(U \cup U') \rvert \le \lvert \delta_B^-(U) \rvert + \lvert \delta_B^-(U') \rvert . $$ {#eq:spst-submodular}
We check it for each arc $(x, y)$. If it enters $U \cap U'$, then $y$ is in both sets and $x$ is missing in one of them, so it enters this one. If it enters $U \cup U'$, then $x$ is in neither set and $y$ is in one of them, so it enters this one. If it enters both $U \cap U'$ and $U \cup U'$, then $y$ is in both sets and $x$ is in neither, so it enters both $U$ and $U'$.

::: proof
We have seen that 1 implies 2. For the converse we use induction on $k$, and the case $k = 0$ of no arborescence is trivial. Let $k \ge 1$, and let condition 2 hold. It is enough to find an arborescence $F$ with
$$ \lvert \delta_B^-(U) \rvert \ge k - 1 \ \text{ for each nonempty } U \subseteq V \setminus \{r\}, \quad \text{where } B = A \setminus F . $$ {#eq:spst-rest}
Then the digraph with the arcs $B$ has $k - 1$ further arborescences by induction.

We keep a set $X$ of vertices with $r \in X$ and a set $F$ of arcs with both ends in $X$, such that $F$ is an arborescence on $X$ and @eq:spst-rest holds. We start with $X = \{r\}$ and $F = \emptyset$. Let $X \ne V$. *Claim: some arc $a \in B$ goes from $X$ to a vertex outside of $X$, and @eq:spst-rest still holds for $F \cup \{a\}$.* Then we add $a$ to $F$ and its head to $X$, until $X = V$.

First a remark. If $U$ has no vertex in $X$, then no arc of $F$ enters $U$. So by condition 2
$$ \lvert \delta_B^-(U) \rvert = \lvert \delta^-(U) \rvert \ge k \quad \text{if } U \cap X = \emptyset, \ U \ne \emptyset . $$ {#eq:spst-outside}
Call a set $U \subseteq V \setminus \{r\}$ *critical* if $U \not\subseteq X$ and $\lvert \delta_B^-(U) \rvert = k - 1$. If we take an arc $a$ out of $B$ whose head is outside of $X$, then @eq:spst-rest can fail only for a critical set that $a$ enters.

*Case 1: there is no critical set.* By @eq:spst-outside at least $k \ge 1$ arcs of $B$ enter $V \setminus X$. Any of them will do.

*Case 2: there is a critical set.* Let $U$ be a critical set with the smallest number of vertices. The set $U \setminus X$ is not empty. By @eq:spst-outside at least $k$ arcs of $B$ enter it. Only $k - 1$ arcs of $B$ enter $U$. So some arc $a = (v, w)$ of $B$ enters $U \setminus X$ and does not enter $U$. This means $w \in U \setminus X$ and $v \in U \cap X$. So $a$ goes from $X$ to a vertex outside of $X$.

Suppose that $a$ enters a critical set $U'$. Then $w \in U'$ and $v \notin U'$. The sets $U \cap U'$ and $U \cup U'$ contain $w$ and do not contain $r$. By @eq:spst-rest and @eq:spst-submodular,
$$ (k - 1) + (k - 1) \le \lvert \delta_B^-(U \cap U') \rvert + \lvert \delta_B^-(U \cup U') \rvert \le \lvert \delta_B^-(U) \rvert + \lvert \delta_B^-(U') \rvert = 2(k - 1) . $$
So $\lvert \delta_B^-(U \cap U') \rvert = k - 1$. Since $w \in U \cap U'$ is outside of $X$, the set $U \cap U'$ is critical. It does not contain $v \in U$, so it is smaller than $U$. This contradicts the choice of $U$. Hence $a$ enters no critical set, and the claim holds.
:::

## Finding them

The proof is an algorithm. For an arc $a = (v, w)$ from $X$ to the outside we have to test if @eq:spst-rest survives without $a$. Only sets that contain $w$ and not $r$ matter. So the test is one maximum flow from $r$ to $w$ in the digraph $(V, B \setminus \{a\})$ with unit capacities, where parallel arcs become one arc with their number as capacity. By @thm:flw-max-flow-min-cut the arc is good if and only if the flow has at least the value $k - 1$. If $a$ fails, there is a critical set $U'$ that $a$ enters. Later $B$ is smaller, and by @eq:spst-rest still $k - 1$ arcs enter $U'$. So $a$ fails until its head is in $X$. Hence each arc is tested at most once for each arborescence. This makes at most $km$ flow computations. Our program is for small digraphs, and it tries all sets.

```go file=examples/C7/paths/disjoint.go region=grow
for reached := 1 << r; reached != 1<<d.N-1; {
    for i, a := range d.Arcs {
        if !left[i] || reached>>a.From&1 == 0 || reached>>a.To&1 == 1 {
            continue
        }
        left[i] = false
        if low, _ := weakest(d, r, left); low >= k-1 { // the rest is still good for k−1 arborescences
            tree = append(tree, i)
            reached |= 1 << a.To
            break
        }
        left[i] = true
    }
}
```

The theorem contains the theorem of Menger for arcs (@exr:spst-menger). It also gives a strange fact. Suppose that for *each single* vertex $v$ there are $k$ paths from $r$ to $v$ without a common arc, a different system of paths for each $v$. Then one system of $k$ arborescences serves all vertices at the same time.

For graphs the question is how many spanning trees without a common edge a graph has. There, the count of edges across a cut is not enough, and partitions as in @sec:spst-cut-relaxation take the place of the cuts. This is a theorem of Nash-Williams and Tutte. Chapter 8 proves it with matroids.

::: check chk:spst-disjoint
1. Remove the arc $r \to 1$ from the example. How many arborescences without a common arc are there now?
2. The arcs $r \to 1$, $1 \to 2$, $2 \to 3$, $3 \to r$ form a directed cycle, and each of them appears three times. What is the largest $k$?
3. Give a digraph in which two arcs enter each single vertex $v \ne r$, but there are no two arborescences without a common arc.
:::
