---
title: Solutions
---

## Check yourself

::: answer chk:inap-opening
1. For $k \leq 9$. The algorithm finds at least $\frac{9}{10} k$ edges, and this is more than $k - 1$ exactly if $k < 10$. For $k = 10$ it may return $9$.
2. At least the part $\frac12$.
3. The least $k$ with the answer "yes" is the least length. With bisection between $0$ and the sum of all distances, polynomially many questions are enough.
:::

::: answer chk:inap-ratios
1. It must hold that $(1 - \varepsilon) \cdot 1013 > 1012$, so $\varepsilon < \frac{1}{1013}$.
2. The last step of the error bound uses $\mathrm{opt} \geq v_{\max}$. If the item with the value $v_{\max}$ does not fit, this can be false. Then the error $\varepsilon v_{\max}$ can be larger than the whole optimum.
3. No. A graph without a Hamiltonian cycle has no feasible solution, but the set of the feasible solutions must not be empty.
:::

::: answer chk:inap-gaps
1. All constant ratios $\rho \leq \frac34 : \frac23 = \frac98$.
2. In the sentence that more than $|S|$ new clauses become satisfied. The number is more than $3 \cdot 0.46 |S| > |S|$. With only two copies of each pair the bound would be $0.92 |S|$, which is not enough for the $|S|$ old clauses.
3. All degrees are $2$, so $D = 0$. For $S = \{u\}$ we get $2 (1 - 0) = 2$, and for $S = \{u, v\}$ we get $2 (2 - 1) = 2$. Both are the two edges at one vertex of the triangle.
:::

::: answer chk:inap-clique
1. For $t = 0$ it says that the first vertex is in $S$ with probability at most $\mu$, and this is an equality. For $\lambda = d$ the bound is $\mu$ for each $t$. It is reached for two disjoint copies of one graph, if $S$ is one of the copies: a walk that starts in $S$ never leaves it.
2. The two assignments have the same variables. They are different, so they do not agree on all common variables. With such edges a clique could count one walk several times, and it would not belong to one assignment.
3. It has $8 \cdot 7 = 56$ vertices. The largest clique has $7$ vertices, since one assignment satisfies at most seven clauses.
:::

::: answer chk:inap-label-cover
1. An assignment that satisfies the clause and agrees with the labels in as many variables as possible. If the labels satisfy the clause, all three edges are satisfied. If they violate it, change one variable. Then the assignment satisfies the clause, and two of the three edges are satisfied.
2. The value is $\frac12$, as in the first game of @ex:inap-label-cover.
3. Fix a labelling of $\Gamma^k$ and the edges $e_2, \dots, e_k$. The first entries of the labels are then a labelling of $\Gamma$ that depends only on the ends of $e_1$. It satisfies at most the part $\mathrm{val}(\Gamma)$ of the choices of $e_1$. Take the mean over $e_2, \dots, e_k$.
:::

::: answer chk:inap-set-cover
1. Three sets, one of each opposite pair. Such a family misses exactly one point: each coordinate of the point is fixed by one set.
2. In the mean of $X$. The random edge has the end $u$ with a probability in proportion to $d_u$. With $d_u$ copies each list $A_{u,i}$ has the same probability $1/|E|$, so the mean is the number of sets divided by $|E|$.
3. All degrees are $2$, and there are four edges, so there are $4 \cdot 2 \cdot 2 \cdot 2^2 = 64$ points.
:::

::: answer chk:inap-hastad
1. The violating assignments $xyz$ are $000$, $011$, $101$ and $110$. The clauses are $x \vee y \vee z$, $x \vee \bar y \vee \bar z$, $\bar x \vee y \vee \bar z$ and $\bar x \vee \bar y \vee z$.
2. Then $M = 18m$, and the quotient tends to $\frac{17}{18}$. This is a weaker result.
3. The graph has the variables as vertices and one edge $xy$ for each equation $x + y = 1$. An edge is cut exactly if its equation is satisfied.
:::

