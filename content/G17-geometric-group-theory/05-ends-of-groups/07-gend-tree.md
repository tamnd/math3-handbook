---
title: "The structure tree"
---

In a tree $T$ each edge cuts the set of the other edges into two sides, and the sides of different edges are nested. We now go back from nested cuts to a tree. Each cut becomes an edge. The difficult part is to find the vertices.

Let $\mathcal{E}$ be a nonempty set of cuts of a graph $X$ with these three properties.

1. If $C \in \mathcal{E}$, then $C^* \in \mathcal{E}$.
2. Any two cuts in $\mathcal{E}$ are nested.
3. For $C, D \in \mathcal{E}$ there are only finitely many $E \in \mathcal{E}$ with $C \subseteq E \subseteq D$.

A set of narrow cuts of $X$ always has the third property. Take a path from a vertex of $C$ to a vertex of $D^*$. If $C \subseteq E \subseteq D$, then the path contains an edge of $\partial E$. By @lem:gend-finitely-many there are finitely many such $E$.

We think of $C$ as an arrow that points into the side $C$, and of $C^*$ as the same edge with the opposite arrow. When do two arrows $C$ and $D$ point at the same vertex? Then each of them points away from the other, so $C^* \subseteq D$, and there is no edge between them (@fig:gend-tree).

::: figure fig:gend-tree {fig=g17-gend-tree width=0.95}
From cuts to a tree. Left: three nested cuts $C, D, E$ whose arrows point into the same region. The sets $C^*$, $D^*$ and $E^*$ are disjoint, and no other cut separates two of them. Right: the three cuts are three edges with one common vertex.
:::

::: definition def:gend-structure-tree (Structure tree)
For $C, D \in \mathcal{E}$ let $C \approx D$ if $C = D$, or if $C^* \subsetneq D$ and there is no $E \in \mathcal{E}$ with $C^* \subsetneq E \subsetneq D$. By the next proposition this is an equivalence relation. Let $[C]$ be the class of $C$. The **structure tree** $T(\mathcal{E})$ has the classes as its vertices. It has one edge for each pair $\{ C, C^* \}$, and this edge joins $[C^*]$ and $[C]$.
:::

::: proposition prop:gend-structure-tree (The structure tree is a tree)
The relation $\approx$ is an equivalence relation on $\mathcal{E}$, and $T(\mathcal{E})$ is a tree.
:::

::: proof
*Symmetry.* If $C^* \subsetneq D$, then $D^* \subsetneq C$, and $C^* \subsetneq E \subsetneq D$ is the same as $D^* \subsetneq E^* \subsetneq C$. So $C \approx D$ gives $D \approx C$.

*Transitivity.* Let $C \approx D \approx E$ be three different cuts. So $C^* \subsetneq D$ and $E^* \subsetneq D$. We first show $C^* \subsetneq E$. One of the corners of $C$ and $E$ is empty.

- If $C \cap E = \emptyset$, then $C \subseteq E^* \subseteq D$. With $C^* \subseteq D$ this gives $D = V$, which is false.
- If $C^* \cap E = \emptyset$, then $C^* \subseteq E^* \subsetneq D$. There is nothing between $C^*$ and $D$, so $E^* = C^*$ and $E = C$, which is false. The case $C \cap E^* = \emptyset$ is the same.
- So $C^* \cap E^* = \emptyset$, that is, $C^* \subseteq E$. If $C^* = E$, then $C = E^* \subseteq D$, and again $D = V$.

Now suppose that $F \in \mathcal{E}$ satisfies $C^* \subsetneq F \subsetneq E$. One of the corners of $F$ and $D$ is empty.

- If $F \subseteq D$, then $C^* \subsetneq F \subseteq D$ gives $F = D$. So $D \subseteq E$, and $E^* \subseteq D \subseteq E$, which is false. If $D \subseteq F$, then again $E^* \subseteq D \subseteq F \subseteq E$.
- The sets $F$ and $D$ both contain $C^* \neq \emptyset$, so they are not disjoint.
- If $F^* \subseteq D$, then $E^* \subsetneq F^* \subseteq D$. There is nothing between $E^*$ and $D$, so $F^* = D$. But $C^*$ lies in $F$ and in $D$, a contradiction.

