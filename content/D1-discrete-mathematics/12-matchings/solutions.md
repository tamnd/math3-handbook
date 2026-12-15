---
title: Solutions
---

## Check yourself

::: answer chk:match-basics
1. For $P_5 = (v_1, \dots, v_5)$: $\{v_1 v_2, v_3 v_4\}$ is a matching and $\{v_2, v_4\}$ is a vertex cover, so $\nu = \beta = 2$. For $C_6$, three alternate edges form a perfect matching, and three alternate vertices form a cover, so $\nu = \beta = 3$.
2. $K_{3,3}$ has $3! = 6$ perfect matchings, and $K_6$ has $5 \cdot 3 \cdot 1 = 15$.
3. All edges of the star meet at the centre, so a matching has at most one edge, and the set that contains only the centre is a cover. So $\nu = \beta = 1$. In $K_3$ any two edges meet, so $\nu(K_3) = 1$. One vertex misses the opposite edge, and two vertices cover all three edges, so $\beta(K_3) = 2$.
:::

::: answer chk:match-hall
1. $S = \{x_1, x_2, x_4, x_5\}$ has $N(S) = \{y_1, y_2, y_3\}$.
2. Each of $a$, $b$, $c$ has two neighbours, and each of $1$, $2$, $3$ has two neighbours, so the graph is 2-regular and bipartite. Two perfect matchings are $\{a1, b2, c3\}$ and $\{a2, b3, c1\}$.
3. Let $N(a) = N(b) = \{1\}$ and $N(c) = \{1, 2, 3\}$. The set $\{a, b\}$ has one neighbour.
:::

::: answer chk:match-konig
1. $\nu(K_{m,n}) = \min(m, n)$. The smaller side is a vertex cover of this size, and a matching of this size pairs the smaller side with part of the larger one.
2. In $P_6 = (v_1, \dots, v_6)$ the matching $\{v_1 v_2, v_3 v_4, v_5 v_6\}$ and the cover $\{v_2, v_4, v_6\}$ both have size 3.
3. The words with an even number of 1s form one side, with 4 vertices. By @cor:match-regular, $Q_3$ has a perfect matching, and one side is a cover. So $\nu(Q_3) = \beta(Q_3) = 4$.
:::

::: answer chk:match-augmenting
1. The path $(x_5, y_1, x_1, y_2, x_3, y_4)$ is augmenting. The switch gives $\{x_2 y_3, x_5 y_1, x_1 y_2, x_3 y_4\}$.
2. The whole path $(v_1, \dots, v_6)$ is augmenting, since $v_1$ and $v_6$ are free. Each edge outside $M$ has an end covered by $M$, so $M$ is maximal. The switch gives the matching $\{v_1 v_2, v_3 v_4, v_5 v_6\}$ with three edges.
3. $x_1$ takes $y_1$. For $x_2$, $y_1$ is taken, and the search moves $x_1$ to $y_2$, so $x_2$ takes $y_1$. For $x_3$, $y_1$ is taken by $x_2$, which tries $y_2$, which is taken by $x_1$, which moves to $y_3$. The result is $\{x_1 y_3, x_2 y_2, x_3 y_1\}$.
:::

::: answer chk:match-stable
1. $(B, 1)$, since $B$ prefers $1$ to $2$ and $1$ prefers $B$ to $A$, and $(C, 2)$, since $C$ prefers $2$ to $3$ and $2$ prefers $C$ to $B$. $A$ has its first choice, and $3$ has its first choice $C$, so there are no others.
2. In the first $n$ proposals each receiver gets exactly one proposal and holds it. Then no proposer is free.
3. In $\{pr, qs\}$ both proposers have their first choices, and in $\{ps, qr\}$ both receivers have theirs, so both are stable. The algorithm stops after the proposals $p \to r$ and $q \to s$, with $\{pr, qs\}$.
:::

::: answer chk:match-tutte
1. For $K_{1,5}$ let $S$ be the centre: $\operatorname{odd}(G - S) = 5 > 1$. For $P_5$ let $S = \emptyset$: $P_5$ is one component with 5 vertices, so $\operatorname{odd}(P_5) = 1 > 0$.
2. The five inner vertices form one cycle of length 5, so $\operatorname{odd}(G - S) = 1$.
3. $G - v$ has an odd number of vertices. The sizes of its components add up to this odd number, so an odd number of them are odd.
:::

## Exercises

