---
title: When the second moment fails
---

When a few rare outcomes carry most of the mean, the variance is large and the method fails. We find the whole range of $p$ where this happens for the graph of @sec:fmm-limits.

## A graph with a dense part

Let $H$ be $K_4$ on the vertices 1, 2, 3, 4, with one more vertex 5 joined to the vertex 1. It has $v = 5$ vertices and $e = 7$ edges, so $e/v = 7/5$. Its part $K_4$ has $6/4 = 3/2$ edges per vertex, more than $H$ itself. @fig:smm-unbalanced draws $H$ and the exponents of $n$ in the means of the two counts.

::: figure fig:smm-unbalanced {fig=d4-smm-unbalanced width=1}
(a) The graph $H$: a $K_4$ on the vertices 1 to 4, drawn thick, and a pendant edge to the vertex 5. It has $7/5$ edges per vertex, and its $K_4$ has $3/2$. (b) For $p = n^{-a}$, the exponent $5 - 7a$ of $n$ in $\mathbb{E} X_H$ and the exponent $4 - 6a$ in $\mathbb{E} X_{K_4}$, for $0.6 \le a \le 0.8$. In the band $2/3 < a < 5/7$ the first is positive and the second is negative.
:::

::: proposition prop:smm-unbalanced (A large mean and no copy)
Let $H$ be the graph above, and let $p = n^{-a}$ with $2/3 < a < 5/7$. Let $X_H$ be the number of copies of $H$ in $G(n, p)$. Then
$$ \mathbb{E} X_H \to \infty , \qquad \mathbb{P}(X_H > 0) \to 0 , \qquad \frac{\operatorname{Var} X_H}{(\mathbb{E} X_H)^2} \to \infty . $$
:::

::: proof
The automorphisms of $H$ fix the vertices 1 and 5 and permute 2, 3 and 4, so $a_H = 6$. By @eq:smm-xh-mean,
$$ \mathbb{E} X_H = \frac{n (n - 1)(n - 2)(n - 3)(n - 4)}{6} \, p^7 \ge \frac{n^5 p^7}{6 \cdot 2^5} = \frac{n^{5 - 7a}}{192} $$
for $n \ge 8$. This tends to infinity since $a < 5/7$. Each copy of $H$ contains a copy of $K_4$. So, by the first moment and @eq:smm-k4-mean,
$$ \mathbb{P}(X_H > 0) \le \mathbb{P}(X_{K_4} > 0) \le \mathbb{E} X_{K_4} \le \frac{n^{4 - 6a}}{24} \to 0 , $$
since $a > 2/3$. For the last claim, the case $\theta = 0$ of @thm:smm-paley-zygmund gives $\mathbb{E}[X_H^2] / (\mathbb{E} X_H)^2 \ge 1 / \mathbb{P}(X_H > 0) \to \infty$. The ratio $\operatorname{Var} X_H / (\mathbb{E} X_H)^2$ is this quotient minus 1.
:::

If a count is 0 whp, then its second moment is much larger than the square of its mean. The variance comes from the rare event that $G$ has a $K_4$. Then $X_H$ is about $4np \to \infty$, since each vertex of the $K_4$ has about $np$ neighbors outside it. Two copies of $H$ with the same $K_4$ and pendant edges at the same vertex share 6 of their 7 edges, and these pairs make $\Delta$ large.

So the threshold of $H$ is not $n^{-5/7}$, where its mean becomes large. It is $n^{-2/3}$, the threshold of its densest part. Above $n^{-2/3}$ a $K_4$ appears, and its vertices have about $np \to \infty$ neighbors outside it, so $H$ appears too. Chapter 4 proves that the threshold of every fixed graph is set in this way by its densest part.

## Other limits

The second moment method does not give the limit of $\mathbb{P}(X = 0)$ when $\mathbb{E} X$ stays bounded, as at the threshold of $K_4$. Chapter 9 finds it with the inequalities of Janson. Those inequalities also show that $\mathbb{P}(X = 0)$ is exponentially small in many cases where @thm:smm-second-moment gives only a bound that tends to 0 like a power of $n$.

For the number $\omega(n)$ of prime factors, the second moment gives the concentration of @thm:smm-hardy-ramanujan, but the normal law of @prop:smm-erdos-kac needs all moments. The chromatic number of $G(n, 1/2)$ is not a count of copies of a small structure, and the second moment does not apply to it. Chapter 7 shows that it is concentrated near its mean, by the martingales of P3. Chapter 9 finds its first order value $n / (2 \log_2 n)$.

::: check chk:smm-limits
1. For $p = n^{-0.7}$, what are the exponents of $n$ in $\mathbb{E} X_H$ and $\mathbb{E} X_{K_4}$?
2. Let $H'$ be a triangle with a pendant edge. Where is the band of $p$ in which $\mathbb{E} X_{H'} \to \infty$ and $X_{H'} = 0$ whp?
3. Why does $X = 0$ whp force $\operatorname{Var} X / (\mathbb{E} X)^2 \to \infty$ when $\mathbb{E} X > 0$?
:::
