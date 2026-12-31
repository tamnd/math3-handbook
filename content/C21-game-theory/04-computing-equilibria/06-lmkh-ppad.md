---
title: The end of the line and PPAD
---

The proof of @thm:lmkh-lemke-howson and the door walk of @prop:nfix-door-walk have the same shape. A finite graph has degrees at most $2$, one known node has degree $1$, and any other node of degree $1$ is an answer. The graph is too large to write down, but the neighbors of a node are easy to compute. This section makes the shape into a problem, and the problem into a class.

## The model

The input of a search problem in this section is a pair of Boolean circuits $\operatorname{succ}, \operatorname{pred} \colon \{ 0, 1 \}^n \to \{ 0, 1 \}^n$, built from gates AND, OR and NOT. The size of the input is the number of gates plus $n$, and an algorithm is fast if its time is bounded by a polynomial in this size. A circuit with polynomially many gates describes a graph on $2^n$ nodes, so a fast algorithm cannot look at every node. A nondegenerate bimatrix game fits this model. A node of $G_k$ is a pair of sets of labels, a string of $2(m + n)$ bits. A circuit of size polynomial in the bit length of $A$ and $B$ can do the pivots of @sec:lmkh-algorithm in exact rational arithmetic.

::: definition def:lmkh-end-of-line (END-OF-LINE) {lean="none: no Lean tie is planned"}
An instance of **END-OF-LINE** is a pair of circuits $\operatorname{succ}, \operatorname{pred} \colon \{ 0, 1 \}^n \to \{ 0, 1 \}^n$ with $\operatorname{pred}(0^n) = 0^n \ne \operatorname{succ}(0^n)$. A solution is a string $x$ with
$$ \operatorname{pred}(\operatorname{succ}(x)) \ne x \quad \text{or} \quad \operatorname{succ}(\operatorname{pred}(x)) \ne x \ne 0^n . $$
:::

The circuit $\operatorname{succ}$ gives the successor of a node, and $\operatorname{pred}$ gives its predecessor. The graph of the instance has an edge from $x$ to $y$ when $\operatorname{succ}(x) = y$ and $\operatorname{pred}(y) = x$, so the two circuits must agree on an edge. A solution of the first kind is the end of a line: a node without an edge out of it. A solution of the second kind is a start other than $0^n$. We write [[end-of-line-problem]] for the problem.

::: proposition prop:lmkh-end-of-line-total (END-OF-LINE has a solution) {lean="none: the Lean exercise proves the key fact about injective maps"}
Every instance of END-OF-LINE has a solution of the first kind. The walk $x_0 = 0^n$, $x_{t + 1} = \operatorname{succ}(x_t)$, stopped at the first $t$ with $\operatorname{pred}(\operatorname{succ}(x_t)) \ne x_t$, finds one after fewer than $2^n$ steps.
:::

::: proof
Each node has at most one edge out of it, to $\operatorname{succ}(x)$. Each node $y$ has at most one edge into it: if $x \to y$ and $x' \to y$, then $x = \operatorname{pred}(y) = x'$. No edge goes into $0^n$: an edge $x \to 0^n$ needs $x = \operatorname{pred}(0^n) = 0^n$ and then $\operatorname{succ}(0^n) = 0^n$, which the instance excludes.

While the walk goes on, $x_t \to x_{t + 1}$ is an edge. Suppose that a node repeats, and let $t$ be the least index with $x_t = x_s$ for some $s < t$. Then $s \ne 0$, since no edge goes into $0^n$. So $x_{s - 1} \to x_s$ and $x_{t - 1} \to x_t$ are edges into the same node, and $x_{s - 1} = x_{t - 1}$, against the choice of $t$. So the nodes of the walk are distinct, the walk has fewer than $2^n$ steps, and it stops at an $x_t$ with $\operatorname{pred}(\operatorname{succ}(x_t)) \ne x_t$.
:::

So END-OF-LINE is a total search problem: every instance has a solution, and a solution is easy to check, with one evaluation of $\operatorname{succ}$ and $\operatorname{pred}$. Search problems with these two properties form the class TFNP, which the volume D14 treats with its subclasses. The proof gives an algorithm, but its walk can take $2^n - 1$ steps. @fig:lmkh-end-of-line shows a small instance.

::: figure fig:lmkh-end-of-line {fig=c21-lmkh-end-of-line width=0.8}
The graph of an instance of END-OF-LINE with $n = 4$. Each node has at most one edge in and one edge out. The walk from the source $0000$ ends at a sink. The other paths have a start and an end, and each start and each end is a solution. A ring marks each solution. Cycles and single nodes contain no solution.
:::

