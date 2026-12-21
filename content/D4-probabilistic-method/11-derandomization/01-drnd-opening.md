---
title: From a proof to an algorithm
---

The proof of @prop:large-cut is a first moment argument. This section turns it into an algorithm, step by step, and then states the problem that the algorithm attacks.

## The random cut

Let $G$ be a graph with the vertices $v_1, \dots, v_n$ and $m$ edges. Put each vertex on side 0 or side 1 by a fair coin, independently. Let $X$ be the number of edges whose ends lie on different sides, the size of the cut. An edge is cut with probability $1/2$, so by linearity of expectation (@thm:linearity-expectation-finite)
$$ \mathbb{E} X = \frac{m}{2} . $$ {#eq:drnd-cut-mean-zero}
A random variable on a finite space takes some value at least its mean (@prop:dp-first-moment). So some cut has at least $m/2$ edges. The proof does not say which one, and a search of all $2^n$ cuts takes exponential time.

## Fixing one vertex

Let $s(v)$ be the side of $v$. Split the sum that defines $\mathbb{E} X$ by the side of $v_1$. Each side has probability $1/2$, so
$$ \mathbb{E} X = \tfrac12 \, \mathbb{E}[X \mid s(v_1) = 0] + \tfrac12 \, \mathbb{E}[X \mid s(v_1) = 1] . $$
An average of two numbers is at most the larger one. So for one of the two sides, the conditional mean is at least $m/2$. We fix $v_1$ on that side and go on with $v_2$, now with the condition on $v_1$ in place. At each step the conditional mean does not fall. After step $n$ all sides are fixed, and the conditional mean is the size of the cut. So the cut has at least $m/2$ edges.

The argument needs the conditional means, and here they are easy. Suppose the sides of $v_1, \dots, v_j$ are fixed. An edge with both ends among them is cut or not, with no chance left. An edge with an end among $v_{j+1}, \dots, v_n$ is still cut with probability $1/2$. Let $c_j$ be the number of cut edges among the placed vertices, and $e_j$ the number of edges with both ends placed. Then
$$ \mathbb{E}[X \mid s(v_1), \dots, s(v_j)] = c_j + \frac{m - e_j}{2} . $$ {#eq:drnd-cut-mean}

## The rule

Now place $v_{j+1}$. Let $a$ of its placed neighbors lie on side 0 and $b$ on side 1. On side 1 the vertex adds $a$ cut edges, and on side 0 it adds $b$. In both cases $e_j$ grows by $a + b$. So by @eq:drnd-cut-mean the conditional mean changes by $a - (a + b)/2$ on side 1 and by $b - (a + b)/2$ on side 0. These two changes are $\pm (a - b)/2$, and their average is 0. The better side puts the vertex opposite to the majority of its placed neighbors, and it raises the conditional mean by $\lvert a - b \rvert / 2$.

So the method gives a greedy rule with no probability in it: place the vertices in turn, and put each one opposite to most of its placed neighbors. The probability is in the proof, not in the algorithm. The rule differs from the local search of @exr:dp-cut-greedy, which moves vertices until no move helps. The greedy rule looks at each vertex once.

::: example ex:drnd-petersen (The Petersen graph)
Label the outer cycle of the Petersen graph $0, 1, 2, 3, 4$, and join $i$ to the inner vertex $i + 5$, while the inner vertices form the cycle $5, 7, 9, 6, 8$. A tie goes to side 0. Vertex 0 has no placed neighbor, so it goes to side 0, and the mean stays $7.5$. Vertex 1 sees 0 on side 0, so it goes to side 1, and the mean rises by $1/2$ to 8. Then 2 and 3 alternate, with the means $8.5$ and 9. Vertex 4 sees 3 on side 1 and 0 on side 0, a tie, so it goes to side 0 and the mean stays 9. The inner vertices follow, and vertex 9 sees its three neighbors 4, 6 and 7 on side 0. It goes to side 1 and adds $3/2$. @fig:drnd-opening shows the means $7.5, 7.5, 8, 8.5, 9, 9, 9.5, 10, 10, 10.5, 12$. The cut has 12 edges, the largest possible for this graph.
:::

On the Petersen graph the rule finds a best cut. This is luck. The rule guarantees $m/2$ and nothing more: on some graphs it ends near $m/2$ while a cut with all edges exists (@exr:drnd-greedy-bad).

## The maximum cut problem

The **maximum cut problem** asks for a cut with the most edges in a given graph. R. Karp proved that its decision form, "does $G$ have a cut with at least $c$ edges?", is NP-complete [@karp1972]. No algorithm is known that solves it in polynomial time. The largest cut has at most $m$ edges, so the cut of the rule has at least half the largest size. An algorithm with such a guarantee is called an approximation algorithm with the ratio $1/2$.

The idea of this section works for any proof by the first moment method that meets two conditions. The random choices come one at a time and are independent, and the conditional mean given the first choices can be computed. @sec:drnd-conditional states the method in this form.

::: check chk:drnd-opening
1. Use @eq:drnd-cut-mean to compute the conditional mean for the path with the edges $v_1 v_2$, $v_2 v_3$ and $v_3 v_4$, after $v_1$ and $v_2$ are placed on the same side.
2. Run the rule on the triangle $K_3$. How many edges does it cut, and is that the best?
3. Why does the conditional mean after the last step equal the size of the cut?
:::
