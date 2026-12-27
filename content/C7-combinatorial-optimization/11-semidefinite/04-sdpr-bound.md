---
title: How good is the bound?
---

## The constant

For one edge we compare two functions of the angle, $\frac\theta\pi$ and $\frac12 (1 - \cos\theta)$. Some values:

| $\theta$ in degrees | 60 | 90 | 120 | 144 | 180 |
| --- | ---: | ---: | ---: | ---: | ---: |
| the plane, $\theta / \pi$ | 0.3333 | 0.5000 | 0.6667 | 0.8000 | 1.0000 |
| the program, $\frac12 (1 - \cos\theta)$ | 0.2500 | 0.5000 | 0.7500 | 0.9045 | 1.0000 |
| quotient | 1.3333 | 1.0000 | 0.8889 | 0.8845 | 1.0000 |

Up to 90 degrees the plane separates more often than the program counts. The loss is in the angles above 90 degrees, and it is largest somewhere between 120 and 144.

::: proposition prop:sdpr-constant (The constant of Goemans and Williamson) {lean="none: a computation with sine and cosine on one interval, not tied"}
The function $h(\theta) = \frac{\theta}{1 - \cos\theta}$ on $(0, \pi]$ is smallest at exactly one point $\theta^*$. This point is the only solution of $1 - \cos\theta = \theta \sin\theta$ in $(0, \pi]$. It lies between $133.563$ and $133.564$ degrees, and
$$ \alpha_{\mathrm{GW}} = \frac2\pi \cdot \frac{1}{\sin\theta^*} , \qquad 0.87856 < \alpha_{\mathrm{GW}} < 0.87858 . $$
:::

::: proof
The derivative is $h'(\theta) = \frac{\psi(\theta)}{(1 - \cos\theta)^2}$ with $\psi(\theta) = 1 - \cos\theta - \theta \sin\theta$. We have $\psi(0) = 0$ and $\psi'(\theta) = -\theta \cos\theta$. So $\psi$ falls on $[0, \frac\pi2]$ from 0 to a negative number. On $[\frac\pi2, \pi]$ it grows, and it ends with $\psi(\pi) = 2$. Hence it has exactly one zero $\theta^*$ in $(0, \pi]$. Before $\theta^*$ the function $h$ falls, and after $\theta^*$ it grows (@prop:derivative-sign-monotone). At $\theta^*$ we can put $\theta^* \sin\theta^*$ for $1 - \cos\theta^*$, and $h(\theta^*) = \frac{1}{\sin\theta^*}$.

For the decimals compute $\psi$ at the two ends: it is $-0.0000132\ldots$ at $133.563$ degrees and $+0.0000147\ldots$ at $133.564$ degrees. So $\theta^*$ is between them. The sine falls there, and $\frac{2}{\pi \sin\theta}$ has the values $0.878560\ldots$ and $0.878574\ldots$ at the two ends.
:::

More digits come from halving the interval: $\theta^* = 133.5634\ldots$ degrees and $\alpha_{\mathrm{GW}} = 0.878567\ldots$ The function `Constant` does this. @fig:sdpr-constant shows the meaning of the point. The line from the origin that touches the curve of the program from above touches it at $\theta^*$.

::: figure fig:sdpr-constant {fig=c7-sdpr-constant width=0.86}
The solid curve is what the program counts for an edge, $\frac12 (1 - \cos\theta)$. The dashed line is the probability $\theta / \pi$ that the plane separates the edge. The dotted line is $\theta / (\alpha_{\mathrm{GW}} \pi)$. It touches the solid curve at 133.56 degrees, and it is nowhere below this curve.
:::

A mean over all edges is only as bad as $\alpha_{\mathrm{GW}}$ if nearly all edges have an angle near $\theta^*$. If the program has many edges with 180 degrees, the result is better. @exr:sdpr-near-bipartite makes this exact for graphs that are nearly bipartite.

## A bound from an eigenvalue

The dual program asks for $n$ numbers $y_i$. The cheapest try is to take them all equal. Then $\operatorname{Diag}(y) - \frac14 L \succeq 0$ says that $y_i$ is at least $\frac14 \lambda_{\max}(L)$.

