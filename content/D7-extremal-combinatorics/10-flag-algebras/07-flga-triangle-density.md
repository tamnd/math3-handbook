---
title: Triangles and edges
---

## Which pairs of densities occur?

Let $\varphi$ be a limit of graphs, in the class of all graphs. It gives two numbers, the edge density $\rho = \varphi(K_2)$ and the triangle density $\tau = \varphi(K_3)$. Which points $(\rho, \tau)$ of the unit square occur? Mantel's theorem says that $\tau = 0$ needs $\rho \le \frac12$. The full answer is a region with a strange lower boundary, shown in @fig:flga-triangle-density.

::: figure fig:flga-triangle-density {fig=d7-flga-triangle-density width=0.85}
The region of the pairs of edge density $\rho$ and triangle density $\tau$. The upper boundary is $\tau = \rho^{3/2}$. The lower boundary is 0 up to $\rho = \frac12$, and then it is the curve of Razborov, a chain of arcs between the points of the Turán graphs. The dashed parabola is the bound of Goodman, $\tau = \rho(2\rho - 1)$. It touches the lower boundary only at these points.
:::

*The upper boundary.* Many triangles need many edges. A graph with $\binom x2$ edges, $x \ge 2$ real, has at most $\binom x3$ triangles by @exr:sset-lovasz-steps. If a graph on $n$ vertices has $\rho \binom n2$ edges with $\rho > 0$ fixed, then $x = (\sqrt\rho + o(1))\, n$. So the triangle density is at most $\rho^{3/2} + o(1)$. A clique on $\sqrt\rho\, n$ vertices with the other vertices isolated shows that this is the right value.

*The parabola.* By @thm:flga-cauchy-schwarz with $f = e$ we have $\rho^2 \le \varphi([\![ e^2 ]\!]) = \varphi(\frac13 D_2 + D_3)$. Together with the edge density $\rho = \varphi(\frac13 D_1 + \frac23 D_2 + D_3)$ this gives $\tau \ge \rho (2\rho - 1)$. The steps are @exr:flga-many-triangles. The same bound follows from @prop:tur-triangle-count for each finite graph. For $\rho > \frac12$ it is positive.

When is the parabola sharp? In the proof the variance of the degrees must be 0, and $D_1$ must have the density 0. So almost no three vertices span exactly one edge. In the complement this says that two missing edges at a vertex complete to a triangle of missing edges, almost always. So the complement looks like a disjoint union of cliques, and the graph looks like a complete multipartite graph with equal parts. For $t$ equal parts $\rho = 1 - \frac1t$ and $\tau = (1 - \frac1t)(1 - \frac2t)$, and this is a point of the parabola. Between two such values of $\rho$ the parabola should not be sharp.

## Unequal parts

For a value of $\rho$ between $1 - \frac1t$ and $1 - \frac1{t+1}$ we need another construction. Take a complete multipartite graph with $t$ equal large parts and one smaller part.

