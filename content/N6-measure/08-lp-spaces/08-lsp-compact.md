---
title: Compact sets of $L^p$
---

In $\mathbb{R}^n$ a set is compact when it is closed and bounded. In $L^p$ this fails, and two examples show the two ways it fails. The bumps $\mathbf{1}_{[k, k + 1]}$ on $\mathbb{R}$ have norm $1$, but any two of them are at the distance $2^{1/p}$, so no subsequence is a Cauchy sequence. Their mass escapes to infinity. The functions $w_k(x) = \sin(2 \pi k x)$ on $[0, 1]$, and $0$ elsewhere, stay in $[0, 1]$. But $\langle w_j, w_k \rangle = 0$ for $j \ne k$, so $\lVert w_j - w_k \rVert_2^2 = \lVert w_j \rVert_2^2 + \lVert w_k \rVert_2^2 = 1$, and again no subsequence converges. They oscillate faster and faster.

## Uniform conditions

A small translation changes each single function little in $L^p$ (@prop:lsp-translation). For the $w_k$ it does not do so uniformly. @fig:lsp-translates plots $\lVert \tau_h w_k - w_k \rVert_1$ against $h$.

::: figure fig:lsp-translates {fig=n6-lsp-translates width=0.85}
The distance $\lVert \tau_h w_k - w_k \rVert_1$ against $h \in [0, \frac12]$, for $w_k(x) = \sin(2 \pi k x)$ on $[0, 1]$ and $k = 1, 2, 4$. Each curve starts at $0$ and reaches $\frac{4}{\pi} \approx 1.27$ at $h = \frac{1}{2k}$. This peak moves towards $h = 0$ as $k$ grows. So no single $\delta$ makes the distance small for all $k$ when $|h| < \delta$.
:::

::: theorem thm:lsp-kolmogorov-riesz (Kolmogorov-Riesz theorem)
Let $1 \le p < \infty$ and $\mathcal{F} \subseteq L^p(\mathbb{R}^n)$. Then $\mathcal{F}$ is totally bounded, that is, its closure is compact, if and only if

1. $\mathcal{F}$ is bounded: $\sup_{f \in \mathcal{F}} \lVert f \rVert_p < \infty$;
2. translates are uniformly close: $\sup_{f \in \mathcal{F}} \lVert \tau_h f - f \rVert_p \to 0$ as $h \to 0$;
3. tails are uniformly small: $\sup_{f \in \mathcal{F}} \int_{|x| > R} |f|^p \to 0$ as $R \to \infty$.
:::

This is the **Kolmogorov-Riesz theorem**. The two forms of the conclusion agree by @cor:cpt-closed-totally-bounded, since $L^p$ is complete. The bumps break condition 3 and the functions $w_k$ break condition 2. We prove that the three conditions are enough. @exr:lsp-kr-converse proves that they are needed.

::: proof
Let $\delta > 0$, and let $C = \sup_{f \in \mathcal{F}} \lVert f \rVert_p$. By condition 3 choose $R$ with $\int_{|x| > R} |f|^p < \delta^p$ for all $f \in \mathcal{F}$, and let $K$ be the closed ball $|x| \le R$. By condition 2 choose $\varepsilon > 0$ with $\lVert \tau_h f - f \rVert_p < \delta$ for all $|h| \le \varepsilon$ and $f \in \mathcal{F}$. Let $\varphi$ be a mollifier and $q$ the conjugate of $p$. By @eq:lsp-mollify-bound, $\lVert f * \varphi_\varepsilon - f \rVert_p \le \delta$ for all $f \in \mathcal{F}$.

The proof of @prop:lsp-mollify gives, for all $f \in \mathcal{F}$ and $x$,
$$ |f * \varphi_\varepsilon(x)| \le C \lVert \varphi_\varepsilon \rVert_q , \qquad |f * \varphi_\varepsilon(x + h) - f * \varphi_\varepsilon(x)| \le \lVert \tau_h f - f \rVert_p \lVert \varphi_\varepsilon \rVert_q . $$
By conditions 1 and 2, the functions $f * \varphi_\varepsilon$ on $K$ are bounded and equicontinuous. By the Arzelà-Ascoli theorem (@thm:asc-arzela-ascoli) they form a totally bounded set of $C(K)$ with the uniform norm. So there are $f_1, \dots, f_N \in \mathcal{F}$ such that each $f \in \mathcal{F}$ has an $i$ with $|f * \varphi_\varepsilon - f_i * \varphi_\varepsilon| < \delta \, m(K)^{-1/p}$ on $K$. For this $i$, split $f - f_i$ into its part off $K$ and its part on $K$, and split the part on $K$ in three:
$$ \lVert f - f_i \rVert_p \le \lVert (f - f_i) \mathbf{1}_{\mathbb{R}^n \setminus K} \rVert_p + \lVert f - f * \varphi_\varepsilon \rVert_p + \lVert (f * \varphi_\varepsilon - f_i * \varphi_\varepsilon) \mathbf{1}_K \rVert_p + \lVert f_i * \varphi_\varepsilon - f_i \rVert_p . $$
The four terms are at most $2\delta$, $\delta$, $\delta$ and $\delta$. So the balls of radius $5 \delta$ about $f_1, \dots, f_N$ cover $\mathcal{F}$, and $\mathcal{F}$ is totally bounded.
:::

The proof approximates the whole family by smooth functions, which Arzelà and Ascoli control. The same idea with averages over small cubes in place of $\varphi_\varepsilon$ gives a proof that uses only step functions.

::: check chk:lsp-compact
1. Which of the three conditions hold for the bumps $\{\mathbf{1}_{[k, k + 1]} : k \ge 1\}$ in $L^1(\mathbb{R})$?
2. Find $\lVert \tau_h w_k - w_k \rVert_2$ for $h = \frac{1}{2k}$, up to the two end pieces of length $\frac{1}{2k}$.
3. Is the set $\{\mathbf{1}_{[0, t]} : 0 \le t \le 1\}$ totally bounded in $L^1(\mathbb{R})$?
:::
