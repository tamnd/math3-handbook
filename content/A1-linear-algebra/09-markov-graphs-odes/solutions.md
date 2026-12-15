---
title: Solutions
---

## Check yourself

::: answer chk:mk-chains
1. The first matrix is not stochastic: its second column adds up to $0.8$. The second is stochastic. Its steady state solves $-0.4q_1 + 0.3q_2 = 0$ with $q_1 + q_2 = 1$, so $\mathbf{q} = (3/7, 4/7)$.
2. By @eq:mk-expansion the error falls like $0.9^k$. From $0.9^k \le 10^{-6}$ we get $k \ge \ln 10^{-6}/\ln 0.9 \approx 131$, so about 131 steps, a little more or less with the start.
3. By @thm:stochastic-eigenvalue each eigenvalue has $|\lambda| \le 1$.
:::

::: answer chk:mk-pagerank
1. Each column has the entry $\tfrac12$ in the two places of the other pages and 0 on the diagonal: $M = \tfrac12(J - I)$. By symmetry $\mathbf{r} = (\tfrac13, \tfrac13, \tfrac13)$ is a steady state of $M$, and since $J\mathbf{r} = \mathbf{1}$ it is also a steady state of $G$ for each $\alpha$.
2. For $\alpha = 0$, $G = J/n$, the matrix with all entries $1/n$. Its steady state is $\mathbf{1}/n$, and the chain reaches it in one step from each start.
3. For $\alpha = 1$ we have $G = M$, and $M$ can have zero entries in all its powers, as in @ex:mk-four-pages. Then @thm:perron-positive does not apply, and the steady state need not be unique, nor the chain converge.
:::

::: answer chk:lap-laplacian
1. $L = \begin{bmatrix} 1 & -1 & 0 \\ -1 & 2 & -1 \\ 0 & -1 & 1 \end{bmatrix}$. The vectors $(1, 1, 1)$, $(1, 0, -1)$ and $(1, -2, 1)$ are eigenvectors for 0, 1 and 3, so the eigenvalues are 0, 1 and 3.
2. The nullity is $10 - 7 = 3$, so by @thm:laplacian-components the graph has 3 components.
3. The diagonal entry $\ell_{ii}$ is the degree of vertex $i$. Each edge adds 1 to the degrees of its two ends, so the sum of the degrees is twice the number of edges.
:::

