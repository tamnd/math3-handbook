---
title: A gap is a lower bound
---

## The first gap

An instance of [[max-three-sat|**MAX-3SAT**]] is a list of $m \geq 1$ clauses, which may repeat. Each clause has one, two or three literals on different variables. A solution is an assignment, and its value is the number of satisfied clauses.

::: theorem thm:inap-max-three-sat (MAX-3SAT has no scheme) {lean="none: rests on the PCP theorem, which is not in Mathlib"}
Let $\varepsilon_0$ be a positive rational number that is at most the constant $\varepsilon$ of @cor:pcpg-max-three-sat. If $\mathrm{P} \neq \mathrm{NP}$, then no approximation algorithm for MAX-3SAT has a constant ratio $\rho > 1 - \varepsilon_0$. This holds also for the instances in which each clause has exactly three literals. So MAX-3SAT has no polynomial-time approximation scheme.
:::

::: proof
Let $A$ be such an algorithm, let $B \in \mathrm{NP}$, and let $x \mapsto \varphi_x$ be the function of the corollary for $B$. Let $m$ be the number of clauses of $\varphi_x$. Run $A$ on $\varphi_x$, and answer "yes" if the assignment satisfies more than $(1 - \varepsilon_0) m$ clauses. For $x \in B$ the optimum is $m$, so $A$ satisfies at least $\rho m > (1 - \varepsilon_0) m$ clauses. For $x \notin B$ no assignment satisfies more than $(1 - \varepsilon_0) m$ clauses. So $B \in \mathrm{P}$. A scheme gives the ratio $1 - \varepsilon_0/2$ for the fixed error $\varepsilon_0/2$.
:::

The constant is tiny: $\varepsilon_0 < 10^{-7}$. A random assignment satisfies the part $\frac78$ of the clauses with three literals on average (@exr:inap-random-assignment). Section 12.7 states a theorem that closes this wide space.

::: example ex:inap-eight-clauses (Seven of eight)
Take three variables $x, y, z$ and all eight clauses with three literals on them, from $x \vee y \vee z$ to $\bar x \vee \bar y \vee \bar z$. Each assignment violates exactly one clause: the one in which all three literals are false. So the optimum is $7$ of $8$, for each assignment.
:::

## Reductions that keep a gap

::: definition def:inap-gap-reduction (Gap-preserving reduction) {lean="none: this library has no optimization problems with a time bound"}
Let $P$ be an NP optimization problem, and let $c(x)$ and $s(x)$ be numbers that are computed from the instance $x$ in polynomial time. The gap problem $\mathrm{Gap}_{c, s}(P)$ has these yes and no instances.

- If $P$ is a maximization problem and $s \leq c$: yes if $\mathrm{opt}(x) \geq c(x)$, and no if $\mathrm{opt}(x) < s(x)$.
- If $P$ is a minimization problem and $s \geq c$: yes if $\mathrm{opt}(x) \leq c(x)$, and no if $\mathrm{opt}(x) > s(x)$.

A [[gap-preserving-reduction|**gap-preserving reduction**]] from one gap problem to another one is a function $f$, computed in polynomial time, that sends yes instances to yes instances and no instances to no instances.
:::

A gap problem is a promise problem, and @def:pcpg-csp says what $\mathrm{NP}$-hard means for it. "It is $\mathrm{NP}$-hard to distinguish two groups" says the same. "It is $\mathrm{NP}$-hard to approximate $P$ within the ratio $\rho$" means that some $\mathrm{Gap}_{c, s}(P)$ is $\mathrm{NP}$-hard, with $s \leq \rho c$ for a maximization problem and $s \geq \rho c$ for a minimization problem. For a maximization problem the factor $F$ is the ratio $1/F$.

A gap-preserving reduction promises nothing for the instances between the two groups. It may change the quotient $s/c$, and it may turn a maximization problem into a minimization problem, as in @fig:inap-gap. If the first gap problem is $\mathrm{NP}$-hard, then so is the second one.

::: figure fig:inap-gap {fig=d14-inap-gap width=1}
From a language to a gap for MAX-3SAT, and from there to independent set and to vertex cover. The empty part between the two groups survives. For vertex cover the yes instances have the small values.
:::

