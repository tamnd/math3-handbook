---
title: Solutions
---

## Check yourself

::: answer chk:pcpt-opening
1. The space $[0, \omega) = \{ 0, 1, 2, \ldots \}$ is discrete. The sets $\{ n \} \subseteq [0, n + 1)$ form an open refinement, and the neighbourhood $\{ n \}$ of $n$ meets only one of them. So the refinement is locally finite.
2. The first step uses that $[0, \omega_1)$ is sequentially compact. G1 proves this with the fact: the supremum of a sequence of countable ordinals is countable, so it lies below $\omega_1$.
3. Yes. Let $\beta$ be the least ordinal such that $[\beta, \omega_1]$ lies in the union of finitely many members of an open cover. If $\beta > 0$, a member that contains $\beta$ contains an interval $(\gamma, \beta]$ with $\gamma < \beta$, and then $[\gamma, \omega_1]$ is covered by finitely many members, one more for the point $\gamma$, against the choice of $\beta$, since $\gamma < \beta$. So $\beta = 0$, the space is compact, and a compact space is paracompact.
:::

::: answer chk:pcpt-recall
1. One exists. Take $(0, 1)$ and the disjoint intervals $(\tfrac12 + \tfrac{1}{n+3}, \tfrac12 + \tfrac{1}{n+2})$ for $n \ge 1$. Each point lies in at most two members, and each neighbourhood of $\tfrac12$ meets infinitely many.
2. Yes. A discrete family is locally finite. Each point has an open neighbourhood that meets finitely many members, and finitely many of these neighbourhoods cover the space. Each nonempty member meets one of them, so there are finitely many members.
3. The intervals $V_n = (n - \tfrac34, n + \tfrac34)$ cover $\mathbb{R}$, and $\overline{V_n} = [n - \tfrac34, n + \tfrac34] \subseteq (n - 1, n + 1)$.
:::

::: answer chk:pcpt-michael
1. The neighbourhood $N_n$ meets only finitely many members of $\mathcal{V}_n$, but it can meet infinitely many members of $\mathcal{V}_m$ for $m < n$. The sets $N_m$ control the families with $m \le n$, and $V$ controls the families with $m > n$.
2. All four fail. Condition (3) fails by @prop:pcpt-omega-one, since that proof excludes all locally finite refinements, open or not. The space is regular, so the four conditions are equivalent.
3. It shows that the family of the closures $\overline{C}$ is locally finite. An open set that meets $\overline{C}$ meets $C$, so a neighbourhood that meets finitely many sets $C$ meets only their closures.
:::

::: answer chk:pcpt-stars
1. The members $(\tfrac{j}{4}, \tfrac{j}{4} + \tfrac12)$ that contain $0$ have $-\tfrac12 < \tfrac{j}{4} < 0$, so $j = -1$. Thus $\operatorname{St}(0, \mathcal{V}) = (-\tfrac14, \tfrac14)$.
2. Take $\mathcal{U} = \{ \mathbb{N} \setminus \{ 0 \}, \mathbb{N} \setminus \{ 1 \} \}$. Two nonempty open sets of the cofinite topology meet. So for an open refinement $\mathcal{W}$ and a nonempty $W \in \mathcal{W}$, the star $\operatorname{St}(W, \mathcal{W})$ is the union of all members, which is $\mathbb{N}$. It lies in no member of $\mathcal{U}$.
3. The sets $F_s$ cover $X$, so $x$ lies in some $F_s$.
:::

::: answer chk:pcpt-examples
1. The map $y \mapsto (x, y)$ is a homeomorphism of $Y$ onto $\{ x \} \times Y$, and $Y$ is compact.
2. No. The set $[0, \omega_1) \times \{ 0 \}$ is closed in the product and homeomorphic to $[0, \omega_1)$. A closed subset of a paracompact space is paracompact (@exr:pcpt-closed-subset), and $[0, \omega_1)$ is not (@prop:pcpt-omega-one).
3. The space $\mathbb{R}_{\ell}$ is paracompact and Hausdorff (@ex:pcpt-sorgenfrey), and $[0, 1]$ is compact. So the product is paracompact by @thm:pcpt-product-compact, and a product of Hausdorff spaces is Hausdorff.
:::

