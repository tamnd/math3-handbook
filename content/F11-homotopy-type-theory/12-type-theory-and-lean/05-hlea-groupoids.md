---
title: Spaces inside Lean
---

The equality of Lean carries no data, so a space cannot be a bare type of Lean. It can be a set with more structure: a set of points, a set of paths, a set of paths between paths, and so on. A groupoid is the first step (@sec:pths-groupoid-models). It has objects, arrows and inverses, and nothing above the arrows. This section takes the step to all dimensions with simplicial sets, and proves that groupoids fit into them. All of it is mathematics of sets, so Lean can state and prove it.

## Simplices and horns

Write $[n]$ for the set $\{0, 1, \ldots, n\}$ with its order.

::: definition def:hlea-simplicial-set (Simplicial sets, horns and Kan complexes) {lean="none: Mathlib has these notions as SSet, SSet.horn and SSet.KanComplex; no tie in math3-lean yet"}
1. A simplicial set $X$ gives a set $X_n$ for each $n \ge 0$, and a map $\theta^* : X_n \to X_m$ for each map $\theta : [m] \to [n]$ that preserves the order $\le$. These satisfy $\mathrm{id}^* = \mathrm{id}$ and $(\theta \circ \varphi)^* = \varphi^* \circ \theta^*$. An element of $X_n$ is called an $n$-simplex.
2. The face $d_i : X_n \to X_{n-1}$ is $\theta^*$ for the injective $\theta : [n-1] \to [n]$ that misses $i$. The degeneracy $s_i : X_{n-1} \to X_n$ is $\theta^*$ for the surjective $\theta : [n] \to [n-1]$ that takes the value $i$ twice. A simplex of the form $s_i(y)$ is called degenerate.
3. Let $n \ge 1$ and $0 \le k \le n$. A horn $\Lambda^n_k$ in $X$ is a family of simplices $x_i \in X_{n-1}$, one for each $i \in [n]$ with $i \ne k$, such that $d_i(x_j) = d_{j-1}(x_i)$ for all $i < j$ with $i, j \ne k$. A filler of the horn is a simplex $x \in X_n$ with $d_i(x) = x_i$ for all $i \ne k$.
4. A Kan complex is a simplicial set in which every horn has a filler.
:::

An $n$-simplex has the vertices $0, \ldots, n$, and $d_i$ leaves out the vertex $i$. A horn has all faces of a simplex with one face missing, the face opposite to the vertex $k$. The equations say that two faces agree where they meet, on the vertices different from $i$ and $j$. For $n = 1$ a horn is one point, and there is no equation.

Read the horns of dimension 2 as in Chapter 2. The horn $\Lambda^2_1$ is a path $p$ from $0$ to $1$ and a path $q$ from $1$ to $2$. A filler gives a third edge from $0$ to $2$, together with a triangle that shows it as a composite of $p$ and $q$. The horns $\Lambda^2_0$ and $\Lambda^2_2$ ask for composites with an inverse. @fig:hlea-horn draws the three.

::: figure fig:hlea-horn {fig=f11-hlea-horn width=0.95}
The horns $\Lambda^2_1$, $\Lambda^2_0$ and $\Lambda^2_2$ in the nerve of a groupoid. The solid arrows are given, and the dashed arrow with its formula is the only one that completes the triangle. The outer horns $\Lambda^2_0$ and $\Lambda^2_2$ need the inverse of an arrow.
:::

## The nerve

::: definition def:hlea-nerve (Nerve of a category) {lean="none: Mathlib has it as CategoryTheory.nerve; no tie in math3-lean yet"}
Let $\mathcal{C}$ be a category whose objects form a set. An $n$-simplex of the nerve $N(\mathcal{C})$ consists of objects $X_0, \ldots, X_n$ and arrows $f_{ij} : X_i \to X_j$ for $0 \le i \le j \le n$, with $f_{ii} = \mathrm{id}$ and $f_{jk} \circ f_{ij} = f_{ik}$ for $i \le j \le k$. For $\theta : [m] \to [n]$, the simplex $\theta^*(X, f)$ has the objects $X_{\theta(i)}$ and the arrows $f_{\theta(i)\theta(j)}$.
:::

The composite $f_{jk} \circ f_{ij}$ means "first $f_{ij}$, then $f_{jk}$", as for the action groupoids of @def:pths-action-groupoid. In Mathlib the same composite is written `f i j ≫ f j k`, with the first arrow on the left, like $p \bullet q$ in this book. The two rules for $\theta^*$ hold, since we only rename the indices.