::: lemma lem:inap-gap (A gap excludes a ratio) {lean="none: this library has no optimization problems with a time bound"}
Let $\mathrm{Gap}_{c, s}(P)$ be $\mathrm{NP}$-hard, and let $\mathrm{P} \neq \mathrm{NP}$. Then $P$ has no approximation algorithm with a ratio $\rho(x)$ such that $s(x) \leq \rho(x) c(x)$ for all $x$ if $P$ is a maximization problem, and $s(x) \geq \rho(x) c(x)$ for all $x$ if $P$ is a minimization problem.
:::

::: proof
Let $P$ be a maximization problem, and let $A$ be such an algorithm. On a yes instance it finds a value of at least $\rho(x) c(x) \geq s(x)$. On a no instance each value is less than $s(x)$. So we compare the value with $s(x)$ and decide the gap problem in polynomial time. For minimization turn the inequalities round.
:::

To compare all errors at once we need a stronger form of reduction. It also carries each solution back.

::: definition def:inap-apx-hard (L-reduction, APX-hard) {lean="none: this library has no optimization problems with a time bound"}
Let $P$ and $Q$ be NP optimization problems. An *L-reduction* from $P$ to $Q$ consists of two functions $f$, $g$ that are computed in polynomial time and two constants $\alpha, \beta > 0$. For each instance $x$ of $P$ the value $f(x)$ is an instance of $Q$. For each feasible solution $y$ of $f(x)$ the following two conditions hold.

1. $\mathrm{opt}_Q(f(x)) \leq \alpha \cdot \mathrm{opt}_P(x)$,
2. $g(x, y)$ is a feasible solution of $x$, and $\bigl| c_P(x, g(x, y)) - \mathrm{opt}_P(x) \bigr| \leq \beta \cdot \bigl| c_Q(f(x), y) - \mathrm{opt}_Q(f(x)) \bigr|$.

We call $Q$ [[apx-hard|**APX-hard**]] if there is an L-reduction from MAX-3SAT to $Q$.
:::

Other books define APX-hard with other kinds of reductions. In this book it is always this one [@papadimitriouyannakakis1991]. L-reductions can be composed: the constants multiply (@exr:inap-compose).

::: lemma lem:inap-l-reduction (L-reductions carry ratios back) {lean="none: this library has no optimization problems with a time bound"}
Let $(f, g, \alpha, \beta)$ be an L-reduction from $P$ to $Q$. Let $Q$ have an approximation algorithm with the ratio $1 + \varepsilon$ if it is a minimization problem, or $1 - \varepsilon$ if it is a maximization problem. Then $P$ has one with the ratio $1 + \alpha\beta\varepsilon$ or $1 - \alpha\beta\varepsilon$, if $\alpha\beta\varepsilon < 1$. So if $\mathrm{P} \neq \mathrm{NP}$, then an APX-hard problem has no algorithm with an error $\varepsilon < \varepsilon_0/(\alpha\beta)$, and no scheme.
:::

::: proof
Let $y$ be the solution of $f(x)$ that the algorithm finds. Its distance from the optimum is at most $\varepsilon\, \mathrm{opt}_Q(f(x)) \leq \alpha\varepsilon\, \mathrm{opt}_P(x)$. So the distance of $g(x, y)$ from the optimum of $x$ is at most $\alpha\beta\varepsilon\, \mathrm{opt}_P(x)$. For $P =$ MAX-3SAT and $\alpha\beta\varepsilon < \varepsilon_0$ this contradicts @thm:inap-max-three-sat.
:::

## Four problems without a scheme

::: theorem thm:inap-apx-hard (Four APX-hard problems) {lean="none: this library has no optimization problems with a time bound"}
These problems are APX-hard.

1. MAX-3SAT for formulas in which each variable is in at most $193$ clauses.
2. The largest [[independent-set|independent set]] in graphs in which each degree is at most $194$.
3. The smallest [[vertex-cover|vertex cover]] in graphs in which each degree is at most $194$.
4. MAX-CUT in graphs without loops and parallel edges.
:::

