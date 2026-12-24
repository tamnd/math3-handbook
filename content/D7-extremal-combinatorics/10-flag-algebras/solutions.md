---
title: Solutions
---

## Check yourself

::: answer chk:flga-opening
1. There are 20 sets of three vertices. Two of them are the sides, with no edge, and the other 18 have two edges. So $d_0 = \frac1{10}$, $d_2 = \frac9{10}$ and $d_1 = d_3 = 0$. The formula gives $\frac13 \cdot \frac{18}{10} = \frac35$, and this is $9/15$.
2. By @eq:flga-edge-density $\rho = \frac23$. The left side of @eq:flga-first-square is $\frac13$, and the right side tends to $\frac49$. For $n \ge 5$ it is already larger than $\frac13$.
3. For the regular graphs, since all $x_v$ must be equal.
:::

::: answer chk:flga-flags
1. Four. The third vertex is adjacent to no root, to the root 1 only, to the root 2 only, or to both.
2. It says $1 = \sum_M p(M; G)$: the densities of the flags of one size add up to 1.
3. We need two disjoint sets with one nonroot each, and $G$ has only one nonroot.
:::

::: answer chk:flga-algebra
1. $e = \frac12 \alpha_1 + \alpha_3 + \frac12 \alpha_4 + \alpha_5$, since the coefficient of $M$ is $p(e; M)$.
2. $\varphi(\bar e) = 1 - \frac13 = \frac23$, and $\varphi(\alpha_3 + \alpha_5) = \varphi(e^2) = \frac19$.
3. The three elements $x_1, x_2, x_3$ of $[2]$ are equal with probability $\frac14$, and then there is no edge. If not, two are equal and the third is different, and this gives a path with two edges. So the values are $\frac14, 0, \frac34, 0$ for $0, 1, 2, 3$ edges.
:::

::: answer chk:flga-averaging
1. The graph is a path with the root 1 in the middle. The root 1 must be the middle, and the root 2 can be either end. These are 2 of the 6 injective maps, so $q_\sigma(F) = \frac13$.
2. $[\![ 1_\sigma ]\!] = 1$ and $[\![ e ]\!] = \rho$. Now use @eq:flga-one-square, and @eq:flga-cauchy-schwarz with $f = 1_\sigma - 2e$ and $g = 1_\sigma$.
3. Only $K_t \cup K_t$: three random vertices are in one clique with probability tending to $\frac14$, and otherwise they span one edge. For $C_n$ almost all samples have no edge, so the limit is 1. For $K_{t, 2t}$ it is $\frac1{27} + \frac8{27} = \frac13$.
:::

::: answer chk:flga-semidefinite
1. The step from $Y \ge x^{\mathsf T} Q x - \dots$ to the lower bound for $c(G)$, where $x^{\mathsf T} Q x \ge 0$.
2. The values are $c$, $\frac13 - \frac c3$ and $\frac23 - \frac c3$. For $c > \frac12$ the first is the largest, so $B = c$.
3. Its density in this limit is 0, by @prop:flga-sharp.
:::

::: answer chk:flga-pentagons
1. The entries are $-636, -12, 0, 0, 3, 1, 1, 0$. So the sum is $-1908 - 540 + 2664 + 948 + 276 = 1440$.
2. The ten graphs have positive densities in the limit of $C_5(t)$, and there the bound is attained. So $v(L)$ must be equal to $B$ by @prop:flga-sharp. The coefficient of $L$ in $s$ is 625 times the difference, so it is 0.
3. The density $p(C_5; G(t))$ needs at least 5 vertices, and we divide by $\binom{nt}{5}$.
:::

::: answer chk:flga-triangle-density
1. $t = 3$ and $w = 0$. Then $g(\frac34) = \frac{2 \cdot 3 \cdot 9}{9 \cdot 16} = \frac38$. With $t = 4$ and $w = 1$ the result is the same.
2. Take a clique on $\lfloor n / \sqrt2 \rfloor$ of the $n$ vertices, and leave the others isolated. Then $\rho \to \frac12$ and $\tau \to 2^{-3/2} \approx 0.354$, on the upper boundary.
3. No limit of graphs has this pair of densities.
:::