::: answer chk:inap-goemans-williamson
1. Take a unit vector $v$ for the vertices of one side and $-v$ for the other side. Each edge contributes its whole weight, so no value is larger. The random plane separates $v$ from $-v$ with probability one, so it finds the cut with all edges.
2. The value is $3 \cdot \frac{1 + 1/2}{2} = \frac94$. The largest cut has $2$ edges. The mean is $3 \cdot \frac{120}{180} = 2$, so the algorithm finds a best cut with probability one.
3. In the comparison: the inequality for one edge is multiplied by $w_{ij}$. For $w_{ij} < 0$ it would turn round. The bound $w(E) \leq 2\, \mathrm{maxcut}(G)$ also needs it.
:::

::: answer chk:inap-unique-games
1. Only the second one. The first one has alphabets with one and two labels. The last ones have seven and two labels.
2. The theorem has the assumption that the unique games conjecture is true. From $\mathrm{P} \neq \mathrm{NP}$ this chapter derives only the limit $\frac{16}{17} + \varepsilon$, and $0.9 < \frac{16}{17}$.
3. Take any labels on the left and uniformly random labels on the right. Each edge is satisfied with the probability $\frac1k$, so the mean of the satisfied part is $\frac1k$. Some labelling reaches the mean.
:::

::: answer chk:inap-link-semidefinite
1. $L = 3I - J$, where all entries of $J$ are $1$. The eigenvalues of $J$ are $3, 0, 0$, so those of $L$ are $0, 3, 3$. The bound is $\frac{3 \cdot 3}{4} = \frac94$.
2. Let the edge join the vertices $1$ and $2$, and take $y = (\frac12, \frac12, 0)$. On the first two coordinates $\operatorname{diag}(y) - \frac14 L$ has all four entries $\frac14$, and the rest is $0$. This is positive semidefinite. The sum $1$ is the largest cut. The largest eigenvalue of $L$ is $2$, and $\frac{n \lambda}{4} = \frac32$.
:::

## Exercises

::: solution exr:inap-half-cut
(a) Each edge is counted at the later one of its two ends. There at least half of the edges to earlier vertices are cut. The sum over all vertices is at least half of all edges.

(b) Take the cycle $1, 2, 3, 4$ and the order $1, 3, 2, 4$. Put $1$ on the first side. The vertex $3$ has no edge to $1$, so both sides are allowed, and we put it on the second side. Now $2$ and $4$ each have one neighbour on each side, and each of them cuts one edge. The result is $2$, and the cut $\{1, 3\}$, $\{2, 4\}$ has all $4$ edges.
:::

::: solution exr:inap-vertex-cover-two
At the end each edge has a common end with a chosen edge, so the output is a vertex cover. Let $r$ edges be chosen. They have no common ends, so each vertex cover needs at least $r$ vertices for them. The output has $2r$ vertices. For a graph with $r \geq 1$ disjoint edges and nothing else the least cover has $r$ vertices, and the factor is $2$.
:::

::: solution exr:inap-random-assignment
(a) A clause with three literals on different variables is false for exactly one of the eight assignments of these variables. So it is satisfied with the probability $\frac78$. Add the means.

(b) Fix the variables one after the other. For each partial assignment the mean number of satisfied clauses under a random rest is a sum of $m$ numbers that are easy to compute. A clause with a true literal gives $1$. A clause without one and with $r$ free literals gives $1 - 2^{-r}$. The mean is the average of the means for the two values of the next variable. Choose the value with the larger one. The mean never falls, and at the end it is the number of satisfied clauses. This is the method of @def:drnd-conditional-method.

(c) At least $\frac78 m > m - 1$ clauses are satisfied if $m < 8$. The number is an integer, so it is $m$.
:::

::: solution exr:inap-subset-sum
(a) This is the knapsack problem with the weights and values $w_i = v_i = a_i$ and the capacity $B$. Use @prop:inap-knapsack.

