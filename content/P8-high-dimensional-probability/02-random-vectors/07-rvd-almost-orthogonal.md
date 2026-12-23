---
title: Many almost orthogonal vectors
---

At most $n$ nonzero vectors in $\mathbb{R}^n$ are pairwise orthogonal, because they are linearly independent. Two random directions have a cosine of the order $1/\sqrt n$. Suppose we accept every cosine below a fixed small $\varepsilon$, for example an angle between $84.3$ and $95.7$ degrees for $\varepsilon = 0.1$. How many vectors fit? The answer is not a multiple of $n$. It is exponential in $n$.

::: proposition prop:rvd-almost-orthogonal (Exponentially many directions) {lean="none: a random construction, only stated here"}
Let $0 < \varepsilon < 1$, and let $N \ge 1$ be an integer with $N \le e^{n \varepsilon^2 / 4}$. There are unit vectors $x_1, \ldots, x_N$ in $\mathbb{R}^n$ with $\lvert \langle x_i, x_j \rangle \rvert < \varepsilon$ for all $i \ne j$.
:::

We do not construct the vectors. We choose them at random and show that the choice succeeds with a positive probability. The vertices of the cube are the most convenient random directions, because Hoeffding's inequality of P1 has the best constant for signs.

::: proof
Let the coordinates of $x_1, \ldots, x_N$ be independent random signs, divided by $\sqrt n$. These are unit vectors. For $i \ne j$, $n \langle x_i, x_j \rangle$ is a sum of $n$ independent variables: the products of two independent signs are again independent signs. By @thm:hoeffding, with values in $[-1, 1]$,
$$ \mathbb{P}\big( \lvert \langle x_i, x_j \rangle \rvert \ge \varepsilon \big) \le 2 e^{-n \varepsilon^2/2} . $$
There are $\frac{N(N-1)}{2}$ pairs. By the union bound (@thm:union-bound) the probability that some pair has $\lvert \langle x_i, x_j \rangle \rvert \ge \varepsilon$ is at most $N(N-1) \, e^{-n \varepsilon^2/2}$. This is less than $N^2 e^{-n \varepsilon^2/2} \le 1$. So with a positive probability no pair does, and such vectors exist.
:::

For $n = 10{,}000$ and $\varepsilon = 0.1$ the bound is $e^{25}$, more than $7 \cdot 10^{10}$ vectors. For $n = 1{,}000$ and $\varepsilon = 0.2$ it is $e^{10}$, about $22{,}000$. If $N$ is a little smaller, almost every choice succeeds: for $N \le e^{n \varepsilon^2/8}$ the proof gives the probability $1 - e^{-n\varepsilon^2/4}$ at least.

The union bound is wasteful only in the constant. For small $n$ the proposition says little. With $n = 50$ and $\varepsilon = 0.3$ it gives $N = 3$, but a greedy search finds more than $200$ vectors (@exr:rvd-greedy). The condition $n \varepsilon^2 > 4 \log N$ is what one needs to remember: $N$ vectors need a dimension of the order $\varepsilon^{-2} \log N$. Chapter 3 finds the same condition for the distances of $N$ arbitrary points under a random projection.

@fig:rvd-angles shows why the fit is possible. The angles between random pairs crowd around $90$ degrees as $n$ grows.

::: figure fig:rvd-angles {fig=p8-rvd-angles width=0.9}
The density of the angle between two independent random directions in dimension $n = 3$, $30$ and $300$. It is proportional to $\sin^{n-2} \alpha$. The probability of an angle between $80$ and $100$ degrees is $0.17$ for $n = 3$, $0.65$ for $n = 30$ and $0.997$ for $n = 300$.
:::

The density in the figure follows from @prop:rvd-coordinates. By rotation invariance we may fix one direction as $e_1$. The cosine $y$ of the angle has a density proportional to $(1 - y^2)^{(n-3)/2}$, and $y = \cos \alpha$ gives $\lvert dy \rvert = \sin \alpha \, d\alpha$, so the angle has a density proportional to $\sin^{n-2} \alpha$.

There is a limit in the other direction too. If the cosines are much smaller than $1/\sqrt n$, there is almost no gain over an orthonormal basis.

::: example ex:rvd-rank (Tiny cosines do not help)
Let $x_1, \ldots, x_N$ be unit vectors in $\mathbb{R}^n$ with $\lvert \langle x_i, x_j \rangle \rvert \le \varepsilon$ for $i \ne j$, and let $G$ be the matrix of their inner products. It has at most $n$ eigenvalues that are not $0$, with the sum $\operatorname{tr} G = N$. By the inequality of Cauchy and Schwarz $N^2 \le n \operatorname{tr}(G^2)$, and $\operatorname{tr}(G^2) = \sum \langle x_i, x_j \rangle^2 \le N + N^2 \varepsilon^2$. So
$$ N \, (1 - n \varepsilon^2) \le n . $$
For $\varepsilon = \frac{1}{2 \sqrt n}$ this gives $N \le \frac43 n$. The exponential growth starts only when $\varepsilon$ is a large multiple of $1/\sqrt n$.
:::

::: check chk:rvd-almost-orthogonal
1. For which dimension does the proposition give a million vectors with $\varepsilon = 0.1$?
2. Why does the proof use the products of all pairs, although the products of different pairs are not independent?
3. Find $2n$ unit vectors in $\mathbb{R}^n$ with $\langle x_i, x_j \rangle \le 0$ for all $i \ne j$. Why do they not contradict the bound of this section for exactly orthogonal vectors?
:::
