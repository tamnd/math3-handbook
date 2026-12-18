---
title: "Link: moments and modes of convergence"
---

A probability space is a measure space of total mass $1$. So each result of this chapter is also a result about random variables. This section reads them in the language of P1.

## Random variables in $L^p$ {#sec:lsp-probability link=P1}

A random variable $X$ lies in $L^p(\mathbb{P})$ when $\mathbb{E}[|X|^p] < \infty$, and then $\lVert X \rVert_p = (\mathbb{E}[|X|^p])^{1/p}$. Since $\mathbb{P}(\Omega) = 1$, part 1 of @prop:lsp-inclusions gives $\lVert X \rVert_p \le \lVert X \rVert_r$ for $1 \le p \le r$. So a finite moment of order $r$ gives finite moments of all orders $p$ with $1 \le p \le r$. This extends @prop:exp-lower-moments. For $\mu = \mathbb{P}$, @prop:lsp-jensen is Jensen's inequality of P1 (@thm:jensen).

The [[variance|variance]] is a squared distance in $L^2$: $\operatorname{Var}(X) = \lVert X - \mathbb{E}[X] \rVert_2^2$. The constants form a closed subspace of $L^2(\mathbb{P})$, and $\langle X - c, 1 \rangle = \mathbb{E}[X] - c$. So by @thm:lsp-projection the constant nearest to $X$ is $\mathbb{E}[X]$. P1 found the best predictor $\mathbb{E}[Y \mid X]$ (@thm:best-predictor) and drew it as a projection (@rem:ce-link-a1). In $L^2(\mathbb{P})$ that picture becomes a proof for every $X$, once we know that the functions of $X$ form a closed subspace.

The modes of convergence of P1 are the modes of @sec:lsp-modes. Almost sure convergence (@def:almost-sure-convergence) is convergence almost everywhere for $\mathbb{P}$. Convergence in probability (@def:convergence-in-probability) is convergence in measure for $\mathbb{P}$. Part 2 of @prop:lsp-modes is @prop:as-implies-probability, and the sequence of @fig:lsp-typewriter is the typewriter of @ex:lln-typewriter. By @prop:lsp-riesz-subsequence, a sequence that converges in probability has a subsequence that converges almost surely.

The weak law of large numbers is a statement in $L^2$. Let $X_1, X_2, \dots$ be i.i.d. with the mean $a$ and the variance $\sigma^2$, and let $\overline{X}_n$ be their mean. By @thm:variance-of-sum, $\lVert \overline{X}_n - a \rVert_2 = \sigma / \sqrt{n} \to 0$. So $\overline{X}_n \to a$ in $L^2$, and part 1 of @prop:lsp-modes gives convergence in probability. This is @thm:weak-law. For the subsequence $n = k^2$, Chebyshev's inequality (@thm:chebyshev-inequality) gives $\sum_k \mathbb{P}(|\overline{X}_{k^2} - a| > \varepsilon) \le \sum_k \frac{\sigma^2}{k^2 \varepsilon^2} < \infty$. For $\varepsilon = \frac1j$, @prop:mct-borel-cantelli gives a null set $N_j$ off which $|\overline{X}_{k^2} - a| \le \frac1j$ for all large $k$. Off the null set $N_1 \cup N_2 \cup \cdots$ this holds for every $j$, so $\overline{X}_{k^2} \to a$ almost surely.

::: check chk:lsp-link-p1
1. Let $X$ be uniform on $[0, 1]$. Find $\lVert X \rVert_1$, $\lVert X \rVert_2$ and $\lVert X \rVert_\infty$, and check that they increase.
2. Let $X_n = \mathbf{1}_{A_n}$ with $\mathbb{P}(A_n) = \frac1n$. In which modes does $X_n \to 0$ for every such choice of the events $A_n$?
3. For tosses of a fair coin with values $0$ and $1$, find $\lVert \overline{X}_n - \frac12 \rVert_2$.
:::
