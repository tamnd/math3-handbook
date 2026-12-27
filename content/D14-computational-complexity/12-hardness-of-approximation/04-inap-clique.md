---
title: Cliques
---

By @thm:inap-apx-hard the largest independent set cannot be found up to a small constant factor, if $\mathrm{P} \neq \mathrm{NP}$. The same holds for the largest [[clique|clique]], which is an independent set of the complement graph (@prop:npc-independent-clique). For cliques the gap can be made much wider. We ask not for one clause but for many clauses at once, and we save random bits with a walk on an [[expander-graph|expander]].

## Walks that never leave a set

Let $S$ be a set with the part $\mu$ of all vertices. The chance that $t + 1$ independent vertices are all in $S$ is $\mu^{t+1}$. The next lemma says that a random walk is almost as good. A walk on a $d$-regular graph costs only $\log_2 d$ random bits for each step, while a new vertex costs $\log_2 n$ bits. The number $\lambda(G)$ is the one of @sec:bppr-walks.

::: lemma lem:inap-expander-walk (A walk in a set) {lean="none: the spectral bound for a walk is not in Mathlib"}
Let $G$ be a $d$-regular graph with $n$ vertices, where loops and parallel edges are allowed, and let $\lambda(G) \leq \lambda \leq d$. Let $S$ be a set of $\mu n$ vertices. Start in a uniformly random vertex $X_0$ and make $t \geq 0$ steps of the random walk to $X_1, \dots, X_t$. Then
$$
\Pr[X_0, X_1, \dots, X_t \in S] \leq \mu \Bigl( \mu + \frac{\lambda}{d} (1 - \mu) \Bigr)^t .
$$
:::

The idea: a walk that must stay in $S$ is a power of the matrix of $G$ with all rows and columns outside $S$ set to $0$. The eigenvalues of this smaller matrix are bounded by the factor in the lemma.

::: proof
Let $W = \frac1d A$ for the adjacency matrix $A$ of $G$, and let $P$ be the diagonal matrix with $1$ at the vertices of $S$ and $0$ elsewhere. Let $\mathbf{1}$ be the vector with all entries $1$. A walk from $u$ to $v$ in $t$ steps that stays in $S$ has the probability $\bigl( (PWP)^t \bigr)_{uv}$ if $u, v \in S$. So with $z = P\mathbf{1}$ and $M = PWP$ the probability of the lemma is
$$
\frac1n \langle M^t z, z \rangle \leq \frac1n c^t \|z\|^2 = c^t \mu ,
$$
where $c$ is the largest absolute value of an eigenvalue of the symmetric matrix $M$. By @thm:rayleigh $c = |\langle Mf, f \rangle|$ for some $f$ with $\|f\| = 1$. The number $\langle Mf, f \rangle = \langle W P f, P f \rangle$ does not change if we replace $f$ by $Pf$, and $\|Pf\| \leq 1$. So it is enough to bound $|\langle Wf, f \rangle|$ for vectors $f$ of length $1$ that are $0$ outside $S$.

Write $f = \frac{b}{\sqrt n} \mathbf{1} + h$ with $h$ orthogonal to $\mathbf{1}$. Then $b = \frac{1}{\sqrt n} \sum_{v \in S} f_v$ and $\|h\|^2 = 1 - b^2$. By @thm:orth-cauchy-schwarz
$$
b^2 \leq \frac1n |S| \sum_{v \in S} f_v^2 = \mu .
$$
We have $W\mathbf{1} = \mathbf{1}$, and $|\langle Wh, h \rangle| \leq \frac{\lambda}{d} \|h\|^2$. Therefore
$$
|\langle Wf, f \rangle| \leq b^2 + \frac{\lambda}{d}(1 - b^2) = \frac{\lambda}{d} + \Bigl(1 - \frac{\lambda}{d}\Bigr) b^2 \leq \frac{\lambda}{d} + \Bigl(1 - \frac{\lambda}{d}\Bigr) \mu .
$$
The right side is $\mu + \frac{\lambda}{d}(1 - \mu)$.
:::

::: example ex:inap-walk (Three steps on nine vertices)
Take the graph $G_3$ of @def:bppr-gabber-galil. It is $8$-regular on the nine pairs $(x, y)$ modulo $3$, and $\lambda(G_3) = 4.606$ (@sec:bppr-gabber-galil). Let $S$ be the set of the four pairs with $x \neq 0$ and $y \neq 0$. There are $9 \cdot 8^3 = 4608$ walks with three steps, and a count gives $524$ that stay in $S$. This is the part $0.1137$. The lemma gives the bound $0.1984$. For four independent vertices the chance is $(4/9)^4 = 0.0390$ (@fig:inap-walk).
:::

::: figure fig:inap-walk {fig=d14-inap-walk width=0.95}
Left: the nine vertices of $G_3$ and a walk with three steps that stays in $S$. Right: the part of the walks with $t$ steps that stay in $S$, the bound of @lem:inap-expander-walk, and the chance for independent vertices.
:::

## A graph of walks

First look at a graph without walks. Its vertices are the pairs of a clause and an assignment of the variables *of this clause* that satisfies it. Join two vertices if the clauses are different and the assignments agree on all common variables. A clique has at most one vertex for each clause, and its assignments fit together to one assignment. So the largest clique has as many vertices as one assignment can satisfy clauses.

::: example ex:inap-clique (Three clauses)
For the clauses $x \vee y$, $\bar y \vee z$ and $\bar x \vee z$ each clause has three satisfying assignments, so the graph has nine vertices. It has $13$ edges and three triangles. The triangles are the three satisfying assignments $xyz = 011$, $101$ and $111$. One of them is drawn in @fig:inap-clique.
:::