::: solution exr:match-find
1. $\{b1, d2, c3\}$ is a matching, and $\{1, 2, c\}$ is a cover. So $\nu = \beta = 3$. The set $\{a, b, d\}$ has only the neighbours $1$ and $2$.
2. The four edges that change the first place of a word form a perfect matching, and the four words with an even number of 1s form a cover. So $\nu(Q_3) = \beta(Q_3) = 4$.
3. A matching of $C_7$ has at most 3 edges, since 4 edges need 8 ends, and $\{v_1 v_2, v_3 v_4, v_5 v_6\}$ has 3. Three vertices cover at most 6 of the 7 edges, and $\{v_1, v_3, v_5, v_7\}$ covers all. So $\nu(C_7) = 3$ and $\beta(C_7) = 4$.
:::

::: solution exr:match-hall-check
1. Yes: $1 \in A_1$, $2 \in A_2$, $4 \in A_3$, $3 \in A_4$.
2. No: the four sets $A_1$, $A_2$, $A_3$, $A_5$ lie in $\{1, 2, 3\}$, so their union has only 3 elements.
:::

::: solution exr:match-gs-run
1. The receivers $1$, $2$, $3$ propose to their first choices $B$, $A$, $C$. These are different, so each proposer holds its only proposal, and the result is $\{A2, B1, C3\}$ after 3 proposals.
2. The proposals are $a \to 1$, $b \to 1$ ($1$ holds $b$ and rejects $a$), $c \to 2$, $d \to 4$, $a \to 2$ ($2$ rejects $c$), $c \to 1$ ($1$ rejects $b$), $b \to 4$ ($4$ rejects $d$), $d \to 2$ (rejected) and $d \to 3$. So there are 9 proposals, and the result is $\{a2, b4, c1, d3\}$. With the receivers as proposers, the first choices $d$, $a$, $b$, $c$ are all different, and the result is $\{a2, b3, c4, d1\}$ after 4 proposals. The results differ, so these lists have at least two stable matchings.
:::

::: solution exr:match-tutte-small
1. Let $S = \{s\}$. Then $G - S$ consists of three triangles, so $\operatorname{odd}(G - S) = 3 > 1$.
2. Let $S$ be the side with two vertices. Then $G - S$ has four isolated vertices, so $\operatorname{odd}(G - S) = 4 > 2$.
3. Let $S = \{2\}$. The components of $T - 2$ are $\{1\}$, $\{3\}$ and $\{4, 5, 6\}$, so $\operatorname{odd}(T - 2) = 3 > 1$.
:::

::: solution exr:match-regular
1. Let $S \subseteq X$. At least $k \lvert S \rvert$ edges start in $S$, and they all end in $N(S)$. The vertices of $N(S)$ are ends of at most $k \lvert N(S) \rvert$ edges. So $k \lvert S \rvert \le k \lvert N(S) \rvert$, and @thm:hall gives the matching.
2. Join each club to its members. Each club has degree at least 3, and each student degree at most 3, so part 1 gives a matching that covers the clubs. The partner of a club is its president.
3. The five spokes form a perfect matching. Suppose the edges split into perfect matchings $M_1$, $M_2$, $M_3$. Each vertex is an end of exactly one edge of $M_1$ and one of $M_2$. So $M_1 \cup M_2$ is a union of disjoint cycles through all ten vertices, whose edges are in turn from $M_1$ and $M_2$. So each cycle has even length, and length at least 5, so at least 6. Lengths of at least 6 that add up to 10 leave only one cycle of length 10. This is a Hamiltonian cycle, which the Petersen graph does not have.
:::

::: solution exr:match-latin-square
1. Let the rectangle have $r < n$ rows. As in @sec:hall-theorem, the graph that joins each column to its missing symbols is $(n - r)$-regular and bipartite. By @cor:match-regular it has a perfect matching, which gives a new row. Repeat until $r = n$.
2. The columns miss $\{4, 5\}$, $\{4, 5\}$, $\{1, 2\}$, $\{2, 3\}$, $\{1, 3\}$. The rows $4\,5\,1\,2\,3$ and $5\,4\,2\,3\,1$ complete the square.
3. Build the square row by row, from $r = 0$. For $r = 0$ the graph is $K_{n,n}$, and in general it is $(n - r)$-regular, so there are at least $(n - r)!$ choices for row $r + 1$. Different choices give different squares. So there are at least $n! \, (n-1)! \cdots 1!$ squares.
:::

