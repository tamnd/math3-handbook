---
title: Solutions
---

## Check yourself

::: answer chk:lpro-opening
1. The district b is near the sites 1 and 3, and $\frac23 + \frac13 = 1$. The district g is near 6 and 7, and $\frac12 + \frac12 = 1$. The site 4 gets $\frac13 + \frac23 = 1$ from c and d, and the site 7 gets $\frac12 + \frac12 = 1$ from e and g.
2. The districts a, b, c, d need two real stations, for example at the sites 1 and 2, because no site is near all four. The districts e, f, g need $\frac32$ in the program and two real stations.
3. Now a has only the site 2, b only the site 3, and c only the site 4. So $x_2 = x_3 = x_4 = 1$, and the value is $3 + \frac32 = \frac92$.
4. It is at least 10 and at most 12.
:::

::: answer chk:lpro-half-integral
1. The middle vertex gets 1 and the two ends get 0. The value is 1, and this is optimal because one edge already needs the sum 1. The set $S$ has only the middle vertex.
2. $L = 4$. The solution with 0 at the center and 1 at the leaves has this value, and it is a cover. The edges can pay 1, 1 and 2, which is allowed at the center because $4 \le 5$. So no solution is cheaper.
3. $L = 2$, with 1 at the two vertices of weight 1 and 0 at the third one: the edge between the two cheap vertices needs the sum 1, and with $x_3 = t$ both cheap vertices need at least $1 - t$, so the value is at least $2(1 - t) + 5t \ge 2$. The set $S$ has the two cheap vertices, and it is a best cover.
:::

::: answer chk:lpro-set-cover
1. The elements are the edges, and the set of a vertex contains the edges at this vertex. We have $f = 2$, and $k$ is the largest degree. For the degree 3 the greedy algorithm has the ratio $H_3 = \frac{11}{6}$, which is better than 2.
2. The large set now costs $\frac{59}{5} = 11.8 < 12$ for each element. Greedy takes it, and this is optimal.
3. The ratio is $H_2 = \frac32$. For equal costs, take a largest matching in the graph of the sets with two elements, and then one more set for each element that is not covered. This is a smallest edge cover.
:::

::: answer chk:lpro-random
1. If $x$ is true, the weight is $2 + 1 = 3$. The optimum is 3, because $x$ and $\neg x$ are never both true. The fair coin has $1 + \frac12 + \frac34 = \frac94$. The first two clauses give at most $2 y_1 + (1 - y_1) \le 2$ in the program, so $L = 3$.
2. The expected number of true clauses is $7 \cdot \frac78 > 6$. So some truth values satisfy more than 6 clauses, and these are all seven.
3. The ratio is $1 - \frac14 = \frac34$, also against the sum of all weights.
:::

::: answer chk:lpro-primal-dual
1. The road cd pays 2, and c is paid. The road ad pays 3, and a and d are paid. The roads ab and bc have a guard already. The cover $\{a, c, d\}$ costs 10, and the dual value is 5. The last step goes back from d and removes it. The rest $\{a, c\}$ costs 5 and is optimal.
2. The edges pay 1, 1 and 2, and each leaf is paid. The center has got only 4 of 5. The cover of the leaves costs 4, and this is the dual value. So the cover is optimal, and the ratio of this run is 1.
3. The method takes one of the two edges. Then the other one has both ends in the component. It is in no later $\delta(U)$, and it is never taken.
:::

::: answer chk:lpro-steiner
1. The towns A, B, D, G are active. The road DG with the length 4 is paid at the time 2, and D and G stop. The road AB is paid at the time $\frac52$. The cost is $4 + 5 = 9$, and the dual value is $2 + 2 + \frac52 + \frac52 = 9$. So the forest is optimal.
2. The sets are $\{A\}$ and $\{G\}$ with one road each, and $\{C\}$ and $\{F\}$ with two roads each.
3. All events are at the time 0. The algorithm returns a Steiner forest of cost 0 and $y = 0$. Both are optimal.
:::

