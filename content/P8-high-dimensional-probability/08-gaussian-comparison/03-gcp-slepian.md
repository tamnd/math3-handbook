---
title: Slepian's inequality
---

The strongest comparison of two random maxima is a comparison of their laws. For random variables $U$ and $V$, with $\infty$ allowed as a value, we say that $U$ is *below $V$ in law* if
$$ \mathbb{P}(U > \tau) \le \mathbb{P}(V > \tau) \qquad \text{for all } \tau \in \mathbb{R} . $$ {#eq:gcp-below}
If both means exist, then $\mathbb{E} U \le \mathbb{E} V$. Indeed $\mathbb{E} U^+ = \int_0^\infty \mathbb{P}(U > \tau) \, d\tau$ (@prop:fub-layer-cake), and $\mathbb{E} U^- = \int_0^\infty \mathbb{P}(U < -\tau) \, d\tau$ is at least $\mathbb{E} V^-$.

::: theorem thm:gcp-slepian (Slepian's inequality) {lean="none: not in Mathlib"}
Let $X$ and $Y$ be centred Gaussian vectors in $\mathbb{R}^n$ with $\mathbb{E} X_i^2 = \mathbb{E} Y_i^2$ for all $i$, and
$$ \lVert X_i - X_j \rVert_{L^2} \le \lVert Y_i - Y_j \rVert_{L^2} \qquad \text{for all } i, j . $$ {#eq:gcp-increments}
Then for all real numbers $\tau_1, \ldots, \tau_n$
$$ \mathbb{P}( X_i \le \tau_i \text{ for all } i ) \ge \mathbb{P}( Y_i \le \tau_i \text{ for all } i ) . $$ {#eq:gcp-slepian}
In particular $\max_i X_i$ is below $\max_i Y_i$ in law, and $\mathbb{E} \max_i X_i \le \mathbb{E} \max_i Y_i$.
:::

This is **Slepian's inequality**. The hypothesis has a second form. Since $\lVert X_i - X_j \rVert_{L^2}^2 = \mathbb{E} X_i^2 + \mathbb{E} X_j^2 - 2 \, \mathbb{E} X_i X_j$, for equal variances @eq:gcp-increments says that $\mathbb{E} X_i X_j \ge \mathbb{E} Y_i Y_j$ for all $i$ and $j$. The variables $X_i$ keep together more than the $Y_i$, so their maximum is smaller.

::: proof
The claim depends only on the laws of $X$ and $Y$, so we may take $X$ and $Y$ independent. Let $\chi : \mathbb{R} \to [0, 1]$ be twice continuously differentiable and nonincreasing, with $\chi = 1$ on $(-\infty, 0]$ and $\chi = 0$ on $[1, \infty)$. An example is $\chi(s) = 1 - 10 s^3 + 15 s^4 - 6 s^5$ on $[0, 1]$. For $k \ge 1$ put $\chi_i(s) = \chi(k(s - \tau_i))$ and
$$ f(x) = \prod_{i=1}^n \chi_i(x_i) . $$
This function and its derivatives of the orders $1$ and $2$ are bounded. For $i \ne j$
$$ \partial_i \partial_j f(x) = \chi_i'(x_i) \, \chi_j'(x_j) \prod_{l \ne i, j} \chi_l(x_l) \ge 0 , $$
as a product of two numbers that are at most $0$ and of numbers that are at least $0$. In @eq:gcp-interpolation the terms with $i = j$ are $0$ since the variances agree, and the other terms are at least $0$. So $\phi' \ge 0$ and $\mathbb{E} f(X) \ge \mathbb{E} f(Y)$.

Let $k \to \infty$. Then $\chi(k(s - \tau_i))$ tends to $1$ for $s \le \tau_i$ and to $0$ for $s > \tau_i$. So $f$ tends to the indicator function of the set $\{ x : x_i \le \tau_i \text{ for all } i \}$, and dominated convergence gives @eq:gcp-slepian. With $\tau_i = \tau$ for all $i$ this is @eq:gcp-below for the two maxima. Their means exist, since $\lvert \max_i X_i \rvert \le \sum_i \lvert X_i \rvert$.
:::

::: corollary cor:gcp-slepian-process (Processes) {lean="none: it rests on Slepian's inequality"}
Let $(X_t)_{t \in T}$ and $(Y_t)_{t \in T}$ be centred Gaussian processes with $\mathbb{E} X_t^2 = \mathbb{E} Y_t^2$ and $d_X \le d_Y$, and let $T$ have a countable subset that is dense for $d_Y$. Then $\sup_T X_t$ is below $\sup_T Y_t$ in law.
:::

::: proof
Let $T_0$ be countable and dense for $d_Y$. Then it is dense for $d_X$, and both suprema are suprema over $T_0$ (@prop:gcp-suprema). Let $F_1 \subseteq F_2 \subseteq \cdots$ be finite sets with the union $T_0$. The events $\{ \max_{F_k} X > \tau \}$ increase to $\{ \sup_{T_0} X > \tau \}$, and the same holds for $Y$. Apply @thm:gcp-slepian to $F_k$ and let $k \to \infty$.
:::

::: example ex:gcp-correlation (A common correlation)
Let $(X_1, \ldots, X_n)$ be a centred Gaussian vector whose coordinates have variance $1$ and the correlation $\rho$ for each pair, $0 \le \rho \le 1$. It has the law of
$$ \sqrt\rho \, g_0 + \sqrt{1 - \rho} \; g_i , \qquad i = 1, \ldots, n , $$ {#eq:gcp-common}
with independent standard Gaussian variables $g_0, \ldots, g_n$. The common term has mean $0$, so $\mathbb{E} \max_i X_i = \sqrt{1 - \rho} \; \mathbb{E} \max_i g_i$. For $n = 10$ and $\rho = 0$, $\frac12$, $\frac9{10}$ this is $1.539$, $1.088$ and $0.487$. By Slepian's inequality the laws are also ordered, as in @fig:gcp-slepian.
:::

::: figure fig:gcp-slepian {fig=p8-gcp-slepian width=0.85}
The functions $\tau \mapsto \mathbb{P}(\max_i X_i \le \tau)$ for ten standard Gaussian variables with a common correlation $\rho$. The solid curve is for $\rho = 0$, the dashed curve for $\rho = \frac12$ and the dotted curve for $\rho = \frac9{10}$. A curve above another one belongs to a smaller maximum in law.
:::

In the proof the terms with $i = j$ disappear only since the variances agree. The function $\partial_i^2 f$ has no fixed sign, and the theorem is false without this hypothesis (@exr:gcp-variances).

::: pitfall pit:gcp-absolute (Absolute values)
Slepian's inequality does not compare $\max_i \lvert X_i \rvert$ with $\max_i \lvert Y_i \rvert$. Let $X_1 = g_1 = - X_2$, and let $Y_1 = g_1$ and $Y_2 = g_2$. The correlation of $X$ is $-1$, so $\max(Y_1, Y_2)$ is below $\max(X_1, X_2) = \lvert g_1 \rvert$ in law. But $\max(\lvert X_1 \rvert, \lvert X_2 \rvert) = \lvert g_1 \rvert$ is smaller than $\max(\lvert Y_1 \rvert, \lvert Y_2 \rvert)$.
:::

::: check chk:gcp-slepian
1. Let $Y_1, \ldots, Y_n$ be independent standard Gaussian variables, and let $X$ be a centred Gaussian vector with $\mathbb{E} X_i^2 = 1$ and $\mathbb{E} X_i X_j \ge 0$ for all $i$ and $j$. Bound $\mathbb{P}(\max_i X_i \le \tau)$ from below in terms of $\Phi(\tau) = \mathbb{P}(Y_1 \le \tau)$.
2. What does @thm:gcp-slepian say if all distances of $X$ and $Y$ agree?
:::