(b) If $\varepsilon < \frac1B$, then the error is less than $\varepsilon \cdot \mathrm{opt} \leq \varepsilon B < 1$, so the answer is exact. The time is polynomial in $\frac1\varepsilon > B$. But $B$ has only about $\log_2 B$ digits, so this is not polynomial in the length of the input.
:::

::: solution exr:inap-metric-tsp
Let $T$ be a minimum spanning tree and $\ell(T)$ its length. Remove one edge of a best tour. The rest is a spanning tree, so $\ell(T) \leq \mathrm{opt}$.

(a) Take each edge of $T$ twice. The graph is connected and each degree is even, so it has a closed walk that uses each edge once (@thm:euler-trail). Its length is $2 \ell(T) \leq 2\, \mathrm{opt}$. Visit the cities in the order of their first place in this walk, and return to the start. Each step of this tour replaces a part of the walk by the direct way. By the triangle inequality the tour is not longer than the walk.

(b) The number of the cities in $D$ is even (@thm:handshake). Go through a best tour and leave out all cities that are not in $D$. This gives a closed way through $D$, and its length is at most $\mathrm{opt}$. Its edges, taken alternately, are two perfect matchings of $D$ (for $|D| = 2$ it is one edge there and back). The shorter one has a length of at most $\frac12 \mathrm{opt}$. So a perfect matching $M$ of least length on $D$ satisfies $\ell(M) \leq \frac12 \mathrm{opt}$. In the graph with the edges of $T$ and $M$, parallel edges allowed, each degree is even. As in (a) we get a tour of length at most $\ell(T) + \ell(M) \leq \frac32 \mathrm{opt}$. This is the algorithm of Christofides [@vazirani2001, Chapter 3].
:::

::: solution exr:inap-small-values
Run the scheme with $\varepsilon = \frac{1}{p(|x|) + 1}$. The time is polynomial in $|x|$ and $p(|x|) + 1$, so it is polynomial in $|x|$. The value is at least $\mathrm{opt} - \varepsilon\, \mathrm{opt} > \mathrm{opt} - 1$. It is an integer, so it is the optimum.

The size of an independent set is at most the number $n$ of vertices. Finding the largest one is $\mathrm{NP}$-hard, so if $\mathrm{P} \neq \mathrm{NP}$, there is no scheme of this kind. This follows from $\mathrm{NP}$-completeness, without the PCP theorem. It does not exclude a time like $n^{1/\varepsilon}$. For knapsack the optimum can be as large as $2^{|x|}$ up to a constant in the exponent, since values are written in binary. So no such polynomial $p$ exists.
:::

::: solution exr:inap-compose
Let $(f_1, g_1)$ and $(f_2, g_2)$ be the functions. Put $f = f_2 \circ f_1$ and $g(x, y) = g_1(x, g_2(f_1(x), y))$. They are computed in polynomial time. For the optima
$$
\mathrm{opt}_R(f(x)) \leq \alpha_2\, \mathrm{opt}_Q(f_1(x)) \leq \alpha_1 \alpha_2\, \mathrm{opt}_P(x) .
$$
Let $y$ be a feasible solution of $f(x)$ with the distance $r$ from the optimum. Then $g_2(f_1(x), y)$ is a feasible solution of $f_1(x)$ with a distance of at most $\beta_2 r$, and $g(x, y)$ is one of $x$ with a distance of at most $\beta_1 \beta_2 r$.
:::

::: solution exr:inap-clique-product
(a) If $C$ is a clique of $G$, then all lists with entries in $C$ are a clique. So $\omega(G^{(k)}) \geq \omega(G)^k$. Conversely, let $K$ be a clique of $G^{(k)}$, and let $K_i$ be the set of the entries in place $i$. Two different elements of $K_i$ come from two lists that are joined, so they are joined in $G$. Hence $K_i$ is a clique, and $|K| \leq |K_1| \cdots |K_k| \leq \omega(G)^k$.

