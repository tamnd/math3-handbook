---
title: Completeness
---

N3 showed that the continuous functions on $[0, 1]$ are not complete for the distance $\int |f - g|$ (@prop:cmpl-l1-incomplete). Their Cauchy sequences need limits that are not continuous, and the Lebesgue integral supplies them. The idea of the proof is to pass to a subsequence that converges fast, and to bound all its terms by one function.

## A fast Cauchy sequence

Let $h_1, h_2, \dots$ be functions in $L^1$ with $\lVert h_{k+1} - h_k \rVert_1 \le 2^{-k}$. Then $h_k = h_1 + \sum_{j < k} (h_{j+1} - h_j)$, and every $|h_k|$ lies under the envelope
$$ G = |h_1| + \sum_{j=1}^{\infty} |h_{j+1} - h_j| . $$ {#eq:lsp-envelope}
By @prop:mct-series, $\int G \le \int |h_1| + \sum_j 2^{-j} < \infty$. So $G$ is finite almost everywhere, and where it is finite the series converges absolutely. @fig:lsp-fast-cauchy shows such a sequence.

::: figure fig:lsp-fast-cauchy {fig=n6-lsp-fast-cauchy width=0.95}
Left: the step functions $h_1, \dots, h_4$, where $h_{k+1} - h_k = \pm \mathbf{1}_{I_k}$ with intervals $|I_k| = 2^{-k-1}$, with alternating signs. Each step changes $h_k$ by $1$ on a shorter interval. Right: the envelope $G_4 = |h_1| + \sum_{j < 4} |h_{j+1} - h_j|$ (dashed) lies above $|h_4|$.
:::

## The Riesz-Fischer theorem

::: theorem thm:lsp-riesz-fischer (Riesz-Fischer theorem)
Let $1 \le p \le \infty$. Then $L^p(\mu)$ is complete, so it is a Banach space (@def:nsp-banach-space). If $\lVert f_n - f \rVert_p \to 0$, then a subsequence of $(f_n)$ converges to $f$ almost everywhere.
:::

::: proof
Let $p < \infty$, and let $(f_n)$ be a Cauchy sequence in $L^p$. Choose $n_1 < n_2 < \cdots$ with $\lVert f_m - f_n \rVert_p \le 2^{-k}$ for $m, n \ge n_k$, and put $h_k = f_{n_k}$. Let $G$ be as in @eq:lsp-envelope, and let $G_K = |h_1| + \sum_{j < K} |h_{j+1} - h_j|$ be its partial sums, as in @fig:lsp-fast-cauchy. By Minkowski's inequality, $\lVert G_K \rVert_p \le \lVert h_1 \rVert_p + 1$. Since $G_K^p \uparrow G^p$, the monotone convergence theorem gives $\lVert G \rVert_p \le \lVert h_1 \rVert_p + 1 < \infty$. So $G < \infty$ almost everywhere.

Where $G$ is finite, the series $h_1 + \sum_j (h_{j+1} - h_j)$ converges absolutely, so $h_k(x)$ has a limit $f(x)$. Put $f = 0$ on the null set where $G = \infty$. Then $f$ is measurable (@thm:mfn-limits), and $|f| \le G$ because each $|h_k| \le G$. So $f \in L^p$, and $|h_k - f|^p \le (2G)^p$, which is integrable. By the dominated convergence theorem, $\lVert h_k - f \rVert_p \to 0$. Finally, for $n \ge n_k$,
$$ \lVert f_n - f \rVert_p \le \lVert f_n - h_k \rVert_p + \lVert h_k - f \rVert_p \le 2^{-k} + \lVert h_k - f \rVert_p , $$
so $f_n \to f$ in $L^p$. If $f_n \to f$ in $L^p$ to begin with, then $(f_n)$ is a Cauchy sequence, and the subsequence $(h_k)$ above converges almost everywhere to a limit that equals $f$ in $L^p$, that is, almost everywhere.

Let $p = \infty$. The sets $\{|f_n| > \lVert f_n \rVert_\infty\}$ and $\{|f_m - f_n| > \lVert f_m - f_n \rVert_\infty\}$ are null, and so is their union $N$. Off $N$ the sequence is a uniform Cauchy sequence, so it converges uniformly to a bounded function $f$. Put $f = 0$ on $N$. Then $f$ is measurable (@thm:mfn-limits), and $\lVert f_n - f \rVert_\infty \le \sup_{x \notin N} |f_n(x) - f(x)| \to 0$. If $f_n \to f$ in $L^\infty$ to begin with, then $|f_n - f| \le \lVert f_n - f \rVert_\infty$ almost everywhere for each $n$, so the whole sequence converges to $f$ almost everywhere.
:::

The subsequence is needed. @sec:lsp-modes gives a sequence with $\lVert f_n \rVert_p \to 0$ that converges at no point. For counting measure on $\mathbb{N}$ the theorem says that each $\ell^p$ is complete, which N3 proved for $\ell^2$ (@prop:cmpl-l2-complete).

In @sec:lsp-dense we use the theorem with the density of step functions to prove @thm:leb-l1-complete of N3.

::: check chk:lsp-complete
1. Let $h_k = \sum_{j < k} 2^{-j} \mathbf{1}_{[0, 2^{-j}]}$ on $[0, 1]$, with $h_1 = 0$. Find $\lVert h_{k+1} - h_k \rVert_1$ and the envelope $G$.
2. In the proof, why is $\lVert G_K \rVert_p \le \lVert h_1 \rVert_p + 1$?
3. Is a uniform Cauchy sequence of bounded functions a Cauchy sequence in $L^\infty$?
:::
