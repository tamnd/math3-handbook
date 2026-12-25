---
title: Exercises
---

::: exercise exr:lpsx-standard-form {level=1}
Write in the standard form @eq:lpsx-standard the problem "maximize $2x_1 - x_2 + x_3$ subject to $x_1 + x_2 \ge 1$, $x_1 - x_3 \le 4$, $x_2 + x_3 = 3$, $x_1 \ge 0$, $x_3 \ge 0$, $x_2$ free". Give $A$, $b$ and $c$, and say which variables are slack, surplus or split variables.
:::

::: exercise exr:lpsx-basic-solutions {level=1}
For the diet problem @eq:lpsx-diet-standard, compute the basic solutions of the six bases that are not feasible. Each of them is a point where two of the five lines $x_1 = 0$, $x_2 = 0$ and $s_i = 0$ of @fig:lpsx-opening meet. Name the two lines, and say which demands the point misses.
:::

::: exercise exr:lpsx-dual-max {level=1}
Write the dual of "maximize $x_1 + x_2$ subject to $x_1 + 2x_2 \le 4$, $3x_1 + x_2 \le 6$, $x \ge 0$" with the table of @sec:lpsx-duality. Solve the primal problem by drawing, find the dual solution by complementary slackness, and check that the two values agree.
:::

::: exercise exr:lpsx-transport-small {level=2}
Two plants with the supplies $10$ and $15$ serve two markets with the demands $12$ and $13$, at the unit costs $c_{11} = 2$, $c_{12} = 4$, $c_{21} = 3$ and $c_{22} = 1$. Show that the feasible plans form a segment with one parameter, and find the cheapest plan. Then find prices $w$ and $v$ that prove its optimality by @prop:lpsx-transport-dual.
:::

::: exercise exr:lpsx-phase-one-example {level=2}
Solve "minimize $x_1 + 2x_2 + x_3$ subject to $x_1 + x_2 + x_3 = 4$, $x_1 - x_2 + 2x_3 = 1$, $x \ge 0$" by the two-phase method with Dantzig's rule. Give the points and the values of phase one, and the optimal point of phase two.
:::

::: exercise exr:lpsx-rps {level=2}
In a variant of rock-paper-scissors, rock that beats scissors wins $2$ in place of $1$. Write the matrix $P$, and show that the value is still $0$. Find the optimal strategy of the row player, and check it with @eq:lpsx-minimax.
:::

::: exercise exr:lpsx-complementary-check {level=2}
For "minimize $5x_1 + 4x_2 + 6x_3$ subject to $x_1 + x_2 + 2x_3 \ge 4$, $2x_1 + x_2 + x_3 \ge 5$, $x \ge 0$", someone claims that $x = (2, 0, 1)$ is optimal. Use complementary slackness to find the only possible dual solution $y$, check that it is dual feasible, and conclude.
:::

::: exercise exr:lpsx-beale-pivots {level=2}
Carry out the first three pivots of Dantzig's rule on Beale's example @eq:lpsx-beale. Give the row of reduced costs after each pivot, and check that the point stays at $(0, 0, 1, 0, 0, 0, 0)$. At the fourth basis, which variables do Dantzig's rule and Bland's rule bring in?
:::

::: exercise exr:lpsx-unique-dual {level=2}
Let $B$ be an optimal basis of @eq:lpsx-standard whose basic feasible solution is not degenerate. Show that $y = A_B^{-\mathsf T} c_B$ is the only optimal solution of the dual. Give an example with a degenerate optimal basis and two dual solutions.
:::

::: exercise exr:lpsx-dominance {level=2}
In a matrix game, the column $k$ dominates the column $j$ if $P_{ik} \ge P_{ij}$ for all $i$. Show that the column player can delete the column $k$ without changing the value of the game. Use this to solve the game with the rows $(1, 3, 0)$ and $(0, 2, 2)$.
:::

::: exercise exr:lpsx-support {level=3}
This exercise proves part 2 of @thm:lpsx-fundamental without the Minkowski-Weyl theorem. Let $x \in P$, and suppose that the columns $A_j$ with $x_j > 0$ are linearly dependent.

1. Show that there is a $z \ne 0$ with $Az = 0$ and $z_j = 0$ whenever $x_j = 0$.
2. Suppose that $\langle c, z \rangle \ne 0$. Show that $x + tz$ has a lower cost than $x$ for small $t$ of one sign. Conclude that $p^* = -\infty$, or that a point of $P$ with fewer positive entries has a lower cost.
3. Suppose that $\langle c, z \rangle = 0$. Find a point of $P$ with the same cost and fewer positive entries.
4. Deduce that if $p^*$ is finite, then for every $x \in P$ there is a basic feasible solution $x'$ with $\langle c, x' \rangle \le \langle c, x \rangle$. Deduce part 2 of @thm:lpsx-fundamental.
:::