::: proof
*Plan.* We make four L-reductions. First we replace each variable by many copies and tie the copies together with an expander. Then we use the graph of the literals. A vertex cover is the complement of an independent set. At last we write "$|S|$ minus the number of edges inside $S$" as the size of a cut. Steps 2 to 4 start from the problem of an earlier step. L-reductions can be composed (@exr:inap-compose), so each of the four problems gets one from MAX-3SAT.

*Step 1, few occurrences.* Let $\varphi$ have $m$ clauses. An assignment and its opposite together satisfy each clause at least once, so $\mathrm{opt}(\varphi) \geq m/2$. Let the variable $x$ be in $k \geq 1$ clauses. Replace it by $k$ copies, one for each of these clauses. Take the $32$-regular expander $H_k$ of @cor:bppr-expander-every-size on the copies. For each edge $x_i x_j$ of $H_k$ that is no loop write three times the two clauses
$$
\bar x_i \vee x_j, \qquad x_i \vee \bar x_j .
$$
Both are satisfied if $x_i = x_j$, and exactly one is violated if $x_i \neq x_j$. The new formula $\varphi'$ has the $m$ old clauses, now with copies, and $E'$ new ones. A copy is in one old clause and in at most $3 \cdot 2 \cdot 32 = 192$ new ones. The graph $H_k$ has at most $16k$ edges, and the numbers $k$ have a sum of at most $3m$, so $E' \leq 6 \cdot 16 \cdot 3m = 288m$.