::: figure fig:inap-clique {fig=d14-inap-clique width=0.8}
The graph of @ex:inap-clique. Each group of three belongs to a clause. The heavy triangle is the assignment $x = 1$, $y = 0$, $z = 1$.
:::

This graph has only the gap $1$ against $1 - \varepsilon_0$. Now replace a clause by a walk through $t + 1$ clauses.

::: theorem thm:inap-clique (A power of the number of vertices) {lean="none: rests on the PCP theorem, which is not in Mathlib"}
There is a constant $\delta > 0$ such that for each $A \in \mathrm{NP}$ there is a function, computed in polynomial time, that sends $x$ to a graph $G$ with $N \geq 1$ vertices and a number $a$ with these properties. If $x \in A$, then $G$ has a clique with $a$ vertices. If $x \notin A$, then each clique of $G$ has fewer than $a/N^\delta$ vertices.

So if $\mathrm{P} \neq \mathrm{NP}$, then no approximation algorithm finds cliques with the ratio $N^{-\delta}$ in graphs with $N$ vertices.
:::

::: proof
*Plan.* The vertices are walks with $t \approx \log_2 m$ steps on an expander whose vertices are the $m$ clauses, together with an assignment that satisfies all clauses on the walk. A clique with many vertices gives an assignment for which many walks stay in the set of the satisfied clauses. The lemma bounds the number of these walks.

*The graph.* Let $\varphi_x$ be the formula of @cor:pcpg-max-three-sat with $m$ clauses, and let $H_m$ be the $32$-regular expander of @cor:bppr-expander-every-size on the clauses. Number the $32$ edge ends at each clause. Let $t = \lceil \log_2 m \rceil$. A walk is given by its first clause and $t$ numbers from $1$ to $32$, so there are $a = m \cdot 32^t$ walks. The vertices of $G$ are the pairs $(w, \tau)$. Here $w$ is a walk, and $\tau$ is an assignment of the variables in the clauses on $w$ that satisfies all these clauses. Two vertices $(w, \tau)$ and $(w', \tau')$ are joined if $w \neq w'$ and $\tau$, $\tau'$ agree on all common variables.

*The size.* Each clause has seven satisfying assignments of its three variables, and $\tau$ is fixed by its parts on the $t + 1$ clauses of $w$. Since $m \leq 2^t$,
$$
N \leq m \cdot 32^t \cdot 7^{t+1} \leq 7 \cdot 448^t \leq 448^{t+1} .
$$
The number $448^t$ is at most $448\, m^{8.81}$, so the graph is computed in polynomial time.

*Cliques and assignments.* Let $y$ be an assignment of all variables, and let $S_y$ be the set of the clauses that it satisfies. The walks that stay in $S_y$, each with the restriction of $y$, are a clique. Conversely, a clique has at most one vertex for each walk, and its partial assignments are parts of one assignment $y$. All its walks stay in $S_y$. So the largest clique has as many vertices as the largest number, over all $y$, of the walks that stay in $S_y$.

*The two cases.* If $x \in A$, then some $y$ satisfies all clauses, and there is a clique with $a$ vertices. Let $x \notin A$. If $G$ has no vertex, output one vertex and $a = 2$ instead. Otherwise $\mu = |S_y|/m \leq 1 - \varepsilon_0$ for each $y$. With $\lambda = 24 + 5\sqrt2$ and $d = 32$ the lemma has the factor
$$
\mu + \frac{\lambda}{d}(1 - \mu) = 1 - \frac{8 - 5\sqrt2}{32}(1 - \mu) \leq 1 - \frac{8 - 5\sqrt2}{32}\, \varepsilon_0 = \beta < 1 .
$$
Also $\mu \leq 1 - \varepsilon_0 < \beta$. So fewer than $a \beta^{t+1}$ walks stay in $S_y$. Let $\delta > 0$ be a rational number with $\delta \leq \ln(1/\beta)/\ln 448$. Then $\beta^{t+1} \leq (448^{t+1})^{-\delta} \leq N^{-\delta}$.

The last sentence of the theorem is @lem:inap-gap with $c = a$, $s = a/N^\delta$ and $\rho = N^{-\delta}$. For $\delta = p/q$ the comparison $K < a/N^\delta$ is the comparison $K^q N^p < a^q$ of integers.
:::

The number of steps is the point where both demands meet. With a constant number of steps the gap stays constant. With more than about $\log m$ steps the graph gets too large. With independent clauses instead of a walk, $\log_2 m$ clauses would give $m^{\log_2 m}$ choices, which is no polynomial.

The constant $\delta$ is tiny. It can be replaced by each number below $1$: for each $\varepsilon > 0$ it is $\mathrm{NP}$-hard to approximate the largest clique within the factor $N^{1 - \varepsilon}$. Håstad found this with a randomized reduction [@hastad1999], and Zuckerman removed the random bits [@zuckerman2007]. We state this without proof. A single vertex is a clique and has the ratio $1/N$. So if $\mathrm{P} \neq \mathrm{NP}$, no approximation algorithm is better than this answer by a factor $N^\varepsilon$ on all graphs. There is also a short way from one constant ratio to all of them, by products of a graph with itself (@exr:inap-clique-product).

::: check chk:inap-clique
1. What does @lem:inap-expander-walk say for $t = 0$, and for $\lambda = d$? Give a graph and a set $S$ for which the bound with $\lambda = d$ is reached.
2. Why are two vertices with the same walk never joined in the graph of @thm:inap-clique? What would go wrong with such edges?
3. How many vertices does the graph without walks have for the eight clauses of @ex:inap-eight-clauses, and how large is its largest clique?
:::
