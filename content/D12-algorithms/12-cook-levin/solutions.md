---
title: Solutions
---

## Check yourself

::: answer chk:ckl-sat
1. No. The four clauses have all four sign patterns on $x_1$ and $x_2$, and each assignment of the two variables makes one of them false.
2. $(\neg x_1 \vee \neg x_2) \wedge (\neg x_1 \vee \neg x_3) \wedge (\neg x_2 \vee \neg x_3)$: each clause forbids one pair of true variables.
3. Step 1 finds the unit clause $(\neg x_1)$ and sets $x_1 = 0$. Then $(x_1 \vee x_2)$ forces $x_2 = 1$, and $(\neg x_2 \vee x_3)$ forces $x_3 = 1$. All variables have values and no clause is false, so the call returns true with no choice.
:::

::: answer chk:ckl-cook-levin
1. $T$ is the larger of $q(10) = 100$ and $10 + 1 + 10 = 21$, so $T = 100$. The tableau has 101 rows of 101 cells, so 10,201 cells.
2. Without these clauses, row 0 could hold a string such as $x\#0\sqcup 1$, with a hole in the certificate. This is not the start of a run on any $x\#y$, and $V$ might accept it although $x \notin A$. The clauses make the free cells hold a string $y$ followed by blanks.
3. Every assignment that satisfies groups 1, 2 and 3 describes a run of $V$ on some $x\#y$, and this run does not accept. So row $T$ holds no accepting state, and the clause of group 4 is false. Hence $\varphi_x$ is not satisfiable.
:::

::: answer chk:ckl-three-sat
1. $(x_1 \vee x_2 \vee y_1) \wedge (\neg y_1 \vee x_3 \vee y_2) \wedge (\neg y_2 \vee x_4 \vee x_5)$. With $t = 4$, set $y_i$ true for $i \le 2$, so $y_1 = y_2 = 1$. The first two clauses hold by $y_1$ and $y_2$, and the last by $x_4$.
2. The values of the new variables depend on the clause. Let $(x_1 \vee x_2 \vee x_3 \vee x_4)$ and $(x_5 \vee x_6 \vee x_7 \vee x_8)$ share $y_1$. If only $x_1$ and $x_8$ are true, the first chain needs $y_1 = 0$ and the second needs $y_1 = 1$. So a satisfiable formula would become unsatisfiable.
3. The arcs are $\neg x_1 \to x_2$ and $\neg x_2 \to x_1$ for the first clause, $x_1 \to x_2$ and $\neg x_2 \to \neg x_1$ for the second, and $x_2 \to x_1$ and $\neg x_1 \to \neg x_2$ for the third. The strong components are $\{x_1, x_2\}$ and $\{\neg x_1, \neg x_2\}$, so no variable is in the component of its negation. The formula is satisfiable, by $x_1 = x_2 = 1$.
:::

::: answer chk:ckl-independent-set
1. 9 vertices and 15 edges: 9 in the triangles, and 6 between opposite literals. They join $x_1$ in $C_1$ to $\neg x_1$ in $C_2$ and $C_3$, $\neg x_2$ in $C_1$ to $x_2$ in $C_2$, $x_2$ in $C_2$ to $\neg x_2$ in $C_3$, and $x_3$ in $C_1$ and $C_2$ to $\neg x_3$ in $C_3$.
2. $x_3$ in $C_1$, $x_3$ in $C_2$ and $\neg x_2$ in $C_3$. It gives $x_2 = 0$ and $x_3 = 1$, with any value of $x_1$.
3. The three vertices of a triangle are pairwise adjacent, so an independent set holds at most one of them. There are $m$ triangles, so a set of $m$ vertices with at most one in each has exactly one in each.
:::

::: answer chk:ckl-colouring
1. The edge to $B$ forbids the colour of $B$, so each literal vertex has the colour of $T$ or of $F$. These two colours are the truth values.
2. Any colour. The vertex $p$ cannot have the colour of $B$, and $q$ cannot have the colour of $F$. The choices $(p, q) = (T, B)$, $(F, T)$ and $(F, B)$ give $r$ the colours of $F$, $B$ and $T$.
3. $3 + 2 \cdot 3 + 6 \cdot 3 = 27$.
:::

