---
title: Where do graphs go?
---

## Three sequences

Draw the adjacency matrix of a graph as a square of black and white cells, black for an edge. @fig:glim-opening does this for three kinds of graphs with $n = 10$, $30$ and $90$ vertices.

- (a) *Random graphs.* Each pair of vertices is an edge with probability $\frac{1}{2}$, independently of the others.
- (b) *Folded half graphs.* The graph $F_n$ has the vertices $1, \dots, n$, and two different vertices $i, j$ are adjacent if $i + j > n$. The name comes from the [[half-graph|half graph]] of @sec:szrl-bounds, as @ex:glim-half-graph explains.
- (c) *Growing graphs.* The vertices $1, 2, \dots, n$ arrive one after the other. When the vertex $j$ arrives, it is joined to each older vertex $i < j$ with probability $\frac{i}{j}$, independently of all other choices.

The three have the same number of edges, up to a small error. This is known for (a). In (c) the vertex $j$ has $\frac{1}{j} (1 + 2 + \dots + (j-1)) = \frac{j - 1}{2}$ older neighbors on average, half of all older vertices. In (b), for even $n$, each vertex $i \le \frac{n}{2}$ has the $i$ neighbors $n - i + 1, \dots, n$, and each vertex $i > \frac{n}{2}$ has $i - 1$ neighbors, since the vertex $i$ itself does not count. The sum of the degrees is $\frac{n(n+1)}{2} - \frac{n}{2} = \frac{n^2}{2}$.

In the pictures the noise of single cells disappears when $n$ grows. The eye sees an even gray in (a), a black triangle in (b), and in (c) a gray that is dark near the diagonal and light in two corners. It is natural to say that the matrices approach a function on the square: the constant $\frac{1}{2}$, the function that is 1 for $x + y \ge 1$ and 0 otherwise, and the function $\frac{\min(x, y)}{\max(x, y)}$. The first one agrees with Chapter 4: random graphs are quasirandom, and quasirandom graphs behave like a constant (@thm:szrl-quasirandom).

## Which numbers converge?

An adjacency matrix with 0 and 1 is never near the constant $\frac{1}{2}$, cell by cell. Each cell differs from $\frac{1}{2}$ by exactly $\frac{1}{2}$. So we have to say what "approach" means. Two answers are at hand.

*Count small graphs.* Choose three vertices of $G$ at random, with repetition, and ask for the probability that they span a triangle. For large $n$ we find in the three sequences the numbers
$$ \text{(a) } \frac{1}{8} , \qquad \text{(b) } \frac{1}{4} , \qquad \text{(c) } \frac{1}{6} . $$ {#eq:glim-three-triangles}
So the triangles separate the three sequences, although the edges do not. In (a) the three edges are independent, and @sec:glim-graphons computes the other two as integrals. In general we can fix any small graph $H$ and look at the share of the maps from $H$ to $G$ that keep edges. A sequence of graphs could be called convergent if all these shares converge.

*Look at large blocks.* Take sets $X$ and $Y$ of vertices and count the edges between them. In (a) this is $\frac{1}{2} \lvert X \rvert \lvert Y \rvert$ with an error that is small compared with $n^2$, for all $X$ and $Y$ at the same time (@ex:szrl-random-graph). A sequence could be called convergent if its graphs agree more and more on all such blocks.

The two answers are not similar at first sight. The first asks about patterns with three or four vertices, and the second about sets that contain a large part of all vertices. We will show that they are the same (@thm:glim-equivalence). This is the main theorem of the first half of the chapter.

There is one more problem. The matrix of a graph depends on the order of its vertices, and the graph does not. In a random order the picture (b) is noise, like (a). So two functions on the square must count as the same limit if one becomes the other after a change of the order of the points of $[0, 1]$. @sec:glim-cut-distance makes this precise.

::: check chk:glim-opening
1. Draw the matrix of $F_4$, and count its edges.
2. In the growing graph (c), what is the probability that the vertices $1, 2, 3$ form a triangle?
3. Why do the matrices of the random graphs not converge to the constant $\frac{1}{2}$ in $L^1$?
:::
