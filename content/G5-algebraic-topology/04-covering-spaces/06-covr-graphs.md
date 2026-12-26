---
title: Coverings of graphs
---

A3 drew a Schreier graph for each subgroup of a free group and said that it is a covering space of a bouquet of circles. This section proves that claim. Then the classification gives the Nielsen-Schreier theorem, a membership test, a count of subgroups and the braid groups.

## Schreier graphs are covering spaces

Let $S = \{ a_1, \dots, a_k \}$ and let $X_k = \bigvee_S S^1$ be the bouquet of $k$ circles of @def:svk-bouquet, with the vertex $x_0$. We identify $\pi_1(X_k, x_0)$ with the free group $F_k = F(S)$. The letter $a_i$ is the class of the loop once round the circle $a_i$, and a word $w$ is the class of the loop $\varphi_w$ of @sec:svk-cells. For $k = 2$ we write $a$ and $b$ for the letters, and $X_2$ is the figure eight.

Let $H$ be a subgroup of $F_k$. Its Schreier graph $\Sigma_H$ has a vertex for each right coset $H g$ and an arrow labelled $a_i$ from $H g$ to $H g a_i$, as in @sec:pres-nielsen-schreier. We view it as a topological graph (@def:svk-graph), and we let $p \colon \Sigma_H \to X_k$ send each vertex to $x_0$ and each arrow labelled $a_i$ once round the circle $a_i$, in its direction.

