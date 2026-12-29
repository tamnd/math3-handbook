---
title: Summary
---

- An operator $A \colon H \rightrightarrows H$ is monotone when $\langle x - y, u - v \rangle \ge 0$ on its graph, and maximally monotone when no monotone graph contains $\operatorname{gra} A$ strictly (@def:mxmn-monotone, @def:mxmn-maximal). A maximal operator has closed convex values, and its graph is closed for strong-weak limits (@prop:mxmn-closed-graph).
- The Fitzpatrick function $F_A$ is convex and lower semicontinuous. For maximal $A$ it satisfies $F_A(x, u) \ge \langle x, u \rangle$, with equality exactly on the graph (@prop:mxmn-fitzpatrick). A monotone $A$ is maximal exactly when $\operatorname{ran}(I + A) = H$ (@thm:mxmn-minty).
- $A$ is monotone exactly when $J_{\lambda A} = (I + \lambda A)^{-1}$ is single-valued and firmly nonexpansive, and maximal exactly when, in addition, $J_{\lambda A}$ is defined on $H$. Each firmly nonexpansive map on $H$ is $J_A$ for exactly one maximal $A$ (@thm:mxmn-resolvent).
- The Yosida approximation $A_\lambda = (I - J_{\lambda A})/\lambda$ is monotone and $(1/\lambda)$-Lipschitz, $A_\lambda x \in A(J_{\lambda A} x)$, and $\lVert A_\lambda x \rVert \le \lVert A^0 x \rVert$ on $\operatorname{dom} A$ (@prop:mxmn-yosida). As $\lambda \downarrow 0$, $A_\lambda x \to A^0 x$ on $\operatorname{dom} A$, $\lVert A_\lambda x \rVert \to \infty$ outside it, and $J_{\lambda A} x$ tends to the projection onto the closure of $\operatorname{dom} A$, which is convex (@thm:mxmn-yosida-limit).
- For $f \in \Gamma_0(H)$, $\partial f$ is maximally monotone, $J_{\lambda \partial f} = \operatorname{prox}_{\lambda f}$ and $\nabla M_{\lambda f} = (\partial f)_\lambda$ (@thm:mxmn-subdifferential). If also $g \in \Gamma_0(H)$ and $\partial f = \partial g$, then $f = g + c$ for a constant $c$ (@cor:mxmn-integration). On a Banach space, the subdifferentials are exactly the maximal cyclically monotone operators (@thm:mxmn-rockafellar, stated). A monotone matrix is a subdifferential exactly when it is symmetric (@prop:mxmn-linear).
- A monotone operator is locally bounded at each interior point of its domain (@thm:mxmn-locally-bounded). On a real Banach space $X$, a hemicontinuous monotone map $A \colon X \to X^*$ is maximal (@prop:mxmn-hemicontinuous). If $A$ and $B$ are maximally monotone on $H$ with $\operatorname{dom} A \cap \operatorname{int} \operatorname{dom} B \ne \emptyset$, then $A + B$ is maximal (@thm:mxmn-sum). Two disks that touch show that the hypothesis cannot be dropped (@ex:mxmn-disks).
- On a reflexive Banach space $V$, a monotone, hemicontinuous and coercive $A \colon V \to V^*$ is onto $V^*$ (@thm:mxmn-browder-minty). This solves $-u'' + u^3 = h$ and the $p$-Laplace equation (@ex:mxmn-cubic, @ex:mxmn-p-laplacian).
- A sequence with $\lVert x_k - z \rVert$ convergent for each $z \in S$ and with weak cluster points in $S$ converges weakly to a point of $S$ (@lem:mxmn-opial). The iterates of an averaged map with a fixed point converge weakly to a fixed point, and $\lVert x_k - T x_k \rVert = O(k^{-1/2})$ (@thm:mxmn-krasnoselskii-mann).
- Let $A$ be maximally monotone with a zero. The proximal point algorithm converges weakly to a zero of $A$ when $\sum_k \lambda_k^2 = \infty$. For $A = \partial f$ with $f \in \Gamma_0(H)$, the condition $\sum_k \lambda_k = \infty$ is enough. Then $f(x_k) - f(z) \le \lVert x_0 - z \rVert^2 / (2 \sigma_k)$ for each minimizer $z$, with $\sigma_k = \lambda_1 + \dots + \lambda_k$ (@thm:mxmn-proximal-point).
- Let $A$ be maximally monotone with $\operatorname{zer}(A + B) \ne \emptyset$. If $B$ is $\beta$-co-coercive, the forward-backward method with steps in $[\varepsilon, 2 \beta - \varepsilon]$ converges weakly to a zero of $A + B$ (@thm:mxmn-forward-backward). If $B$ is maximally monotone, the Douglas-Rachford sequence and its shadow converge weakly, and the limit of the shadow is a zero of $A + B$ (@thm:mxmn-douglas-rachford).
- Let $A$ be maximally monotone, $x \in \operatorname{dom} A$ and $M = \lVert A^0 x \rVert$. Exactly one Lipschitz curve $u$ in $\operatorname{dom} A$ has $u(0) = x$ and $-u'(t) \in A u(t)$ for almost every $t$. The map $S_t \colon x \mapsto u(t)$ is nonexpansive, and the Yosida solutions satisfy $\lVert u_\lambda(t) - u(t) \rVert^2 \le \lambda M^2 t/2$ (@thm:mxmn-flow).
- Let $f \in \Gamma_0(H)$ have a minimizer, let $A = \partial f$, and let $x$ lie in the closure of $\operatorname{dom} f$ at the distance $d$ from the set of minimizers. Then $f(S_t x) - \min f \le d^2/(2t)$ for $t > 0$, and $S_t x$ converges weakly to a minimizer (@prop:mxmn-gradient-flow). Norm convergence can fail, both for the proximal point algorithm and for the flow (@thm:mxmn-guler, @thm:mxmn-baillon, stated).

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
