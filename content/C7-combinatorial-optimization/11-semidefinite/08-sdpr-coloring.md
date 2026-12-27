---
title: Colors
---

Somebody tells you that a graph with a million vertices has a coloring with three colors, but not the coloring. To find it is NP-hard (@thm:ckl-colouring). How many colors do you need if you must be fast? The greedy algorithm uses at most $\Delta + 1$ colors, where $\Delta$ is the largest degree (@thm:greedy-bound). It makes no use of the hint. Random planes do better.

## Three directions

Three colors can be drawn as three unit vectors in the plane with angles of 120 degrees. Two different ones have the inner product $-\frac12$. If a graph has a coloring with three colors, give each vertex the vector of its color. Neighbors then have the inner product $-\frac12$. Now we forget the plane and the colors and keep only this property.

::: definition def:sdpr-vector-coloring (Vector coloring) {lean="none: Mathlib has SimpleGraph.Coloring, but no colorings with vectors"}
A **vector coloring** of a graph with three colors is a unit vector $v_i$ for each vertex $i$ such that $v_i \cdot v_j \le -\frac12$ for each edge $ij$.
:::

The condition says that neighbors have an angle of at least 120 degrees. For $k \ge 2$ colors one takes the bound $-\frac{1}{k-1}$, which is the inner product of $k$ unit vectors in a symmetric position. The cycle with five vertices has a vector coloring in the plane, with angles of 144 degrees. A graph with $K_4$ has none: four unit vectors with inner products of at most $-\frac12$ have a sum with the squared length at most $4 - 12 \cdot \frac12 < 0$.

Is a vector coloring perhaps the same as a coloring? In the plane it is, see @exr:sdpr-dimension. In space it is not.

::: example ex:sdpr-groetzsch (Vectors for a graph that needs four colors)
The Grötzsch graph has 11 vertices: a cycle $x_1, \dots, x_5$, a vertex $y_i$ joined to the two neighbors of $x_i$ in the cycle, and a vertex $z$ joined to all $y_i$. It has no coloring with three colors (@exr:col-mycielski). But it has a vector coloring in $\mathbb{R}^3$. Let $p_i$ be the point at the angle $144^\circ \cdot i$ on the unit circle of the plane, and take
$$ x_i \mapsto (p_i, 0) , \qquad y_i \mapsto \bigl( \tfrac{\sqrt3}{2} p_i, \tfrac12 \bigr) , \qquad z \mapsto (0, 0, -1) . $$
The edges $x_i x_{i+1}$ have $\cos 144^\circ = -0.809\ldots$ The edges from $y_i$ to $x_{i \pm 1}$ have $\frac{\sqrt3}{2} \cos 144^\circ = -0.700\ldots$ The edges $y_i z$ have exactly $-\frac12$.
:::