::: answer chk:pcpt-nerves
1. The intervals $(n - 1, n + 1)$ and $(m - 1, m + 1)$ meet exactly when $|n - m| \le 1$, and no three of them have a common point. So the nerve has the vertices $n \in \mathbb{Z}$ and the edges $\{ n, n + 1 \}$. Its space is a copy of $\mathbb{R}$, with the vertices at the integers.
2. If $U_s = \emptyset$, the set $\{ s \}$ is not a simplex, and a simplicial complex must contain each one point set.
3. The point $\varphi(x)$ is the vertex $1$ when $\varphi_1(x) = 1$, that is, for $x \in [\tfrac23, \tfrac43]$. The set $\varphi^{-1}(\operatorname{St} 1) = \{ \varphi_1 > 0 \}$ is $(\tfrac13, \tfrac53)$, which lies in $U_1 = (0, 2)$.
:::

::: answer chk:pcpt-cw
1. Let $(B_n)$ be a countable base and $\mathcal{U}$ an open cover. For each $n$ such that $B_n$ lies in a member of $\mathcal{U}$, choose one such member. A point $x$ in a member $U$ has some $B_n$ with $x \in B_n \subseteq U$, so the chosen countably many members cover $X$.
2. Yes. It is a metric space, so it is paracompact by @thm:metz-stone. It is also a manifold of dimension $2$.
:::

::: answer chk:pcpt-selection
1. Yes. The set $\{ x : [0, 1] \cap V \neq \emptyset \}$ is $X$ or $\emptyset$. The continuous selections are the continuous maps $X \to [0, 1]$.
2. Yes. If $0 \in V$, the set $\{ x : \Phi(x) \cap V \neq \emptyset \}$ is $\mathbb{R}$. If $0 \notin V$ and $V$ meets $[-1, 1]$, it is $(0, \infty)$. Otherwise it is empty. All three sets are open.
:::

::: answer chk:pcpt-next
1. A point that is not an integer lies in two intervals, and an integer $m$ lies only in $(m - 1, m + 1)$. So the order is $1$.
:::

## Exercises

::: solution exr:pcpt-closed-subset
Let $\mathcal{U}$ be a cover of $F$ by sets open in $F$, and write each member as $U' \cap F$ with $U'$ open in $X$. The sets $U'$ and $X \setminus F$ form an open cover of $X$. Let $\mathcal{V}$ be a locally finite open refinement. A member of $\mathcal{V}$ that meets $F$ does not lie in $X \setminus F$, so it lies in some $U'$. The sets $V \cap F$ with $V \in \mathcal{V}$ are open in $F$, cover $F$, lie in members of $\mathcal{U}$ and form a locally finite family in $F$.

The space $[0, \omega_1]$ is compact (answer to @chk:pcpt-opening, question 3), so it is paracompact. The set $[0, \omega_1) = [0, \omega_1] \setminus \{ \omega_1 \}$ is open, and it is not paracompact by @prop:pcpt-omega-one. So an open subspace of a paracompact space need not be paracompact.
:::

::: solution exr:pcpt-discrete-family
In a discrete family each point has a neighbourhood that meets at most one member, so the family is locally finite. In a locally finite family each point has a neighbourhood that meets finitely many members, so the point lies in finitely many members. The intervals $(\tfrac{1}{n+1}, \tfrac1n)$ are pairwise disjoint, so each point lies in at most one. Each neighbourhood $(-\delta, \delta)$ of $0$ contains all the intervals with $\tfrac1n < \delta$, so the family is not locally finite at $0$.
:::

::: solution exr:pcpt-two-sets
The simplices are $\{ U \}$, $\{ V \}$ and $\{ U, V \}$, so the nerve is one edge. Its space is the set of pairs $(t_U, t_V)$ with $t_U, t_V \ge 0$ and $t_U + t_V = 1$, and $t \mapsto t_V$ identifies it with $[0, 1]$. The canonical map is $x \mapsto (\varphi_U(x), \varphi_V(x)) = (1 - \varphi_V(x), \varphi_V(x))$, which becomes $\varphi_V$.

If $U \cap V = \emptyset$, the nerve has two vertices and no edge. On $U$ we have $\varphi_V = 0$, since $\operatorname{supp} \varphi_V \subseteq V$, so $\varphi_U = 1$. The canonical map sends $U$ to the vertex $U$ and $V$ to the vertex $V$, and $|N(\mathcal{U})|$ is a two point space.
:::

