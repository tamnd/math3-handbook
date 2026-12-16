---
title: Summary
---

- The Landau kernels $Q_n = c_n (1 - t^2)^n$ are polynomials with the integral $1$ whose mass gathers at $0$, with $c_n < \sqrt n$ (@lem:sw-landau-kernel). The integrals $\int f(x + t) Q_n(t) \, dt$ are polynomials that tend to $f$ uniformly, which proves Weierstrass's theorem again (@thm:sw-weierstrass).
- An algebra of functions on a compact metric space $K$ is a linear subspace of $C(K)$ closed under products (@def:sw-subalgebra), and its closure is again an algebra (@prop:sw-closure-algebra). A dense algebra separates points and vanishes at no point (@def:sw-separates-points). Such an algebra takes any two values at any two points (@lem:sw-two-points).
- The polynomials $p_n$ of N1 tend to $\sqrt t$ uniformly on $[0, 1]$ and have no constant term (@alg:sw-square-root). So the closure of an algebra contains $|f|$ with each $f$ (@prop:sw-square-root), and with it $\max(f, g)$ and $\min(f, g)$: it is a lattice of functions (@def:sw-lattice).
- A lattice that takes any two values at any two points is dense in $C(K)$, by two compactness arguments (@thm:sw-lattice).
- Stone-Weierstrass theorem: a subalgebra of $C(K)$ that separates points and vanishes at no point is dense (@thm:sw-stone-weierstrass). The theorem needs a compact space (@pit:sw-compact).
- For complex functions the algebra must also be closed under conjugation (@thm:sw-complex): the polynomials in $z$ on the unit circle do not approximate $\bar z$. The trigonometric polynomials (@def:sw-trigonometric-polynomial) are dense in the continuous functions with the period $2\pi$ (@cor:sw-trigonometric).
- Applications: polynomials in several variables on compact sets of $\mathbb{R}^n$ (@cor:sw-several-variables), sums of products on $K \times L$, the separability of $C(K)$ (@cor:sw-separable), the moments of a continuous function (@prop:sw-moments) and exponential sums on $[0, \infty]$.
- A best uniform approximation of degree $n$ exists (@def:sw-best-approximation, @prop:sw-best-exists). A polynomial is best exactly when its error equioscillates at $n + 2$ points (@thm:sw-equioscillation), and alternating signs at $n + 2$ points give a lower bound for the error (@prop:sw-vallee-poussin).
- The Chebyshev polynomials satisfy $T_n(\cos\theta) = \cos n\theta$ (@def:sw-chebyshev-polynomial), and $2^{1-n} T_n$ is the monic polynomial of degree $n$ with the least norm on $[-1, 1]$ (@prop:sw-chebyshev-minimal). The Remez algorithm computes the best approximation by exchanges of the reference (@alg:sw-remez).