::: answer chk:flga-hypergraphs
1. There are five, one for each number of edges from 0 to 4. A triple in a set of four points is the complement of one point. So a 3-graph on four points is a choice of some of the points, and only their number matters.
2. A member of the class has at most 2 edges on 4 vertices. So the bound is $\frac12$.
3. Only the row of 1983, in @thm:esst-decaen and again in @ex:flga-first-bounds.
:::

::: answer chk:flga-computing
1. The roots have numbers, and an isomorphism of flags sends the root $i$ to the root $i$.
2. It answers no. The first diagonal entry is 0, and the entry next to it is 1. The vector $(-3, 1)$ gives $2 \cdot (-3) + 5 = -1 < 0$.
3. Four times for each choice of the root, since each of the two sets can come in 2 orders.
:::

## Exercises

::: solution exr:flga-cycle-samples
In $C_5$ there are 10 sets. Three vertices in a row span a path, and there are 5 such sets. The other 5 sets have exactly one edge. So $d_1 = d_2 = \frac12$, $d_0 = d_3 = 0$, and $\frac13(\frac12 + 1) = \frac12 = \frac5{10}$.

In $C_6$ there are 20 sets. Six of them are three vertices in a row, and two have no edge. The other 12 have one edge. So $d_0 = \frac1{10}$, $d_1 = \frac35$, $d_2 = \frac3{10}$, $d_3 = 0$, and $\frac13 (\frac35 + \frac35) = \frac25 = \frac6{15}$.
:::

::: solution exr:flga-marked-three
1. The complement exchanges edges and missing edges. So $\alpha_0 \leftrightarrow \alpha_5$ and $\alpha_1 \leftrightarrow \alpha_4$, because the complement of the edge $rx$ is $ry, xy$. Also $\alpha_2 \leftrightarrow \alpha_3$.
2. Two marks give the same flag if an isomorphism of the graph to itself sends one to the other.

| Graph | Flags | Graph | Flags |
|---|---|---|---|
| no edge | 1 | path with 3 edges | 2 |
| one edge | 2 | triangle and a vertex | 2 |
| two disjoint edges | 1 | 4-cycle | 1 |
| path with 2 edges and a vertex | 3 | triangle with one more edge | 3 |
| $K_{1,3}$ | 2 | $K_4$ without an edge | 2 |
| | | $K_4$ | 1 |

The sum is 20.
:::

::: solution exr:flga-edge-four
Let $M$ run over the 11 graphs on four vertices, and let $e(M)$ be the number of edges. A random pair in $M$ is an edge with probability $\frac{e(M)}{6}$. So $K_2 = \sum_M \frac{e(M)}{6} M$. If we delete one vertex of $C_5$, we get a path with 3 edges each time. So the edge density is $\frac36 = \frac12$.
:::

::: solution exr:flga-marked-edge
We have $e = \frac12 \alpha_1 + \alpha_3 + \frac12 \alpha_4 + \alpha_5$. By @ex:flga-average-table the average is
$$ \tfrac12 \cdot \tfrac23 D_1 + \tfrac13 D_2 + \tfrac12 \cdot \tfrac23 D_2 + D_3 = \tfrac13 D_1 + \tfrac23 D_2 + D_3 . $$
This is the chain rule for $\rho = K_2$, as in @eq:flga-edge-density.
:::

::: solution exr:flga-edge-square
1. The product counts three different nonroots that are all adjacent to the root. The edges between them are free. So $e^3$ is the sum of the four flags of size 4 in which the root is adjacent to all others, each with the coefficient 1. The nonroots span $D_0$, $D_1$, $D_2$ or $D_3$.
2. $[\![ e^2 ]\!] = \frac13 D_2 + D_3$. For $e^3$ the four graphs are $K_{1,3}$, the triangle with one more edge, $K_4$ without an edge, and $K_4$. They have 1, 1, 2 and 4 vertices that are adjacent to all others. So
$$ [\![ e^3 ]\!] = \tfrac14 K_{1,3} + \tfrac14 P + \tfrac12 K_4^- + K_4 , $$
where $P$ is the triangle with one more edge. In the limit of $K_{t,t}$ the value of $e$ is $\frac12$ for each root. So the averages are $\frac14$ and $\frac18$. The second way is this: $D_2$ has the density $\frac34$, and $\frac13 \cdot \frac34 = \frac14$. Four random vertices are split 3 to 1 with probability $\frac{8}{16}$, so $K_{1,3}$ has the density $\frac12$, and $\frac14 \cdot \frac12 = \frac18$. The other graphs contain triangles.
:::

