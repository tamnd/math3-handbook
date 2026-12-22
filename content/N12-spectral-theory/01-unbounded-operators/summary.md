---
title: Summary
---

- No bounded operators satisfy $PQ - QP = -iI$ (@thm:ubd-wielandt), so the operators of quantum mechanics are unbounded and act on a dense domain (@cor:ubd-no-bounded-ccr).
- An operator is a pair of a domain and a linear map (@def:ubd-operator). The derivative on $(0, 1)$ gives four different operators $A_c \subset A_0, A_{per} \subset A_{max}$, one for each choice of domain.
- An operator is closed when its graph is closed, or equally when its domain is complete in the graph norm (@def:ubd-graph-norm, @prop:ubd-closed-graph-norm). Multiplication operators and the derivatives $A_0$, $A_{per}$, $A_{max}$ are closed; $A_c$ is not.
- An operator is closable when the closure of its graph is a graph, or when it has a closed extension (@def:ubd-closable, @prop:ubd-closable-criterion). Its closure $\overline{A}$ is the smallest closed extension (@def:ubd-closure). The map $f \mapsto f(0) h$ is not closable (@ex:ubd-not-closable).
- A core of a closed operator is a subspace of its domain that is dense in the graph norm (@def:ubd-core). $C_c^\infty(\mathbb{R}^n)$ is a core for $-\Delta$ on $H^2(\mathbb{R}^n)$ (@prop:ubd-laplacian-core).
- The spectrum of a closed operator is the set of $z$ where $z - A$ has no bounded inverse (@def:ubd-spectrum). It is closed, and the resolvent is analytic on its complement (@thm:ubd-resolvent-analytic). It can be empty ($A_0$), discrete ($A_{per}$, with $\sigma = 2\pi i \mathbb{Z}$) or all of $\mathbb{C}$ ($A_{max}$, $A_c$) (@prop:ubd-spectrum-examples). An operator that is not closed has spectrum $\mathbb{C}$ (@prop:ubd-not-closed).
- The resolvent of $A_0$ grows like $e^a / (2a)$ as $\operatorname{Re} z = a \to \infty$, so an empty spectrum does not mean a small resolvent.
- The spectrum of a multiplication operator $M_g$ is the essential range of $g$ (@def:ubd-essential-range, @thm:ubd-multiplication-spectrum). Changing $g$ on a null set changes neither.
- The inverse of an injective closed operator is closed, and a closed operator plus a bounded one is closed (@prop:ubd-closed-inverse, @prop:ubd-closed-sum). Sums and products of unbounded operators can lose closability and can have domain $\{0\}$ (@ex:ubd-product-not-closed, @rem:ubd-algebra-rules).
- The difference matrices $D_\alpha$ have eigenvalues on a circle (@prop:ubd-difference-eigenvalues). For $\alpha = 1$ they approach $\sigma(A_{per})$, while for $\alpha = 0$ the single eigenvalue $N$ says nothing about the empty $\sigma(A_0)$; the resolvent norm does converge (@alg:ubd-difference-spectrum, @alg:ubd-resolvent-norm).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $D(A)$ | the domain of an operator A | @sec:ubd-domains |
| $\Gamma(A)$ | the graph of A, a subspace of H x K | @sec:ubd-domains |
| $M_g$ | multiplication by g on its maximal domain | @sec:ubd-domains |
| $\lVert x \rVert_A$ | the graph norm of A | @sec:ubd-closed |
| $\overline{A}$ | the closure of a closable operator A | @sec:ubd-closable |
| $\sigma(A)$ | the spectrum of a closed operator A | @sec:ubd-spectrum |
| $\rho(A)$ | the resolvent set of A | @sec:ubd-spectrum |
| $R(z)$ | the resolvent (z - A)^{-1} | @sec:ubd-spectrum |
| $\operatorname{ess\,ran} g$ | the essential range of g | @sec:ubd-multiplication |