(b) Let $\varepsilon \in (0, 1)$ be given, and choose $k$ with $\rho^{1/k} \geq 1 - \varepsilon$. This is a constant for fixed $\varepsilon$. The graph $G^{(k)}$ has $n^k$ vertices and is computed in polynomial time. The algorithm finds a clique $K$ in it with $|K| \geq \rho\, \omega(G)^k$. One of the $k$ cliques $K_i$ has at least $|K|^{1/k} \geq \rho^{1/k} \omega(G) \geq (1 - \varepsilon) \omega(G)$ vertices. Output it. An independent set of a graph is a clique of its complement, so a constant ratio would give a scheme for independent sets. If $\mathrm{P} \neq \mathrm{NP}$, @thm:inap-apx-hard and @lem:inap-l-reduction exclude it.
:::

::: solution exr:inap-sqrt-colours
Let $s = \lceil \sqrt n \, \rceil$. As long as some vertex $u$ has at least $s$ neighbours without a colour, take two new colours and colour these neighbours with them. This is possible: in a proper colouring with three colours the neighbours of $u$ do not have the colour of $u$, so the graph on them has two sides. A search through each connected part finds the sides. Each round gives colours to at least $s$ vertices, so there are at most $n/s \leq s$ rounds and at most $2s$ colours.

Now each vertex has at most $s - 1$ neighbours without a colour. Colour the rest one vertex after the other with $s$ new colours. At each vertex one of them is free. Together these are at most $3s$ colours.
:::

::: solution exr:inap-greedy-cover
The two rows cover everything. A block with $2^j$ columns has $2^{j+1}$ points. Before round $i$, with $i = 1, \dots, k$, let the blocks with $2^{k-1}, \dots, 2^{k-i+1}$ columns be taken. Then each row has $1 + 2 + \dots + 2^{k-i} = 2^{k-i+1} - 1$ points left, and the largest block that is left has $2^{k-i+1}$ points. So greedy takes this block. After $k$ rounds everything is covered.

The number of points is $n = 2(2^k - 1) < 2^{k+1}$, so $k > \log_2 n - 1$. The ratio is $\frac k2 > \frac{\log_2 n - 1}{2} = \frac{\ln n}{2 \ln 2} - \frac12$, and $\frac{1}{2 \ln 2} = 0.721\dots$
:::

::: solution exr:inap-label-trivial
Give each left vertex the same letter $a$. An edge $e$ at the right vertex $v$ now asks for the label $\pi_e(a)$. Give $v$ the label that most of its edges ask for. At least the part $1/|\Sigma_V|$ of its edges ask for it. Add over all $v$.

So $\mathrm{val}(\Gamma) \geq 1/|\Sigma_V|$ always. In @cor:inap-label-cover the case $\mathrm{val}(\Gamma) \leq \eta$ is possible only if $|\Sigma_V| \geq 1/\eta$. A smaller $\eta$ needs a larger alphabet.
:::

::: solution exr:inap-full-program
(a) If some cut has all edges, then the vectors $v$ and $-v$ give the value $w(E)$, and no edge can contribute more than its weight. Conversely, let vectors have the value $w(E)$. The best value is reached, since the unit vectors are a compact set. All weights are positive, so $\langle v_i, v_j \rangle = -1$ for each edge, and hence $v_j = -v_i$. In each connected part of the graph all vectors are $v$ or $-v$ for one vector $v$. Put the vertices with $v$ on one side and those with $-v$ on the other side. All edges are cut.

(b) For the edge $ij$ with the angle $\theta$ let $r_{ij} = \frac{1 + \cos\theta}{2} = \cos^2 \frac\theta2 = \sin^2 \frac{\pi - \theta}{2}$ be the part of its weight that is missing in the program. By the hint $r_{ij} \geq \bigl( \frac{\pi - \theta}{\pi} \bigr)^2$. So the edge is not cut with the probability $1 - \frac\theta\pi \leq \sqrt{r_{ij}}$. We know $\sum w_{ij} r_{ij} \leq \varepsilon w(E)$. By @thm:orth-cauchy-schwarz
$$
\sum_{ij} w_{ij} \sqrt{r_{ij}} \leq \sqrt{w(E)} \cdot \sqrt{\textstyle\sum_{ij} w_{ij} r_{ij}} \leq \sqrt\varepsilon\, w(E) .
$$
This bounds the mean weight of the edges that are not cut.
:::

