---
title: Valiant's theorem
---

L. G. Valiant proved in 1979 that the permanent is as hard as each function in $\mathrm{\#P}$ [@valiant1979]. This section proves it for integer entries. @sec:shrp-zero-one then removes all entries except $0$ and $1$.

::: theorem thm:shrp-valiant (Valiant, integer entries) {lean="none: Mathlib has the permanent, but no reductions in polynomial time"}
Let $\varphi$ be a formula with $n$ variables and $m \geq 1$ clauses of three literals each, and let $s$ be the number of its satisfying assignments. In polynomial time one can compute a square matrix $M_\varphi$ with at most $19m + n$ rows and entries in $\{-1, 0, 1, 2, 3\}$ such that
$$ \operatorname{perm} M_\varphi = 4^{3m} \, s . $$ {#eq:shrp-valiant}
So the permanent of integer matrices is #P-hard.
:::

In this theorem a clause may contain a literal twice, or a variable and its negation. So $x \vee y \vee y$ can stand for a clause with two literals. The number $n$ counts all variables, also those that occur in no clause.

By @prop:shrp-covers we need a directed graph whose cycle covers have the total weight $4^{3m} s$. The plan has four steps.

1. For each variable we draw a graph with exactly two cycle covers, "true" and "false".
2. For each clause we draw a graph with three special arcs, one for each literal. It has a cycle cover for each choice of the special arcs, except for all three.
3. A junction joins a special arc of a clause to an arc of a variable. It permits only covers that use exactly one of the two arcs, and it multiplies their weight by $4$.
4. So a cover of weight not $0$ is an assignment, and the special arcs that it uses belong to the false literals. No clause may have three false literals.

## Variables and clauses

Let the literal $x$ occur at $p$ places in $\varphi$ and $\neg x$ at $q$ places. If a clause contains $x$ twice, these are two places. The *variable graph* of $x$ has a base vertex and two cycles through it (@fig:shrp-variable). The *true cycle* has $p$ arcs, one for each place of $x$. The *false cycle* has $q$ arcs, one for each place of $\neg x$. All vertices except the base have loops. If $p = 0$, the true cycle is a loop at the base that belongs to no place, and the same holds for $q = 0$. For $p = 1$ the cycle is a loop at the base too, but it belongs to the place.

::: figure fig:shrp-variable {fig=d14-shrp-variable width=1}
The graph of a variable with $p = 3$ and $q = 2$, and its two cycle covers. The base has no loop.
:::

::: lemma lem:shrp-variable (Two covers) {lean="none: a small graph; the proof is one paragraph"}
A variable graph has exactly two cycle covers. One consists of the true cycle and the loops on the false cycle, the other of the false cycle and the loops on the true cycle.
:::

::: proof
The cover contains one arc from the base. Let it be the first arc of the true cycle. Its end is not the base unless the cycle has one arc, so this end does not use its loop, and the cover contains the next arc of the cycle. This goes on until the base is reached. A vertex on the false cycle cannot be reached from the base now. So the first one uses its loop, then the second one, and so on. The same holds with the cycles exchanged.
:::

The *clause graph* has the vertices $1, 2, 3$ and a centre $4$. Its inner arcs are $1 \to 2$ and $2 \to 1$, and $i \to 4$ and $4 \to i$ for $i = 1, 2, 3$. There are also three outer arcs $e_1$ from $1$ to $2$, $e_2$ from $2$ to $3$, and $e_3$ from $3$ to $1$ (@fig:shrp-clause). So there are two arcs from $1$ to $2$, an inner one and $e_1$.

::: figure fig:shrp-clause {fig=d14-shrp-clause width=0.95}
Left: the graph of a clause, with inner arcs in black and the three outer arcs in colour. Right: the only cycle cover that contains $e_2$ and no other outer arc.
:::

::: lemma lem:shrp-clause (Every choice but one) {lean="none: a table with eight rows for a graph with four vertices"}
For each set $F \subseteq \{e_1, e_2, e_3\}$ with $F \neq \{e_1, e_2, e_3\}$ there is exactly one cycle cover of the clause graph whose outer arcs are those in $F$. There is no cover that contains all three.
:::

::: proof
If a cover contains all three outer arcs, they form a cycle through $1, 2, 3$. Then the centre must have a loop, but it has none. The table for the other seven sets is @exr:shrp-clause-table. We show one case, $F = \{e_2\}$. The vertex $3$ is reached by $e_2$ from $2$. Its only inner arc leads to $4$. The vertex $1$ must be left by $1 \to 2$ or $1 \to 4$. But $4$ is already reached from $3$, so the arc is $1 \to 2$, and $4 \to 1$ closes the cycle.
:::

We take all variable graphs and all clause graphs together and call this graph $G_0$. Each of the $3m$ places in $\varphi$ gives a pair of arcs in $G_0$: an outer arc $e$ of its clause, and an arc $f$ of its variable. No arc belongs to two pairs.

::: lemma lem:shrp-good-covers (Assignments are covers) {lean="none: a bijection between assignments and covers of a graph from a formula"}
The number of cycle covers of $G_0$ that contain exactly one arc of each pair is $s$.
:::

::: proof
Let $C$ be such a cover. By @lem:shrp-variable it contains the true cycle or the false cycle of each variable. This defines an assignment. The arc $f$ of a place is in $C$ exactly if the literal at this place is true. So $C$ contains the outer arc $e$ exactly if the literal is false. By @lem:shrp-clause no clause has three false literals, so the assignment satisfies $\varphi$. Conversely, a satisfying assignment determines the cover on the variable graphs, and so the outer arcs that are used. In each clause they are not all three, so there is exactly one way to continue the cover.
:::

## The junction

Now we replace each pair by a graph with four vertices $1, 2, 3, 4$ and the weights
$$ X = \begin{pmatrix} 0 & 1 & -1 & -1 \\ 1 & -1 & 1 & 1 \\ 0 & 1 & 1 & 2 \\ 0 & 1 & 3 & 0 \end{pmatrix} . $$ {#eq:shrp-junction}
Let the pair consist of $e$ from $u$ to $u'$ and $f$ from $v$ to $v'$. Remove both arcs. Add the arcs $u \to 1$ and $4 \to u'$ in the place of $e$, and $v \to 4$ and $1 \to v'$ in the place of $f$, all of weight $1$ (@fig:shrp-junction). So the way of $e$ enters the junction at $1$ and leaves it at $4$, and the way of $f$ goes in the other direction.

::: figure fig:shrp-junction {fig=d14-shrp-junction width=0.95}
A junction in the place of two arcs. The arcs of the first way are coloured, those of the second way are dashed. The numbers are the weights in $X$.
:::

Which arcs outside can a cycle cover use? Let $I \subseteq \{1, 4\}$ be the set of vertices of the junction that the cover enters from outside, and $O \subseteq \{1, 4\}$ the set of vertices from which it leaves. The vertices in $O$ have their outgoing arc, and the vertices in $I$ their incoming arc. So the cover inside the junction selects one entry of $X$ in each row that is not in $O$ and in each column that is not in $I$. The total weight of these choices is the permanent of the matrix $X(O; I)$, which is $X$ without the rows in $O$ and the columns in $I$. If $|O| \neq |I|$, there is no such choice. Six cases remain:

| What the cover does | $O$ | $I$ | $\operatorname{perm} X(O; I)$ |
| --- | --- | --- | --- |
| it does not use the arcs outside | $\emptyset$ | $\emptyset$ | $0$ |
| it uses the way of $e$ | $\{4\}$ | $\{1\}$ | $4$ |
| it uses the way of $f$ | $\{1\}$ | $\{4\}$ | $4$ |
| it goes from $u$ to $v'$ | $\{1\}$ | $\{1\}$ | $0$ |
| it goes from $v$ to $u'$ | $\{4\}$ | $\{4\}$ | $0$ |
| it uses all four arcs outside | $\{1, 4\}$ | $\{1, 4\}$ | $0$ |

::: example ex:shrp-junction (Two of the six conditions)
For the way of $e$ remove the row $4$ and the column $1$ and expand along the first row:
$$ \operatorname{perm} \begin{pmatrix} 1 & -1 & -1 \\ -1 & 1 & 1 \\ 1 & 1 & 2 \end{pmatrix} = 1 \cdot (2 + 1) - 1 \cdot (-2 + 1) - 1 \cdot (-1 + 1) = 3 + 1 - 0 = 4 . $$
If all four arcs outside are used, the rows and columns $2$ and $3$ remain, and $\operatorname{perm} \begin{pmatrix} -1 & 1 \\ 1 & 1 \end{pmatrix} = -1 + 1 = 0$. The Go test computes all six numbers.
:::

::: pitfall pit:shrp-junction-weight (Bad covers exist)
The junction does not forbid the bad cases. There are covers that go from $u$ to $v'$, and they have weights that are not $0$. Only the sum of these weights is $0$. So we must add over all covers with the same arcs outside.
:::

## All junctions together

::: proof {of=thm:shrp-valiant}
Let $G$ be the graph $G_0$ after all $3m$ replacements. We call an arc of $G$ an outside arc if it is not inside one of the junctions. Sort the cycle covers of $G$ by the set $E$ of their outside arcs. Let $E$ be a set for which each vertex outside the junctions is the start of exactly one arc in $E$ and the end of exactly one. In the junction number $j$ it determines the sets $O_j$ and $I_j$. The choices inside different junctions do not depend on each other, and all outside arcs have the weight $1$. So the covers with the set $E$ have the total weight
$$ \prod_{j=1}^{3m} \operatorname{perm} X(O_j; I_j) , $$
where a factor with $|O_j| \neq |I_j|$ is $0$. By the table this is $0$ if at least one junction is not used in the way of $e$ or of $f$. Otherwise it is $4^{3m}$.

The sets $E$ of the second kind correspond one to one to the covers of $G_0$ that contain exactly one arc of each pair: put $e$ in the place of $u \to 1$ and $4 \to u'$, and $f$ in the place of $v \to 4$ and $1 \to v'$. By @lem:shrp-good-covers there are $s$ of them. So the total weight of all cycle covers of $G$ is $4^{3m} s$. By @prop:shrp-covers this is the permanent of the matrix $M_\varphi$ of $G$.

*Size.* There are $4 \cdot 3m$ vertices in junctions and $4m$ in clause graphs. A variable graph has $1 + \max(p - 1, 0) + \max(q - 1, 0) \leq 1 + p + q$ vertices. The sum of $p + q$ over all variables is $3m$, so $G$ has at most $12m + 4m + 3m + n = 19m + n$ vertices.

*Entries.* Between two different vertices outside the junctions there is at most one arc, and the entry $2$ outside a junction occurs only for a variable in no clause: its base has two loops. All other entries are $0$, $1$ or entries of $X$.

*Hardness.* Let $f \in \mathrm{\#P}$. By @thm:shrp-sharp-sat we compute from $x$ a formula $\varphi$ with $f(x)$ satisfying assignments and $m \geq 1$ clauses of three literals. One question for $\operatorname{perm} M_\varphi$ and a division by $4^{3m}$ give $f(x)$.
:::

::: example ex:shrp-valiant-small (One clause and two clauses)
The formula $x_1 \vee x_2 \vee x_3$ has $m = 1$ and $s = 7$. Each variable has $p = 1$ and $q = 0$, so its graph is one vertex. The matrix has $12 + 4 + 3 = 19$ rows, and its permanent is $4^3 \cdot 7 = 448$.

The formula $(x_1 \vee x_2 \vee x_3) \wedge (\neg x_1 \vee \neg x_2 \vee x_3)$ is false for two of the eight assignments: the first clause for $0, 0, 0$ and the second for $1, 1, 0$. The variable $x_3$ has $p = 2$, so its graph has two vertices. The matrix has $24 + 8 + 4 = 36$ rows, and its permanent is $4^6 \cdot 6 = 24\,576$. A program that expands the permanent row by row confirms both numbers.
:::

If a formula is not satisfiable, its matrix has the permanent $0$. So already the question "is $\operatorname{perm} M = 0$?" is hard for integer matrices: it is as hard as the complement of $\mathrm{3SAT}$. For matrices without negative entries the question is easy, because it asks for a perfect matching.

::: check chk:shrp-valiant
1. What does the construction give for the formula $x_1 \vee x_1 \vee x_1$ with the one variable $x_1$? Find $p$, $q$, the number of rows and the permanent.
2. Why may the determinant not take the place of the permanent in the proof of @thm:shrp-valiant?
3. Compute $\operatorname{perm} X$ by an expansion along the first column.
:::
