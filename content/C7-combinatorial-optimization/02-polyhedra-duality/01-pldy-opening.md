---
title: A corner with halves
---

Take the graph with the vertices 1, 2, 3 and the edges 12, 13, 23. We want a set of vertices, as large as possible, that has at most one end of each edge. Two vertices are always joined by an edge, so the answer is 1.

Now write the question with numbers. Let $x_i = 1$ if vertex $i$ is chosen, and $x_i = 0$ if not. Then we maximize $x_1 + x_2 + x_3$ subject to
$$ x_1 + x_2 \le 1, \qquad x_1 + x_3 \le 1, \qquad x_2 + x_3 \le 1, \qquad x_1, x_2, x_3 \in \{0, 1\} . $$ {#eq:pldy-triangle}

## The relaxation

The condition $x_i \in \{0, 1\}$ is the hard part. We replace it by $x_i \ge 0$, and get a linear program that is a relaxation (@def:gopt-relaxation). The other constraints give $x_i \le 1$ without more work. What is its largest value? Try the point $x = (1/2, 1/2, 1/2)$. All three edge constraints hold, and the sum is $3/2$.

No point does better. Add the three edge constraints: $2x_1 + 2x_2 + 2x_3 \le 3$, so $x_1 + x_2 + x_3 \le 3/2$. This line is a proof, and we found it with the multipliers $1/2, 1/2, 1/2$ for the three constraints. They are a solution of the dual program:
$$ \text{minimize } y_{12} + y_{13} + y_{23} \quad \text{subject to} \quad y_{12} + y_{13} \ge 1, \quad y_{12} + y_{23} \ge 1, \quad y_{13} + y_{23} \ge 1, \quad y \ge 0 . $$
The first constraint says that $x_1$ gets a coefficient of at least 1 in the sum, and so on.

So the program answers $3/2$, and the true answer is 1. The program gives an upper bound for the problem, and not its value.

## The corners

Let $Q$ be the set of the points $x \in \mathbb{R}^3$ with $x \ge 0$ and the three edge constraints. By @prop:cvxs-extreme-active, a point of $Q$ is a corner exactly when three independent constraints hold with equality there. There are six constraints, so there are 20 choices of three. They give the five corners
$$ (0, 0, 0), \quad (1, 0, 0), \quad (0, 1, 0), \quad (0, 0, 1), \quad (1/2, 1/2, 1/2) . $$
The first four are the sets that the problem allows: the empty set and the three single vertices. The fifth one is not a set. It is the solution of the three edge constraints with equality, and it is the middle picture of @fig:pldy-opening.

## The repair

We look for an inequality that all four sets satisfy and the corner with halves does not. A set that the problem allows has at most one vertex. So $x_1 + x_2 + x_3 \le 1$ holds for all of them, and it fails at $(1/2, 1/2, 1/2)$. Add it. Since $x \ge 0$, it implies the edge constraints. So the new polytope is
$$ \{ x \in \mathbb{R}^3 : x \ge 0, \ x_1 + x_2 + x_3 \le 1 \} . $$
It has four constraints and four corners: $(0, 0, 0)$, $(1, 0, 0)$, $(0, 1, 0)$ and $(0, 0, 1)$. The largest value of $x_1 + x_2 + x_3$ is 1, and the dual proof is one line: use the new inequality with the multiplier 1.

The new inequality is not a consequence of the others in the sense of linear algebra, because $(1/2, 1/2, 1/2)$ satisfies all the others. We used that $x$ is an *integer* point. One way to see it: from $2x_1 + 2x_2 + 2x_3 \le 3$ we get $x_1 + x_2 + x_3 \le 3/2$, and an integer that is at most $3/2$ is at most 1.

::: example ex:pldy-weights (The same polytopes with weights)
Let the vertices have the weights 4, 3, 2. The heaviest allowed set is $\{1\}$, with the weight 4. Over $Q$, the function $4x_1 + 3x_2 + 2x_3$ has the values $0, 4, 3, 2$ at the first four corners and $9/2$ at the fifth. So the relaxation is wrong again. For the weights 5, 2, 1 the fifth value is 4, and the relaxation gives the true answer 5. But a method must work for all weights.
:::

## The questions of the chapter

For the triangle, we guessed one inequality and looked at all corners. For a graph with 100 vertices nobody can list the corners. So we need answers for whole families of problems.

1. Which inequalities does a problem need? Section 2.5 shows that a polytope of full dimension has one smallest list, and tells how to recognize its members.
2. How can we prove that a list is complete? Section 2.6 shows that it is enough to look at the optimal *values*: if they are integers for all integer weights, then all corners are integer points.
3. What if the list is long? For some problems the smallest list has more members than any computer can store. Sections 2.8 and 2.9 show that we need only a fast way to find one violated member.

::: check chk:pldy-opening
1. Find weights $w_1, w_2, w_3 > 0$ for which two different sets are optimal over the repaired polytope.
2. Which constraints of $Q$ hold with equality at $(1, 0, 0)$? Are there three independent ones among them?
3. In the complete graph with 4 vertices, at most one vertex can be chosen too. What is the largest value of $x_1 + x_2 + x_3 + x_4$ subject to $x \ge 0$ and $x_i + x_j \le 1$ for all $i \ne j$?
:::