::: proposition prop:flga-unequal-parts (One small part)
Let $t \ge 1$ and $1 - \frac1t \le \rho \le 1 - \frac1{t+1}$. Put
$$ w = \sqrt{t \bigl( t - \rho (t + 1) \bigr)} , \qquad c = \frac{t + w}{t(t+1)} . $$
For $n \to \infty$ take the complete $(t+1)$-partite graphs with $n$ vertices, with $t$ parts of size $\lfloor cn \rfloor$, and with the other vertices in one more part. Their edge densities tend to $\rho$, and their triangle densities tend to
$$ g(\rho) = \frac{(t - 1)(t - 2w)(t + w)^2}{t^2 (t + 1)^2} . $$ {#eq:flga-razborov-curve}
:::

::: proof
For $\rho \le 1 - \frac{1}{t+1} = \frac{t}{t+1}$ the number under the root is at least 0, and for $\rho \ge 1 - \frac1t$ it is at most 1. So $0 \le w \le 1$, and $\frac{1}{t+1} \le c \le \frac1t$. The last part has the relative size $c' = 1 - tc \in [0, c]$. For $t = 1$ and $\rho = 0$ it is empty.

Two random vertices are not adjacent if they are in one part. So in the limit the edge density is $1 - tc^2 - (1 - tc)^2 = 2tc - t(t+1) c^2$. The number $c$ is a root of $t(t+1) c^2 - 2tc + \rho = 0$, since the roots are $\frac{t \pm \sqrt{t^2 - \rho t (t+1)}}{t(t+1)}$. So the density is $\rho$.

A triangle has its vertices in three different parts. Its density is $3! \bigl( \binom t3 c^3 + \binom t2 c^2 c' \bigr)$, and this is
$$ t(t-1)c^2 \bigl( (t - 2) c + 3 (1 - tc) \bigr) = t (t - 1) c^2 \bigl( 3 - 2(t+1) c \bigr) . $$
Here $2(t+1)c = \frac{2(t + w)}{t}$, so the last factor is $\frac{t - 2w}{t}$. With $c^2 = \frac{(t+w)^2}{t^2(t+1)^2}$ we get @eq:flga-razborov-curve.
:::

::: theorem thm:flga-razborov (Razborov, stated without proof)
Let $t \ge 1$ and $1 - \frac1t \le \rho \le 1 - \frac{1}{t+1}$. Each limit $\varphi$ of graphs with $\varphi(K_2) = \rho$ has $\varphi(K_3) \ge g(\rho)$, with $g$ from @eq:flga-razborov-curve.
:::

So the construction of @prop:flga-unequal-parts is best possible for every $\rho$ [@razborov2008]. For $t = 1$ the formula gives $g(\rho) = 0$, as it should. For $\rho = 1 - \frac1t$ we have $w = 1$, and $g$ is the value $\frac{(t-1)(t-2)}{t^2}$ on the parabola. Between these points the curve lies above the parabola. Each arc is concave. So the least number of triangles is not a convex function of the number of edges, and this is one reason why the problem was hard. The proof uses the flag algebra together with a new tool, a derivative. It says what happens to the densities when we delete a vertex or an edge of a limit with the least $\tau$.

::: example ex:flga-sixty (An edge density of 60 percent)
Let $\rho = 0.6$. Then $t = 2$, and $w = \sqrt{2(2 - 1.8)} = \sqrt{0.4} \approx 0.632$. This gives $c \approx 0.439$, so the graph has two parts of about $43.9$ percent and one part of $12.3$ percent. By @eq:flga-razborov-curve $g(0.6) = \frac{(2 - 2w)(2 + w)^2}{36} \approx 0.1415$. The parabola gives only $0.6 \cdot 0.2 = 0.12$. The upper boundary is $0.6^{3/2} \approx 0.465$. So in a large graph with 60 percent of the edges, between 14 and 47 percent of the triples are triangles.
:::

## Larger cliques

The same question for $K_r$ in place of $K_3$ has the same extremal graphs. L. Lovász and M. Simonovits conjectured that for every $r \ge 3$ the graphs of @prop:flga-unequal-parts have the least density of $K_r$ among all limits with the edge density $\rho$. For $r = 3$ this is @thm:flga-razborov. V. Nikiforov proved the case $r = 4$ and gave a new proof for $r = 3$ [@nikiforov2011]. C. Reiher proved the conjecture for all $r$ [@reiher2016]. We state these theorems without proof. A weaker bound is older. B. Bollobás showed that the piecewise linear function through the points of the Turán graphs is a lower bound [@bollobas1976]. For $r = 3$ this is the polygon through the points $\bigl(1 - \frac1t, \frac{(t-1)(t-2)}{t^2}\bigr)$.

::: check chk:flga-triangle-density
1. Which $t$ and $w$ belong to $\rho = \frac34$, and what is $g(\frac34)$?
2. Find a sequence of graphs with $\rho = \frac12$ and the largest possible $\tau$. What is $\tau$?
3. In the figure all arcs of the lower boundary lie above the parabola. What does @thm:flga-razborov say about a point between the parabola and the arc?
:::