Let $y$ be an assignment of $\varphi'$. Give all copies of $x$ the value that most of them have, and one of the two values if there are equally many. Let $S \neq \emptyset$ be the set of the copies that change, so $|S| \leq k/2$. By @cor:bppr-edge-expansion with $\lambda(H_k) \leq 24 + 5\sqrt2$, at least
$$
\frac{32 - 24 - 5\sqrt2}{2}\, |S| > 0.46\, |S|
$$
edges leave $S$. Each of them had three violated clauses, so more than $|S|$ new clauses become satisfied, and no new clause becomes violated. At most $|S|$ old clauses become violated. So the value does not fall. At the end all copies agree, and the common values are an assignment $g(y)$ of $\varphi$ with
$$
c(g(y)) + E' \geq c'(y) .
$$
For a best $y$ this gives $\mathrm{opt}(\varphi') \leq \mathrm{opt}(\varphi) + E'$. Equality holds, since an assignment of $\varphi$ can be copied. So $\mathrm{opt}(\varphi) - c(g(y)) \leq \mathrm{opt}(\varphi') - c'(y)$, and $\beta = 1$. Moreover $\mathrm{opt}(\varphi') \leq 289m \leq 578\, \mathrm{opt}(\varphi)$, so $\alpha = 578$.

*Step 2, independent set.* Let $\varphi$ be a formula as in part 1 with $m$ clauses. The graph $G_\varphi$ has a vertex for each pair of a clause and a literal in it. Two vertices are joined if they are in the same clause, or if their literals are $x$ and $\bar x$ for some variable $x$. A vertex has at most $2$ neighbours in its clause and at most $192$ others.

Let $S$ be an independent set. It has no opposite literals, so some assignment makes all its literals true. It has at most one vertex in each clause, so this assignment satisfies at least $|S|$ clauses. Conversely, from an assignment with the value $k$ choose one true literal in each satisfied clause. This is an independent set with $k$ vertices. So the optima are equal, and $\alpha = \beta = 1$.

*Step 3, vertex cover.* Use the same graph $G_\varphi$ with its vertex set $V$. By @prop:npc-cover-independent a set $C$ is a vertex cover if and only if $V \setminus C$ is independent. Let $a$ be the size of a largest independent set. Then the least vertex cover has $|V| - a$ vertices, and
$$
|C| - (|V| - a) = a - |V \setminus C| ,
$$
so $\beta = 1$ by step 2. We have $|V| \leq 3m \leq 6\, \mathrm{opt}(\varphi)$ and $a = \mathrm{opt}(\varphi)$. So $|V| - a \leq 5\, \mathrm{opt}(\varphi)$, and $\alpha = 5$.

*Step 4, MAX-CUT.* Let $G = (V, E)$ be a graph as in part 2. The graphs of step 2 have $V \neq \emptyset$, since $m \geq 1$. Let $a$ be the size of a largest independent set, and let $d = 194$. Write $d_u$ for the degree of $u$. Build a graph $H$ from $G$ with two new vertices $s$, $s'$.

- If $d_u < 2$, add $2 - d_u$ edges $us$. If $d_u > 2$, add $d_u - 2$ edges $us'$. Let $D$ be the number of all these edges $us'$.
- Add $D$ edges $ss'$.

Take a cut in which $s$ and $s'$ are on different sides, and let $S \subseteq V$ be the set of the old vertices opposite to $s$. Let $e(S)$ be the number of edges of $G$ inside $S$. The edges of $G$ in the cut are $\sum_{u \in S} d_u - 2e(S)$. The edges $us$ are cut for $u \in S$, and the edges $us'$ for $u \notin S$. So the cut has
$$
D + \sum_{u \in S} (2 - d_u) + D + \sum_{u \in S} d_u - 2e(S) = 2D + 2\bigl(|S| - e(S)\bigr)
$$ {#eq:inap-cut-independent}
edges. If $s$ and $s'$ are on the same side, move $s'$ to the other side. This loses at most $D$ edges and wins $D$, so we can always assume that they are on different sides. Remove one end of each edge inside $S$. An independent set of at least $|S| - e(S)$ vertices is left. So the largest cut of $H$ has $2D + 2a$ edges, and a cut with $r$ edges fewer gives an independent set with at least $a - r/2$ vertices.

The graph $H$ has parallel edges. Replace each edge $uv$ of $H$ by a path $u, p, q, v$ with two new vertices. This gives a graph $H'$ without parallel edges. If $u$ and $v$ are on different sides, then at most $3$ of the three edges are cut, and this is possible. If they are on the same side, then at most $2$ are cut, and this is possible too. So the largest cut of $H'$ is larger by $2|E_H|$ than the one of $H$. A cut of $H'$ that misses the optimum by $r$ gives a cut of $H$ that misses it by at most $r$. Together $\beta = \frac12$.

It remains to compare the optima. There are at most $d|V|/2$ edges of $G$, at most $d|V|$ edges to $s$ or $s'$, and $D \leq d|V|$. So $\mathrm{opt}(H') \leq 3|E_H| \leq \frac{15d}{2} |V|$. Put vertices into a set one after the other, and remove each time the neighbours. This gives an independent set with at least $|V|/(d + 1)$ vertices. So $\mathrm{opt}(H') \leq \frac{15d(d + 1)}{2}\, a$. The constant $\alpha = \frac{15d(d+1)}{2}$ is large, but it is a constant.

*Exact values.* Let $\varphi$ have $m$ clauses, and apply steps 1, 2 and 4 one after the other. Then the largest cut of $H'$ has $2D + 2(\mathrm{opt}(\varphi) + E') + 2|E_H|$ edges. So $\varphi$ is satisfiable if and only if $H'$ has a cut with $2D + 2(m + E') + 2|E_H|$ edges. Hence the decision form of MAX-CUT is $\mathrm{NP}$-complete.
:::

For @ex:inap-eight-clauses the graph $G_\varphi$ has $24$ vertices, and each of them has $2 + 4 = 6$ neighbours. Its largest independent sets have $7$ vertices, and its smallest vertex covers have $17$.

::: pitfall pit:inap-complement (The complement needs a large optimum)
A vertex cover is the complement of an independent set, but this does not carry ratios in general. In the complete graph with $n$ vertices the least vertex cover has $n - 1$ vertices, and all $n$ vertices are a cover that is almost as small. Its complement is the empty independent set, which is a useless one. The L-reduction works because the largest independent set is a fixed part of all vertices. In step 3 this follows from $\mathrm{opt}(\varphi) \geq m/2$ and $|V| \leq 3m$: at least one sixth of the vertices is independent.
:::

::: check chk:inap-gaps
1. A graph family has yes instances with a vertex cover of at most $\frac23 n$ vertices, and in the no instances each vertex cover has more than $\frac34 n$ vertices. Which ratios does @lem:inap-gap exclude, if the gap problem is $\mathrm{NP}$-hard?
2. In step 1, where does the proof use that each pair of clauses is written three times?
3. Compute @eq:inap-cut-independent for the triangle with $S = \{u\}$ and with $S = \{u, v\}$.
:::