::: answer chk:ckl-hamiltonian
1. $3 \cdot (3 \cdot 3 + 3) + 3 + 2 = 41$.
2. The seven assignments that satisfy $C_1$, all but $x_1 = 0$, $x_2 = 1$, $x_3 = 0$. Each of them traverses the rows in its directions, and visits $c_1$ by a detour from a row whose literal is true.
3. With two vertices $v_{\mathrm{in}}$ and $v_{\mathrm{out}}$ for each node, a cycle could enter $v_{\mathrm{in}}$ from $u_{\mathrm{out}}$ and leave it to some $w_{\mathrm{out}}$, then go on to $w_{\mathrm{in}}$. It would pass $w$ against its direction and follow no arcs of $D$. The vertex $v_{\mathrm{mid}}$ has degree 2, so a cycle passes the three vertices of $v$ in one piece.
:::

::: answer chk:ckl-subset-sum
1. With the columns $x_3, x_2, x_1, C_1$ as in @fig:ckl-subset-sum: $y_1 = 0011$, $z_1 = 0010$, $y_2 = 0101$, $z_2 = 0100$, $y_3 = 1000$, $z_3 = 1001$, $g_1 = h_1 = 0001$, and $t = 1113$.
2. In base 2 a place with five ones would carry into the next place, and a sum could equal $t$ without equal digits in each place. Base 10 is the first convenient base above 5. Base 6 would also work.
3. $S = 15$ and $t = 10 \le S$, so add $p = 20$ and $q = 25$. The instance $3, 5, 7, 20, 25$ has the total 60, and $\{3, 7, 20\}$ and $\{5, 25\}$ both sum to 30. The side of $p$ holds $3 + 7 = 10$.
:::

::: answer chk:ckl-karp
1. For example set cover, exact cover, Steiner tree, feedback node set and 0-1 integer programming.
2. The first: it is exact, and it takes exponential time.
3. With ten clauses for each variable, a few choices make many clauses unit, and unit propagation reaches a false clause near the top of the tree. The tree is short. Its size still grows exponentially with $n$ for a fixed ratio, but more slowly than near the threshold.
:::

## Exercises

::: solution exr:ckl-satisfy
The clauses say $x_1 \to x_3$, $x_2 \to x_3$ and not both $x_1$ and $x_2$. If $x_1 = 1$, then $x_3 = 1$ and $x_2 = 0$. If $x_1 = 0$ and $x_2 = 1$, then $x_3 = 1$. If $x_1 = x_2 = 0$, the first clause needs $x_3 = 0$. So the satisfying assignments are $000$, $011$ and $101$, for $x_1 x_2 x_3$. DPLL sets $x_1 = 1$. Unit propagation then sets $x_3 = 1$ by the second clause and $x_2 = 0$ by the fourth. No clause is false, so it returns $101$ after one choice.
:::

::: solution exr:ckl-graph-hand
The graph has 9 vertices and 15 edges: 9 in the triangles and 6 between opposite literals. One independent set is $x_1$ in $C_1$, $\neg x_2$ in $C_2$ and $x_1$ in $C_3$. It gives $x_1 = 1$ and $x_2 = 0$, and $x_3$ may take either value. The vertices $x_2$ in $C_1$, $\neg x_2$ in $C_2$ and $x_1$ in $C_3$ have one vertex in each triangle but are not independent, since the first two are opposite. The formula has five satisfying assignments, and the graph has twelve independent sets of three vertices.
:::

::: solution exr:ckl-subset-sum-hand
With the columns $x_3, x_2, x_1, C_3, C_2, C_1$, the numbers are $y_1 = 001001$, $z_1 = 001110$, $y_2 = 010010$, $z_2 = 010101$, $y_3 = 100011$, $z_3 = 100100$, $g_1 = h_1 = 000001$, $g_2 = h_2 = 000010$, $g_3 = h_3 = 000100$, and $t = 111333$. The assignment chooses $y_1$, $y_2$ and $z_3$, with the sum $111111$. Each clause has one true literal, so add both slack numbers of each clause: $111111 + 222 = 111333$.
:::

