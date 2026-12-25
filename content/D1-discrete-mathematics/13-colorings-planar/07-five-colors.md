---
title: The five color theorem
---

We now return to the question of the chapter: how many colors does a map need? Remove a vertex of degree at most 5, color the rest, and put it back. This plan gives six colors, and with a swap of two colors along a chain it gives five.

## Six colors

::: proposition prop:col-six-colors (Six colors suffice) {lean="none: rests on cor:col-degree-five and the deletion of a vertex from a drawing"}
Every planar graph is 6-colorable.
:::

::: proof
We use induction on the number $n$ of vertices. A graph with at most 6 vertices is 6-colorable, since each vertex can have a color of its own. Let $G$ be planar with $n \ge 7$ vertices. By @cor:col-degree-five it has a vertex $v$ of degree at most 5. The graph $G - v$ is planar, since a drawing of $G$ without the point of $v$ and the arcs at $v$ is a drawing of $G - v$. By induction it has a 6-coloring. The neighbours of $v$ use at most 5 colors, so one of the 6 colors is free for $v$.
:::

## Kempe chains

For five colors the plan fails only when $v$ has five neighbours with five different colors. Then we change the coloring of $G - v$ to free a color, with a tool that A. B. Kempe used in 1879 in an attempt to prove that four colors suffice [@kempe1879].

::: definition def:col-kempe-chain (Kempe chain)
Let $c$ be a coloring of a graph $G$, and let $i \ne j$ be two colors. Let $G_{ij}$ be the subgraph of $G$ induced by the vertices of color $i$ or $j$. A **Kempe chain** in the colors $i$ and $j$ is a connected component of $G_{ij}$. For a vertex $u$ of color $i$ or $j$, the Kempe chain of $u$ is the component of $G_{ij}$ that contains $u$.
:::

::: lean def:col-kempe-chain
:::

::: lemma lem:col-kempe-swap (Swapping the colors on a chain)
Let $c$ be a coloring of $G$, and let $K$ be a Kempe chain in the colors $i$ and $j$. Exchange the colors $i$ and $j$ on the vertices of $K$, and keep all other colors. The result is a coloring of $G$.
:::

::: proof
Let $xy$ be an edge. If neither end is in $K$, nothing changes at $xy$. If both ends are in $K$, both colors are exchanged, and they stay different. Suppose $x \in K$ and $y \notin K$. If $c(y)$ were $i$ or $j$, then $y$ would be a vertex of $G_{ij}$ joined to $x$, and so it would lie in the component $K$ of $x$. Hence $c(y)$ is neither $i$ nor $j$, and the new color of $x$, which is $i$ or $j$, differs from $c(y)$.
:::

::: lean lem:col-kempe-swap
:::

## Five colors

::: theorem thm:five-color (The five color theorem) {lean="none: rests on cor:col-degree-five and on the order of the neighbours of a vertex in a drawing"}
Every planar graph is 5-colorable.
:::

::: proof
We use induction on the number $n$ of vertices. A graph with at most 5 vertices is 5-colorable. Let $G$ be a plane graph with $n \ge 6$ vertices. By @cor:col-degree-five it has a vertex $v$ of degree at most 5, and by induction $G - v$ has a 5-coloring $c$. If the neighbours of $v$ use at most 4 colors under $c$, we give $v$ a fifth color and we are done.

So suppose that $v$ has five neighbours with five different colors. Name them $v_1, \dots, v_5$ in the clockwise order in which their arcs leave $v$, and name the colors so that $c(v_k) = k$. @fig:five-color-kempe shows this situation.

Let $K$ be the Kempe chain of $v_1$ in the colors 1 and 3 for the coloring $c$ of $G - v$. Suppose first that $v_3 \notin K$. Swap the colors 1 and 3 on $K$. By @lem:col-kempe-swap the result is a coloring of $G - v$. Now $v_1$ has color 3, and $v_3$ still has color 3, since it is not in $K$. The other neighbours keep the colors 2, 4 and 5. No neighbour of $v$ has color 1, so $v$ can take it.

Suppose next that $v_3 \in K$. Then $G - v$ has a path $P$ from $v_1$ to $v_3$ whose vertices all have color 1 or 3. With the edges $v v_1$ and $v v_3$ it forms a cycle $C$ through $v$, drawn as a closed polygon. Near $v$, the arcs to $v_1$ and $v_3$ split a small disc around $v$ into two sectors. The arc to $v_2$ starts in one of them and the arcs to $v_4$ and $v_5$ start in the other, because of the clockwise order. These arcs do not meet $C$ except at $v$, so by @thm:col-jordan the vertex $v_2$ lies on one side of $C$ and $v_4$ on the other. Every path from $v_2$ to $v_4$ in $G - v$ therefore meets a vertex of $C$ other than $v$, and these vertices have color 1 or 3. So the Kempe chain $L$ of $v_2$ in the colors 2 and 4 does not contain $v_4$. Swap the colors 2 and 4 on $L$. Now $v_2$ has color 4, $v_4$ still has color 4, and no neighbour of $v$ has color 2. Give $v$ the color 2.
:::

::: figure fig:five-color-kempe {fig=d1-five-color-kempe width=1.0}
The step of the proof of the five color theorem. The vertex $v$ is not colored yet, and its neighbours $v_1, \dots, v_5$ have the colors 1 to 5. (a) The Kempe chain of $v_1$ in the colors 1 and 3, drawn thick, does not reach $v_3$. (b) After the swap of 1 and 3 on that chain, no neighbour of $v$ has color 1, and $v$ takes it. (c) In another graph the chain of $v_1$ reaches $v_3$. With $v$ it closes a cycle, shaded, that has $v_2$ inside and $v_4$ outside, so the chain of $v_2$ in the colors 2 and 4 cannot reach $v_4$.
:::

The proof is an algorithm: it removes vertices of degree at most 5 one at a time and puts them back in reverse order, each time with at most one swap along a chain. @exr:col-five-color asks you to write it out in full.

## Four colors

::: theorem thm:four-color (The four color theorem) {lean="none: every known proof checks hundreds of configurations by computer, and there is no Lean form of it to build on"}
Every planar graph is 4-colorable.
:::

Kempe's proof of 1879 was accepted for eleven years, until P. J. Heawood found a graph on which it fails. The first correct proof, by K. Appel and W. Haken in 1976 [@appel1977], reduces the theorem to 1936 configurations, each checked by a computer.

Mathlib has no planar graphs yet, so this book records the four color theorem in Lean as a statement, `def FourColorTheorem : Prop`, without a proof. The bound four is best possible, since $K_4$ is planar and needs four colors, as does the map of @fig:map-coloring.

::: pitfall pit:col-kempe-error (Two swaps at once can fail)
Kempe tried to prove four colors in the same way. In the hard case, $v$ has degree 5 and its neighbours use four colors, one of them twice, and Kempe made two swaps along two chains, each of which frees a color by itself. But the first swap can change the second chain, and Heawood's example shows that together the swaps can leave no color free. Recompute each chain after each swap.
:::

::: check chk:col-five-colors
1. A 5-coloring of $G - v$ gives the five neighbours of $v$ the colors 1, 2, 2, 3, 4. Which color can $v$ take?
2. In the proof, why do we pick the colors 1 and 3, and not 1 and 2, for the first chain?
3. Why does the proof of @prop:col-six-colors not give 5 colors as it stands?
:::
