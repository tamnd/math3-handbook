---
title: Summary
---

- The tangent space $T_pX$ is the set of the vectors that all linear parts of the equations in $I(X)$ kill at $p$ (@def:tspc-tangent). Polynomials that only have the zero set $X$ are not enough (@pit:tspc-generators).
- $T_pX$ is the dual space of $\mathfrak{m}_p/\mathfrak{m}_p^2$ and the space of the derivations at $p$, so it does not depend on an embedding (@thm:tspc-cotangent). Always $\dim T_pX \ge \dim_p X$.
- A morphism has a differential $d_p\varphi$, given by the Jacobian matrix, with the chain rule (@prop:tspc-chain). The tangent space of a fibre lies in its kernel and can be smaller (@prop:tspc-fibre).
- A point is smooth if $\dim T_pX = \dim_p X$. Then it lies on one component (@prop:tspc-one-component). The smooth points are an open and dense set, in every characteristic (@thm:tspc-smooth-dense).
- At a smooth point $r$ local parameters give a Taylor series for every function (@prop:tspc-power-series). A transversal intersection is smooth of the expected dimension (@prop:tspc-transversal).
- In $\mathbb{P}^n$ the derivatives of forms define the projective tangent space (@def:tspc-projective). If the characteristic divides the degree, a common zero of the derivatives need not lie on the hypersurface (@pit:tspc-euler).
- A general hyperplane section of a smooth projective variety is smooth (@thm:tspc-bertini). The singular forms of degree $d \ge 2$ are a hypersurface in the space of all forms (@prop:tspc-general-hypersurface).
- The dual of the conic with matrix $A$ has the matrix $A^{-1}$, if the characteristic is not $2$ (@prop:tspc-dual-conic). In characteristic $2$ all tangent lines of a smooth conic go through one point.
- In characteristic $0$ the general fibre of a dominant morphism from a smooth variety is smooth (@thm:tspc-generic-smooth). In characteristic $p$ this fails (@ex:tspc-cusp-family).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $T_pX$ | the tangent space of $X$ at $p$ | @sec:tspc-tangent |
| $\dim_p X$ | the largest dimension of a component of $X$ through $p$ | @sec:tspc-tangent |
| $d_p\varphi$ | the differential of the morphism $\varphi$ at $p$ | @sec:tspc-differential |
| $\operatorname{Sing} X$ | the set of the singular points of $X$ | @sec:tspc-smooth |
| $T(f)$ | the Taylor series of the function $f$ in local parameters | @sec:tspc-parameters |
| $\mathbb{T}_pX$ | the projective tangent space of $X \subseteq \mathbb{P}^n$ at $p$ | @sec:tspc-bertini |
| $\check{\mathbb{P}}^n$ | the dual projective space, the space of the hyperplanes of $\mathbb{P}^n$ | @sec:tspc-bertini |
| $X^*$ | the dual variety of $X$ | @sec:tspc-dual |
