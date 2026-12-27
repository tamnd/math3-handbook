---
title: Examples
---

To use @thm:frai-fraisse we check the three properties for a class, and then we identify the limit by a property that has a name. This section does it for six classes. A seventh class fails amalgamation.

## Orders and graphs

::: example ex:frai-orders (Finite linear orders)
The finite linear orders have the hereditary property, and two of them have an amalgam over a common suborder $A$. Each new element of either side lies in one interval between neighboring elements of $A$, or below or above all of them. In each interval, put the new elements of the first side below those of the second. Joint embedding is the same without common elements. Let $\mathfrak{M}$ be the limit. For $a < b$ in $M$ the extension property, applied to $\{a, b\} \subseteq \{a, c, b\}$ with $a < c < b$, gives an element between $a$ and $b$. In the same way $\mathfrak{M}$ has no least and no largest element. So $\mathfrak{M}$ is a countable dense order without endpoints, and it is isomorphic to $(\mathbb{Q}, <)$ by @thm:dfn-cantor. In the other direction, @lem:dfn-extension says that $\mathbb{Q}$ has the extension property.
:::

In a graph the substructures are the induced subgraphs. So an embedding of graphs keeps edges and also keeps *non-edges*: two vertices that are not joined go to two vertices that are not joined. This matters in all the examples below.

Let $\mathfrak{A} \subseteq \mathfrak{B}_1$ and $\mathfrak{A} \subseteq \mathfrak{B}_2$ be graphs with $B_1 \cap B_2 = A$. The *free amalgam* has the vertex set $B_1 \cup B_2$, and its edges are those of $\mathfrak{B}_1$ and of $\mathfrak{B}_2$. Two vertices in $A$ are joined in $\mathfrak{B}_1$ if and only if they are joined in $\mathfrak{B}_2$, so both graphs are induced subgraphs of the free amalgam. There is no edge between $B_1 \setminus A$ and $B_2 \setminus A$.

::: example ex:frai-graphs (Finite graphs)
The finite graphs form a Fraïssé class. An induced subgraph of a finite graph is a finite graph, and there are countably many isomorphism types. The free amalgam amalgamates, and the disjoint union embeds two graphs jointly. Take $\mathfrak{A}$ to be one edge $ab$, let $\mathfrak{B}_1$ be a triangle $abc$, and let $\mathfrak{B}_2$ be the path $a b d$, with $d$ joined to $b$ only. @fig:frai-amalgam shows the free amalgam. Other amalgams add the edge $cd$. No amalgam identifies $c$ with $d$: then this vertex would be joined to $a$ as $c$ and not joined to $a$ as $d$. The limit is the random graph, as Section 9.6 proves.
:::

::: figure fig:frai-amalgam {fig=f8-frai-amalgam width=0.9}
Left: the common part, an edge $ab$, and the two graphs over it, a triangle $abc$ and a path $abd$. Right: their free amalgam, with the four vertices $a$, $b$, $c$, $d$ and no edge between $c$ and $d$. The picture leaves out the amalgam with the edge $cd$.
:::

::: proposition prop:frai-henson (Graphs without a complete part)
Let $n \geq 3$. The finite graphs that contain no complete subgraph on $n$ vertices form a Fraïssé class.
:::

::: proof
An induced subgraph of such a graph has no complete subgraph on $n$ vertices either, and a disjoint union has none, since a complete subgraph is connected. For amalgamation take the free amalgam $\mathfrak{C}$ of $\mathfrak{B}_1$ and $\mathfrak{B}_2$ over $\mathfrak{A}$. Let $Q$ be a set of vertices of $\mathfrak{C}$ in which any two are joined. If $Q$ had a vertex $x \in B_1 \setminus A$ and a vertex $y \in B_2 \setminus A$, then $x$ and $y$ would be joined, but the free amalgam has no such edge. So $Q \subseteq B_1$ or $Q \subseteq B_2$, and $Q$ has fewer than $n$ vertices.
:::

The limit of this class is the **Henson graph** $\mathfrak{H}_n$. For $n = 3$ it is the countable ultrahomogeneous graph without triangles in which each finite graph without triangles sits.

## Partial orders

The free amalgam of two partial orders need not be transitive: from $x <_1 a$ and $a <_2 y$ with $a \in A$ we need $x < y$. So we add these pairs and nothing else.

::: example ex:frai-partial-orders (Finite partial orders)
Let $\mathfrak{A} \subseteq \mathfrak{B}_1$ and $\mathfrak{A} \subseteq \mathfrak{B}_2$ be finite partial orders with $B_1 \cap B_2 = A$. On $C = B_1 \cup B_2$ let $\leq$ be the transitive closure of the union of $\leq_1$ and $\leq_2$. It is reflexive and transitive.