::: solution exr:inap-unique-perfect
Take a connected part of the graph and a vertex $u$ in it. For each label $a$ of $u$ do the following. Walk through the part from $u$. If a vertex has its label and an edge leads to a new vertex, then the bijection of the edge or its inverse gives the only label of the new vertex that satisfies the edge. When all vertices have labels, check all edges of the part. If all are satisfied, keep this labelling. If a labelling satisfies all edges, then it is found when $a$ is its label at $u$, since all other labels are forced.

If each part has a labelling that satisfies all its edges, then together they satisfy all edges of $\Gamma$. If some part has none, then $\mathrm{val}(\Gamma) < 1$. For each part $k$ labels are tried, so the time is polynomial. The parts are independent of each other. For $k$ labels and $r$ parts we try $rk$ choices and not $k^r$.
:::

::: solution exr:inap-max-two-sat
*The gadget.* Fix the values of $a, b, c$, and let $j$ of them be true. The first three clauses give $j$. The clauses $\bar a \vee \bar b$, $\bar b \vee \bar c$, $\bar c \vee \bar a$ give $3 - \binom j2$. The four clauses with $w$ give $1 + j$ for $w = 1$ and $3$ for $w = 0$. So the best number of satisfied clauses is $j + 3 - \binom j2 + \max(1 + j, 3)$.

| $j$ | $0$ | $1$ | $2$ | $3$ |
|---|---|---|---|---|
| first six clauses | $3$ | $4$ | $4$ | $3$ |
| clauses with $w$ | $3$ | $3$ | $3$ | $4$ |
| sum | $6$ | $7$ | $7$ | $7$ |

*The reduction.* Let $\varphi$ be a MAX-3SAT instance with $m$ clauses, $m_3$ of them with three literals. Replace each of these by its ten clauses, each time with a new $w$. Keep the others. For an assignment $y$ of the old variables, the best choice of the new variables satisfies $6 m_3 + c(y)$ clauses, where $c(y)$ is the number of satisfied clauses of $\varphi$. So $\mathrm{opt}' = 6 m_3 + \mathrm{opt}$. Since $m_3 \leq m \leq 2\, \mathrm{opt}$, we get $\mathrm{opt}' \leq 13\, \mathrm{opt}$, and $\alpha = 13$. For the way back restrict an assignment $y'$ to the old variables. Then $c'(y') \leq 6 m_3 + c(y)$, so $\mathrm{opt} - c(y) \leq \mathrm{opt}' - c'(y')$, and $\beta = 1$.
:::

::: solution exr:inap-steiner
We give an L-reduction from the vertex cover problem of @thm:inap-apx-hard with the bound $d = 194$ for the degrees. By @exr:inap-compose this is enough. Let $G = (V, E)$ have $m$ edges, and let $\tau$ be the least size of a vertex cover.

If $m \leq 1$, output a graph with one vertex that is a terminal, with the optimum $0$, and let $g$ return a best cover of $G$: the empty set or one end of the edge. Now let $m \geq 2$. The new graph has the vertices $V \cup E$. All pairs of vertices of $V$ are joined, and each $e \in E$ is joined with its two ends. All lengths are $1$, and the terminals are the elements of $E$.

*From a cover to a tree.* Let $C$ be a vertex cover. Join its vertices by a path with $|C| - 1$ edges, and join each $e \in E$ with one of its ends in $C$. The tree has $m + |C| - 1$ edges.

*From a tree to a cover.* Let $T$ be a tree that contains all terminals, and let $C$ be the set of its vertices in $V$. Since $m \geq 2$, each terminal $e$ has a neighbour in $T$. Its only possible neighbours are its two ends, so $C$ contains an end of $e$. Hence $C$ is a vertex cover. The tree has $m + |C|$ vertices, so it has exactly $m + |C| - 1$ edges.

