---
title: Summary
---

- $\delta\omega = -\sum i_{e_i}\nabla_{e_i}\omega$ is the adjoint of $d$, also without an orientation (@prop:boch-adjoint). $\Delta_H = d\delta + \delta d$, and $\Delta_H f = -\Delta f$ on functions.
- On a compact $M$ a form is harmonic exactly if it is closed and coclosed (@prop:boch-closed-coclosed). It is the only shortest form of its class (@prop:boch-shortest). Each class has one (@thm:boch-hodge, existence stated).
- $\Delta_H\omega = \nabla^*\nabla\omega + \operatorname{Ric}(\omega)$ for $1$-forms (@thm:boch-weitzenbock). So $\frac12 \Delta|\omega|^2 = |\nabla\omega|^2 - \langle \Delta_H\omega, \omega \rangle + \operatorname{Ric}(\omega^\sharp, \omega^\sharp)$ (@cor:boch-formula).
- Let $M$ be compact and connected with $\operatorname{Ric} \ge 0$. Then harmonic $1$-forms are parallel and $b_1 \le n$, with equality only for flat tori. If $\operatorname{Ric} > 0$ at one point, then $b_1 = 0$ (@thm:boch-bochner). The nilmanifold of @ex:boch-nil has no metric with $\operatorname{Ric} \ge 0$.
- Let $M$ be compact and connected with $\operatorname{Ric} \le 0$. Then Killing fields are parallel. If $\operatorname{Ric} < 0$ at one point, $\operatorname{Iso}(M)$ is finite (@thm:boch-killing).
- If $M$ is compact and connected of dimension $n \ge 2$ with $\operatorname{Ric} \ge (n-1)k > 0$, then $\lambda \ge nk$ for each eigenvalue $\lambda > 0$ of $-\Delta$ (@thm:boch-lichnerowicz), with equality only for the sphere of radius $1/\sqrt{k}$ (@thm:boch-obata).
- For $k$-forms the curvature term is $\sum \lambda_\alpha |\Xi_\alpha\omega|^2$ (@prop:boch-forms). If $M$ is compact and connected and the curvature operator is nonnegative, and positive at one point, then $b_k = 0$ for $0 < k < n$ (@thm:boch-meyer). $\mathbb{C}P^n$ with $n \ge 2$ has $K > 0$ and a parallel $2$-form.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\delta$ | the codifferential | @sec:boch-opening |
| $(\alpha, \beta)$, $\lVert\alpha\rVert$ | the inner product and the norm in $L^2$ | @sec:boch-opening |
| $\Delta_H$ | the Hodge Laplacian $d\delta + \delta d$ | @sec:boch-opening |
| $\mathcal{H}^k(M)$ | the harmonic $k$-forms | @sec:boch-harmonic |
| $\nabla^2_{X,Y}$ | the second covariant derivative | @sec:boch-weitzenbock |
| $\nabla^*\nabla$ | the rough Laplacian | @sec:boch-weitzenbock |
| $\lambda_1$ | the least positive eigenvalue of $-\Delta$ | @sec:boch-eigenvalue |
| $\mathcal{R}(\omega)$ | the curvature term for $k$-forms | @sec:boch-forms |
| $\Xi\omega$ | the action of $\Xi \in \Lambda^2 T_pM$ on forms | @sec:boch-forms |
