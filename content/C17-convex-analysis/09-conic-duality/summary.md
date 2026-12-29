---
title: Summary
---

- Let $K$ be a closed convex cone and (P), (D) the pair of @eq:cprg-pair. If (P) has a feasible point in $\operatorname{ri} K$, then $p = d$, (D) has a solution when $p$ is finite, and (D) is infeasible when $p = -\infty$. The same holds with the roles exchanged, for a $y$ with $c - A^* y \in \operatorname{ri} K^*$ (@thm:cdfr-conic-duality). For feasible $x$ and $y$ the gap is $\langle c - A^* y, x \rangle \ge 0$, and it is $0$ exactly for optimal pairs with $p = d$. For $X, S \succeq 0$, $\langle S, X \rangle = 0$ if and only if $S X = 0$ (@prop:cdfr-slackness). Without strict points, a gap can occur with both values attained (@sec:cdfr-opening), and a value can be finite and not attained (@ex:cdfr-not-attained).
- At most one of $A x = b$, $x \in K$ and $A^* y \in K^*$, $\langle b, y \rangle < 0$ has a solution. The second has none if and only if $b \in \operatorname{cl} A(K)$, and if $A(K)$ is closed, exactly one has a solution (@thm:cdfr-alternative). An infeasible system is weakly infeasible if $\operatorname{dist}(V, K) = 0$ and strongly infeasible otherwise (@def:cdfr-weak-infeasibility). Strong infeasibility has a certificate $y$ (@cor:cdfr-certificate). Of the $16$ pairs of kinds F, U, W, S, exactly $11$ occur (@prop:cdfr-kinds).
- If $\ker A \cap K$ is a subspace, then $A(K)$ is closed (@prop:cdfr-closed-image). If (P) is feasible or weakly infeasible, then $p = d$ with a solution of (P) for finite $p$ if and only if each point $(b, t)$ of $\operatorname{cl} M$ lies in the value cone $M$ (@lem:cdfr-value-closure, @thm:cdfr-closed-gap). For a polyhedral cone and a feasible (P) this always holds (@cor:cdfr-polyhedral).
- The minimal face $\operatorname{face}(S, K)$ of a nonempty convex $S \subseteq K$ is the only face of $K$ that contains $S$ and whose relative interior meets $S$ (@def:cdfr-minimal-face, @prop:cdfr-minimal-face). The faces of $\mathbb{S}^n_+$ are the sets $\mathcal{F}_L$ for the subspaces $L$ of $\mathbb{R}^n$, and all are exposed (@thm:cdfr-faces-psd). The exponential cone has a ray $R_2$ as a face that is not exposed (@prop:cdfr-faces-exponential). $\mathbb{S}^n_+$ is nice, and nice cones are facially exposed (@def:cdfr-nice, @prop:cdfr-psd-nice, @prop:cdfr-nice-exposed).
- If a feasible system $A x = b$, $x \in K$ has no solution in $\operatorname{ri} K$, then some $z = A^* y \in K^* \setminus K^\perp$ has $\langle b, y \rangle = 0$, and all solutions lie in the smaller face $K \cap z^\perp$ (@thm:cdfr-facial-reduction). Repeating this reaches the minimal face $F_{\min}$ of the feasible set, after at most $n$ steps for $\mathbb{S}^n_+$. The least number of steps is the singularity degree (@def:cdfr-singularity-degree). For feasible (P), the dual over $F_{\min}^*$ has the value $p$, attained when $p$ is finite (@cor:cdfr-reduced-dual).
- For semidefinite programs, the dual of Ramana has $d_R \le p$ always, and $d_R = p$ with a solution of (D$_R$) whenever $p$ is finite. It is a semidefinite program of polynomial size (@thm:cdfr-ramana). So infeasibility of a semidefinite system has an exact certificate by another semidefinite system (@cor:cdfr-infeasibility-certificate).
- A semidefinite system of size $O(n)$ with small integer data can force $x_n \ge 2^{2^{n-1}}$ (@ex:cdfr-doubly-exponential). Stated: for a feasible system of singularity degree $d$, the distance to the solution set is at most a constant times the residual to the power $2^{-d}$, on each compact set (@thm:cdfr-sturm). The exponent is sharp for $d = 2$ (@ex:cdfr-sturm-exponent).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $E_{ij}$ | the matrix with $1$ at $(i, j)$ and $0$ elsewhere | @sec:cdfr-opening |
| $\operatorname{dist}(V, K)$ | the infimum of $\lVert v - k \rVert$ over $v \in V$, $k \in K$ | @sec:cdfr-infeasible |
| $M$ | the value cone of (P) | @sec:cdfr-closed |
| $\operatorname{face}(S, K)$ | the minimal face of $K$ that contains $S$ | @sec:cdfr-faces |
| $\mathcal{F}_L$ | the face $\{ X \succeq 0 : \operatorname{range} X \subseteq L \}$ of $\mathbb{S}^n_+$ | @sec:cdfr-faces |
| $F_{\min}$ | the minimal face of the feasible set of a system | @sec:cdfr-reduction |
| $d_F$ | the value of the reduced dual | @sec:cdfr-reduction |
| $d_R$ | the value of the dual program (D$_R$) of Ramana | @sec:cdfr-ramana |