So the least length is $m + \tau - 1$, and $|C| - \tau$ is the distance of $T$ from the optimum, so $\beta = 1$. A vertex covers at most $d$ edges, so $m \leq d \tau$. The optimum is less than $(d + 1) \tau$, and $\alpha = d + 1 = 195$.
:::

::: solution exr:inap-two-sat-vectors
*The program.* Write signs $x_0, x_1, \dots, x_n$, where the variable $i$ is true if $x_i = x_0$. A literal $a$ has the sign $x_a = x_i$ or $x_a = -x_i$, and it is true if $x_0 x_a = 1$. A clause with one literal has the value $\frac{1 + x_0 x_a}{2}$. A clause $a \vee b$ is false only if $x_0 x_a = x_0 x_b = -1$. Its value is
$$
1 - \frac{(1 - x_0 x_a)(1 - x_0 x_b)}{4} = \frac12 \Bigl( \frac{1 + x_0 x_a}{2} + \frac{1 + x_0 x_b}{2} + \frac{1 - x_a x_b}{2} \Bigr) ,
$$
because $x_0^2 = 1$. All factors are positive. Replace the signs by unit vectors $v_0, \dots, v_n$, with $v_a = \pm v_i$. The largest value $\mathrm{sdp}$ of the sum over all clauses is at least $\mathrm{opt}$. It is linear in the inner products, so this is a semidefinite program.

