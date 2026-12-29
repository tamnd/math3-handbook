---
title: Summary
---

- An operator $A \colon H \rightrightarrows H$ is monotone when $\langle x - y, u - v \rangle \ge 0$ on its graph, and maximally monotone when no monotone graph contains $\operatorname{gra} A$ strictly (@def:mxmn-monotone, @def:mxmn-maximal). A maximal operator has closed convex values, and its graph is closed for strong-weak limits (@prop:mxmn-closed-graph).
- The Fitzpatrick function $F_A$ is convex and lower semicontinuous. For maximal $A$ it satisfies $F_A(x, u) \ge \langle x, u \rangle$, with equality exactly on the graph (@prop:mxmn-fitzpatrick). A monotone $A$ is maximal exactly when $\operatorname{ran}(I + A) = H$ (@thm:mxmn-minty).
- $A$ is monotone exactly when $J_{\lambda A} = (I + \lambda A)^{-1}$ is single-valued and firmly nonexpansive, and maximal exactly when, in addition, $J_{\lambda A}$ is defined on $H$. Each firmly nonexpansive map on $H$ is $J_A$ for exactly one maximal $A$ (@thm:mxmn-resolvent).
- The Yosida approximation $A_\lambda = (I - J_{\lambda A})/\lambda$ is monotone and $(1/\lambda)$-Lipschitz, $A_\lambda x \in A(J_{\lambda A} x)$, and $\lVert A_\lambda x \rVert \le \lVert A^0 x \rVert$ on $\operatorname{dom} A$ (@prop:mxmn-yosida). As $\lambda \downarrow 0$, $A_\lambda x \to A^0 x$ on $\operatorname{dom} A$, $\lVert A_\lambda x \rVert \to \infty$ outside it, and $J_{\lambda A} x$ tends to the projection onto the closure of $\operatorname{dom} A$, which is convex (@thm:mxmn-yosida-limit).
- For $f \in \Gamma_0(H)$, $\partial f$ is maximally monotone, $J_{\lambda \partial f} = \operatorname{prox}_{\lambda f}$ and $\nabla M_{\lambda f} = (\partial f)_\lambda$ (@thm:mxmn-subdifferential). If $\partial f = \partial g$, then $f - g$ is constant (@cor:mxmn-integration). On a Banach space, the subdifferentials are exactly the maximal cyclically monotone operators (@thm:mxmn-rockafellar, stated). A monotone matrix is a subdifferential exactly when it is symmetric (@prop:mxmn-linear).
- A monotone operator is locally bounded at each interior point of its domain (@thm:mxmn-locally-bounded). A hemicontinuous monotone map defined on all of $X$ is maximal (@prop:mxmn-hemicontinuous). If $\operatorname{dom} A \cap \operatorname{int} \operatorname{dom} B \ne \emptyset$, then $A + B$ is maximal (@thm:mxmn-sum). Two disks that touch show that the hypothesis is necessary (@ex:mxmn-disks).
- On a reflexive Banach space $V$, a monotone, hemicontinuous and coercive $A \colon V \to V^*$ is onto $V^*$ (@thm:mxmn-browder-minty). This solves $-u'' + u^3 = h$ and the $p$-Laplace equation (@ex:mxmn-cubic, @ex:mxmn-p-laplacian).
- A sequence with $\lVert x_k - z \rVert$ convergent for each $z \in S$ and with weak cluster points in $S$ converges weakly to a point of $S$ (@lem:mxmn-opial). The iterates of an averaged map with a fixed point converge weakly to a fixed point, and $\lVert x_k - T x_k \rVert = O(k^{-1/2})$ (@thm:mxmn-krasnoselskii-mann).
- The proximal point algorithm converges weakly to a zero of $A$ when $\sum_k \lambda_k^2 = \infty$, and for $A = \partial f$ it has $f(x_k) - \min f \le \lVert x_0 - z \rVert^2 / (2 \sigma_k)$ (@thm:mxmn-proximal-point). The forward-backward method converges weakly for steps in $[\varepsilon, 2 \beta - \varepsilon]$ (@thm:mxmn-forward-backward). The Douglas-Rachford sequence and its shadow converge weakly (@thm:mxmn-douglas-rachford).
- For $x \in \operatorname{dom} A$ the problem $-u' \in A u$, $u(0) = x$ has exactly one Lipschitz solution, the solutions depend on $x$ without expansion, and the Yosida solutions converge with $\lVert u_\lambda(t) - u(t) \rVert^2 \le \lambda M^2 t/2$ (@thm:mxmn-flow). For $A = \partial f$, $f(S_t x) - \min f \le d^2/(2t)$, and $S_t x$ converges weakly to a minimizer (@prop:mxmn-gradient-flow). Strong convergence can fail, both for the proximal point algorithm and for the flow (@thm:mxmn-guler, @thm:mxmn-baillon, stated).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{gra} A$ | graph of the operator $A$ | @sec:mxmn-monotone |
| $\operatorname{zer} A$ | set of zeros of $A$ | @sec:mxmn-monotone |
| $F_A$ | Fitzpatrick function of $A$ | @sec:mxmn-monotone |
| $J_{\lambda A}$ | resolvent $(I + \lambda A)^{-1}$ | @sec:mxmn-resolvents |
| $R_{\lambda A}$ | reflected resolvent $2 J_{\lambda A} - I$ | @sec:mxmn-resolvents |
| $A_\lambda$ | Yosida approximation of $A$ | @sec:mxmn-resolvents |
| $A^0 x$ | element of least norm in $A x$ | @sec:mxmn-resolvents |
| $M_{\lambda f}$ | Moreau envelope of $f$ with parameter $\lambda$ | @sec:mxmn-subdifferential |
| $\operatorname{Fix} T$ | set of fixed points of $T$ | @sec:mxmn-fejer |
| $S_t$ | semigroup of a maximally monotone operator | @sec:mxmn-flow |
