---
title: Summary
---

- On the L-shape the Dirichlet eigenfunctions behave like $r^{2/3} \sin \frac{2\theta}3$ at the inner corner: not in $H^2$, but of finite energy (@sec:qfrm-opening).
- A form bounded below is closed if its domain is complete in the form norm (@def:qfrm-closed), that is, if it is lower semicontinuous (@prop:qfrm-lower-semicontinuous). The form $|u(0)|^2$ is not closable in $L^2(\mathbb{R})$ (@ex:qfrm-point-form).
- A closed form $q \ge m$ is the form of exactly one self-adjoint $A \ge m$, and $Q(q) = D((A - m)^{1/2})$ (@thm:qfrm-representation).
- The Friedrichs extension $A_F$ of a symmetric $S \ge m$ is the operator of $\bar q_S$. It keeps the lower bound, and it is the only self-adjoint extension with domain in $Q(\bar q_S)$ (@thm:qfrm-friedrichs).
- The Dirichlet Laplacian $-\Delta_U$ is the Friedrichs extension of $-\Delta$ on $C_c^\infty(U)$ (@def:qfrm-dirichlet-laplacian). For bounded $U$ it has compact resolvent (@thm:qfrm-dirichlet-compact), and $\lambda_1$ decreases as $U$ grows (@prop:qfrm-domain-inclusion).
- $e^{-tA}$ preserves positive functions if and only if $q(|u|) \le q(u)$ (@thm:qfrm-beurling-deny), and $|e^{t\Delta_U} f| \le e^{t\Delta_V} |f| \le K_t * |f|$ for $U \subset V$ (@prop:qfrm-domination).
- The Dirichlet, Neumann and Robin forms give three operators, the last two with natural conditions (@ex:qfrm-interval-forms). The Krein extension is the smallest nonnegative one (@thm:qfrm-krein).
- Finite elements give decreasing upper bounds (@alg:qfrm-fem-eigen); on the L-shape the corner slows the rate to $\frac43$.
- In N11, $Q_U = H_0^1(U)$, and for good boundaries $D(-\Delta_U) = H^2(U) \cap H_0^1(U)$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $Q(q)$ | the form domain of a form $q$ | @sec:qfrm-forms |
| $q(u)$ | the value $q(u, u)$ | @sec:qfrm-forms |
| $\lVert u \rVert_q$ | the form norm | @sec:qfrm-forms |
| $q_S$ | the form of a semibounded operator $S$ | @sec:qfrm-forms |
| $\bar q$ | the closure of a closable form $q$ | @sec:qfrm-forms |
| $A_F$ | the Friedrichs extension | @sec:qfrm-friedrichs |
| $-\Delta_U$ | the Dirichlet Laplacian of $U$ | @sec:qfrm-dirichlet |
| $Q_U$ | the form domain of the Dirichlet Laplacian | @sec:qfrm-dirichlet |
| $q_U$ | the form of the Dirichlet Laplacian | @sec:qfrm-dirichlet |
| $-\Delta_R^N$ | the Neumann Laplacian of a box $R$ | @sec:qfrm-dirichlet |
| $q_D$ | the Dirichlet form on (0, 1) | @sec:qfrm-extensions |
| $q_N$ | the Neumann form on (0, 1) | @sec:qfrm-extensions |
| $q_h$ | the Robin form on (0, 1) | @sec:qfrm-extensions |
| $A_K$ | the Krein extension | @sec:qfrm-extensions |
| $V_\ell$ | the piecewise linear functions on a mesh of width $\ell$ | @sec:qfrm-computing |
| $\lambda_\ell$ | the finite element eigenvalue on that mesh | @sec:qfrm-computing |
