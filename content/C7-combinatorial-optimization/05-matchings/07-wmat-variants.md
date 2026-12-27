---
title: Largest weights and edge covers
---

A matching does not have to cover all vertices. Suppose that each edge has a weight, for example the profit of a pair, and that we may leave vertices alone if this is better. Which matching has the largest weight? We do not need a new algorithm. We run the old one and stop it at the right moment.

## The largest weight

Take a triangle with the weight 2 on each edge. A matching has at most one edge, so the largest weight is 2. For an upper bound with numbers at the vertices we need $Y_u + Y_v \ge 2$ for each edge. The best choice is $Y_v = 1$ with the sum 3. Again the vertices do not see that three is odd. A matching has at most one edge inside the triangle, and at most $(\lvert S \rvert - 1)/2$ edges inside an odd set $S$. So we give $S$ a number $z_S \ge 0$ that helps each edge *inside* $S$ and is paid $(\lvert S \rvert - 1)/2$ times. In the triangle $z_S = 2$ and $Y_v = 0$ prove the bound 2.

::: corollary cor:wmat-max-weight (Matchings of the largest weight) {lean="none: Mathlib has no matchings with weights"}
Let $G = (V, E)$ be a graph without loops, with real weights $w$, and let $\mathcal{O}$ be the family of the odd sets as in @def:wmat-dual. Then
$$ \max \{ w(M) : M \text{ is a matching} \} = \min \Bigl\{ \sum_{v \in V} Y_v + \sum_{S \in \mathcal{O}} \frac{\lvert S \rvert - 1}{2}\, z_S \Bigr\} , $$ {#eq:wmat-max-weight}
where the minimum is over all $Y \ge 0$ and $z \ge 0$ with
$$ Y_u + Y_v + \sum_{S \in \mathcal{O} : u, v \in S} z_S \ge w_e \qquad \text{for each edge } e = uv . $$ {#eq:wmat-weight-dual}
If all weights are integers, there is an optimal solution in which each $Y_v$ is a multiple of $\frac12$ and each $z_S$ is an integer. The algorithm of Edmonds finds a matching and such numbers in $O(n^2(n+m))$ steps.
:::

::: proof
*The easy half.* Let $M$ be a matching, and add @eq:wmat-weight-dual over the edges of $M$. Each $Y_v \ge 0$ occurs at most once, and each $z_S \ge 0$ at most $(\lvert S \rvert - 1)/2$ times. So $w(M)$ is at most the number on the right side.

*The run.* Edges with $w_e \le 0$ satisfy @eq:wmat-weight-dual for each $Y, z \ge 0$, and a matching does not need them. We delete them. If no edge is left, take $M = \emptyset$, $Y = 0$ and $z = 0$. Otherwise let $W > 0$ be the largest weight. Run @alg:wmat-weighted-blossom with the costs $c_e = -w_e$. All $y_v$ start with $-W/2$.

Let $q$ be $-W/2$ plus the sum of all changes $\varepsilon$ so far. As in the proof of @prop:wmat-half-integral, let $p(v)$ be the sum of $y_v$ and of all $y_S$ with $v \in S$. In each round $p(v)$ changes by $\varepsilon$, $-\varepsilon$ or 0. So $p(v) \le q$ for each $v$, with equality for the vertices that are always free. We add a fourth limit $\varepsilon \le -q$, and we stop when $q = 0$. So we stop when $q = 0$ or when no node is free. The case without a limit does not occur now. By @thm:wmat-edmonds-weighted the number of rounds is finite, with the same bound.

*The answer.* We open all blossoms. In a free blossom we use @lem:wmat-open with a vertex $v$ that is always free, so this $v$ stays uncovered. This gives a matching $M$. Put
$$ Y_v = -p(v), \qquad z_S = 2 y_S . $$
Since $p(v) \le q \le 0$, no $Y_v$ is negative. The constraint of an edge $uv$ in the dual program was
$$ p(u) + p(v) - 2 \sum_{S : u, v \in S} y_S \le -w_{uv} , $$
because $p(u) + p(v)$ counts a set with both ends twice, and such a set does not count for the edge. This is @eq:wmat-weight-dual, and it is an equality for each edge of $M$.

Now add these equalities over $M$. A covered vertex gives $Y_v$. An uncovered vertex is always free, and then the run stopped with $q = 0$, so $Y_v = -q = 0$. Let $z_S > 0$. Then $S$ is the set of a blossom, and by @lem:wmat-open the matching covers all vertices of $S$ except one by edges inside $S$. So it has $(\lvert S \rvert - 1)/2$ edges inside $S$. Together, $w(M)$ is equal to the right side of @eq:wmat-max-weight.

For integer weights all $y_v$, $y_S$ and $q$ stay multiples of $\frac12$, by the proof of @prop:wmat-half-integral. So $Y_v$ is a multiple of $\frac12$ and $z_S$ is an integer.
:::

There is another way that uses the algorithm as a black box. @prop:gopt-matching-transform makes a graph from two copies of $G$ with $2n$ vertices, and a cheapest perfect matching there gives a matching of the largest weight in $G$. This is less work for you and more work for the machine.

What about a matching of the largest weight among all *perfect* matchings? This is @thm:wmat-edmonds-weighted with the costs $-w$. The two questions can have different answers. On a path with three edges and the weights 1, 3, 1, the perfect matching has the weight 2, and the middle edge has 3.

## Edge covers

A matching never covers a vertex twice. An [[edge-cover|edge cover]] (@def:gmat-edge-cover) covers each vertex at least once. Suppose that roads of the map get a new surface, and each town shall have at least one new road. What is the cheapest choice?

Look at the towns without F. Here is a first try: each town takes its cheapest road. The towns A and C need 5 km, and B, D, E, G and H need 4 km. This is 30 km if each town pays for its own road. But one road serves two towns. If A and B take the road AB together, they pay 5 instead of $5 + 4$ and save 4. The savings of several roads add up if the roads form a matching. So we need a matching with the largest savings.

::: proposition prop:wmat-edge-cover (Cheapest edge covers) {lean="none: Mathlib has no edge covers with costs"}
Let $G$ be a graph without loops and without isolated vertices, with costs $c \ge 0$. Let $m_v$ be the smallest cost of an edge at $v$, and give the edge $e = uv$ the weight $w_e = m_u + m_v - c_e$. Then
$$ \min \{ c(F) : F \text{ is an edge cover} \} = \sum_{v \in V} m_v - \max \{ w(M) : M \text{ is a matching} \} . $$ {#eq:wmat-cover}
If $M$ is a matching of the largest weight, then $M$ together with a cheapest edge at each vertex that $M$ does not cover is a cheapest edge cover.
:::

::: proof
Let $M$ be a matching, and let $U$ be the set of the vertices that it does not cover. The edges of $M$ and one cheapest edge at each vertex of $U$ form an edge cover $F$ with
$$ c(F) \le c(M) + \sum_{v \in U} m_v = \sum_{e = uv \in M} (m_u + m_v - w_e) + \sum_{v \in U} m_v = \sum_{v \in V} m_v - w(M) . $$
So the left side of @eq:wmat-cover is at most the right side.

Now let $F$ be a cheapest edge cover. Choose a matching $M \subseteq F$ that is not contained in a larger matching inside $F$, and let $U$ be the set of the vertices that $M$ does not cover. Each $v \in U$ has an edge $f_v \in F$. The other end of $f_v$ is not in $U$, since otherwise $M$ and $f_v$ would form a larger matching. So the edges $f_v$ are different from each other and from the edges of $M$. All costs are nonnegative, and so
$$ c(F) \ge c(M) + \sum_{v \in U} c(f_v) \ge c(M) + \sum_{v \in U} m_v = \sum_{v \in V} m_v - w(M) . $$
This is at least the right side of @eq:wmat-cover. So both sides are equal, and the cover built from a best matching is a cheapest one.
:::

::: example ex:wmat-cover (Seven towns)
The sum of all $m_v$ is 30. The savings are $4 + 4 - 4 = 4$ for the five short roads. They are $5 + 4 - 5 = 4$ for AB, AH, BC and CD, and $5 + 5 - 6 = 4$ for AC. So each road saves 4 km, and we need as many roads as possible. A matching on seven towns has at most three. Take AB, CD and EH. Only G is left, and it takes DG. The four roads have $5 + 5 + 4 + 4 = 18$ km, which is $30 - 3 \cdot 4$. No edge cover is cheaper.
:::

*Negative costs.* The proof used $c \ge 0$ when it left out edges of $F$. If some costs are negative, take *all* edges of negative cost. This can only help, since more edges never hurt a cover. Then replace each negative cost by 0 and solve the problem with the new costs $c^+$. If $N$ is the set of the negative edges, then the cheapest cover for $c$ costs $c(N)$ plus the cost of a cheapest cover for $c^+$. To see this, let $F$ be any cover. Then $F \cup N$ is a cover that costs no more, and $c(F \cup N) = c(N) + c^+(F \cup N)$.

::: pitfall pit:wmat-cover (A cover is not a matching with extras)
An edge cover can be cheaper than each perfect matching. Let the edges from D to A, B and C cost 1 each, and let the edges between A, B and C cost 10 each. The three edges at D are a cover with the cost 3. A perfect matching needs one edge between A, B and C, so it costs 11. More edges can be cheaper than fewer edges.
:::

::: check chk:wmat-variants
1. In a path with the weights 2, 3, 2 a matching of the largest weight has two edges. Find $Y$ that proves this.
2. Why is $m_u + m_v - c_e$ sometimes negative? Can a matching of the largest weight contain such an edge?
3. All weights are 1. What does @eq:wmat-max-weight say about the largest size of a matching?
4. The triangle has the costs 1, 1, 1. What is a cheapest edge cover, and what do the two sides of @eq:wmat-cover give?
:::
