---
title: Summary
---

- A nontrivial up-set $A$ has $\mu_p(A)$ strictly increasing from $0$ to $1$. Its points $p_t$, its critical probability $p_c = p_{1/2}$ and its window $W(\varepsilon) = p_{1 - \varepsilon} - p_\varepsilon$ are compared with $\lambda_c = \min(p_c, 1 - p_c)$ (@def:shth-window).
- The functions $\varphi_S$ form an orthonormal basis for $\mu_p$ (@prop:shth-basis). For $f = 1_A$, $\sum_{S \ni i} \hat{f}(S)^2 = \sigma^2 \operatorname{Inf}_i^{(p)}[A]$ (@cor:shth-influence-fourier). Sources scale influence in four ways (@pit:shth-normalization).
- The formula of Margulis and Russo: for an up-set, $\frac{d}{dp} \mu_p(A) = \mathbf{I}^{(p)}[A]$ (@thm:shth-margulis-russo). With the inequality of Poincaré it shows that $\operatorname{logit}(\mu_p) - \operatorname{logit}(p)$ never decreases (@cor:shth-window).
- For a transitive set, $p(1 - p) \mathbf{I}^{(p)}[A] \ge \mu(1 - \mu) \ln n/(40 \ln(1/\lambda))$ (@thm:shth-kkl). The tribes show that the order is right.
- The theorem of Friedgut and Kalai: a nontrivial transitive up-set has $W(\varepsilon) \le 320 \ln(1/\varepsilon) \lambda_c \ln(1/\lambda_c)/\ln n$ (@thm:shth-friedgut-kalai). So transitive up-sets and increasing graph properties with $\ln(1/\lambda_c) = o(\ln n)$ have a sharp threshold (@cor:shth-sharp, @cor:shth-graphs).
- The triangle has $n p_t \to (6 \ln(1/(1 - t)))^{1/3}$ and a coarse threshold, with $W(0.1)/p_c \to 0.9584$ (@prop:shth-triangle). Connectivity has a sharp threshold, with $W(\varepsilon) \ln n/p_c \to d_{1 - \varepsilon} - d_\varepsilon$.
- A wide window holds a point where $p \mathbf{I}^{(p)}[A]$ is bounded (@lem:shth-coarse-point). By Friedgut's theorem an increasing graph property with bounded influence of this kind is close to a monotone DNF of bounded width (@thm:shth-friedgut).
- Not proved here: the theorems of Bourgain and Hatami, global hypercontractivity, and a preprint that claims Friedgut's conjecture.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mu_p(A)$ | the probability of $A$ when each bit is $1$ with probability $p$ | @sec:shth-opening |
| $p_t(A)$ | the unique $p$ with $\mu_p(A) = t$, for a nontrivial up-set | @sec:shth-opening |
| $\lambda_c$ | $\min(p_c, 1 - p_c)$ | @sec:shth-opening |
| $W_A(\varepsilon)$ | the window $p_{1 - \varepsilon}(A) - p_\varepsilon(A)$ | @sec:shth-opening |
| $\varphi_S$ | the $p$-biased character, the product of $(x_i - p)/\sigma$ over $i \in S$ | @sec:shth-basis |
| $\hat{f}(S)$ | the $p$-biased coefficient $\mathbb{E}_{\mu_p}[f \varphi_S]$ | @sec:shth-basis |
| $\operatorname{Inf}_i^{(p)}[A]$ | the probability under $\mu_p$ that $i$ is a pivotal coordinate for $A$ | @sec:shth-basis |
| $\mathbf{I}^{(p)}[A]$ | the sum of the $\operatorname{Inf}_i^{(p)}[A]$ | @sec:shth-basis |
| $\operatorname{logit}(u)$ | $\ln(u/(1 - u))$ for $0 < u < 1$ | @sec:shth-russo |
| $\lambda$ | $\min(p, 1 - p)$, the smaller probability of a bit | @sec:shth-kkl |
