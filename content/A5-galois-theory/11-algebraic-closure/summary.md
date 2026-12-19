---
title: Summary
---

- A field is algebraically closed when every nonconstant polynomial has a root in it (@def:aclo-closed). Then every polynomial splits into linear factors, the irreducible polynomials have degree 1, and the field has no proper algebraic extension (@thm:aclo-closed-equiv). $\mathbb{C}$ is algebraically closed, and $\mathbb{R}$, $\mathbb{Q}$ and $\mathbb{F}_p$ are not.
- The elements of an algebraically closed field $L$ that are algebraic over a subfield $K$ form an algebraically closed field (@prop:aclo-qbar-closed). For $L = \mathbb{C}$ and $K = \mathbb{Q}$ this is $\overline{\mathbb{Q}}$, the field of algebraic numbers.
- An algebraic closure of $K$ is an algebraic extension that is algebraically closed (@def:aclo-closure). Artin's construction adjoins a root of every polynomial at once through a maximal ideal, and repeats (@thm:aclo-existence). An embedding of $K$ into an algebraically closed field extends to any algebraic extension. So the algebraic closure is unique up to a $K$-isomorphism, but the isomorphism is not unique (@thm:aclo-uniqueness).
- $\overline{\mathbb{F}}_p$ is the union of the fields $\mathbb{F}_{p^{n!}}$, and it contains one subfield of each order $p^n$ (@prop:aclo-fpbar).
- The algebraic numbers are countable, so most real numbers are transcendental (@prop:aclo-countable). Listing the real algebraic numbers in stages gives $-1, 0, 1$ at stage 1 and 28 more at stage 2 (@alg:aclo-enumerate), and the diagonal argument builds a number off the list.
- Liouville's theorem: a real algebraic $\alpha$ of degree $d \geq 1$ has $|\alpha - p/q| \geq c/q^d$ for a constant $c > 0$ (@thm:aclo-liouville). A Liouville number violates every such bound and is transcendental (@cor:aclo-liouville-transcendental). Liouville's constant $\sum 10^{-k!}$ is one (@ex:aclo-liouville-constant).
- Hermite and Lindemann proved that $e$ and $\pi$ are transcendental, and that $e^\alpha$ is for algebraic $\alpha \neq 0$ (@prop:aclo-hermite-lindemann, stated without proof).
- Elements are algebraically independent when no nonzero polynomial vanishes on them (@def:aclo-independent). Adjoining an element transcendental over $K(S)$ keeps a set independent (@lem:aclo-adjoin), and the exchange lemma holds (@prop:aclo-exchange).
- A transcendence basis is an independent set $B$ with $L$ algebraic over $K(B)$ (@def:aclo-basis). Bases exist and all have the same size, the transcendence degree (@thm:aclo-degree-invariant). $\mathbb{Q}(x, y, \sqrt{x^2 + y^2})$ has degree 2, and the degree of $\mathbb{Q}(e, \pi)$ is unknown (@ex:aclo-trdeg). In characteristic 0 the degree of $K(f_1, \dots, f_m)$ is the rank of the Jacobian matrix (@rem:aclo-jacobian).
- Algebraically closed fields of the same characteristic and the same transcendence degree are isomorphic (@prop:aclo-closed-isomorphic). So $\mathbb{C}$ has automorphisms with $\sigma(\pi) = e$.
- $L/K$ is purely transcendental when $L = K(B)$ with $B$ independent (@def:aclo-pure). For $u = f/g \notin K$ in lowest terms, $[K(t) : K(u)] = \max(\deg f, \deg g)$ (@lem:aclo-rational-degree). Lüroth's theorem: every field $M$ with $K \subsetneq M \subseteq K(t)$ is $K(u)$ for one $u$ (@thm:aclo-luroth). The circle $x^2 + y^2 = 1$ has function field $K(t)$, and $t = q/p$ gives the triple $(p^2 - q^2, 2pq, p^2 + q^2)$ (@prop:aclo-circle).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\overline{K}$ | an algebraic closure of the field K | @sec:aclo-closure |
| $\operatorname{trdeg}_K L$ | the transcendence degree of L over K, the size of a transcendence basis | @sec:aclo-bases |
