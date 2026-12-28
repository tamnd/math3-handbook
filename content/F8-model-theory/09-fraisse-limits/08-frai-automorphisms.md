---
title: Automorphism groups and the classification of ultrahomogeneous graphs
---

An ultrahomogeneous structure has many automorphisms: each isomorphism between finite substructures extends to one. This section looks at the automorphism group of a limit, at the list of all ultrahomogeneous countable graphs, and at a theorem that connects limits with dynamics.

## Orbits

Let $\mathfrak{M}$ be a structure. The group $\operatorname{Aut}(\mathfrak{M})$ acts on the $n$-tuples of $M$, and an orbit of this action is a set $\{g(a) : g \in \operatorname{Aut}(\mathfrak{M})\}$ for a tuple $a$. The *quantifier-free type* of a tuple $a = (a_1, \dots, a_n)$ is the set of quantifier-free formulas $\varphi(x_1, \dots, x_n)$ with $\mathfrak{M} \models \varphi(a)$.

::: proposition prop:frai-orbits (Orbits of a limit)
Let $\mathfrak{M}$ be ultrahomogeneous in a language of relations. Two $n$-tuples $a$ and $b$ of $M$ lie in the same orbit of $\operatorname{Aut}(\mathfrak{M})$ if and only if they have the same quantifier-free type. If the language is finite, there are finitely many orbits on $M^n$ for each $n$.
:::

::: proof
An automorphism keeps all formulas, so tuples in one orbit have the same type. Conversely, let $a$ and $b$ have the same quantifier-free type. Then $a_i = a_j$ exactly when $b_i = b_j$, so $a_i \mapsto b_i$ is a well-defined bijection between the finite sets $\{a_1, \dots, a_n\}$ and $\{b_1, \dots, b_n\}$. It keeps each atomic formula, so it is an isomorphism between the substructures on these sets. Ultrahomogeneity extends it to an automorphism $g$ with $g(a) = b$.

A quantifier-free type is fixed by the atomic formulas in $x_1, \dots, x_n$ that it contains. In a finite language of relations there are finitely many atomic formulas in these variables, so there are finitely many types and finitely many orbits.
:::

For an infinite Fraïssé limit $\mathfrak{M}$ in a finite language of relations, the theorem of Ryll-Nardzewski (@thm:omty-ryll-nardzewski) now gives a second proof that the theory of $\mathfrak{M}$ is $\aleph_0$-categorical. For $\mathfrak{R}$ the orbits on pairs of different vertices are two: the edges and the non-edges, each with both orders.

For some limits we can write the automorphisms down.

::: proposition prop:frai-extend-automorphism (Automorphisms of the rationals)
Let $a_1 < \cdots < a_k$ and $b_1 < \cdots < b_k$ be rational numbers with $k \geq 1$. Define $g \colon \mathbb{Q} \to \mathbb{Q}$ by $g(x) = x + (b_1 - a_1)$ for $x \leq a_1$, by $g(x) = x + (b_k - a_k)$ for $x \geq a_k$, and by
$$ g(x) = b_i + \frac{b_{i+1} - b_i}{a_{i+1} - a_i} \, (x - a_i) \quad \text{for } a_i \leq x \leq a_{i+1} . $$
Then $g$ is an automorphism of $(\mathbb{Q}, <)$ with $g(a_i) = b_i$ for each $i$.
:::

::: proof
At each $a_i$ the formulas that apply give the value $b_i$, so $g$ is well defined. On each piece $g$ is $x \mapsto \lambda x + \beta$ with rational $\lambda > 0$ and rational $\beta$. Such a map is strictly increasing and sends rationals to rationals, and its inverse $y \mapsto (y - \beta)/\lambda$ has the same form. The pieces of $g$ map $(-\infty, a_1]$, $[a_i, a_{i+1}]$ and $[a_k, \infty)$ onto $(-\infty, b_1]$, $[b_i, b_{i+1}]$ and $[b_k, \infty)$, intersected with $\mathbb{Q}$. These sets cover $\mathbb{Q}$, and they meet only at the end points. So $g$ is a strictly increasing bijection of $\mathbb{Q}$.
:::

This is a second proof that $(\mathbb{Q}, <)$ is ultrahomogeneous, without a back-and-forth argument. For $\mathfrak{R}$ our proof goes through the extension property.

## The ultrahomogeneous graphs

