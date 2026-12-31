---
title: Signs in place of Gaussians
---

A normal number costs more than a coin flip, and a matrix of normal numbers is dense. Achlioptas showed that random signs do as well [@achlioptas2003]. Let $R$ be a $k \times d$ matrix of independent entries, each $1$ or $-1$ with probability $\frac12$, and let $f(x) = Rx/\sqrt k$. Each entry has mean $0$ and variance $1$, so $\mathbb{E} \lVert f(x) \rVert^2 = \lVert x \rVert^2$ as before. Fix a unit vector $x$. The coordinates of $\sqrt k f(x)$ are independent copies of
$$ Q = r_1 x_1 + \dots + r_d x_d , $$
where $r_1, \dots, r_d$ are independent random signs. So $\lVert f(x) \rVert^2 = (Q_1^2 + \dots + Q_k^2)/k$ with independent copies $Q_i$ of $Q$.

::: theorem thm:dimr-achlioptas (Random signs) {lean="none: planned for Math3/D15/Ch07DimensionReduction.lean, which is not written yet"}
Let $0 < \varepsilon < 1$, $D = \varepsilon^2/2 - \varepsilon^3/3$, and let $x$ be a unit vector of $\mathbb{R}^d$. With $f(x) = Rx/\sqrt k$ as above,
$$ \mathbb{P}\bigl(\lVert f(x) \rVert^2 \ge 1 + \varepsilon\bigr)
    \le \bigl((1 + \varepsilon)e^{-\varepsilon}\bigr)^{k/2} \le e^{-kD/2} ,
    \qquad \mathbb{P}\bigl(\lVert f(x) \rVert^2 \le 1 - \varepsilon\bigr)
    \le e^{-kD/2} . $$
So @thm:dimr-jl holds with $R$ in place of $G$, with the same $k$ and the same probabilities.
:::

We prove the upper tail. Achlioptas proves the lower tail in his Section 5 with the bound $\mathbb{E}[Q^4] \le 3$ [@achlioptas2003]; @exr:dimr-achlioptas-lower gives his steps. The last sentence of the theorem then follows as in the proof of @thm:dimr-jl, since each pair fails with probability at most $2e^{-kD/2}$.

::: proof
Let $N = g_1 x_1 + \dots + g_d x_d$ with independent standard normal $g_j$. Then $N$ is standard normal, as in @sec:dimr-jl. We show that $\mathbb{E}[Q^{2m}] \le \mathbb{E}[N^{2m}]$ for each $m \ge 1$. Expand both powers:
$$ \mathbb{E}[Q^{2m}]
    = \sum_{j_1, \dots, j_{2m}} x_{j_1} \cdots x_{j_{2m}} \,
    \mathbb{E}[r_{j_1} \cdots r_{j_{2m}}] , $$
and the same with $g$ in place of $r$. Fix a tuple, and let $a_j$ be the number of times that the index $j$ occurs in it. By independence, $\mathbb{E}[r_{j_1} \cdots r_{j_{2m}}] = \prod_j \mathbb{E}[r_j^{a_j}]$. This is $1$ if every $a_j$ is even, since $r_j^2 = 1$, and $0$ otherwise, since $\mathbb{E}[r_j^{a}] = \mathbb{E}[r_j] = 0$ for odd $a$. In the same way $\mathbb{E}[g_{j_1} \cdots g_{j_{2m}}]$ is $0$ if some $a_j$ is odd. If all $a_j$ are even, it is $\prod_j \mathbb{E}[g_j^{a_j}] \ge 1$, since integration by parts gives $\mathbb{E}[g^{2b}] = (2b - 1)\mathbb{E}[g^{2b-2}]$, so $\mathbb{E}[g^{2b}] = (2b-1)(2b-3) \cdots 1 \ge 1$. In a tuple with all $a_j$ even, $x_{j_1} \cdots x_{j_{2m}} = \prod_j x_j^{a_j} \ge 0$. So each term for $Q$ is at most the term for $N$.

Let $0 \le s < \frac12$. All terms of the series $e^{sQ^2} = \sum_m s^m Q^{2m}/m!$ are nonnegative, so we may take the expectation term by term:
$$ \mathbb{E}\bigl[e^{sQ^2}\bigr]
    = \sum_{m \ge 0} \frac{s^m \, \mathbb{E}[Q^{2m}]}{m!}
    \le \sum_{m \ge 0} \frac{s^m \, \mathbb{E}[N^{2m}]}{m!}
    = \mathbb{E}\bigl[e^{sN^2}\bigr] = (1 - 2s)^{-1/2} $$
by @eq:dimr-mgf. The $Q_i$ are independent, so $\mathbb{E}[e^{s(Q_1^2 + \dots + Q_k^2)}] = \mathbb{E}[e^{sQ^2}]^k \le (1 - 2s)^{-k/2}$. Now the first half of the proof of @lem:dimr-chi-square applies to $Q_1^2 + \dots + Q_k^2$ in place of $Y$, with the same $s = \varepsilon/(2(1 + \varepsilon))$. The steps are the same, with $\le$ in place of $=$.
:::

The lower tail needs another argument, because $\mathbb{E}[e^{-sQ^2}]$ cannot be bounded by comparing moments: the series has terms of both signs. Achlioptas uses $e^{-y} \le 1 - y + y^2/2$ for $y \ge 0$, and so he needs only $\mathbb{E}[Q^2] = 1$ and $\mathbb{E}[Q^4] = 3 - 2\sum_j x_j^4 \le 3$ (@exr:dimr-fourth-moment).

Run the opening of @sec:dimr-opening again with a matrix of signs with $300$ rows and the seed $(2026, 301)$. The largest change of a distance is $18.94\%$, and $98.71\%$ of the pairs change by less than $10\%$. The Gaussian matrix gave $19.63\%$ and $98.68\%$. A matrix of signs needs one random bit for each entry, and its products need only additions and subtractions.

::: check chk:dimr-achlioptas

1. Let $d = 1$ and $x = 1$. What is $\lVert f(x) \rVert^2$?
2. Why does a tuple in which some index occurs an odd number of times give $\mathbb{E}[r_{j_1} \cdots r_{j_{2m}}] = 0$?
:::
