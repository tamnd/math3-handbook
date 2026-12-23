---
title: How fast a Markov chain mixes
---

A1 proved that $P^k x \to q$ for a regular chain when $P$ is diagonalizable. Now the spectral radius gives the rate for every regular chain, with no condition on $P$. As in A1, $P$ is stochastic, its columns are probability vectors, and $q$ is the steady state. We write $\mathbf{1} = (1, \dots, 1)$, so that $\mathbf{1}^{\mathsf T} P = \mathbf{1}^{\mathsf T}$ and $\mathbf{1}^{\mathsf T} q = 1$.

::: theorem thm:man-markov-rate (The rate of a Markov chain) {lean="none: the proof needs the Perron-Frobenius theorem for primitive matrices and Gelfand's formula for the matrix Q, and it is long"}
Let $P$ be a primitive stochastic matrix with steady state $q$, and let $\gamma$ be the largest size of an eigenvalue of $P$ other than the eigenvalue $1$, with $\gamma = 0$ for $n = 1$. Then $\gamma < 1$, and with $Q = P - q \mathbf{1}^{\mathsf T}$,
$$ P^k x - q = Q^k x, \qquad \lim_{k \to \infty} \lVert Q^k \rVert^{1/k} = \gamma , $$
for every probability vector $x$, every $k \ge 1$ and every operator norm. So $\lVert P^k x - q \rVert \le C_\varepsilon (\gamma + \varepsilon)^k$ for each $\varepsilon > 0$, with a constant $C_\varepsilon$.
:::

::: proof
We have $P q \mathbf{1}^{\mathsf T} = q \mathbf{1}^{\mathsf T}$ and $q \mathbf{1}^{\mathsf T} P = q \mathbf{1}^{\mathsf T}$, and $(q \mathbf{1}^{\mathsf T})^2 = q \mathbf{1}^{\mathsf T}$. So $Q q \mathbf{1}^{\mathsf T} = 0$ and $q \mathbf{1}^{\mathsf T} Q = 0$. In the expansion of $P^k = (Q + q \mathbf{1}^{\mathsf T})^k$ every mixed product is $0$, so $P^k = Q^k + q \mathbf{1}^{\mathsf T}$, and $P^k x = Q^k x + q$. Next, let $W$ be the subspace of the $v$ with $\mathbf{1}^{\mathsf T} v = 0$. Then $\mathbb{C}^n$ is the direct sum of $W$ and the line of $q$. Both $P$ and $Q$ map $W$ into $W$, and they agree on $W$, while $Pq = q$ and $Qq = 0$. So the eigenvalues of $Q$ are $0$ and those of $P$ on $W$, which are the eigenvalues of $P$ with one copy of $1$ removed. By @thm:man-perron-frobenius, $\rho(P) = 1$ is a simple eigenvalue and every other eigenvalue has size less than 1. So $\rho(Q) = \gamma < 1$, and @thm:man-gelfand gives the limit.
:::

The number $1 - \gamma$ is the spectral gap of the chain. Since $\gamma^k = e^{k \ln \gamma}$ and $-\ln \gamma \ge 1 - \gamma$, the distance to $q$ falls by a factor of $e$ in about $1 / (1 - \gamma)$ steps, once the steps are many. A small gap means slow mixing.

For an example, take the lazy random walk on a cycle of $n$ states. At each step it stays with probability $1/2$ and moves to each neighbour with probability $1/4$. So $P = \frac12 I + \frac14 (C + C^{\mathsf T})$, where $C$ is the cyclic shift of order $n$. The eigenvalues of $C$ are the $n$-th roots of unity $\omega^j$, so the eigenvalues of $P$ are
$$ \frac{1 + \cos(2\pi j / n)}{2}, \qquad j = 0, 1, \dots, n - 1 . $$
Here $\gamma = (1 + \cos(2\pi/n))/2$, and the gap is $\sin^2(\pi / n) \approx \pi^2 / n^2$. A cycle twice as long needs about four times as many steps, as @fig:man-mixing shows.

::: figure fig:man-mixing {fig=a2-man-mixing width=0.95}
The distance $\lVert P^k e_1 - q \rVert_1$ for the lazy walk on cycles of 8 and of 16 states, started at state 1 and plotted every fifth step on a log scale. The dashed lines are $1.2 \gamma^k$, with $\gamma = 0.854$ for 8 states and $0.962$ for 16. The walk on 16 states needs about four times as many steps for the same distance.
:::

Without the laziness the walk on an even cycle never mixes. The plain walk has the eigenvalue $\cos \pi = -1$ when $n$ is even, its matrix is irreducible but not primitive, and $P^k e_1$ alternates between the even and the odd states. Frobenius found the form of all such matrices: the eigenvalues of size $r$ are $r$ times the roots of unity of one order $h$, the period of the graph [@frobenius1912; @seneta2006, Chapter 1]. @exr:man-periodic proves a part of this. An irreducible chain still has one steady state, by @exr:man-steady-exists, but $P^k x$ need not converge to it. P1 treats Markov chains from the side of probability, and the book of D. Levin and Y. Peres [@levin2017] studies mixing times in depth.

::: check chk:man-markov
1. The chain $P = \begin{bmatrix} 0.9 & 0.2 \\ 0.1 & 0.8 \end{bmatrix}$ starts at $x$. After how many steps is $\lVert P^k x - q \rVert$ at most $10^{-6}$ times $\lVert x - q \rVert$?
2. Find $\gamma$ for the lazy walk on a cycle of 4 states.
3. Why does the plain walk on a cycle of 4 states not converge?
:::
