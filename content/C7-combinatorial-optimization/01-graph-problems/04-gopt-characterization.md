---
title: A certificate for "no"
---

## Two answers, two certificates

Four persons apply for four jobs, and each person can do some of the jobs. Can all of them get a job, each a different one? This asks for a [[perfect-matching|perfect matching]] in a [[bipartite-graph|bipartite graph]]. @fig:gopt-certificates has two such graphs. Try to find a perfect matching in each of them.

::: figure fig:gopt-certificates {fig=c7-gopt-certificates width=0.85}
Two bipartite graphs with persons 1 to 4 and jobs a to d. Left: the thick edges are a perfect matching. Right: the persons 1, 2 and 3, drawn as squares, know only the jobs a and b, also drawn as squares. Three persons cannot share two jobs, so no perfect matching exists.
:::

If the answer is "yes", a friend convinces you with the four edges of a matching. You check that they are in the graph and that no two of them share an end. If the answer is "no", the friend could show you the 24 ways to give four jobs to four persons, and an error in each of them. For thirty persons this is hopeless. The right graph has a better argument. Three persons have together only two possible jobs. This is a certificate for "no", and you check it in a few steps.

Does each "no" have such a short argument? For bipartite graphs it does. Hall's theorem (@thm:hall) says: if no matching covers the side $X$, then some set $S \subseteq X$ has fewer than $\lvert S \rvert$ neighbors. So an algorithm can always hand you something that you can check without trust in the algorithm.

::: definition def:gopt-good-characterization (Good characterization) {lean="none: Mathlib has no complexity class NP"}
A question with the answers "yes" and "no" has a **good characterization** if there are two polynomial algorithms, a checker for "yes" and a checker for "no", such that

1. for each instance with the answer "yes" there is a certificate of polynomial size that the first checker accepts, and for no other instance;
2. for each instance with the answer "no" there is a certificate of polynomial size that the second checker accepts, and for no other instance.
:::

In the words of D12, the question is in NP and also in coNP (@def:npc-class-np, @def:npc-class-conp). The definition says that short certificates exist. It does not say how to find them.

Each question in P has a good characterization: the checker ignores the certificate and solves the instance. The converse is an open question. Nobody has a proof that each question with a good characterization has a polynomial algorithm, and nobody has a proof of the opposite. For many problems of this volume a good characterization came before a polynomial algorithm, or together with one. But it is only a hint. The question if an integer has a divisor between 2 and $t$ has a good characterization, and no polynomial algorithm for it is known.

## Values

An optimal value gives questions of this kind. Is there a feasible set of cost at most $t$? A feasible set is the certificate for "yes", if a polynomial algorithm can test the rule of the family. For "no" we need an argument that each feasible set costs more than $t$. In @sec:gopt-opening you saw such arguments for the route, the network and the pairs.

A theorem that equates a maximum with a minimum gives certificates for all instances at once. For example, in a bipartite graph the largest size $\nu(G)$ of a matching equals the smallest size $\beta(G)$ of a vertex cover (@thm:konig). If somebody claims that there is no matching with $t + 1$ edges, a vertex cover with $t$ vertices proves it. The checker tests each edge once.

For the tour no such theorem is known. A tour of 38 km is a certificate for "there is a tour of at most 38 km". For "there is no tour of at most 37 km" nobody knows a kind of short certificate that works for each map. If there were one, then NP and coNP would be equal. The reason is that the problem is [[np-complete|NP-complete]]. Through the reduction, a certificate for the "no" of the tour would give one for the "no" of each problem in NP. Most experts do not expect this.

## Systems of inequalities

Linear inequalities have a good characterization, and Chapter 2 builds on it. Look at the system
$$
3x + y \le 4, \qquad -x - 2y \le -5, \qquad -x + y \le 1 .
$$
Has it a solution? Multiply the first inequality by 3, the second by 4, the third by 5, and add them. The left side is $(9 - 4 - 5) x + (3 - 8 + 5) y = 0$, and the right side is $12 - 20 + 5 = -3$. So a solution would give $0 \le -3$. There is no solution, and the three multipliers $(3, 4, 5)$ are the certificate.

By the lemma of Farkas such multipliers exist for each system without a solution (@cor:cvxs-farkas-inequalities). One question is left. Are there multipliers with short numbers? And if the system has a solution, is there one with short numbers? The next lemma answers both questions.