::: solution exr:flga-many-triangles
1. For $\sigma = 1$ @eq:flga-cauchy-schwarz with $f = e$ and $g = 1_\sigma$ gives $\rho^2 \le \varphi([\![ e^2 ]\!])$, and $[\![ e^2 ]\!] = \frac13 D_2 + D_3$. The second inequality holds because $\rho = \varphi(\frac13 D_1 + \frac23 D_2 + D_3)$ and $\varphi(D_1) \ge 0$. So $2\rho^2 \le \varphi(\frac23 D_2 + 2 D_3) \le \rho + \tau$.
2. Suppose not. Then for each $i \ge 1$ there is a graph $G_i$ with at least $i$ vertices, with edge density at least $\rho_0$, and with fewer than $\frac1i n^3$ triangles, where $n$ is its number of vertices. By @prop:flga-limit-homomorphism a subsequence has a limit $\varphi$. It has $\rho \ge \rho_0 > \frac12$ and $\tau = 0$. This contradicts $\tau \ge \rho(2\rho - 1) > 0$.
:::

::: solution exr:flga-random-limit
1. Let $R$ be the random graph on $[m]$. The graph $R[S]$ for a fixed set $S$ of $\ell$ vertices is isomorphic to $F$ with probability $\varphi_p(F)$. So the mean of $p(F; R)$ is $\varphi_p(F)$ for each $m \ge \ell$. Sort the results by the isomorphism class $M$ of $R$. Then $\varphi_p(F) = \sum_M p(F; M)\, \varphi_p(M)$, and $\varphi_p$ is 0 on $\mathcal{K}^\emptyset$. In the same way the mean of $p(F_1, F_2; R)$ is $\varphi_p(F_1 \cdot F_2)$. For fixed disjoint sets $S_1, S_2$ the graphs $R[S_1]$ and $R[S_2]$ are independent, so this mean is $\varphi_p(F_1)\, \varphi_p(F_2)$. The unit is the graph with no vertices, with the value 1, and all values are at least 0.
2. $\varphi_p(D_0 + D_3) = (1-p)^3 + p^3 = 1 - 3p + 3p^2 = \frac14 + 3 (p - \frac12)^2$. So only for $p = \frac12$. A random coloring is as good as $K_{t,t}$ in the limit.
:::

::: solution exr:flga-induced-path
By @thm:flga-goodman $\varphi(D_1 + D_2) \le \frac34$, so $\varphi(D_2) \le \frac34$. In the limit of $K_{t,t}$ the density of $D_2$ is $\frac34$. So $\frac34$ is the largest value: at most about three quarters of all triples of a large graph span a path with two edges.
:::

::: solution exr:flga-rank-one
We have $[\![ e^2 ]\!] = \frac13 D_2$ without triangles, $[\![ e \bar e ]\!] = \frac13 (D_1 + D_2)$ and $[\![ \bar e^2 ]\!] = D_0 + \frac13 D_1$. So
$$ v(D_0) = c , \qquad v(D_1) = \tfrac13 (1 + c + 2b) , \qquad v(D_2) = \tfrac13 (2 + a + 2b) . $$
Suppose that all three are at most $\frac12$. Then $c \le \frac12$ and $a + 2b \le -\frac12$. Since the matrix is positive semidefinite, $a, c \ge 0$ and $b^2 \le ac \le \frac a2$, so $b \ge -\sqrt{a/2}$. Then
$$ a + 2b \ge a - \sqrt{2a} = \Bigl( \sqrt a - \tfrac{1}{\sqrt2} \Bigr)^2 - \tfrac12 \ge -\tfrac12 . $$
So equality holds everywhere: $a = \frac12$, $b = -\frac12$, and $b^2 = ac$ gives $c = \frac12$. This is the matrix of @ex:flga-mantel-matrix. Its rows are $\frac12(1, -1)$ and its negative, so the rank is 1.
:::

