---
title: Uses
---

Tychonoff's theorem turns a family of finite problems into one compact space. If each finite part of a problem has a solution, then the closed sets of solutions have the finite intersection property, and compactness gives a point in all of them. This section gives three examples of the method.

## Cantor cubes and the Hilbert cube

::: definition def:tych-cantor-cube (Cantor cube)
For a set $J$, the **Cantor cube** $\{ 0, 1 \}^J$ is the product of copies of the discrete space $\{ 0, 1 \}$, one for each $j \in J$.
:::

::: lean def:tych-cantor-cube
:::

A point of $\{ 0, 1 \}^J$ is a function $J \to \{ 0, 1 \}$, that is, the indicator function of a subset of $J$. A basic open set fixes the values at finitely many points of $J$.

::: theorem thm:tych-cantor-cube (Cantor cubes)
Each Cantor cube is a compact Hausdorff space. The cube $\{ 0, 1 \}^{\mathbb{N}}$ is homeomorphic to the Cantor set $C$, by the map $h(a) = \sum_{k \ge 0} 2 a_k 3^{-(k + 1)}$.
:::

::: lean thm:tych-cantor-cube
:::

The first statement follows from @thm:tych-tychonoff and @prop:tych-hausdorff-product. For the second, $h$ is a bijection onto $C$ by @prop:cpt-cantor-digits. It is continuous, since the first $n$ coordinates of $a$ fix $h(a)$ up to $3^{-n}$. A continuous bijection from a compact space onto a Hausdorff space is a homeomorphism (@thm:tcpt-homeomorphism). @exr:tych-cantor-set asks for the details, and @fig:tych-cantor-cube shows the map.

::: figure fig:tych-cantor-cube {fig=g1-tych-cantor-cube width=0.9}
The binary tree of the words in the digits 0 and 1, and the intervals of the fourth step of the Cantor set. The path $0, 1, 1, 0$ in colour leads to the coloured interval. A basic open set of $\{ 0, 1 \}^{\mathbb{N}}$ that fixes the first four coordinates goes to the part of $C$ in one interval of length $3^{-4}$.
:::

The same method works for the cube $[0, 1]^{\mathbb{N}}$, which is compact by @thm:tych-tychonoff. The Hilbert cube $H$ of @def:cpt-hilbert-cube is the set of $x \in \ell^2$ with $0 \le x_n \le 1/n$ for $n \ge 1$. The map $t \mapsto (t_n / n)_{n \ge 1}$ from $[0, 1]^{\{ 1, 2, \dots \}}$ onto $H$ is a bijection. It is continuous: given $\varepsilon > 0$, choose $N$ with $\sum_{n > N} n^{-2} < \varepsilon^2 / 2$. Then the distance of two images is less than $\varepsilon$ when their first $N$ coordinates differ by less than $\varepsilon / \sqrt{2N}$. By @thm:tcpt-homeomorphism it is a homeomorphism. So the product topology on $[0, 1]^{\mathbb{N}}$ comes from a metric, and the compactness of $H$ in N3 is a case of Tychonoff's theorem. Chapter 10 asks which spaces have a topology that comes from a metric.

## Colourings of infinite graphs

A graph $G$ has a set $V$ of vertices and a set of edges, each edge a pair of different vertices. A $k$-colouring of $G$ is a map $c \colon V \to \{ 1, \dots, k \}$ with $c(u) \ne c(v)$ for each edge $uv$. For a set $F$ of vertices, the subgraph on $F$ has the edges of $G$ with both ends in $F$. In 1951 N. G. de Bruijn and P. Erdős proved that infinite graphs bring no new obstacle [@debruijn1951].

::: theorem thm:tych-de-bruijn-erdos (Theorem of de Bruijn and Erdős)
Let $G$ be a graph and $k \ge 1$. If the subgraph on each finite set of vertices has a $k$-colouring, then $G$ has a $k$-colouring.
:::

::: proof
Give $\{ 1, \dots, k \}$ the discrete topology. The space $X = \{ 1, \dots, k \}^V$ of all maps $V \to \{ 1, \dots, k \}$ is compact by @thm:tych-tychonoff. For a finite set $F$ of vertices, let $C_F$ be the set of the maps whose restriction to $F$ is a colouring of the subgraph on $F$. Whether $c \in C_F$ depends only on the finitely many values $c(v)$ with $v \in F$. So $C_F$ is a union of basic open sets, and so is its complement: $C_F$ is closed. It is not empty, since a colouring of the subgraph on $F$ extends to $V$ by any values outside $F$. For finite sets $F_1, \dots, F_n$ we have $C_{F_1 \cup \dots \cup F_n} \subseteq C_{F_1} \cap \dots \cap C_{F_n}$, so the sets $C_F$ have the finite intersection property. By @thm:tcpt-fip some $c$ lies in all of them. For each edge $uv$, $c \in C_{\{ u, v \}}$ gives $c(u) \ne c(v)$. So $c$ is a $k$-colouring of $G$.
:::

::: lean thm:tych-de-bruijn-erdos
:::

@fig:tych-colouring shows a graph to which the theorem applies. Its colouring is easy to find by hand, but for a graph with uncountably many vertices no step-by-step method is available, and compactness does the work.

::: figure fig:tych-colouring {fig=g1-tych-colouring width=0.95}
An infinite strip of triangles. Its finite subgraphs have 3-colourings, so by the theorem the whole strip has one. The colours are drawn as a filled dot in colour, a black dot and a hollow dot. The dashed box marks a finite set $F$ of vertices; the colouring of the strip lies in the closed set $C_F$.
:::

Products of compact spaces give other results of the same kind. In functional analysis, Volume N7 proves the Banach-Alaoglu theorem: the closed unit ball of the dual space of a normed space is compact for the weak-$*$ topology. Its proof places the ball as a closed subset of a product of compact intervals, one for each vector of the space.

## The compactness theorem of logic {#sec:tych-link-f2 link=F2}

F2 proved the [[propositional-compactness|compactness theorem]]: a set $\Gamma$ of [[propositional-formula|propositional formulas]] is [[satisfiable-formula|satisfiable]] when it is [[finitely-satisfiable|finitely satisfiable]]. The method of this section gives a proof for any set $P$ of [[propositional-variable|propositional variables]], of any size. A [[truth-assignment|truth assignment]] is a point of the Cantor cube $\{ 0, 1 \}^P$. A formula $\varphi$ has finitely many variables, so whether an assignment satisfies $\varphi$ depends only on finitely many coordinates. So the set $M(\varphi)$ of the assignments that satisfy $\varphi$ is open and closed. If $\Gamma$ is finitely satisfiable, the closed sets $M(\varphi)$ with $\varphi \in \Gamma$ have the finite intersection property. The cube is compact by @thm:tych-cantor-cube, so some assignment lies in all of them and satisfies $\Gamma$.

::: check chk:tych-uses
1. Which subset of $\mathbb{N}$ has the indicator function in the basic open set of $\{ 0, 1 \}^{\mathbb{N}}$ that fixes $a_0 = 1$ and $a_2 = 0$? Give two.
2. In the proof of @thm:tych-de-bruijn-erdos, why is $C_F$ not empty?
3. The cycle with three vertices has no 2-colouring. Which set $C_F$ is empty for it, with $k = 2$?
:::