::: answer chk:dyn-odes
1. The equations are separate: $x_1' = 2x_1$ and $x_2' = -x_2$. So $\mathbf{x}(t) = (3e^{2t}, 4e^{-t})$.
2. Both eigenvalues are real and negative, so the portrait is a stable node. The term with $e^{-5t}$ dies first, so the solutions arrive along the eigenline of the slow eigenvalue $-2$.
3. With $\mathbf{x} = (y, y')$ we get $A = \begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix}$, with the eigenvalues $\pm i$. The portrait is a center: the solutions run around circles.
:::

::: answer chk:dyn-exp
1. $e^{tA} = \begin{bmatrix} e^{2t} & 0 \\ 0 & e^{-3t} \end{bmatrix}$. For the second matrix $A^2 = 0$, so $e^{tA} = I + tA = \begin{bmatrix} 1 & 0 \\ t & 1 \end{bmatrix}$.
2. For the zero matrix only the first term of the series is left, so $e^0 = I$. Since $(tI)^k = t^kI$, the series gives $e^{tI} = e^tI$.
3. By @thm:exp-diagonal, $e^{tA} = Se^{tD}S^{-1}$, so $\det e^{tA} = \det e^{tD} = e^{t\lambda_1} \cdots e^{t\lambda_n} = e^{t(\lambda_1 + \dots + \lambda_n)} = e^{t\operatorname{tr} A}$.
:::

::: answer chk:dyn-stability
1. The trace is $-5$ and the determinant is $6 - 2 = 4$, so the eigenvalues are $-1$ and $-4$. The system is stable, since both are negative. The iteration is not stable, since $|-4| > 1$.
2. The Euler step multiplies by $1 - 4h$, and $|1 - 4h| < 1$ exactly when $0 < h < 0.5$.
3. The determinant is negative, so the eigenvalues are real with opposite signs: the portrait is a saddle. Here they are 2 and $-3$.
:::

## Exercises

::: solution exr:mk-steady-two
1. The eigenvalues are 1 and $0.8 + 0.7 - 1 = 0.5$. The steady state solves $-0.2q_1 + 0.3q_2 = 0$, so $\mathbf{q} = (0.6, 0.4)$.
2. The eigenvalues are 1 and $0.25$, and $-0.5q_1 + 0.25q_2 = 0$ gives $\mathbf{q} = (\tfrac13, \tfrac23)$.
3. The eigenvalues are 1 and $0.6$, and the steady state is $(1, 0)$: state 1 keeps all its mass, and state 2 loses 40% to it at each step.

All three chains converge from each start, because the second eigenvalue has size less than 1 in each case, and @eq:mk-expansion applies. The first two are regular. The third is not regular, since each power has the entry 0 in row 2, column 1, but it converges all the same.
:::

::: solution exr:mk-weather-days
From $\mathbf{x}_0 = (0, 0, 1)$ we get $\mathbf{x}_1 = P\mathbf{x}_0 = (0.3, 0.2, 0.5)$, the third column of $P$, and $\mathbf{x}_2 = P\mathbf{x}_1 = (0.42, 0.28, 0.30)$. With the formula, $\mathbf{x}_0 - \mathbf{q} = (-\tfrac12, -\tfrac13, \tfrac56)$. Then $\mathbf{q} + 0.4(\mathbf{x}_0 - \mathbf{q}) = (0.3, 0.2, 0.5)$ and $\mathbf{q} + 0.16(\mathbf{x}_0 - \mathbf{q}) = (0.42, 0.28, 0.30)$. The day after tomorrow is sunny with the probability $0.42$.
:::

::: solution exr:dyn-solve-two
1. The eigenvalues are 3 and 1, with the eigenvectors $(1, 1)$ and $(1, -1)$. Since $(2, 0) = (1, 1) + (1, -1)$, the solution is $\mathbf{x}(t) = e^{3t}(1, 1) + e^t(1, -1) = (e^{3t} + e^t,\ e^{3t} - e^t)$. Check: $\mathbf{x}' = (3e^{3t} + e^t,\ 3e^{3t} - e^t)$, and $A\mathbf{x}$ gives the same.
2. The trace is $-7$ and the determinant is 10, so the eigenvalues are $-2$ and $-5$. The matrix $A + 2I = \begin{bmatrix} -2 & 2 \\ 1 & -1 \end{bmatrix}$ gives $(1, 1)$, and $A + 5I = \begin{bmatrix} 1 & 2 \\ 1 & 2 \end{bmatrix}$ gives $(2, -1)$. From $c_1(1, 1) + c_2(2, -1) = (0, 3)$ we get $c_1 = 2$ and $c_2 = -1$. So $\mathbf{x}(t) = 2e^{-2t}(1, 1) - e^{-5t}(2, -1) = (2e^{-2t} - 2e^{-5t},\ 2e^{-2t} + e^{-5t})$, which is $(0, 3)$ at $t = 0$.
:::

::: solution exr:lap-star
With the edges $1 \to 2$, $1 \to 3$ and $1 \to 4$,
$$ B = \begin{bmatrix} -1 & 1 & 0 & 0 \\ -1 & 0 & 1 & 0 \\ -1 & 0 & 0 & 1 \end{bmatrix}, \qquad L = \begin{bmatrix} 3 & -1 & -1 & -1 \\ -1 & 1 & 0 & 0 \\ -1 & 0 & 1 & 0 \\ -1 & 0 & 0 & 1 \end{bmatrix} . $$
Column 1 of $B$ has the dot product 3 with itself and $-1$ with column 2. Column 2 has the dot product 1 with itself and 0 with column 3. The other pairs are alike, so $B^{\mathsf T}B = L$. The graph is connected, so $N(L)$ is the line of $\mathbf{1}$. Next, $L(0, 1, -1, 0) = (0, 1, -1, 0)$ and $L(3, -1, -1, -1) = (12, -4, -4, -4)$, so these are eigenvectors for 1 and 4. The vector $(0, 1, 0, -1)$ is a second eigenvector for 1. The eigenvalues are 0, 1, 1 and 4, and they add up to $\operatorname{tr} L = 6$.
:::

::: solution exr:dyn-exp-compute
1. $\begin{bmatrix} e^{2t} & 0 \\ 0 & e^{-t} \end{bmatrix}$, by @ex:dyn-exp-examples.
2. The matrix squares to 0, so $e^{tA} = I + tA = \begin{bmatrix} 1 & 2t \\ 0 & 1 \end{bmatrix}$.
3. The matrix is $3J$, so $e^{tA} = e^{(3t)J} = \begin{bmatrix} \cos 3t & -\sin 3t \\ \sin 3t & \cos 3t \end{bmatrix}$, the rotation by the angle $3t$.
4. The matrix is $3I + N$ with $N = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$, so by @ex:dyn-exp-examples $e^{tA} = e^{3t}\begin{bmatrix} 1 & t \\ 0 & 1 \end{bmatrix}$.
:::

::: solution exr:mk-population
Column $j$ of $P$ lists where the customers of company $j$ go:
$$ P = \begin{bmatrix} 0.8 & 0.1 & 0.1 \\ 0.1 & 0.8 & 0.4 \\ 0.1 & 0.1 & 0.5 \end{bmatrix} . $$
The first two rows of $(P - I)\mathbf{q} = \mathbf{0}$ read $-0.2q_1 + 0.1q_2 + 0.1q_3 = 0$ and $0.1q_1 - 0.2q_2 + 0.4q_3 = 0$. The first gives $q_2 + q_3 = 2q_1$. Put $q_2 = 2q_1 - q_3$ into the second: $-3q_1 + 6q_3 = 0$, so $q_3 = q_1/2$ and $q_2 = 3q_1/2$. With the sum 1, $\mathbf{q} = (\tfrac13, \tfrac12, \tfrac16)$. All the entries of $P$ are positive, so by @thm:perron-positive the shares tend to $\mathbf{q}$ from any shares of today. The other eigenvalues are $0.7$ and $0.4$, so the error shrinks by about 30% each year.
:::

::: solution exr:lap-path-cycle
1. $L = \begin{bmatrix} 1 & -1 & 0 & 0 \\ -1 & 2 & -1 & 0 \\ 0 & -1 & 2 & -1 \\ 0 & 0 & -1 & 1 \end{bmatrix}$ and $L(1, -1, -1, 1) = (2, -2, -2, 2)$. The eigenvalues are 0 (for $\mathbf{1}$), 2 and $2 - \sqrt2$, and they add up to $\operatorname{tr} L = 6$, so the fourth is $2 + \sqrt2$.
2. Here $L = 2I - A$, where $A$ is the adjacency matrix of the cycle. The vectors $(1, 1, 1, 1)$, $(1, 0, -1, 0)$, $(0, 1, 0, -1)$ and $(1, -1, 1, -1)$ are eigenvectors of $L$ for 0, 2, 2 and 4. They are orthogonal, so they form a basis.
3. The cycle has $\lambda_2 = 2$ and the path has $\lambda_2 = 2 - \sqrt2 \approx 0.59$. The cycle is better connected: you must remove two edges to cut it, but one edge cuts the path.
:::

::: solution exr:dyn-classify
1. $\operatorname{tr} A = 1$ and $\det A = -6 < 0$: a saddle, with the eigenvalues 3 and $-2$. Not stable.
2. $\operatorname{tr} A = -2$ and $\det A = 10 > (\operatorname{tr} A)^2/4 = 1$: a spiral, with the eigenvalues $-1 \pm 3i$. Stable.
3. $\operatorname{tr} A = 4$ and $\det A = 3 < 4$: a node, with the eigenvalues 3 and 1. Not stable: all solutions except $\mathbf{0}$ grow.
4. $\operatorname{tr} A = 0$ and $\det A = 2$: a center, with the eigenvalues $\pm i\sqrt2$. Not stable: the solutions run around closed curves and do not tend to $\mathbf{0}$.
5. $\operatorname{tr} A = -4$ and $\det A = 4 = (\operatorname{tr} A)^2/4$, so $A$ lies on the parabola and has the double eigenvalue $-2$. The matrix $N = A + 2I = \begin{bmatrix} -1 & 1 \\ -1 & 1 \end{bmatrix}$ has rank 1, so $A$ is not diagonalizable. But $N^2 = 0$, and as in @ex:dyn-exp-examples, $e^{tA} = e^{-2t}(I + tN)$. Each entry is $e^{-2t}$ times a polynomial of degree at most 1 in $t$, so it tends to 0, and the system is stable. This agrees with @cor:dyn-trace-det.
:::

::: solution exr:mk-pagerank-three
1. $M = \begin{bmatrix} 0 & \tfrac12 & 1 \\ 1 & 0 & 0 \\ 0 & \tfrac12 & 0 \end{bmatrix}$. The equations $M\mathbf{r} = \mathbf{r}$ give $r_2 = r_1$ and $r_3 = r_2/2$, so $\mathbf{r} = (0.4, 0.4, 0.2)$.
2. The equations are $r_1 = \tfrac14 r_2 + \tfrac12 r_3 + \tfrac16$, $r_2 = \tfrac12 r_1 + \tfrac16$ and $r_3 = \tfrac14 r_2 + \tfrac16$. Put the second into the third, and both into the first: $r_1 = \tfrac{5}{13}$. Then $r_2 = \tfrac{14}{39}$ and $r_3 = \tfrac{10}{39}$. Check: the sum is $\tfrac{15 + 14 + 10}{39} = 1$.
3. Page 3 gains, from $0.2$ to about $0.256$. The jumps move each rank toward the average $\tfrac13$, so the page with the lowest rank gains the most.
:::

::: solution exr:dyn-second-order
With $\mathbf{x} = (y, y')$ the equation reads $\mathbf{x}' = A\mathbf{x}$ with $A = \begin{bmatrix} 0 & 1 \\ 2 & 1 \end{bmatrix}$. Then $\operatorname{tr} A = 1$ and $\det A = -2$, so the eigenvalues are 2 and $-1$, with the eigenvectors $(1, 2)$ and $(1, -1)$. So $y = c_1e^{2t} + c_2e^{-t}$. The conditions $c_1 + c_2 = 1$ and $2c_1 - c_2 = 0$ give $c_1 = \tfrac13$ and $c_2 = \tfrac23$, so $y = (e^{2t} + 2e^{-t})/3$. The determinant is negative, so the portrait is a saddle.
:::

::: solution exr:dyn-euler-step
1. The eigenvalues $-1$ and $-100$ are negative, so the system is stable.
2. The Euler matrix $I + hA$ has the eigenvalues $1 - h$ and $1 - 100h$. Both have size less than 1 exactly when $0 < h < 0.02$.
3. For $h = 0.03$ the factors are $0.97$ and $-2$, so $\mathbf{x}_k = (0.97^k, (-2)^k)$. After 10 steps the second entry is 1024. The exact samples are $(e^{-0.03k}, e^{-3k})$, and after 10 steps the second entry is $e^{-30} \approx 10^{-13}$. The fast part of the solution, which has no effect after a short time, forces the step to be small. This is a stiff system.
:::

::: solution exr:mk-stochastic-proof
Entry $j$ of $P^{\mathsf T}\mathbf{1}$ is the sum of column $j$ of $P$, which is 1. Now let $P^{\mathsf T}\mathbf{w} = \lambda\mathbf{w}$ with $\mathbf{w} \ne \mathbf{0}$, and pick $i$ with $|w_i|$ largest, so $|w_i| > 0$. Entry $i$ reads $\lambda w_i = \sum_j p_{ji}w_j$. Then
$$ |\lambda|\,|w_i| \le \sum_j p_{ji}|w_j| \le |w_i|\sum_j p_{ji} = |w_i| , $$
since the entries $p_{ji}$ are at least 0 and column $i$ of $P$ adds up to 1. Divide by $|w_i|$ to get $|\lambda| \le 1$. The argument works for complex $\lambda$ and $\mathbf{w}$, with $|\cdot|$ the size of a complex number. Finally $\det(P^{\mathsf T} - \lambda I) = \det((P - \lambda I)^{\mathsf T}) = \det(P - \lambda I)$, so $P$ and $P^{\mathsf T}$ have the same characteristic polynomial and the same eigenvalues.
:::

::: solution exr:lap-cycle-fourier
1. Vertex $j$ has the neighbours $j - 1$ and $j + 1$, so $(L\mathbf{c}_k)_j = 2\cos j\theta - \cos(j - 1)\theta - \cos(j + 1)\theta$. The sum formula $\cos(a - b) + \cos(a + b) = 2\cos a\cos b$ turns this into $(2 - 2\cos\theta)\cos j\theta$. The same works for $\mathbf{s}_k$ with $\sin(a - b) + \sin(a + b) = 2\sin a\cos b$. The indices modulo $n$ cause no trouble, because $n\theta = 2\pi k$, so the entry $j = n$ equals the entry $j = 0$.
2. The values $k$ and $n - k$ give the same eigenvalue and the same vectors up to sign. For $n = 5$ the eigenvalues are 0, then $2 - 2\cos 72^\circ \approx 1.382$ twice and $2 - 2\cos 144^\circ \approx 3.618$ twice. For $n = 6$ they are 0, 1 twice, 3 twice and 4 once. In both cases they add up to $\operatorname{tr} L = 2n$, so the list is complete. The eigenvalue 4 for $n = 6$ has the eigenvector $(1, -1, 1, -1, 1, -1)$, and $\mathbf{s}_3 = \mathbf{0}$.
3. As $n$ grows, $2\pi/n \to 0$ and $\cos(2\pi/n) \to 1$, so $\lambda_2 \to 0$. A long cycle is weakly connected: removing two edges cuts it into two long paths, and $\lambda_2$ measures how easy such a cut is.
:::

::: solution exr:dyn-exp-sum
1. $A^2 = B^2 = 0$, so $e^A = I + A = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$ and $e^B = I + B = \begin{bmatrix} 1 & 0 \\ 1 & 1 \end{bmatrix}$. Their product is $e^Ae^B = \begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix}$.
2. $A + B = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$ swaps the two entries, so $(A + B)^2 = I$. In the series the even powers give $I(1 + \tfrac1{2!} + \tfrac1{4!} + \dots) = (\cosh 1)I$ and the odd powers give $(\sinh 1)(A + B)$. So $e^{A+B} = \begin{bmatrix} \cosh 1 & \sinh 1 \\ \sinh 1 & \cosh 1 \end{bmatrix} \approx \begin{bmatrix} 1.543 & 1.175 \\ 1.175 & 1.543 \end{bmatrix}$.
3. The entries $(1, 1)$ are $2$ and $1.543$, so $e^{A+B} \ne e^Ae^B$. Now let $AB = BA$. Then $B$ commutes with each power of $A$, with each partial sum of the series of $e^{tA}$, and so with $e^{tA}$. Let $X(t) = e^{tA}e^{tB}$. By the product rule and @thm:linear-ode,
$$ X'(t) = Ae^{tA}e^{tB} + e^{tA}Be^{tB} = (A + B)X(t), $$
and $X(0) = I$. So column $j$ of $X$ solves $\mathbf{x}' = (A + B)\mathbf{x}$ with $\mathbf{x}(0) = \mathbf{e}_j$. Column $j$ of $e^{t(A+B)}$ solves the same problem, and by the uniqueness in @thm:linear-ode the two are equal.
:::

::: solution exr:mk-mixing
1. The program stops after 62 steps for the city chain and after 27 steps for the weather chain.
2. For the city chain $\mathbf{x}_k - \mathbf{x}_{k+1} = 0.7^k(I - P)(\mathbf{x}_0 - \mathbf{q})$, with the size $0.2 \cdot 0.7^k$. The loop stops at step $k + 1$ when $0.2 \cdot 0.7^k \le 10^{-10}$, so $k \ge 60.04$, and it returns 62. For the weather chain the size is $0.4^k$ and $k \ge 25.1$, so it returns 27. The smaller $|\lambda_2|$ gives the faster chain.
3. Here $P^2 = \begin{bmatrix} 0.75 & 0.5 \\ 0.25 & 0.5 \end{bmatrix}$ has positive entries, so the chain is regular. The eigenvalues are 1 and $-0.5$. The differences have the size $0.5^k$, so the count is 35. The states jump from one side of $\mathbf{q} = (\tfrac23, \tfrac13)$ to the other, because $\lambda_2$ is negative.
:::

::: hint exr:lap-matrix-tree
1. The triangle has 3 spanning trees, and $\det\begin{bmatrix} 2 & -1 \\ -1 & 2 \end{bmatrix} = 3$. The 4-cycle has 4, one for each edge you leave out, and the reduced Laplacian has the determinant 4. The square with a diagonal has 8: of the 10 sets of 3 edges, only the two triangles fail.
2. If the $n - 1$ edges of $S$ do not form a spanning tree, they leave a component that does not contain vertex $i$; the columns of $B_S$ for its vertices add up to $\mathbf{0}$. If they do form a tree, a leaf $v \ne i$ has a single entry $\pm 1$ in its column; expand along it and remove the leaf.
3. For the complete graph $L_0 = nI - J$ of size $n - 1$, which has the eigenvalue $n$ ($n - 2$ times) and 1 (once).
:::

::: hint exr:mk-random-surfer
1. Use a random number generator such as `math/rand/v2`. The error of the shares falls like $1/\sqrt{N}$ for $N$ steps, so $10^6$ steps give about three correct digits, far less than the power method.
2. With $\alpha = 0.99$ the surfer stays a long time in the group of pages 5 to 8 before a jump. The visits of a short run depend on where it starts, and you need many more steps.
3. Count the visits to page $i$ and divide by the number of steps. The expected share after $N$ steps is the average of entry $i$ of $\mathbf{x}_0, G\mathbf{x}_0, \dots, G^{N-1}\mathbf{x}_0$, and these states tend to $\mathbf{r}$. That the share of one long walk also tends to $r_i$ is the law of large numbers for Markov chains, a result of probability theory.
:::
