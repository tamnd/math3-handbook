---
title: "Rules"
---

::: definition def:hml-lp-multiplier (Multiplier) {lean="none: Mathlib has multipliers on Schwartz functions and tempered distributions, not on Lp"}
Let $1 \le p \le \infty$. A function $m \in L^\infty(\mathbb{R}^n)$ is an **$L^p$ multiplier** if there is a constant $C$ with
$$ \lVert T_m f \rVert_p \le C \lVert f \rVert_p \qquad (f \in L^2(\mathbb{R}^n) \cap L^p(\mathbb{R}^n)) . $$ {#eq:hml-multiplier}
The least $C$ is the norm $\lVert m \rVert_{\mathcal{M}_p}$, and $\mathcal{M}_p = \mathcal{M}_p(\mathbb{R}^n)$ is the space of these $m$. Functions that are equal almost everywhere are the same element of $\mathcal{M}_p$.
:::

For $p < \infty$ the space $L^2 \cap L^p$ is dense in $L^p$. So $T_m$ has exactly one extension to a bounded operator on $L^p$, with the same norm (@thm:cmpl-extension). We call it $T_m$ again. It is enough to test Schwartz functions: for each $f \in L^2 \cap L^p$ there are $f_k \in \mathcal{S}$ that tend to $f$ in both norms. For $p = \infty$ we take $f_k \to f$ in $L^2$ with $\lVert f_k \rVert_\infty \le \lVert f \rVert_\infty$. Then $T_m f_k \to T_m f$ in $L^2$, so a subsequence converges almost everywhere. By Fatou's lemma the bound for the $f_k$ gives the bound for $f$, and for $p = \infty$ it holds at almost every point.

::: proposition prop:hml-rules (Rules for multipliers) {lean="none: new; Mathlib has the product rule on Schwartz functions but no norm on Lp"}
Let $1 \le p \le \infty$.

1. If $m_1, m_2 \in \mathcal{M}_p$, then $T_{m_1} T_{m_2} = T_{m_1 m_2}$ on $L^2 \cap L^p$, and $\lVert m_1 m_2 \rVert_{\mathcal{M}_p} \le \lVert m_1 \rVert_{\mathcal{M}_p} \lVert m_2 \rVert_{\mathcal{M}_p}$. With this product $\mathcal{M}_p$ is a Banach algebra.
2. $\mathcal{M}_p = \mathcal{M}_{p'}$, with equal norms.
3. If $q$ is between $p$ and $2$, then $\lVert m \rVert_\infty = \lVert m \rVert_{\mathcal{M}_2} \le \lVert m \rVert_{\mathcal{M}_q} \le \lVert m \rVert_{\mathcal{M}_p}$.
4. The symbols $m(L\xi + b)$ and $e^{2\pi i a \cdot \xi} m(\xi)$ have the norm of $m$, for each invertible matrix $L$ and all $a, b \in \mathbb{R}^n$. If $m(\xi) = m_1(\xi_1)$, then $\lVert m \rVert_{\mathcal{M}_p(\mathbb{R}^n)} \le \lVert m_1 \rVert_{\mathcal{M}_p(\mathbb{R})}$.
5. If $m_k \to m$ almost everywhere and $\lVert m_k \rVert_{\mathcal{M}_p} \le C$ for all $k$, then $\lVert m \rVert_{\mathcal{M}_p} \le C$.
:::

@exr:hml-rules and @exr:hml-between ask for the proofs. Rule 5 lets us prove a bound for simple symbols and pass to the limit. In rule 4 the matrix $L$ can be a multiple of the identity. So a bound for the symbol $m$ is also a bound for all its dilates $m(t\xi)$, $t > 0$. An example is the indicator function of a ball: all balls of $\mathbb{R}^n$ give the same norm in $\mathcal{M}_p$.

Rule 2 is the reason why @ex:hml-chirp decides the case $p > 2$ too. The adjoint of $T_m$ has the symbol $\overline m$, and rule 3 follows from interpolation between $p$ and $p'$. For $p = 2$ the norm is least, and for $p = 1$ or $p = \infty$ it is greatest. In this extreme case we know all multipliers.

::: proposition prop:hml-one (The case $p = 1$) {lean="none: new; Mathlib has the transform of a measure but no multipliers on L1"}
A function $m$ belongs to $\mathcal{M}_1(\mathbb{R}^n)$ if and only if it is equal almost everywhere to the Fourier transform $\hat\mu(\xi) = \int e^{-2\pi i x \cdot \xi} d\mu(x)$ of a complex Borel measure $\mu$ on $\mathbb{R}^n$. Then $T_m f = f * \mu$ and $\lVert m \rVert_{\mathcal{M}_1} = |\mu|(\mathbb{R}^n)$.
:::

If $m = \hat\mu$, then Tonelli's theorem gives $\lVert f * \mu \rVert_1 \le |\mu|(\mathbb{R}^n) \lVert f \rVert_1$. In the other direction $\mu$ is a limit of the functions $T_m \varphi_\varepsilon$ with $\varphi_\varepsilon(x) = \varepsilon^{-n} e^{-\pi |x|^2 / \varepsilon^2}$. They have norms at most $\lVert m \rVert_{\mathcal{M}_1}$ in $L^1$, and the weak-star compactness of measures gives $\mu$. @exr:hml-one has the details.

A multiplier for $p = 1$ is therefore equal to a continuous function almost everywhere. The symbols $\operatorname{sgn} \xi$ and $\xi_1^2 / |\xi|^2$, $n \ge 2$, are not, so they are not in $\mathcal{M}_1 = \mathcal{M}_\infty$. This is why the theorems of this chapter have $1 < p < \infty$.

::: example ex:hml-positive (Positive kernels)
If $\mu \ge 0$, then $\hat\mu(0) = \mu(\mathbb{R}^n)$. So $\lVert \hat\mu \rVert_{\mathcal{M}_p} = \mu(\mathbb{R}^n)$ for all $p$, since by rule 3 the norm is between $\sup |\hat\mu|$ and $\lVert \hat\mu \rVert_{\mathcal{M}_1}$. The symbols $e^{-4\pi^2 t|\xi|^2}$ and $e^{-2\pi t|\xi|}$ of the heat kernel and the Poisson kernel have the norm $1$.
:::

::: check chk:hml-rules
1. Show that $m \in \mathcal{M}_p$ implies $\overline m \in \mathcal{M}_p$ with the same norm.
2. Let $m \in \mathcal{M}_p$ with $|m| \ge c > 0$. Is $1/m \in \mathcal{M}_p$ for $p = 2$? Give the reason.
3. For which $a, b \in \mathbb{C}$ is $a + b \operatorname{sgn} \xi$ in $\mathcal{M}_1(\mathbb{R})$?
:::