::: lemma lem:gopt-short-solution (A short nonnegative solution) {lean="none: Mathlib has no bound for the size of the solutions of a linear system"}
Let $M$ be a rational $p \times q$ matrix and $d \in \mathbb{Q}^p$. If the system $Mw = d$, $w \ge 0$ has a real solution, then it has a rational solution with at most $p$ nonzero coordinates, and each of these is a quotient of two subdeterminants of $[M \mid d]$. In particular its size is at most a polynomial in the size of $M$ and $d$.
:::

::: proof
If $d = 0$, take $w = 0$. Let $d \ne 0$. The system says that $d$ is a combination of the columns of $M$ with nonnegative coefficients. By the theorem of Carathéodory for cones (@lem:cvxs-caratheodory-cone), $d$ is such a combination of linearly independent columns. Let there be $k$ of them. Then $k \le p$, and $k$ rows of these columns form an invertible matrix $M'$. The $k$ coefficients solve the square system with the matrix $M'$ and the same rows of $d$. By Cramer's rule (@cor:cramer) they are quotients of subdeterminants of $[M \mid d]$, and so they are rational. All other coordinates are 0.

For the size, multiply $M$ and $d$ by the product of all their denominators. The solutions stay the same, the entries are now integers with a polynomial number of bits, and @eq:gopt-det-size bounds the subdeterminants.
:::

::: proposition prop:gopt-lp-certificate (Certificates for a system of inequalities) {lean="none: Mathlib has no bound for the size of the solutions of a linear system"}
Let $A$ be a rational $m \times n$ matrix, $b \in \mathbb{Q}^m$, and $L$ the size of $A$ and $b$. There is a polynomial $q$, the same for all $A$ and $b$, such that exactly one of these two cases occurs.

1. There is a vector $x \in \mathbb{Q}^n$ of size at most $q(L)$ with $Ax \le b$.
2. There is a vector $u \in \mathbb{Q}^m$ of size at most $q(L)$ with $u \ge 0$, $A^{\mathsf T} u = 0$ and $b^{\mathsf T} u = -1$, and at most $n + 1$ coordinates of $u$ are not 0.

So the question "Does $Ax \le b$ have a solution?" has a good characterization for rational data.
:::

::: proof
Both cases cannot occur together, because $u \ge 0$ and $Ax \le b$ would give $0 = u^{\mathsf T} A x \le u^{\mathsf T} b = -1$.

*Case 1.* Let $Ax \le b$ have a real solution $x$. Write $x = y - z$ with $y, z \ge 0$, and let $s = b - Ax \ge 0$. Then $w = (y, z, s)$ solves
$$
[\,A \mid -A \mid I\,]\, w = b, \qquad w \ge 0 .
$$
By @lem:gopt-short-solution this system has a short solution $(y', z', s')$. Put $x' = y' - z'$. Then $A x' = b - s' \le b$, and $x'$ is short.

*Case 2.* Let $Ax \le b$ have no solution. By @cor:cvxs-farkas-inequalities there is a vector $u \ge 0$ with $A^{\mathsf T} u = 0$ and $b^{\mathsf T} u < 0$. Divide $u$ by $-b^{\mathsf T} u$, so that $b^{\mathsf T} u = -1$. Now $u$ is a nonnegative solution of a system with $n + 1$ equations, the matrix $\begin{bmatrix} A^{\mathsf T} \\ b^{\mathsf T} \end{bmatrix}$ and the right side $(0, \dots, 0, -1)$. Apply @lem:gopt-short-solution again.

A checker for each case multiplies matrices with short entries and compares, which takes polynomial time.
:::

The proof puts no condition on the shape of the solution set. For example, the single inequality $x_1 + x_2 \le 1$ describes a half-plane, which has no corner. The trick with $x = y - z$ finds a short solution there too.

In the example, $b^{\mathsf T} u = -3$ for $u = (3, 4, 5)$, so the vector of the proposition is $(1, \frac43, \frac53)$. All three multipliers are needed, and $n + 1 = 3$.

With integer unknowns the situation changes. A system $Ax \le b$ with $x \in \mathbb{Z}^n$ can have a rational solution and no integer solution, and then no vector $u$ as in case 2 exists. For integer systems a short certificate for "no" is not known. In @exr:gopt-integer-np you show the easy half: with a bound on the unknowns, "yes" has a short certificate.

::: check chk:gopt-characterization
1. In the right graph of @fig:gopt-certificates, which vertex cover with three vertices shows that no matching has four edges?
2. Find a certificate for "no" for the system $x + y \le 1$, $-x \le -1$, $-y \le -1$.
3. A program says "there is no perfect matching" and gives no reason. What do you ask for, if the graph is bipartite?
:::
