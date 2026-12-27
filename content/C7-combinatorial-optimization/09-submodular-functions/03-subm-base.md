---
title: The base polytope
---

The leaders of the three projects of Section 9.1 decide to do all projects. Now they must share the cost 15 of the machines. When is a share $x = (x_1, x_2, x_3)$ fair? No group should pay more than the machines cost that this group needs. So the project 2 pays at most 6, the projects 1 and 2 together pay at most 10, and so on. Is there always such a share?

Here is a way to find one. The leaders come one after the other, and each pays the *extra* cost. In the order 1, 2, 3 they pay 10, 0 and 5. In the order 3, 2, 1 the third project pays 9, the second one 6, and the first one nothing. Check that both shares are fair: for each group the sum is at most the cost of its machines. The extra costs fall, and this is the reason, as we shall see.

::: definition def:subm-base-polytope (Base polytope and polymatroid)
Let $f$ be a submodular function on the subsets of the finite set $E$ with $f(\emptyset) = 0$. Put
$$ P(f) = \{x \in \mathbb{R}^E : x(S) \le f(S) \text{ for all } S \subseteq E\}, \qquad B(f) = \{x \in P(f) : x(E) = f(E)\} . $$ {#eq:subm-base}
The set $B(f)$ is the **base polytope** of $f$. If $f$ is also monotone, then the set $\{x \in P(f) : x \ge 0\}$ is the **polymatroid** of $f$.
:::

The points of $B(f)$ are the fair shares of $f(E)$. An entry can be negative: the function $f$ of the workshop has the share $(2, -5, 1)$. The condition $f(\emptyset) = 0$ is needed, since $x(\emptyset) = 0$. If a function has another value at $\emptyset$, subtract this value everywhere first.

Why is $B(f)$ bounded? For $x \in B(f)$ and $e \in E$ we have $x_e \le f(\{e\})$ and $x_e = x(E) - x(E - e)$. So
$$ f(E) - f(E - e) \le x_e \le f(\{e\}) . $$ {#eq:subm-box}
Each entry lies between the last and the first extra value of $e$. The set $B(f)$ has finitely many linear inequalities and is bounded, so it is a [[polytope]] if it is not empty. For a monotone $f$ the left side of @eq:subm-box is at least 0, so $B(f)$ is contained in the polymatroid. For the rank function $r$ of a matroid, the polymatroid is the matroid polytope (@thm:mati-polytope), and $B(r)$ is the hull of the bases (@exr:subm-matroid-base).

## The greedy algorithm

Let $e_1, \dots, e_n$ be an order of $E$, and let $E_i = \{e_1, \dots, e_i\}$ be its first $i$ elements, with $E_0 = \emptyset$. The *greedy vector* of the order has the entries
$$ x_{e_i} = f(E_i) - f(E_{i-1}) \qquad (i = 1, \dots, n) . $$ {#eq:subm-greedy}
So $x(E_i) = f(E_i)$ for each $i$: the first $i$ elements pay exactly what they cost.

::: theorem thm:subm-greedy (Edmonds: the greedy algorithm for the base polytope) {lean="none: Mathlib has no base polytopes; checked by the Go tests"}
Let $f$ be a submodular function on the subsets of $E$ with $f(\emptyset) = 0$ and $\lvert E \rvert = n \ge 1$. Let $w \in \mathbb{R}^E$, and order the elements such that $w_{e_1} \ge \dots \ge w_{e_n}$. Let $x$ be the greedy vector of this order.

1. The vector $x$ lies in $B(f)$, and it maximizes $wx = \sum_e w_e x_e$ over $B(f)$. The maximum is
$$ \sum_{i=1}^{n-1} (w_{e_i} - w_{e_{i+1}}) f(E_i) + w_{e_n} f(E) . $$ {#eq:subm-greedy-value}
If $w \ge 0$, then $x$ also maximizes $wx$ over $P(f)$.
2. The corners of $B(f)$ are exactly the greedy vectors of the orders of $E$.
3. If all values of $f$ are integers, then all corners of $B(f)$ are integer points.
:::

::: proof
*The vector $x$ lies in $B(f)$.* We have $x(E) = f(E)$. We show $x(S) \le f(S)$ by induction on $\lvert S \rvert$. For $S = \emptyset$ both sides are 0. For $S \neq \emptyset$ let $e_j$ be the element of $S$ that comes last in the order. Then $S \cup E_{j-1} = E_j$ and $S \cap E_{j-1} = S - e_j$. Submodularity for $S$ and $E_{j-1}$ gives
$$ x_{e_j} = f(E_j) - f(E_{j-1}) \le f(S) - f(S - e_j) . $$
By induction $x(S - e_j) \le f(S - e_j)$. The sum of the two inequalities is $x(S) \le f(S)$.

*It is the best one.* For each vector $z$ we have $z_{e_i} = z(E_i) - z(E_{i-1})$. Put this into $wz$ and collect the terms with $z(E_i)$:
$$ wz = \sum_{i=1}^{n-1} (w_{e_i} - w_{e_{i+1}}) z(E_i) + w_{e_n} z(E) . $$ {#eq:subm-abel}
The factors $w_{e_i} - w_{e_{i+1}}$ are not negative. For $z \in B(f)$ we have $z(E_i) \le f(E_i)$ and $z(E) = f(E)$. So $wz$ is at most the number @eq:subm-greedy-value. For $z = x$ there is equality, since $x(E_i) = f(E_i)$. If $w_{e_n} \ge 0$, then $z(E) \le f(E)$ is enough, and the bound holds for all $z \in P(f)$.

*The corners.* Let $v$ be a corner. By part 5 of @thm:pldy-faces, $\{v\}$ is a face, so $v$ is the only optimum of $\max wx$ over $B(f)$ for some $w$. The greedy vector for this $w$ is optimal too, so it is $v$. Conversely, take any order, and give the elements the weights $w_{e_i} = n - i$. All factors $w_{e_i} - w_{e_{i+1}}$ are 1. So $z \in B(f)$ is optimal only if $z(E_i) = f(E_i)$ for all $i$, and this fixes all entries of $z$. The greedy vector is the only optimum, so it is a corner. Part 3 follows from part 2 and @eq:subm-greedy.
:::

The proof contains a solution of the dual program. For $w \ge 0$ the numbers $y_{E_i} = w_{e_i} - w_{e_{i+1}}$ for $i < n$ and $y_E = w_{e_n}$ are not negative, and the sum of the $y_S$ with $e \in S$ is $w_e$ for each $e$. All other sets have the number 0. So *there is an optimal dual solution whose sets form a chain $E_1 \subset E_2 \subset \dots \subset E_n$*, and it has integer entries if $w$ has them. Section 9.7 needs this.

@fig:subm-greedy shows both orders for a function on two elements with the values $f(\{1\}) = 3$, $f(\{2\}) = 2$ and $f(\{1, 2\}) = 4$. Each step goes as far as the inequalities allow.

::: figure fig:subm-greedy {fig=c7-subm-greedy width=0.62}
The gray region is a part of $P(f)$ for a function on two elements, and the thick segment is $B(f)$. The solid way takes the element 1 first and ends at the corner $(3, 1)$. The dashed way takes the element 2 first and ends at $(2, 2)$.
:::

::: example ex:subm-hexagon (A hexagon)
Let $E = \{1, 2, 3\}$ and $f(S) = g(\lvert S \rvert)$ with $g = 0, 3, 5, 6$. The steps of $g$ are 3, 2, 1. They fall, so $f$ is submodular. The first element of an order gets 3, the second one gets 2, and the last one gets 1. So the corners of $B(f)$ are the six orders of the numbers 3, 2, 1. The polytope lies in the plane $x_1 + x_2 + x_3 = 6$. Its inequalities are $x_e \le 3$ and $x_e + x_{e'} \le 5$, and the second kind says that the third entry is at least 1. @fig:subm-hexagon shows the hexagon.

Let us maximize $5x_1 + x_2 + 4x_3$. The weights fall in the order 1, 3, 2. So $x = (3, 1, 2)$, and the maximum is $15 + 1 + 8 = 24$. The formula @eq:subm-greedy-value gives the same number: $(5 - 4) \cdot 3 + (4 - 1) \cdot 5 + 1 \cdot 6 = 24$.
:::

::: figure fig:subm-hexagon {fig=c7-subm-hexagon width=0.85}
The base polytope of $g(\lvert S \rvert)$ with $g = 0, 3, 5, 6$, drawn in its own plane. Each corner has its order of the elements 1, 2, 3. Neighbors differ by an exchange of two elements that are next to each other in the order. The point $(2, 2, 2)$ is the center.
:::

Two orders can give the same corner. For the function $f$ of the workshop the six orders give only four corners:

| Order | 1 2 3 | 1 3 2 | 2 1 3 | 2 3 1 | 3 1 2 | 3 2 1 |
| --- | --- | --- | --- | --- | --- | --- |
| $x_1$ | 2 | 2 | $-4$ | $-8$ | $-2$ | $-8$ |
| $x_2$ | $-5$ | $-5$ | 1 | 1 | $-5$ | 1 |
| $x_3$ | 1 | 1 | 1 | 5 | 5 | 5 |

The projects 2 and 3 share no machine. So it makes no difference which of them comes first, if they are neighbors in the order.

One corner costs $n$ questions, since $f(\emptyset) = 0$ is known. So a linear function is maximized over $B(f)$ with $n$ questions and a sort of the weights, although $B(f)$ has about $2^n$ inequalities. For a minimum of $wx$ take the *rising* order of the weights, because it is the maximum for $-w$.

::: check chk:subm-base
1. Which share of the 15 for the machines belongs to the order 2, 1, 3?
2. Minimize $5x_1 + x_2 + 4x_3$ over the hexagon.
3. For which submodular functions $f$ with $f(\emptyset) = 0$ does $B(f)$ have only one point?
4. Let $f$ be monotone with $f(\emptyset) = 0$, and let some weights be negative. Which vector of the polymatroid maximizes $wx$? Change the greedy vector.
:::
