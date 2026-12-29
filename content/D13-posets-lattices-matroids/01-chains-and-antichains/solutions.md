---
title: Solutions
---

## Check yourself

::: answer chk:dlw-opening

1. One answer is $\{1, 3, 9\}$, $\{2, 4, 8\}$, $\{5, 10\}$, $\{6\}$, $\{7\}$. Each set is a chain, since $1 \mid 3 \mid 9$, $2 \mid 4 \mid 8$ and $5 \mid 10$.
2. One answer is $\{5, 6, 7, 8, 9\}$. No number of this set divides another, since the least multiple of each number after the number itself is at least $10$.
3. No two of the numbers $7, 8, \dots, 12$ divide each other, since $2 \cdot 7 > 12$. A chain contains at most one of them, so a chain cover needs at least six chains. The chain $1, 2, 4, 8$ has four elements, and an antichain contains at most one of them, so an antichain cover needs at least four antichains.
:::

::: answer chk:dlw-width

1. Let the chain be $x < y < z$, and let $p$ and $q$ be the two points. Then $w(P) = 3$ and $h(P) = 3$. The antichain $\{x, p, q\}$ shows $w(P) \ge 3$, and the cover $\{x, y, z\}$, $\{p\}$, $\{q\}$ shows $w(P) \le 3$. The chain $\{x, y, z\}$ shows $h(P) \ge 3$, and the antichain cover $\{x, p, q\}$, $\{y\}$, $\{z\}$ shows $h(P) \le 3$.
2. By @prop:dlw-easy, $w(P) \le 6$. The cover gives no lower bound.
3. The rule gives $\{1, 5, 10\}$, then $\{2, 4, 8\}$, then $\{3, 6\}$, then $\{7\}$ and $\{9\}$. The number $1$ stays only in the first chain. The result is a chain partition with five members.
:::

::: answer chk:dlw-mirsky

1. The levels are $\{1\}$, $\{2, 3\}$, $\{4, 6\}$ and $\{12\}$. For example, $h(6) = 3$ by the chain $1, 2, 6$, and no chain with four elements ends at $6$.
2. For a chain $x_1 < x_2 < \dots < x_n$, the level $L_k$ is $\{x_k\}$, so there are $n$ levels with one element each. For an antichain, each element has the height $1$, so there is one level, and it contains all $n$ elements.
3. With $rs$ elements the statement fails. Take the disjoint union of $s$ chains with $r$ elements each. A chain lies in one of the $s$ chains, so it has at most $r$ elements. An antichain meets each of the $s$ chains at most once, so it has at most $s$ elements.
:::

::: answer chk:dlw-dilworth