::: answer chk:lpro-facility
1. The places 3 and 2 are open. The openings cost 6 and the ways $1 + 3 + 5 + 2 + 5 + 4 = 20$. The cost 26 is the dual value, so the plan is optimal.
2. No two open places have a common payer, and each paid place that stays closed is in conflict with an open place. The order plays no role: any set $O$ with these two properties is good.
3. The detour from the shop 5 to the place 3, to the shop 1 and to the place 1 has the length 9, and $100 > 9$. So @eq:lpro-detour is false, and the problem is not metric.
:::

::: answer chk:lpro-corner
1. The job 2 goes to the machine 1 and the job 4 to the machine 2. The loads are $4 + 2 + 6 = 12$ and 5. The makespan is 12 again.
2. At most 3 jobs are split, so at least 97 are whole.
3. $T^* = 5$, because for $T < 5$ there is no pair with $p_{ij} \le T$.
4. The matching gives a machine one more job. Without the rule this job could take longer than $T$ on this machine.
:::

::: answer chk:lpro-computing
1. The theorem is about the kept set $F'$. For the set $F$ of all bought edges it says nothing.
2. The optimum is at least 300 and at most 540.
3. The Steiner tree problem is a special case of the Steiner forest problem. An algorithm for forests with some ratio has this ratio for trees too.
:::

## Exercises

::: solution exr:lpro-complete
The value is $\frac n2$. The vector with $\frac12$ everywhere is feasible and has this value. For the lower bound add the inequalities of all $\frac{n(n-1)}{2}$ edges. Each vertex is on $n - 1$ edges, so $(n - 1) \sum_v x_v \ge \frac{n(n-1)}{2}$.

If two vertices are missing in a set, the edge between them is not covered. So a cover has at least $n - 1$ vertices, and each set of $n - 1$ vertices is a cover. The quotient is $\operatorname{opt} / L = 2 - \frac2n$. A proof that shows $w(S) \le \rho L$ for all graphs needs $\rho \ge 2 - \frac2n$ for each $n$, hence $\rho \ge 2$.
:::

::: solution exr:lpro-five-sets
At the start the costs for each new element are $1$, $1$, $\frac34$, $\frac32$ and $1$. Greedy takes $\{1,2,4,5\}$, and these elements have the price $\frac34$. The elements 3 and 6 are left. The costs are now 3, 3, $\frac32$ and 1 for the sets $\{1,2,3\}$, $\{4,5,6\}$, $\{3,6\}$ and $\{6\}$. Greedy takes $\{6\}$, with the price 1 for the element 6. For the element 3 it pays 3. The cost is $3 + 1 + 3 = 7$.

The sets $\{1,2,3\}$ and $\{4,5,6\}$ cost 6. For the proof take $y = (1, 0, 2, 1, 1, 1)$. The five sets get $1 + 0 + 2 = 3$, $1 + 1 + 1 = 3$, $1 + 0 + 1 + 1 = 3$, $2 + 1 = 3$ and $1$. So $y$ is a feasible dual solution with the value 6, and no cover is cheaper.
:::

::: solution exr:lpro-three-literals
1. Each clause is true with the probability $\frac78$. So the expected weight is $\frac78$ of the total weight, and the ratio is $\frac78$ in the expected value.
2. Let $m < 8$. The expected number of false clauses is $\frac m8 < 1$. So some truth values make no clause false. For the example take three variables and all eight clauses that contain each variable once, with or without $\neg$. Each choice of truth values makes exactly one of these clauses false.
:::

::: solution exr:lpro-steiner-cheaper
Each leaf needs its only edge, so the star is the cheapest Steiner tree, with the cost $n$. A spanning tree of the leaves in the metric closure has $n - 1$ edges of the cost 2. It costs $2n - 2$, which is $2 - \frac2n$ times as much. For $n = 2$ the two are equal. For $n \ge 3$ the center saves money, although nobody must be connected to it.
:::