Which countable graphs are ultrahomogeneous? We know some already. By @thm:frai-random-graph, the graph $\mathfrak{R}$ is one. By @prop:frai-henson, the Henson graphs $\mathfrak{H}_n$ for $n \geq 3$ are limits, so they are ultrahomogeneous. Let $m K_r$ be the disjoint union of $m$ complete graphs with $r$ vertices each, where $m$ and $r$ are positive integers or $\aleph_0$. An isomorphism between finite induced subgraphs of $m K_r$ keeps the relation "in the same complete part", and it extends to an automorphism. Map each part that it meets onto the part of the images, by a bijection that extends the given map. Then map the other parts onto each other; on both sides there are equally many of them. The complement of an ultrahomogeneous graph is ultrahomogeneous, since it has the same isomorphisms between finite substructures.

::: theorem thm:frai-lachlan-woodrow (Countable ultrahomogeneous graphs)
Each countably infinite ultrahomogeneous graph is isomorphic to one of these graphs. They are the random graph $\mathfrak{R}$; a Henson graph $\mathfrak{H}_n$ with $n \geq 3$; a graph $m K_r$ with $m$ or $r$ equal to $\aleph_0$; the complement of one of these.
:::

We do not prove this theorem; see [@lachlanwoodrow1980]. By @thm:frai-fraisse, an ultrahomogeneous countable graph is the limit of its age, so the question is about ages. The main result of Lachlan and Woodrow compares two countably infinite ultrahomogeneous graphs. They are isomorphic if the same complete graphs, the same graphs without edges, and the same of two more small graphs embed into both. The finite ultrahomogeneous graphs are the graphs $m K_r$ with finite $m$ and $r$, their complements, the $5$-cycle, and the graph of the moves of a rook on a board of $3 \times 3$ squares [@hubicka2019]. In the last graph two squares are joined if they lie in the same row or in the same column. For directed graphs the list is longer: Cherlin found all countable ultrahomogeneous directed graphs [@cherlin1998], and an exercise at the end of the chapter shows that there are $2^{\aleph_0}$ of them.

## Topology and the Ramsey property

Let $\mathfrak{M}$ be countable. On $\operatorname{Aut}(\mathfrak{M})$ we use the topology of pointwise convergence. For $g \in \operatorname{Aut}(\mathfrak{M})$ and a finite set $F \subseteq M$, the set of automorphisms that agree with $g$ on $F$ is a basic open set. With this topology the composition and the inverse are continuous. A *flow* of a topological group $G$ is a continuous action of $G$ on a nonempty compact Hausdorff space. The group $G$ is *extremely amenable* if each of its flows has a fixed point: a point that each element of $G$ sends to itself.

Let $\mathcal{K}$ be a class of finite structures, closed under isomorphism. For $\mathfrak{A}$ and $\mathfrak{C}$ in $\mathcal{K}$, a *copy* of $\mathfrak{A}$ in $\mathfrak{C}$ is a substructure of $\mathfrak{C}$ that is isomorphic to $\mathfrak{A}$. The class $\mathcal{K}$ has the *Ramsey property* if for all $\mathfrak{A} \subseteq \mathfrak{B}$ in $\mathcal{K}$ and each $r \geq 2$ there is $\mathfrak{C} \in \mathcal{K}$ with this property. For each coloring of the copies of $\mathfrak{A}$ in $\mathfrak{C}$ with $r$ colors, some copy of $\mathfrak{B}$ in $\mathfrak{C}$ has all its copies of $\mathfrak{A}$ in one color.

::: theorem thm:frai-kpt (Kechris, Pestov and Todorcevic)
Let $\mathcal{L}$ be a countable language of relations with a binary symbol $<$. Let $\mathcal{K}$ be a Fraïssé class of finite $\mathcal{L}$-structures in which $<$ is a linear order, with members of arbitrarily large finite size, and let $\mathfrak{M}$ be its limit. Then $\operatorname{Aut}(\mathfrak{M})$ is extremely amenable if and only if $\mathcal{K}$ has the Ramsey property.
:::

We do not prove this theorem; see [@kechrispestovtodorcevic2005]. For the finite linear orders, a copy of an order with $a$ elements in an order $\mathfrak{C}$ is a subset of $C$ with $a$ elements, since each such subset carries one order. So the Ramsey property is the finite Ramsey theorem for sets, and the theorem shows that $\operatorname{Aut}(\mathbb{Q}, <)$ is extremely amenable. Pestov had shown this fact about $\mathbb{Q}$ before, as the same paper reports [@kechrispestovtodorcevic2005].

::: check chk:frai-automorphisms

1. How many orbits does $\operatorname{Aut}(\mathbb{Q}, <)$ have on $\mathbb{Q}^2$?
2. Which automorphism does @prop:frai-extend-automorphism give for $k = 2$, $a = (0, 1)$ and $b = (0, 3)$, at the point $x = 1/2$ and at $x = 2$?
3. Is the graph $2 K_3$ with six vertices ultrahomogeneous? Is the path with three vertices ultrahomogeneous?

:::