## The class PPAD

::: definition def:lmkh-ppad (PPAD) {lean="none: no Lean tie is planned"}
A search problem $R$ reduces to a search problem $R'$ if there are two maps $f$ and $g$, computable in polynomial time, with two properties. The map $f$ sends each instance $I$ of $R$ to an instance $f(I)$ of $R'$, and $g(I, z)$ is a solution of $I$ for each solution $z$ of $f(I)$. The class **PPAD** is the set of the search problems that reduce to END-OF-LINE. A problem is PPAD-complete if it is in PPAD and END-OF-LINE reduces to it.
:::

Papadimitriou defined the class [@papadimitriou1994a], and the name stands for "polynomial parity argument with direction" [@veghvonstengel2015, Section 1]. We write [[ppad]] for it. The word direction matters. In the graph $G_k$ of @thm:lmkh-lemke-howson a node knows its two neighbors but not which one comes next. A walk remembers where it came from, but the circuits $\operatorname{succ}$ and $\operatorname{pred}$ see only one node.

A sign gives the direction. View a pair $(u, v)$ as a vertex of the product $P \times Q \subseteq \mathbb{R}^{m + n}$. It lies on $m + n$ facets, and a completely labeled pair has one facet of each label. Its sign is the sign of the determinant of the normal vectors of these facets, written in the order of their labels. A pivot changes the sign of such a determinant, and from this @exr:lmkh-index proves that the two ends of each path of $G_k$ have opposite signs. Shapley defined the index of an equilibrium by determinants of the payoff matrices on the supports, and showed that the ends of a path have opposite index. Végh and von Stengel use the sign of the normals, as here, and prove the same fact [@veghvonstengel2015, Sections 1 and 3]. With the sign, a circuit can compute $\operatorname{succ}$ and $\operatorname{pred}$ on the nodes of $G_1$ so that each path points from its end with the sign of $(0, 0)$ to its end with the other sign. The pair $(0, 0)$ is coded as $0^n$, and the strings that code no node get $\operatorname{succ}(x) = \operatorname{pred}(x) = x$. Each solution is then an equilibrium, so finding an equilibrium of a nondegenerate bimatrix game is in PPAD. The signs also refine @prop:lmkh-odd: the equilibria with the sign opposite to that of $(0, 0)$ outnumber the others by exactly one.

@exr:lmkh-sperner-eol does the same for the doors of @lem:nfix-doors in the plane, with the cells as nodes and the door walk of @alg:nfix-door-walk as the path from $0^n$. There the order of the labels $0$ and $1$ on a door gives the direction.

## Hardness

The converse reduction is much harder, and it is the main theorem on the subject.

::: theorem thm:lmkh-ppad-complete (Daskalakis, Goldberg and Papadimitriou; Chen, Deng and Teng; stated) {lean="none: stated only"}
1. The search for an approximate Nash equilibrium of a game with three players is PPAD-complete [@daskalakis2009].
2. The search for a Nash equilibrium of a bimatrix game is PPAD-complete [@chendengteng2009].
3. Unless PPAD is contained in P, the class of problems solvable in polynomial time, no algorithm finds an $\varepsilon$-equilibrium of an $n \times n$ bimatrix game in time polynomial in $n$ and $1/\varepsilon$ [@chendengteng2009].
:::

In part 3 the payoffs are in $[0, 1]$, and @sec:lmkh-approximate defines $\varepsilon$-equilibria. Such an algorithm is called a fully polynomial approximation scheme.

The theorem does not say that bimatrix games need exponential time. Nobody knows whether PPAD is contained in P. It says that a fast method for bimatrix games would give a fast method for every problem in PPAD. An example is the search for a fully labeled cell of a Sperner labeling given by a circuit. No fast method is known for any PPAD-complete problem. So the theorem is strong evidence that the long paths of @sec:lmkh-long-paths are no accident of the Lemke-Howson algorithm. How PPAD relates to the NP-hard problems is a question about TFNP, and D14 takes it up.

::: check chk:lmkh-ppad
1. In an instance of END-OF-LINE, let $\operatorname{succ}(x) = x$ and $\operatorname{pred}(x) = x$ for all $x \ne 0^n$. What are the solutions?
2. Why does the definition require $\operatorname{pred}(0^n) = 0^n$?
3. Which map of @def:lmkh-ppad turns an end of a Lemke-Howson path back into an equilibrium?
:::
