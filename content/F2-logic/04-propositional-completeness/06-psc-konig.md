---
title: König's lemma
---

The proof of compactness in @sec:psc-compactness went through derivations. This section gives a proof that uses only assignments. It builds the satisfying assignment one variable at a time, and it needs a lemma on infinite trees of strings: König's lemma.

## Trees of binary strings

A binary string is a finite sequence of the symbols $0$ and $1$. The empty string has length $0$. As in @sec:plf-formulas, a string $\sigma$ is an initial segment of $\sigma \tau$. For a string $\sigma$, the strings $\sigma 0$ and $\sigma 1$ are its two children.

::: definition def:psc-string-tree (Tree of binary strings)
A **tree of binary strings** is a set $T$ of binary strings such that each initial segment of a member of $T$ is a member of $T$. The members of $T$ are its nodes.
:::

::: lean def:psc-string-tree
:::

So a nonempty tree contains the empty string, its root. The set of all binary strings is a tree, and so is the set of the strings of length at most $5$. The set of the strings that do not contain $11$ is a tree: an initial segment of such a string does not contain $11$ either. The set $\{1, 10\}$ is not a tree, since it does not contain the empty string, an initial segment of $1$.

::: definition def:psc-infinite-path (Infinite path)
An *infinite path* through a tree $T$ of binary strings is an infinite sequence $b = (b_0, b_1, b_2, \dots)$ of $0$ and $1$ such that the string $b_0 b_1 \dots b_{n - 1}$ lies in $T$ for each $n$.
:::

::: lean def:psc-infinite-path
:::

An infinite path is a function from $\mathbb{N}$ to $\{0, 1\}$ (@def:sequence). A tree with an infinite path is infinite, since it contains an initial segment of the path of each length. The lemma gives the converse.

