---
title: Solutions
---

## Check yourself

::: answer chk:sdpr-opening
1. Take arrows with angles of 120 degrees. The value is $3 \cdot \frac12 (1 + \frac12) = \frac94$. A random line separates $3 \cdot \frac23 = 2$ pairs in the mean, and the largest cut has 2 edges.
2. Two opposite arrows in turn, $e, -e, e, -e, e, -e$. Each term is 1, and the value is 6. Each line that misses the arrows separates all six pairs.
3. Three neighbors in one room are two pairs that stay together. So at most 3 of the 5 pairs are separated.
:::

::: answer chk:sdpr-vectors
1. The entry 1 says $v_1 = v_2$. So $x_{23} = v_2 \cdot v_3 = v_1 \cdot v_3 = 0$, and this is the only number. With $v_3$ orthogonal to $v_1$ it works.
2. Take $v_1 = -v_2$ with the value 5, and $y = (\frac52, \frac52)$ with the sum 5. The matrix $\operatorname{Diag}(y) - \frac14 L$ has all entries $\frac54$, so it is positive semidefinite.
3. Yes. Maximize a number $t$ subject to $2 - 2 v_i \cdot v_j \ge t$ for all $i \neq j$. The number $t$ is at least 0 here, so $t = v_0 \cdot v_0$ for one more vector $v_0$, and all conditions are linear in the inner products.
4. It says $v_1 = v_2$. The vertices 1 and 2 must be on the same side.
:::

::: answer chk:sdpr-rounding
1. Both numbers are $\frac12$.
2. One side has the vector $e$ and the other one $-e$. With the probability 1 the number $g \cdot e$ is not 0, and then the plane separates the two sides. All edges are cut.
3. All vertices are on the same side, and the cut is empty. The value of this solution is $Z = 0$, so the theorem promises 0. The solution is feasible but in general not optimal.
4. For $\theta = 90^\circ$ and for $\theta = 180^\circ$. By the table and @fig:sdpr-constant the plane has the larger number before 90 degrees, and the program between 90 and 180 degrees.
:::

::: answer chk:sdpr-bound
1. The cycle is bipartite, so the value is 4. The largest eigenvalue is $2 - 2\cos\pi = 4$, and $y = (1, 1, 1, 1)$ is an optimal solution of the dual.
2. By @eq:sdpr-sandwich it has at least $87.856$ edges, and it is a whole number. So it has between 88 and 100 edges.
3. All permutations keep the weights, so the value is $\frac{4 \cdot 4}{4} = 4$. Two vertices on each side give a cut with 4 edges.
4. No permutation that keeps the edges moves the center to a leaf. So the diagonal entries of $P$ need not be equal. The eigenvector for 4 has the entry 3 at the center and $-1$ at the leaves, so they are $\frac{9}{12}$ and $\frac{1}{12}$.
:::

::: answer chk:sdpr-solve
1. No. The matrix is not feasible, and also the value of a feasible matrix is no upper bound if it is not optimal. An upper bound comes from the dual, after its repair.
2. For $n = 3$ we have $\frac{2 \cdot 3}{2} = 3$, so 2 dimensions. For $n = 10$ we have $\frac{4 \cdot 5}{2} = 10$, so 4 dimensions.
3. In the walk. If $X$ is optimal, the value cannot grow in either direction, so the factor of $t$ is 0. For a feasible $X$ the value can fall on the way to the end.
:::

::: answer chk:sdpr-quadratic
1. The form is $(x_1 + \dots + x_n)^2$ for signs and $\lVert v_1 + \dots + v_n \rVert^2$ for vectors. Both are at most $n^2$, with equality if all are equal. Then the rounding gives equal signs and the value $n^2$ each time.
2. The terms are $0.25$ and $\frac{1}{384} = 0.00260\ldots$, with the sum $0.25260\ldots$ The next terms add less than $0.0001$.
:::

::: answer chk:sdpr-two-sat
1. The literals have the vectors $-v_1$ and $-v_2$, so the clause counts $\frac14 (3 - v_0 \cdot v_1 - v_0 \cdot v_2 - v_1 \cdot v_2)$. Both true: $\frac14 (3 - 3) = 0$. One true, one false: $\frac14 (3 - 1 + 1 + 1) = 1$. Both false: $\frac14 (3 + 1 + 1 - 1) = 1$.
2. Exactly one of the two clauses is true, so the optimum is 1. The program has the value $\frac12 (1 + v_0 \cdot v_1) + \frac12 (1 - v_0 \cdot v_1) = 1$ for all vectors. After the rounding exactly one clause is true.
3. More than $0.878 \, m$ clauses. A fair coin gives $\frac34 m$.
:::

