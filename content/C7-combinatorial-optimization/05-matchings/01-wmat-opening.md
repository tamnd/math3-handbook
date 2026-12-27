---
title: Four roads for eight towns
---

Look at the map once more. The roads are BE, BH, DE, DG and EH with 4 km, AB, AH, BC, CD and CF with 5 km, and AC and FG with 6 km. A pair may live in any two towns. If no road joins them, they drive on a shortest way through other towns. So the distance of A and F is 11, on the way over C. These are the distances of question 3 in @sec:gopt-opening.

Before you read on, look for a good pairing, and for a reason why it cannot be much better.

There are $7 \cdot 5 \cdot 3 \cdot 1 = 105$ pairings. The town A has 7 possible partners, the first town that is left has 5, and so on. Here is a short argument that saves the list. The partner of A lives at least 5 km away, and so does the partner of F. If A and F are partners, they drive 11 km. If not, then two pairs drive at least 5 km each. The other pairs drive at least 4 km each, since no road is shorter. The smallest sum is $5 + 5 + 4 + 4 = 18$, or $11 + 3 \cdot 4 = 23$ if A and F are partners. The pairs AB, CF, DG and EH reach 18.

## Circles

The argument has cases, and with eighty towns it would have many more. We want a proof that a machine or a friend can check without cases. Give each town $v$ a number $y_v$, the radius of its circle. The rule is
$$ y_u + y_v \le d(u, v) \qquad \text{for each two towns } u \ne v . $$ {#eq:wmat-circles}
Now take any pairing, and add the rule over its four pairs. Each town is in exactly one pair. So the length of the pairing is at least the sum of all eight numbers.

::: example ex:wmat-towns (The eight towns)
Take $y_A = y_F = 3$ and $y_v = 2$ for the six other towns. We check the rule for the roads first.

| roads | length | sum of the radii |
| --- | --- | --- |
| BE, BH, DE, DG, EH | 4 | $2 + 2 = 4$ |
| AB, AH, CF | 5 | $3 + 2 = 5$ |
| BC, CD | 5 | $2 + 2 = 4$ |
| AC, FG | 6 | $3 + 2 = 5$ |

Two towns without a road are joined by a shortest way over other towns. Add the rule over the roads of this way. The radii of its ends count once and the others count twice, and no radius is negative. So the rule holds for these pairs too. In fact it holds there with a strict sign, since at least one town with a positive radius lies between.

The sum of the radii is $2 \cdot 3 + 6 \cdot 2 = 18$. So 18 km is the least length.
:::

The same circles say more. A pairing has the length 18 only if the rule holds with equality for each of its pairs. We call such a pair *tight*. The tight pairs are the eight roads in the first two rows of the table. The town F has only one of them, so F goes with C. Then D is left for G. The town A goes with B or with H, and then E goes with the other one. So exactly two pairings have 18 km: AB, CF, DG, EH and AH, BE, CF, DG. One set of circles proves both, and it proves that there is no third one.

## The problem

::: definition def:wmat-problem (Cheapest perfect matching) {lean="none: Mathlib has perfect matchings, but no costs on them"}
Let $G = (V, E)$ be a graph and let $c \in \mathbb{R}^E$ be a cost for each edge. A perfect matching $M$ with the smallest cost $c(M) = \sum_{e \in M} c_e$ is a **minimum cost perfect matching**, or a cheapest perfect matching.
:::

In this chapter graphs may have parallel edges, but no loops, since no matching contains a loop. The costs may be negative. A graph with an odd number of vertices has no perfect matching. Other graphs can fail too, and an algorithm must notice this.

We write $n$ for the number of vertices and $m$ for the number of edges. In the example $G$ is the complete graph on eight towns, with $n = 8$ and $m = 28$. The numbers $y_v$ are a solution of the dual of a linear program. We come back to this view in the next section.

::: pitfall pit:wmat-greedy (The nearest pair first)
It is tempting to join the two nearest towns, then the two nearest ones that are left, and so on. Take four towns on a straight road at the kilometers 0, 3, 5 and 8. The nearest pair is 3 and 5 with 2 km. Then 0 and 8 are left with 8 km, and the sum is 10. The pairs 0, 3 and 5, 8 have the sum 6. The first choice looked cheap and made the second one expensive.
:::

Is there always a proof with circles? For the towns on a line there is: the radii 2, 1, 1 and 2 fulfill the rule and have the sum 6. In @exr:wmat-four-towns you find circles for four other towns. But look at two groups of three towns, far away from each other. Within a group the towns are close, so their circles are small. One pair must cross the large gap between the groups, and small circles do not see the gap. We return to this in @sec:wmat-dual.

::: check chk:wmat-opening
1. Give A the radius 4 and all other towns 2, except F with 3. Which rules fail?
2. Suppose the road AB gets 1 km longer. Do the same circles still prove something? Which pairings have 18 km now?
3. How many pairings do ten towns have?
4. Why may a radius be negative in the argument that adds the rule over the pairs of a pairing? Where did the example use that no radius is negative?
:::