::: theorem thm:psc-konig (König's lemma)
Each infinite tree of binary strings has an infinite path.
:::

::: proof
Call a node $\sigma$ of $T$ big if infinitely many members of $T$ have $\sigma$ as an initial segment. The root is big, since each member of $T$ has the empty string as an initial segment and $T$ is infinite.

Let $\sigma$ be big. Each member of $T$ with the initial segment $\sigma$ is $\sigma$ itself, or has the initial segment $\sigma 0$, or has the initial segment $\sigma 1$. These are three sets with an infinite union, and the first has one member. So one of the other two is infinite. Say it is the set for $\sigma 0$. It is not empty, and $\sigma 0$ is an initial segment of its members, so $\sigma 0 \in T$, and $\sigma 0$ is big. So each big node has a big child.

Define $b_n$ by recursion: $b_n = 0$ if $b_0 \dots b_{n - 1} 0$ is big, and $b_n = 1$ otherwise. By induction on $n$, the string $b_0 \dots b_{n - 1}$ is big for each $n$. The empty string is big, and if $b_0 \dots b_{n - 1}$ is big, then one of its children is big, and the recursion chooses a big child. Each big string lies in $T$, so $b$ is an infinite path through $T$.
:::

::: lean thm:psc-konig
:::

**König's lemma** says that an infinite tree with finite branching must be infinite in depth along one path. @fig:psc-binary-tree shows the tree of the strings without $11$, with one of its infinite paths. The proof does not build the path in a finite time. To decide whether a node is big, we must know about infinitely many nodes below it.

::: figure fig:psc-binary-tree {fig=f2-psc-binary-tree width=0.9}
The tree of the binary strings that do not contain $11$, drawn to depth $4$, with $0$ to the left and $1$ to the right. Each node is labelled with its string, and the strings that contain $11$ are not in the tree (light). The marked line is the start of the infinite path $0, 1, 0, 1, \dots$. Each node of this path is big.
:::

## Compactness from König's lemma

Let $\Gamma$ be a set of formulas in the variables $p_0, p_1, \dots$. Read a binary string $\sigma = \sigma_0 \dots \sigma_{n - 1}$ as a partial assignment: it gives $p_i$ the value $\sigma_i$ for $i < n$, and it does not give a value to the other variables. A formula $\varphi$ is decided by $\sigma$ when all variables of $\varphi$ lie among $p_0, \dots, p_{n - 1}$. Then $\sigma$ gives $\varphi$ a value, by @prop:plf-coincidence.

The *tree of partial assignments* of $\Gamma$ is the set $T_\Gamma$ of the strings $\sigma$ such that no formula of $\Gamma$ that $\sigma$ decides has the value $0$ under $\sigma$. It is a tree: if $\sigma$ is an initial segment of $\tau$, then each formula that $\sigma$ decides is decided by $\tau$ with the same value, so $\tau \in T_\Gamma$ implies $\sigma \in T_\Gamma$.

::: theorem thm:psc-compactness-konig (Compactness by König's lemma)
Each finitely satisfiable set of formulas is satisfiable.
:::

::: proof
Let $\Gamma$ be finitely satisfiable. We show that $T_\Gamma$ has a node of each length $n$. Let $\Gamma_n$ be the set of the formulas of $\Gamma$ that the strings of length $n$ decide. The set $\Gamma_n$ can be infinite, but there are only $2^n$ strings of length $n$. For each $\varphi \in \Gamma_n$, let $S_\varphi$ be the set of the strings of length $n$ under which $\varphi$ has the value $1$. There are at most $2^{2^n}$ such sets. Choose, for each set $S$ that occurs as some $S_\varphi$, one formula $\varphi \in \Gamma_n$ with $S_\varphi = S$, and let $\Delta$ be the finite set of the chosen formulas. Then a string of length $n$ lies in all $S_\varphi$ with $\varphi \in \Gamma_n$ exactly when it lies in all $S_\varphi$ with $\varphi \in \Delta$. Since $\Delta$ is finite, some assignment $u$ satisfies it. The string $\sigma = u(p_0) \dots u(p_{n - 1})$ satisfies $\Delta$, so it satisfies $\Gamma_n$. Each formula decided by an initial segment of $\sigma$ lies in $\Gamma_n$, so $\sigma \in T_\Gamma$.

So $T_\Gamma$ is infinite, and by @thm:psc-konig it has an infinite path $b$. Let $v(p_i) = b_i$. Each $\varphi \in \Gamma$ has finitely many variables, so it is decided by $b_0 \dots b_{n - 1}$ for some $n$. This string is in $T_\Gamma$, so $\varphi$ does not have the value $0$ under it, and $\overline{v}(\varphi) = 1$. So $v$ satisfies $\Gamma$.
:::

::: lean thm:psc-compactness-konig
:::

For a finite $\Gamma$ the tree $T_\Gamma$ is a search tree. A depth-first search through it, from the root, cuts a node as soon as a formula is false under it, and it stops at the first node that decides all of $\Gamma$. @fig:psc-partial-assignments shows the search on a small example, and the function `Branch` of examples/F2/sat carries it out:

```go file=examples/F2/sat/countermodel.go region=branch
nodes++
for _, g := range at[n] {
    if g.Eval(v) == 0 {
        return false // the node is cut: a formula of Γ is false under it
    }
}
if n == len(vars) {
    return true // a branch of full length
}
for _, b := range []int{0, 1} {
    v[vars[n]] = b
    if walk(n + 1) {
        return true
    }
}
delete(v, vars[n])
return false
```

Here `at[n]` lists the formulas of $\Gamma$ that are decided at depth $n$ and not before. This is the search of the DPLL algorithm without unit propagation and pure literals.

::: figure fig:psc-partial-assignments {fig=f2-psc-partial-assignments width=0.8}
The tree of partial assignments of $\Gamma = \{p \vee q, \neg p, q \to r\}$, with the variables in the order $p$, $q$, $r$. A cross marks a node under which a formula of $\Gamma$ is false, with that formula beside it. The node $1$ is cut by $\neg p$, the node $00$ by $p \vee q$, and $010$ by $q \to r$. The branch $011$ (marked) satisfies $\Gamma$. The search visits six nodes and never enters the subtree of $1$.
:::

## Coloring maps and tiling the plane

A map is a set of countries, some pairs of which are neighbors. A coloring with four colors gives each country one of the colors $1$, $2$, $3$, $4$, so that neighbors get different colors. The four color theorem states that each map with finitely many countries, drawn in the plane with connected countries, has a coloring with four colors. Its proof checks many cases by computer, and we do not give it.

::: example ex:psc-four-colors (Infinite maps)
Let a map in the plane have countably many countries $C_0, C_1, \dots$. Take the variables $p_{i, c}$ for each country $C_i$ and each color $c \in \{1, 2, 3, 4\}$, read "$C_i$ has the color $c$". Let $\Gamma$ contain, for each $i$, the formula $p_{i, 1} \vee p_{i, 2} \vee p_{i, 3} \vee p_{i, 4}$ and the formulas $\neg (p_{i, c} \wedge p_{i, d})$ for $c \neq d$. For each pair of neighbors $C_i$ and $C_j$, let $\Gamma$ contain $\neg (p_{i, c} \wedge p_{j, c})$ for each $c$. A finite subset of $\Gamma$ mentions finitely many countries. These countries form a finite map, which has a coloring with four colors by the four color theorem, and this coloring satisfies the subset. By compactness $\Gamma$ is satisfiable, and a satisfying assignment colors the whole map.
:::

A tile is a unit square with a color on each of its four edges. Fix a finite set of tiles. The cells are the unit squares with corners in $\mathbb{Z}^2$, and we name each cell by its lower left corner $(x, y)$. A tiling of a region of the plane puts a copy of a tile on each cell of the region, without rotation. Two cells with a common edge must have the same color on that edge. @fig:psc-tiles shows a set of three tiles and a tiling of a square.

::: proposition prop:psc-tiling (Tiling the plane)
Let a finite set of tiles tile each square of $n \times n$ cells, for each $n \geq 1$. Then it tiles the whole plane.
:::

::: proof
Let the tiles be $t_1, \dots, t_k$. Take a variable $p_{x, y, j}$ for each cell $(x, y)$ and each $j \leq k$, read "the cell $(x, y)$ carries $t_j$". Let $\Gamma$ contain, for each cell $(x, y)$:

1. $p_{x, y, 1} \vee \dots \vee p_{x, y, k}$, and $\neg (p_{x, y, i} \wedge p_{x, y, j})$ for $i \neq j$;
2. $\neg (p_{x, y, i} \wedge p_{x + 1, y, j})$ when the right edge of $t_i$ and the left edge of $t_j$ have different colors;
3. $\neg (p_{x, y, i} \wedge p_{x, y + 1, j})$ when the top edge of $t_i$ and the lower edge of $t_j$ have different colors.

A satisfying assignment is a tiling of the plane. A finite subset of $\Gamma$ mentions finitely many cells, and they lie in a square of $n \times n$ cells for some $n$. A tiling of that square, moved to the right place, satisfies the subset. By compactness $\Gamma$ is satisfiable.
:::

::: figure fig:psc-tiles {fig=f2-psc-tiles width=0.95}
Left: a set of three tiles, each with a color on each edge. Right: a tiling of a square of $4 \times 4$ cells by these tiles. Along each inner edge the two cells have the same color. By @prop:psc-tiling, a set of tiles that tiles all such squares tiles the plane.
:::

In the proof the tilings of the squares need not agree with each other: a tiling of the $10 \times 10$ square need not extend the chosen tiling of the $5 \times 5$ square. Compactness finds one tiling of the plane, and König's lemma explains how. The tilings of the squares of size $1, 3, 5, \dots$ around $(0, 0)$ form a tree with finite branching, and an infinite path is a tiling of the plane. No algorithm decides, for each finite set of tiles, whether it tiles the plane. F5 treats such questions of the theory of computation.

::: check chk:psc-konig
1. Is the set of the binary strings with at most two symbols $1$ a tree? Does it have an infinite path?
2. In @fig:psc-partial-assignments, which node does the search visit after $00$?
3. Why does the map of @ex:psc-four-colors need the countries to be countably many, in our proof?
:::