::: proposition prop:covr-schreier (Schreier graphs as covering spaces) {lean="none: Mathlib has no Schreier graph"}
The map $p \colon \Sigma_H \to X_k$ is a covering map, $\Sigma_H$ is connected, and
$$ p_* \pi_1(\Sigma_H, H) = H . $$ {#eq:covr-schreier-subgroup}
Each path-connected covering space of $X_k$ is isomorphic to a Schreier graph $\Sigma_H$, and the number of its sheets is the index of $H$.
:::

::: proof
The map $p$ is continuous, since it is continuous on each closed edge. Let $U$ be the open star of $x_0$: the points at distance less than $\frac12$ from $x_0$ along the circles. At each vertex of $\Sigma_H$ exactly one arrow of each label starts and exactly one ends, as A3 noted, since right multiplication by $a_i$ is a bijection of the cosets. So $p$ maps the open star of each vertex homeomorphically onto $U$. The preimage $p^{-1}(U)$ is the disjoint union of these open stars. For a point inside the circle $a_i$, an open arc of the circle that misses $x_0$ is evenly covered, with one open arc inside each arrow labelled $a_i$ as a sheet. So $p$ is a covering map.

The lift of the loop $\varphi_w$ from the vertex $H$ runs through the arrows that the letters of $w$ name, forward for $a_i$ and backward for $a_i^{-1}$. This is the walk of $w$ from $H$ in A3, and it ends at the vertex $H w$. So the graph is connected, and the lift is a loop exactly when $H w = H$, that is when $w \in H$. By @prop:covr-injective, this proves @eq:covr-schreier-subgroup. The bouquet is path-connected, locally path-connected and semilocally simply connected, since it is a graph. So by @prop:covr-isomorphic a path-connected covering space with the subgroup $H$ is isomorphic to $\Sigma_H$, and by @prop:covr-sheets its number of sheets is the index of $H$.
:::

Number the vertices of an $n$-sheeted covering graph $1, \dots, n$, with $1$ as the basepoint. For each label $a_i$, the arrows labelled $a_i$ define a permutation $\sigma_i$ that sends the start of each arrow to its end. Conversely, $k$ permutations define a covering graph, by the proof above. It is connected exactly when $\sigma_1, \dots, \sigma_k$ generate a transitive group, and a new numbering conjugates all $\sigma_i$ by one permutation.

::: corollary cor:covr-permutations (Finite coverings of a bouquet) {lean="none: the proof needs the classification of covering spaces, which Mathlib does not have"}
Consider the $k$-tuples $(\sigma_1, \dots, \sigma_k)$ of permutations of $\{ 1, \dots, n \}$ that generate a transitive group. Up to the conjugation of all $\sigma_i$ by one permutation, they correspond to the connected $n$-sheeted covering spaces of $X_k$, up to isomorphism. The subgroups of index $n$ in $F_k$ correspond to the same $k$-tuples up to the conjugation by the permutations that fix $1$. A covering space is normal exactly when the permutations that commute with all $\sigma_i$ act transitively.
:::

The last sentence holds because the deck transformations of a covering graph are the permutations of the vertices that commute with each $\sigma_i$, extended arrow by arrow.

::: example ex:covr-figure-eight-covers (Coverings of the figure eight)
A connected $2$-sheeted covering space of the figure eight is a pair $(\sigma, \tau)$ of permutations of $\{ 1, 2 \}$, not both the identity. There are three: $\sigma = (1\ 2)$ and $\tau = 1$, or $\sigma = 1$ and $\tau = (1\ 2)$, or $\sigma = \tau = (1\ 2)$. They give the subgroups $\langle a^2, b, a b a^{-1} \rangle$, $\langle a, b^2, b a b^{-1} \rangle$ and $\langle a^2, a b, b^2 \rangle$ of index $2$, the kernels of the maps $F_2 \to \mathbb{Z}/2$ that count the letters $a$, the letters $b$, or all letters, mod $2$. All three covering spaces are normal.

The pair $\sigma = (1\ 2)$, $\tau = (2\ 3)$ of A3 gives the $3$-sheeted covering space of @fig:pres-schreier-graph. Its subgroup is the stabilizer of $1$, free on $a^2$, $b$, $a b^2 a^{-1}$ and $a b a b^{-1} a^{-1}$. Only the identity commutes with both $(1\ 2)$ and $(2\ 3)$, since they generate $S_3$, whose centre is trivial. So the deck group is trivial, and this covering space is not normal. Up to isomorphism there are seven connected $3$-sheeted covering spaces (@exr:covr-seven-covers). @fig:covr-figure-eight-covers draws six of the ten covering spaces of this example.
:::

::: figure fig:covr-figure-eight-covers {fig=g5-covr-figure-eight-covers width=1.0}
Connected covering spaces of the figure eight, with arrows labelled $a$ drawn solid and arrows labelled $b$ drawn dashed. Top row: the three $2$-sheeted covering spaces, for the pairs $((1\ 2), 1)$, $(1, (1\ 2))$ and $((1\ 2), (1\ 2))$. Bottom row: three of the seven $3$-sheeted covering spaces, for the pairs $((1\ 2), (2\ 3))$, $((1\ 2\ 3), 1)$ and $((1\ 2\ 3), (1\ 2))$. The vertex $1$ is filled.
:::

## The Nielsen-Schreier theorem

::: corollary cor:covr-nielsen-schreier (Subgroups of free groups)
Each subgroup $H$ of a free group $F(S)$ is free. If $S$ has $k$ elements and $H$ has index $n$, then $H$ is free of rank $n (k - 1) + 1$.
:::

::: proof
Let $X = \bigvee_S S^1$, so that $\pi_1(X, x_0) = F(S)$. The bouquet is a graph, so it is path-connected, locally path-connected and semilocally simply connected. By @thm:covr-classification there is a path-connected covering space $p \colon (X_H, \tilde{x}_H) \to (X, x_0)$ with $p_* \pi_1(X_H, \tilde{x}_H) = H$. The proof of @prop:covr-schreier works for any set $S$, so $X_H$ is the Schreier graph of $H$, a connected graph. By @thm:svk-graph-free its group is free, and $p_*$ maps it isomorphically onto $H$ (@prop:covr-injective). If $|S| = k$ and the index is $n$, then $X_H$ has $n$ vertices, and $n k$ edges, since each vertex starts one arrow of each label. By @cor:svk-graph-rank its group is free of rank $n k - n + 1 = n (k - 1) + 1$.
:::

::: lean cor:covr-nielsen-schreier
:::

This is A3's @thm:pres-nielsen-schreier, now also for subgroups of infinite index. For example, the covering space of the commutator subgroup of $F_2$ is the integer grid in the plane. Infinitely many of its edges lie outside a maximal tree, so this subgroup is free of infinite rank.

## Folding

Let $H = \langle w_1, \dots, w_m \rangle$ be a subgroup of $F_k$ given by finitely many reduced words. Is a word $w$ in $H$, and has $H$ finite index? Stallings answered both questions with a finite graph [@stallings1983]. A labelled graph is a graph whose arrows carry letters of $S$. It is folded when no two arrows with the same label start at one vertex, and no two arrows with the same label end at one vertex. In a folded graph, a word and a vertex fix at most one walk, and the walk may stop when the needed arrow is missing.

::: algorithm alg:covr-fold (Stallings folding)
Input: reduced words $w_1, \dots, w_m$ in $S^{\pm 1}$. Output: a folded labelled graph $\Gamma_H$ with a base vertex $v_0$.

1. Start with the petal graph: a base vertex $v_0$, and for each $w_j$ a closed walk from $v_0$ of length $|w_j|$ that reads $w_j$, with new vertices inside it.
2. While two arrows with the same label start at the same vertex, or end at the same vertex, glue them into one arrow, and glue their other ends into one vertex.
3. Return the graph and $v_0$.
:::

Each step lowers the number of arrows by one, so the algorithm stops after fewer than $|w_1| + \dots + |w_m|$ folds. The function `Fold` in `examples/G5/covers/covers.go` keeps the vertices in a union-find structure and gives the same graph.

::: proposition prop:covr-folding (What the folded graph decides) {lean="none: Mathlib has no folded graph"}
Let $\Gamma_H$ be the output of @alg:covr-fold, with $V$ vertices.

1. A reduced word $w$ lies in $H$ if and only if $w$ reads a closed walk from $v_0$ in $\Gamma_H$.
2. The index of $H$ is finite if and only if each vertex of $\Gamma_H$ starts and ends one arrow of each label. Then $\Gamma_H$ is the Schreier graph of $H$, and the index is $V$.
:::

::: proof
For a labelled graph $\Gamma$ with base vertex $v_0$, let $L(\Gamma)$ be the set of the elements of $F_k$ that are read by closed walks from $v_0$. In the petal graph, $L$ is $H$, since a closed walk from $v_0$ runs round the petals one after another, forward or backward. A fold does not change $L$. A closed walk in $\Gamma$ gives a closed walk in the folded graph that reads the same word. Conversely, suppose that the fold glues arrows $e_1$ and $e_2$ with the label $x$ that start at the same vertex, and glues their ends $u_1$ and $u_2$. A closed walk in the folded graph comes from a walk in $\Gamma$ that may jump from $u_1$ to $u_2$ or back. Replace each such jump by the walk back along $e_1$ and forward along $e_2$. It reads $x^{-1} x$, so the new closed walk reads a word that reduces to the same element. The case of two arrows that end at the same vertex is the same.

1. So $L(\Gamma_H) = H$. If $w$ reads a closed walk, then $w \in H$. Let $w \in H$. Then some word $u$ that reduces to $w$ reads a closed walk from $v_0$. If $u$ holds a letter $x$ followed by $x^{-1}$, the walk runs along an arrow and then back along an arrow with the same label into the same vertex. Since $\Gamma_H$ is folded, it is the same arrow, so we may delete the two steps. The same holds for $x^{-1} x$. Each free reduction of $u$ thus shortens the closed walk, and at the end the reduced word $w$ reads a closed walk.
2. If each vertex starts and ends one arrow of each label, then $\Gamma_H$ is a covering graph by the proof of @prop:covr-schreier. Its subgroup at $v_0$ is the set $L(\Gamma_H) = H$, so by @prop:covr-schreier it is $\Sigma_H$, with $V$ sheets. Suppose that some vertex $v$ misses an arrow, say no arrow labelled $x$ starts at $v$. The case of a missing arrow that ends at $v$ is the same with $x^{-1}$. Take a walk from $v_0$ to $v$, remove its turn-backs, and let $u$ be its word. It is reduced, since in a folded graph a letter followed by its inverse forces a turn-back. Write $u = u' x^e$ with $e \ge 0$ as large as possible, and let $v'$ be the end of the walk of $u'$. The word $u'$ does not end in $x$. It does not end in $x^{-1}$ either. For $e \ge 1$ this holds since $u$ is reduced. For $e = 0$, a step back along an arrow labelled $x$ into $v$ would need an arrow labelled $x$ that starts at $v$. So for $d \ge 1$ the word $u' x^d u'^{-1}$ is reduced. From $v'$, the arrows labelled $x$ give a walk $v' = y_0, y_1, \dots, y_e = v$ that stops at $v$. If $y_d = v'$ for some $d$ with $1 \le d \le e$, this walk would repeat with period $d$ and never stop, so $y_d \ne v'$. Now let $d \ge 1$. If $d > e$, the walk of $u' x^d$ from $v_0$ stops at $v$. If $d \le e$, it ends at $y_d$. Then the walk of $u'^{-1}$ from $y_d$ cannot end at $v_0$, since the walk of $u'$ from $v_0$ ends at $v'$ and not at $y_d$. So $u' x^d u'^{-1}$ does not read a closed walk, and by part 1 it is not in $H$. Thus the cosets $H u' x^j$, $j \ge 0$, are distinct, and the index is infinite.
:::

::: example ex:covr-folding (A subgroup of index two)
Let $H = \langle a^2, b, a b a^{-1} \rangle$ in $F_2$. The petal graph has the base vertex $0$, a petal $0 \to 1 \to 0$ for $a^2$ with both arrows labelled $a$, and a loop at $0$ labelled $b$. It also has a petal $0 \to 2 \to 3 \to 0$ for $a b a^{-1}$, so three arrows labelled $a$ start at $0$ (@fig:covr-folding). The first fold glues the arrows labelled $a$ from $0$ to $1$ and from $0$ to $2$, so $2 = 1$. The second fold glues the arrow labelled $a$ from $0$ to $3$ with the arrow from $0$ to $1$, so $3 = 1$. Now the arrow labelled $b$ from $2$ to $3$ is a loop at $1$, and no fold is left.

Each vertex starts and ends one arrow of each label, so $H$ has index $2$. It is the first subgroup of @ex:covr-figure-eight-covers: the words with an even number of letters $a$. The word $a^2$ reads the closed walk $0 \to 1 \to 0$, so $a^2 \in H$. The word $a b$ reads the walk $0 \to 1 \to 1$, which is not closed, so $a b \notin H$. By @cor:covr-nielsen-schreier, $H$ is free of rank $2 (2 - 1) + 1 = 3$.
:::

::: figure fig:covr-folding {fig=g5-covr-folding width=1.0}
Stallings folding for $H = \langle a^2, b, a b a^{-1} \rangle$, with arrows labelled $a$ solid and arrows labelled $b$ dashed. (a) The petal graph, with the base vertex $0$ filled and three arrows labelled $a$ that start at $0$. (b) After the first fold, $2 = 1$. (c) After the second fold, $3 = 1$: the $2$-sheeted covering space of the figure eight with the subgroup $H$.
:::

## Counting subgroups

Let $s_n$ be the number of subgroups of index $n$ in $F_2$, and let $t_n$ be the number of pairs $(\sigma, \tau)$ of permutations of $\{ 1, \dots, n \}$ that generate a transitive group. Hall computed $s_n$ in 1949 by a recursion [@hall1949].

::: proposition prop:covr-hall-count (Hall's count) {lean="none: the proof needs the classification of covering spaces, which Mathlib does not have"}
For $n \ge 1$, $t_n = (n - 1)! \, s_n$, and
$$ s_n = n \cdot n! - \sum_{j = 1}^{n - 1} (n - j)! \, s_j . $$ {#eq:covr-hall}
So $s_1, \dots, s_5$ are $1$, $3$, $13$, $71$ and $461$.
:::

::: proof
By @cor:covr-permutations, the subgroups of index $n$ correspond to the transitive pairs up to the conjugation by the permutations that fix $1$. A permutation $\rho$ that fixes $1$ and commutes with a transitive pair is the identity. Indeed, each point is $1 \cdot g$ for a word $g$ in $\sigma$ and $\tau$, and then $\rho$ fixes it. So the $(n - 1)!$ permutations that fix $1$ act freely on the transitive pairs, each orbit has $(n - 1)!$ elements, and $t_n = (n - 1)! \, s_n$.

Now count all $(n!)^2$ pairs $(\sigma, \tau)$ by the orbit of $1$ under the group that they generate. Let it have $j$ points. There are $\binom{n - 1}{j - 1}$ choices for the other points of the orbit, $t_j$ transitive pairs on the orbit, and $((n - j)!)^2$ pairs on the other points. So
$$ (n!)^2 = \sum_{j = 1}^{n} \binom{n - 1}{j - 1} t_j \, ((n - j)!)^2 . $$
Divide by $(n - 1)!$ and put $t_j = (j - 1)! \, s_j$. The term for $j$ becomes $(n - j)! \, s_j$, and the left side becomes $n \cdot n!$. The term for $j = n$ is $s_n$, and this gives @eq:covr-hall. For instance $s_3 = 18 - 2! \cdot 1 - 1! \cdot 3 = 13$.
:::

The number $c_n$ of connected $n$-sheeted covering spaces of the figure eight, up to isomorphism, is the number of conjugacy classes of subgroups of index $n$. For $n = 1, \dots, 5$ it is $1$, $3$, $7$, $26$ and $97$. The functions `HallCounts` and `CoverClasses` in `examples/G5/covers/covers.go` compute $s_n$ by @eq:covr-hall and $c_n$ by a search over the transitive pairs.

::: algorithm alg:covr-hall (Hall's recursion)
Input: $N \ge 1$. Output: $s_1, \dots, s_N$.

1. For $n = 1, \dots, N$: put $s_n = n \cdot n! - \sum_{j = 1}^{n - 1} (n - j)! \, s_j$.
2. Return $s_1, \dots, s_N$.
:::

::: algorithm alg:covr-transitive (Covering spaces up to isomorphism)
Input: $n \ge 1$. Output: $t_n$ and $c_n$.

1. For each pair $(\sigma, \tau)$ of permutations of $\{ 1, \dots, n \}$, test whether the orbit of $1$ under $\sigma$ and $\tau$ has $n$ points. Count the pairs that pass, to get $t_n$.
2. For each transitive pair, compute its conjugates $(\rho^{-1} \sigma \rho, \rho^{-1} \tau \rho)$ for all $\rho$, and keep the pair only if it is the least of its conjugates in a fixed order. Count the kept pairs, to get $c_n$.
:::

The test `TestHall` checks that @alg:covr-hall and the first step of @alg:covr-transitive agree, by $t_n = (n - 1)! \, s_n$, for $n \le 5$.

## Braid groups

Let $n \ge 2$, and let $\mathrm{Conf}_n$ be the set of the $n$-tuples $(z_1, \dots, z_n)$ of distinct complex numbers, an open subset of $\mathbb{C}^n$. The symmetric group $S_n$ acts on it by permuting the entries. The action is free, since the entries are distinct, and $\mathrm{Conf}_n$ is Hausdorff, so it is a covering space action by @lem:covr-finite-free. The orbit space $\mathrm{UConf}_n = \mathrm{Conf}_n / S_n$ is the space of the sets of $n$ points in the plane. The braid group is
$$ B_n = \pi_1(\mathrm{UConf}_n) , $$ {#eq:covr-braid-group}
and the pure braid group is $P_n = \pi_1(\mathrm{Conf}_n)$. A loop in $\mathrm{UConf}_n$ moves $n$ points in the plane and brings the set back to itself. Draw the graph of the motion in $\mathbb{C} \times I$: the $n$ points trace $n$ strands that never meet, as in the braids of A3.

::: proposition prop:covr-braids (Braids and permutations) {lean="none: Mathlib has no braid group"}
The covering map $q \colon \mathrm{Conf}_n \to \mathrm{UConf}_n$ is normal with $n!$ sheets, and there is a surjective homomorphism $B_n \to S_n$ with kernel $q_* P_n \cong P_n$.
:::

::: proof
The space $\mathrm{Conf}_n$ is path-connected: two points of it are joined by a path that moves one entry at a time round the others. It is locally path-connected, as an open subset of $\mathbb{C}^n$. By @thm:covr-orbit, $q$ is normal with deck group $S_n$, and $S_n \cong B_n / q_* P_n$. The map $q_*$ is injective by @prop:covr-injective.
:::

The homomorphism sends a braid to the permutation of its strands. For $n = 2$, the map $(z_1, z_2) \mapsto (z_1 + z_2, (z_1 - z_2)^2)$ gives $\mathrm{UConf}_2 \cong \mathbb{C} \times (\mathbb{C} \setminus \{ 0 \})$, so $B_2 \cong \mathbb{Z}$ and $q_* P_2 = 2 \mathbb{Z}$. For $n = 3$, Artin's presentation @eq:pres-braid-group of A3 holds, but its proof needs more tools [@artin1925].

::: check chk:covr-graphs
1. Draw the covering graph of the figure eight for $\sigma = (1\ 2\ 3)$ and $\tau = (1\ 2)$, and find the walk of the word $a b a$ from the vertex $1$. Is $a b a$ in the subgroup at $1$?
2. Fold the petal graph of $H = \langle a b, b a \rangle$. Is $a^2$ in $H$? Is the index of $H$ finite?
3. Use @eq:covr-hall to compute $t_4$, the number of transitive pairs of permutations of four points.
:::
