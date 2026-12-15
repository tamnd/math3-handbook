---
title: Exercises
---

::: exercise exr:mk-steady-two {level=1}
Find the eigenvalues and the steady states of these stochastic matrices. Which chains converge to their steady state from each start?

1. $\begin{bmatrix} 0.8 & 0.3 \\ 0.2 & 0.7 \end{bmatrix}$
2. $\begin{bmatrix} 0.5 & 0.25 \\ 0.5 & 0.75 \end{bmatrix}$
3. $\begin{bmatrix} 1 & 0.4 \\ 0 & 0.6 \end{bmatrix}$
:::

::: exercise exr:mk-weather-days {level=1}
In the weather chain of @ex:mk-weather, today is rainy. Find the probabilities of sun, clouds and rain tomorrow and the day after tomorrow, first with $P$ and then with the formula $P^k\mathbf{x} = \mathbf{q} + 0.4^k(\mathbf{x} - \mathbf{q})$.
:::

::: exercise exr:dyn-solve-two {level=1}
Solve each system by the eigenvectors of its matrix, and check your answer at $t = 0$ and in the equation.

1. $\mathbf{x}' = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}\mathbf{x}$, $\mathbf{x}(0) = (2, 0)$
2. $\mathbf{x}' = \begin{bmatrix} -4 & 2 \\ 1 & -3 \end{bmatrix}\mathbf{x}$, $\mathbf{x}(0) = (0, 3)$
:::

::: exercise exr:lap-star {level=1}
The star graph has the vertex 1 joined to each of the vertices 2, 3 and 4, and no other edges. Direct each edge away from vertex 1. Write the incidence matrix $B$ and the Laplacian $L$, check that $L = B^{\mathsf T}B$, and find $N(L)$. Show that $(0, 1, -1, 0)$ and $(3, -1, -1, -1)$ are eigenvectors of $L$, and find all four eigenvalues.
:::

::: exercise exr:dyn-exp-compute {level=1}
Compute $e^{tA}$ for each matrix.

1. $\begin{bmatrix} 2 & 0 \\ 0 & -1 \end{bmatrix}$
2. $\begin{bmatrix} 0 & 2 \\ 0 & 0 \end{bmatrix}$
3. $\begin{bmatrix} 0 & -3 \\ 3 & 0 \end{bmatrix}$
4. $\begin{bmatrix} 3 & 1 \\ 0 & 3 \end{bmatrix}$
:::

::: exercise exr:mk-population {level=2}
Three phone companies share a market. Each year, a company keeps 80% of its customers when it is company 1 or company 2, and 50% when it is company 3. Company 1 loses 10% of its customers to each of the others. Company 2 loses 10% to each of the others. Company 3 loses 10% to company 1 and 40% to company 2. Write the stochastic matrix, find the long-run shares of the three companies, and explain why the shares do not depend on the shares of today.
:::

::: exercise exr:lap-path-cycle {level=2}
1. Write the Laplacian of the path $1 - 2 - 3 - 4$. Show that $(1, -1, -1, 1)$ is an eigenvector for the eigenvalue 2. Given that $2 - \sqrt2$ is also an eigenvalue, find all four eigenvalues.
2. Write the Laplacian of the cycle $1 - 2 - 3 - 4 - 1$, find its eigenvalues and a basis of eigenvectors.
3. Which of the two graphs has the larger algebraic connectivity? Explain the answer in words.
:::

::: exercise exr:dyn-classify {level=2}
Decide from the trace and the determinant what kind of phase portrait $\mathbf{x}' = A\mathbf{x}$ has, and whether it is stable.

1. $\begin{bmatrix} 1 & 2 \\ 3 & 0 \end{bmatrix}$
2. $\begin{bmatrix} -1 & 3 \\ -3 & -1 \end{bmatrix}$
3. $\begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$
4. $\begin{bmatrix} 0 & -2 \\ 1 & 0 \end{bmatrix}$
5. $\begin{bmatrix} -3 & 1 \\ -1 & -1 \end{bmatrix}$
:::

::: exercise exr:mk-pagerank-three {level=2}
A web has three pages. Page 1 links to page 2, page 2 links to the pages 1 and 3, and page 3 links to page 1.

1. Write the link matrix $M$ and find its steady state.
2. For the damping factor $\alpha = \tfrac12$, the PageRank satisfies $\mathbf{r} = \alpha M\mathbf{r} + \frac{1 - \alpha}{3}\mathbf{1}$. Solve this system exactly.
3. Which page gains from the damping, and why?
:::