::: lemma lem:hlea-nerve-edges (A simplex of the nerve and its edges) {lean="none: a lemma on nerves of this chapter; no tie in math3-lean yet"}
Let $\mathcal{C}$ be a category as above.

1. Objects $X_0, \ldots, X_n$ and arrows $f_{ij} : X_i \to X_j$ for $i < j$ come from a unique $n$-simplex if and only if $f_{jk} \circ f_{ij} = f_{ik}$ for all $i < j < k$.
2. For each chain of arrows $X_0 \to X_1 \to \cdots \to X_n$ there is exactly one $n$-simplex whose arrows $f_{i,i+1}$ are the arrows of the chain.
3. For $n \ge 1$ an $n$-simplex is degenerate if and only if some $f_{i,i+1}$ is an identity.
:::

::: proof
Part 1. The arrows $f_{ii}$ must be identities, so the simplex is unique. The equations with $i = j$ or $j = k$ are then the unit laws. What remains are the equations with $i < j < k$.

Part 2. The equations force $f_{ij} = f_{j-1,j} \circ \cdots \circ f_{i,i+1}$, so there is at most one simplex. With this formula, $f_{jk} \circ f_{ij} = f_{ik}$ holds by associativity, and part 1 gives the simplex.

Part 3. The degeneracy $s_i$ repeats the vertex $i$, so the arrow of $s_i(y)$ from $i$ to $i + 1$ is an identity. Conversely let $f_{i,i+1}$ be an identity in $x$. The simplex $s_i(d_i(x))$ leaves out the vertex $i$ of $x$ and then repeats the vertex $i + 1$. Its objects are those of $x$, since $X_i = X_{i+1}$. Its arrow from $i$ to $i + 1$ is an identity, as in $x$. For $i \ge 1$ its arrow from $i - 1$ to $i$ is $f_{i-1,i+1} = f_{i,i+1} \circ f_{i-1,i} = f_{i-1,i}$. The other arrows of the chain do not change. By part 2, $s_i(d_i(x)) = x$.
:::

::: example ex:hlea-nerve-two (The nerve of the group with two elements)
A group $G$ is a category with one object, with the elements of $G$ as arrows and $h \circ g := hg$. By part 2 of the lemma an $n$-simplex of $N(G)$ is a tuple $(g_1, \ldots, g_n)$ of elements, so there are $|G|^n$ of them. By part 3 the simplex is not degenerate when no $g_i$ is the unit, so there are $(|G| - 1)^n$ of these.

For $G := \mathbb{Z}/2$ the numbers in dimensions $0$ to $3$ are $1, 2, 4, 8$, and in each dimension one simplex is not degenerate. It is the tuple $(1, \ldots, 1)$, with $f_{ij} = j - i$ modulo $2$. @fig:hlea-nerve draws these four simplices. For $S_3$ the numbers are $1, 6, 36, 216$, and $1, 5, 25, 125$ of the simplices are not degenerate. The program in examples/F11/nerve counts the same numbers from the definition.
:::

::: figure fig:hlea-nerve {fig=f11-hlea-nerve width=0.95}
The simplex of $N(\mathbb{Z}/2)$ that is not degenerate, in dimensions $0$ to $3$. The edge from $i$ to $j$ carries the element $f_{ij} = j - i$ modulo $2$: solid edges carry $1$ and dashed edges carry $0$. Below each simplex stands the number of all simplices of this dimension.
:::

## The nerve of a groupoid fills all horns

::: theorem thm:hlea-nerve-kan (The nerve of a groupoid is a Kan complex) {lean="none: Mathlib has the inner horns as CategoryTheory.Nerve.quasicategory; our search of December 2026 found no statement for groupoids"}
Let $\mathcal{G}$ be a groupoid whose objects form a set. For all $n \ge 1$ and $0 \le k \le n$, every horn $\Lambda^n_k$ in $N(\mathcal{G})$ has a filler. For $n \ge 2$ it has exactly one. In particular $N(\mathcal{G})$ is a Kan complex.
:::

The plan is to read the arrows of the filler from the horn. For $n \ge 3$ the horn has all of them already, and the question is which equations it shows. Only dimensions 2 and 3 need an argument.

::: proof
Let $n = 1$. A horn is one object $X$, and the identity of $X$ is a filler.

Let $n \ge 2$, and let $(x_i)_{i \ne k}$ be a horn. We name the vertices of $x_i$ by their places in $[n]$, so $x_i$ is a simplex on the vertices $[n] \setminus \{i\}$. Call a set $S \subseteq [n]$ visible if it misses some $i \ne k$. Then $S$ lies in the face $x_i$. If $S$ also misses $j \ne k$, then the faces $x_i$ and $x_j$ agree on $S$, since the horn condition says that they agree on $[n] \setminus \{i, j\}$. So each visible vertex has one object, each visible pair $i < j$ has one arrow $f_{ij}$, and for each visible triple $i < j < l$ the equation $f_{jl} \circ f_{ij} = f_{il}$ holds. The sets that are not visible are $[n]$ and $[n] \setminus \{k\}$. In particular all vertices are visible.