::: solution exr:pcpt-bary-interval
First, each set $I = (c, d) \cap [0, 1]$ with $d - c \le \tfrac14$ lies in a member of $\mathcal{U}$. If $d \le \tfrac12$, then $I \subseteq [0, \tfrac12)$. If $c \ge \tfrac12$, then $I \subseteq (\tfrac12, 1]$. Otherwise $c < \tfrac12 < d$, so $c \ge d - \tfrac14 > \tfrac14$ and $d \le c + \tfrac14 < \tfrac34$, and $I \subseteq (\tfrac14, \tfrac34)$.

Barycentric: a point of $(\tfrac{k}{8}, \tfrac{k+1}{8})$ lies in the members with $j = k$ and $j = k + 1$, so its star is $(\tfrac{k-1}{8}, \tfrac{k+2}{8}) \cap [0, 1]$. For $k = 0, 1, 2$ this lies in $[0, \tfrac12)$, for $k = 3, 4$ in $(\tfrac14, \tfrac34)$, and for $k = 5, 6, 7$ in $(\tfrac12, 1]$. The star of the point $\tfrac{k}{8}$ is the member with $j = k$, which is smaller.

Not a star refinement: the members that meet $V = (\tfrac28, \tfrac48)$ have $j = 2, 3, 4$, so $\operatorname{St}(V, \mathcal{V}) = (\tfrac18, \tfrac58)$. This set lies in no member of $\mathcal{U}$.

Star refinement: let $\mathcal{W}$ be the cover by the sets $(\tfrac{j-1}{16}, \tfrac{j+1}{16}) \cap [0, 1]$ for $j = 0, \ldots, 16$. The star of the member $j$ is $(\tfrac{j-2}{16}, \tfrac{j+2}{16}) \cap [0, 1]$, of length at most $\tfrac14$, so it lies in a member of $\mathcal{U}$ by the first paragraph.
:::

::: solution exr:pcpt-sigma-compact
Let $X = \bigcup_n C_n$ with $C_n$ compact. Each compact set in a locally compact Hausdorff space has an open neighbourhood with compact closure. Put $K_1 = C_1$, and let $K_{n+1}$ be the closure of such a neighbourhood of $K_n \cup C_{n+1}$. Then $K_n \subseteq \operatorname{int} K_{n+1}$ and $\bigcup K_n = X$. Put $K_0 = K_{-1} = \emptyset$.

Let $\mathcal{U}$ be an open cover. For $n \ge 1$, the compact set $K_n \setminus \operatorname{int} K_{n-1}$ lies in the open set $O_n = \operatorname{int} K_{n+1} \setminus K_{n-2}$. Cover it by finitely many sets $U \cap O_n$ with $U \in \mathcal{U}$. All these sets together form an open refinement $\mathcal{V}$. It covers $X$: if $n$ is least with $x \in K_n$, then $x \in K_n \setminus \operatorname{int} K_{n-1}$. Each member of stage $n$ has its closure in the compact set $K_{n+1}$. A point $x$ lies in some $\operatorname{int} K_m$, and a member of stage $n \ge m + 2$ misses $K_{n-2} \supseteq K_m$. So $\operatorname{int} K_m$ meets only the finitely many members of the stages $n \le m + 1$, and $\mathcal{V}$ is locally finite. Mathlib has this as the instance `paracompact_of_locallyCompact_sigmaCompact`.
:::

::: solution exr:pcpt-sorgenfrey-disjoint
Let $\mathcal{U}$ be an open cover of $\mathbb{R}_{\ell}$. The intervals $[a, b)$ that lie in a member of $\mathcal{U}$ form an open cover. Since $\mathbb{R}_{\ell}$ is Lindelöf, countably many of them, $C_1, C_2, \ldots$, cover it. Put $D_n = C_n \setminus (C_1 \cup \dots \cup C_{n-1})$. Each $C_i$ is closed, since its complement $(-\infty, a) \cup [b, \infty)$ is open, so $D_n$ is open. The sets $D_n$ are pairwise disjoint, $D_n \subseteq C_n$, and a point lies in $D_n$ for the least $n$ with $x \in C_n$. A point $x \in D_n$ has the neighbourhood $D_n$, which meets no other member. So the refinement is locally finite, and $\mathbb{R}_{\ell}$ is paracompact.
:::

