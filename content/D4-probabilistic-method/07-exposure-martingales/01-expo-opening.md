---
title: How far is a count from its mean
---

Chapter 3 bounded the distance of a count from its mean with the variance. Chebyshev's inequality gives $\mathbb{P}(|X - \mathbb{E}X| \ge t) \le \mathrm{Var}(X)/t^2$, a tail that falls like $t^{-2}$. Many counts in random graphs have tails that fall like $e^{-c t^2}$. This chapter proves such tails for functions whose variance we cannot compute.

## The question

Let $\chi(G)$ be the chromatic number of a graph $G$ (D1, @def:chromatic-number), and let $G = G(n, p)$. No formula gives $\mathbb{E}[\chi(G)]$ or the variance of $\chi(G)$. P3, @ex:mart-chromatic still showed that
$$ \mathbb{P}\big( |\chi(G) - \mathbb{E}[\chi(G)]| \ge \lambda \sqrt{n - 1} \big) \le 2 e^{-\lambda^2/2} \qquad \text{for } \lambda > 0 . $$
The proof reveals the graph one vertex at a time. After vertex $k$ it takes the conditional mean of $\chi(G)$ given the edges among the first $k$ vertices. These means form a martingale with steps of size at most 1, and the Azuma-Hoeffding inequality (P3, @prop:mart-azuma) ends the proof.

The bound holds for every $p$, and its proof needs no knowledge of the mean. But the window $\lambda \sqrt{n}$ is useless when $\chi$ is small. In @fig:expo-opening the chromatic number is 2 or 3, and for $n = 400$ the window is about $20 \lambda$.

## What the samples show

In @fig:expo-opening the mean degree is $(n - 1) p$, which is 1.4 for $n = 50$ and 1.8 for $n = 400$. A graph has $\chi \le 2$ exactly when it has no cycle of odd length. A fixed cycle of length $k$ is present with probability $p^k$, and there are $n (n - 1) \cdots (n - k + 1)/(2k)$ cycles of length $k$ on $[n]$. So the mean number of cycles of length $k$ is close to $((n - 1) p)^k/(2k)$, and the odd cycles become common as $n$ grows.

The mean degree $n^{0.1}$ tends to infinity, so for much larger $n$ the chromatic number grows past 3. The question is how many values it takes whp. @thm:expo-shamir-spencer answers: at most four, for $p = n^{-\alpha}$ and each fixed $\alpha > 5/6$.

## The plan of the chapter

The method has three parts, and the chapter makes each one a tool.

1. Write the function as the last term of a martingale. For a function $f$ of independent variables $\xi_1, \dots, \xi_N$, the conditional means $\mathbb{E}[f \mid \xi_1, \dots, \xi_k]$ form the Doob martingale of P3, @prop:mart-examples. For $G(n, p)$ the variables are the pairs or the vertices, and the martingale is an exposure martingale (@sec:expo-exposure).
2. Bound its steps. If a change of $\xi_k$ changes $f$ by at most $c_k$, then the step $k$ of the martingale lies in an interval of length at most $c_k$.
3. Bound the tail. Hoeffding's lemma (P1, @lem:lln-hoeffding-lemma) bounds the exponential moment of each step, and the product of these bounds gives the bounded differences inequality, @thm:expo-bounded-differences.

@sec:expo-chromatic and @sec:expo-applications use the tool for the chromatic number, the independence number, empty bins and sets in the cube. @sec:expo-talagrand proves Talagrand's inequality, and @sec:expo-lis uses it to get the window $n^{1/4}$ in place of $n^{1/2}$ for the longest increasing subsequence. @sec:expo-limits shows where the method stops.

::: check chk:expo-opening
1. For $n = 400$ and $\lambda = 2$, what interval around $\mathbb{E}[\chi(G)]$ does the bound of P3 give, and with what probability?
2. Find the mean number of triangles of $G(n, n^{-0.9})$ for $n = 400$. Does a triangle explain most of the samples with $\chi = 3$ in @fig:expo-opening?
3. Why does a function that changes by at most 1 when one vertex changes its edges give a martingale with steps of size at most 1?
:::
