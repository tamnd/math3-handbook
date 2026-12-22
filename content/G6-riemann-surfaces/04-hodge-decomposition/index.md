---
title: Harmonic forms and the Hodge decomposition on a surface
---

A compact Riemann surface has no holomorphic functions but the constants, and so far nothing shows that it has a meromorphic one. The surfaces of Chapters 1 and 2 came with functions, since equations or maps to $\mathbb{P}^1$ defined them. A surface that is glued from pieces of the plane has only its charts (@fig:hodg-opening). This chapter proves that every compact Riemann surface carries nonconstant meromorphic functions. The method is to look for a function of least energy, as in physics. The search takes place in a complete inner product space of $1$-forms, where the least energy is the distance to a closed subspace.

::: figure fig:hodg-opening {fig=g6-hodg-opening width=0.62}
A surface of genus $2$: an L with each pair of opposite sides, marked with the same letter, glued by a translation. The curves are level curves of a function $u$ that is harmonic away from the point $p$ and behaves like $\operatorname{Re}(1/z)$ at $p$. They cross each glued side and go on at the matching point of its partner. No formula defines $u$. @thm:hodg-singularities proves that it exists.
:::

Section 4.1 states the problem, and Section 4.2 defines harmonic differentials. Sections 4.3 and 4.4 build the analytic tools: orthogonal projection, and Weyl's lemma, which turns an element of an abstract completion into a smooth form. Section 4.5 proves the Hodge decomposition and finds that $\dim \Omega(X) = g$. Sections 4.6 and 4.7 construct differentials with poles and then functions. Section 4.8 links the chapter to N7.

## Goals

After this chapter you can:

- recognize a harmonic differential, and split it into a holomorphic and an antiholomorphic part;
- prove the projection theorem in a complete inner product space, and use it on $1$-forms;
- prove Weyl's lemma with averages over small discs;
- decompose a smooth $1$-form on a compact surface as harmonic plus $df$ plus $\star dg$, and find the harmonic form of a cohomology class;
- construct differentials of the second and third kind, and meromorphic functions with one pole of order at most $g + 1$;
- solve a discrete Dirichlet problem and count discrete harmonic forms with the Go package `harmonic`.

## Prerequisites

From Chapter 1 you need Riemann surfaces (@def:rsurf-riemann-surface), the genus (@def:rsurf-genus) and meromorphic functions (@def:rsurf-meromorphic). From Chapter 3 you need the types of a $1$-form (@def:sdf-type), the operators $\partial$ and $\bar\partial$ (@def:sdf-dolbeault), and holomorphic and meromorphic differentials (@def:sdf-holomorphic-differential, @def:sdf-meromorphic-differential) with their residues and periods (@def:sdf-residue, @def:sdf-period). You also need the star operator (@def:sdf-star) and the inner product of $1$-forms with compact support (@def:sdf-inner-product). From G4 you need Stokes's theorem (@thm:stk-stokes), partitions of unity (@thm:pou-partition-exists, @prop:pou-cutoff) and de Rham groups (@def:drc-de-rham-group, @thm:drc-de-rham). From N3 you need the completion of a metric space (@def:cmpl-completion), and from N5 harmonic functions (@thm:harm-mean-value, @thm:harm-maximum, @thm:harm-dirichlet-disc). No measure theory is used.
