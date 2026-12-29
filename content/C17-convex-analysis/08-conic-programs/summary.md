---
title: Summary
---

- A conic program minimizes $\langle c, x \rangle$ over $A x = b$, $x \in K$, for a closed convex cone $K$; its dual maximizes $\langle b, y \rangle$ over $c - A^* y \in K^*$ (@def:cprg-conic-program). Every dual feasible point gives a lower bound, and equal values prove that both points are optimal (@prop:cprg-weak-duality). The three towns show such a pair with equal values (@sec:cprg-opening).
- The Lorentz cone $\mathbb{L}^{n+1}$ and $\mathbb{S}^n_+$ are proper and self-dual. The exponential cone has the dual @eq:cprg-exp-dual, a linear image of $K_{\exp}$ (@prop:cprg-dual-exponential). The power cone has the dual @eq:cprg-pow-dual, and it is self-dual for the inner product with the weights $\alpha, 1 - \alpha, 1$ (@prop:cprg-dual-power). For the standard inner product neither of the two is self-dual.
- Representable sets are closed under intersections, products, sums, affine images and preimages. If the family contains a linear image of each dual cone and the representation has a point in $\operatorname{int} K$, the polar is representable by @eq:cprg-polar (@prop:cprg-calculus). Lorentz cones give convex quadratic functions, geometric means and rational powers. Semidefinite cones give $\lambda_1$, $s_k$, $\sigma_1$ and $\det^{1/n}$ on $\mathbb{S}^n_+$ (@prop:cprg-eigenvalue-sums). The exponential cone gives entropy and log-sum-exp, and together with semidefinite cones it gives $\log \det$.
- A system of $k$ folds, with $k + 2$ variables and $2 k + 6$ inequalities, describes the regular polygon with $2^{k+1}$ sides (@lem:cprg-folds). For $n \ge 2$ and $0 < \varepsilon \le 1$, the shadow of a polyhedral cone with fewer than $n (7 + \beta/2)$ extra variables and $n (14 + \beta)$ inequalities, $\beta = \log_2(1/\varepsilon)$, lies between $\mathbb{L}^{n+1}$ and its $(1 + \varepsilon)$-enlargement (@thm:cprg-ben-tal-nemirovski). A polygon in the plane between the unit disc and the disc of radius $1 + \varepsilon$ needs at least $\pi/\sqrt{3 \varepsilon}$ sides (@eq:cprg-polygon-bound).
- Every face of a spectrahedron is exposed (@prop:cprg-faces-exposed). The set $x_1^4 + x_2^4 \le 1$ is a spectrahedral shadow but no spectrahedron (@ex:cprg-tv-screen).
- For $A, B \in \mathbb{S}^n$ the set $\{ (x^{\mathsf T} A x, x^{\mathsf T} B x) \}$ is a convex cone (@thm:cprg-dines). For quadratic functions $f, g$ with $g(\bar x) > 0$ for some $\bar x$, the implication $g \ge 0 \Rightarrow f \ge 0$ holds exactly when $f - \lambda g \ge 0$ on $\mathbb{R}^n$ for some $\lambda \ge 0$ (@thm:cprg-s-lemma). So the trust region problem has no gap, for any $A \in \mathbb{S}^n$ (@eq:cprg-trust-region). A robust linear constraint with data in $\{ \bar a + P u : \lVert u \rVert \le 1 \}$ is the Lorentz constraint $\bar a^{\mathsf T} x + \lVert P^{\mathsf T} x \rVert \le \beta$ (@prop:cprg-robust-lp).
- If $F = \{ X \succeq 0 : \langle A_i, X \rangle = b_i , \ i = 1, \dots, m \}$ is not empty, it contains a matrix of rank $r$ with $r (r + 1)/2 \le m$, and a linear cost that attains its minimum on $F$ has such a minimizer (@thm:cprg-barvinok-pataki). So for one quadratic equation the relaxation of Shor is exact whenever it attains its minimum, for instance on the unit sphere.
- A proper cone is symmetric when it is homogeneous and self-dual (@def:cprg-symmetric-cone). In a Euclidean Jordan algebra each $x$ has a unique decomposition $x = \sum_j \lambda_j c_j$ with distinct $\lambda_j$ and a complete system of orthogonal idempotents (@thm:cprg-jordan-spectral). The cone of squares is the set with all eigenvalues $\ge 0$, it is self-dual and proper, and the maps $e^{L(a)}$ act transitively on its interior, so it is symmetric (@thm:cprg-cone-of-squares). Every symmetric cone is an orthogonal direct sum of irreducible ones, and up to Jordan isomorphism these come from five families (@thm:cprg-classification, stated).

## Symbols

| Symbol | Meaning | Section |
|---|---|---|
| $K^*$ | dual cone of $K$ | @sec:cprg-cones |
| $\mathbb{L}^{n+1}$ | Lorentz cone, $\lVert x \rVert \le t$ | @sec:cprg-cones |
| $K_{\exp}$ | exponential cone | @sec:cprg-cones |
| $K_\alpha$ | power cone, $\lvert z \rvert \le x^\alpha y^{1 - \alpha}$ | @sec:cprg-cones |
| $\lambda_1(X) \ge \dots \ge \lambda_n(X)$ | eigenvalues of $X \in \mathbb{S}^n$ | @sec:cprg-representable |
| $s_k(X)$ | sum of the $k$ largest eigenvalues | @sec:cprg-representable |
| $\operatorname{Aut}(K)$ | linear bijections with $g K = K$ | @sec:cprg-symmetric |
| $x \circ y$ | Jordan product | @sec:cprg-symmetric |
| $L(x)$ | the map $y \mapsto x \circ y$ | @sec:cprg-symmetric |