::: answer chk:sdpr-coloring
1. Turn by $\frac67 \pi$ in each step, which is $154.28\ldots$ degrees. After seven steps we have made three full turns. Neighbors have an angle of more than 120 degrees.
2. $t = \log_3 27 + 2 = 5$ planes and at most $2^5 = 32$ colors.
3. It separates the two sides, with the probability 1. So it finds a coloring with two colors.
:::

::: answer chk:sdpr-computing
1. The largest cut is at most 34. The theorem holds for all unit vectors, so some plane gives at least $0.878 \cdot 31.2 = 27.3\ldots$ edges, and the largest cut has at least 28. We do not know if the vectors are optimal. The best value is between 31.2 and 34.9.
2. For the vertex 1, $s_1 = v_2 + v_3 = (0, 2)$, so $v_1$ becomes $(0, -1)$. The value before is $\frac12 + \frac12 + 0 = 1$ and after the step it is $1 + 1 + 0 = 2$. For the vertex 2, $s_2 = (0, -1) + (0, 1) = 0$, and $v_2$ stays. For the vertex 3, $s_3 = 0$ too. The round ends with the value 2, below the best value $\frac94$.
3. $0.95 > \frac{16}{17}$, so P = NP by the theorem of Håstad.
:::

## Exercises

::: solution exr:sdpr-two-vertices
The program is: maximize $\frac w2 (1 - s)$ for $-1 \le s \le 1$, because $s = v_1 \cdot v_2$ takes exactly these values. For $w > 0$ the best $s$ is $-1$, with the value $w$. This is the cut that separates the two vertices. For $w < 0$ the best $s$ is 1, with the value 0. This is the empty cut. So in both cases the value is the weight of a cut.
:::

::: solution exr:sdpr-bipartite
No term $\frac12 (1 - v_i \cdot v_j)$ is larger than 1, so the value is at most the total weight $W$. Take a unit vector $e$, and give $e$ to one side and $-e$ to the other side. All terms are 1, so the value is $W$.

In an optimal solution each term is 1, because all weights are positive. So $v_i \cdot v_j = -1$ and $v_j = -v_i$ for each edge. Begin at one vertex with the vector $e$. The graph is connected, so all other vectors follow: they are $e$ on the side of this vertex and $-e$ on the other side. The optimal solutions are exactly these, one for each unit vector $e$.
:::

::: solution exr:sdpr-right-angle
1. The probability is $\frac{90}{180} = \frac12$.
2. Each of the three pairs is separated with the probability $\frac12$, so the expected number is $\frac32$.
3. A plane separates no pair or exactly two pairs, because three signs are all equal or split 2 to 1. Let $p$ be the probability of two pairs. Then $2p = \frac32$, so $p = \frac34$. All three are on the same side with the probability $\frac14$.
:::

::: solution exr:sdpr-three-by-three
*The first matrix: yes.* Take $v_1 = (1, 0)$, $v_2 = (0, 1)$ and $v_3 = (0.8, 0.6)$. One dimension is not enough, because $v_1 \cdot v_2 = 0$.

*The second matrix: no.* If the vectors exist, then
$$ \lVert v_2 + v_3 - 1.8 \, v_1 \rVert^2 = 2 + 2 \cdot 0.1 - 2 \cdot 1.8 \cdot 1.8 + 1.8^2 = 2.2 - 3.24 < 0 , $$
which is impossible. In angles: $v_2$ and $v_3$ are both less than 26 degrees away from $v_1$, but they would have an angle of more than 84 degrees.
:::

::: solution exr:sdpr-complete
We have $0 \le \lVert v_1 + \dots + v_n \rVert^2 = n + 2 \sum_{i<j} v_i \cdot v_j$. So the sum of all $v_i \cdot v_j$ with $i < j$ is at least $-\frac n2$, and the value of the program is
$$ \frac12 \Bigl( \frac{n(n-1)}{2} - \sum_{i<j} v_i \cdot v_j \Bigr) \le \frac12 \Bigl( \frac{n(n-1)}{2} + \frac n2 \Bigr) = \frac{n^2}{4} . $$
Equality holds if the sum of the vectors is 0. The corners of a regular polygon with $n$ corners do this, and for $n = 2$ two opposite vectors.

A cut with $k$ vertices on one side has $k(n - k)$ edges. The largest one has $\frac{n^2}{4}$ edges for even $n$ and $\frac{n^2 - 1}{4}$ edges for odd $n$. So the program is exact for even $n$, and for odd $n$ the quotient is $1 - \frac{1}{n^2}$.
:::

