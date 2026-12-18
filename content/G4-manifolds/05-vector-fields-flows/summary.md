---
title: Summary
---

- A vector field on a manifold $M$ assigns a tangent vector $X_p \in T_pM$ to each point, and it is smooth when its components in each chart are smooth (@def:vff-vector-field). A field of $\mathbb{R}^N$ that is tangent to a submanifold restricts to a smooth field on it (@prop:vff-restriction). The rotation fields of $S^2$, the constant fields of the torus and the field @eq:vff-odd-field on every odd sphere $S^{2n - 1}$ are examples, and the last two have no zero (@prop:vff-odd-spheres).
- A smooth field acts on functions by $(Xf)(p) = X_p f$, and the smooth fields are exactly the derivations of $C^\infty(M)$ (@prop:vff-derivation).
- An integral curve is a curve with $\gamma'(t) = X_{\gamma(t)}$ (@def:vff-integral-curve). In a chart this is a system of ordinary differential equations, and each point lies on exactly one maximal integral curve (@thm:vff-integral-curves). The circles of latitude of $S^2$ are the curves of the rotation field. On the torus the curves of $\partial/\partial u + \alpha \, \partial/\partial v$ are closed for rational $\alpha$ and dense for irrational $\alpha$ (@prop:vff-kronecker). The curves of $x^2 \, d/dx$ on $\mathbb{R}$ escape in finite time.
- The flow $\theta(t, p)$ follows the maximal curve through $p$ for the time $t$ (@def:vff-flow). Its domain is open, $\theta$ is smooth, $\theta_s \circ \theta_t = \theta_{s + t}$, and each $\theta_t$ is a diffeomorphism $M_t \to M_{-t}$ that carries $X$ to itself (@thm:vff-fundamental-flows). The flow of the rotation field of $S^2$ is the rotation $R_t$.
- A field is complete when all its curves are defined on $\mathbb{R}$ (@def:vff-complete). Fields with compact support are complete, so every field on a compact manifold is complete (@thm:vff-compact-complete). A curve that stops at a finite time leaves every compact set (@prop:vff-escape). Complete fields are the same as one-parameter groups of diffeomorphisms (@prop:vff-one-parameter).
- Fields $X$ on $M$ and $Y$ on $N$ are related by $F$ when $dF_p(X_p) = Y_{F(p)}$ (@def:vff-related). A diffeomorphism pushes each field forward (@def:vff-pushforward), and related fields have related curves and flows (@prop:vff-related-flows). The stereographic chart carries the rotation field of $S^2$ about the $z$-axis to the rotation field $(-u^2, u^1)$ of the plane.
- The Lie bracket $[X, Y]f = X(Yf) - Y(Xf)$ is again a vector field (@def:vff-lie-bracket), with the formula @eq:vff-bracket-coordinates in coordinates. It is bilinear and antisymmetric, it obeys the Jacobi identity, and it respects related fields (@thm:vff-bracket-jacobi). The rotation fields of $S^2$ have the brackets $[L_x, L_y] = -L_z$ and its cyclic forms (@prop:vff-rotation-brackets).
- Following $X$, $Y$, $-X$ and $-Y$ for the time $t$ misses the start by $t^2 [X, Y] + O(t^3)$ (@prop:vff-bracket-gap). The bracket is the derivative of $Y$ along the flow of $X$ (@prop:vff-lie-derivative). Two complete fields have commuting flows exactly when their bracket is $0$ (@thm:vff-commuting-flows).
- Near a point where $X_p \ne 0$ there is a chart in which $X = \partial/\partial x^1$ (@thm:vff-flow-box). Polar coordinates are such a chart for the rotation field. Near a zero, the curves can be sources, sinks, saddles or centres (@fig:vff-singular-points).
- The tangent fields of G3 on a regular surface are the vector fields of this chapter, and the theorem of Poincaré and Hopf of G3 counts their zeros (@sec:vff-link-g3).
- By computer, the flow is computed by the Runge-Kutta method of order $4$ (@alg:vff-flow), and the bracket by central differences and by the gap of four flows (@alg:vff-bracket).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathfrak{X}(M)$ | the vector space of the smooth vector fields on a manifold $M$ | @sec:vff-fields |
| $\theta_t$ | the flow of a vector field at the time $t$, a map from $M_t$ to $M_{-t}$ | @sec:vff-flows |
| $F_*X$ | the pushforward of a vector field $X$ by a diffeomorphism $F$ | @sec:vff-related |
| $[X, Y]$ | the Lie bracket of the vector fields $X$ and $Y$ | @sec:vff-bracket |