::: solution exr:match-greedy-half
1. If an edge had no end among the ends of $M$, it could be added to $M$, and $M$ would not be maximal.
2. By @prop:match-weak-duality and part 1, $\lvert M^* \rvert \le 2 \lvert M \rvert$. A maximum matching is maximal, so part 1 for it gives $\beta(G) \le 2 \nu(G)$.
3. In the path $(a, b, c, d)$, $\{bc\}$ is maximal and $\{ab, cd\}$ is maximum.
:::

::: solution exr:match-chessboard
1. Colour the squares black and white as on a chessboard. Two squares that share a side have different colours, so the colours are the two sides.
2. Two opposite corners have the same colour, say black. Then 30 black and 32 white squares remain. A tiling would be a perfect matching, with as many black as white squares. For $S$ take all 32 white squares: $N(S)$ has at most 30 elements.
3. Let $t_n$ be the number of tilings of the $2 \times n$ board. In a tiling, the first column is either one vertical domino, with $t_{n-1}$ tilings of the rest, or the top left square lies in a horizontal domino. Then the bottom left square also lies in a horizontal domino, and the rest has $t_{n-2}$ tilings. So $t_n = t_{n-1} + t_{n-2}$, with $t_1 = 1 = F_2$ and $t_2 = 2 = F_3$. By induction $t_n = F_{n+1}$.
:::

::: solution exr:match-sdr
1. Join a pile to a value when the pile contains a card of that value. Let $S$ be a set of piles. They hold $4 \lvert S \rvert$ cards, all with values in $N(S)$, and there are only $4 \lvert N(S) \rvert$ cards with these values. So $\lvert S \rvert \le \lvert N(S) \rvert$, and @thm:hall gives one card for each pile, with different values.
2. Join $A_i$ to its elements. A family $S$ of the sets has $k \lvert S \rvert$ pairs (set, element), and each element of the union lies in at most $k$ of these pairs. So the union has at least $\lvert S \rvert$ elements, and @thm:hall applies.
:::

::: solution exr:match-tutte-hall
1. All neighbours of a vertex of $S$ are in $N(S)$, so it has no edge in $G - N(S)$. So $\operatorname{odd}(G - N(S)) \ge \lvert S \rvert$, and @eq:match-tutte-condition gives $\lvert S \rvert \le \lvert N(S) \rvert$.
2. By part 1 and @thm:hall, $G$ has a matching that covers $X$, so $\lvert X \rvert \le \lvert Y \rvert$. In the same way $\lvert Y \rvert \le \lvert X \rvert$. So the sides have the same size, and the matching that covers $X$ is perfect.
:::

::: solution exr:match-bipartite-compute
1. and 2. One run of 2000 graphs for each $c$ gave the frequencies $0.336$, $0.523$, $0.688$ and $0.805$. The limits $e^{-2 e^{-c}}$ are $0.297$, $0.479$, $0.640$ and $0.763$. The frequencies are a little larger, since $n = 100$ is far from the limit.
3. The frequencies of graphs with no vertex of degree 0 were $0.376$, $0.546$, $0.701$ and $0.809$. A vertex of degree 0 forbids a perfect matching, and most graphs without a perfect matching had one. This suggests that isolated vertices are the main obstacle in a random graph, and Erdős and Rényi proved that this is so for large $n$.
:::

::: solution exr:match-gs-compute
1. The averages in one experiment were about 475 proposals for $n = 100$ and 7594 for $n = 1000$. The values of $n \ln n$ are 461 and 6908. For large $n$ the average is known to be close to $n \ln n$, but it approaches this value slowly.
2. The total number of proposals is the sum of the places of the partners in the lists of the proposers, so the average place is about $4.75$ and $7.59$, near $\ln n = 4.61$ and $6.91$. The average place for the receivers was about $20.3$ and $133.4$, near $n / \ln n = 21.7$ and $144.8$. The proposers do much better.
:::

::: solution exr:match-konig-hall
1. An edge $xy$ with $x \in S$ must be covered by $C$, and $x \notin C$. So $y \in C$.
2. $\lvert C \rvert = \lvert C \cap X \rvert + \lvert C \cap Y \rvert \ge (\lvert X \rvert - \lvert S \rvert) + \lvert N(S) \rvert \ge \lvert X \rvert$, by Hall's condition. By @thm:konig, $\nu(G) = \lvert C \rvert \ge \lvert X \rvert$. A matching has at most $\lvert X \rvert$ edges, so a maximum matching covers $X$.
:::