::: solution exr:sdpr-directed
*Part 1.* The vertex $i$ is in $U$ if $v_i = v_0$, and outside if $v_i = -v_0$. The arc from $i$ to $j$ counts if $i$ is in $U$ and $j$ is not. For signs this is
$$ \frac{1 + v_0 \cdot v_i}{2} \cdot \frac{1 - v_0 \cdot v_j}{2} = \frac{1 + v_0 \cdot v_i - v_0 \cdot v_j - v_i \cdot v_j}{4} . $$
Maximize the sum of $w$ times the right side over all unit vectors.

*Part 2.* For the cycle $1, 2, 3$ the terms with $v_0$ cancel. The value is $\frac14 (3 - v_1 \cdot v_2 - v_2 \cdot v_3 - v_3 \cdot v_1)$, and by @ex:sdpr-triangle it is at most $\frac14 (3 + \frac32) = \frac98$, which three vectors with angles of 120 degrees reach. The optimum is 1: a set of one or two vertices has one arc that leaves it.

*Part 3.* Take $v_0 = (1, 0, 0)$ and $v_i = (\frac12, \frac{\sqrt3}{2}, 0)$. For $v_j = (-\frac12, a, b)$ we need $-\frac14 + \frac{\sqrt3}{2} a = -\frac12$, so $a = -\frac{1}{2\sqrt3}$, and $b^2 = 1 - \frac14 - \frac1{12} = \frac23$. The program counts $\frac14 (1 + \frac12 + \frac12 + \frac12) = \frac58$.

Of the three pairs of $v_0, v_i, v_j$ the plane separates none or two. The angles are 60, 120 and 120 degrees, so the pairs are separated with the probabilities $\frac13, \frac23, \frac23$. The arc counts if $v_0, v_j$ and $v_i, v_j$ are the two separated pairs. This has the probability $\frac12 (\frac23 + \frac23 - \frac13) = \frac12$. The quotient is $\frac12 : \frac58 = 0.8 < \alpha_{\mathrm{GW}}$. So the constant $\alpha_{\mathrm{GW}}$ does not follow term by term. The proof of @thm:sdpr-max-2sat fails here because of a negative constant: the term is a sum of numbers $\frac12 (1 \pm u \cdot v)$ with the factor $\frac12$ and of the constant $-\frac12$,
$$ \frac{1 + v_0 \cdot v_i - v_0 \cdot v_j - v_i \cdot v_j}{4} = \frac12 \cdot \frac{1 + v_0 \cdot v_i}{2} + \frac12 \cdot \frac{1 - v_0 \cdot v_j}{2} + \frac12 \cdot \frac{1 - v_i \cdot v_j}{2} - \frac12 . $$
:::

::: solution exr:sdpr-triangles
*Part 1.* For signs $a, b, c$ we have $ab + bc + ac = \frac12 \bigl( (a + b + c)^2 - 3 \bigr) \ge \frac12 (1 - 3) = -1$, because the sum of three signs is odd. This is the first inequality. The second one is the first one with $-x_k$ in the place of $x_k$. So each cut is still feasible.

*Part 2.* Use the first inequality for the vertices 1, 2, 3 and for 3, 4, 5, and the second one with $i = 1$, $j = 5$, $k = 3$:
$$ x_{12} + x_{23} + x_{13} \ge -1 , \qquad x_{34} + x_{45} + x_{35} \ge -1 , \qquad x_{15} - x_{35} - x_{13} \ge -1 . $$
In the sum $x_{13}$ and $x_{35}$ cancel, and $x_{12} + x_{23} + x_{34} + x_{45} + x_{15} \ge -3$ is left. So the value is at most $\frac12 (5 + 3) = 4$, and the largest cut has this value.

*Part 3.* No. The vectors 1 and 3 have an angle of $360 - 288 = 72$ degrees, so $x_{12} + x_{23} + x_{13} = 2 \cos 144^\circ + \cos 72^\circ = -1.309\ldots < -1$.
:::

::: solution exr:sdpr-half
*Part 1.* All angles are $\frac\pi2$, so each edge is separated with the probability $\frac12$, and the expected weight is $\frac12 W$. Some plane gives at least the mean.

*Part 2.* The matrix with ones on the diagonal and $-\frac{1}{n-1}$ outside is $\frac{n}{n-1} I - \frac{1}{n-1} J$, where $J$ has all entries 1. For a vector $z$ its quadratic form is $\frac{1}{n-1} \bigl( n \sum_i z_i^2 - (\sum_i z_i)^2 \bigr) \ge 0$, by the inequality of Cauchy and Schwarz. So @prop:sdpr-gram gives the vectors. Each edge is separated with the probability
$$ \frac1\pi \arccos \Bigl( -\frac{1}{n-1} \Bigr) = \frac12 + \frac1\pi \arcsin \frac{1}{n-1} \ge \frac12 + \frac{1}{\pi(n-1)} , $$
since $\arcsin t \ge t$ for $0 \le t \le 1$. Multiply by the weights and add.
:::

