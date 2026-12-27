---
title: Weighted intersection
---

Take four villages and five lanes with these ends, firms and weights:

| Edge | a | b | c | d | e |
| --- | --- | --- | --- | --- | --- |
| Ends | 12 | 13 | 23 | 24 | 34 |
| Color | 3 | 1 | 2 | 2 | 1 |
| Weight $w$ | 1 | 6 | 2 | 1 | 2 |

We look for a heaviest spanning tree with three different colors. The set $\{a, b, d\}$ is such a tree with the weight 8. Is there a heavier one? The heaviest tree has the weight 10, and the heaviest set with three colors has the weight 9. So the two rules one by one do not prove 8. But split each weight into two parts:

| Edge | a | b | c | d | e |
| --- | --- | --- | --- | --- | --- |
| $w_1$ | 1 | 1 | 1 | 0 | 0 |
| $w_2$ | 0 | 5 | 1 | 1 | 2 |

For $w_1$ no tree is heavier than 2, because $a, b, c$ form a triangle. For $w_2$ no set with three colors is heavier than $0 + 5 + 1 = 6$. So a tree with three colors has at most the weight $2 + 6 = 8$. We show in this section that such a split always exists.

## The polytope of the common independent sets

Let $M_1$ and $M_2$ be matroids on $E$. The incidence vector of a common independent set solves the two systems of the matroid polytopes together:
$$ x_e \ge 0 \ \ (e \in E), \qquad x(S) \le r_1(S), \quad x(S) \le r_2(S) \ \ (S \subseteq E) . $$ {#eq:mati-two-systems}
For general polytopes the intersection of two integral ones can have new corners that are not integer points. For matroids this does not happen.

::: theorem thm:mati-intersection-polytope (Edmonds: the intersection of two matroid polytopes) {lean="none: Mathlib has no polytopes of matroids; checked by the Go tests"}
The system @eq:mati-two-systems is totally dual integral. Its solutions form the convex hull of the incidence vectors of the common independent sets of $M_1$ and $M_2$.
:::

The idea is to replace a dual solution by one that uses only two chains of sets. Then the matrix is totally unimodular. @fig:mati-chain shows one replacement.

::: figure fig:mati-chain {fig=c7-mati-chain width=0.95}
Two dual solutions for the graph of the table and its rank $r_1$, with the new weights 2, 2, 5, 3, 3 for $a, b, c, d, e$. (a) The sets $S = \{a, b, c\}$ and $T = \{c, d, e\}$ cross. They have the factors 2 and 3, and the value is $2 \cdot 2 + 3 \cdot 2 = 10$. (b) The chain $S \cap T \subset T \subset S \cup T$ with the factors 2, 1, 2 gives each edge the same sum, and the value is $2 \cdot 1 + 1 \cdot 2 + 2 \cdot 3 = 10$.
:::

::: proof
Let $w$ be an integer weight for each element. The program $\max wx$ over @eq:mati-two-systems is feasible and bounded. Its dual has a number $y^1_S \ge 0$ and a number $y^2_S \ge 0$ for each set $S$. It minimizes $\sum_S y^1_S r_1(S) + \sum_S y^2_S r_2(S)$, and for each $e$ the sum of all $y^1_S$ and $y^2_S$ with $e \in S$ must be at least $w(e)$.

*Two chains.* Let $(y^1, y^2)$ be an optimal dual solution. Put $w_1(e) = \sum_{S \ni e} y^1_S$. The numbers $y^1_S$ are a dual solution for the matroid $M_1$ with the weights $w_1$. Step 1 of the proof of @thm:mati-polytope, which also works for real weights, gives an optimal dual solution $z$ for these weights. It uses only the sets of a chain, and it has $\sum_{S \ni e} z_S = w_1(e)$ for each $e$, since $w_1 \ge 0$. So we may replace $y^1$ by $z$: all conditions still hold, and the value does not grow. Do the same with $y^2$. We get an optimal dual solution that uses only the sets of a chain $\mathcal{C}_1$ for $M_1$ and of a chain $\mathcal{C}_2$ for $M_2$.

*Integers.* Keep only the inequalities of @eq:mati-two-systems for the sets in $\mathcal{C}_1$ and $\mathcal{C}_2$, together with $x \ge 0$. The dual of the smaller program has the same optimal value. The matrix of the smaller program has the incidence vectors of two chains as rows. It is a network matrix (@ex:tuni-star-path), so it is totally unimodular (@thm:tuni-network). By @cor:tuni-both-integer the smaller dual has an integer optimal solution. With zeros for the other sets it is an integer optimal solution of the whole dual. So the system is totally dual integral.

*The polytope.* The right sides are integers, so all corners are integer points (@thm:pldy-tdi). The solutions lie in $[0, 1]^E$, and the integer points among them are the vectors $\chi^F$ with $F$ independent in both matroids. Now apply @cor:pldy-right-system.
:::

For $w = (1, \dots, 1)$ an integer dual solution gives @thm:mati-intersection once more: for $S$ take the union of all sets $T$ with $y^1_T > 0$. The proof used that two chains fit together. Three chains do not.

::: example ex:mati-three-polytopes (Three matroids have a new corner)
Let $E = \{a, b, c\}$, and take three partition matroids. The first allows at most one of $a, b$, the second at most one of $b, c$, the third at most one of $a, c$. Each common independent set has at most one element. But $x = (\tfrac12, \tfrac12, \tfrac12)$ satisfies all inequalities of the three polytopes, and $x(E) = \tfrac32$. So the intersection of the three polytopes is not the hull of the common independent sets.
:::

## Weight splitting

The dual solution contains the split of the weights that we saw at the start.

::: theorem thm:mati-weight-splitting (Frank: weight splitting) {lean="none: not in Mathlib; checked by the Go tests"}
Let $M_1$ and $M_2$ be matroids on $E$ with a common base, and let $w$ be a real weight for each element. A pair of weights $w_1$, $w_2$ with $w_1 + w_2 = w$ is called a **weight splitting**. A common base $B$ is a heaviest common base if and only if some weight splitting makes it a heaviest base in both matroids: in $M_1$ for $w_1$, and in $M_2$ for $w_2$. If $w$ has integer values, then $w_1$ and $w_2$ can be chosen with integer values.
:::

::: proof
Let the split exist, and let $B'$ be a common base. Then $w(B') = w_1(B') + w_2(B') \le w_1(B) + w_2(B) = w(B)$.