::: solution exr:lpro-set-round
Let $e$ be an element. It is in at most $f$ sets, and their numbers $x_i$ have at least the sum 1. So one of them is at least $\frac1f$, and this set is chosen. The chosen sets are a cover. For each chosen set $1 \le f x_i$, and $c_i \ge 0$. So the cost is at most $\sum_i c_i f x_i = f \sum_i c_i x_i = f L$.

The first part is true for each feasible $x$. Only the last equation needs that $x$ is optimal.

For the example take one element and $f$ sets that all contain it, each with the cost 1. The value is $L = 1$, and $x_i = \frac1f$ for all $i$ is an optimal solution. The rounding takes all $f$ sets.
:::

::: solution exr:lpro-set-coins
1. The coins are independent. With $1 - t \le e^{-t}$ the probability that no set with $e$ is chosen is
$$ \prod_{i \, : \, e \in S_i} (1 - x_i) \le \exp \Bigl( - \sum_{i \, : \, e \in S_i} x_i \Bigr) \le \frac1e . $$
2. The result is a cover, because of the last step. In one round the expected cost is $\sum_i c_i x_i = L$. So the $t$ rounds cost at most $t L$ in the expected value. After $t$ independent rounds an element is not covered with a probability of at most $e^{-t} \le \frac1n$.

Let $e$ be an element, and let $c(e)$ be the cost of a cheapest set that contains it. Then $c(e) \le \sum_{i : e \in S_i} c(e) x_i \le \sum_{i : e \in S_i} c_i x_i \le L$. So the last step costs at most $\sum_e \frac1n c(e) \le n \cdot \frac1n \cdot L = L$ in the expected value. Together this is at most $(\lceil \ln n \rceil + 1) L$.
:::