::: solution exr:sdpr-corners
*Part 1.* The three entries outside the diagonal are 1 or $-1$. If such a matrix is $(1 - t) Y + t Z$ with $0 < t < 1$ and $Y, Z \in K$, then each entry 1 is a mean of two numbers that are at most 1, so both are 1. In the same way for $-1$. So $Y = Z$.

*Part 2.* Let $X$ have the unit vectors $v_1, v_2, v_3$ in the plane. No two of them are parallel, because no entry is 1 or $-1$. Three vectors in the plane satisfy an equation $c_1 v_1 + c_2 v_2 + c_3 v_3 = 0$ with $c \neq 0$. If one $c_i$ is 0, the two other vectors are parallel. So all $c_i$ are different from 0, and $c^{\mathsf T} X c = 0$.

Let $X = (1 - t) Y + t Z$ with $0 < t < 1$. Both $c^{\mathsf T} Y c$ and $c^{\mathsf T} Z c$ are at least 0, and their mean is 0, so both are 0. For the vectors $u_i$ of $Y$ this says $c_1 u_1 + c_2 u_2 + c_3 u_3 = 0$. Hence $c_3^2 = \lVert c_1 u_1 + c_2 u_2 \rVert^2 = c_1^2 + c_2^2 + 2 c_1 c_2 \, y_{12}$, and this equation determines $y_{12}$. The same holds for $y_{13}$ and $y_{23}$. So $Y$ is determined by $c$, and $Y = Z = X$.

*Part 3.* If $X$ has the rank 3, it is positive definite. Small changes of $x_{12}$ in both directions stay in $K$, so $X$ is no corner. If the rank is 2 and some entry is $\pm 1$, say $x_{12} = \sigma$, then $v_2 = \sigma v_1$ and $x_{23} = \sigma x_{13}$. The matrices with $x_{12} = \sigma$, $x_{13} = s$, $x_{23} = \sigma s$ for $-1 \le s \le 1$ are a segment in $K$. Since the rank is 2, $\lvert x_{13} \rvert < 1$, and $X$ is inside the segment. If the rank is 1, all vectors are $e$ or $-e$, and $X$ is one of the four matrices of part 1.
:::

::: solution exr:sdpr-near-bipartite
*Part 1.* Put $\beta = \frac12 (\pi - \theta) \in [0, \frac\pi2]$. Then $q = \frac12 (1 + \cos\theta) = \cos^2 \frac\theta2 = \sin^2 \beta$. The edge stays together with the probability $1 - \frac\theta\pi = \frac{2\beta}{\pi}$. The sine is concave on $[0, \frac\pi2]$ and is 0 and 1 at the ends, so $\frac{2\beta}{\pi} \le \sin\beta = \sqrt q$.

*Part 2.* For the optimal vectors let $q_{ij}$ be the loss on the edge $ij$. The mean loss with the weights $\frac{w_{ij}}{W}$ is $\sum_{ij} \frac{w_{ij}}{W} q_{ij} = x$. By part 1 the expected weight of the edges that stay together is at most
$$ \sum_{ij} w_{ij} \sqrt{q_{ij}} = W \sum_{ij} \frac{w_{ij}}{W} \sqrt{q_{ij}} \le W \sqrt x , $$
because the square root is concave (@prop:jensen-finite). So the expected weight of the cut is at least $(1 - \sqrt x) W$.

*Part 3.* For odd $n$ the program loses $x = \frac12 (1 - \cos\frac\pi n) = \sin^2 \frac{\pi}{2n}$ of the edges of $C_n$, and the largest cut loses $\frac1n$. For large $n$ we have $\sqrt x \approx \frac{\pi}{2n}$, so the cut loses about $\frac2\pi \sqrt x$. So the square root is needed, and only the factor in front of it can be better.
:::

::: solution exr:sdpr-dimension
*Part 1.* The unit vectors of $\mathbb{R}^1$ are 1 and $-1$. Neighbors have a product of at most $-\frac12$, so they get different signs. This is a coloring with two colors. Conversely, the two colors 1 and $-1$ are a vector coloring.

*Part 2.* If a coloring exists, use three vectors with angles of 120 degrees. Now let a vector coloring in the plane be given. Divide the circle into three arcs of 120 degrees, where each arc contains its first point and not its last one. Two points in the same arc have an angle of less than 120 degrees, so they are not neighbors. The arcs are the three colors.

*Part 3.* The triangle is not bipartite, and it has a coloring with three colors, so the dimension is 2. The Petersen graph contains a cycle with five vertices, so it is not bipartite. Its vertices are the pairs from $\{1, \dots, 5\}$, and disjoint pairs are neighbors. Color the pairs with 1 red, the pairs with 2 and without 1 blue, and the pairs $34, 35, 45$ green. Two pairs with the same color have a common element. So the dimension is 2 again. The Grötzsch graph has no coloring with three colors, so 2 dimensions are not enough, and @ex:sdpr-groetzsch needs 3. The dimension is 3.
:::

