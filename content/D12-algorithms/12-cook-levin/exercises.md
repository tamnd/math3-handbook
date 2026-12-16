---
title: Exercises
---

::: exercise exr:ckl-satisfy {level=1}
Find all assignments that satisfy $(x_1 \vee x_2 \vee \neg x_3) \wedge (\neg x_1 \vee x_3) \wedge (\neg x_2 \vee x_3) \wedge (\neg x_1 \vee \neg x_2)$. Then run @alg:ckl-dpll on it, with the variables in the order $x_1, x_2, x_3$ and the value 1 tried first.
:::

::: exercise exr:ckl-graph-hand {level=1}
Draw the graph $G_\varphi$ of @sec:ckl-independent-set for $\varphi = (x_1 \vee x_2 \vee x_3) \wedge (\neg x_1 \vee \neg x_2 \vee x_3) \wedge (x_1 \vee \neg x_2 \vee \neg x_3)$. Count its edges, find an independent set of three vertices, and read off an assignment. Give three vertices, one in each triangle, that are not independent.
:::

::: exercise exr:ckl-subset-sum-hand {level=1}
Write the numbers and the target of the reduction of @thm:ckl-subset-sum for the running example (@ex:ckl-running), with the columns in the order of @fig:ckl-subset-sum. Find a subset with the sum $t$ for the assignment $x_1 = x_2 = 1$, $x_3 = 0$.
:::

::: exercise exr:ckl-two-occurrences {level=2}
Show that CNF-SAT is in P for formulas in which each variable occurs in at most two clauses. Hint: if $x$ occurs in a clause $C$ and $\neg x$ in a clause $D$, replace the two clauses by one.
:::

::: exercise exr:ckl-colour-search {level=2}
Let $D$ be a procedure that decides 3-COLOURING. Give an algorithm that finds a colouring of a graph with three colours, when there is one, with at most $n(n-1)/2 + 1$ calls of $D$.
:::

::: exercise exr:ckl-bin-packing {level=2}
Show that PARTITION reduces to SUBSET-SUM. BIN-PACKING asks whether $k$ items of sizes $s_1, \dots, s_k$ fit into $b$ bins of capacity $C$ each. Show that it is NP-complete.
:::

::: exercise exr:ckl-ham-path {level=2}
HAM-PATH asks whether a graph has a path through all its vertices. Show that HAM-CYCLE reduces to HAM-PATH, so that HAM-PATH is NP-complete. Hint: copy one vertex, and add two new vertices of degree 1.
:::

::: exercise exr:ckl-start-clauses {level=2}
Let $V$ be a verifier, $x = 1$, $p(1) = 2$ and $T = 5$. Write the clauses of group 2 in the proof of @thm:ckl-cook-levin. How many ways to fill row 0 satisfy groups 1 and 2, and which certificates do they stand for?
:::

::: exercise exr:ckl-three-cells {level=3}
Give two configurations whose rows agree in the cells $j$ and $j + 1$ but whose successors differ in cell $j$. Conclude that a window must contain cell $j - 1$ as well. Then let the moves of $M$ also keep the head in place, with $D = \mathrm{S}$. Change the rule $\nu$ and the proof of @lem:ckl-windows for these moves.
:::

::: exercise exr:ckl-set-cover {level=3}
SET-COVER asks, for a finite set $U$, subsets $S_1, \dots, S_r$ of $U$ and a number $k$, whether $k$ of the subsets have the union $U$. DOMINATING-SET asks whether a graph has a set $D$ of $k$ vertices such that every vertex is in $D$ or has a neighbour in $D$. Show that both are NP-complete, by reductions from VERTEX-COVER.
:::

::: exercise exr:ckl-planar {level=3}
A crossing gadget is a planar graph $H$, drawn with four vertices $N$, $E$, $S$, $W$ in this order on its outer face. Every colouring of $H$ with three colours gives $N$ and $S$ the same colour and $E$ and $W$ the same colour. Every such choice of colours for the four vertices extends to a colouring of $H$. Such a gadget exists [@garey1976]. Use it to show that 3-COLOURING stays NP-complete for planar graphs.
:::

::: exercise exr:ckl-four-occurrences {level=3}
Show that 3-SAT stays NP-complete for formulas in which each variable occurs in at most four clauses. Hint: replace the occurrences of a variable by new variables that a cycle of implications makes equal. To write an implication as a clause of three literals, add a variable that a small formula forces to be false.
:::

::: exercise exr:ckl-integer-programs {level=3}
0-1 INTEGER-PROGRAMMING asks, for an integer matrix $A$ and an integer vector $b$, whether some vector $x$ with entries in $\{0, 1\}$ satisfies $Ax \ge b$. Show that it is NP-complete.
:::

::: exercise exr:ckl-cook-paper {level=4 source=cook1971}
Cook [@cook1971] proves that every set accepted by a nondeterministic machine in polynomial time reduces to the tautologies in disjunctive normal form. Read the paper. Compare his notion of reduction with $\le_p$ of Chapter 11, and his set of tautologies with CNF-SAT. Name the other sets that he proves equally hard.
:::

::: exercise exr:ckl-karp-paper {level=4 source=karp1972}
Karp [@karp1972] reduces SATISFIABILITY to CLIQUE, and satisfiability with at most three literals in each clause to CHROMATIC NUMBER. Read the two reductions, and compare them with @prop:ckl-independent-set and @thm:ckl-colouring. Then compare his reduction to 0-1 INTEGER PROGRAMMING with @exr:ckl-integer-programs.
:::

::: exercise exr:ckl-levin-paper {level=4 source=levin1973}
Levin [@levin1973] defines universal search problems. Read the note. State what a search problem is in his sense, and what makes one universal. Compare this with NP-complete decision problems and with @thm:npc-search-decision.
:::

::: exercise exr:ckl-tovey-paper {level=4 source=tovey1984}
Tovey [@tovey1984] proves that a formula of 3-SAT in which each variable occurs in at most three clauses is always satisfiable. Read the proof, and write it with Hall's theorem on bipartite graphs. Explain how the proof finds a satisfying assignment in polynomial time.
:::

::: exercise exr:ckl-threshold {level=2 compute=true}
Run `SatisfiableFraction` for $n = 10$, $20$ and $40$ variables, with 400 formulas at each ratio $r = 2, 2.5, \dots, 7$. Plot the fraction of satisfiable formulas against $r$ for each $n$, and measure the time per formula. Where is the drop, and how does it change with $n$?
:::