*Accuracy.* As in the proof of @thm:inap-goemans-williamson, we find a matrix $X'$ with an error of at most $\eta m$, and we use $X = (X' + 2\eta I)/(1 + 2\eta)$. A term $\frac{1 \pm X'_{ij}}{2}$ becomes at least $\frac{1}{1 + 2\eta}$ times its old value. An assignment or its opposite satisfies half of the clauses, so $m \leq 2\, \mathrm{opt} \leq 2\, \mathrm{sdp}$. With $\eta = \varepsilon/4$ the vectors have a value of at least $(1 - \varepsilon)\, \mathrm{sdp}$.

*Rounding.* Take a random plane through the origin. The variable $i$ is true if $v_i$ and $v_0$ are on the same side. Let $\theta$ be the angle between two of the vectors $v_0, v_a, v_b$. They are separated with the probability $\frac\theta\pi \geq \alpha \frac{1 - \cos\theta}{2}$. They are on the same side with the probability $1 - \frac\theta\pi$. Use the inequality for the angle $\pi - \theta$:
$$
1 - \frac\theta\pi = \frac{\pi - \theta}{\pi} \geq \alpha \frac{1 - \cos(\pi - \theta)}{2} = \alpha \frac{1 + \cos\theta}{2} .
$$
After rounding the signs are again $1$ and $-1$, so the formula for the value of a clause holds for them. Its mean is a sum of probabilities with positive factors. Each of them is at least $\alpha$ times its term in the program. So the mean number of satisfied clauses is at least $\alpha (1 - \varepsilon)\, \mathrm{sdp} \geq (\alpha - \varepsilon)\, \mathrm{opt}$. With $\varepsilon = 0.0005$ this is more than $0.878\, \mathrm{opt}$. The finite number of digits costs a small part, as in the theorem, and there is room for it.
:::

::: solution exr:inap-descent
The test `TestVectors` in `examples/D14/approx` starts with vectors in $\mathbb{R}^n$, makes $5000$ rounds and uses the generator PCG with the seed $(12, 8)$. In all eight cases the value of the vectors agrees with $\frac{n\lambda}{4}$ up to $10^{-6}$. For the cycle with $n$ vertices, $n$ odd, this is $\frac n2 (1 + \cos\frac\pi n)$.

| Graph | Vectors | Largest cut | Quotient | Mean of the planes |
|---|---|---|---|---|
| cycle, $3$ | $2.2500$ | $2$ | $0.8889$ | $2.000$ |
| cycle, $5$ | $4.5225$ | $4$ | $0.8845$ | $4.000$ |
| cycle, $7$ | $6.6534$ | $6$ | $0.9018$ | $6.000$ |
| cycle, $9$ | $8.7286$ | $8$ | $0.9165$ | $8.000$ |
| complete, $4$ | $4.0000$ | $4$ | $1$ | $3.903$ |
| complete, $5$ | $6.2500$ | $6$ | $0.9600$ | $5.870$ |
| complete, $6$ | $9.0000$ | $9$ | $1$ | $8.555$ |
| Petersen | $12.5000$ | $12$ | $0.9600$ | $10.971$ |

For the odd cycles neighbours have the angle $\pi - \frac\pi n$, so the mean is exactly $n - 1$. For the complete graphs with $4$ and $6$ vertices the value of the vectors equals the largest cut, but the mean is smaller. All vectors with the sum $0$ are best, and the descent does not find the signs. For the Petersen graph the quotient of the mean and the value of the vectors is $0.8777$ in the sample. The mean computed from the angles is $10.984$, and $10.984/12.5 = 0.8787$ is above the constant $0.878567$.
:::

::: solution exr:inap-lean-cut
For a fixed edge $uv$ with $u \neq v$, exactly half of all functions $s$ separate $u$ from $v$: changing $s(u)$ is a bijection between the two halves. If each cut had less than half of the edges, then the sum over all $s$ would be too small.

```lean
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Data.Fintype.Pi
import Mathlib.Tactic

open Finset

/-- For two different vertices, exactly half of the choices separate them. -/
theorem separated {n : ℕ} {u v : Fin n} (huv : u ≠ v) :
    2 * (univ.filter fun s : Fin n → Bool => s u ≠ s v).card = 2 ^ n := by
  have flip : (univ.filter fun s : Fin n → Bool => s u ≠ s v).card
      = (univ.filter fun s : Fin n → Bool => ¬ s u ≠ s v).card := by
    refine card_bij' (fun s _ => Function.update s u (!s u))
      (fun s _ => Function.update s u (!s u)) ?_ ?_ ?_ ?_
    · intro s hs
      simp only [mem_filter, mem_univ, true_and] at hs ⊢
      rw [Function.update_self, Function.update_of_ne huv.symm]
      revert hs
      cases s u <;> cases s v <;> simp
    · intro s hs
      simp only [mem_filter, mem_univ, true_and] at hs ⊢
      rw [Function.update_self, Function.update_of_ne huv.symm]
      revert hs
      cases s u <;> cases s v <;> simp
    · intro s _
      simp
    · intro s _
      simp
  have all := card_filter_add_card_filter_not (s := (univ : Finset (Fin n → Bool)))
    (fun s => s u ≠ s v)
  have total : (univ : Finset (Fin n → Bool)).card = 2 ^ n := by simp
  omega

theorem exists_large_cut {n : ℕ} (E : Finset (Fin n × Fin n)) (h : ∀ e ∈ E, e.1 ≠ e.2) :
    ∃ s : Fin n → Bool, E.card ≤ 2 * (E.filter fun e => s e.1 ≠ s e.2).card := by
  by_contra none
  push Not at none
  have small : ∑ s : Fin n → Bool, 2 * (E.filter fun e => s e.1 ≠ s e.2).card
      < ∑ _s : Fin n → Bool, E.card :=
    sum_lt_sum_of_nonempty univ_nonempty fun s _ => none s
  have swap : ∑ s : Fin n → Bool, 2 * (E.filter fun e => s e.1 ≠ s e.2).card
      = ∑ e ∈ E, 2 * (univ.filter fun s : Fin n → Bool => s e.1 ≠ s e.2).card := by
    simp only [card_filter, mul_sum]
    exact sum_comm
  rw [swap, sum_congr rfl fun e he => separated (h e he)] at small
  simp [mul_comm] at small
```
:::
