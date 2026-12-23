---
title: Summary
---

- At a critical point the second derivatives form a symmetric bilinear form on the tangent space. The point is nondegenerate if this form is, and the index is the number of negative directions (@def:mrse-index).
- Near a nondegenerate critical point of index $\lambda$ a function is $f(p) - x_1^2 - \dots - x_\lambda^2 + x_{\lambda+1}^2 + \dots + x_n^2$ in a suitable chart (@thm:mrse-morse-lemma). So such points are isolated (@cor:mrse-isolated).
- For a submanifold of $\mathbb{R}^N$ and almost every $\mathbf{a}$ the function $f + \mathbf{a} \cdot \mathbf{x}$ is a Morse function (@thm:mrse-existence). Each manifold without boundary has a proper Morse function that is bounded below (@cor:mrse-proper). On a compact manifold with $\partial X = V \sqcup V'$ there is one that is $0$ on $V$ and $1$ on $V'$ (@cor:mrse-cobordism).
- Let $\partial X = \emptyset$. If $f^{-1}([a, b])$ is compact and contains no critical point, then it is diffeomorphic to $f^{-1}(a) \times [a, b]$, and $X_a$ is a deformation retract of $X_b$ (@thm:mrse-regular-interval).
- A gradient-like field gives each critical point of index $\lambda$ a descending disc of dimension $\lambda$ and an ascending disc of dimension $n - \lambda$ (@def:mrse-discs, @prop:mrse-discs).
- A closed manifold that has a Morse function with exactly two critical points is homeomorphic to a sphere (@thm:mrse-reeb).
- A critical point of index $\lambda$ attaches a cell of dimension $\lambda$, up to homotopy (@thm:mrse-cell). So a closed manifold is homotopy equivalent to a CW complex with one cell for each critical point (@thm:mrse-cw).
- The numbers $c_k$ of critical points and the Betti numbers satisfy $c_k \geq b_k$, the strong inequalities, and $\sum (-1)^k c_k = \chi(M)$ (@thm:mrse-inequalities). If no two indices differ by exactly $1$, then $H_k(M; \mathbb{Z})$ is free of rank $c_k$ (@cor:mrse-lacunary).
- The function $\sum j|z_j|^2$ on $\mathbb{C}P^n$ has the indices $0, 2, \dots, 2n$ (@ex:mrse-cpn), and the trace $\operatorname{tr}(DX)$ on $SO(3)$ has the indices $0, 1, 2, 3$ (@ex:mrse-so3).
- On a nonsingular affine variety of complex dimension $n$ the squared distance has only indices up to $n$. So the variety is homotopy equivalent to a finite CW complex of dimension at most $n$ (@prop:mrse-half-index, @thm:mrse-affine-varieties).
- A computer finds all critical points of a trigonometric polynomial with two tests on squares (@alg:mrse-critical-points). On a cell complex a discrete gradient replaces the function, and the critical cells give the homology (@thm:mrse-discrete, @alg:mrse-discrete-gradient).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{Hess}_p f$ | the Hessian of $f$ at a critical point $p$ | @sec:mrse-lemma |
| $X_a$ | the points of $X$ where $f$ is at most $a$ | @sec:mrse-regular |
| $D_-(p)$, $D_+(p)$ | the descending and the ascending disc of a critical point $p$ | @sec:mrse-regular |
| $S_-(p)$, $S_+(p)$ | the boundary spheres of these discs | @sec:mrse-regular |
| $c_\lambda$ | the number of critical points of index $\lambda$ | @sec:mrse-cells |
| $L_p$ | the squared distance from a point $p$ | @sec:mrse-affine |
| $[\sigma : \tau]$ | the coefficient of the cell $\tau$ in the boundary of $\sigma$ | @sec:mrse-computing |
| $n(\sigma, \tau)$ | the sum of the weights of the paths from $\sigma$ to $\tau$ | @sec:mrse-computing |