So the vector coloring is a relaxation of the coloring. It is a vector program: minimize a number $t$ subject to $v_i \cdot v_j \le t$ for each edge and $v_i \cdot v_i = 1$. For a graph with three colors the smallest $t$ is at most $-\frac12$. By the results in Section 11.5 a solver finds in polynomial time unit vectors with
$$ v_i \cdot v_j \le -\tfrac12 + \eta \quad \text{for each edge } ij $$ {#eq:sdpr-nearly}
for each rational $\eta > 0$ that we name. The repair in @prop:sdpr-accuracy with $\varepsilon = \frac\eta3$ changes no entry by more than $\frac{2\eta}{3}$, and the solver itself loses at most $\frac\eta3$.

## Several planes at once

One random plane separates two neighbors with a probability of at least about $\frac{120}{180} = \frac23$. With probability $\frac13$ they stay together. Now take $t$ independent random planes. They cut the space into at most $2^t$ regions, and each region is a color. Two neighbors have the same color only if no plane separates them, and this has the probability $3^{-t}$. The number of colors grows by the factor 2 with each plane, and the number of bad edges falls by the factor 3. This is a good trade.

::: figure fig:sdpr-coloring {fig=c7-sdpr-coloring width=0.95}
(a) The three directions of a coloring with three colors, with angles of 120 degrees. (b) Vectors of a vector coloring in the plane and two random lines, one dashed and one dotted. The lines make four regions with the colors 1 to 4. The two neighbors that are joined by the thick line are in the same region, so their edge is bad.
:::

::: theorem thm:sdpr-coloring (Karger, Motwani and Sudan) {lean="none: Mathlib has no approximation algorithms"}
Let $G$ be a graph with $n$ vertices, with the largest degree $\Delta \ge 1$ and with a coloring with three colors, which is not known to us. Then a random algorithm finds a coloring of $G$ with at most
$$ 8 \, \Delta^{\log_3 2} \, (1 + \log_2 n) = O(\Delta^{0.631} \log n) $$
colors, in polynomial expected time. Here $\log_3 2 = 0.63092\ldots$
:::

::: proof
*The planes.* Let $t = \lceil \log_3 \Delta \rceil + 2 \ge 2$. Compute vectors with @eq:sdpr-nearly for $\eta = \frac{1}{2t} \le \frac14$. Then choose $t$ independent random planes, and give two vertices the same color if no plane separates them. There are at most
$$ 2^t \le 2^{\log_3 \Delta + 3} = 8 \, \Delta^{\log_3 2} $$
colors.

*One edge.* Let $\theta$ be the angle of the two vectors of an edge. If $\cos\theta \le -\frac12$, then $\theta \ge \frac{2\pi}{3}$. Otherwise $\cos\theta$ is between $-\frac12$ and $-\frac12 + \eta \le -\frac14$. There the arccosine has a derivative of size $\frac{1}{\sqrt{1 - s^2}} \le \frac{2}{\sqrt3}$, so $\theta \ge \frac{2\pi}{3} - \frac{2\eta}{\sqrt3}$. In both cases
$$ 1 - \frac\theta\pi \le \frac13 + \frac{2\eta}{\sqrt3 \, \pi} < \frac13 \Bigl( 1 + \frac{6}{5} \eta \Bigr) = \frac13 \Bigl( 1 + \frac{3}{5t} \Bigr) . $$
The planes are independent. So the edge is *bad*, with both ends in the same color, with a probability of at most $3^{-t} (1 + \frac{3}{5t})^t \le 3^{-t} e^{3/5} < 2 \cdot 3^{-t}$.

*All edges.* The graph has at most $\frac{n\Delta}{2}$ edges. The expected number of bad edges is less than
$$ \frac{n \Delta}{2} \cdot 2 \cdot 3^{-t} = n \Delta \, 3^{-t} \le \frac n9 , $$
because $3^t \ge 9\Delta$. By Markov's inequality the number of bad edges is at least $\frac n2$ with a probability of at most $\frac29$. So after a mean of at most $\frac97$ tries we have fewer than $\frac n2$ bad edges. Take one end of each bad edge out. More than half of the vertices are left, and they have no bad edge. They keep their colors for ever.

*The rest.* Fewer than $\frac n2$ vertices have no color yet. The same vectors are good for the graph on these vertices, and its largest degree is at most $\Delta$. So repeat with new planes and with $2^t$ new colors. After $j$ rounds fewer than $\frac{n}{2^j}$ vertices are left. So after at most $1 + \log_2 n$ rounds no vertex is left. The numbers of colors add up to the bound of the theorem. Each round has polynomial expected time.
:::

If $\Delta = 0$, the graph has no edge, and one color is enough. The proof uses only the vectors and not the coloring with three colors. So the theorem also holds for each graph that has a vector coloring, as the graph of Grötzsch.

For small degrees the greedy algorithm is better than our bound. Suppose $n = 10^6$. Then $8 \cdot \Delta^{0.631} \cdot 21$ is below $\Delta + 1$ only for $\Delta$ above a million, which no such graph has. The theorem is about growth. Karger, Motwani and Sudan also give a second rounding, which takes the most extreme vectors in a random direction. It needs $O(\Delta^{1/3} \sqrt{\log\Delta} \log n)$ colors [@kargermotwanisudan1998]. We do not prove this here.

::: check chk:sdpr-coloring
1. Give a vector coloring with three colors for the cycle with seven vertices in the plane.
2. How many planes and how many colors in one round does the proof use for $\Delta = 27$?
3. A bipartite graph has a vector coloring with $v_i = \pm e$. What does a single random plane do with it?
:::
