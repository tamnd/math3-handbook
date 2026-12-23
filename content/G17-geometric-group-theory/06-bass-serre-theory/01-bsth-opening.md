---
title: "Groups that act on trees"
---

The group $\mathbb{Z}$ moves the line by whole steps. When we glue the points of each orbit, we get a circle with one vertex and one edge. So we need graphs with loops, and we need directions of the edges.

## Graphs with directed edges

In this chapter a *graph* is a connected topological graph (@def:svk-graph). Each edge $e$ has a *start* $e_-$ and an *end* $e_+$. The two can be equal, and two vertices can be joined by several edges. A Cayley graph has one edge from $g$ to $gs$ for each pair $(g, s)$. A path can run through an edge forward or backward. A path is *reduced* if it never runs through an edge and then at once through the same edge back.

A *tree* is a graph in which no closed path of positive length has distinct edges. Then no closed path of positive length is reduced. For the shortest closed part of such a path passes different vertices and does not turn back, so its edges are distinct. So any two vertices $v$ and $w$ of a tree are the ends of exactly one reduced path. We write $[v, w]$ for it, and $d(v, w)$ for its length.

::: lemma lem:bsth-local (Locally injective maps to a tree)
Let $f \colon X \to T$ be a map from a graph to a tree that sends vertices to vertices and edges to edges and keeps the directions. Suppose that at each vertex of $X$ different starting edges have different images, and different ending edges too. Then $f$ is injective, and $X$ is a tree.
:::

::: proof
The image of a reduced path is a reduced path. If $f(v) = f(w)$ for two vertices $v \neq w$, then a reduced path from $v$ to $w$ has a closed reduced image of positive length. This is impossible in $T$. So $f$ is injective on the vertices. Two edges with the same image have then the same start, so they are equal. A closed reduced path in $X$ has a closed reduced image, so its length is $0$.
:::

A second tool shrinks parts of a tree. Let $E'$ be a set of edges of a tree $T$. Shrink each component of $T$ without these edges to a point. The result is a graph with the edges $E'$, and it is again a tree. For in a closed reduced path of it we can insert reduced paths inside the components that were shrunk. This gives a closed reduced path in $T$, so its length is $0$.

## Actions

::: definition def:bsth-action (Action on a tree)
An **action on a tree** $T$ of a group $G$ is an action on the vertices and on the edges of $T$ such that $g$ maps the ends of $e$ to the ends of $ge$. An element $g$ *inverts* $e$ if $ge = e$ and $g$ exchanges the ends of $e$. The action is *without inversions* if no element inverts an edge.
:::

Let $G$ act without inversions. Then we can choose the directions of the edges such that $G$ keeps them, one choice for each orbit. The *quotient graph* $G \backslash T$ has the orbits of vertices as its vertices and the orbits of edges as its edges, with the start and the end that they inherit. It can have loops and double edges. We write $G_v$ and $G_e$ for the stabilizers of a vertex and an edge. Without inversions, $G_e$ lies in $G_{e_-}$ and in $G_{e_+}$.

Inversions are easy to remove. Put a new vertex in the middle of each edge. An element that inverted $e$ now fixes this vertex. So on the *subdivided* tree each action is without inversions.

::: example ex:bsth-three (Three actions)
@fig:bsth-opening shows three trees with their quotient graphs.

- **$\mathbb{Z}$ on a line.** The vertices are the integers, and $n$ moves $x$ to $x + n$. The quotient graph is one loop.
- **$F_2$ on its Cayley graph.** There is one orbit of vertices, and there is one orbit of edges for each letter. The quotient graph has one vertex and two loops.
- **$D_\infty$ on a line.** The reflections $x \mapsto -x$ and $x \mapsto 1 - x$ generate the group. The second one inverts the edge from $0$ to $1$, so we subdivide. The quotient graph is one edge. Its two vertices come from $0$ and $\frac12$, and their stabilizers have order $2$.
:::



In the first two examples only the element $1$ fixes a vertex. Such an action is *free*.

## Free actions

The next lemma lifts a maximal tree (@def:svk-maximal-tree) of the quotient graph.

::: lemma lem:bsth-lift (A tree of representatives)
Let $G$ act without inversions on a tree $T$. There is a subtree $T_0 \subseteq T$ that contains exactly one vertex of each orbit. The map $T_0 \to G \backslash T$ is injective, and its image is a maximal tree.
:::