::: solution exr:ckl-two-occurrences
Repeat the following steps. If a clause is empty, answer no. If no clause is left, answer yes. If a variable $x$ occurs with one sign only, give it the value that makes these literals true, and delete the clauses that contain it. They are satisfied, and $x$ occurs nowhere else. Otherwise $x$ occurs in exactly two clauses, $C = (x \vee C')$ and $D = (\neg x \vee D')$. Replace them by the clause $C' \vee D'$.

The new formula is satisfiable if and only if the old one is. An assignment that satisfies $C$ and $D$ makes $C'$ or $D'$ true, since $x$ and $\neg x$ are not both true. Conversely, if an assignment makes $C' \vee D'$ true, set $x = 0$ when $C'$ is true, which satisfies $D$, and $x = 1$ otherwise, which satisfies $C$. The new clause takes over the occurrences of $C'$ and $D'$, so each variable still occurs in at most two clauses. Each step removes a variable, so there are at most $n$ steps, each in polynomial time.
:::

::: solution exr:ckl-colour-search
If $D(G)$ is false, there is no colouring. Otherwise, for each pair of nonadjacent vertices $u, v$ in turn, ask $D$ about the graph with the edge $uv$ added, and keep the edge when the answer is yes. The final graph $G^*$ has a colouring with three colours, and no edge can be added to $G^*$ without losing this. Take a colouring $c$ of $G^*$. If $c(u) \ne c(v)$ and $uv$ is not an edge, then $c$ also colours $G^* + uv$, which is impossible. So two vertices are nonadjacent in $G^*$ exactly when they have the same colour. The classes of nonadjacency are at most three, and colouring each class with one colour gives a colouring of $G^*$, and so of $G$. The algorithm makes at most $n(n - 1)/2 + 1$ calls.
:::

::: solution exr:ckl-bin-packing
For PARTITION, let $S$ be the sum of the numbers. If $S$ is odd, map the instance to a fixed no instance of SUBSET-SUM. Otherwise map it to the same numbers with the target $S/2$: a set with the sum $S/2$ is one side of a partition. BIN-PACKING is in NP, with the bin of each item as the certificate. For hardness map an instance of PARTITION with an even sum $S$ to the same sizes, $b = 2$ and $C = S/2$. Two bins of capacity $S/2$ hold items of total size $S$ only when both are full, so a packing is a partition. Odd sums go to a fixed no instance.
:::

::: solution exr:ckl-ham-path
HAM-PATH is in NP, with the path as the certificate. Let $G$ have $n \ge 3$ vertices, and choose a vertex $v$. Build $G'$ from $G$ by adding a vertex $v'$ with the same neighbours as $v$, a vertex $s$ joined only to $v$, and a vertex $t$ joined only to $v'$. If $v, u_1, \dots, u_{n-1}, v$ is a Hamiltonian cycle of $G$, then $s, v, u_1, \dots, u_{n-1}, v', t$ is a Hamiltonian path of $G'$, since $u_{n-1}$ is a neighbour of $v$ and so of $v'$. Conversely, $s$ and $t$ have degree 1, so a Hamiltonian path of $G'$ has them as its ends. It reads $s, v, u_1, \dots, u_{n-1}, v', t$, where $u_1, \dots, u_{n-1}$ are the other vertices of $G$. Then $u_{n-1}$ is a neighbour of $v'$, so of $v$, and $v, u_1, \dots, u_{n-1}, v$ is a Hamiltonian cycle of $G$.
:::