So $C \approx E$.

*No loops.* If $C^* \approx C$, then $C^* = C$ or $C \subsetneq C$. Both are false. So each edge has two different end points.

*Connected.* Each vertex is an end point of an edge, so we join two edges. We may choose the names $C, D$ of the two edges such that $C \subseteq D$, since the cuts are nested. By property 3 there is a chain $C = E_0 \subsetneq E_1 \subsetneq \cdots \subsetneq E_n = D$ in $\mathcal{E}$ that cannot be refined. Then $E_i^* \approx E_{i+1}$ for each $i$. So the edge of $E_i$ has the end point $[E_i^*] = [E_{i+1}]$ in common with the edge of $E_{i+1}$.

*No closed path.* Let a path run through the edges $C_1, C_2, \dots, C_n$, each as an arrow in the direction of the path, and let it not go back at once, so $C_{i+1} \neq C_i^*$. The arrow $C_i$ ends where $C_{i+1}$ begins, so $C_i \approx C_{i+1}^*$ and $C_i \neq C_{i+1}^*$. By the definition $C_i^* \subsetneq C_{i+1}^*$, that is, $C_{i+1} \subsetneq C_i$. So $C_1 \supsetneq C_2 \supsetneq \cdots \supsetneq C_n$. If the path were a circuit, we could go around once more and get $C_1 \supsetneq C_1$.
:::

An automorphism $g$ of $X$ with $g\mathcal{E} = \mathcal{E}$ acts on $T(\mathcal{E})$ by $g[C] = [gC]$. It *inverts* an edge if it exchanges the end points of the edge. A group acts *without inversions* if no element inverts an edge.

::: theorem thm:gend-structure-tree (Groups with more than one end act on trees)
Let $G$ be a finitely generated group with more than one end. Then $G$ acts without inversions on a tree such that all edges form one orbit, the stabilizer of each edge is finite, and no vertex is fixed by $G$.
:::

::: proof
Let $X$ be the simple Cayley graph of $G$ for a finite generating set, and choose a cut $A \in \mathcal{M}$ by @prop:gend-cuts-ends and @thm:gend-nested. Let
$$ \mathcal{E} = \{ gA : g \in G \} \cup \{ gA^* : g \in G \} . $$
This is a subset of $\mathcal{M}$. So its cuts are narrow and nested, and $\mathcal{E}$ has the three properties. The group acts on the tree $T = T(\mathcal{E})$, and all edges form one orbit.

*Stabilizers.* If $g$ maps the edge $\{ A, A^* \}$ to itself, then $g \, \partial A = \partial A$, and $g$ permutes the finite set of the end points of the edges of $\partial A$. Since $G$ acts freely on the vertices of $X$, a point $x$ and its image $gx$ determine $g$. So the stabilizer is finite. The other stabilizers are its conjugates.

*Each side contains smaller cuts.* We claim that for each $C \in \mathcal{E}$ there is $D \in \mathcal{E}$ with $D \subsetneq C$. It is enough to show this for $A$ and for $A^*$, since each $C$ is a translate of one of them. Choose a finite connected set $K$ that contains $1$ and the end points of all edges of $\partial A$. The set $A$ is infinite, so by @lem:gend-translates there is $g \in G$ with $gK \subseteq A$. Then all edges of $\partial(gA)$ are edges between vertices of $A$. The set $A^*$ is connected and contains none of them, so it lies in $gA$ or in $gA^*$. So one of the cuts $gA^*, gA$ lies in $A$. We call it $D$. Its boundary edges do not leave $A$, so $D \neq A$. For $A^*$ we use $h$ with $hK \subseteq A^*$.

*No fixed vertex of $T$.* Suppose that $G$ fixes the vertex $v$ of $T$. Some edge has the end point $v$. All edges form one orbit and $v$ is fixed, so each edge has the end point $v$. Choose $C \in \mathcal{E}$ with $[C^*] = v$, and $D \in \mathcal{E}$ with $D \subsetneq C$. By property 3 we can choose $D$ such that no cut of $\mathcal{E}$ lies strictly between $D$ and $C$. Then $D^* \approx C$, so $[D^*] = [C] \neq v$. The edge of $D$ also has the end point $v$, so $[D] = v$. The edges of $C$ and of $D$ join the same two vertices of the tree $T$, so they are the same edge, and $D = C$ or $D = C^*$. This contradicts $D \subsetneq C$.