::: proof
Consider the subtrees that contain at most one vertex of each orbit. The union of a chain of them is again one, so by Zorn's lemma (@thm:cho-zorn) there is a maximal one, $T_0$. Suppose that it misses some orbit. A path from $T_0$ to a vertex of this orbit has a first vertex $w$ whose orbit is missed. The vertex before $w$ is $gx$ for some $x \in T_0$. Then an edge joins $g^{-1}w$ to $x$, and we can add it to $T_0$. This contradicts the choice of $T_0$.

If $e$ and $ge$ are edges of $T_0$, then their starts lie in one orbit, so they are equal. In the same way their ends are equal, and so $ge = e$. So the map to the quotient graph is injective. Its image is a tree with all vertices.
:::

::: theorem thm:bsth-free (Free groups and trees) {lean="none: Mathlib states the theorem on subgroups by free groupoids and has no actions on trees"}
A group $G$ is free exactly if it acts freely and without inversions on a tree. In this case let $T_0$ be as in @lem:bsth-lift, and let $S$ be the set of all $s \in G$ with $s \neq 1$ for which an edge starts in $T_0$ and ends in $sT_0$. Then $S$ is a basis of $G$. Its elements correspond to the edges of $G \backslash T$ outside the maximal tree.
:::

::: proof
Let $G$ be free with basis $S$. A closed reduced path in the Cayley graph of $G$ and $S$ reads a reduced word that is $1$ in $G$. By @thm:pres-reduced-unique this word is empty. So the Cayley graph is a tree, and $G$ acts on it freely and keeps the directions of the edges.

Now let $G$ act freely and without inversions on $T$, with directions that $G$ keeps. The subtrees $gT_0$ contain all vertices. They are disjoint: if $gx = hy$ with $x, y \in T_0$, then $x$ and $y$ lie in one orbit. So $x = y$, and $g^{-1}h$ fixes $x$, so $g = h$. Shrink each $gT_0$ to a point. The result is a tree $T'$, and its vertices correspond to the elements of $G$.

Let $e$ be an edge of $T'$ that starts at $1$. It ends at some $s \neq 1$, and $s \in S$. Different edges $e$ give different $s$, since two edges with the same ends would form a circuit in $T'$. For each $g \in G$ the edges that start at $g$ go to the elements $gs$ with $s \in S$. So $T'$ is the Cayley graph of $G$ and $S$. It is connected, so $S$ generates $G$. An edge from $1$ to $s$ and an edge from $1$ to $s^{-1}$ cannot both exist. For $s$ would move the second one to an edge from $s$ to $1$, and there would be two edges with the ends $1$ and $s$. So $S$ and $S^{-1}$ are disjoint, and a nonempty reduced word in the letters of $S$ is a reduced path in $T'$. This path is not closed, so the word is not $1$ in $G$. So $S$ is a basis. Each orbit of edges outside the translates of $T_0$ has exactly one edge that starts in $T_0$, and this gives the last claim.
:::

If the quotient graph is finite with $V$ vertices and $E$ edges, then the rank is
$$ E - (V - 1) = E - V + 1 . $$ {#eq:bsth-rank}

::: corollary cor:bsth-nielsen-schreier (Subgroups of free groups) {lean="none: this is a second proof of a theorem of A3"}
Each subgroup of a free group is free.
:::

::: proof
A free group acts freely and without inversions on a tree, and each subgroup does the same.
:::

This is @thm:pres-nielsen-schreier, and @cor:covr-nielsen-schreier proves it by covering spaces. If $H \leq F(S)$ and $T$ is the Cayley graph, then $H \backslash T$ is the Schreier graph of $H$. In the rest of the chapter we ask what the group is if the stabilizers are not trivial.

::: check chk:bsth-opening
1. Let $\mathbb{Z}/2$ act on a tree with one edge by exchanging the two vertices. What does the subdivision change?
2. $F_2$ acts on its Cayley graph. Let $H$ be the subgroup of the words with an even number of letters. How many vertices and edges has $H \backslash T$, and what is the rank of $H$?
3. Can the group $\mathbb{Z}/3$ act freely on a tree?
:::
