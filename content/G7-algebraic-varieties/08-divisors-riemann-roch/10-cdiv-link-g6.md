---
title: "Link: compact Riemann surfaces"
---

This section is for readers of G6. The later chapters do not depend on it.

## Curves over the complex numbers {#sec:cdiv-g6-link link=G6}

Let $k = \mathbb{C}$. G6 Riemann Surfaces has the same theorem with the same letters (G6, @thm:rroc-riemann-roch). There $X$ is a compact Riemann surface, the functions are meromorphic, and $g$ is the number of the handles. Here $C$ is a set of zeros of polynomials, the functions are rational, and $g$ is a defect in Riemann's theorem. We first see that the objects are the same.

Let $C \subseteq \mathbb{P}^n$ be a smooth projective curve over $\mathbb{C}$. Near each point a uniformizer is a complex coordinate, by the theorem on implicit functions. So $C$ is a compact Riemann surface, if it is connected. For the connectedness we use the field. By G6, @thm:acrv-equivalence there is a compact Riemann surface $X$ whose field $\mathcal{M}(X)$ is isomorphic to $\mathbb{C}(C)$ over $\mathbb{C}$. By G6, @thm:acrv-algebraic we may take $X$ to be a smooth algebraic curve in some $\mathbb{P}^m$. It is connected, and by G6, @cor:acrv-rational-functions its meromorphic functions are the rational ones. It is irreducible, since these functions form a field. So $X$ is a smooth projective curve in our sense with the function field of $C$, and $C \cong X$ by @cor:cdiv-fields. An isomorphism is a homeomorphism in the usual topology too. So $C$ is connected.

::: proposition prop:cdiv-link (The same divisors and the same genus) {lean="none: Mathlib has no compact Riemann surface of a complex smooth projective curve and no comparison of the two theories"}
Let $C$ be a smooth projective curve over $\mathbb{C}$, regarded as a compact Riemann surface. Its meromorphic functions are its rational functions. The orders, the divisors, the spaces $L(D)$ and the canonical class are the same in both theories, and the genus is the number of handles.
:::

::: proof
The first sentence is G6, @cor:acrv-rational-functions. A uniformizer is a local coordinate, so the two orders of a function agree. Hence the divisors and $L(D)$ agree. For large $n$ both theories give $l(np) = n + 1 - g$, each with its own $g$. So the two numbers are equal. A rational differential $f \, dx$ is a meromorphic differential with the same orders, and by @prop:cdiv-canonical the canonical classes agree.
:::

In this way every compact Riemann surface is a smooth projective curve over $\mathbb{C}$, and conversely. The curve $y^2 = x^5 - 1$ is a surface with two handles. The number $2$ of missing pole orders at $O$ is the number of handles.

## Two proofs of one theorem

Both proofs have the same skeleton. We compare them step by step.

| Step | This chapter | G6 |
| --- | --- | --- |
| Space of obstructions | $\mathcal{R}/(\mathcal{R}(D) + k(C))$ | $H^1(D)$ (G6, @def:rroc-h1) |
| Why it is finite | fields: $k(C)$ is finite over $k(x)$ | analysis: harmonic forms |
| Its dimension for $D = 0$ | $g$, by the definition of $g$ | $g$, the number of independent holomorphic differentials |
| Its dual space | $L(K - D)$, by growth rates | $\Omega(D)$, by the residue pairing |
| Sum of residues | the trace to the line | the theorem of Stokes |

*The space.* In G6 the entry $r_p$ is a germ at $p$ of a meromorphic function. There $H^1(D)$ is the quotient of the space of these families by those with $\operatorname{ord}_p r_p \ge -n_p(D)$ for all $p$ and by the meromorphic functions. This space of families is larger than our $\mathcal{R}$, but the quotient is the same. For let $t \in k(C)$ be a uniformizer at $p$. A germ at $p$ is the sum of finitely many terms $ct^j$ with $j < -n_p(D)$ and a germ of order at least $-n_p(D)$. Almost all $r_p$ need no such terms. So each family of germs differs from a repartition by a family of the second kind. If two repartitions have the same class in G6, then they have the same class here, because every meromorphic function is in $k(C)$ (@prop:cdiv-link). So the two quotients agree. The dimension formula @eq:cdiv-index is the first form of the theorem there (G6, @thm:rroc-first-form).

*Finiteness.* In G6 the finiteness comes from the Hodge decomposition: a function with given polar parts is found as the solution of a Laplace equation (G6, @prop:rroc-h1-zero). Here it comes from a basis of $k(C)$ over $k(x)$. The algebraic proof works over every algebraically closed field. The analytic proof gives more over $\mathbb{C}$. It works for a surface that is not yet known to lie in a projective space, and it constructs the functions that put it there.

*The residue.* In G6 the residue is an integral over a small circle, and the sum of the residues is $0$ by the theorem of Stokes (G6, @thm:sdf-residue-theorem). Here it is a coefficient, and the sum is $0$ by a calculation with traces. In both proofs the duality needs an argument with dimensions: two linear forms on the space of obstructions differ by a factor that is a function (G6, @lem:rroc-functionals, and @prop:cdiv-dual). So the two proofs meet at the pairing $(r, \omega) \mapsto \sum_p\operatorname{Res}_p(r_p\omega)$, which is the residue pairing of G6, @def:rroc-residue-pairing.

*What is lost and what is won.* Over a field of characteristic $p$ there are no handles, no circles and no harmonic forms. The divisors, the genus and the Riemann-Roch theorem remain. But over $\mathbb{C}$ the topology shows facts that this chapter cannot see, for example that the group $\operatorname{Cl}^0(C)$ is a complex torus of dimension $g$. G6 proves this (G6, @thm:ajac-abel and @thm:ajac-inversion).

In the language of sheaves both spaces of obstructions are the first cohomology group of the sheaf $\mathcal{O}(D)$ of a divisor. Our quotient computes it with the topology of this volume, and the quotient in G6 with the usual topology of $\mathbb{C}$. On a curve the two results are equal, as @prop:cdiv-link shows by a comparison of dimensions.

::: check chk:cdiv-link-g6
1. How many handles has the surface of the Fermat quartic, and how many independent holomorphic differentials?
2. In which step of the proof in this chapter do we use that $k$ is algebraically closed? In which step of G6 do we use that the field is $\mathbb{C}$?
:::