::: exercise exr:lpsx-farkas-from-duality {level=3}
Deduce Farkas's lemma (@thm:cvxs-farkas) from @prop:lpsx-four-cases, applied to "minimize $\langle 0, x \rangle$ subject to $Ax = b$, $x \ge 0$". Explain why this gives a proof of Farkas's lemma that uses only the simplex method, with no separation and no limits.
:::

::: exercise exr:lpsx-bland-reverse {level=3}
Change Bland's rule to choose the largest index in both places. The entering variable is the one with the largest index among those with $\bar c_s < 0$. On a tie in the ratio test, the leaving variable is the basic variable with the largest index. Prove that the simplex method with this rule never cycles.
:::

::: exercise exr:lpsx-kantorovich {level=4 source=kantorovich1939}
L. Kantorovich's first example asks how to share the work of machines between two parts of a product. Machine $i$ makes $a_i$ units of the first part or $b_i$ units of the second part in a day. It spends the fraction $t_i$ of the day on the first part. The product needs one unit of each part, and the plant maximizes the number $z$ of complete products.

1. Write the problem as a linear program in $z$ and $t$, and write its dual. Show that the dual minimizes $\sum_i \max(a_i \lambda, b_i \mu)$ over $\lambda, \mu \ge 0$ with $\lambda + \mu = 1$.
2. Solve the problem for three machines with $a = (4, 3, 1)$ and $b = (2, 3, 2)$. Show that the machines with a large ratio $a_i / b_i$ make the first part. When the ratios are distinct, show that at most one machine shares its day.
3. Kantorovich called $\lambda$ and $\mu$ the resolving multipliers. Find them for the example, and explain them as prices of the two parts.
:::

::: exercise exr:lpsx-hitchcock {level=4 source=hitchcock1941}
F. Hitchcock stated the transportation problem in 1941 and gave a method for it. Consider @eq:lpsx-transport with $p$ plants and $q$ markets, and its graph, the complete bipartite graph with an edge $ij$ for each route.

1. Show that the matrix of the equations has rank $p + q - 1$.
2. Delete one equation. Show that a set of $p + q - 1$ routes is a basis if and only if its edges form a spanning tree of the graph.
3. Deduce that every basic solution is an integer vector when the supplies and the demands are integers.
:::

::: exercise exr:lpsx-random-pivots {level=2 compute=true}
Solve random problems "maximize $\langle c, x \rangle$ subject to $Ax \le b$, $x \ge 0$" with $m$ rows and $m$ columns by the simplex method in exact rational arithmetic, with Bland's rule and with Dantzig's rule. Take the entries of $A$ from $1$ to $9$, of $b$ from $10$ to $99$ and of $c$ from $1$ to $9$. For $m = 20$ count the pivots on $20$ problems, and plot the mean count against $m$ for $m = 5, 10, \dots, 40$. Compare with @fig:lpsx-pivots and with $\binom{2m}{m}$.
:::

::: exercise exr:lpsx-klee-minty-compute {level=2 compute=true}
Build the problem @eq:lpsx-klee-minty for $n = 3, \dots, 10$, and solve it from $x = 0$ with Dantzig's rule and with Bland's rule. Check that Dantzig's rule takes $2^n - 1$ pivots, print the values along the path for $n = 3$, and compare the counts of Bland's rule with @fig:lpsx-klee-minty.
:::

::: exercise exr:lpsx-lean-weak {level=2 lean=true}
Weak duality for linear programs, in Lean. Here `A.mulVec x` is $Ax$ and `u ⬝ᵥ v` is $\langle u, v \rangle$. The lemmas `dotProduct_comm`, `Matrix.dotProduct_mulVec`, `Matrix.mulVec_transpose` and `Finset.sum_le_sum` help. Prove the statement.

```lean
import Mathlib

theorem lp_weak_duality {m n : ℕ} (A : Matrix (Fin m) (Fin n) ℝ) (b : Fin m → ℝ)
    (c x : Fin n → ℝ) (y : Fin m → ℝ) (hx : 0 ≤ x) (hAx : A.mulVec x = b)
    (hy : ∀ j, (A.transpose.mulVec y) j ≤ c j) :
    b ⬝ᵥ y ≤ c ⬝ᵥ x := by
  sorry
```
:::

::: lean exr:lpsx-lean-weak
:::