::: solution exr:sdpr-exactly-two
*Part 1.* A clause with two literals of different variables is false for one of the four cases, so it is true with the probability $\frac34$. The expected weight is $\frac34 W$. Without a coin, decide the variables one after the other, and choose each time the value for which the expected weight of the true clauses is larger, where the undecided variables stay random. The expected weight never falls, see @prop:lpro-derandomize. At the end it is the weight of the true clauses.

*Part 2.* Take the four clauses "$x$ or $y$", "$x$ or $\neg y$", "$\neg x$ or $y$", "$\neg x$ or $\neg y$" with equal weights. Each choice of truth values makes exactly one of them false.
:::

::: solution exr:sdpr-derandomize
*Part 1.* Four values of $h$ at different $x_1, \dots, x_4$ determine $a, b, c, d$ modulo the prime $p$, because the matrix with the rows $(1, x_i, x_i^2, x_i^3)$ has the determinant $\prod_{i < j} (x_j - x_i) \not\equiv 0$. We have $p \ge k \ge 18$, so there are four different $x$. So the $p^4$ choices of $(a, b, c, d)$ correspond to the $p^4$ possible values one to one. Hence the four values are independent, and each one is uniform on $\{0, \dots, p-1\}$. Then $h - \frac{p-1}{2}$ is uniform on $\{-m, \dots, m\}$ with $p = 2m + 1$. Its mean is 0, its second moment is $\frac{p^2 - 1}{12}$, and its fourth moment is $\frac{(p^2 - 1)(3p^2 - 7)}{240}$. So $\mathbb{E}[\sigma^2] = 1$ and
$$ \mathbb{E}[\sigma^4] = \frac{144}{(p^2-1)^2} \cdot \frac{(p^2 - 1)(3p^2 - 7)}{240} = \frac35 \cdot \frac{3p^2 - 7}{p^2 - 1} < \frac95 < 3 . $$

*Part 2.* Let $s_1, \dots, s_k$ be the rows of $S$, and let $v, w$ be two of the vectors $v_i$. Then the inner product of the two new vectors is $\frac1k \sum_a Y_a$ with $Y_a = (s_a \cdot v)(s_a \cdot w)$. We have $\mathbb{E}[Y_a] = \sum_x v(x) w(x) = v \cdot w$. For $a \neq b$ the product $Y_a Y_b$ is a sum of terms with two entries of the row $a$ and two entries of the row $b$. At most four different entries occur, so they are independent, and $\mathbb{E}[Y_a Y_b] = \mathbb{E}[Y_a] \mathbb{E}[Y_b]$.

For one row expand the square. A product of four entries of $s_a$ has the mean 0 unless the entries are equal in pairs. This gives
$$ \mathbb{E}[Y_a^2] = \sum_x v(x)^2 w(x)^2 \, \mathbb{E}[\sigma^4] + \sum_{x \neq y} \bigl( v(x)^2 w(y)^2 + 2 v(x) w(x) v(y) w(y) \bigr) \le 1 + 2 (v \cdot w)^2 , $$
because $\mathbb{E}[\sigma^4] \le 3$ and $v, w$ have the length 1. So the variance of $Y_a$ is at most $1 + (v \cdot w)^2 \le 2$. The variance of the mean of $k$ numbers with $\mathbb{E}[Y_a Y_b] = \mathbb{E}[Y_a] \mathbb{E}[Y_b]$ is the sum of the variances divided by $k^2$, so it is at most $\frac2k$.

*Part 3.* For two vertices let $A = \lVert u_i \rVert^2 - 1$ and $B = \lVert u_j \rVert^2 - 1$. If both are not zero vectors, then $u_i \cdot u_j = \lVert u_i \rVert \lVert u_j \rVert \, \hat u_i \cdot \hat u_j$, and this is also true if one of them is 0. So
$$ \lvert \hat u_i \cdot \hat u_j - u_i \cdot u_j \rvert \le \bigl\lvert 1 - \lVert u_i \rVert \lVert u_j \rVert \bigr\rvert \le \lvert A \rvert + \lvert B \rvert . $$
The last step holds because $\lVert u_i \rVert \lVert u_j \rVert$ is between the smaller and the larger one of the two squares $1 + A$ and $1 + B$. By part 2 and $\mathbb{E}[\lvert Y \rvert] \le \sqrt{\mathbb{E}[Y^2]}$, each of the three numbers $\lvert A \rvert$, $\lvert B \rvert$ and $\lvert u_i \cdot u_j - v_i \cdot v_j \rvert$ has a mean of at most $\sqrt{2/k}$. So $\hat u_i \cdot \hat u_j$ differs from $v_i \cdot v_j$ in the mean by at most $3 \sqrt{2/k}$, and the expected value of the program at the vectors $\hat u_i$ is at least
$$ \operatorname{sdp}(G, w) - \frac W2 \cdot 3 \sqrt{2/k} \ge \Bigl( 1 - 3 \sqrt{2/k} \Bigr) \operatorname{sdp}(G, w) \ge (1 - \delta) \operatorname{sdp}(G, w) . $$
Here we used $W \le 2 \operatorname{opt} \le 2 \operatorname{sdp}(G, w)$ and $k \ge 18 / \delta^2$. Some choice of $a, b, c, d$ is at least as good as the mean.

