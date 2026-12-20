---
title: Summary
---

- The extension problem asks for a bounded functional on $X$ that extends a bounded functional $f$ on a subspace, with the same norm (@sec:hahn-examples). On the plane the extension can be unique or not, by the norm (@ex:hahn-plane). On a dense subspace or in a Hilbert space there is a formula, but the limit on $c \subseteq \ell^\infty$ has none (@ex:hahn-limit).
- A sublinear functional is subadditive and positively homogeneous (@def:hahn-sublinear). One step extends a functional $f \le p$ to one more dimension, with any value in the interval $[a, b]$ (@prop:hahn-one-step), and @alg:hahn-one-step computes the interval for a polyhedral $p$. Zorn's lemma gives the Hahn-Banach theorem, an extension $F \le p$ to all of $X$ (@thm:hahn-dominated). In a separable space the steps and continuity suffice (@prop:hahn-separable-case). The complex form follows from the real form (@thm:hahn-complex).
- Each bounded functional on a subspace extends with the same norm, and each $x_0 \ne 0$ has a norming functional (@thm:hahn-norming). So the dual separates points, and $\lVert x \rVert$ is the largest $|f(x)|$ with $\lVert f \rVert \le 1$ (@cor:hahn-separates-points). The distance to a subspace is a maximum over its annihilator (@prop:hahn-distance). Subspaces of finite dimension are complemented (@prop:hahn-finite-complemented), and a space with a separable dual is separable (@prop:hahn-dual-separable).
- The bidual $X^{**}$ is the dual of the dual, and the canonical embedding $J$ maps $X$ into it with $(J x)(f) = f(x)$ (@def:hahn-bidual). $J$ keeps norms (@prop:hahn-bidual-isometry). It is onto for $\ell^p$ with $1 < p < \infty$, and not for $c_0$, whose bidual is $\ell^\infty$ (@ex:hahn-bidual-c0). The closure of $J(X)$ is a completion of $X$.
- The Minkowski functional $p_C$ of a convex absorbing set $C$ is sublinear (@def:hahn-gauge, @prop:hahn-gauge). For an open convex set it is bounded by a multiple of the norm, and $C = \{ p_C < 1 \}$. A balanced $C$ gives a seminorm. @alg:hahn-gauge computes the gauge of a convex polygon.
- An open convex set and a disjoint convex set lie on the two sides of a closed hyperplane (@thm:hahn-separation-open). A closed convex set and a disjoint compact convex set can be separated strictly (@thm:hahn-separation-strict), so each closed convex set is an intersection of closed half-spaces (@cor:hahn-closed-convex). Without the hypotheses the separation can fail (@ex:hahn-dense-subspace). @alg:hahn-separate finds a line between two finite sets of the plane.
- A Banach limit is a positive functional on $\ell^\infty$ with $L(\mathbf{1}) = 1$ that is invariant under the shift (@def:hahn-banach-limit). Banach limits exist, and they lie between $\liminf$ and $\limsup$ (@thm:hahn-banach-limit-exists). The squares have the limit $0$ under each Banach limit (@ex:hahn-squares). The dual of $\ell^\infty$ is larger than $\ell^1$ (@cor:hahn-ellinfty-dual).
- In $\mathbb{R}^n$ the separation theorems of convex optimization follow from nearest points. In a normed space they need the Hahn-Banach theorem, and some of them fail in infinite dimension (@sec:hahn-link-c4).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $p_C$ | the Minkowski functional of a set C, p_C(x) = inf of the t > 0 with x in tC | @sec:hahn-minkowski |
| $X^{**}$ | the bidual of a normed space X, the dual of its dual | @sec:hahn-bidual |
| $J$ | the canonical embedding of a normed space X into its bidual, (Jx)(f) = f(x) | @sec:hahn-bidual |
