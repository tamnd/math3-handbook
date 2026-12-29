---
title: Summary
---

- For $-\log x$ the interval $\{ y : \lvert y - x \rvert < x \}$ fits in $(0, \infty)$, the Hessian changes by a bounded factor on it, and $\phi'^2 = \phi''$ (@sec:scbr-opening).
- The third derivative of a self-concordant function obeys $\lvert D^3 \phi(x)[h_1, h_2, h_3] \rvert \le 2 \prod_i \lVert h_i \rVert_x$ (@lem:scbr-banach). If $\phi$ is closed, the Dikin ellipsoid $W(x)$ lies in $Q$, and the Hessians on it differ by the factors $(1 - r)^{\pm 2}$. There $\phi$ lies between its tangent plus $\omega(r)$ and its tangent plus $\omega_*(r)$ (@thm:scbr-dikin).
- The damped step $x + n(x)/(1 + \lambda)$ lowers $\phi$ by at least $\omega(\lambda)$, and for $\lambda < 1$ the full step gives $\lambda^+ \le (\lambda/(1 - \lambda))^2$ (@thm:scbr-newton). A minimizer exists if and only if $\lambda(x) < 1$ somewhere (@prop:scbr-minimum).
- A $\nu$-barrier satisfies $\langle \phi'(x), h \rangle^2 \le \nu \lVert h \rVert_x^2$ (@def:scbr-barrier). Sums, affine preimages and products of barriers are barriers (@prop:scbr-barrier-rules), and $\langle \phi'(x), y - x \rangle < \nu$ for $y \in Q$ if $\nu > 0$ (@prop:scbr-semiboundedness). On a bounded set the analytic centre satisfies $W(x_\phi) \subseteq Q \subseteq W(x_\phi, \nu + 2\sqrt\nu)$ (@thm:scbr-centre), and $\phi$ grows at most like $\nu \log$ of the inverse distance to the boundary (@prop:scbr-minkowski).
- A logarithmically homogeneous barrier has $\langle \phi'(x), x \rangle = -\nu$, $\phi''(x) x = -\phi'(x)$ and $\lambda(x) = \sqrt\nu$ (@prop:scbr-homogeneous). Its conjugate barrier is a barrier with the same parameter for $K^*$, and $-\phi'$ maps $\operatorname{int} K$ onto $\operatorname{int} K^*$ (@thm:scbr-conjugate). The Lorentz cone, $\mathbb{S}^n_+$ and the exponential cone have barriers with the parameters $2$, $n$ and $3$ (@prop:scbr-standard-cones, @prop:scbr-exponential), and hypographs get barriers by @lem:scbr-hypograph.
- Each barrier on $Q \ne \mathbb{R}^n$ has $\nu \ge 1$, and a corner of order $k$ forces $\nu \ge k$ (@prop:scbr-lower-bound). So the usual barriers of the orthant, the cube, $\mathbb{S}^n_+$ and the Lorentz cone have the least parameter (@ex:scbr-optimal).
- Marginals of log-concave functions are log-concave (@lem:scbr-marginal), and a log-concave density has $\lvert \mathbb{E} X^3 \rvert \le 2 (\mathbb{E} X^2)^{3/2}$ for $\mathbb{E} X = 0$ (@lem:scbr-third-moment). Hence $\log \int_{K^*} e^{-\langle x, y \rangle} \, dy$ is a logarithmically homogeneous barrier with parameter $n$ for a proper cone $K$ (@thm:scbr-entropic). The interior of each closed convex set with interior points and no line has an $(n + 1)$-barrier (@cor:scbr-all-domains).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\lVert h \rVert_x$ | the local norm $\langle \phi''(x) h, h \rangle^{1/2}$ | @sec:scbr-functions |
| $W(x, r)$, $W(x)$ | the Dikin ellipsoid $\{ y : \lVert y - x \rVert_x < r \}$, and $W(x) = W(x, 1)$ | @sec:scbr-functions |
| $\omega(r)$, $\omega_*(r)$ | $r - \log(1 + r)$ and $-r - \log(1 - r)$ | @sec:scbr-functions |
| $n(x)$ | the Newton step $-\phi''(x)^{-1} \phi'(x)$ | @sec:scbr-newton |
| $\lambda(x)$ | the Newton decrement $\lVert n(x) \rVert_x$ | @sec:scbr-newton |
| $\nu$ | the parameter of a barrier | @sec:scbr-parameter |
| $x_\phi$ | the analytic centre of a bounded $Q$, the minimizer of $\phi$ | @sec:scbr-parameter |
| $\pi_x(y)$ | the Minkowski function of $Q$ at $x$ | @sec:scbr-parameter |
| $K^*$ | the dual cone of $K$ | @sec:scbr-cones |
| $\phi_*$ | the conjugate barrier, $\sup_x (-\langle s, x \rangle - \phi(x))$ | @sec:scbr-cones |
| $F_K$, $\phi_K$ | $\int_{K^*} e^{-\langle x, y \rangle} \, dy$ and $\log F_K$ | @sec:scbr-entropic |