Conversely let $B$ be a heaviest common base. Let $K = \sum_e \lvert w(e) \rvert$, and add the number $t = 2K + 1$, rounded up to an integer, to all weights. Let $w'$ be the new weights, and let $r$ be the size of a base. A common base has at least the weight $rt - K$ now, and a smaller common independent set has at most the weight $(r - 1)t + K$, which is less. So $B$ is a heaviest common independent set for $w'$. By @thm:mati-intersection-polytope $\chi^B$ is an optimal solution of the program $\max w'x$ over @eq:mati-two-systems. Let $(y^1, y^2)$ be an optimal dual solution, with integer values if $w$ has them. Put
$$ w_1(e) = \sum_{S \ni e} y^1_S , \qquad w_2 = w' - w_1 . $$

*The first matroid.* For each base $B'$ of $M_1$ we have $w_1(B') = \sum_S y^1_S \lvert B' \cap S \rvert \le \sum_S y^1_S \, r_1(S)$. For $B$ there is equality, because $\lvert B \cap S \rvert = r_1(S)$ for each $S$ with $y^1_S > 0$ (@prop:pldy-slackness).

*The second matroid.* Let $u(e) = \sum_{S \ni e} y^2_S$. In the same way $u(B') \le u(B)$ for each base $B'$ of $M_2$. The dual conditions say that $w_2(e) \le u(e)$ for each $e$, with equality for $e \in B$ by @prop:pldy-slackness. So $w_2(B') \le u(B') \le u(B) = w_2(B)$.

At the end subtract $t$ from each $w_1(e)$. Each base of $M_1$ loses $rt$, so $B$ is still a heaviest base, and now $w_1 + w_2 = w$.
:::

The theorem turns one hard question into two easy ones. To check that $B$ is a heaviest base of $M_1$ for $w_1$, the greedy algorithm is enough.

## An algorithm

Also the algorithm of Section 8.6 works with weights. Give the elements of the exchange graph lengths: $-w(x)$ for $x \notin I$ and $w(y)$ for $y \in I$. A path from a start to an end then has the length $w(I) - w(I')$. Take a path with the smallest length, and among these one with the fewest arcs. If $I$ was a heaviest common independent set with $\lvert I \rvert$ elements, then $I'$ is a heaviest one with $\lvert I \rvert + 1$ elements. Lawler gave algorithms for this problem in 1975 [@lawler1975], and Frank gave one with a splitting of the weights in 1981 [@frank1981]. A guided proof is @exr:mati-weighted-algorithm.

For the graph of the table the program finds $\emptyset$, $\{b\}$, $\{b, c\}$ and $\{a, b, d\}$ with the weights 0, 6, 8, 8. Look at the last step: $c$ goes out, and $a$ and $d$ come in. The heaviest sets of the different sizes are not nested. So no greedy rule that only adds elements can find them all.

::: check chk:mati-weighted
1. Check with the table that $\{a, b, d\}$ is a heaviest base for $w_1$ in the graph and for $w_2$ in the partition matroid.
2. For which sets $S$ and with which $y^1_S$ do you get the weights $w_1$ of the table?
3. Find a solution $x$ of @eq:mati-two-systems for the three-colored tree problem of the table that is not an incidence vector. Can its value $wx$ be larger than 8?
4. Let $M_1 = M_2$. Which weight splitting always works?
:::