1. The antichain $\{b_2, c_1, a\}$. The chains of the cover are $C_1 = \{b_1, b_2, b_3\}$, $C_2 = \{c_1, c_2\}$ and $\{a\}$.
2. The chains $C_1, \dots, C_{w'}$ are disjoint and cover $P'$, and an antichain meets each chain at most once. An antichain with $w'$ elements puts its $w'$ elements into $w'$ chains, at most one into each. So each chain receives exactly one element.
3. The chains $\{1, 2, 4, 12\}$ and $\{3, 6\}$ cover the divisors of $12$. The set $\{4, 6\}$ is an antichain with two elements. So the width is $2$.
:::

::: answer chk:dlw-sequences

1. The height is $2$, for example by the increasing subsequence $4, 8$. No increasing subsequence has three terms, since each of the two blocks $4, 3, 2, 1$ and $8, 7, 6, 5$ decreases. The width is $4$, by $4, 3, 2, 1$. A decreasing subsequence has at most one term from each of the four pairs $\{4, 8\}$, $\{3, 7\}$, $\{2, 6\}$, $\{1, 5\}$, since in each pair the first term is the smaller one.
2. $[0, 2] < [4, 5]$ and $[1, 3] < [4, 5]$, since $2 < 4$ and $3 < 4$. The intervals $[0, 2]$ and $[1, 3]$ have the common points of $[1, 2]$, so they are incomparable.
3. A chain is a weakly increasing subsequence, $a_{i_1} \le a_{i_2} \le \dots \le a_{i_k}$. In an antichain, two indices $i < j$ have $a_i \not\le a_j$, that is, $a_i > a_j$. So an antichain is a strictly decreasing subsequence.
:::

::: answer chk:dlw-matchings

1. The split graph has an edge $x^- y^+$ for each pair $x < y$, so it has $\binom{4}{2} = 6$ edges. For the chain $1 < 2 < 3 < 4$, the edges $1^- 2^+$, $2^- 3^+$, $3^- 4^+$ form a matching. No matching has four edges, since $4^-$ and $1^+$ lie on no edge. So a largest matching has $3$ edges, and it gives $4 - 3 = 1$ chain, the whole chain.
2. The split graph has $2n$ vertices and no edges. Its largest matching is empty, and @prop:dlw-split gives a least chain cover with $n - 0 = n$ chains, one for each element.
3. The chains are $\{1, 3, 9\}$, $\{2, 6\}$, $\{4, 8\}$, $\{5, 10\}$ and $\{7\}$. There are $10 - 5 = 5$ chains, so this cover is least too.
:::

::: answer chk:dlw-maximum

1. The width is $2$, and the antichains with two elements are $\{2, 3\}$, $\{3, 4\}$ and $\{4, 6\}$. In the order $\preceq$ they form the chain $\{2, 3\} \preceq \{3, 4\} \preceq \{4, 6\}$. For example, $\{2, 3\} \preceq \{3, 4\}$ since $2 \le 4$ and $3 \le 3$.
2. It is not a maximum antichain, since it has $4$ elements and the width is $5$. It is a maximal antichain. Each other number is comparable with one of its elements: $1$ divides all of them, $2$ divides $4, 6, 8, 10$, and $3$ divides $9$.
3. $A \cup B = \{4, 5, 6, 7, 8, 9, 10\}$. The numbers $4$ and $5$ lie below $8$ and $10$, so $\operatorname{Max}(A \cup B) = \{6, 7, 8, 9, 10\} = A$. The numbers $8$ and $10$ lie above $4$ and $5$, so $\operatorname{Min}(A \cup B) = \{4, 5, 6, 7, 9\} = B$. So $B \preceq A$.
:::

::: answer chk:dlw-families

1. The comparability graph of a chain with $n$ elements is the complete graph $K_n$. The comparability graph of an antichain with $n$ elements has $n$ vertices and no edges.
2. The width is $2$, so $d_1 = 2$. Two antichains contain at most two elements of each chain, so $d_2 \le 4$, and the two lowest levels give $d_2 = 4$. The bound @eq:dlw-gk-bound for the two chains is $1 + 1 = 2$ for $k = 1$ and $2 + 2 = 4$ for $k = 2$. So the partition is $1$-saturated and $2$-saturated.
3. The graph has the vertices $1, 2, 3, 4, 6, 12$. Of the $15$ pairs, only $\{2, 3\}$, $\{3, 4\}$ and $\{4, 6\}$ are not edges, so the graph has $12$ edges. The chain $1, 2, 4, 12$ is a clique with four vertices. The levels $\{1\}$, $\{2, 3\}$, $\{4, 6\}$, $\{12\}$ are antichains, that is, sets with no edges, so they give a proper coloring with four colors.
:::

## Exercises

::: solution exr:dlw-divisors-36
The divisors are $1, 2, 3, 4, 6, 9, 12, 18, 36$. Write each as $2^i 3^j$ with $0 \le i, j \le 2$. Then $2^i 3^j$ divides $2^{i'} 3^{j'}$ exactly when $i \le i'$ and $j \le j'$.

The width is $3$. The set $\{4, 6, 9\}$ is an antichain, and the chains $\{1, 2, 4, 12, 36\}$, $\{3, 6, 18\}$, $\{9\}$ form a chain partition. By @prop:dlw-easy, no antichain has more than three elements.

The height is $5$. The chain $1, 2, 4, 12, 36$ has five elements. Along a chain, the number $i + j$ grows by at least $1$ at each step, and it lies between $0$ and $4$, so a chain has at most five elements. The levels are the sets with $i + j = 0, 1, 2, 3, 4$:
$$ \{1\}, \quad \{2, 3\}, \quad \{4, 6, 9\}, \quad \{12, 18\}, \quad \{36\} . $$
:::

::: solution exr:dlw-subsets-three
The width is $3$, and the height is $4$. The three sets $\{1\}$, $\{2\}$, $\{3\}$ form an antichain. The three chains
$$ \emptyset \subset \{1\} \subset \{1, 2\} \subset \{1, 2, 3\}, \qquad \{2\} \subset \{2, 3\}, \qquad \{3\} \subset \{1, 3\} $$
cover $B_3$, so $w(B_3) \le 3$ by @prop:dlw-easy. The first chain has four elements. Along a chain the sizes of the sets increase strictly, and they lie between $0$ and $3$, so no chain has more than four elements.
:::

::: solution exr:dlw-ten-elements
Apply @cor:dlw-chain-or-antichain with $r = s = 3$. A poset with $10 = 3 \cdot 3 + 1$ elements has a chain with four elements or an antichain with four elements.

Let $P$ be the disjoint union of three chains with three elements each, so $\lvert P \rvert = 9$. Elements of different chains are incomparable, so a chain of $P$ lies in one of the three chains and has at most three elements. An antichain meets each of the three chains at most once, so it has at most three elements.
:::

::: solution exr:dlw-minimal
Let $P$ be finite. First we show that an element $x$ covers no element exactly when $x$ is minimal. If $x$ is minimal, then no $z < x$ exists, so $x$ covers no element. If $x$ is not minimal, the set $\{z : z < x\}$ is finite and nonempty. Let $z$ be a maximal element of this set. Then no $u$ has $z < u < x$, so $x$ covers $z$.

The minimal elements form an antichain: if $x < y$ for two minimal elements, then $y$ is not minimal. In the same way, $x$ is covered by no element exactly when $x$ is maximal, and two maximal elements $x < y$ are impossible, since $x$ is not maximal. So the answer to the second question is yes.
:::

::: solution exr:dlw-two-level-partitions
In the order turned upside down, the level of $x$ is the largest number of elements of a chain with the least element $x$. The levels are
$$ \{6, 7, 8, 9, 10\}, \quad \{3, 4, 5\}, \quad \{2\}, \quad \{1\} . $$
For example, the chain $1, 2, 4, 8$ starts at $1$, and the chains $3, 6$ and $4, 8$ start at $3$ and $4$. This partition differs from @eq:dlw-four-antichains: for example, $2$ and $3$ lie in one level there and in different levels here.

Let $P$ be a finite poset, and let $P^{\mathrm{op}}$ be $P$ with the order turned upside down. A set is a chain of $P^{\mathrm{op}}$ exactly when it is a chain of $P$, so $h(P^{\mathrm{op}}) = h(P)$. By @thm:dlw-mirsky for $P$ and for $P^{\mathrm{op}}$, both partitions have $h(P)$ members. An antichain of $P^{\mathrm{op}}$ is an antichain of $P$, so both are antichain partitions of $P$.
:::

::: solution exr:dlw-one-to-2n
*An antichain with $n$ elements.* Let $n + 1 \le a < b \le 2n$. If $a$ divides $b$, then $b \ge 2a \ge 2n + 2$, which is impossible. So $\{n + 1, \dots, 2n\}$ is an antichain with $n$ elements.

*A cover with $n$ chains.* Each number $x$ with $1 \le x \le 2n$ is $2^k m$ for one $k \ge 0$ and one odd $m$, and $m \le x \le 2n$. The numbers $m, 2m, 4m, \dots$ up to $2n$ form a chain. There are $n$ odd numbers $m \le 2n$, so these $n$ chains cover the poset. By @prop:dlw-easy the width is $n$.
:::

::: solution exr:dlw-infinite-width
For $k = 1, 2, 3, \dots$, let $A_k$ be a set with $k$ elements, and let the sets $A_k$ be disjoint. Let $P$ be their union, with $x < y$ when $x \in A_j$ and $y \in A_k$ with $j < k$. This relation is transitive, so $P$ is a poset.

Two elements of different sets $A_j$ and $A_k$ are comparable. So an antichain lies in one set $A_k$, and it is finite. A chain meets each $A_k$ at most once. So $m$ chains contain at most $m$ elements of $A_{m+1}$, and they do not cover $A_{m+1}$, which has $m + 1$ elements. So no finite family of chains covers $P$.

*The countable poset.* If $P$ is finite, @thm:dlw-dilworth gives the claim. Otherwise write $P = \{p_1, p_2, \dots\}$. For each $n$, the finite poset $\{p_1, \dots, p_n\}$ has a chain cover with at most $w$ chains, by @thm:dlw-dilworth. So there is a map $f_n$ from $\{p_1, \dots, p_n\}$ to $\{1, \dots, w\}$ such that any two elements with the same value are comparable.

Some value $c_1$ is equal to $f_n(p_1)$ for infinitely many $n$. Among these $n$, some value $c_2$ is equal to $f_n(p_2)$ for infinitely many $n$. Continue in this way. Then for each $k$, infinitely many $n$ have $f_n(p_l) = c_l$ for all $l \le k$. Put $f(p_k) = c_k$. Let $i < j$ with $c_i = c_j$. Some $n \ge j$ has $f_n(p_i) = c_i$ and $f_n(p_j) = c_j$, so $p_i$ and $p_j$ are comparable. So the sets $\{x : f(x) = c\}$ for $c = 1, \dots, w$ are at most $w$ chains, and they cover $P$.
:::

::: solution exr:dlw-product
*Width.* For fixed $i$, the pairs $(i, 1), \dots, (i, b)$ form a chain, so the $a$ rows give a cover with $a$ chains. The $b$ columns give a cover with $b$ chains. So $w \le \min(a, b)$ by @prop:dlw-easy. Put $m = \min(a, b)$. The pairs $(i, m + 1 - i)$ for $i = 1, \dots, m$ have $i \le a$ and $m + 1 - i \le b$. Two different pairs with the same sum $i + j$ are incomparable: if $i \le i'$ and $j \le j'$ and $i + j = i' + j'$, then $i = i'$ and $j = j'$. So these $m$ pairs form an antichain, and $w = m$.

*Height.* The pairs $(1, 1), (1, 2), \dots, (1, b), (2, b), \dots, (a, b)$ form a chain with $b + a - 1$ elements. Along a chain, the sum $i + j$ grows by at least $1$ at each step, and it lies between $2$ and $a + b$. So a chain has at most $a + b - 1$ elements.
:::

::: solution exr:dlw-hall
Use the poset on $V = X \cup Y$ with $x < y$ when $x \in X$, $y \in Y$ and $xy$ is an edge, as in @prop:dlw-konig.

*The width is $\lvert Y \rvert$.* No two elements of $Y$ are comparable, so $Y$ is an antichain, and $w \ge \lvert Y \rvert$. Let $A$ be an antichain, and put $S = A \cap X$. An element of $A \cap Y$ is not above an element of $S$, so it does not lie in $N(S)$. So $A \cap Y \subseteq Y \setminus N(S)$, and
$$ \lvert A \rvert \le \lvert S \rvert + \lvert Y \rvert - \lvert N(S) \rvert \le \lvert Y \rvert $$
by the condition $\lvert N(S) \rvert \ge \lvert S \rvert$.

*The matching.* By @thm:dlw-dilworth and @prop:dlw-partition, $V$ has a chain partition with $\lvert Y \rvert$ chains. As in the proof of @prop:dlw-konig, each chain is one vertex or the two ends of an edge. A partition of $\lvert X \rvert + \lvert Y \rvert$ elements into $\lvert Y \rvert$ such chains has exactly $\lvert X \rvert$ chains with two elements. These $\lvert X \rvert$ edges are disjoint, and each has one end in $X$. So they form a matching that covers $X$, which is the statement of @thm:hall.
:::

::: solution exr:dlw-two-chains
Let the chains be $c_1 < \dots < c_a$ and $d_1 < \dots < d_b$, with no relation between them. An antichain meets each chain at most once, and each pair $\{c_i, d_j\}$ is an antichain. So the width is $2$, and the maximum antichains are the $ab$ sets $\{c_i, d_j\}$.

By the definition of $\preceq$, $\{c_i, d_j\} \preceq \{c_{i'}, d_{j'}\}$ holds when $c_i$ and $d_j$ lie below or at some element of the second set. The element $c_i$ lies below no $d$, so this needs $c_i \le c_{i'}$, and in the same way $d_j \le d_{j'}$. So the condition is $i \le i'$ and $j \le j'$. The map $\{c_i, d_j\} \mapsto (i, j)$ is an isomorphism from $\mathfrak{A}(P)$ to the product of the chains $1 < \dots < a$ and $1 < \dots < b$.
:::

::: solution exr:dlw-hundred
The program finds $50$ chains and the height $7$, and its antichain is $\{51, 52, \dots, 100\}$. The first chains are $1, 2, 4, \dots, 64$ and $3, 6, 12, 24, 48, 96$.

By @exr:dlw-one-to-2n with $n = 50$, the width is $50$, and the antichain $\{51, \dots, 100\}$ is the one of that exercise. For the height, the chain $1, 2, 4, 8, 16, 32, 64$ has seven elements. In a chain $x_1 < x_2 < \dots < x_k$ each element is at least twice the one before, so $x_k \ge 2^{k-1}$. With $x_k \le 100 < 128 = 2^7$ this gives $k \le 7$.
:::

::: solution exr:dlw-finite-height
For $x \in P$, the chains with the greatest element $x$ have at most $h$ elements, so their sizes have a largest value $h(x)$, with $1 \le h(x) \le h$. Put $L_k = \{x : h(x) = k\}$ for $k = 1, \dots, h$. The first paragraph of the proof of @thm:dlw-mirsky shows that $x < y$ gives $h(x) < h(y)$. So each $L_k$ is an antichain, and $P = L_1 \cup \dots \cup L_h$. Some of the sets $L_k$ may be empty, and an empty set is an antichain.

The proof of @thm:dlw-mirsky uses the finiteness of $P$ only to know that the chains below $x$ have a largest size. Here the bound $h$ gives this directly. The proof that each level is nonempty used a longest chain, which need not exist here, but the exercise does not ask for it.
:::

::: solution exr:dlw-six
Let $P$ have the elements $a, b, c, d, e, f$ and the cover relations $a \lessdot b \lessdot d \lessdot e$, $b \lessdot f$ and $c \lessdot d$.

The chains $\{a, b, f\}$ and $\{c, d, e\}$ cover $P$, and $c$ and $f$ are incomparable, so $w(P) = 2$. The element $c$ is comparable only with $d$ and $e$, and $f$ only with $a$ and $b$. So a chain that contains $c$ lies in $\{c, d, e\}$, a chain that contains $f$ lies in $\{a, b, f\}$, and each other chain lies in $\{a, b, d, e\}$. So $h(P) = 4$, and $\{a, b, d, e\}$ is the only longest chain.

A cover that contains this chain must cover $c$ and $f$ with other chains. They are incomparable, so they need two more chains, and the cover has at least three members. So no least chain cover contains a longest chain.

*Four or fewer elements.* Let $1 \le \lvert P \rvert \le 4$, and let $C$ be a longest chain. We find a least chain cover that contains a longest chain.

1. If $h(P) = 1$, then $P$ is an antichain, and the singletons form a least cover. Each singleton is a longest chain.
2. If $P \setminus C$ is empty, then the chain $C$ is a least cover by itself. If $P \setminus C = \{y\}$, then $P$ is not a chain, so $w(P) \ge 2$, and $C$ and $\{y\}$ form a least cover.
3. Otherwise $h(P) \ge 2$ and $\lvert P \setminus C \rvert \ge 2$, so $\lvert P \rvert = 4$ and $h(P) = 2$. Then $w(P) \ne 1$ and $w(P) \ne 4$, since $P$ is neither a chain nor an antichain. If $w(P) = 3$, then $C$ and the two other singletons form a least cover. If $w(P) = 2$, then $P$ has a chain partition with two chains, by @thm:dlw-dilworth. Each chain has at most $h(P) = 2$ elements, and together they have four, so both have two elements, and both are longest chains.
:::

::: solution exr:dlw-not-a-grid
1. Let $C_1, \dots, C_b$ be a chain partition. Each $C_i$ has at most $a$ elements, and $\lvert C_1 \rvert + \dots + \lvert C_b \rvert = ab$. So each $C_i$ has exactly $a$ elements. The same count, with the bound $b$ on the size of an antichain, settles antichain partitions with $a$ members.
2. By @thm:dlw-mirsky and part 1, the levels $L_1$ and $L_2$ have two elements each. Let $L_1 = \{p, q\}$, the minimal elements, and $L_2 = \{r, s\}$. Each of $r$ and $s$ is above some minimal element. Each of $p$ and $q$ is below some element of $L_2$: otherwise, say, $\{p, r, s\}$ is an antichain with three elements. So the relations form a bipartite graph between $\{p, q\}$ and $\{r, s\}$ with no isolated vertex.

    Such a graph has two, three or four edges. With two edges it is a perfect matching, and $P$ is the disjoint union of two chains with two elements. With three edges it is a path, and $P$ is the poset $N$ with $p < r$, $q < r$, $q < s$. With four edges each minimal element is below each maximal one, and $P$ is the bowtie. Each of the three posets has width $2$ and height $2$, and up to isomorphism these are all. The posets $N$ and the bowtie are not disjoint unions of two chains, since their comparability graphs are connected.
:::

::: solution exr:dlw-square-free
1. Let $n = p_1 \cdots p_k$. Send a divisor $d$ to the set $\{i : p_i \mid d\}$. Since $n$ is square-free, each divisor is the product of the primes in its set, so the map is a bijection onto the subsets of $\{1, \dots, k\}$. Also $d \mid e$ exactly when the set of $d$ lies in the set of $e$. So the map is an isomorphism onto $B_k$.
2. By part 1 it is sufficient to work in $B_k$. The greatest maximum antichain is the level $\lceil k/2 \rceil$, by @cor:dlw-sperner. For the least maximum antichain $T'$, the same argument applies. Each automorphism of $B_k$ maps the least element of $\mathfrak{A}(B_k)$ to itself, so $T'$ is one level $j$ with $j = \lfloor k/2 \rfloor$ or $j = \lceil k/2 \rceil$. For $k$ odd, the level $\lfloor k/2 \rfloor$ is $\preceq$ the level $\lceil k/2 \rceil$, so $T'$ is the level $\lfloor k/2 \rfloor$. In the divisors, these are the divisors with $\lceil k/2 \rceil$ prime factors and the divisors with $\lfloor k/2 \rfloor$ prime factors, in this order.
3. For $k$ even, the least and the greatest maximum antichain are both the level $k/2$. Each maximum antichain $A$ has $T' \preceq A \preceq T'$, so $A = T'$ by antisymmetry. For $k$ odd, the levels $(k - 1)/2$ and $(k + 1)/2$ are different and have the same size $\binom{k}{(k-1)/2}$, so both are maximum antichains.
:::

::: solution exr:dlw-gallai-milgram
1. The paths with one vertex each form a path cover. There are finitely many path covers, so we can choose one, $\mathcal{P}$, for which $\lvert T(\mathcal{P}) \rvert$ is least. Then no path cover $\mathcal{P}'$ has $T(\mathcal{P}') \subsetneq T(\mathcal{P})$.
2. If $D$ has no vertex, the empty set works. If the set $T(\mathcal{P})$ is independent, it has one vertex on each path. Otherwise an arc joins two last vertices, and we name them so that it goes from $v_2$ to $v_1$. Suppose that $P_1$ is the single vertex $v_1$. Append $v_1$ to $P_2$ by the arc $v_2 v_1$, and drop $P_1$. The new path cover has the last vertices $T(\mathcal{P}) \setminus \{v_2\}$, which is a proper subset. This contradicts the choice of $\mathcal{P}$.
3. The path $P_1 - v_1$ ends at $v$, so $T(\mathcal{P}_0) = (T(\mathcal{P}) \setminus \{v_1\}) \cup \{v\}$. The vertex $v$ is not a last vertex of $\mathcal{P}$, and it differs from $v_2$, since they lie on different paths. Suppose that a path cover $\mathcal{P}''$ of $D - v_1$ has $T(\mathcal{P}'') \subsetneq T(\mathcal{P}_0)$. We make a path cover $\mathcal{P}'$ of $D$ with $T(\mathcal{P}') \subsetneq T(\mathcal{P})$, which is a contradiction.

    - If $v \in T(\mathcal{P}'')$, append $v_1$ to the path that ends at $v$, by the arc $v v_1$. Then $T(\mathcal{P}') = (T(\mathcal{P}'') \setminus \{v\}) \cup \{v_1\}$. Since $v$ lies in both sets, $T(\mathcal{P}'') \setminus \{v\}$ is a proper subset of $T(\mathcal{P}_0) \setminus \{v\} = T(\mathcal{P}) \setminus \{v_1\}$. So $T(\mathcal{P}') \subsetneq T(\mathcal{P})$.
    - If $v \notin T(\mathcal{P}'')$ and $v_2 \in T(\mathcal{P}'')$, append $v_1$ to the path that ends at $v_2$. Then $T(\mathcal{P}') = (T(\mathcal{P}'') \setminus \{v_2\}) \cup \{v_1\}$, which lies in $T(\mathcal{P}) \setminus \{v_2\}$.
    - If $v, v_2 \notin T(\mathcal{P}'')$, add the path $v_1$. Then $T(\mathcal{P}') = T(\mathcal{P}'') \cup \{v_1\}$, which lies in $T(\mathcal{P}) \setminus \{v_2\}$.

4. The graph $D - v_1$ has fewer vertices, so by the induction hypothesis it has an independent set $I$ with one vertex on each path of $\mathcal{P}_0$. The paths of $\mathcal{P}_0$ are the paths of $\mathcal{P}$, except that $P_1 - v_1$ replaces $P_1$, and $P_1 - v_1$ is not empty by step 2. So $I$ has one vertex on each path of $\mathcal{P}$. No arc of $D$ joins two vertices of $I$, since $I$ does not contain $v_1$.
5. In the directed graph of $P$, a path $x_1, x_2, \dots, x_k$ has $x_1 < x_2 < \dots < x_k$, so it is a chain. An independent set is a set of pairwise incomparable elements, so it is an antichain. By steps 1 to 4, $P$ has a chain partition $\mathcal{P}$ and an antichain with $\lvert \mathcal{P} \rvert$ elements. By @prop:dlw-easy, $w(P) = \lvert \mathcal{P} \rvert$, which is Dilworth's theorem.
:::

::: solution exr:dlw-lean-easy
If $\iota$ is empty, the cover condition forces $A$ to be empty. Otherwise choose for each $a \in A$ an index $f(a)$ with $a \in C_{f(a)}$. The map $f$ is injective on $A$: if $f(a) = f(b)$, then $a$ and $b$ lie in one chain, so they are comparable, and since $A$ is an antichain, $a = b$. This is the proof of @prop:dlw-easy.

```lean
import Mathlib

example {α ι : Type*} [PartialOrder α] [Fintype ι] (A : Finset α)
    (hA : IsAntichain (· ≤ ·) (A : Set α)) (C : ι → Set α)
    (hC : ∀ i, IsChain (· ≤ ·) (C i)) (hcover : ∀ a ∈ A, ∃ i, a ∈ C i) :
    A.card ≤ Fintype.card ι := by
  rcases isEmpty_or_nonempty ι with hι | hι
  · by_contra hlt
    rw [not_le] at hlt
    obtain ⟨a, ha⟩ := Finset.card_pos.mp (lt_of_le_of_lt (Nat.zero_le _) hlt)
    obtain ⟨i, _⟩ := hcover a ha
    exact hι.elim i
  · choose! f hf using hcover
    rw [← Finset.card_univ]
    apply Finset.card_le_card_of_injOn f (by intro a _; exact Finset.mem_univ _)
    intro a ha b hb hab
    by_contra hne
    have ha' : a ∈ C (f b) := hab ▸ hf a ha
    rcases (hC (f b)).total ha' (hf b hb) with h | h
    · exact hA ha hb hne h
    · exact hA hb ha (Ne.symm hne) h
```
:::