::: proposition prop:sdpr-eigenvalue-bound (The bound of the largest eigenvalue) {lean="none: Mathlib has SimpleGraph.lapMatrix, but not the program"}
Let $L$ be the weighted Laplacian of a graph with $n$ vertices, and $\lambda$ its largest eigenvalue.

1. $\operatorname{opt} \le \operatorname{sdp}(G, w) \le \frac{n \lambda}{4}$.
2. Suppose that for each two vertices $i$ and $j$ there is a permutation of the vertices that moves $i$ to $j$ and keeps all weights. Then $\operatorname{sdp}(G, w) = \frac{n \lambda}{4}$.
:::

::: proof
*Part 1.* The numbers $y_i = \frac\lambda4$ are feasible for @eq:sdpr-cut-dual, and their sum is $\frac{n\lambda}{4}$. Use part 1 of @prop:sdpr-cut-duality.

*Part 2.* Let $P$ be the projection matrix onto the space of all $x$ with $Lx = \lambda x$, and let $k \ge 1$ be its dimension. Then $P$ is positive semidefinite, $LP = \lambda P$, and $\operatorname{tr} P = k$. Let $Q$ be the matrix of a permutation that keeps all weights. Then $QL = LQ$, so $Q$ maps the space to itself, and $Q P Q^{\mathsf T} = P$. If the permutation moves $i$ to $j$, this gives $p_{ii} = p_{jj}$. So all diagonal entries of $P$ are equal, and each one is $\frac kn$. The matrix $X = \frac nk P$ is feasible for the program, and its value is
$$ \frac14 \langle L, X \rangle = \frac{n}{4k} \operatorname{tr}(LP) = \frac{n}{4k} \cdot \lambda k = \frac{n\lambda}{4} . $$
With part 1 this is the largest value.
:::

This bound was known before the rounding [@delormepoljak1993]. In general the program is better. A star with three leaves has the Laplacian eigenvalues 0, 1, 1, 4, so the eigenvalue bound is $\frac{4 \cdot 4}{4} = 4$. The program says 3, because no term is larger than 1, and 3 is the largest cut.

::: example ex:sdpr-petersen (The graph of Petersen)
The Petersen graph (@def:graph-petersen) has 10 vertices of degree 3 and 15 edges. Two neighbors have no common neighbor, and two other vertices have exactly one. For the adjacency matrix $A$ and the matrix $J$ with all entries 1 this says $A^2 = 3I + (J - I - A)$, or $A^2 + A - 2I = J$. Take an eigenvector whose entries have the sum 0, with the eigenvalue $\mu$. Then $\mu^2 + \mu - 2 = 0$, so $\mu$ is 1 or $-2$. The all-ones vector has the eigenvalue 3. The trace of $A$ is 0, so $-2$ must occur.

For $L = 3I - A$ the largest eigenvalue is therefore $3 + 2 = 5$. Each pair of a set with five elements can be moved to each other pair, so part 2 applies: the value of the program is $\frac{10 \cdot 5}{4} = 12.5$. A cut has a whole number of edges, so no cut has more than 12. The search through all $2^9$ splits finds one with 12. The bound 12.5 leaves no doubt here.
:::

## All cycles

::: proposition prop:sdpr-cycle (The value for cycles) {lean="none: Mathlib has SimpleGraph.cycleGraph, but not the program"}
Let $n \ge 3$, and let all weights of the cycle $C_n$ be 1. Then
$$ \operatorname{sdp}(C_n) = \begin{cases} n & \text{if } n \text{ is even,} \\ \frac n2 \bigl( 1 + \cos \frac\pi n \bigr) & \text{if } n \text{ is odd.} \end{cases} $$
The largest cut has $n$ edges for even $n$ and $n - 1$ edges for odd $n$.
:::

::: proof
*The cut.* On a walk around the cycle the side changes an even number of times. So for odd $n$ at most $n - 1$ edges are cut, and signs that alternate reach this. For even $n$ alternating signs cut all $n$ edges.