::: exercise exr:dyn-second-order {level=2}
Write $y'' - y' - 2y = 0$ as a system $\mathbf{x}' = A\mathbf{x}$ with $\mathbf{x} = (y, y')$. Find the eigenvalues of $A$, and the solution with $y(0) = 1$ and $y'(0) = 0$. What kind of portrait does the system have?
:::

::: exercise exr:dyn-euler-step {level=2}
The system $\mathbf{x}' = A\mathbf{x}$ has $A = \begin{bmatrix} -1 & 0 \\ 0 & -100 \end{bmatrix}$.

1. Show that the system is stable.
2. For which steps $h > 0$ is Euler's method stable?
3. What happens with $h = 0.03$ from $\mathbf{x}_0 = (1, 1)$? Compare with the exact samples $e^{khA}\mathbf{x}_0$.
:::

::: exercise exr:mk-stochastic-proof {level=3 lean=true}
Give a second proof of @thm:stochastic-eigenvalue through the transpose. Show that $P^{\mathsf T}\mathbf{1} = \mathbf{1}$. Then let $P^{\mathsf T}\mathbf{w} = \lambda\mathbf{w}$ with $\mathbf{w} \ne \mathbf{0}$, pick $i$ with $|w_i|$ largest, and compare the sizes of the two sides of entry $i$. Why do $P$ and $P^{\mathsf T}$ have the same eigenvalues?
:::

::: exercise exr:lap-cycle-fourier {level=3}
Let $L$ be the Laplacian of the cycle with the vertices $0, 1, \dots, n - 1$ and the edges $\{j, j + 1\}$, counted modulo $n$, for $n \ge 3$. For $k = 0, 1, \dots, n - 1$ let $\theta = 2\pi k/n$, and let $\mathbf{c}_k$ and $\mathbf{s}_k$ have the entries $\cos j\theta$ and $\sin j\theta$.

1. Show that $L\mathbf{c}_k = (2 - 2\cos\theta)\mathbf{c}_k$ and $L\mathbf{s}_k = (2 - 2\cos\theta)\mathbf{s}_k$.
2. List the eigenvalues of $L$ with their multiplicities, for $n = 5$ and $n = 6$.
3. Show that the algebraic connectivity $2 - 2\cos(2\pi/n)$ tends to 0 as $n$ grows. What does this say about long cycles?

The complex vectors with the entries $\omega^{jk}$, $\omega = \cos(2\pi/n) + i\sin(2\pi/n)$, are the discrete Fourier vectors, and $\mathbf{c}_k$ and $\mathbf{s}_k$ are their real and imaginary parts.
:::

::: exercise exr:dyn-exp-sum {level=3 lean=true}
Let $A = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$ and $B = \begin{bmatrix} 0 & 0 \\ 1 & 0 \end{bmatrix}$.

1. Compute $e^A$, $e^B$ and $e^Ae^B$.
2. Show that $(A + B)^2 = I$, and compute $e^{A+B}$ with the series of $\cosh 1 = (e + e^{-1})/2$ and $\sinh 1 = (e - e^{-1})/2$.
3. Conclude that $e^{A+B} \ne e^Ae^B$. Then prove that $e^{t(A+B)} = e^{tA}e^{tB}$ for all $t$ when $AB = BA$.
:::

::: exercise exr:mk-mixing {level=3 compute=true}
Use the function `Iterate` of `examples/A1/markov/markov.go` with the tolerance $10^{-10}$.

1. Count the steps for the chain of @ex:mk-city from $(1, 0)$ and for the weather chain from $(0, 0, 1)$.
2. Predict the counts from the second eigenvalue: the difference of two steps falls like $|\lambda_2|^k$.
3. Run the chain $\begin{bmatrix} 0.5 & 1 \\ 0.5 & 0 \end{bmatrix}$, which is regular, from $(1, 0)$, and explain its count from its eigenvalues.
:::

::: exercise exr:lap-matrix-tree {level=4 source=kirchhoff1847}
A [spanning tree]{.idx} of a connected graph is a set of $n - 1$ of its edges that connects all $n$ vertices. Kirchhoff's [matrix-tree theorem]{.idx} says that the number of spanning trees is the determinant of the matrix $L_0$ that you get from $L$ by deleting row $i$ and column $i$, for any $i$.

1. Check the theorem for the triangle, the cycle of 4 vertices, and the square with a diagonal of @ex:lap-square, by listing the spanning trees.
2. Prove it. Delete column $i$ from $B$ to get $B_0$, so that $L_0 = B_0^{\mathsf T}B_0$. Use the Cauchy-Binet formula $\det(B_0^{\mathsf T}B_0) = \sum_S (\det B_S)^2$, where $S$ runs over the sets of $n - 1$ rows of $B_0$, and show that $\det B_S = \pm 1$ when the edges of $S$ form a spanning tree and 0 when they do not.
3. Show that the complete graph on $n$ vertices has $n^{n-2}$ spanning trees, a formula of Cayley.
:::

::: exercise exr:mk-random-surfer {level=4 source=brin1998 compute=true}
Simulate the random surfer of @sec:pagerank on the web of @fig:pagerank-web. At each step, with the probability $\alpha = 0.85$ follow a random link of the current page, and otherwise jump to a random page.

1. Count the visits to each page in $10^6$ steps, and compare the shares with the PageRank computed by @alg:pagerank. How does the error depend on the number of steps?
2. Repeat with $\alpha = 0.99$, and explain what you see with @fig:pagerank-convergence.
3. Brin and Page describe PageRank as the probability that a random surfer visits a page [@brin1998, Section 2.1.2]. Explain why the share of visits in a long walk approaches the steady state of $G$.
:::

## Talk about it

- Explain to a friend why the long-run weather of @ex:mk-weather does not depend on today's weather, with no formula. Then find a process from your own life that a Markov chain could model, and say what its states and steps are.
- PageRank ranks a page by the pages that link to it. Discuss with a partner how a person could try to raise the rank of a page with fake pages, and how the damping factor limits the effect.
- The second smallest eigenvalue of a Laplacian is small when the graph is nearly cut in two. Discuss which graphs from daily life, such as roads, friendships or power lines, would have a small $\lambda_2$, and why that matters.
- A small project: write the model of two competing species near a balance as $\mathbf{x}' = A\mathbf{x}$. Choose numbers for $A$, draw its phase portrait with the programs of this chapter, and decide whether the balance is stable.
