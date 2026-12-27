---
title: Flows with costs
---

Two factories P and Q supply three shops X, Y and Z. P has 5 tons and Q has 4. The shops want 3, 2 and 4 tons. The table has the cost of one ton on each route. The truck from Q to Z can carry only 3 tons.

| | X (3) | Y (2) | Z (4) |
| --- | --- | --- | --- |
| P (5) | 2 | 3 | 6 |
| Q (4) | 4 | 1 | 2 |

A first plan sends 3 tons from P to X, 2 from P to Z, 2 from Q to Y and 2 from Q to Z. It costs $6 + 12 + 2 + 4 = 24$. Can you improve it? The expensive route is PZ. Send one ton less there, and one ton more from Q to Z. Then Q has a ton too few for Y, and P can send it. The change costs $-6 + 2 - 1 + 3 = -2$. The new plan costs 22. Two questions remain. Is every improvement of this kind, a change around a circle? And how do we know that 22 is the best?

## The problem

::: definition def:fcut-min-cost (Minimum cost flow)
Let $D = (V, A)$ be a digraph with capacities $0 \le u(a) \le \infty$ and real costs $c(a)$. Let $b(v)$ be real numbers with $\sum_{v \in V} b(v) = 0$, the *supplies*. A *feasible flow* is a function $f$ on the arcs with $0 \le f \le u$ and
$$ f(\delta^+(v)) - f(\delta^-(v)) = b(v) \quad \text{for each } v \in V . $$ {#eq:fcut-supply}
Its cost is $c(f) = \sum_{a \in A} c(a) f(a)$. A **minimum cost flow** is a feasible flow with the smallest cost.
:::

A vertex with $b(v) < 0$ is a customer. The [[transportation-problem|transportation problem]] of C4 (@def:lpsx-transportation) is the case of the example, with an arc for each route. If $b(s) = k$, $b(t) = -k$ and all other supplies are 0, the feasible flows are the flows of value $k$ from $s$ to $t$. If all supplies are 0, a feasible flow is called a *circulation*. In D12 the numbers $-b(v)$ are called demands, and one computation of a largest flow decides if a feasible flow exists (@prop:flw-circulation). If the data are integers and there is a feasible flow, it also gives an integral one.

The residual network $D_f$ gets costs. The forward arc $a$ costs $c(a)$. The reverse arc $\bar a$ costs $-c(a)$, because sending one unit back saves $c(a)$. If $C$ is a cycle in $D_f$, we can send $x$ units around it, as long as $x$ is at most the smallest room on $C$. The excesses stay the same, and the cost changes by $x \cdot c(C)$. For the first plan the cycle P, Y, Q, Z, P has the cost $3 - 1 + 2 - 6 = -2$. @fig:fcut-residual shows it.

::: figure fig:fcut-residual {fig=c7-fcut-residual width=0.95}
Left: the first plan with the cost 24. The number on an arc is its flow, and dashed arcs carry nothing. Right: the residual network of this plan. The number on an arc is its cost. Solid arcs are forward arcs, and dashed arcs are reverse arcs. The thick arcs form the cycle P, Y, Q, Z, P with the cost $3 - 1 + 2 - 6 = -2$.
:::

::: pitfall pit:fcut-two-arcs (Two arcs in opposite directions)
Let $a$ be an arc from $v$ to $w$ with the cost 2, and $a'$ an arc from $w$ to $v$ with the cost 5 and some flow. Then $D_f$ has two arcs from $v$ to $w$: the arc $a$ with the cost 2, and $\bar a'$ with the cost $-5$. One number for the pair $(v, w)$ cannot describe both. This is why we name the arcs.
:::

## The difference of two flows

The first question has the answer yes. All improvements are made of cycles.

::: lemma lem:fcut-difference (Difference of two flows) {lean="none: Mathlib has no network flows; checked by the Go tests"}
Let $f$ and $f'$ be feasible flows. Then there are at most $m$ cycles $C_1, \dots, C_r$ in $D_f$ and positive amounts $x_1, \dots, x_r$, so that $f$ becomes $f'$ if we send $x_i$ units around $C_i$ for each $i$. No arc is used by one cycle forward and by another one in reverse. If $f'(a) > f(a)$, some $C_i$ contains $a$, and if $f'(a) < f(a)$, some $C_i$ contains $\bar a$. Moreover
$$ c(f') - c(f) = \sum_{i=1}^{r} x_i\, c(C_i) . $$ {#eq:fcut-difference}
:::

::: proof
Define a function $g$ on the forward and reverse arcs. If $f'(a) > f(a)$, put $g(a) = f'(a) - f(a)$. If $f'(a) < f(a)$, put $g(\bar a) = f(a) - f'(a)$. Everywhere else $g$ is 0. The values of $g$ are at most the room in $D_f$, since $0 \le f' \le u$. For each vertex $v$ the excess of $g$ is $\operatorname{ex}_{f'}(v) - \operatorname{ex}_f(v) = -b(v) + b(v) = 0$. So by @thm:fcut-decomposition $g$ is a sum of at most $m$ cycles with positive amounts. They use only arcs with $g > 0$. Only one of $a$ and $\bar a$ is such an arc. The cost is linear, and this gives @eq:fcut-difference.
:::

When does a minimum cost flow exist? There must be a feasible flow. And no cycle of $D$ with a negative cost may consist only of arcs with infinite capacity, because otherwise we send more and more around it. These two conditions are enough. To see this, fix a feasible flow $f$. A cycle of $D_f$ with a negative cost has an arc with finite room, since reverse arcs always have finite room. So in @eq:fcut-difference the amount $x_i$ of each negative cycle is at most a bound $M$ that depends only on $f$. There are finitely many cycles. So $c(f') - c(f)$ is bounded below for all feasible $f'$. A linear program that is feasible and bounded has an optimal solution (@cor:lpsx-three-outcomes).

## Prices

Now the second question: what proves that a plan is best? Suppose that a ton of the goods has a price at each place. A trader buys a ton at $v$ for $\pi(v)$, pays $c(a)$ for the transport, and sells it at $w$ for $\pi(w)$. She loses $c(a) + \pi(v) - \pi(w)$. This is exactly the [[reduced-cost|reduced cost]] $c_\pi(a)$ of @def:spst-potential. If the prices are right, no trade that is still possible makes a profit.

::: theorem thm:fcut-optimality (Three signs of a cheapest flow) {lean="none: Mathlib has no network flows; checked by the Go tests"}
For a feasible flow $f$ the following are equivalent.

1. $f$ is a minimum cost flow.
2. $D_f$ has no negative cycle.
3. There are numbers $\pi(v)$, one for each vertex, with
$$ c_\pi(a) \ge 0 \ \text{ if } f(a) < u(a) \quad \text{and} \quad c_\pi(a) \le 0 \ \text{ if } f(a) > 0 . $$ {#eq:fcut-slack}
:::

::: proof
*1 implies 2.* If $D_f$ has a negative cycle, send a positive amount around it. This makes the flow cheaper.

*2 implies 3.* By @sec:spst-potentials a digraph without a negative cycle has a feasible potential. Let $\pi$ be one for $D_f$ with its costs. For a forward arc $a = (v, w)$, that is for $f(a) < u(a)$, it says $c_\pi(a) \ge 0$. For a reverse arc $\bar a$ from $w$ to $v$, that is for $f(a) > 0$, it says $-c(a) + \pi(w) - \pi(v) \ge 0$. This is $c_\pi(a) \le 0$.

*3 implies 1.* The condition says that all arcs of $D_f$ have nonnegative reduced costs. Let $f'$ be a feasible flow, and take the cycles $C_i$ of @lem:fcut-difference. By @eq:spst-telescope a cycle has the same cost for $c$ and for $c_\pi$. So each $c(C_i) = c_\pi(C_i) \ge 0$, and by @eq:fcut-difference $c(f') \ge c(f)$.
:::

Read @eq:fcut-slack as a rule for three kinds of arcs. *An arc with a loss carries nothing. An arc with a profit is full. An arc that is partly used makes neither.* These are the conditions of complementary slackness for the linear program (@prop:pldy-slackness). The prices are the unknowns of its dual. In C4 the case without capacities has only two kinds of routes (@prop:lpsx-transport-dual).

::: example ex:fcut-transport (Prices for the shops)
The second plan sends 3 from P to X, 1 from P to Y, 1 from P to Z, 1 from Q to Y and 3 from Q to Z. It costs $6 + 3 + 6 + 1 + 6 = 22$. Take the prices $\pi = 0, 2$ at P and Q and $2, 3, 6$ at X, Y and Z. The reduced costs are these.

| | X | Y | Z |
| --- | --- | --- | --- |
| P | $2 + 0 - 2 = 0$ | $3 + 0 - 3 = 0$ | $6 + 0 - 6 = 0$ |
| Q | $4 + 2 - 2 = 4$ | $1 + 2 - 3 = 0$ | $2 + 2 - 6 = -2$ |

The route QX has a loss of 4, and it carries nothing. The route QZ has a profit of 2, and it is full with 3 tons. All other routes have the reduced cost 0. So 22 is the smallest cost, and five numbers prove it.

The profit has a meaning of its own. If the truck on QZ could carry a fourth ton, the cost would fall by 2. With the capacity 4 the best plan sends 3 and 2 tons from P to X and Y and 4 tons from Q to Z, and it costs $6 + 6 + 8 = 20$. One more ton of capacity is worth 2, and it should not cost more than that to rent.
:::

The reduced costs give more than a yes or a no. For any prices $\pi$ and each feasible flow $f'$ we have $c(f') = c_\pi(f') + \text{const}$, where the constant depends on $\pi$ and $b$ only. So $c(f') - c(f) = \sum_a c_\pi(a) (f'(a) - f(a))$, and each unit on the route QX makes a plan at least 4 more expensive than the best one.

::: pitfall pit:fcut-price-signs (Which way does the price go up?)
Along an arc that is used, the price rises by at least the cost of the transport: $\pi(w) \ge \pi(v) + c(a)$. This is the sign of Chapter 3 (@pit:spst-sign). Books with the other sign have prices that fall. Test your formula with a full arc, which must make a profit.
:::

::: check chk:fcut-costs
1. The shop X wants 2 tons and the shop Z wants 5. Is there a feasible plan? What does the best plan cost, and do the prices of @ex:fcut-transport still prove it?
2. Find a negative cycle in the residual network of the plan that sends 1 ton from P to X, 4 tons from P to Z, 2 tons from Q to X and 2 tons from Q to Y.
3. All costs grow by 1. Which plans are the best now? Is this also true for each other network?
:::