*Inversions.* If an element $g$ inverts the edge of $hA$, then $g(hA) = hA^*$, and $h^{-1}gh$ maps $A$ to $A^*$. If there is no element that maps $A$ to $A^*$, then $G$ acts on $T$ without inversions, and we are done.

Suppose that some element maps $A$ to $A^*$. Then $\mathcal{E} = \{ gA : g \in G \}$. Let $T'$ be the tree that we get from $T$ when we put a new vertex in the middle of each edge. The edges of $T'$ are the halves of the edges of $T$. The half that ends at $[C]$ belongs to the cut $C$, so the edges of $T'$ correspond to the cuts in $\mathcal{E}$, and they form one orbit. An element that keeps a half also keeps the whole edge, so the stabilizers are finite. No element exchanges an old vertex and a new one, so there are no inversions. An old vertex is not fixed by $G$, as we saw. If $G$ fixed a new vertex, then it would keep an edge of $T$. But the stabilizer of an edge is finite and $G$ is infinite.
:::

::: lean thm:gend-structure-tree
:::

A group that acts on a tree with a fixed vertex tells us little, since each group acts in this way on a star. So the last claim of the theorem is its heart. Chapter 6 reads the structure of $G$ from the action: $G$ is built from the stabilizers of vertices, and it is glued along the finite stabilizer of an edge. This is the theorem of Stallings. Chapter 6 also shows the converse.

::: figure fig:gend-nested {fig=g17-gend-nested width=0.95}
The group $\mathbb{Z}/2 * \mathbb{Z}/3$. Left: its Cayley graph with the narrow cuts through the $c$-edges. Right: the tree $T'$. Each triangle gives a vertex of valence $3$, and each $c$-edge gives a new vertex of valence $2$.
:::

::: example ex:gend-trees (Three structure trees)
**$\mathbb{Z}/2 * \mathbb{Z}/3$.** The narrow cuts are the sides of the $c$-edges, and they form one orbit. Let $C$ point into a triangle. Then $C \approx D$ exactly if $D$ points into the same triangle. So the vertices of $T$ are the triangles, each with valence $3$. The element $c$ exchanges the end points $1$ and $c$ of an edge, so it exchanges the two sides. So we need $T'$, with valences $2$ and $3$ (@fig:gend-nested). The stabilizers of its vertices are the conjugates of $\langle c \rangle$ and of $\langle u \rangle$, and the edges have trivial stabilizers.

**The ladder.** For $\mathbb{Z} \times \mathbb{Z}/2$ the cuts $\{ x \geq n \}$ and their complements give a line. The group acts by translations, and the stabilizer of each edge and of each vertex is the factor $\mathbb{Z}/2$.

**The free group.** All narrow cuts of $F_2$ together give $T_4$ again, but there are two orbits of edges. The construction of the theorem takes one orbit, for example the cuts at the $a$-edges. An arrow $C$ from $g$ to $ga$ points into the connected set of all vertices that you can reach from $ga$ along $b$-edges. So the vertices of $T$ are the lines $g\langle b \rangle$, and each line is shrunk to a point. At each point of the line one $a$-edge ends and one begins, so $T$ has infinite valence. The stabilizer of the vertex $\langle b \rangle$ is the subgroup $\langle b \rangle$, and the edges have trivial stabilizers.
:::

So the tree need not be locally finite, although the Cayley graph is.

::: check chk:gend-tree
1. Let $\mathcal{E}$ consist of the cuts $\{ x \geq n \}$ of $\mathbb{Z}$ and their complements. Which cuts belong to the class of $\{ x \geq 0 \}$?
2. The group $D_\infty$ has the generators $c, c'$ of order $2$. Its Cayley graph is a line. Which valences has the tree $T'$, if $A$ is a side of a $c$-edge?
3. Why is the action of a finite group on a tree never as in @thm:gend-structure-tree?
:::
