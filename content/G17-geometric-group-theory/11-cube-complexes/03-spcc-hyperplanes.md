---
title: Hyperplanes
---

In a cube each edge has parallel edges. We follow them from cube to cube.

Two oriented edges are *opposite* in a square if they are opposite sides with the same direction. Two oriented edges $e$ and $e'$ of $X$ are *parallel* if there is a sequence $e = e_0, e_1, \dots, e_k = e'$ in which $e_{i-1}$ and $e_i$ are opposite in a square of $X$. A *midcube* of $[0, 1]^n$ is the set of the points with $x_i = \frac12$ for one $i$. It is a cube of dimension $n - 1$, and it meets the edges in direction $i$ at their midpoints.

::: definition def:spcc-hyperplane (Hyperplane)
Let $e$ be an edge of $X$. The **hyperplane of a cube complex** $X$ that is *dual* to $e$ is the union of all midcubes of cubes of $X$ that meet an edge parallel to $e$ or to $\bar e$. Two hyperplanes $H \neq K$ *cross* if some square has one side dual to $H$ and the next side dual to $K$. A hyperplane *crosses itself* if some square has two consecutive sides dual to it. A hyperplane *has two sides* if no oriented edge dual to it is parallel to its reverse.
:::

Any two directions of a cube span a square, so the squares see all crossings. A hyperplane is again glued from cubes. An edge path *crosses* $H$ each time it runs through an edge dual to $H$.

::: example ex:spcc-klein (Torus and Klein bottle)
1. The torus with the word $a\,b\,a^{-1}b^{-1}$ has the two hyperplanes dual to $a$ and to $b$. Each is a circle, and they cross.
2. In the Klein bottle with the word $a\,a\,b\,b$ the first side is opposite to the third one, and the two directions along the boundary are contrary. So $a$ is parallel to $\bar b$, and the second and fourth side give the same. There is one hyperplane. It has two sides, since $a$ is parallel only to $\bar b$. It crosses itself, since the first two sides of the square are both dual to it.
:::

In a space without loops a hyperplane cannot return to itself.

::: theorem thm:spcc-hyperplanes (Sageev)
Let $X$ be a simply connected nonpositively curved cube complex.

1. No hyperplane crosses itself, each hyperplane has two sides, and $X \setminus H$ has exactly two components for each hyperplane $H$.
2. An edge path has the smallest length among all edge paths with the same ends exactly if it crosses each hyperplane at most once.
:::

We state this theorem without proof. It is due to Sageev [@sageev1995, Theorems 4.10 and 4.13], and another proof is in [@farley2016, Theorem 1.1 and Proposition 5.5]. So the number of edges of a shortest path from $x$ to $y$ is the number of hyperplanes that separate $x$ from $y$ (@fig:spcc-hyperplanes). In trees and in products of two trees there is a short proof.

::: figure fig:spcc-hyperplanes {fig=g17-spcc-hyperplanes width=0.95}
A simply connected square complex and its hyperplanes (coloured lines). The thick edge path from $x$ to $y$ has $7$ edges and crosses $7$ different hyperplanes, so it is as short as possible. The dashed path has $9$ edges, and it crosses one hyperplane twice.
:::

::: proposition prop:spcc-trees (Trees and products of two trees)
@thm:spcc-hyperplanes holds if $X$ is a tree, and if $X = T_1 \times T_2$ for two trees.
:::

::: proof
Let $X$ be a tree. There are no squares, so the hyperplane dual to an edge $e$ is its midpoint. Without this point the tree falls into two components. An edge path without a backtrack $e\bar e$ is the only one with its ends, up to backtracks. It runs through no edge twice, and it is shortest. A path with a backtrack is not shortest, and it crosses the midpoint of $e$ twice.

Let $X = T_1 \times T_2$. The squares are the products $e \times f$ of an edge $e$ of $T_1$ and an edge $f$ of $T_2$. In it, $e \times \{y\}$ and $e \times \{y'\}$ are opposite for the two ends $y, y'$ of $f$. Since $T_2$ is connected, the edges parallel to the oriented edge $e \times \{y\}$ are the edges $e \times \{z\}$ with the same direction, for all vertices $z$ of $T_2$. Let $m_e$ be the midpoint of $e$. So the hyperplanes are the sets $\{m_e\} \times T_2$ and $T_1 \times \{m_f\}$. Each has two sides, and none crosses itself. The complement of $\{m_e\} \times T_2$ is $(T_1 \setminus m_e) \times T_2$ and has two components.

Let $p$ be an edge path from $(x, y)$ to $(x', y')$. The edges of $p$ in the direction of $T_1$ form an edge path $p_1$ from $x$ to $x'$ in $T_1$. The others form a path $p_2$ from $y$ to $y'$ in $T_2$. The length of $p$ is the sum of the lengths of $p_1$ and $p_2$, and $p_1$, $p_2$ can be any two paths with these ends. So $p$ is shortest exactly if $p_1$ and $p_2$ are shortest. By the first part this holds exactly if $p_1$ runs through each edge $e$ at most once, and $p_2$ through each $f$. But $p$ crosses $\{m_e\} \times T_2$ as often as $p_1$ runs through $e$.
:::

Hyperplanes also lead from groups to cube complexes. Let $G$ be a finitely generated group with a subgroup $H$ such that some neighbourhood of $H$ cuts the Cayley graph of $G$ into two large parts. Sageev made from such subgroups a CAT(0) cube complex on which $G$ acts, in which the translates of the cuts become hyperplanes [@sageev1995]. Section 11.7 uses a complex of this kind.

::: check chk:spcc-hyperplanes
1. The plane $\mathbb{R}^2$ with vertices in $\mathbb{Z}^2$ is a product of two trees. What are its hyperplanes, and how many separate $(0, 0)$ from $(3, -2)$?
2. A Möbius strip is one square with the word $a\,b\,a\,c$. Find its hyperplanes. Which one has only one side?
:::