::: solution exr:match-gs-optimal
1. Suppose some proposer is rejected by a possible receiver, and look at the first time. Let $r$ reject $p$ for $q$, and let $M$ be a stable matching with $p$ and $r$ as partners. In $M$ the proposer $q$ has a partner $r' \ne r$. Up to now $q$ was rejected by all receivers before $r$ on its list. None of them is possible for $q$, since this is the first such rejection, and $r'$ is possible. So $q$ prefers $r$ to $r'$. Also $r$ prefers $q$ to $p$. So $(q, r)$ blocks $M$, a contradiction.
2. Each proposer ends with a receiver after rejections by all better receivers, none of them possible. Its final partner is possible, since the result is stable. So it is the best possible receiver, which does not depend on the order.
3. Let $r$ hold $p$ at the end, and let $M$ be a stable matching that gives $r$ the partner $p'$. Suppose $r$ prefers $p$ to $p'$. In $M$ the proposer $p$ has a partner other than $r$, which is possible for $p$, so by part 2 $p$ prefers $r$ to it. Then $(p, r)$ blocks $M$, a contradiction.
4. By part 2 and @fig:gale-shapley-rounds, each proposer gets its best possible receiver in $\{A2, B1, C3\}$. By part 1 of @exr:match-gs-run, the receivers as proposers get the same matching, and by part 3 with the roles exchanged it gives each proposer its worst possible receiver. So each proposer has only one possible receiver, and there is only one stable matching.
:::

::: solution exr:match-tree-perfect
1. Let $M$ and $M'$ be perfect matchings. Each vertex is an end of one edge of $M$ and one edge of $M'$, so in $M \mathbin{\triangle} M'$ each vertex has degree 0 or 2. If this set is not empty, it contains a cycle, which a tree does not have. So $M = M'$.
2. Let $M$ be a perfect matching and $u$ the partner of $v$. An edge of $M$ other than $uv$ lies in one component of $T - v$. So each component of $T - v$ that does not contain $u$ is matched inside itself and is even, and the component of $u$ is odd. Conversely, suppose that $\operatorname{odd}(T - v) = 1$ for each $v$. Each component of $T - v$ contains exactly one neighbour of $v$, since $T$ is a tree. Let $u(v)$ be the neighbour in the odd component $C$. Then $T$ has an even number of vertices, since $T - v$ has an odd number. The component of $T - u(v)$ that contains $v$ is $T$ without $C$, with an even minus an odd number of vertices. So it is the odd component of $T - u(v)$, and $u(u(v)) = v$. So the edges $v \, u(v)$ pair the vertices, and they form a perfect matching.
:::

::: solution exr:match-receiver-lies
1. $A \to 3$, $B \to 3$ ($3$ holds $A$), $C \to 2$, $B \to 2$ (rejected), $B \to 1$. The result is $\{A3, B1, C2\}$, and receiver $2$ gets $C$.
2. $A \to 3$, $B \to 3$ ($3$ holds $A$), $C \to 2$, $B \to 2$ ($2$ now holds $B$ and rejects $C$), $C \to 3$ ($3$ holds $C$ and rejects $A$), $A \to 2$ ($2$ holds $A$ and rejects $B$), $B \to 1$. The result is $\{A2, B1, C3\}$, and $2$ gets $A$, its true first choice.
3. A check of the six perfect matchings leaves two stable ones: $\{A3, B1, C2\}$, the best for the proposers, and $\{A2, B1, C3\}$, the best for the receivers. The false list makes the algorithm return the second one.
:::

::: solution exr:match-birkhoff
1. The entries in the rows of $S$ add up to $\lvert S \rvert$. Their nonzero entries lie in the columns of $N(S)$, whose entries add up to $\lvert N(S) \rvert$. All entries are at least 0, so $\lvert S \rvert \le \lvert N(S) \rvert$. By @thm:hall the graph has a perfect matching, so some permutation matrix $P$ has its ones at nonzero entries of $A$.
2. Then $t > 0$. If $t = 1$, each row of $A$ has the entry 1 at the place of the one of $P$, and $A = P$. If $t < 1$, the matrix $A - tP$ has entries at least 0, and its rows and columns add up to $1 - t$. So $(A - tP)/(1 - t)$ is doubly stochastic, and it has a zero where $A$ had the entry $t$. By induction it is a sum $s_1 Q_1 + \dots + s_l Q_l$ as in the theorem, and $A = tP + (1 - t) s_1 Q_1 + \dots + (1 - t) s_l Q_l$, with coefficients that add up to $t + (1 - t) = 1$.
3. The matrix is $\tfrac12 I + \tfrac12 Q$, where $I$ is the identity matrix and $Q$ has its ones at the places $(1, 2)$, $(2, 3)$ and $(3, 1)$.
:::
