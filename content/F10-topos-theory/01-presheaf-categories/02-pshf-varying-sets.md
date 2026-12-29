---
title: Presheaves as varying sets
---

Section 1.1 had two sets and one map between them. In general a varying set has many stages, and many ways to pass from one stage to another. This section fixes the words for this, and it gives the examples that come back in each later section.

## Stages and restriction

Let $\mathcal{C}$ be a small category. We write $fg$ for the composite $f \circ g$, so $g$ comes first. A presheaf $P$ on $\mathcal{C}$ is a functor $\mathcal{C}^{\mathrm{op}} \to \mathsf{Set}$ (@def:yon-presheaf). It gives a set $P(c)$ for each object $c$, and a map $P(f) \colon P(c) \to P(d)$ for each arrow $f \colon d \to c$.

::: definition def:pshf-stages (Stages and restriction) {lean="none: the definition only gives names to the parts of a presheaf, which Mathlib has as a functor to Type"}
Let $P$ be a presheaf on a small category $\mathcal{C}$. The objects of $\mathcal{C}$ are the *stages*. An element of $P$ at the stage $c$ is an element $x \in P(c)$. For an arrow $f \colon d \to c$, the *restriction* of $x$ along $f$ is
$$ x \cdot f = P(f)(x) \in P(d) . $$
A map of presheaves $\alpha \colon P \to Q$ is a natural transformation. We write $\mathsf{PSh}(\mathcal{C})$ for the category of the presheaves on $\mathcal{C}$ and their maps.
:::

The functor laws of $P$ become two rules for the restriction. For $x \in P(c)$, $f \colon d \to c$ and $g \colon e \to d$,
$$ x \cdot 1_c = x , \qquad x \cdot (fg) = (x \cdot f) \cdot g . $$
The second rule holds since $P(fg) = P(g) \circ P(f)$: first we restrict along $f$, and then along $g$. These are the rules of a right action, with one set at each stage. Conversely, sets $P(c)$ with maps $x \mapsto x \cdot f$ that obey the two rules are a presheaf. A map $\alpha$ is a family of maps $\alpha_c \colon P(c) \to Q(c)$, and its naturality says that it commutes with restriction:
$$ \alpha_d(x \cdot f) = \alpha_c(x) \cdot f . $$

Read an arrow $f \colon d \to c$ as a way to pass from the stage $c$ to the stage $d$. Each element at $c$ gives an element at $d$. Two elements at $c$ can give one element at $d$, as Ann and Bo did. An element at $d$ need not come from an element at $c$. In the example of the days, the arrow goes from tomorrow to today. Restriction carries a name of today to its entry of tomorrow.

## The running examples

The examples below come back in each section. Graphs come back most often, since they are small enough to draw and still show each new effect.

::: example ex:pshf-running (Five kinds of varying sets)
1. *Chains.* The chain $[n]$ has the objects $0, 1, \dots, n - 1$ and one arrow $d \to c$ when $d \le c$. A presheaf on $[n]$ is a row of sets and maps $P(n-1) \to \dots \to P(1) \to P(0)$. Read the stage $n - 1$ as the first day and the stage $0$ as the last day. The book of names of Section 1.1 is a presheaf on $[2]$. Its set $P(1)$ has the four names of today, and $P(0)$ has the three entries of tomorrow.
2. *Posets.* Each preorder is a category with at most one arrow from $d$ to $c$, and the arrow is there when $d \le c$. For a space $X$, the open sets ordered by inclusion form a poset. The continuous functions $U \to \mathbb{R}$ form a presheaf on it, and $x \cdot f$ is the restriction of $x$ to the smaller open set. This is the origin of the word.
3. *Directed graphs.* The category $\mathbb{G}$ has two objects $V$ and $E$, and besides the identities it has two arrows $s, t \colon V \to E$. A presheaf $X$ on $\mathbb{G}$ is a set $X(V)$ of vertices and a set $X(E)$ of edges. Each edge $e$ has a source $e \cdot s$ and a target $e \cdot t$. A map of presheaves sends vertices to vertices and edges to edges, and it keeps sources and targets. So it is a map of graphs. Loops and parallel edges are allowed. F6 has this example with other names (@ex:yon-presheaves).
4. *Graphs with chosen loops.* Add to $\mathbb{G}$ an arrow $r \colon E \to V$ with $r s = r t = 1_V$. Then $s r$ and $t r$ are two more arrows $E \to E$. A presheaf now also chooses for each vertex $v$ the loop $v \cdot r$, with the source $v \cdot r \cdot s = v \cdot (rs) = v$ and the target $v$. These are reflexive graphs. They are a second kind of graph, with a different category of stages.
5. *Actions.* A monoid $M$ is a category with one object $\ast$ whose arrows are the elements of $M$, with the product as the composite. A presheaf on $M$ is a set $X$ with a map $(x, m) \mapsto x \cdot m$ such that $x \cdot 1 = x$ and $x \cdot (mn) = (x \cdot m) \cdot n$. This is a right action of $M$ on $X$, and the maps are the maps that commute with the action. For a group $G$, A3 has left actions (@def:act-action). The rule $g \ast x = x \cdot g^{-1}$ turns a right action into a left action, since $g \ast (h \ast x) = x \cdot (h^{-1} g^{-1}) = (gh) \ast x$. The same rule turns a left action back into a right action. So the presheaves on $G$ are the $G$-sets of A3.
:::

