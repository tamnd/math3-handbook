---
title: "The ends of a graph"
---

Let $X$ be a locally finite graph and $K$ a finite nonempty set of its vertices. Each component of $X \setminus K$ contains a neighbour of a vertex of $K$, since $X$ is connected. There are only finitely many such neighbours. So $X \setminus K$ has only finitely many components, and if $X$ is infinite, then at least one of them is infinite.

::: definition def:gend-ends (End of a graph)
Let $X$ be a locally finite graph. An *end* of $X$ is a map $\varepsilon$ that assigns to each finite set $K \subseteq V$ an infinite component $\varepsilon(K)$ of $X \setminus K$, such that $\varepsilon(K') \subseteq \varepsilon(K)$ whenever $K \subseteq K'$. The **ends of a graph** $X$ form the set $\operatorname{Ends}(X)$. For a finite set $K$ and an infinite component $C$ of $X \setminus K$ let
$$ U(K, C) = \{ \varepsilon \in \operatorname{Ends}(X) : \varepsilon(K) = C \} . $$
A set of ends is *open* if it is a union of sets $U(K, C)$.
:::

::: lean def:gend-ends
:::

So an end answers each question "where do you go when $K$ is removed?", and its answers fit together. A ray is an infinite path $x_0, x_1, x_2, \dots$ without repeated vertices. It leaves each finite set $K$ for ever, so from some point on it stays in one component of $X \setminus K$. So each ray gives an end. For example, the two directions of the line give the two ends of $\mathbb{Z}$. The ends of $T_4$ are the infinite reduced words in the letters $a^{\pm1}, b^{\pm1}$.

::: proposition prop:gend-topology (The space of ends)
Let $X$ be a locally finite graph.

1. For each finite $K$ and each infinite component $C$ of $X \setminus K$ there is an end $\varepsilon$ with $\varepsilon(K) = C$. So $\operatorname{Ends}(X)$ is empty exactly if $X$ is finite.
2. The open sets form a topology, and $\operatorname{Ends}(X)$ is compact, metrizable and totally disconnected.
:::

::: lean prop:gend-topology
:::

::: proof
Choose a vertex $x_0$, let $B_n$ be the set of the vertices with a distance of at most $n$ from $x_0$, and let $\mathcal{C}_n$ be the set of the infinite components of $X \setminus B_n$. The set $B_n$ is finite because $X$ is locally finite, so $\mathcal{C}_n$ is finite.

*Ends as sequences.* An end $\varepsilon$ gives the sequence $C_0 \supseteq C_1 \supseteq \cdots$ with $C_n = \varepsilon(B_n) \in \mathcal{C}_n$. Conversely, let such a sequence be given. For a finite set $K$ choose $n$ with $K \subseteq B_n$, and let $\varepsilon(K)$ be the component of $X \setminus K$ that contains $C_n$. A larger $n$ gives the same component, since $C_{n+1} \subseteq C_n$. So $\varepsilon$ is well defined. If $K \subseteq K' \subseteq B_n$, then $\varepsilon(K')$ and $\varepsilon(K)$ both contain $C_n$, so $\varepsilon(K') \subseteq \varepsilon(K)$. It is the only end with this sequence. So the ends are the sequences $C_0 \supseteq C_1 \supseteq \cdots$ with $C_n \in \mathcal{C}_n$.

*Part 1.* Let $C$ be an infinite component of $X \setminus K$, and let $K \subseteq B_n$. The infinite set $C \setminus B_n$ is a union of components of $X \setminus B_n$. There are only finitely many, so $C$ contains some $C_n \in \mathcal{C}_n$. In the same way $C_n$ contains some $C_{n+1} \in \mathcal{C}_{n+1}$, and so on. For $k < n$ let $C_k$ be the component of $X \setminus B_k$ that contains $C_n$. This sequence is an end $\varepsilon$ with $\varepsilon(K) = C$. For an infinite $X$ take $K = \emptyset$ and $C = V$. If $X$ is finite, then $X \setminus \emptyset$ has no infinite component, so there is no end.

*Part 2.* For two different ends $\varepsilon, \eta$ let $\delta(\varepsilon, \eta) = 2^{-n}$ for the least $n$ with $\varepsilon(B_n) \neq \eta(B_n)$, and let $\delta(\varepsilon, \varepsilon) = 0$. If $\varepsilon, \eta$ agree up to $n$, and $\eta, \zeta$ also, then so do $\varepsilon, \zeta$. So $\delta(\varepsilon, \zeta) \leq \max(\delta(\varepsilon, \eta), \delta(\eta, \zeta))$, and $\delta$ is a metric. Its balls are the sets $U(B_n, C)$ with $C \in \mathcal{C}_n$ and the whole space. For $K \subseteq B_n$ the set $U(K, C)$ is the union of the $U(B_n, C')$ with $C' \in \mathcal{C}_n$ and $C' \subseteq C$. So the open sets are the open sets of the metric $\delta$.

Let $\varepsilon_1, \varepsilon_2, \dots$ be a sequence of ends. The set $\mathcal{C}_0$ is finite, so infinitely many $\varepsilon_j$ have the same value $C_0$ at $B_0$. Among these, infinitely many have the same value $C_1$ at $B_1$, and so on. The sequence $C_0 \supseteq C_1 \supseteq \cdots$ is an end, and a subsequence converges to it. So the space is compact. For a fixed $n$ the open sets $U(B_n, C)$ with $C \in \mathcal{C}_n$ are disjoint and cover the space, so each of them is also closed. Two different ends lie in two different sets of this kind for some $n$. So no connected set contains two ends.
:::

Local finiteness is necessary. A star with infinitely many leaves is infinite, but without its centre it has only finite components, and it has no end.

By part 1, $X$ has at least $m$ ends exactly if some finite set $K$ leaves at least $m$ infinite components. If the set of ends is infinite, we say that $X$ has infinitely many ends, and we do not ask for more.

## Quasi-isometries

A quasi-isometry need not be continuous, and it need not map a component into a component. But it moves the ends of one edge only a bounded distance apart. So it is enough to remove a slightly larger set.

::: theorem thm:gend-invariant (Quasi-isometries keep the ends)
Let $X$ and $Y$ be locally finite graphs with the sets of vertices $V$ and $W$, and let $f \colon V \to W$ be a quasi-isometry. Then there is exactly one map $f_* \colon \operatorname{Ends}(X) \to \operatorname{Ends}(Y)$ with this property: for each end $\varepsilon$ of $X$ and each finite $K \subseteq W$ there is a finite $K' \subseteq V$ with
$$ f(\varepsilon(K')) \subseteq f_*(\varepsilon)(K) . $$ {#eq:gend-induced}
The map $f_*$ is a homeomorphism.
:::

::: proof
Let $(L, C)$ be constants of $f$, and let $M \geq L + C$. For a finite $K \subseteq W$ let $K^+$ be the set of the points of $W$ with a distance of at most $M$ from $K$, and let $K' = f^{-1}(K^+)$. The set $K^+$ is finite. Two points of $V$ with the same image have a distance of at most $LC$, so each point has only finitely many preimages, and $K'$ is finite.

*One component goes into one component.* Let $x, y \in V \setminus K'$ be neighbours. Then $d(f(x), f(y)) \leq L + C \leq M$, and $f(x) \notin K^+$. So each vertex of a shortest path from $f(x)$ to $f(y)$ has a distance of at most $M$ from $f(x)$, and it is not in $K$. So $f(x)$ and $f(y)$ lie in one component of $Y \setminus K$. By steps along paths, $f$ maps each component $D$ of $X \setminus K'$ into one component of $Y \setminus K$. If $D$ is infinite, then $f(D)$ is infinite, so this component is infinite.

*The map.* Let $f_*(\varepsilon)(K)$ be the component of $Y \setminus K$ that contains $f(\varepsilon(K'))$. By @eq:gend-induced there is no other choice: if $K''$ is another finite set with this property, then the set $\varepsilon(K' \cup K'')$ is not empty and lies in $\varepsilon(K')$ and in $\varepsilon(K'')$. So both choices give the same component. If $K_1 \subseteq K_2$, take a finite set $K''$ that works for both. The components $f_*(\varepsilon)(K_1)$ and $f_*(\varepsilon)(K_2)$ then have a point of $f(\varepsilon(K''))$ in common, so the second lies in the first. So $f_*(\varepsilon)$ is an end. All ends $\varepsilon$ with the same value $\varepsilon(K')$ have the same value $f_*(\varepsilon)(K)$. So the preimage of $U(K, C)$ is a union of sets $U(K', D)$, and $f_*$ is continuous.

*The inverse.* Suppose that $\tilde f \colon V \to W$ is a quasi-isometry with $d(f(x), \tilde f(x)) \leq M$ for all $x$. For $x \notin K'$ a shortest path from $f(x)$ to $\tilde f(x)$ avoids $K$. So both maps send $\varepsilon(K')$ into the same component, and $\tilde f_* = f_*$. If $g \colon W \to Z$ is another quasi-isometry into the vertices of a locally finite graph, then @eq:gend-induced for $f$ and for $g$ gives $g(f(\varepsilon(K''))) \subseteq g_*(f_*(\varepsilon))(K)$ for a suitable $K''$. So $(g \circ f)_* = g_* \circ f_*$. Now let $g \colon W \to V$ be a quasi-inverse of $f$ (@prop:qiso-inverse). The maps $g \circ f$ and $f \circ g$ have a bounded distance from the identities, so $g_* \circ f_*$ and $f_* \circ g_*$ are the identities.
:::

::: definition def:gend-group (Ends of a group)
Let $G$ be a finitely generated group. The **ends of a group** $G$ are the ends of its Cayley graph for a finite generating set $S$. We write $\operatorname{Ends}(G)$ for this space.
:::

For another finite generating set the identity of $G$ is a quasi-isometry (@prop:qiso-first). So it gives a homeomorphism of the two spaces, and the number of ends depends only on $G$. By @thm:gend-invariant this number is a quasi-isometry invariant (@def:qiso-invariant). In particular, $G$, its subgroups of finite index and its quotients by finite normal subgroups have the same number of ends.

The group acts on its ends. An element $g$ maps components of $X \setminus K$ to components of $X \setminus gK$, and
$$ (g\varepsilon)(K) = g \, \varepsilon(g^{-1}K) $$ {#eq:gend-action}
defines an end $g\varepsilon$. This is the map $f_*$ for $f(x) = gx$.

## Geodesic spaces

The same definition works for a proper geodesic space $P$. An end of $P$ assigns to each bounded set $K \subseteq P$ an unbounded path component of $P \setminus K$, with the same condition for $K \subseteq K'$, and the sets $U(K, C)$ are defined as before.

::: proposition prop:gend-space (Ends of a geodesic space)
Let $P$ be a proper geodesic space that is quasi-isometric to a locally finite graph $X$. Then $\operatorname{Ends}(P)$ and $\operatorname{Ends}(X)$ are homeomorphic. If a group $G$ acts geometrically on $P$, then $\operatorname{Ends}(G)$ and $\operatorname{Ends}(P)$ are homeomorphic.
:::

::: proof
We repeat the proof of @thm:gend-invariant and replace "finite" by "bounded". In a locally finite graph the bounded sets of vertices are the finite ones. The set $f^{-1}(K^+)$ is bounded, since $d(x, y) \leq L \, d(f(x), f(y)) + LC$, and $f$ maps unbounded sets to unbounded sets. If $x$ and $y$ lie in one path component of $P \setminus K'$, then the path between them contains points $x = x_0, x_1, \dots, x_k = y$ in which each has a distance of at most $1$ from the next. Between the images of two consecutive points we take a geodesic, or a shortest path of the graph. It has a length of at most $L + C$ and starts outside $K^+$, so it avoids $K$. The rest of the proof does not change. The last sentence follows from @thm:qiso-svarc-milnor.
:::

So $\mathbb{Z}$ has the two ends of the line $\mathbb{R}$. For $n \geq 2$ the outside of a ball in $\mathbb{R}^n$ is connected, so $\mathbb{Z}^n$ has one end. The hyperbolic plane also has one end (@exr:gend-hyperbolic-plane). So the group $\pi_1(M_g)$ of a closed surface of genus $g \geq 2$ has one end by @thm:qiso-octagon.

::: check chk:gend-graph
1. Which step of the proof of @prop:gend-topology fails for a star with infinitely many leaves?
2. Give a map $f$ from the line $\mathbb{Z}$ to itself that is a quasi-isometry and maps no two neighbours to neighbours. What is $f_*$?
3. Which spaces of ends have the graphs $T_3$ and $T_4$? Are they homeomorphic?
:::