*Part 4.* Take any $n$ vectors $\hat u_1, \dots, \hat u_n$ in $\mathbb{R}^k$, and count the sign patterns $(\operatorname{sign}(g \cdot \hat u_i))_{i \le n}$ of all $g$ for which none of these numbers is 0. Let $f(n, k)$ be the largest count over all choices of the vectors. For $k = 1$ and for $n = 1$ it is at most 2. Let $n, k \ge 2$. Each pattern of $n$ vectors gives a pattern of the first $n - 1$ vectors. If such a pattern comes from two patterns, there are $g$ and $g'$ with the same signs on the first $n - 1$ vectors and with different signs on $\hat u_n$. On the segment from $g$ to $g'$ there is a point $z$ with $z \cdot \hat u_n = 0$, and it still has the same signs on the first $n - 1$ vectors. So the pattern also comes from the projections of these vectors to the space $\{ z : z \cdot \hat u_n = 0 \}$ of dimension $k - 1$. There are at most $f(n - 1, k - 1)$ such patterns. By induction
$$ f(n, k) \le f(n - 1, k) + f(n - 1, k - 1) \le 2 (n-1)^{k-1} + 2 (n-1)^{k-2} = 2 n (n-1)^{k-2} \le 2 n^{k-1} . $$

To find the patterns, take the vectors one after the other and keep the list of all patterns of the first $j$ vectors. For each pattern $\varepsilon$ in the list and for each sign of the next vector, test if the inequalities $\varepsilon_i \, \hat u_i \cdot g \ge 1$ for $i \le j + 1$ have a solution $g \in \mathbb{R}^k$. If they have one, then we can use parts 3 and 4 of @thm:pldy-faces. They give a set of at most $k$ of the inequalities with this property: if we make them equations, all solutions of the equations satisfy the other inequalities. So we try all sets of at most $k$ inequalities, solve the linear equations, and test one solution. For fixed $k$ these are polynomially many small systems for each of the at most $4 n^{k-1}$ candidates.

*Part 5.* Since $\delta$ is fixed, $k$ is fixed. We can take $r \le n$. Between $kr$ and $2kr$ there is a prime number, by the postulate of Bertrand, which we use without proof. So $p \le 2kn$. Try all $p^4$ choices of $a, b, c, d$ and keep the vectors $\hat u_i \in \mathbb{R}^k$ with the largest value, which is at least $(1 - \delta) \operatorname{sdp}(G, w)$. By @thm:sdpr-goemans-williamson a random plane for these vectors gives an expected weight of at least $\alpha_{\mathrm{GW}} (1 - \delta) \operatorname{sdp}(G, w)$. With the probability 1 it contains no $\hat u_i$, so its cut is among the splits of part 4. The best split in the list has at least this weight.
:::

::: solution exr:sdpr-clusters
*Part 1.* Number the groups, and give the photos in the group $k$ the unit vector $e_k$. Then $v_i \cdot v_j$ is 1 in the same group and 0 otherwise, so the vectors are feasible, and the program counts the gain.

*Part 2.* The two planes are independent, so the probability is $(1 - s)^2$ with $s = \frac\theta\pi$. The condition $v_i \cdot v_j \ge 0$ says $0 \le s \le \frac12$.

*Part 3.* The expected gain of the pair is $p_{ij} (1 - s)^2 + m_{ij} (2s - s^2)$, and the program counts $p_{ij} \cos \pi s + m_{ij} (1 - \cos \pi s)$. So for $0 \le s \le \frac12$ we need
$$ (1 - s)^2 \ge \tfrac34 \cos \pi s \qquad \text{and} \qquad 2s - s^2 \ge \tfrac34 (1 - \cos \pi s) . $$
For the first one let $f(s) = (1 - s)^2 - \frac34 \cos \pi s$. The second derivative $2 + \frac34 \pi^2 \cos \pi s$ is positive, so $f$ is convex and lies above each of its tangents. At $s_0 = 0.23$ we have $f(s_0) = 0.0303\ldots$ and $f'(s_0) = 0.018\ldots$ So $f(s) \ge 0.030 - 0.019 \cdot 0.23 > 0$ for $0 \le s \le s_0$, and $f(s) \ge 0.030$ for larger $s$.

