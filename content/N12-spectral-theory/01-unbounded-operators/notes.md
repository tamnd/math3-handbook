---
title: Notes
---

## History

Hellinger and Toeplitz studied infinite matrices in 1910 and proved that a symmetric matrix that defines a bilinear form on all of $\ell^2$ is bounded [@hellingertoeplitz1910]. Quantum mechanics, from 1925 on, needed operators like position and momentum that are not bounded, and the theorem showed that they cannot be defined everywhere. Von Neumann gave the abstract Hilbert space its axioms in 1930 and built the theory of unbounded operators on it [@vonneumann1930]. He introduced the closed operators, the closure and the adjoint of a densely defined operator, and the distinction between symmetric and self-adjoint operators that Chapter 2 takes up. In a paper on unbounded infinite matrices he also showed how badly domains can behave: every unbounded self-adjoint operator has a unitary image whose domain meets its own only in $0$ [@vonneumann1929b, Satz 18]. This is the result behind @exr:ubd-von-neumann. Stone's book of 1932 developed the same theory independently and with many applications to differential and integral operators [@stone1932].

That the commutation relation $P Q - Q P = -i I$ has no bounded solutions was proved by Wintner in 1947 [@wintner1947], and Wielandt gave the one page proof of @thm:ubd-wielandt in 1949 [@wielandt1949]. His proof works in any normed algebra with a unit (@exr:ubd-wielandt-banach).

## Where it goes

Chapter 2 defines the adjoint of a densely defined operator. It shows that a densely defined $A$ is closable exactly when its adjoint is densely defined, and it uses the boundary conditions of the derivative on $[0, 1]$ to separate symmetric from self-adjoint operators. For example, $-i$ times the derivative on $C_c^\infty(0, 1)$ has many self-adjoint extensions, one for each condition $u(1) = e^{i\theta} u(0)$ of @exr:ubd-boundary-spectrum. The core of @prop:ubd-laplacian-core gives the essential self-adjointness of $-\Delta$ on $C_c^\infty(\mathbb{R}^n)$. Chapter 4 proves the spectral theorem in the form of @thm:ubd-multiplication-spectrum: every self-adjoint operator is a multiplication by a real function, so its spectrum is an essential range. The resolvent of Section 1.5 is the tool of the whole volume, from the functional calculus to Stone's theorem in Chapter 5. In @exr:ubd-sum-not-closable a small multiple of $\lVert u' \rVert$ controls a perturbation. This bound is the start of the Kato-Rellich theorem of Chapter 7. The behavior of Section 1.8, a resolvent that is large far from the spectrum, belongs to operators that are far from normal. It does not occur for the self-adjoint operators of the later chapters.

N7 treats closed operators and the closed graph theorem in Banach spaces (Chapter 5) and the spectrum of a bounded operator (Chapter 8). N8 supplies the Sobolev spaces of Chapter 8, which are the domains of the differential operators here.

## Other books

[@reedsimon1972, Sections VIII.1 and VIII.2] treat unbounded operators, closures, cores and the spectrum in the language of this chapter, and then the basic criterion for self-adjointness of Chapter 2. [@schmudgen2012, Chapters 1 and 2] give a fuller account of closed and closable operators, adjoints and the spectrum, with many examples of differential operators. [@kato1966, Section III.5] treats closed and closable operators in Banach spaces, and Section III.6 their resolvents and spectra. [@teschl2014, Chapter 2] is a short treatment aimed at quantum mechanics, and the author gives a free version on his web page.

Mathlib has operators with a domain as `LinearPMap`, written `E →ₗ.[R] F`, with the graph `LinearPMap.graph`. Closed and closable operators are `LinearPMap.IsClosed` and `LinearPMap.IsClosable`, the closure is `LinearPMap.closure`, and a core is `LinearPMap.HasCore`, with `LinearPMap.closureHasCore` saying that $D(A)$ is a core of $\overline{A}$ [@mathlib2026].
