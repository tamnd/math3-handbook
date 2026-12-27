---
title: Two functions
---

Two workers earn $x_1$ and $x_2$. Two offices check the pay, and each has its own limits. The first office allows at most 3 for worker 1, at most 2 for worker 2, and at most 4 for both. The second one allows at most 1, 4 and 4. What is the largest total pay that both offices accept?

Worker 1 gets at most 1 by the second office, and worker 2 gets at most 2 by the first one. So the total is at most 3, and $x = (1, 2)$ attains it. The proof splits the workers into two groups, and uses one office for each group. Limits that are submodular always have such a proof.

::: theorem thm:subm-polymatroid-intersection (Edmonds: two submodular functions) {lean="none: Mathlib has no polymatroids; checked by the Go tests"}
Let $f_1$ and $f_2$ be submodular functions on the subsets of a finite set $E$ with $f_1(\emptyset) = f_2(\emptyset) = 0$. Then
$$ \max \{x(E) : x \in P(f_1) \cap P(f_2)\} = \min_{S \subseteq E} \bigl( f_1(S) + f_2(E \setminus S) \bigr) . $$ {#eq:subm-two}
If $f_1$ and $f_2$ have integer values, then an integer vector $x$ attains the maximum. If $f_1$ and $f_2$ are monotone, then the maximum is attained by some $x \ge 0$, and in the integer case by an integer $x \ge 0$.
:::

::: proof
For $x \in P(f_1) \cap P(f_2)$ and each $S$ we have $x(E) = x(S) + x(E \setminus S) \le f_1(S) + f_2(E \setminus S)$. So the maximum is at most the minimum.

*The dual program.* Let $w$ have integer entries $w_e \ge 0$. Consider the program $\max wx$ over $P(f_1) \cap P(f_2)$, where the entries of $x$ are free. It has solutions, since a vector with small enough entries satisfies all inequalities. It is bounded by $\sum_e w_e f_1(\{e\})$. The dual program has numbers $y^1_S \ge 0$ and $y^2_S \ge 0$ for the nonempty sets $S$. It minimizes $\sum_S y^1_S f_1(S) + \sum_S y^2_S f_2(S)$ such that for each $e$ the sum of all $y^1_S$ and $y^2_S$ with $e \in S$ is $w_e$.

*Two chains.* Let $(y^1, y^2)$ be an optimal dual solution, and put $w^1_e = \sum_{S \ni e} y^1_S \ge 0$. The numbers $y^1_S$ are a dual solution of $\max w^1 x$ over $P(f_1)$. By Section 9.3 this program has an optimal dual solution that uses only the sets of a chain. It gives each $e$ the same sum $w^1_e$, and its value is not larger. So we may replace $y^1$ by it. Do the same with $y^2$. Now $y^1$ uses only the sets of a chain $\mathcal{C}_1$, and $y^2$ only the sets of a chain $\mathcal{C}_2$.

*Integers.* Keep only the inequalities for the sets in $\mathcal{C}_1$ and for $f_1$, and those for the sets in $\mathcal{C}_2$ and for $f_2$. The dual program of this smaller program has the same optimal value. The rows of the smaller program are the incidence vectors of two chains, so its matrix is totally unimodular (@ex:tuni-star-path, @thm:tuni-network). By @cor:tuni-both-integer the smaller dual program has an integer optimal solution. With zeros for all other sets it is optimal for the whole dual program.

*The set $S$.* Take $w = (1, \dots, 1)$, and let $(y^1, y^2)$ be an integer optimal solution on two chains. Each $e$ lies in exactly one set with a positive number, and this number is 1. Two nonempty sets of a chain have a common element. So each chain has at most one set with the number 1. Let $S$ be this set in $\mathcal{C}_1$, or $S = \emptyset$ if there is none. The set in $\mathcal{C}_2$ is then $E \setminus S$, or there is none and $S = E$. The dual value is $f_1(S) + f_2(E \setminus S)$. By duality it is the maximum, and @eq:subm-two follows.

*Integer $x$.* We proved that for each integer $w$ for which $\max wx$ is finite there is an integer optimal dual solution. (If some $w_e < 0$, the maximum is infinite.) So for integer $f_1$ and $f_2$ the system of all inequalities is totally dual integral, and its polyhedron is integral by @thm:pldy-tdi. Hence an integer point attains the maximum.

*Monotone functions.* Let $x$ attain the maximum, and let $x^+$ have the entries $\max(x_e, 0)$. For a set $S$ let $S'$ be the set of the $e \in S$ with $x_e > 0$. Then $x^+(S) = x(S') \le f_i(S') \le f_i(S)$ for $i = 1, 2$. So $x^+$ is allowed too, and $x^+(E) \ge x(E)$.
:::

Let $f_1$ and $f_2$ be the rank functions of two matroids on $E$. They are integer and monotone. So an integer $x \ge 0$ attains the maximum, and $x_e \le r_1(\{e\}) \le 1$. Hence $x = \chi^I$ for a set $I$. The inequality for $S = I$ says $\lvert I \rvert \le r_i(I)$, so $I$ is independent in both matroids. Conversely $\chi^I$ lies in both polyhedra for each common independent set $I$, so we have @thm:mati-intersection again. For three functions the theorem is false, because it is false for three matroids (@ex:mati-three-polytopes).

The right side of @eq:subm-two is a problem that we know. The function $S \mapsto f_1(S) + f_2(E \setminus S)$ is submodular. So a method for the smallest value also finds the best split.

## A line between two functions

In C4 a hyperplane separates two convex sets. So between a convex function and a smaller concave one there is an affine function. Is there a version for functions on sets?

::: theorem thm:subm-discrete-separation (Frank: discrete separation) {lean="none: not in Mathlib; checked by the Go tests"}
Let $f$ be a submodular and $g$ a supermodular function on the subsets of a finite set $E$, with $g(S) \le f(S)$ for all $S$. Then there are a number $c$ and a vector $x \in \mathbb{R}^E$ with
$$ g(S) \le c + x(S) \le f(S) \qquad \text{for all } S \subseteq E . $$ {#eq:subm-separation}
If $f$ and $g$ have integer values, then $c$ and $x$ can be chosen integer.
:::

This is the **discrete separation theorem**. The word "discrete" refers to the last sentence: the separating function has integer values too.

::: proof
Put $c = g(\emptyset)$, and change the value $f(\emptyset)$ to $c$. The value of $f$ does not grow, and $f$ stays submodular. Indeed, the left side of @eq:subm-submodular does not grow. The right side changes only if $S$ or $T$ is empty, and then there is equality. A solution for the new $f$ is a solution for the old one. Now subtract $c$ from both functions. So we may suppose $f(\emptyset) = g(\emptyset) = 0$, and we look for $x$ with $g(S) \le x(S) \le f(S)$.

Let $h(S) = g(E) - g(E \setminus S)$. The function $h$ is submodular, because $-g$ is and the complement exchanges union and intersection. Also $h(\emptyset) = 0$ and $h(E) = g(E)$. Apply @thm:subm-polymatroid-intersection to $f$ and $h$. For each $S$
$$ f(S) + h(E \setminus S) = f(S) + g(E) - g(S) \ge g(E) , $$
with equality for $S = \emptyset$. So the minimum is $g(E)$, and there is a vector $x$ with $x(E) = g(E)$, $x(S) \le f(S)$ and $x(S) \le h(S)$ for all $S$. It is integer if $f$ and $g$ are. Finally
$$ x(S) = g(E) - x(E \setminus S) \ge g(E) - h(E \setminus S) = g(S) . $$
:::

::: example ex:subm-line (An integer line)
Let $E = \{1, 2\}$, and let the values for $\emptyset$, 1, 2, 12 be $0, 3, 2, 4$ for $f$ and $0, 1, 0, 3$ for $g$. Then $f$ is submodular, since $3 + 2 \ge 4 + 0$, and $g$ is supermodular, since $1 + 0 \le 3 + 0$. We need $c = 0$ and
$$ 1 \le x_1 \le 3, \qquad 0 \le x_2 \le 2, \qquad 3 \le x_1 + x_2 \le 4 . $$
These vectors form the quadrilateral of @fig:subm-separation. It has five integer points: $(1, 2)$, $(2, 1)$, $(2, 2)$, $(3, 0)$ and $(3, 1)$. For $x = (2, 1)$ the values $0, 2, 1, 3$ lie between the two functions.
:::

::: figure fig:subm-separation {fig=c7-subm-separation}
(a) The four sets with the values of $f$ (squares) and $g$ (triangles). The line joins the values of the modular function $x = (2, 1)$. (b) All vectors $x$ that fit. The large points are integer, and the marked one is $(2, 1)$.
:::

::: pitfall pit:subm-separation-roles (The submodular function must be above)
It is not correct that a modular function fits between each pair of a submodular and a supermodular function. If the *supermodular* function is above, it can fail. Take the submodular $f$ with the values $0, 1, 0, 0, 1, 1, 1, 0$ and the supermodular $g$ with the values $1, 1, 0, 0, 1, 1, 1, 1$ for the sets $\emptyset$, 1, 2, 12, 3, 13, 23, 123. Then $f \le g$. For a modular function $m$ the sums $m(\{1\}) + m(\{2, 3\})$ and $m(\{2\}) + m(\{1, 3\})$ are equal. But $f$ makes the first sum at least 2, and $g$ makes the second one at most 1.
:::

By the discrete separation theorem we can think of submodular functions as the convex functions among the functions on sets. We saw the same in Section 9.4, where a submodular function has a convex extension. But the resemblance has a limit. The largest value of a convex function on a cube is at a corner, and the next section shows how hard it is to find.

::: check chk:subm-two
1. Let $f_1$ have the values $0, 2, 2, 3$ and $f_2$ the values $0, 3, 1, 3$ for $\emptyset$, 1, 2, 12. Find the maximum of $x_1 + x_2$ over $P(f_1) \cap P(f_2)$ with a proof.
2. What does @eq:subm-two say if $f_1 = f_2 = f$?
3. For $f$ and $g$ in @ex:subm-line, find a separating function with $x_1 = x_2$. Is there an integer one?
4. Where does the proof of @thm:subm-discrete-separation use that $f$ is submodular, and where that $g$ is supermodular?
:::