In each example the stages are a few objects, but a presheaf can be large. A graph can have any number of vertices and edges, and a set with an action can be infinite. The category $\mathcal{C}$ is the shape, and a presheaf fills the shape with sets.

## Representable presheaves

Each stage $c$ gives a presheaf $\mathsf{y}(c) = \operatorname{Hom}(-, c)$ (@def:yon-embedding). Its elements at the stage $d$ are the arrows $f \colon d \to c$, and the restriction is the composite: $f \cdot g = fg$. The element $1_c$ at the stage $c$ gives each other element, since $f = 1_c \cdot f$. So $\mathsf{y}(c)$ is the varying set with one element at the stage $c$, and with only what this element forces at the other stages.

The Yoneda lemma (@thm:yon-lemma) makes this exact. For each presheaf $P$, the map $\alpha \mapsto \alpha_c(1_c)$ is a bijection from the maps $\mathsf{y}(c) \to P$ to $P(c)$. Its inverse sends $x \in P(c)$ to the map $f \mapsto x \cdot f$. So an element of $P$ at the stage $c$ is the same as a map $\mathsf{y}(c) \to P$. We use this in each section.

::: example ex:pshf-representables (Representable presheaves)
1. In the chain $[n]$, the presheaf $\mathsf{y}(c)$ has one element at each stage $k \le c$ and none at the stages $k > c$. In the language of days, it is one element that appears on the day $c$ and then stays.
2. For graphs, $\mathsf{y}(V)$ has the one vertex $1_V$ and no edge, since there is no arrow $E \to V$. The graph $\mathsf{y}(E)$ has the two vertices $s$ and $t$ and the one edge $1_E$, with the source $1_E \cdot s = s$ and the target $t$. So it is one edge with two different ends. A map $\mathsf{y}(E) \to X$ is an edge of $X$, as the Yoneda lemma says.
3. For reflexive graphs, $\mathsf{y}(V)$ is one vertex with its chosen loop $r$. The graph $\mathsf{y}(E)$ has the vertices $s$ and $t$ and the three edges $1_E$, $sr$ and $tr$. These are one edge and the two chosen loops at its ends.
4. For a monoid $M$, the presheaf $\mathsf{y}(\ast)$ is $M$ with the action $x \cdot m = xm$. For the group $\mathbb{Z}/3$ with the generator $g$, the action of $g$ moves the three elements in a cycle.
:::

@fig:pshf-representables draws three of these.

::: figure fig:pshf-representables {fig=f10-pshf-representables width=0.9}
Representable presheaves. (a) The chain $0 < 1 < 2$: the row of $c$ shows $\mathsf{y}(c)$, with one dot at each stage $k \le c$, so the rows form a triangle. (b) Graphs: $\mathsf{y}(V)$ is one vertex, and $\mathsf{y}(E)$ is one edge $1_E$ from the vertex $s$ to the vertex $t$. (c) The group $\mathbb{Z}/3$: the element $g$ acts on $\mathsf{y}(\ast)$ as a cycle of three elements. The program computes each picture from $\mathsf{y}(c)(d) = \operatorname{Hom}(d, c)$.
:::

The representable presheaves are the building blocks. Each presheaf is a colimit of representable presheaves, one for each of its elements (@thm:kan-density). For graphs this is plain. A graph is glued from one copy of $\mathsf{y}(V)$ for each vertex and one copy of $\mathsf{y}(E)$ for each edge, glued at the ends.

::: check chk:pshf-varying-sets
1. Write the book of names of Section 1.1 as a presheaf on $[2]$. List $P(0)$, $P(1)$ and the restriction map. Which part of each set holds the members?
2. For reflexive graphs, compute the composites $(sr)(tr)$ and $(tr)(sr)$.
3. Let $M = \{1, e\}$ with $ee = e$. Describe $\mathsf{y}(\ast)$ and the action of $e$ on it.
4. Let $X$ be the graph with one vertex and one loop. List the maps $\mathsf{y}(E) \to X$ and $\mathsf{y}(V) \to X$.
:::
