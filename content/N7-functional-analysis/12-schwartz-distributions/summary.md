---
title: Summary
---

- A seminorm is a norm that may vanish on nonzero vectors (@def:lcvx-seminorm). A separating family of seminorms gives a locally convex space (@def:lcvx-locally-convex). A linear map is continuous exactly when each target seminorm is bounded by finitely many source seminorms (@prop:lcvx-continuity), and the Hahn-Banach theorem holds (@thm:lcvx-hahn-banach). No norm on $\mathbb{R}^{\mathbb{N}}$ is continuous (@cor:lcvx-no-norm).
- A countable family gives the metric @eq:lcvx-metric (@thm:lcvx-frechet-metric). A complete space of this kind is a Fréchet space (@def:lcvx-frechet), and the open mapping and Banach-Steinhaus theorems hold in it (@thm:lcvx-frechet-baire).
- The bump function is smooth with compact support (@prop:lcvx-bump). The test functions $\mathcal{D}(\Omega)$ converge with supports in one compact set and with all derivatives uniformly (@def:lcvx-test-function). Mollifiers smooth functions and show that $C_c^\infty(\Omega)$ is dense in $L^p(\Omega)$ (@thm:lcvx-mollifier-density).
- A distribution is a linear form on $C_c^\infty(\Omega)$ with the bound @eq:lcvx-distribution-bound (@def:lcvx-distribution). Locally integrable functions, measures, $\delta_a$ and $\operatorname{pv} \frac{1}{x}$ are distributions (@prop:lcvx-function-determined, @prop:lcvx-principal-value). The order can be infinite (@prop:lcvx-order), and a distribution with support in a point is a finite sum of derivatives of $\delta$ (@prop:lcvx-point-support).
- Each distribution has all derivatives, with $\langle \partial^\alpha u, \varphi \rangle = (-1)^{|\alpha|} \langle u, \partial^\alpha \varphi \rangle$ (@def:lcvx-derivative). So $H' = \delta$ and $(\log |x|)' = \operatorname{pv} \frac{1}{x}$ (@prop:lcvx-heaviside). Weak limits give $\sin(n x) \to 0$ and $n \mathbf{1}_{[0, 1/n]} \to \delta$ (@prop:lcvx-limits).
- A fundamental solution satisfies $L E = \delta$ (@def:lcvx-fundamental). For the Laplacian in the plane and in space these are $\frac{1}{2\pi} \log |x|$ and $-\frac{1}{4 \pi |x|}$ (@thm:lcvx-fundamental-laplace). Then $u = E * f$ solves $L u = f$ (@prop:lcvx-solve), and each operator with constant coefficients has a fundamental solution (@thm:lcvx-malgrange-ehrenpreis).
- The holomorphic functions $H(U)$ on a nonempty open set $U$ form a Fréchet space in which closed bounded sets are compact, so no norm gives its topology (@prop:lcvx-holomorphic-frechet).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $X'$ | the continuous linear forms on a locally convex space $X$ | @sec:lcvx-seminorms |
| $C_c^\infty(\Omega)$ | the smooth functions with compact support in $\Omega$ | @sec:lcvx-test-functions |
| $\mathcal{D}_K$ | the test functions with support in a compact set $K$, with the norms $p_m$ | @sec:lcvx-test-functions |
| $\mathcal{D}(\Omega)$ | the space of test functions on an open set $\Omega$ | @sec:lcvx-test-functions |
| $\rho_\varepsilon$ | the mollifier $\varepsilon^{-n} \rho(x / \varepsilon)$ | @sec:lcvx-test-functions |
| $\mathcal{D}'(\Omega)$ | the space of the distributions on an open set $\Omega$ | @sec:lcvx-distributions |
| $\langle u, \varphi \rangle$ | the value of a distribution $u$ at a test function $\varphi$ | @sec:lcvx-distributions |
| $\delta_a$ | the Dirac delta at $a$, with $\langle \delta_a, \varphi \rangle = \varphi(a)$ | @sec:lcvx-distributions |
| $\operatorname{pv} \frac{1}{x}$ | the principal value of $1/x$, a distribution on $\mathbb{R}$ | @sec:lcvx-distributions |
| $\operatorname{supp} u$ | the support of a distribution $u$ | @sec:lcvx-distributions |
| $\partial^\alpha u$ | the derivative of a distribution $u$ | @sec:lcvx-derivatives |
| $H$ | the Heaviside function, the indicator function of $(0, \infty)$ | @sec:lcvx-derivatives |
| $u * f$ | the convolution of a distribution and a test function | @sec:lcvx-fundamental |
| $H(U)$ | the space of the holomorphic functions on a nonempty open set $U$ | @sec:lcvx-link-n5 |
