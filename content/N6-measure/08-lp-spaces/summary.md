---
title: Summary
---

- For $1 \le p < \infty$ the size of $f$ is $\lVert f \rVert_p = (\int |f|^p \, d\mu)^{1/p}$, and $\lVert f \rVert_\infty$ is the essential supremum of $|f|$ (@def:lsp-norm, @def:lsp-ess-sup). The space $L^p(\mu)$ holds the functions with $\lVert f \rVert_p < \infty$, with two of them equal when they agree almost everywhere (@def:lsp-space). For counting measure it is $\ell^p$.
- For conjugate $p$ and $q$ with $1 < p < \infty$, Young's inequality $ab \le \frac{a^p}{p} + \frac{b^q}{q}$ gives Hölder's inequality $\int |fg| \le \lVert f \rVert_p \lVert g \rVert_q$, and from it Minkowski's inequality $\lVert f + g \rVert_p \le \lVert f \rVert_p + \lVert g \rVert_p$ (@prop:lsp-young-ab, @thm:lsp-holder, @thm:lsp-minkowski). Jensen's inequality holds for a probability measure (@prop:lsp-jensen). On a finite measure space $L^r \subseteq L^p$ for $p < r$, and $\ell^p \subseteq \ell^r$ (@prop:lsp-inclusions).
- Each $L^p$ is complete, and a sequence that converges in $L^p$ has a subsequence that converges almost everywhere (@thm:lsp-riesz-fischer). For $p < \infty$, simple functions, step functions and continuous functions with compact support are dense in $L^p(\mathbb{R}^n)$, and translation is continuous (@thm:lsp-dense, @prop:lsp-translation).
- Convergence in $L^p$ gives convergence in measure, and on a finite measure space so does convergence almost everywhere. Convergence in measure gives a subsequence that converges almost everywhere, and convergence almost everywhere with a dominating function in $L^p$ gives convergence in $L^p$. The typewriter, the spikes, the plateaus and the escaping bumps show that no other arrow holds in general (@def:lsp-in-measure, @prop:lsp-modes, @prop:lsp-riesz-subsequence).
- $\lVert f * g \rVert_p \le \lVert f \rVert_1 \lVert g \rVert_p$ (@prop:lsp-young-convolution). A mollifier $\varphi_\varepsilon$ smooths $g$, and $g * \varphi_\varepsilon \to g$ in $L^p$ for $p < \infty$ (@def:lsp-mollifier, @prop:lsp-mollify, @alg:lsp-mollify).
- $L^2$ is a Hilbert space. Each point has exactly one nearest point in a nonempty closed convex set (@thm:lsp-projection), and each bounded linear functional on $L^2$ is $f \mapsto \langle f, g \rangle$ (@prop:lsp-l2-functional).
- A set of $L^p(\mathbb{R}^n)$, $p < \infty$, is totally bounded exactly when it is bounded, its translates are uniformly close and its tails are uniformly small (@thm:lsp-kolmogorov-riesz).
- For a probability, the norms $\lVert X \rVert_p$ increase with $p$, convergence in probability is convergence in measure, and the weak law of large numbers is convergence in $L^2$ (@sec:lsp-link-p1).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\lVert f \rVert_p$ | the $L^p$ norm of $f$, for $1 \le p \le \infty$ | @sec:lsp-norms |
| $\operatorname*{ess\,sup} \lvert f \rvert$ | the essential supremum of $\lvert f \rvert$ | @sec:lsp-norms |
| $L^p(\mu)$ | the space of functions with $\lVert f \rVert_p < \infty$, up to equality almost everywhere | @sec:lsp-norms |
| $\tau_h f$ | the translate $x \mapsto f(x + h)$ | @sec:lsp-dense |
| $\varphi_\varepsilon$ | the mollifier $\varepsilon^{-n} \varphi(x / \varepsilon)$ | @sec:lsp-convolution |
| $\langle f, g \rangle$ | the inner product $\int f g \, d\mu$ of $L^2(\mu)$ | @sec:lsp-hilbert |
