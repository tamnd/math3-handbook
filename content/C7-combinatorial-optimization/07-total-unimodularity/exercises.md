---
title: Exercises
---

::: exercise exr:tuni-three-by-four {level=1}
Show that the matrix
$$ \begin{pmatrix} 1 & 1 & 0 & 1 \\ -1 & 0 & 1 & 0 \\ 0 & -1 & -1 & 0 \end{pmatrix} $$
is totally unimodular. Use @thm:tuni-ghouila-houri and not the determinants.
:::

::: exercise exr:tuni-cycle-det {level=1}
Write the matrix with a row for each vertex and a column for each edge of a cycle with four vertices, and compute its determinant. Find signs for the four rows such that the signed sum is 0. Why is there no such choice for five vertices?
:::

::: exercise exr:tuni-hull-triangle {level=1}
Let $P$ be the triangle $x, y \ge 0$, $2x + 3y \le 7$. Draw its integer points, and find the corners and the inequalities of $P_I$. Which of these inequalities are Chvátal-Gomory cuts of $P$?
:::

::: exercise exr:tuni-half-half {level=1}
In the workshop of @ex:tuni-plane give both rows the weight $\frac12$. Which cut do you get? Show that it removes the corner $(\frac94, \frac{15}{4})$. What is the new value of the linear program?
:::

::: exercise exr:tuni-add-identity {level=2}
Let $A$ be totally unimodular. Prove with two colors that $(A, I)$ is totally unimodular. Then find a totally unimodular matrix that loses the property when you add a row with all entries 1.
:::

::: exercise exr:tuni-two-ones {level=2}
Let $A$ be a matrix with entries 0 and 1 and with exactly two ones in each column. Show that $A$ is totally unimodular if and only if the rows can be split into two classes such that each column has a 1 in both classes.
:::

::: exercise exr:tuni-mixed-intervals {level=2}
Let the ones in each *row* of a 0/1 matrix stand together. Show that the matrix is totally unimodular. Now put a matrix of this kind on top of a matrix in which the ones of each *column* stand together. Find an example with three rows and three columns that is not totally unimodular.
:::

::: exercise exr:tuni-dilworth-matching {level=2}
Prove the theorem of Dilworth from the theorem of Kőnig. For an ordered set with $n$ elements take a bipartite graph with two vertices $v'$ and $v''$ for each element $v$, and the edges $v'w''$ for $v < w$. Let $k$ be the largest size of a matching. Find $n - k$ chains and an antichain with at least $n - k$ elements.
:::

::: exercise exr:tuni-clique-rounds {level=2}
Let $Q$ be a set of $q \ge 2$ vertices of a graph that are pairwise adjacent, and let $P$ be given by $x \ge 0$ and $x_u + x_v \le 1$ for all edges. Show that $x(Q) \le 1$ holds on $P^{(t)}$ if $2^t \ge q - 1$.
:::

::: exercise exr:tuni-coloring-system {level=2}
Write a 0/1 program that finds the smallest number of colors for the vertices of a graph, such that adjacent vertices get different colors. You may use $k \ge 2$ possible colors, where $k$ is large enough. Show that the value of its linear relaxation is at most 2 for each graph without loops.
:::

::: exercise exr:tuni-two-parts {level=2}
Let $X, Y \subseteq \mathbb{Z}^n$ be finite sets, and let some point be in both hulls. Write $\max \{cx : x \in X \cap Y\}$ as a problem with two copies $x \in X$ and $y \in Y$ and the hard condition $x = y$. Show that the best Lagrangian bound is $\max \{cx : x \in \operatorname{conv} X \cap \operatorname{conv} Y\}$.
:::

::: exercise exr:tuni-ratio {level=2}
Find for each number $r$ a 0/1 program with $\operatorname{opt} = 1$ and $\operatorname{lp} \ge r$. Can this happen for a program with a totally unimodular matrix and integer data?
:::

::: exercise exr:tuni-inverse {level=3}
Let $A$ be a square totally unimodular matrix with $\det A \ne 0$. Show that $A^{-1}$ is totally unimodular. (Look at the matrix $(A, I)$.)
:::

::: exercise exr:tuni-odd-cycles {level=3}
Let $x \ge 0$ satisfy $x_u + x_v \le 1$ for all edges $uv$ of a graph. Give the edge $uv$ the length $1 - x_u - x_v$. Show that an odd cycle inequality is violated exactly if some odd cycle has a length below 1. Then find a violated one, or prove that there is none, with shortest paths in a graph with twice as many vertices.
:::

::: exercise exr:tuni-long-triangle {level=3}
For $k \ge 1$ let $P_k$ be the triangle with the corners $(0, 0)$, $(0, 1)$ and $(k, \frac12)$. Find its integer hull. Show that the first closure of $P_k$ contains the point $(k - 1, \frac12)$. How many rounds does $P_k$ need at least?
:::

::: exercise exr:tuni-cube-rounds {level=4 source=eisenbrandschulz2003}
Let $P$ be a rational polyhedron in the cube $0 \le x \le 1$ of $\mathbb{R}^n$. Show that some closure $P^{(t)}$ is the integer hull.

1. Let $w$ be an integer row and $\delta$ an integer such that $wx \le \delta$ holds on $P$, and let $F = \{x \in P : wx = \delta\}$. Show that $F' = P' \cap F$. (If $ux \le \gamma$ holds on $F$, then $(u + \lambda w)x \le \gamma + \lambda \delta$ holds on $P$ for a large integer $\lambda$.)
2. Let $P$ have no integer point. Show by induction on $n$ that $P^{(n)} = \emptyset$. Use the parts of $P$ with $x_n = 0$ and $x_n = 1$.
3. Let $u$ be an integer row, let $\gamma$ be an integer, and let $ux \le \gamma$ hold on $P_I$. Show: if $ux \le \delta$ holds on $P^{(s)}$ for an integer $\delta > \gamma$, then $ux \le \delta - 1$ holds on $P^{(s + n + 1)}$.
4. Finish the proof. Which bound for $t$ do you get from the inequalities of $P_I$?
:::

::: exercise exr:tuni-random-tests {level=2 compute=true}
Make 1000 random $4 \times 4$ matrices with entries $0, 1, -1$, each with the same probability. Test each of them with determinants and with two colors. How many are totally unimodular? Do the two tests always agree? What happens for larger matrices?
:::

::: exercise exr:tuni-lean-incidence {level=3 lean=true}
Mathlib has the definition `Matrix.IsTotallyUnimodular`. Prove in Lean that the incidence matrix of a digraph, with $-1$ at the tail and $1$ at the head, is totally unimodular.
:::

## Talk about it

- *Teach it.* Draw the table of the shifts for a friend and choose some hours. Let your friend color them with two colors so that no shift sees a difference of more than 1. Then try the same with a triangle.
- A rival sells single hours, and a knapsack sells hours that we do not use. What do the prices of this chapter tell a person who must decide?
- When is a bound for the best solution useful, although nobody knows the best solution?
- Project: Make a plan of shifts for a shop, a library or a team that you know. Which wishes keep the matrix totally unimodular, and which wish destroys it?