::: solution exr:lpro-minimal-cover
1. After each step the set is a cover. Let $v$ be a vertex that stays. When we looked at $v$, the rest was no cover. So there was an edge $uv$ such that $u$ was not in the set. Later the set only gets smaller. So at the end $u$ is still not in $C'$, and the edge $uv$ needs $v$. Hence no vertex can be removed from $C'$. The weights are at least 0, so $w(C') \le w(C) \le 2 \sum_e y_e$.
2. Take $K_n$ with the weights 1. Each cover has at least $n - 1$ vertices, so $w(C') \ge n - 1$. For each feasible $y$ the sum over all vertices gives $2 \sum_e y_e = \sum_v \sum_{e \in \delta(v)} y_e \le n$. So $w(C') \ge \bigl( 2 - \frac2n \bigr) \sum_e y_e$. If a factor $\rho$ is right for all graphs, then $\rho \ge 2 - \frac2n$ for all $n$, and $\rho \ge 2$.
:::

::: solution exr:lpro-double-tree
Let $T$ be a cheapest Steiner tree for $R$. A depth-first search in $T$ goes along each edge once forward and once back. This is a closed walk of the cost $2c(T)$ that visits all vertices of $T$. Mark for each vertex of $R$ its first visit. The $k$ marks cut the closed walk into $k$ parts. The most expensive part costs at least $\frac{2 c(T)}{k}$. Remove it. The other $k - 1$ parts connect the vertices of $R$ one after the other, and they cost at most $\bigl( 2 - \frac2k \bigr) c(T)$.

Each part is a walk between two vertices of $R$, so it is at least as expensive as the edge between them in the metric closure. So the metric closure has a path through all vertices of $R$ with at most this cost. The path is a spanning tree of $R$, and a cheapest spanning tree is not more expensive. If we replace its edges by shortest paths, we get a connected set of edges that contains $R$. The cost does not go up, because an edge of $G$ that occurs in two paths is paid only once.
:::

::: solution exr:lpro-tight-forest
At the start the $k$ ends are active, and the center is passive. An edge of the cycle is paid at the time $m$, from both sides. An edge to the center gets money from one side and would be paid at the time $m + 1$. So at the time $m$ all edges of the cycle are paid, and the algorithm takes $k - 1$ of them, all at the same time. Then all ends are connected. The edges form a path through all ends, and the last step removes nothing. The cost is $2m(k - 1)$. Each of the $k$ moats has the width $m$, so the dual value is $km$. The quotient is exactly $2 - \frac2k$.

*The optimum.* The star of the center costs $k(m + 1)$. Let $T$ be any Steiner tree. If it does not contain the center, it has at least $k - 1$ edges of the cycle and costs at least $2m(k - 1)$. Now $2m(k-1) - k(m+1) = m(k - 2) - k \ge 3(k - 2) - k = 2k - 6 \ge 0$. If $T$ contains the center, it has $k + 1$ vertices and $k$ edges, and each costs at least $m + 1$, since $2m \ge m + 1$. So the optimum is $k(m + 1)$.

The cost of the algorithm divided by the optimum is $\frac{2m(k-1)}{k(m+1)} = \bigl( 2 - \frac2k \bigr) \frac{m}{m+1}$. For large $m$ this comes as near to $2 - \frac2k$ as we like. So the ratio in @thm:lpro-steiner-forest cannot be made smaller for this algorithm, against the dual value and also against the optimum.
:::

::: solution exr:lpro-nonmetric
Let an instance of set cover be given. Each set $S_i$ becomes a place with the opening cost $c_i$, and each element becomes a client. Put $d_{ij} = 0$ if $j \in S_i$, and $d_{ij} = M$ if not, with $M = 1 + \sum_i c_i$. A cover $I$ is a set of open places with the cost $c(I)$, since each client has the distance 0. In the other direction, a plan in which some client has the distance $M$ costs at least $M$, which is more than the plan with all places open. So a plan with a cost below $M$ is a cover of the same cost. The two problems have the same optimum.

Let an algorithm for facility location have the ratio $\rho(n)$ for $n$ clients. Run it on the new instance. If the plan costs at least $M$, take all places instead, which is cheaper. We get a cover with a cost of at most $\rho(n)$ times the optimum. All steps are polynomial. If P $\neq$ NP, then set cover has no polynomial algorithm with the ratio $(1 - \varepsilon) \ln n$ [@dinursteurer2014]. So facility location without the metric has none.
:::

::: solution exr:lpro-dicut
The program is
$$ \max \sum_a w_a z_a \quad \text{subject to} \quad z_a \le x_u , \ z_a \le 1 - x_v \ \text{ for each arc } a = (u, v), \qquad 0 \le x_v \le 1 , \ z_a \ge 0 . $$
A set $U$ gives a feasible point: $x_v = 1$ for $v \in U$ and $x_v = 0$ for the others, and $z_a = 1$ exactly for the arcs from $U$ to $V \setminus U$. So the value $L$ is an upper bound for the optimum.

Let $a = (u, v)$. Since $u \ne v$, the two coins are independent. The arc counts if $u \in U$ and $v \notin U$, and this has the probability
$$ \Bigl( \frac14 + \frac{x_u}{2} \Bigr) \Bigl( 1 - \frac14 - \frac{x_v}{2} \Bigr) = \Bigl( \frac14 + \frac{x_u}{2} \Bigr) \Bigl( \frac14 + \frac{1 - x_v}{2} \Bigr) \ge \Bigl( \frac14 + \frac{z_a}{2} \Bigr)^2 . $$
We have $\bigl( \frac14 + \frac{z_a}{2} \bigr)^2 - \frac{z_a}{2} = \bigl( \frac14 - \frac{z_a}{2} \bigr)^2 \ge 0$. So the probability is at least $\frac{z_a}{2}$. The sum over all arcs with their weights gives at least $\frac12 L$.
:::

::: solution exr:lpro-deletion
The components $\{s\}$ and $\{t\}$ are active. The $q$ cheap edges get money only from $s$, and they are paid at the time 1. The algorithm buys them one after the other, and the component of $s$ stays active. The edge $st$ gets money from both sides and is paid at the time $\frac32$. So the algorithm buys all edges for $q + 3$, and it keeps only $st$ for 3. The dual value is $2 \cdot \frac32 = 3$. Without the last step the quotient is $\frac{q + 3}{3}$, and it has no bound.

In the proof of @lem:lpro-degrees the sentence "By step 4 the edge $e$ is on the path in $F$ between $s_i$ and $t_i$ for some $i$" is false for $F$ in the place of $F'$. Before the time 1 the leaves at the cheap edges are passive components with the degree 1 in the graph $H$ for $F$. The active components have the degrees $q + 1$ and 1.
:::

::: solution exr:lpro-bad-family
*Greedy.* Suppose that exactly the elements $1, \dots, j$ are still new. The set $\{i\}$ with $i \le j$ costs $\frac1i \ge \frac1j$ for its new element, and only $\{j\}$ reaches $\frac1j$. The large set costs $\frac{1 + \varepsilon}{j} > \frac1j$. So greedy takes $\{j\}$. This starts with $j = k$ and goes down to $j = 1$. The greedy cover costs $H_k$.

*Optimum and program.* The large set is a cover by itself, with the cost $1 + \varepsilon$, so $L \le \operatorname{opt} \le 1 + \varepsilon$. For the other direction take the dual solution $y_i = \frac1k$ for $i \ge 2$ and $y_1 = \frac1k + \varepsilon$. For $i \ge 2$ the set $\{i\}$ gets $\frac1k \le \frac1i$. The set $\{1\}$ gets $\frac1k + \varepsilon \le 1$, by the condition on $\varepsilon$. The large set gets $1 + \varepsilon$. So $y$ is feasible with the value $1 + \varepsilon$, and $L = \operatorname{opt} = 1 + \varepsilon$.

The quotient is $H_k / (1 + \varepsilon)$. Let $\rho < H_k$. For a small $\varepsilon$ the quotient is larger than $\rho$, so $\rho$ is not right for this $k$.
:::

::: solution exr:lpro-routing
1. Let $X = X_1 + \dots + X_r$ with $\Pr(X_l = 1) = p_l$. Put $t = \ln(1 + \delta) > 0$. By independence and $1 + u \le e^u$,
$$ \mathbb{E} \bigl[ e^{tX} \bigr] = \prod_{l=1}^{r} \bigl( 1 + p_l (e^t - 1) \bigr) \le e^{\delta \sum_l p_l} \le e^{\delta \mu} . $$
If $X \ge (1 + \delta) \mu$, then $e^{tX} \ge e^{t (1 + \delta) \mu}$. So the probability of this is at most
$$ e^{-t (1 + \delta) \mu} \, \mathbb{E} \bigl[ e^{tX} \bigr] \le e^{- \mu ( (1 + \delta) \ln (1 + \delta) - \delta )} . $$
It remains to show $h(\delta) = (1 + \delta) \ln (1 + \delta) - \delta - \frac{\delta^2}{3} \ge 0$ for $0 \le \delta \le 1$. We have $h(0) = 0$ and $h'(\delta) = \ln (1 + \delta) - \frac{2 \delta}{3}$. The function $h'$ is concave with $h'(0) = 0$ and $h'(1) = \ln 2 - \frac23 > 0$. So $h' \ge 0$ on $[0, 1]$, and $h$ does not decrease.
2. The program has a number $x_P \ge 0$ for each path $P$ in each list. It asks for the smallest $W$ such that $\sum_P x_P = 1$ for the list of each call, and such that for each arc $a$ the sum of all $x_P$ with $a \in P$ is at most $W$. A choice of paths with at most $K$ paths on each arc is a solution for $W = K$, so the value $W$ is a lower bound for the optimum.

For each call choose one path of its list, the path $P$ with the probability $x_P$, independently for different calls. Let $a$ be an arc. The number $X$ of chosen paths on $a$ is a sum of independent variables with values 0 and 1, one for each call, and $\mathbb{E}[X] = \sum_{P \ni a} x_P \le W$. Put $\delta = \sqrt{6 \ln m / W}$. Then $0 < \delta \le 1$, because $m \ge 2$ and $W \ge 6 \ln m$. Part 1 with $\mu = W$ says that $X \ge W + \delta W$ has a probability of at most $e^{-\delta^2 W / 3} = e^{-2 \ln m} = m^{-2}$. Here $\delta W = \sqrt{6 W \ln m}$. There are $m$ arcs. So the probability that this happens on some arc is at most $m \cdot m^{-2} = \frac1m$.
:::

::: solution exr:lpro-k-center
1. Let $r^*$ be the smallest possible largest distance. Let $r$ be the largest distance of a point to the centers of the algorithm, and let $p$ be a point with this distance. When a new center is chosen, it is the farthest point, and its distance to the earlier centers is at least the distance of $p$ to them, which is at least $r$. So the $k$ centers and $p$ are $k + 1$ points with pairwise distances of at least $r$. In a best solution two of these points have the same nearest center. By the triangle inequality their distance is at most $2r^*$. Hence $r \le 2r^*$. The work is polynomial.
2. Let a graph without loops with vertices $V$ and edges $E$ be given, and a number $k$ with $1 \le k \le \lvert V \rvert$. To decide if it has a vertex cover with at most $k$ vertices is NP-complete. The points are $V \cup E$. Two different vertices have the distance 1. A vertex and an edge have the distance 1 if the vertex is an end of the edge. All other pairs of different points have the distance 2. The triangle inequality holds, since $2 \le 1 + 1$.

Let $C$ be a cover with at most $k$ vertices. Add vertices until it has $k$. With these centers each point has a distance of at most 1. In the other direction let $k$ centers be given such that each point has a distance of at most 1. Replace each center that is an edge by one of its ends. Let $e$ be an edge of the graph. Either $e$ was a center, and now one of its ends is chosen. Or $e$ had a center at the distance 1, which is an end of $e$. So we have a cover with at most $k$ vertices.

All distances are 0, 1 or 2. An algorithm with a ratio $\rho < 2$ returns a solution with a largest distance below 2, hence at most 1, if and only if there is one. So it would decide the vertex cover problem in polynomial time.
:::

::: solution exr:lpro-facility-coins
1. We may assume that $z_i = \max_j x_{ij}$. A smaller number is not allowed, and if we lower $z_i$ to this number, the cost does not go up. Then $z_i \le 1$. Places with $z_i = 0$ are not used, and we delete them. For a place $i$ let $0 < a_1 < \dots < a_s = z_i$ be the different positive numbers among the $x_{ij}$. Replace $i$ by $s$ copies at the same point with the opening cost $f_i$, and with the parts $a_1, a_2 - a_1, \dots, a_s - a_{s-1}$. A client with $x_{ij} = a_l$ uses the first $l$ copies completely and the others not at all. The sum of the parts is $z_i$, and $C_j$ stays the same. So the value $L$ does not change. If each copy of $i$ gets the numbers $\beta_{ij}$, then the dual solution is still feasible, with the value $L$. So both solutions are optimal for the new instance. A plan for the new instance gives a plan for the old one that is not more expensive.

If $x_{ij} > 0$, then complementary slackness (@prop:pldy-slackness) gives $\alpha_j - \beta_{ij} = d_{ij}$, and $\beta_{ij} \ge 0$. So $d_{ij} \le \alpha_j$.
2. If $j$ is a leader, then all clients that stay have sets that do not meet $N(j)$. So the sets $N(j)$ of the leaders are disjoint. We have $\sum_{i \in N(j)} x_{ij} = 1$, so "exactly one place, $i$ with the probability $x_{ij}$" is possible. A place $i \in N(j)$ is open with the probability $x_{ij} = z_i$, and all other places are open with the probability $z_i$ too. The expected opening cost is $\sum_i f_i z_i$.
3. Divide $N(k)$ into groups: the nonempty sets $N(k) \cap N(j)$ for the leaders $j$, and single places outside of all these sets. In a group at most one place is open. The group $c$ has an open place with the probability $p_c = \sum_{i \in c} x_{ik}$, since $x_{ik} = z_i$ in $N(k)$. The groups are independent, and $\sum_c p_c = 1$. So no place of $N(k)$ is open with the probability $q = \prod_c (1 - p_c) \le e^{-1}$.

Let this event have a positive probability. Then $k$ is no leader. It was deleted because of a leader $j$ with $N(j) \cap N(k) \ne \emptyset$, and $\alpha_j + C_j \le \alpha_k + C_k$, since $j$ was chosen first. Let $i$ be the open place of $N(j)$. In our event $i$ is in $N(j) \setminus N(k)$. Let $D$ be the expected value of $d_{ij}$ under this condition, which is the mean of $d_{ij}$ over $N(j) \setminus N(k)$ with the weights $x_{ij}$. For each $i' \in N(j) \cap N(k)$
$$ d_{ik} \le d_{i'k} + d_{i'j} + d_{ij} \le \alpha_k + d_{i'j} + d_{ij} . $$
If $D \le C_j$, take any such $i'$. Then $d_{i'j} \le \alpha_j$, and the expected value of $d_{ik}$ is at most $\alpha_k + \alpha_j + C_j$. If $D > C_j$, then the mean of $d_{i'j}$ over $N(j) \cap N(k)$ is below $C_j$, because the mean over all of $N(j)$ is $C_j$. So some $i'$ has $d_{i'j} \le C_j$. With $d_{ij} \le \alpha_j$ we get again at most $\alpha_k + C_j + \alpha_j$. In both cases this is at most $2 \alpha_k + C_k$.
4. Let $\bar d_c$ be the mean of $d_{ik}$ over the group $c$ with the weights $x_{ik}$. Then $\sum_c p_c \bar d_c = C_k$. Number the groups such that $\bar d_1 \le \bar d_2 \le \dots$. If some place of $N(k)$ is open, send $k$ to the open place in the first group that has one. The group $c$ is the first one with the probability $a_c = p_c \prod_{b < c} (1 - p_b)$, and then the expected distance is $\bar d_c$, since the groups are independent. We have $\sum_c a_c = 1 - q$. We claim that
$$ \sum_c a_c \bar d_c \le (1 - q) C_k . $$
The numbers $\frac{a_c}{1 - q}$ and the numbers $p_c$ both have the sum 1. The quotient $\frac{a_c}{(1 - q) p_c}$ does not increase with $c$. So there is an index $s$ such that $\frac{a_c}{1 - q} \ge p_c$ for $c \le s$ and $\frac{a_c}{1 - q} \le p_c$ for $c > s$. Hence each term of $\sum_c \bigl( \frac{a_c}{1 - q} - p_c \bigr) (\bar d_c - \bar d_s)$ is at most 0, and the sum is $\frac{1}{1 - q} \sum_c a_c \bar d_c - C_k$. This proves the claim.

If no place of $N(k)$ is open, part 3 gives an expected distance of at most $2 \alpha_k + C_k$. Together the expected distance of $k$ is at most
$$ (1 - q) C_k + q (2 \alpha_k + C_k) = C_k + 2 q \alpha_k \le C_k + \frac2e \alpha_k . $$
Add the opening costs and all clients. The expected cost is at most $\sum_i f_i z_i + \sum_k C_k + \frac2e \sum_k \alpha_k = \bigl( 1 + \frac2e \bigr) L$, since both programs have the value $L$. This is about $1.736 L$.
:::

::: solution exr:lpro-mean-ratios
The function `MeasureSets` in `examples/C7/approx/instances.go` does this, with 30 families for each $n$. The method `Prune` goes through the chosen sets, the most expensive ones first, and removes each set that is not needed.

| $n$ | Greedy | Rounding | Greedy, then removed | Rounding, then removed |
| ---: | ---: | ---: | ---: | ---: |
| 5 | 1.065 | 1.000 | 1.010 | 1.000 |
| 10 | 1.100 | 1.029 | 1.048 | 1.008 |
| 20 | 1.160 | 1.682 | 1.093 | 1.057 |

Before the removal, rounding is the worse method for $n = 20$. After the removal it is the better one for all three sizes. The rounding takes too many sets, but the sets that it takes are good ones. Your numbers depend on the random families, but they should show the same picture.
:::

::: solution exr:lpro-lean-cover
Count the pairs of a vertex in $S$ and an edge at it in two ways. For $S = C$ each edge is counted at most twice. For $S = D$ it is counted at least once.

```lean
import Mathlib

open Finset in
/-- Weighted vertex cover: vertices that are paid completely cost at most twice as much as any cover. -/
theorem weight_le_two_mul_cover {V : Type*} [Fintype V] [DecidableEq V] (G : SimpleGraph V)
    [DecidableRel G.Adj] (w : V → ℝ) (y : Sym2 V → ℝ) (hy : ∀ e, 0 ≤ y e)
    (hw : ∀ v, ∑ e ∈ G.incidenceFinset v, y e ≤ w v) (C D : Finset V)
    (hC : ∀ v ∈ C, ∑ e ∈ G.incidenceFinset v, y e = w v) (hD : G.IsVertexCover (D : Set V)) :
    ∑ v ∈ C, w v ≤ 2 * ∑ v ∈ D, w v := by
  have count (S : Finset V) : ∑ v ∈ S, ∑ e ∈ G.incidenceFinset v, y e
      = ∑ e ∈ G.edgeFinset, (#{v ∈ S | v ∈ e} : ℝ) * y e := by
    rw [sum_comm' (t' := G.edgeFinset) (s' := fun e => {v ∈ S | v ∈ e})]
    · simp
    · intro v e
      simp [SimpleGraph.mem_incidenceFinset, SimpleGraph.incidenceSet]
      tauto
  have two (e : Sym2 V) : #{v ∈ C | v ∈ e} ≤ 2 := by
    induction e with
    | _ a b =>
      calc #{v ∈ C | v ∈ s(a, b)} ≤ #{a, b} := card_le_card fun v hv => by simpa using (mem_filter.mp hv).2
        _ ≤ 2 := card_le_two
  have one (e : Sym2 V) (he : e ∈ G.edgeFinset) : 1 ≤ #{v ∈ D | v ∈ e} := by
    induction e with
    | _ a b =>
      rw [Nat.one_le_iff_ne_zero, ← Nat.pos_iff_ne_zero, card_pos]
      rcases hD (by simpa using he : G.Adj a b) with h | h
      · exact ⟨a, by simpa using h⟩
      · exact ⟨b, by simpa using h⟩
  calc ∑ v ∈ C, w v = ∑ e ∈ G.edgeFinset, (#{v ∈ C | v ∈ e} : ℝ) * y e := by
        rw [← count, sum_congr rfl hC]
    _ ≤ ∑ e ∈ G.edgeFinset, 2 * ((#{v ∈ D | v ∈ e} : ℝ) * y e) := by
        refine sum_le_sum fun e he => ?_
        have h₁ : (#{v ∈ C | v ∈ e} : ℝ) ≤ 2 := by exact_mod_cast two e
        have h₂ : (1 : ℝ) ≤ #{v ∈ D | v ∈ e} := by exact_mod_cast one e he
        nlinarith [mul_le_mul_of_nonneg_right h₁ (hy e), mul_le_mul_of_nonneg_right h₂ (hy e)]
    _ = 2 * ∑ v ∈ D, ∑ e ∈ G.incidenceFinset v, y e := by rw [count, mul_sum]
    _ ≤ 2 * ∑ v ∈ D, w v := by gcongr with v; exact hw v
```
:::
