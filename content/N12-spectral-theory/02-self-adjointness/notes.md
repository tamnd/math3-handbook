---
title: Notes
---

## History

Hellinger and Toeplitz proved in 1910 that a symmetric operator defined on all of $\ell^2$ is bounded [@hellingertoeplitz1910]. So the operators of quantum mechanics, which are symmetric and unbounded, cannot be defined everywhere, and the domain becomes part of the operator.

In the same year Weyl studied the equation $-(p u')' + q u = \lambda u$ with a singular end [@weyl1910b]. He found the nested circles of @lem:sadj-weyl-circles, separated the limit point and the limit circle cases, and expanded arbitrary functions in the solutions; @exr:sadj-weyl-1910 follows his argument. His work came twenty years before the abstract theory, and it already showed that a singular end needs a boundary condition only in the limit circle case.

Von Neumann built that theory in 1930 [@vonneumann1930], to give the new quantum mechanics a firm base. He defined the adjoint of an unbounded operator and separated the symmetric operators from the self-adjoint ones, which he called hypermaximal. By the Cayley transform he turned the study of symmetric operators into the study of isometries. The deficiency indices and the description of all symmetric and self-adjoint extensions, as in @thm:sadj-extensions and @exr:sadj-von-neumann-1930, are his. The criterion with a conjugation, @thm:sadj-von-neumann-conjugation, also goes back to him. Stone gave a full account of the theory in his book of 1932 [@stone1932].

## Where it goes

Chapter 4 proves the spectral theorem for unbounded self-adjoint operators through the Cayley transform of @prop:sadj-cayley. Chapter 5 shows that the self-adjoint operators are exactly the generators of unitary groups. Chapter 6 picks one extension of a symmetric operator bounded below, the Friedrichs extension; for $-\frac{d^2}{dx^2}$ on $C_c^\infty(0, 1)$ it is the Dirichlet condition. Chapter 7 extends @exr:sadj-bounded-perturbation to the Kato-Rellich theorem.

## Other books

[@reedsimon1972, Section VIII.2] proves the basic criterion, and [@reedsimon1975, Section X.1] treats the deficiency indices and von Neumann's extensions. [@schmudgen2012, Chapter 3] treats symmetric and self-adjoint operators, Chapter 13 the extensions by the Cayley transform, and Chapter 15 Sturm-Liouville operators and Weyl's alternative, with all the details that we skipped for two singular ends. [@teschl2014, Chapter 2] is a short introduction to self-adjointness and self-adjoint extensions, and its Chapter 9 treats one-dimensional Schrödinger operators and Weyl's alternative.

<!-- mhb:allow W002 the standard name of the property, not a hedge -->
For the potential $\frac{c}{x^2}$ of @prop:sadj-inverse-square the end $\infty$ is limit point by @prop:sadj-bounded-below. So by the version of @cor:sadj-weyl-self-adjoint for two singular ends [@teschl2014, Chapter 9], the minimal operator on $C_c^\infty(0, \infty)$ is essentially self-adjoint exactly for $c \ge \frac{3}{4}$. For $c = l(l + 1)$ this is the radial part of $-\Delta$ in $\mathbb{R}^3$ on functions of angular momentum $l$, and only $l = 0$ needs a condition, the one behind @exr:sadj-punctured-laplacian.

Mathlib has operators with a domain as `LinearPMap`, written `E →ₗ.[𝕜] F`, and the adjoint of a densely defined operator as `LinearPMap.adjoint`, with the domain `LinearPMap.adjointDomain` [@mathlib2026]. The adjoint is closed by `LinearPMap.adjoint_isClosed`. `IsSelfAdjoint A` means that `A` equals its adjoint (`LinearPMap.isSelfAdjoint_def`), and `IsSelfAdjoint.dense_domain` and `IsSelfAdjoint.isClosed` say that its domain is dense and that it is closed. Symmetric operators appear through `LinearPMap.IsFormalAdjoint`. The basic criterion and von Neumann's theory of extensions are not in Mathlib.