::: solution exr:pcpt-star-of-star
Choose $V_0 \in \mathcal{V}$ with $\operatorname{St}(W, \mathcal{W}) \subseteq V_0$. Let $W''$ be a member that meets $\operatorname{St}(W, \mathcal{W})$. Then $W''$ meets some $W' \in \mathcal{W}$ that meets $W$, so $W' \ne \emptyset$ and $W' \subseteq V_0$. Choose $V' \in \mathcal{V}$ with $\operatorname{St}(W', \mathcal{W}) \subseteq V'$. Then $W'' \subseteq V'$, and $V'$ meets $V_0$ in the nonempty set $W'$. So $W'' \subseteq \operatorname{St}(V_0, \mathcal{V})$, which lies in a member of $\mathcal{U}$.
:::

::: solution exr:pcpt-star-finite
A simplex that contains the vertex $s$ is a set of indices $t$ with $U_t \cap U_s \ne \emptyset$. In a star-finite cover there are finitely many such $t$, so finitely many such simplices.

In the discrete space $\mathbb{N}$, the neighbourhood $\{ n \}$ of $n$ meets only the members $\mathbb{N}$ and $\{ n \}$. So the cover is locally finite. The member $\mathbb{N}$ meets each $\{ n \}$, so $\{ \mathbb{N}, \{ n \} \}$ is an edge for each $n$, and the vertex $\mathbb{N}$ lies in infinitely many edges.
:::

::: solution exr:pcpt-two-partitions
The sets $U_s \times [0, 1]$ form an open cover of $X \times [0, 1]$ by nonempty sets with the same nerve $N(\mathcal{U})$. Put $\chi_s(x, \lambda) = (1 - \lambda) \varphi_s(x) + \lambda \psi_s(x)$. These functions are continuous with values in $[0, 1]$, and their sum is $1$. The support of $\chi_s$ lies in $(\operatorname{supp} \varphi_s \cup \operatorname{supp} \psi_s) \times [0, 1] \subseteq U_s \times [0, 1]$. These sets form a locally finite family, since a neighbourhood $N$ of $x$ that meets finitely many supports of each family gives the neighbourhood $N \times [0, 1]$. So $(\chi_s)$ is a partition of unity dominated by the cover, its canonical map is $H$, and @thm:pcpt-nerve-map shows that $H$ is continuous into $|N(\mathcal{U})|_w$. It is a homotopy from $\varphi$ to $\psi$.
:::

::: solution exr:pcpt-sigma-compact-regular
Let $X = \bigcup_n K_n$ with $K_n$ compact, and let $\mathcal{U}$ be an open cover. Finitely many members cover each $K_n$, and the union of these countably many finite families is a countable subcover. So $X$ is Lindelöf, and by @thm:pcpt-michael a regular Lindelöf space is paracompact, as Section 2.5 notes. The rationals $\mathbb{Q}$ are a countable union of points and a metric space, so they are regular. No neighbourhood of $0$ has a compact closure, since $[-\delta, \delta] \cap \mathbb{Q}$ contains a sequence that tends to an irrational number.
:::

::: solution exr:pcpt-selection-line
1. For $V = (c, \infty)$, the set $\{ x : \Phi(x) \cap V \ne \emptyset \}$ is $\{ b > c \}$, which is open since $b$ is lower semicontinuous. For $V = (-\infty, d)$ it is $\{ a < d \}$, which is open since $a$ is upper semicontinuous. For $V = (c, d)$ it is the intersection of these two sets, and a general open $V$ is a union of intervals.
2. For each $x$ choose $y_x \in [a(x), b(x)]$ and put $W_x = \{ z : a(z) < y_x + \varepsilon, \ b(z) > y_x - \varepsilon \}$, an open set that contains $x$. Take a partition of unity $(\varphi_x)$ dominated by $(W_x)$ (@thm:metz-partition), and put $f = \sum_x \varphi_x y_x$. The sum is locally finite, so $f$ is continuous. At $z$, the value $f(z)$ is a convex combination of the $y_x$ with $z \in W_x$, and each of them lies in $(a(z) - \varepsilon, b(z) + \varepsilon)$. So $f(z)$ does too.
3. Let $f_1$ come from step 2 with $\varepsilon = \tfrac12$. Given $f_n$ with $a - 2^{-n} < f_n < b + 2^{-n}$, put $a_n = \max(a, f_n - 2^{-n})$ and $b_n = \min(b, f_n + 2^{-n})$. Then $a_n$ is upper semicontinuous, $b_n$ is lower semicontinuous, and $a_n \le b_n$ by the bounds on $f_n$. Step 2 with $\varepsilon = 2^{-n-1}$ gives $f_{n+1}$ with $a_n - 2^{-n-1} < f_{n+1} < b_n + 2^{-n-1}$. So $a - 2^{-n-1} < f_{n+1} < b + 2^{-n-1}$ and $|f_{n+1} - f_n| < 2^{-n} + 2^{-n-1}$. The sequence converges uniformly to a continuous $f$ with $a \le f \le b$.
:::

::: solution exr:pcpt-torus-nerve
`Nerve(TorusSquares(4, 2))` returns $16$ vertices, $64$ edges, $64$ triangles and $16$ tetrahedra, and `Homology` returns $\mathbb{Z}$, $\mathbb{Z}^2$, $\mathbb{Z}$, $0$. The test `TestTorusSquares` checks both.

By hand: on each axis the arcs $(i, i + 2)$ of $\mathbb{R} / 4 \mathbb{Z}$ meet only for neighbours $i, i + 1$, in the arc $(i + 1, i + 2)$, and no three meet. So a set of squares is a simplex exactly when it lies in a block $\{ i, i + 1 \} \times \{ j, j + 1 \}$. There are $16$ blocks with $4$ squares each. The edges are the $16$ horizontal, $16$ vertical and $2 \cdot 16$ diagonal pairs. A set of three squares of a block determines the block, so there are $4 \cdot 16$ triangles and $16$ tetrahedra. The Euler characteristic is $16 - 64 + 64 - 16 = 0$, as for the torus.

Each nonempty intersection is an open rectangle, which is contractible. So the nerve theorem [@hatcher2002, Corollary 4G.3] says that the space of the nerve is homotopy equivalent to the torus, and the homology agrees. The cover by the $9$ squares of `TorusSquares(3, 2)` gives $9$, $36$, $36$, $9$ simplices and the same homology.
:::

::: solution exr:pcpt-collectionwise
Let $X$ be paracompact and Hausdorff. It is normal by @thm:metz-paracompact-normal, so it is $T_1$ and regular. Let $(F_s)$ be a discrete family of closed sets. Each $x$ has an open neighbourhood $O_x$ that meets at most one $F_s$, and by regularity an open $W_x \ni x$ with $\overline{W_x} \subseteq O_x$. Let $\mathcal{V}$ be a locally finite open refinement of $\{ W_x \}$. Each $\overline{V}$ with $V \in \mathcal{V}$ meets at most one $F_s$. Put
$$ U_s = X \setminus \bigcup \{ \overline{V} : V \in \mathcal{V}, \ \overline{V} \cap F_s = \emptyset \} . $$
The closures form a locally finite family of closed sets, so the union is closed by @lem:metz-closure-union, and $U_s$ is open. A point of $F_s$ lies in no $\overline{V}$ that misses $F_s$, so $F_s \subseteq U_s$. Let $s \ne t$ and $x \in X$, and choose $V \in \mathcal{V}$ with $x \in V$. The set $\overline{V}$ misses $F_s$ or $F_t$, say $F_t$. Then $x \notin U_t$. So $U_s \cap U_t = \emptyset$.
:::

::: solution exr:pcpt-long-line
The fact. Let $p_1 < p_2 < \cdots$ in $L$, with $p_n = (\alpha_n, s_n)$. If the $\alpha_n$ are constant from some $n$ on, equal to $\alpha$, the $s_n$ increase to some $s \le 1$, and the least upper bound is $(\alpha, s)$ if $s < 1$ and $(\alpha + 1, 0)$ if $s = 1$. Otherwise $\lambda = \sup \alpha_n$ is a countable limit ordinal, and the bound is $(\lambda, 0)$. In each case every interval $(c, p]$ below the bound $p$ contains all $p_n$ from some $n$ on, so $p_n \to p$.

1. First, for each $\varepsilon > 0$ there is $q$ with $|f(p) - f(p')| \le \varepsilon$ for all $p, p' \ge q$. If not, choose $p_1 < p'_1 < p_2 < p'_2 < \cdots$ with $|f(p_k) - f(p'_k)| > \varepsilon$, each pair above the one before. The sequence has a least upper bound $s$, and $p_k \to s$ and $p'_k \to s$. Then $f(p_k) - f(p'_k) \to 0$, a contradiction. Take such $q_n$ for $\varepsilon = \tfrac1n$, and let $q$ be the least upper bound of $q_1, \max(q_1, q_2), \ldots$. Then $|f(p) - f(p')| \le \tfrac1n$ for all $n$ and all $p, p' \ge q$, so $f$ is constant there.
2. For $b \in L$, part 1 applied to $p \mapsto d(g(p), g(b))$ gives $s_b$ and $c_b$ with $d(g(p), g(b)) = c_b$ for all $p \ge s_b$. Choose $a_1$, and $a_{n+1} > \max(a_n, s_{a_n})$. Let $a$ be the least upper bound of the $a_n$. For $p \ge a$ and each $n$ we have $p > s_{a_n}$, so $d(g(p), g(a_n)) = c_{a_n} = d(g(a), g(a_n))$. Since $a_n \to a$, the right side tends to $0$, so $d(g(p), g(a)) = 0$. Thus $g$ is constant on $\{ p : p \ge a \}$, and it is not injective.

Chapter 3 proves part 1 for $[0, \omega_1)$ in another way.
:::

::: solution exr:pcpt-dowker
The space $X$ is homeomorphic to the closed set $X \times \{ 0 \}$, and a closed subspace of a normal space is normal.

Let $F_1 \supseteq F_2 \supseteq \cdots$ be closed with empty intersection. The sets $W_i = (X \setminus F_i) \times [0, \tfrac1i)$ are open in $X \times [0, 1]$. Let $A$ be the complement of their union and $B = X \times \{ 0 \}$. A point $(x, 0)$ lies in $A$ only if $x \in F_i$ for all $i$, so $A \cap B = \emptyset$. By normality choose disjoint open sets $U \supseteq A$ and $V \supseteq B$, and put $G_i = \{ x : (x, \tfrac1i) \in U \}$, an open set. If $x \in F_i$, then $x \in F_j$ for $j \le i$, and $\tfrac1i \ge \tfrac1j$ for $j \ge i$, so $(x, \tfrac1i)$ lies in no $W_j$. Thus $(x, \tfrac1i) \in A \subseteq U$, and $F_i \subseteq G_i$. For $x \in X$, the open set $V$ contains $(x, 0)$, so it contains $N \times [0, \delta)$ for a neighbourhood $N$ of $x$ and some $\delta > 0$. For $\tfrac1j < \delta$ the set $N$ misses $G_j$, so $x \notin \overline{G_j}$. Hence $\bigcap \overline{G_j} = \emptyset$. Replace $G_n$ by $G_1 \cap \dots \cap G_n$, so that the sequence decreases.

Now let $V_1, V_2, \ldots$ be an open cover. The closed sets $F_n = X \setminus (V_1 \cup \dots \cup V_n)$ decrease and have empty intersection. Take $G_n$ as above, put $F_0 = G_0 = X$, and let $W_n = V_n \cap G_{n-1}$. If $n$ is least with $x \in V_n$, then $x \in F_{n-1} \subseteq G_{n-1}$, so $x \in W_n$. A point $x$ lies outside some $\overline{G_m}$, and the open set $X \setminus \overline{G_m}$ misses $W_n$ for all $n > m$. So $(W_n)$ is a locally finite open refinement. Dowker proves the converse too [@dowker1951, Theorem 4].
:::

::: solution exr:pcpt-closed-lean
The lemma `IsClosed.isClosedEmbedding_subtypeVal` says that the inclusion of a closed set is a closed embedding, and `Topology.IsClosedEmbedding.paracompactSpace` moves paracompactness back along a closed embedding. We have not run this proof.

```lean
import Mathlib

example {X : Type*} [TopologicalSpace X] [ParacompactSpace X] (s : Set X)
    (hs : IsClosed s) : ParacompactSpace s :=
  hs.isClosedEmbedding_subtypeVal.paracompactSpace
```
:::
