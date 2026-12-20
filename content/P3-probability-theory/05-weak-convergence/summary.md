---
title: Summary
---

- Laws $\mu_n$ on a metric space converge weakly to $\mu$, written $\mu_n \Rightarrow \mu$, if $\int f \, d\mu_n \to \int f \, d\mu$ for each bounded continuous $f$ (@def:wconv-weak). On the line this is convergence in distribution: $F_n(x) \to F(x)$ at the continuity points of $F$ (@prop:wconv-cdf). Standardized binomial laws converge to the normal law, although they live on lattices.
- The portmanteau theorem (@thm:wconv-portmanteau) gives five equivalent forms: bounded continuous functions, bounded Lipschitz functions, $\limsup_n \mu_n(F) \le \mu(F)$ for closed $F$, $\liminf_n \mu_n(G) \ge \mu(G)$ for open $G$, and $\mu_n(A) \to \mu(A)$ for continuity sets $A$, with $\mu(\partial A) = 0$.
- The continuous mapping theorem (@thm:wconv-mapping): if $X_n \Rightarrow X$ and $h$ is continuous off a set of mass $0$ for the law of $X$, then $h(X_n) \Rightarrow h(X)$. The convergence of the coordinates is not enough for functions of a pair.
- Helly's selection theorem (@thm:wconv-helly): each sequence of distribution functions has a subsequence that converges at the continuity points of a defective distribution function. Mass can escape to infinity, as for $\delta_n$ and $N(0, n)$.
- A family is tight if one compact set holds all but $\varepsilon$ of each law (@def:wconv-tight). Prokhorov's theorem (@thm:wconv-prokhorov): tight families are relatively compact, and on a Polish space the converse holds.
- Skorokhod's representation: on the line, $X_n = F_n^{-1}(U)$ and $X = F^{-1}(U)$ give $X_n \to X$ almost surely (@prop:wconv-skorokhod-real), and the same holds on a Polish space (@thm:wconv-skorokhod). With it, $X_n \Rightarrow X$ and uniform integrability give $\mathbb{E}[X_n] \to \mathbb{E}[X]$ (@prop:wconv-ui-means).
- Slutsky's lemma (@thm:wconv-slutsky): if $X_n \Rightarrow X$ and $Y_n \to c$ in probability, then $X_n + Y_n \Rightarrow X + c$, $X_n Y_n \Rightarrow cX$ and $X_n / Y_n \Rightarrow X / c$ for $c \ne 0$. The t statistic tends in law to the normal law for each law with a finite variance.
- The Lévy distance (@def:wconv-levy-distance) metrizes weak convergence on the line, and the Lévy-Prokhorov distance does so on a separable metric space (@prop:wconv-metric). The Kolmogorov distance does not, since $\delta_{1/n}$ stays at the distance $1$ from $\delta_0$. For the standardized binomial count both distances fall like $1/\sqrt{n}$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mu_n \Rightarrow \mu$, $X_n \Rightarrow X$ | weak convergence of laws, and convergence in law | @sec:wconv-histograms |
| $\mathcal{B}(S)$ | the Borel σ-algebra of a metric space $S$ | @sec:wconv-histograms |
| $C_b(S)$ | the bounded continuous functions on $S$ | @sec:wconv-histograms |
| $\partial A$ | the boundary of a set $A$ | @sec:wconv-portmanteau |
| $L(F, G)$ | the Lévy distance of two distribution functions | @sec:wconv-slutsky |
| $A^\varepsilon$ | the points at a distance less than $\varepsilon$ from $A$ | @sec:wconv-slutsky |
| $\pi(\mu, \nu)$ | the Lévy-Prokhorov distance of two laws | @sec:wconv-slutsky |
