---
title: Summary
---

- On the L-shape the Dirichlet eigenfunctions behave like $r^{2/3} \sin \frac{2\theta}3$ at the inner corner, so they are not in $H^2$. The energy $\int |\nabla u|^2$ is still finite, and it defines the operator (@sec:qfrm-opening).
- A form bounded below by $m$ is closed if its domain is complete in the form norm $(q(u) + (1 - m) \lVert u \rVert^2)^{1/2}$ (@def:qfrm-form, @def:qfrm-closed). This holds if and only if $q$ is lower semicontinuous along sequences that converge in the space (@prop:qfrm-lower-semicontinuous). A form is closable if and only if @eq:qfrm-closable holds. The form $|u(0)|^2$ on $H^1(\mathbb{R})$ is closed in $H^1(\mathbb{R})$ and not closable in $L^2(\mathbb{R})$ (@ex:qfrm-point-form).
- The representation theorem: a closed form $q \ge m$ is the form of exactly one self-adjoint $A \ge m$ with $D(A) \subset Q(q)$. Then $D(A)$ is a form core, $Q(q) = D((A - m)^{1/2})$, and $\inf \sigma(A)$ is the infimum of $q$ on unit vectors (@thm:qfrm-representation). The proof applies the Riesz theorem in the space $Q(q)$. Forms and self-adjoint operators bounded below correspond one to one.
- A symmetric $S \ge m$ has a closable form $q_S$. The operator $A_F$ of its closure is the Friedrichs extension of $S$, with the same lower bound as $S$, and it is the only self-adjoint extension with domain in $Q(\bar q_S)$ (@thm:qfrm-friedrichs). For $-\frac{d^2}{dx^2}$ on $C_c^\infty(0, 1)$ the form domain is $H_0^1(0, 1)$, and $A_F$ is the Dirichlet operator (@ex:qfrm-friedrichs-interval).
- The Dirichlet Laplacian $-\Delta_U$ of an open set $U$ is the Friedrichs extension of $-\Delta$ on $C_c^\infty(U)$ (@def:qfrm-dirichlet-laplacian). If $U$ is bounded, $Q_U$ embeds compactly into $L^2(U)$ (@lem:qfrm-compact-embedding), so $-\Delta_U$ has compact resolvent and an orthonormal basis of eigenfunctions, and $\lambda_1$ is the minimum of the energy (@thm:qfrm-dirichlet-compact). The first eigenvalue decreases when the set grows (@prop:qfrm-domain-inclusion).
- The box has the eigenvalues $\pi^2 \sum_j k_j^2 / a_j^2$ (@ex:qfrm-box), and its Neumann Laplacian is given by cosine series (@prop:qfrm-neumann-box). The disk has the eigenvalues $j_{m,k}^2$, named and not proved (@ex:qfrm-disk). For $n \ge 2$ one point is too small to change $-\Delta$ (@ex:qfrm-punctured).
- The Beurling-Deny criterion: $e^{-tA}$ preserves positive functions if and only if $|u| \in Q(q)$ and $q(|u|) \le q(u)$ for $u \in Q(q)$ (@thm:qfrm-beurling-deny). For $U \subset V$ the heat operators satisfy $|e^{t\Delta_U} f| \le e^{t\Delta_V} |f| \le K_t * |f|$ (@prop:qfrm-domination). The Dirichlet heat kernel lies between $0$ and the free kernel.
- One expression has many forms. On $(0, 1)$ the Dirichlet, Neumann and Robin forms of $\int |u'|^2$ give three different operators. The Neumann and Robin conditions are natural: the operator has them and the form domain does not (@ex:qfrm-interval-forms). The Krein extension $A_K$ is the smallest nonnegative extension, with $A_K \le B \le A_F$ for every nonnegative self-adjoint extension $B$ (@thm:qfrm-krein). On $(0, 1)$ it has the eigenvalue $0$ with the eigenfunctions $1$ and $x$ (@ex:qfrm-krein-interval).
- Finite elements minimize the form on a space $V_\ell \subset Q_U$ of piecewise linear functions. The results are upper bounds that decrease as the mesh is refined (@alg:qfrm-fem-eigen). On the square the error falls like $\ell^2$. On the L-shape the corner slows the rate towards $\frac43$, and the value $9.6397238440$ is approached from above.
- In N11 the form domain $Q_U$ is $H_0^1(U)$, and elliptic regularity gives $D(-\Delta_U) = H^2(U) \cap H_0^1(U)$ for good boundaries, as the last section of this chapter explains.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $Q(q)$ | the form domain of a sesquilinear form q | @sec:qfrm-forms |
| $q(u)$ | the value q(u, u) of a form on the diagonal | @sec:qfrm-forms |
| $\lVert u \rVert_q$ | the form norm (q(u) + (1 - m) norm(u)^2)^(1/2) of a form bounded below by m | @sec:qfrm-forms |
| $q_S$ | the form (u, v) to the inner product of u and S v of a semibounded operator S, on D(S) | @sec:qfrm-forms |
| $\bar q$ | the closure of a closable form q | @sec:qfrm-forms |
| $A_F$ | the Friedrichs extension of a semibounded symmetric operator | @sec:qfrm-friedrichs |
| $-\Delta_U$ | the Dirichlet Laplacian of an open set U | @sec:qfrm-dirichlet |
| $Q_U$ | the form domain of the Dirichlet Laplacian of U | @sec:qfrm-dirichlet |
| $q_U$ | the closed form of the Dirichlet Laplacian of U | @sec:qfrm-dirichlet |
| $-\Delta_R^N$ | the Neumann Laplacian of a box R | @sec:qfrm-dirichlet |
| $q_D$ | the Dirichlet form of the integral of the square of u' on H_0^1(0, 1) | @sec:qfrm-extensions |
| $q_N$ | the Neumann form of the integral of the square of u' on H^1(0, 1) | @sec:qfrm-extensions |
| $q_h$ | the Robin form with the parameter h on H^1(0, 1) | @sec:qfrm-extensions |
| $A_K$ | the Krein extension of a positive symmetric operator | @sec:qfrm-extensions |
| $V_\ell$ | the piecewise linear functions on a mesh of width l that vanish outside U | @sec:qfrm-computing |
| $\lambda_\ell$ | the smallest finite element eigenvalue on the mesh of width l | @sec:qfrm-computing |