::: solution exr:ckl-start-clauses
With $n = 1$, cell 0 holds $(q_0, 1)$ and cell 1 holds $\#$. Cells 2 and 3 are free, and cells 4 and 5 hold blanks. The clauses are the unit clauses $(z_{0,0,(q_0,1)})$, $(z_{0,1,\#})$, $(z_{0,4,\sqcup})$ and $(z_{0,5,\sqcup})$, the clauses $(z_{0,j,0} \vee z_{0,j,1} \vee z_{0,j,\sqcup})$ for $j = 2, 3$, and $(\neg z_{0,2,\sqcup} \vee z_{0,3,\sqcup})$. These are 7 clauses. With group 1, the free cells hold $\sqcup\sqcup$, $0\sqcup$, $1\sqcup$ or one of the four strings of two bits. These 7 fillings stand for the 7 certificates of length at most 2: the empty string, 0, 1, 00, 01, 10 and 11.
:::

::: solution exr:ckl-three-cells
Let $\delta(r, s) = (r', s', \mathrm{R})$. Take a row with $(r, s)$ in cell $j - 1$, the symbol $b$ in cell $j$ and $c$ in cell $j + 1$. Take a second row with $s$ in cell $j - 1$, the same $b$ and $c$, and the head at a cell $h \ge j + 2$. In the successor of the first row cell $j$ holds $(r', b)$, and in the successor of the second it holds $b$. The two rows agree in cells $j$ and $j + 1$, so a rule that sees only these cells cannot fix cell $j$ of the next row. By the mirror example with a move to the left, cell $j + 1$ is needed too.

For moves with $D = \mathrm{S}$, change case 2 of the rule: $\nu = (r', s')$ when $D = \mathrm{S}$ or when the head cannot move. Case 3 does not change, since a head that stays does not enter a neighbour. In the proof, a step with $D = \mathrm{S}$ changes only cell $h$, which case 2 gives, and all other cells keep their symbols by the last case of 3.
:::

::: solution exr:ckl-set-cover
Both problems are in NP, with the chosen sets or vertices as the certificate. Map a graph $G$ and $k$ to SET-COVER with $U$ the set of edges, one set $S_v$ for each vertex $v$ of the edges at $v$, and the same $k$. A set $C$ of vertices covers all edges exactly when the sets $S_v$ for $v \in C$ have the union $U$.

For DOMINATING-SET, delete the isolated vertices of $G$, and for each edge $uv$ add a new vertex $w_{uv}$ joined to $u$ and $v$. Call the result $G'$, and keep $k$. A vertex cover $C$ of $G$ dominates $G'$: each old vertex lies on an edge, so it is in $C$ or has a neighbour in $C$, and each $w_{uv}$ has $u$ or $v$ in $C$. Conversely, let $D$ dominate $G'$. Replace each $w_{uv}$ in $D$ by $u$. The new set is no larger and still dominates. Each $w_{uv}$ is then dominated by $u$ or $v$, which lies in the set, so the set is a vertex cover of $G$ of at most $k$ vertices.
:::

::: solution exr:ckl-planar
3-COLOURING of planar graphs is in NP. Draw $G$ in the plane with its vertices in general position and its edges as segments. Then two edges cross in at most one point, no three edges pass through one point, and there are at most $m^2$ crossings. Take an edge $uv$, and let it cross other edges at the points $1, \dots, r$, in order from $u$. Put a copy $H_i$ of the gadget at point $i$, with $W$ and $E$ along $uv$. Identify $W$ of $H_1$ with $u$ and $E$ of $H_i$ with $W$ of $H_{i+1}$, and join $E$ of $H_r$ to $v$ by an edge. Each gadget lies on two edges, and the crossing edge passes it from $N$ to $S$ in the same way. The result $G'$ is planar and has polynomial size.

In a colouring of $G'$, the vertices $W$ and $E$ of each gadget have the same colour. So $E$ of $H_r$ has the colour of $u$, and the last edge gives $u$ and $v$ different colours. Hence the colouring restricts to a colouring of $G$. Conversely, a colouring $c$ of $G$ gives the vertices $W$ and $E$ on the edge $uv$ the colour $c(u)$, and the gadget extends these colours. The vertex $E$ of $H_r$ has the colour $c(u) \ne c(v)$, so the last edge is fine.
:::

::: solution exr:ckl-four-occurrences
The problem is in NP. Let $\varphi$ be a formula of 3-SAT, and let $x$ occur in $k \ge 2$ clauses. Replace its occurrences by new variables $x_1, \dots, x_k$, one for each clause. Add the clauses $(\neg x_i \vee x_{i+1} \vee f_i)$ for $i = 1, \dots, k$, with $x_{k+1} = x_1$ and a new variable $f_i$ for each, and the five clauses
$$
(\neg f_i \vee p_i \vee q_i),\ (\neg f_i \vee \neg p_i \vee r_i),\ (\neg f_i \vee \neg q_i \vee \neg r_i),\ (p_i \vee \neg q_i \vee r_i),\ (\neg p_i \vee q_i \vee \neg r_i),
$$
with three new variables $p_i, q_i, r_i$. For $f_i = 1$ the five clauses fail: the first three exclude $p_i = q_i = 0$, $p_i = 1, r_i = 0$ and $q_i = r_i = 1$, and the last two exclude the two remaining assignments $010$ and $101$ of $p_i q_i r_i$. For $f_i = 0$, $p_i = q_i = r_i = 0$ satisfies them. So the five clauses force $f_i = 0$, and then the cycle of clauses says $x_1 \to x_2 \to \dots \to x_k \to x_1$, so all $x_i$ are equal. The new formula is satisfiable if and only if $\varphi$ is.

Each $x_i$ occurs in 3 clauses, each $f_i$ in 4, and each of $p_i, q_i, r_i$ in 4. Each clause has three literals on three different variables, and the size is $O(|\varphi|)$.
:::

::: solution exr:ckl-integer-programs
It is in NP, with $x$ as the certificate. For a formula of 3-SAT with variables $x_1, \dots, x_n$, write one row for each clause: the sum of $x_i$ over its positive literals and of $1 - x_i$ over its negative literals must be at least 1. Moving the constants to the right gives a row of $A$ with entries $1$, $-1$ and $0$, and an entry of $b$ equal to 1 minus the number of negative literals. A vector in $\{0, 1\}^n$ satisfies the row exactly when the assignment makes a literal of the clause true.
:::

::: solution exr:ckl-cook-paper
Cook calls a set $S$ P-reducible to $T$ if a query machine decides $S$ in polynomial time with an oracle for $T$. This allows many questions to $T$ and any use of the answers, while $\le_p$ allows one question and returns its answer. Every set that is $\le_p$-reducible is P-reducible, and P-reductions also reduce a set to its complement. Cook proves that every set accepted by a nondeterministic machine in polynomial time is P-reducible to the tautologies in disjunctive normal form. A formula in DNF is a tautology exactly when its negation, a formula in CNF, is unsatisfiable. So his set is the complement of CNF-SAT, up to this negation, and his proof writes a formula for a run, as in @thm:ckl-cook-levin. He proves that the tautologies with at most three literals in each term, and the pairs of graphs where the first is isomorphic to a subgraph of the second, are equally hard.
:::

::: solution exr:ckl-karp-paper
For CLIQUE, Karp takes a vertex for each pair of a literal and a clause that contains it, with $k$ the number of clauses. Two vertices are joined when their clauses differ and their literals are not opposite. This is the complement of $G_\varphi$ of @prop:ckl-independent-set, so the two reductions agree up to @prop:npc-independent-clique. For CHROMATIC NUMBER, with $n \ge 4$ variables, he takes vertices $v_i$, $x_i$ and $\bar x_i$ for each variable and $c_j$ for each clause. The $v_i$ form a clique. Each $v_i$ is joined to $x_j$ and $\bar x_j$ for $j \ne i$, each $x_i$ to $\bar x_i$, and each $c_j$ to the literals not in $C_j$. The question is a colouring with $n + 1$ colours. Colour $i$ on $x_i$ or $\bar x_i$ marks the true literal, and the other one gets the extra colour. The vertex $c_j$ needs the colour of a true literal of $C_j$. So the number of colours grows with $n$, while @thm:ckl-colouring uses three. For 0-1 INTEGER PROGRAMMING, Karp writes one inequality for each clause, the same as @exr:ckl-integer-programs.
:::

::: solution exr:ckl-levin-paper
In Levin's sense a search problem asks, for a given $x$, for some $y$ of length bounded by a polynomial in $|x|$ with a relation $R(x, y)$ that is checked in polynomial time. A search problem is universal if every such problem reduces to it, with one map for the instances and one for the solutions back, both in polynomial time. His note states that several problems are universal, among them the cover of a finite set by given subsets. A universal search problem gives an NP-complete decision problem: is there some $y$? A procedure for the search also decides it. For the other direction, @thm:npc-search-decision shows that for CLIQUE a decision procedure finds a solution with $n + 1$ calls. The same holds for every NP-complete problem, since the questions "is there a solution that starts with these bits?" are in NP and reduce to it. Levin also shows that a search problem of this kind has an algorithm that is optimal up to a constant factor, apart from the time to check a solution. It runs all programs in parallel and checks their outputs.
:::

::: solution exr:ckl-tovey-paper
Let each clause have three literals on three different variables, and let each variable occur in at most three clauses. Build the bipartite graph with the clauses on one side and the variables on the other, with an edge when the variable occurs in the clause. A set $X$ of clauses has $3|X|$ edges, and each of its neighbours takes at most three of them, so $X$ has at least $|X|$ neighbours. By Hall's theorem (@thm:hall) the graph has a matching that covers all clauses. Give each matched variable the value that makes its literal in its clause true, and give the others any value. Each clause then has a true literal. A matching of a bipartite graph is found in polynomial time, for example by the flows of Chapter 9, so this gives a satisfying assignment in polynomial time.
:::

::: solution exr:ckl-threshold
We ran `TestThreshold` with `go test -run Threshold -v -threshold` on a Linux server with Go 1.26, with 400 formulas at each ratio. The table gives the fraction of satisfiable formulas, and in brackets the mean time per formula for generation and `DPLL`.

| $r$ | $n = 10$ | $n = 20$ | $n = 40$ |
|---|---|---|---|
| 2.0 | 1.000 (0.03 ms) | 1.000 (0.4 ms) | 1.000 (0.6 ms) |
| 3.0 | 0.993 (0.12 ms) | 1.000 (0.4 ms) | 1.000 (1.7 ms) |
| 3.5 | 0.960 (0.06 ms) | 0.988 (0.4 ms) | 0.998 (2.8 ms) |
| 4.0 | 0.850 (0.08 ms) | 0.860 (0.8 ms) | 0.848 (6.8 ms) |
| 4.5 | 0.660 (0.10 ms) | 0.530 (0.8 ms) | 0.380 (9.6 ms) |
| 5.0 | 0.505 (0.33 ms) | 0.330 (0.8 ms) | 0.138 (5.8 ms) |
| 5.5 | 0.278 (0.33 ms) | 0.120 (1.2 ms) | 0.010 (5.8 ms) |
| 6.0 | 0.225 (0.96 ms) | 0.062 (1.1 ms) | 0.005 (4.2 ms) |
| 7.0 | 0.072 (0.19 ms) | 0.003 (0.6 ms) | 0.000 (3.9 ms) |

The fraction drops from near 1 to near 0 between $r = 3.5$ and $r = 6$. The curves cross near $r = 4$, and the drop becomes steeper as $n$ grows. For $n = 40$ it lies between $r = 4$ and $r = 5$, in line with the threshold near $4.27$. The times of the small runs are noisy, but for $n = 40$ the slowest ratio is $4.5$, near the drop.

The test first runs the sweep for $n = 20$ that @sec:ckl-karp quotes, and then the table, so the column for $n = 20$ is a second sample of 400 formulas at each ratio. Its fractions differ from those of the section by up to 0.067, at $r = 5$. Two samples of 400 formulas often differ this much.
:::