*The bound for even $n$.* No term is larger than 1, so the value is at most $n$, and the largest cut has this value.

*Vectors for odd $n$.* Let $\varphi = \frac{n-1}{n} \pi$, and let $v_j = (\cos j\varphi, \sin j\varphi)$. Since $n\varphi = (n-1)\pi$ is a multiple of $2\pi$, the step from $v_n$ to $v_1$ is a turn by $\varphi$ too. So each edge counts $\frac12 (1 - \cos\varphi) = \frac12 (1 + \cos\frac\pi n)$.

*The bound for odd $n$.* For $k = 0, \dots, n - 1$ let $z_k$ be the complex vector with the entries $e^{2\pi i k j / n}$ for $j = 1, \dots, n$. Then
$$ (L z_k)_j = 2 z_k(j) - z_k(j-1) - z_k(j+1) = \Bigl( 2 - 2 \cos \frac{2\pi k}{n} \Bigr) z_k(j) . $$
Two different vectors $z_k$ are orthogonal, by the sum of a geometric series. So these $n$ numbers are all eigenvalues of $L$. The largest one belongs to the $k$ for which $\frac{2\pi k}{n}$ is nearest to $\pi$. This is $k = \frac{n-1}{2}$, and $\lambda = 2 - 2\cos\varphi = 2 + 2\cos\frac\pi n$. By @prop:sdpr-eigenvalue-bound the value is at most $\frac{n\lambda}{4} = \frac n2 (1 + \cos\frac\pi n)$.
:::

::: figure fig:sdpr-cycles {fig=c7-sdpr-cycles width=0.9}
The part of the edges that the program counts (solid line with circles) and the part that a largest cut has (dashed line with squares), for the cycles with 3 to 15 vertices. For even cycles both are 1. For odd cycles the two parts have a gap, and it shrinks when the cycle grows.
:::

For odd $n$ the program stays below $n$ by $\frac n2 (1 - \cos\frac\pi n)$, which is close to $\frac{\pi^2}{4n}$. The cut stays below $n$ by 1. So on a long odd cycle the program sees nearly nothing of the one lost edge. In parts of the total, both losses are small. The smallest quotient among all cycles is the one for $n = 5$ in the table.

| $n$ | 3 | 5 | 7 | 9 | 11 | 13 | 15 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $\operatorname{sdp}(C_n)$ | 2.2500 | 4.5225 | 6.6534 | 8.7286 | 10.7772 | 12.8111 | 14.8361 |
| largest cut | 2 | 4 | 6 | 8 | 10 | 12 | 14 |
| quotient | 0.8889 | 0.8845 | 0.9018 | 0.9165 | 0.9279 | 0.9367 | 0.9437 |

## The constant is best possible for this program

The cycle with five vertices has the quotient $0.8845$, near to $\alpha_{\mathrm{GW}} = 0.8786$ but above it. Is there a graph with a smaller quotient? Feige and Schechtman answered this question [@feigeschechtman2002]. We state their theorem without proof: for each $\varepsilon > 0$ there is a graph with
$$ \operatorname{opt} < (\alpha_{\mathrm{GW}} + \varepsilon) \operatorname{sdp}(G) . $$ {#eq:sdpr-gap}
Their graphs have many vertices that are spread over a sphere in many dimensions. Two of them are joined if their angle is close to $\theta^*$ or larger. So the left inequality in @eq:sdpr-sandwich cannot be improved. A proof of a better constant must use a stronger bound than $\operatorname{sdp}(G, w)$. This is a statement about one program, and it says nothing about other algorithms. Section 11.9 comes back to them.

::: check chk:sdpr-bound
1. Find $\operatorname{sdp}(C_4)$ and an optimal solution of the dual.
2. The program has the value 100 for a graph with weights 1. What do you know about the largest cut?
3. The complete graph $K_4$ has the Laplacian eigenvalues 0, 4, 4, 4. Find the value of the program and the largest cut.
4. Why does the proof of part 2 of @prop:sdpr-eigenvalue-bound fail for the star with three leaves?
:::