*Dimension 2.* Two arrows are given, and the arrow on $[2] \setminus \{k\}$ is missing. The only equation is $f_{12} \circ f_{01} = f_{02}$. We solve it for the missing arrow:
$$ \begin{aligned} k = 0: \quad f_{12} &= f_{02} \circ f_{01}^{-1}, \\ k = 1: \quad f_{02} &= f_{12} \circ f_{01}, \\ k = 2: \quad f_{01} &= f_{12}^{-1} \circ f_{02}. \end{aligned} $$
There is exactly one solution, and by part 1 of @lem:hlea-nerve-edges it gives exactly one filler.

*Dimension 3.* A pair has fewer elements than $[3] \setminus \{k\}$, so all arrows are visible. One triple is not visible, namely $[3] \setminus \{k\}$. We derive its equation from the other three.

- $k = 0$. We need $f_{23} \circ f_{12} = f_{13}$. The visible equations give $f_{13} \circ f_{01} = f_{03} = f_{23} \circ f_{02} = f_{23} \circ f_{12} \circ f_{01}$. Compose with $f_{01}^{-1}$ on the right.
- $k = 1$. We need $f_{23} \circ f_{02} = f_{03}$, and $f_{23} \circ f_{02} = f_{23} \circ f_{12} \circ f_{01} = f_{13} \circ f_{01} = f_{03}$.
- $k = 2$. We need $f_{13} \circ f_{01} = f_{03}$, and $f_{13} \circ f_{01} = f_{23} \circ f_{12} \circ f_{01} = f_{23} \circ f_{02} = f_{03}$.
- $k = 3$. We need $f_{12} \circ f_{01} = f_{02}$. The visible equations give $f_{23} \circ f_{12} \circ f_{01} = f_{13} \circ f_{01} = f_{03} = f_{23} \circ f_{02}$. Compose with $f_{23}^{-1}$ on the left.

*Dimension at least 4.* The set $[n] \setminus \{k\}$ has at least four elements, so every pair and every triple is visible.

So for $n \ge 3$ all arrows are given, and all equations hold. Part 1 of @lem:hlea-nerve-edges gives exactly one simplex $x$ with these arrows. For $i \ne k$ the simplices $d_i(x)$ and $x_i$ have the same arrows, so they are equal by the same part. Hence $x$ is a filler. The arrows of any filler are the given ones, so $x$ is the only one.
:::

Inverses occur only for $k = 0$ and $k = n$, and only in dimensions 2 and 3. So the proof shows more: in the nerve of any category each inner horn, with $0 < k < n$, has exactly one filler. Mathlib proves the existence part and calls such a simplicial set a quasicategory. The outer horns bring back the inverses: @exr:hlea-outer-horn shows that a category whose nerve fills all horns $\Lambda^2_0$ is a groupoid. For $n = 1$ the filler is not unique. In $N(S_3)$ the horn $\Lambda^1_0$ has six fillers.

## Types as Kan complexes

In a general Kan complex a horn can have many fillers, and this is where the higher paths live. The model of Voevodsky, written out by Kapulkin and Lumsdaine, reads the types of this book in this way [@kapulkin2021]. We state it in words, and this volume does not prove it. A closed type is a Kan complex in ZFC with inaccessible cardinals for the universes, and its elements are the $0$-simplices. A family of types is a map that fills horns relative to its base. The identity type $x = y$ is the complex of the paths from $x$ to $y$. There is a universe of small Kan complexes, and it is univalent.

The groupoids of this section sit in this picture as the types with no paths above the arrows. The types that are sets are the Kan complexes that are equivalent to a discrete one, with no paths but identities. The types of Lean stop there. So Lean cannot use its own types as the types of this book. It can define Kan complexes, as Mathlib does, and then prove theorems about the model. This is a formal proof about homotopy type theory, and not a proof in it.

::: check chk:hlea-groupoids

1. What is a horn $\Lambda^1_1$ in $N(\mathcal{G})$, and what are its fillers?
2. How many $4$-simplices does $N(\mathbb{Z}/3)$ have, and how many of them are not degenerate?
3. Which step of the proof of @thm:hlea-nerve-kan fails for the category with two objects and one arrow between them that is no identity?
:::
