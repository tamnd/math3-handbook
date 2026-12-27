---
title: Summary
---

- Let $T$ and $S$ be closed and densely defined with $\operatorname{ran} T \subseteq \ker S$, and let $S g = 0$. A bound $\lvert (g, f) \rvert \le C \lVert T^* f \rVert$ for all $f \in \operatorname{dom} T^* \cap \ker S$ gives $u$ with $T u = g$ and $\lVert u \rVert \le C$ (@lem:dbar-functional).
- In one variable $\bar\partial u = f$ has a solution with $\int \lvert u \rvert^2 e^{-\varphi} \le \int \lvert f \rvert^2 e^{-\varphi} / \varphi_{z \bar z}$ on each open set (@thm:dbar-one-variable).
- The minimal solution is orthogonal to the kernel of $\bar\partial$, and it has the least norm (@def:dbar-minimal).
- For three suitable weights the smooth forms with compact support are dense for the graph norm (@prop:dbar-density). The proof uses @lem:dbar-friedrichs.
- The Levi form of the weight appears in the basic identity as a term without derivatives (@prop:dbar-identity, @cor:dbar-estimate).
- Hörmander's theorem: on a pseudoconvex open set each closed $(0, 1)$-form $f$ has a solution with $\int \lvert u \rvert^2 e^{-\varphi} \le \int \lvert f \rvert_\varphi^2 e^{-\varphi}$ (@thm:dbar-hormander). The Levi form may also be degenerate (@cor:dbar-degenerate).
- Let $\Omega$ be pseudoconvex. If $\varphi - c \lvert z \rvert^2$ is plurisubharmonic, closed $(0, q)$-forms have solutions with the constant $\frac{1}{qc}$ (@thm:dbar-higher). Closed forms in $L^2_{\mathrm{loc}}$ have solutions in $L^2_{\mathrm{loc}}$ (@cor:dbar-local).
- For every plurisubharmonic weight on a pseudoconvex set there is an estimate with the extra factor $(1 + \lvert z \rvert^2)^{-2}$ (@thm:dbar-singular).
- A distribution $u$ with $\bar\partial u = 0$ is a holomorphic function (@lem:dbar-weyl). For a smooth closed $(0, 1)$-form each solution in $L^2_{\mathrm{loc}}$ is smooth (@thm:dbar-smooth).
- If $e^{-\varphi}$ is not integrable near $a$, a finite weighted integral forces $u(a) = 0$ for continuous $u$ (@lem:dbar-vanish).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $(g, f)$ | the inner product of functions or forms, linear in $f$ | @sec:dbar-operators |
| $\operatorname{dom} T$, $T^*$ | the domain of an operator, and its adjoint | @sec:dbar-operators |
| $\delta$, $\delta_j$ | the operators $e^{\varphi} \partial e^{-\varphi}$ and $e^{\varphi} \partial_j e^{-\varphi}$ | @sec:dbar-one-variable |
| $L^2_{(0,q)}(\Omega, \varphi)$ | the $(0, q)$-forms with a finite weighted norm | @sec:dbar-weights |
| $\lVert f \rVert_\varphi$ | the weighted norm of a form | @sec:dbar-weights |
| $\varphi_1$, $\varphi_2$, $\varphi_3$ | the weights of the three spaces | @sec:dbar-weights |
| $\eta_\nu$, $\psi$ | cut-off functions, and a function with $\lvert \bar\partial \eta_\nu \rvert^2 \le e^{\psi}$ | @sec:dbar-density |
| $\lvert f \rvert_\varphi^2$ | the square of $f$ with the inverse of the Levi matrix | @sec:dbar-theorem |
| $\Omega_a$ | the sublevel set $\{ p < a \}$ of the exhaustion function | @sec:dbar-theorem |