*Short chains suffice.* Take a chain $x = c_0, c_1, \dots, c_m = y$ in which each step is a step of $\leq_1$ or of $\leq_2$. Two neighboring steps in the same order combine to one. Where a step in $B_1$ meets a step in $B_2$, the common element lies in $B_1 \cap B_2 = A$. If a step $a \leq_2 a'$ has both ends in $A$, then $a \leq_1 a'$, since both orders agree with the order of $\mathfrak{A}$. So we can combine until $x \leq_i y$ or $x \leq_i a \leq_j y$ with $a \in A$ and $i \neq j$.

*Nothing new on the pieces.* Let $x, y \in B_1$ with $x \leq y$. If $x \leq_2 y$, then $x, y \in A$ and $x \leq_1 y$. If $x \leq_1 a \leq_2 y$, then $y \in B_1 \cap B_2 = A$, so $a \leq_1 y$ and $x \leq_1 y$. If $x \leq_2 a \leq_1 y$, then $x \in A$, so $x \leq_1 a$ and again $x \leq_1 y$. The same holds for $B_2$.

*Antisymmetry.* Let $x \leq y \leq x$. If $x$ and $y$ lie in the same piece, then $x = y$ by the last step. Otherwise let $x \in B_1 \setminus A$ and $y \in B_2 \setminus A$. Then $x \leq_1 a \leq_2 y$ and $y \leq_2 a' \leq_1 x$ with $a, a' \in A$. From $a \leq_2 y \leq_2 a'$ we get $a \leq_1 a'$, so $x \leq_1 a \leq_1 a' \leq_1 x$ and $x = a \in A$, a contradiction.

So $(C, \leq)$ is a partial order, and it contains both pieces as substructures. With $A$ replaced by nothing we get joint embedding. The finite partial orders form a Fraïssé class.
:::

## Boolean algebras

We use the language with $0$, $1$, $\wedge$, $\vee$ and $'$. The Boolean algebras of F2 have $0 \neq 1$ (@def:bool-algebra), so the one-element algebra is left out. A subalgebra of a Boolean algebra satisfies the same equations, and it is again an algebra with $0 \neq 1$.

A subalgebra generated by $n$ elements is finite. Its elements are the joins of meets of the generators and their complements, and each such meet is decided by a choice of sign for each generator. There are at most $2^n$ meets of this form, and so at most $2^{2^n}$ joins. By @thm:bool-finite-representation each finite Boolean algebra is isomorphic to the algebra $\mathcal{P}(X)$ of all subsets of its set $X$ of atoms, with $X$ not empty.

Embeddings of these algebras are surjections in the other direction. A surjection $s \colon X \to Y$ gives the embedding $S \mapsto s^{-1}(S)$ of $\mathcal{P}(Y)$ into $\mathcal{P}(X)$; it is injective because $s$ is onto. Conversely let $e \colon \mathcal{P}(Y) \to \mathcal{P}(X)$ be an embedding. The sets $e(\{y\})$ for $y \in Y$ are not empty, they are pairwise disjoint, and their union is $e(Y) = X$. Let $s(x)$ be the $y$ with $x \in e(\{y\})$. Then $s$ is onto, and $e(S) = s^{-1}(S)$, since $e$ keeps finite joins. @fig:frai-boolean shows two of these embeddings.

::: example ex:frai-boolean (Finite Boolean algebras)
The finite Boolean algebras form a Fraïssé class. The hereditary property holds by the remarks above. For amalgamation, take $\mathcal{P}(Z) \to \mathcal{P}(X_1)$ and $\mathcal{P}(Z) \to \mathcal{P}(X_2)$, given by surjections $s_1 \colon X_1 \to Z$ and $s_2 \colon X_2 \to Z$. Let $X$ be the set of pairs $(x_1, x_2)$ with $s_1(x_1) = s_2(x_2)$, and let $p_1$ and $p_2$ be the two projections. Each $p_i$ is onto: for $x_1 \in X_1$ choose $x_2$ with $s_2(x_2) = s_1(x_1)$. From $s_1 \circ p_1 = s_2 \circ p_2$ we get $p_1^{-1} \circ s_1^{-1} = p_2^{-1} \circ s_2^{-1}$, so $\mathcal{P}(X)$ is an amalgam. Joint embedding is amalgamation over the subalgebra $\{0, 1\}$, which lies in each algebra.
:::