For the second one let $h(s) = 2s - s^2 - \frac34 + \frac34 \cos \pi s$. The second derivative $-2 - \frac34 \pi^2 \cos \pi s$ is negative, so $h$ is concave. Since $h(0) = 0$ and $h(\frac12) = 1 - \frac14 - \frac34 = 0$, it is at least 0 between them.

Multiply by $p_{ij}$ and $m_{ij}$ and add over all pairs. The expected gain is at least $\frac34$ of the value of the program, so also at least $\frac34$ of the best possible gain.
:::

::: solution exr:sdpr-clebsch
*Part 1.* If two words $x$ and $x'$ differ exactly in the place $k$, then $z_a(x') = (-1)^{a_k} z_a(x)$. If they differ in all places, $z_a(x') = (-1)^{\lvert a \rvert} z_a(x)$, where $\lvert a \rvert$ is the number of ones in $a$. So $z_a$ is an eigenvector of $L$ with the eigenvalue
$$ 5 - \sum_{k=1}^{4} (-1)^{a_k} - (-1)^{\lvert a \rvert} = 1 + 2 \lvert a \rvert - (-1)^{\lvert a \rvert} . $$
For $\lvert a \rvert = 0, 1, 2, 3, 4$ this is $0, 4, 4, 8, 8$. Two different vectors $z_a$ are orthogonal: if $a$ and $b$ differ in the place $k$, the words $x$ in pairs that differ only in the place $k$ give terms $\pm 1$ that cancel. So we have a basis of 16 eigenvectors, and the eigenvalues are 0 once, 4 ten times and 8 five times.

*Part 2.* For two words $x$ and $y$, the permutation that adds $x + y$ modulo 2 to each word keeps the edges and moves $x$ to $y$. By @prop:sdpr-eigenvalue-bound the value is $\frac{16 \cdot 8}{4} = 32$. The graph has $\frac{16 \cdot 5}{2} = 40$ edges. Put the words with an even number of ones on one side. Then all 32 edges that change one bit are cut. So the largest cut has 32 edges, and the program is exact.

*Part 3.* All angles are $\arccos(-\frac35) = 126.86\ldots$ degrees, so the plane separates each edge with the probability $0.7048\ldots$ The expected cut is $40 \cdot 0.7048\ldots = 28.19\ldots$, which is 88.1 percent of 32. The largest cut is another optimal solution, with vectors in one dimension, and the random plane keeps it. So the rounding depends on the optimal solution that the solver finds.
:::

::: solution exr:sdpr-two-over-pi
*Part 1.* $A$ is a table of inner products with the factor $\frac{1}{N^2} > 0$, so $A \succeq 0$. The entry $(k, l)$ of $\sum_i v_i v_i^{\mathsf T}$ is $\sum_i v_i(k) v_i(l)$. For $k = l$ each term is $\frac1d$, and the sum is $\frac Nd$. For $k \neq l$ half of the terms are $\frac1d$ and half are $-\frac1d$, so the sum is 0.

*Part 2.* We have
$$ \sum_{k,l} M_{kl}^2 = \frac{1}{N^2} \sum_{k,l} \sum_{i,j} u_i(k) v_i(l) u_j(k) v_j(l) = \frac{1}{N^2} \sum_{i,j} (u_i \cdot u_j)(v_i \cdot v_j) = \sum_{i,j} a_{ij} \, u_i \cdot u_j . $$
Call this number $F$. Also $F = \sum_{k,l} M_{kl} \cdot \frac1N \sum_i u_i(k) v_i(l) = \frac1N \sum_i u_i \cdot M v_i$. Since the $u_i$ are unit vectors, two uses of the inequality of Cauchy and Schwarz give
$$ F \le \frac1N \sum_i \lVert M v_i \rVert \le \sqrt{ \frac1N \sum_i \lVert M v_i \rVert^2 } = \sqrt{ \operatorname{tr} \Bigl( M \cdot \frac1N \sum_i v_i v_i^{\mathsf T} \cdot M^{\mathsf T} \Bigr) } = \sqrt{ \frac Fd } . $$
So $F^2 \le \frac Fd$ and $F \le \frac1d$. For $u_i = v_i$ we get $M = \frac1d I$ and $F = d \cdot \frac{1}{d^2} = \frac1d$. So these vectors are optimal.

*Part 3.* For fixed $i$ and random $j$ the $d$ products of the signs of the entries are independent fair signs $\eta_1, \dots, \eta_d$, and $T = \frac1d \sum_k \eta_k$. The mean of $(\sum_k \eta_k)^2$ is $d$. In the fourth power only products with equal pairs have a mean different from 0: $d$ terms $\eta_k^4$ and $3 d(d-1)$ terms $\eta_k^2 \eta_l^2$. So the mean is $3d^2 - 2d$. Hence $\mathbb{E}[T^2] = \frac1d$ and $\mathbb{E}[T^4] = \frac{3d^2 - 2d}{d^4} \le \frac{3}{d^2}$.

*Part 4.* By @eq:sdpr-series, $t \arcsin t = t^2 + \sum_{k \ge 1} c_k t^{2k+2}$ with $c_k > 0$. For $\lvert t \rvert \le 1$ and $k \ge 1$ we have $t^{2k+2} \le t^4$. At $t = 1$ the series says $\sum_{k \ge 1} c_k = \frac\pi2 - 1$.

*Part 5.* By @eq:sdpr-arcsine the expected value is $\frac2\pi \sum_{i,j} a_{ij} \arcsin(v_i \cdot v_j)$. This is $\frac2\pi$ times the mean of $T \arcsin T$ over all pairs $i, j$, and by parts 3 and 4
$$ \frac2\pi \, \mathbb{E}[T \arcsin T] \le \frac2\pi \Bigl( \frac1d + \Bigl( \frac\pi2 - 1 \Bigr) \frac{3}{d^2} \Bigr) < \frac2\pi \Bigl( 1 + \frac2d \Bigr) \frac1d , $$
since $3 (\frac\pi2 - 1) = 1.712\ldots$ The value of the program is $\frac1d$ by part 2. So for each $\varepsilon > 0$ there are a matrix $A \succeq 0$ and optimal vectors for which the rounding gets in the mean less than $\frac2\pi + \varepsilon$ times the value of the program. No larger constant can stand in @thm:sdpr-nesterov.

*Part 6.* Let $x_i = \sqrt d \, v_i(1)$, the sign of the first entry. Then $\sum_{i,j} a_{ij} x_i x_j = \lVert \frac1N \sum_i x_i v_i \rVert^2$. By part 1 the sum in it is $\sqrt d$ times the first column of $\frac Nd I$. So the value is $\bigl( \frac{\sqrt d}{d} \bigr)^2 = \frac1d$. The program is exact for this matrix, and only the rounding of these vectors loses the factor.
:::

::: solution exr:sdpr-cubic
We solved the program with the smallest dimension $r$ for which $\frac{r(r+1)}{2} > n$, and took $q = 10000$ for the certificate. The table has the quotient of the cut and the bound, for ten graphs of each size.

| $n$ | one plane, mean | best of 100, lowest | best of 100, mean | best of 100, highest |
| --- | ---: | ---: | ---: | ---: |
| 10 | 0.924 | 0.947 | 0.964 | 0.996 |
| 20 | 0.921 | 0.937 | 0.960 | 0.973 |
| 50 | 0.922 | 0.955 | 0.968 | 0.977 |

A single plane gets about 92 percent in the mean, which is above $\alpha_{\mathrm{GW}} = 0.8785\ldots$ The angles of the edges are spread, and only edges near 133.56 degrees lose as much as the constant says. The best of 100 planes gets about 96 percent. The part that is missing to 100 percent can be the fault of the cut or of the bound. Your numbers depend on your random graphs, but the best cut can never be above the bound. The function `TestCubic` in `examples/C7/maxcut` makes this table.
:::

::: solution exr:sdpr-lean-gram
The quadratic form at $z$ is the squared length of $\sum_i z_i v_i$.

```lean
import Mathlib

open Matrix

theorem table_posSemidef {n d : ℕ} (v : Fin n → EuclideanSpace ℝ (Fin d)) :
    (Matrix.of fun i j => inner ℝ (v i) (v j)).PosSemidef := by
  refine .of_dotProduct_mulVec_nonneg ?_ fun z => ?_
  · ext i j
    simp [real_inner_comm]
  · have h : star z ⬝ᵥ ((Matrix.of fun i j => inner ℝ (v i) (v j)) *ᵥ z)
        = inner ℝ (∑ i, z i • v i) (∑ j, z j • v j) := by
      simp only [dotProduct, mulVec, star_trivial, of_apply, sum_inner, inner_sum,
        real_inner_smul_left, real_inner_smul_right, Finset.mul_sum]
      refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
      rw [real_inner_comm]
      ring
    rw [h]
    exact real_inner_self_nonneg

example {n d : ℕ} (v : Fin n → EuclideanSpace ℝ (Fin d)) :
    (Matrix.gram ℝ v).PosSemidef := Matrix.posSemidef_gram ℝ v
```

In Mathlib the table of inner products is `Matrix.gram`, and the statement is `Matrix.posSemidef_gram`.
:::