::: solution exr:flga-mix-certificates
1. Take all types of both certificates. Multiply the matrices of the first one by $\lambda$ and the matrices of the second one by $1 - \lambda$. They stay positive semidefinite. If the old values are $v_1(L)$ and $v_2(L)$, the new value is $v(L) = \lambda v_1(L) + (1 - \lambda) v_2(L)$, since the coefficients of $p(T; L)$ add up to 1. So $v(L) \le \lambda B_1 + (1 - \lambda) B_2$ for all $L$.
2. We have $v(L) \le B$, with equality exactly when $v_1(L) = B$ and $v_2(L) = B$. So these are the graphs that both certificates have in common. (The new bound is $B$ again, because no certificate can give less than the true maximum.)
:::

::: solution exr:flga-four-cycles
1. Choose random roots $u, v$ in a graph on four vertices, and let $x, y$ be the other two. In $[\![ N^2 ]\!] + [\![ N'^2 ]\!]$ the coefficient of the graph is the probability that both $x$ and $y$ are adjacent to both $u$ and $v$. Then $u, x, v, y$ is a cycle of length four, and the pairs $uv$ and $xy$ may be edges or not. In $C_4$ the roots must be one of the 2 pairs of opposite vertices, among 6 pairs. In $K_4^-$ they are the pair without an edge or the opposite pair, again 2 of 6. In $K_4$ every pair is good. In the other graphs on four vertices there is no cycle of length four.
2. Let $\sigma, \sigma'$ be the two types and $\varphi$ the limit. Put $x = \varphi([\![ N ]\!])$, $x' = \varphi([\![ N' ]\!])$, $y = \varphi([\![ N^2 ]\!])$, $y' = \varphi([\![ N'^2 ]\!])$. The averages of the units are $1 - \rho$ and $\rho$. So @eq:flga-cauchy-schwarz with $g = 1$ gives $x^2 \le (1 - \rho) y$ and $x'^2 \le \rho y'$. Then by @thm:cauchy-schwarz
$$ (x + x')^2 \le \bigl( \sqrt{1 - \rho} \sqrt{y} + \sqrt{\rho} \sqrt{y'} \bigr)^2 \le y + y' . $$
Also $x + x'$ is the probability that a random vertex is adjacent to two random others, so $x + x' = \varphi(\frac13 D_2 + D_3) \ge \rho^2$ by @exr:flga-many-triangles. So $y + y' \ge \rho^4$.
:::

::: solution exr:flga-ten-of-fourteen
Two vertices in the same part of a blow-up have the same neighbors. Suppose that four vertices of a blow-up of the pentagon span two disjoint edges $ab$ and $cd$ and nothing else. No two of the four have the same neighbors among them, so they lie in four different parts. But any four parts of the pentagon span a path with three edges. So this is impossible. Now $L_4$ and $L_7$ contain the edges $01$ and $23$, or $01$ and $34$, with no edge between them. $L_{11}$ is the path $4, 2, 0, 1, 3$, and it contains $42$ and $13$ in this way.

The graph $L_6$ is the path $2, 0, 1, 3$ and the vertex 4 without neighbors. The four vertices of the path have different neighbors, so they lie in four different parts. The vertex 4 is in one of these parts, or in the fifth part. In the first case it has the neighbors of a path vertex. In the second case it is adjacent to both ends of the path. Both are false.

For the other ten we give the part in $\{0, \dots, 4\}$ of each of the vertices $0, 1, 2, 3, 4$. The parts $i$ and $i + 1$ are joined, modulo 5.

| Graph | Parts | Graph | Parts |
|---|---|---|---|
| $L_1$ | 0, 0, 0, 0, 0 | $L_9$ | 0, 1, 4, 4, 2 |
| $L_2$ | 0, 1, 3, 3, 3 | $L_{10}$ | 0, 1, 1, 0, 3 |
| $L_3$ | 0, 1, 1, 3, 3 | $L_{12}$ | 0, 1, 1, 4, 2 |
| $L_5$ | 0, 1, 1, 1, 3 | $L_{13}$ | 0, 1, 4, 2, 3 |
| $L_8$ | 0, 1, 1, 1, 1 | $L_{14}$ | 0, 1, 1, 1, 0 |
:::

::: solution exr:flga-blowup-trick
1. Let $G$ be $K_r$-free with $n$ vertices and with $c$ induced subgraphs isomorphic to $T$. The blow-up $G(t)$ is $K_r$-free, since the vertices of a clique lie in different parts, and these parts come from a clique of $G$. It has at least $c\, t^h$ induced copies of $T$. So for $nt \ge h$
$$ p(T; G(t)) \ge \frac{c\, t^h}{\binom{nt}{h}} \ge \frac{h!\, c}{n^h} . $$
A subsequence has a limit $\varphi$, and $\varphi(T) \le B$ gives $c \le B n^h / h!$. For $T = K_2$, $r = 3$ and $B = \frac12$ this is $c \le \frac{n^2}{4}$, the exact theorem of Mantel.
2. The conclusion would be that a $C_5$-free graph has at most $\frac{n^2}{4}$ edges. But $K_4$ has only four vertices, so it is $C_5$-free, and it has $6 > 4$ edges. The step that fails is the blow-up: $K_4(2)$ contains a pentagon. For example, take two vertices from one part, one from each other part, and go round without using the two equal ones next to each other.
:::

::: solution exr:flga-goodman-small
Let $d(v)$ be the degrees in the first color. By the proof of @thm:flga-goodman the number of triangles with one color is $\binom n3 - \frac12 \sum_v d(v)(n - 1 - d(v))$.

1. For $n = 2k$ the product $d(2k - 1 - d)$ of integers is at most $k(k-1)$. So the number is at least
$$ \binom{2k}{3} - k \cdot k (k-1) = k(k-1) \Bigl( \frac{4k - 2}{3} - k \Bigr) = \frac{k(k-1)(k-2)}{3} = 2 \binom k3 . $$
Give the edges between two sets of $k$ vertices the first color, and all other edges the second color. Then the triangles with one color are the ones inside the two sets, and there are $2 \binom k3$ of them.
2. For $n = 7$ we have $d(6 - d) \le 9$, with equality only for $d = 3$. All seven degrees cannot be 3, since the sum of the degrees is even. So $\sum_v d(v)(6 - d(v)) \le 6 \cdot 9 + 8 = 62$, and the number is at least $35 - 31 = 4$. For equality we need six vertices of degree 3 and one of degree 2 or 4 in the first color. Take $K_{3,3}$, delete one edge $ab$, and add a new vertex with the neighbors $a$ and $b$. This graph has the degrees $3, 3, 3, 3, 3, 3, 2$.
:::

::: solution exr:flga-two-thirds
1. By @exr:flga-many-triangles $\tau \ge \frac23 (\frac43 - 1) = \frac29$. In the limit of $K_{t,t,t}$ the edge density is $\frac23$, and three random vertices are in three different parts with probability $\frac{3!}{27} = \frac29$.
2. As a function of $w$ the curve is $\frac{(t-1)(t - 2w)(t+w)^2}{t^2(t+1)^2}$. The derivative of $(t - 2w)(t+w)^2$ is
$$ -2(t+w)^2 + 2(t - 2w)(t+w) = -6w(t+w) . $$
From $w^2 = t(t - \rho(t+1))$ we get $\frac{dw}{d\rho} = -\frac{t(t+1)}{2w}$ for $w > 0$. The product of the two derivatives is
$$ g'(\rho) = \frac{t-1}{t^2(t+1)^2} \cdot 6w(t+w) \cdot \frac{t(t+1)}{2w} = \frac{3(t-1)(t+w)}{t(t+1)} . $$
When $\rho$ grows, $w$ decreases, and so $g'$ does not grow. So $g$ is concave on the interval.
3. On the left $t = 2$ and $w \to 0$, and the slope tends to $\frac{3 \cdot 2}{6} = 1$. On the right $t = 3$ and $w \to 1$, and it tends to $\frac{3 \cdot 2 \cdot 4}{12} = 2$. The parabola $\rho(2\rho - 1)$ has the slope $4\rho - 1 = \frac53$. Since $1 < \frac53 < 2$, the curve is above the parabola on both sides near the common point. It has a corner there.
:::

::: solution exr:flga-no-finite-graph
We have $\varphi(G) = p(G; G) = 1$. The values of $\varphi$ on the graphs with $n$ vertices add up to 1 and are at least 0. So $\varphi(F) = 0$ for each graph $F$ with $n$ vertices that is not isomorphic to $G$.

By @thm:ramsey-finite there is an $m \ge n$ such that each graph on $m$ vertices contains $n$ vertices that span a complete graph $K$ or a graph $E$ with no edge. So $p(K; M) + p(E; M) > 0$ for every $M \in \mathcal{F}^\emptyset_m$. The values $\varphi(M)$ add up to 1, so some $\varphi(M)$ is positive. By the chain rule $\varphi(K) + \varphi(E) \ge \varphi(M) \bigl( p(K; M) + p(E; M) \bigr) > 0$. So $K$ or $E$ is isomorphic to $G$.

For $\varphi_{1/2}$ all graphs have positive values. So $\varphi_{1/2}(G) < 1$ for each $G$ with $n \ge 2$ vertices, and no such $G$ has the same densities.
:::

::: solution exr:flga-complete-four
1. For a root in one part, a random vertex is adjacent to it with probability $\frac23$. So $e$ and $\bar e$ have the values $\frac23$ and $\frac13$. Two adjacent roots lie in two parts, and the third vertex lies in the part of 1, in the part of 2, or in the third part. So $N_2, N_1, N_{12}$ have the value $\frac13$ each, and $N_\emptyset$ has the value 0. By @prop:flga-sharp $a e + b \bar e$ must have the value 0, so $2a + b = 0$, and it is a multiple of $e - 2 \bar e$. In the same way $N_1 + N_2 - 2N_{12}$ is possible.
2. The entries of the table are the averages $s_1 = [\![ (e - 2\bar e)^2 ]\!]$ and $s_2 = [\![ (N_1 + N_2 - 2N_{12})^2 ]\!]$. For $s_1$ take the mean over a root and two of the other vertices. For $s_2$ take the mean over the ordered pairs of roots, with 0 for pairs that are not adjacent.

| $L$ | $\rho$ | $s_1$ | $s_2$ | $v(L)$ |
|---|---|---|---|---|
| no edge | 0 | 4 | 0 | $\frac23$ |
| one edge | $\frac16$ | 2 | 0 | $\frac12$ |
| path with 2 edges and a vertex | $\frac13$ | $\frac34$ | 0 | $\frac{11}{24}$ |
| two disjoint edges | $\frac13$ | 0 | 0 | $\frac13$ |
| $K_{1,3}$ | $\frac12$ | $\frac14$ | $\frac12$ | $\frac23$ |
| triangle and a vertex | $\frac12$ | $\frac14$ | 0 | $\frac{13}{24}$ |
| path with 3 edges | $\frac12$ | $-\frac12$ | $\frac16$ | $\frac{11}{24}$ |
| triangle with one more edge | $\frac23$ | $-\frac14$ | $-\frac12$ | $\frac12$ |
| $C_4$ | $\frac23$ | $-1$ | $\frac23$ | $\frac23$ |
| $K_4$ without an edge | $\frac56$ | 0 | $-\frac23$ | $\frac23$ |

3. The graphs in $K_{t,t,t}$ are the ones with no edge, $K_{1,3}$, $C_4$ and $K_4$ without an edge. Let $v = \rho + c_1 s_1 + c_2 s_2$. The graph with no edge gives $4 c_1 = \frac23$, so $c_1 = \frac16$. The last row gives $\frac56 - \frac23 c_2 = \frac23$, so $c_2 = \frac14$. With these numbers $K_{1,3}$ gives $\frac12 + \frac1{24} + \frac18 = \frac23$, and $C_4$ gives $\frac23 - \frac16 + \frac16 = \frac23$. The other values in the table are smaller. So $\rho \le \frac23$ in each limit of $K_4$-free graphs.
4. Use @exr:flga-blowup-trick with $r = 4$, $T = K_2$ and $B = \frac23$. The bound is $\frac23 \cdot \frac{n^2}{2} = \frac{n^2}{3}$.
5. The source defines flags for structures with any finite list of relations, whose class is closed under taking substructures. Look for the chain rule and the product. The words are more general, but the proofs count random sets as in this chapter.
:::

::: solution exr:flga-list-fourteen
There are $5^5 = 3125$ words $x_1 \dots x_5$ of parts. For each word join $i$ and $j$ if $x_i - x_j \equiv \pm 1 \pmod 5$, find the isomorphism class, and count. The function `Limit` of the package `flags` does this. The densities, times 625, are these.

| $L_1$ | $L_2$ | $L_3$ | $L_4$ | $L_5$ | $L_6$ | $L_7$ | $L_8$ | $L_9$ | $L_{10}$ | $L_{11}$ | $L_{12}$ | $L_{13}$ | $L_{14}$ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 31 | 20 | 60 | 0 | 40 | 0 | 0 | 80 | 120 | 30 | 0 | 120 | 24 | 100 |

The sum is 625.
:::

::: solution exr:flga-lean
For a triangle with the colors $x, y, z \in \{0, 1\}$ the number $xyz + (1-x)(1-y)(1-z)$ is 1 if all colors are equal, and 0 if not. Let $T$ be the sum over the 20 triangles, and let $d_v$ be the sum of the colors at the vertex $v$. After multiplying out and with $x^2 = x$ we get $2T - 4 = \sum_v (d_v - 2)(d_v - 3)$. Each term on the right is at least 0. In Lean the numbers $x_{ij}$ with $i < j$ are the colors.

```lean
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Tactic

theorem deg_ineq (d : ℤ) : 0 ≤ (d - 2) * (d - 3) := by
  rcases le_or_gt d 2 with h | h
  · exact mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
  · exact mul_nonneg (by omega) (by omega)

theorem goodman_six (x : Fin 6 → Fin 6 → ℤ)
    (col : ∀ i j, x i j = 0 ∨ x i j = 1) :
    2 ≤ ∑ i, ∑ j, ∑ k, if i < j ∧ j < k then
      x i j * x j k * x i k
        + (1 - x i j) * (1 - x j k) * (1 - x i k) else 0 := by
  have sq : ∀ i j, x i j * x i j = x i j := by
    intro i j
    rcases col i j with h | h <;> simp [h]
  have h0 := deg_ineq (x 0 1 + x 0 2 + x 0 3 + x 0 4 + x 0 5)
  have h1 := deg_ineq (x 0 1 + x 1 2 + x 1 3 + x 1 4 + x 1 5)
  have h2 := deg_ineq (x 0 2 + x 1 2 + x 2 3 + x 2 4 + x 2 5)
  have h3 := deg_ineq (x 0 3 + x 1 3 + x 2 3 + x 3 4 + x 3 5)
  have h4 := deg_ineq (x 0 4 + x 1 4 + x 2 4 + x 3 4 + x 4 5)
  have h5 := deg_ineq (x 0 5 + x 1 5 + x 2 5 + x 3 5 + x 4 5)
  simp only [Fin.sum_univ_six, Fin.isValue, Fin.reduceLT, and_true,
    and_false, ite_true, ite_false, add_zero, zero_add]
  linarith [sq 0 1, sq 0 2, sq 0 3, sq 0 4, sq 0 5, sq 1 2, sq 1 3,
    sq 1 4, sq 1 5, sq 2 3, sq 2 4, sq 2 5, sq 3 4, sq 3 5, sq 4 5]
```

The code was checked with Lean 4.36.0 and Mathlib.
:::