::: figure fig:frai-boolean {fig=f8-frai-boolean width=0.8}
The Boolean algebras with $2$, $4$ and $8$ elements as the subsets of sets with $1$, $2$ and $3$ points, each inside the next. Each embedding splits one atom into two, and the surjection of the atoms is drawn under the algebras. The picture leaves out the other embeddings of the algebra with $4$ elements into the one with $8$.
:::

A Boolean algebra is *atomless* if it has no atom. Let $\mathfrak{B}$ be the limit. If $a \in B$ were an atom, then $a \neq 1$, since $\mathfrak{B}$ is infinite. The algebra $\{0, a, a', 1\}$ embeds in $\mathcal{P}(\{1, 2, 3\})$ by $a \mapsto \{1, 2\}$, and the extension property writes $a$ as the join of two disjoint elements other than $0$. So $\mathfrak{B}$ is atomless.

Conversely, let $\mathfrak{M}$ be a countable atomless Boolean algebra. Take finite algebras $\mathcal{P}(Z) \subseteq \mathcal{P}(X)$ with the surjection $s \colon X \to Z$, and an embedding $f$ of $\mathcal{P}(Z)$ into $\mathfrak{M}$. Each $f(\{z\})$ is not $0$. As $\mathfrak{M}$ has no atoms, we can cut $f(\{z\})$ into $\lvert s^{-1}(z) \rvert$ disjoint elements other than $0$, one for each $x \in s^{-1}(z)$, with join $f(\{z\})$; call them $c_x$. The map $S \mapsto \bigvee_{x \in S} c_x$ keeps $0$, $1$, joins and meets, and complements since the $c_x$ are disjoint with join $1$. It is injective, since the $c_x$ are not $0$, and it extends $f$. So $\mathfrak{M}$ has the extension property, and with $\{0, 1\} \subseteq \mathcal{P}(X)$ its age contains all finite algebras. By part 3 of @lem:frai-extension-homogeneous, any two countable atomless Boolean algebras are isomorphic, and the limit is one of them.

## Vector spaces and forests

::: example ex:frai-vector-spaces (Vector spaces over a finite field)
Use the language with $+$, $0$ and a unary function for each element of $\mathbb{F}_q$. The substructures of a vector space are its subspaces, and the finitely generated ones are the finite-dimensional ones. The finite-dimensional spaces, the zero space included, have the hereditary property. If $\mathfrak{A} \subseteq \mathfrak{B}_1, \mathfrak{B}_2$, write $B_i = A \oplus W_i$; then $A \oplus W_1 \oplus W_2$ is an amalgam, and joint embedding is amalgamation over the zero space. The limit is countable and contains spaces of each finite dimension, so it has dimension $\aleph_0$.
:::

A *forest* is a graph without a cycle. The finite forests have the hereditary property, and the disjoint union gives joint embedding.

::: proposition prop:frai-forests (Forests do not amalgamate)
The class of finite forests, with induced subgraphs as substructures, does not have the amalgamation property.
:::

::: proof
Let $\mathfrak{A}$ have two vertices $a$ and $b$ and no edge. Let $\mathfrak{B}_1$ be the path $a x b$, and $\mathfrak{B}_2$ the path $a y w b$, as in @fig:frai-forest. Suppose that $g_1$ and $g_2$ embed them into a graph $\mathfrak{C}$ and agree on $A$. We write $a$ and $b$ for the images. The vertex $g_1(x)$ is joined to $b$. In $\mathfrak{B}_2$ the vertex $y$ is not joined to $b$, and embeddings keep non-edges, so $g_2(y)$ is not joined to $b$. Hence $g_1(x) \neq g_2(y)$, and in the same way $g_1(x) \neq g_2(w)$. So $a$, $g_1(x)$, $b$, $g_2(w)$, $g_2(y)$ are five different vertices, and each is joined to the next and the last to the first. This is a cycle of length $5$, and $\mathfrak{C}$ is not a forest.
:::

::: figure fig:frai-forest {fig=f8-frai-forest width=0.85}
The two forests over the common part $\{a, b\}$: a path of length $2$ and a path of length $3$ from $a$ to $b$. Any graph that contains both over $\{a, b\}$ contains a cycle of length $5$, drawn on the right with dashed edges. The picture leaves out the attempts to identify vertices, which the proof excludes.
:::

::: check chk:frai-examples

1. Why does the free amalgam not work for the finite partial orders?
2. Which surjection of atoms belongs to the embedding of $\{0, 1\}$ into $\mathcal{P}(X)$?
3. What is the limit of the class of @prop:frai-henson for $n = 2$?

:::
