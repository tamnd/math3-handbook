---
title: The matroid polytope
---

Let the edges $a, b, c$ of a triangle have the weights 5, 3, 2. We look for a heaviest forest. The greedy algorithm takes $a$, then $b$, and it must refuse $c$. The value is 8. Why is no forest better? D12 answered with an exchange. We now want an answer in numbers, as in Chapter 2.

Each forest $F$ has at most 1 edge in $\{a\}$, at most 2 edges in $\{a, b\}$ and at most 2 edges in $\{a, b, c\}$. Multiply these three inequalities by 2, 1 and 2. For the incidence vector $x$ of $F$ the left side is
$$ 2 x_a + (x_a + x_b) + 2 (x_a + x_b + x_c) = 5 x_a + 3 x_b + 2 x_c , $$
and the right side is $2 \cdot 1 + 1 \cdot 2 + 2 \cdot 2 = 8$. So no forest is heavier than 8. The three factors are the differences $5 - 3$, $3 - 2$ and $2 - 0$ of the sorted weights. This works for each matroid.

## The greedy algorithm finds a dual solution

For a vector $x \in \mathbb{R}^E$ we write $x(S)$ for the sum of the $x_e$ with $e \in S$, and $w(I)$ in the same way for weights. An independent set $I$ satisfies $\lvert I \cap S \rvert \le r(S)$ for each $S$. So its incidence vector solves the system
$$ x_e \ge 0 \ \ (e \in E), \qquad x(S) \le r(S) \ \ (S \subseteq E) . $$ {#eq:mati-system}

::: theorem thm:mati-polytope (Edmonds: the matroid polytope) {lean="none: Mathlib has no polytopes of matroids; checked by the Go tests"}
Let $M$ be a matroid on $E$ with the rank function $r$. The system @eq:mati-system is totally dual integral, and its solutions form the convex hull of the incidence vectors of the independent sets. This polytope is called the **matroid polytope** of $M$.
:::

The proof has two steps. We read an integer dual solution from the greedy algorithm, and then we apply the results of Chapter 2.

::: proof
*Step 1: the dual solution.* Let $w$ be an integer weight for each element. Sort the elements so that $w(e_1) \ge \dots \ge w(e_k) > 0$ and the other elements have a weight of at most 0. Let $S_i = \{e_1, \dots, e_i\}$. The greedy algorithm goes through $e_1, \dots, e_k$ and takes an element whenever the set stays independent. Let $I$ be its result. After the step $i$ the set $I \cap S_i$ is a maximal independent subset of $S_i$: an element that was refused before cannot be added later. So $\lvert I \cap S_i \rvert = r(S_i)$ for each $i$. Put
$$ y_{S_i} = w(e_i) - w(e_{i+1}) \ \ (i < k), \qquad y_{S_k} = w(e_k) , $$ {#eq:mati-chain-dual}
and $y_S = 0$ for all other sets. These numbers are integers and not negative. For $j \le k$ the sum of the $y_S$ with $e_j \in S$ is $y_{S_j} + \dots + y_{S_k} = w(e_j)$. So
$$ w(I) = \sum_{j : \, e_j \in I} \ \sum_{i \ge j} y_{S_i} = \sum_{i=1}^{k} y_{S_i} \lvert I \cap S_i \rvert = \sum_{i=1}^{k} y_{S_i} \, r(S_i) . $$

Now let $x$ be any solution of @eq:mati-system. The elements after $e_k$ add nothing positive to $w x$, so
$$ w x \le \sum_{j=1}^{k} w(e_j) x_{e_j} = \sum_{i=1}^{k} y_{S_i} \, x(S_i) \le \sum_{i=1}^{k} y_{S_i} \, r(S_i) = w(I) . $$ {#eq:mati-greedy-bound}
So $\chi^I$ is optimal. The numbers $y_S$, together with $-w(e)$ as the factor of $-x_e \le 0$ for each $e$ after $e_k$, are an optimal solution of the dual program. They are integers. So the system is totally dual integral.

*Step 2: the polytope.* The system gives $0 \le x_e \le r(\{e\}) \le 1$, so the solutions form a bounded polyhedron in $[0, 1]^E$. The right sides $r(S)$ are integers, so all its corners are integer points (@thm:pldy-tdi). An integer point of $[0, 1]^E$ is $\chi^F$ for a set $F$, and @eq:mati-system for $S = F$ gives $\lvert F \rvert \le r(F)$. So $F$ is independent. Now @cor:pldy-right-system says that the polyhedron is the convex hull of the vectors $\chi^F$ with $F$ independent.
:::

The sets with $y_S > 0$ form a chain $S_1 \subset S_2 \subset \dots$, one inside the next. Remember this. In Section 8.8 the chains make two matroids work together.

@fig:mati-polytope shows the polytope for the graph of a triangle.

::: figure fig:mati-polytope {fig=c7-mati-polytope width=0.6}
The matroid polytope of a triangle with the edges $a, b, c$. It is the unit cube without the corner $abc$, which the inequality $x_a + x_b + x_c \le 2$ cuts off. The seven corners are the forests. The face in color belongs to the spanning trees $ab$, $ac$, $bc$.
:::

For the triangle the only inequalities that we need are $x_e \le 1$ and $x(E) \le 2$, together with $x \ge 0$. The inequality for $\{a, b\}$ is the sum of two others. In general many of the $2^{\lvert E \rvert}$ inequalities are superfluous, but still exponentially many can be necessary. This does no harm, because the greedy algorithm optimizes over the polytope without a look at the list. By @thm:pldy-gls we can then also separate: for a given $x$ we can find a set with $x(S) > r(S)$, or learn that no such set exists, in polynomial time.

## Bases

::: corollary cor:mati-bases (The base polytope) {lean="none: a face of the matroid polytope"}
The convex hull of the incidence vectors of the bases of $M$ is the set of the solutions of @eq:mati-system with $x(E) = r(E)$. It is a face of the matroid polytope. For weights of any sign, the greedy algorithm that does not stop at negative weights finds a heaviest base.
:::

::: proof
The inequality $x(E) \le r(E)$ holds on the polytope, so equality gives a face (@thm:pldy-faces). The corners of a face are corners of the polytope, so they are vectors $\chi^F$ with $F$ independent and $\lvert F \rvert = r(E)$. These are the bases. For the last sentence add a number $t$ to all weights, so that all of them are positive. Each base gains $t \, r(E)$. So the same bases are the heaviest ones, and the order of the elements is the same. By Step 1 the greedy algorithm finds a heaviest independent set for the new weights. It is a base, since it is maximal.
:::

For the matroid of a connected graph with $n$ vertices this is the spanning tree polytope of Chapter 3 (@thm:spst-tree-polytope). There the inequalities were $x(E[U]) \le \lvert U \rvert - 1$ for sets $U$ of vertices, and here we have $x(S) \le r(S)$ for sets $S$ of edges. The two systems agree. Let $U_1, \dots, U_p$ be the components of the graph $(V, S)$. Then $r(S) = \sum_i (\lvert U_i \rvert - 1)$, and $S$ lies in the union of the sets $E[U_i]$. So the inequality for $S$ is a sum of inequalities for the $U_i$ and of some $-x_e \le 0$. The inequality for $U$ follows from the one for $S = E[U]$, because $r(E[U]) \le \lvert U \rvert - 1$.

::: example ex:mati-base-weights (A negative weight)
Let the triangle have the weights $5, -1, -3$. The heaviest forest is $\{a\}$ with the value 5. The heaviest base is $\{a, b\}$ with the value 4. In the dual solution for bases, the number $y_E = -3$ of the equation $x(E) = 2$ may be negative. The other two are $y_{\{a\}} = 5 - (-1) = 6$ and $y_{\{a, b\}} = -1 - (-3) = 2$. The sum is $6 \cdot 1 + 2 \cdot 2 - 3 \cdot 2 = 4$.
:::

::: check chk:mati-polytope
1. Find the dual solution of @eq:mati-chain-dual for the weights $4, 4, 1$ of a triangle. Which sets have the number 0?
2. Two bases have the same weight, and it is the largest one. Must the weights of their elements agree, if you sort them?
3. Which inequalities describe the matroid polytope of a partition matroid? Do you need all sets $S$?
4. The point $x = (\tfrac{2}{3}, \tfrac{2}{3}, \tfrac{2}{3})$ lies in the polytope of the triangle. Write it as a mean of incidence vectors of trees.
:::
