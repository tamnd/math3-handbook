---
title: The cohomology of local fields
---

A10 stated without proof that the Brauer group of $\mathbb{Q}_p$ is $\mathbb{Q}/\mathbb{Z}$. In this chapter we prove it for every local field $K$: there is an isomorphism $\operatorname{inv}_K \colon \operatorname{Br}(K) \to \mathbb{Q}/\mathbb{Z}$, the invariant map. For each finite Galois extension $L/K$ of degree $n$, the classes that $L$ splits are exactly the classes with the invariants in $\frac1n\mathbb{Z}/\mathbb{Z}$. @fig:lgco-brauer shows these subgroups on the circle $\mathbb{Q}/\mathbb{Z}$.

::: figure fig:lgco-brauer {fig=t6-lgco-brauer width=0.7}
The group $\operatorname{Br}(K) \cong \mathbb{Q}/\mathbb{Z}$ as a circle, with the six points of $\frac16\mathbb{Z}/\mathbb{Z} = \operatorname{Br}(K_6/K)$. The points $0$ and $\frac12$ make up $\operatorname{Br}(K_2/K)$, and the points $0$, $\frac13$ and $\frac23$ make up $\operatorname{Br}(K_3/K)$. By Section 5 each Galois extension of degree $n$ splits the same subgroup $\frac1n\mathbb{Z}/\mathbb{Z}$ as the unramified extension $K_n$.
:::

The route goes through Galois cohomology. By A10, $\operatorname{Br}(L/K) \cong H^2(\operatorname{Gal}(L/K), L^\times)$. For an unramified extension the units of $L$ have no cohomology, so the valuation turns $H^2$ into the group $H^2(G, \mathbb{Z})$ of Chapter 2, and the Frobenius gives a number in $\frac1n\mathbb{Z}/\mathbb{Z}$. For a ramified extension the units do have cohomology. There the Herbrand quotient of Chapter 1 gives the order of $H^2$, and the order is enough: it shows that each class comes from an unramified extension. The numbers then fit together into one isomorphism, and restriction to a finite extension of degree $n$ multiplies them by $n$.

These facts make $(G_K, K^{\mathrm{sep}\times})$ a class formation in the sense of Chapter 2. So the theorem of Tate gives the reciprocity isomorphism $K^\times/N(L^\times) \cong \operatorname{Gal}(L/K)^{\mathrm{ab}}$, which is the subject of Chapter 4. The invariant also answers old questions about algebras. Each central division algebra over $K$ is a cyclic algebra of an unramified extension, it is determined by its invariant, and its degree is the order of its class. For quaternion algebras the invariant is the Hilbert symbol of T5, written additively. The real and complex numbers complete the list of the fields that Part III needs.

## Goals

After this chapter you can:

- use the Galois correspondence and Kummer theory over every field, and identify $\operatorname{Br}(K)$ with $H^2(G_K, K^{\mathrm{sep}\times})$;
- prove that a module that is complete for a filtration with trivial layers has no cohomology, and apply this to the units of a local field;
- compute the cohomology of an unramified extension and the order of $H^2(G, L^\times)$ for a cyclic extension, with the Herbrand quotient;
- prove $\operatorname{Br}(K) \cong \mathbb{Q}/\mathbb{Z}$ for a local field, and use the rules for restriction and corestriction;
- compute the invariant of a cyclic algebra, of a quaternion algebra and of the algebras over $\mathbb{R}$;
- list the central division algebras over a local field by their invariants, and use that the period equals the index.

## Prerequisites

From T5 you need local fields and their units (@def:lcmp-local-field, @prop:lcmp-units), the extensions of the absolute value and the numbers $e$ and $f$ (@cor:lext-unique, @thm:lext-ef), and the unramified extensions and their norms (@cor:lunr-each-degree, @cor:lunr-galois, @prop:lunr-norm-units). You also need the roots of the units near $1$ (@prop:lhen-powers), the Hilbert symbol and the quaternion algebras (@def:lqfm-symbol, @thm:lqfm-quaternion), and the solvability of the Galois group of a local field (@cor:lrmg-solvable).

From A10 you need the cohomology of profinite groups (@def:grco-discrete, @thm:grco-profinite), Hilbert's theorem 90 (@thm:grco-hilbert-90), and the crossed products with the Brauer group (@def:grco-crossed-product, @thm:grco-brauer, @cor:grco-cyclic-algebra, @lem:grco-splitting). From A6 you need central simple algebras (@thm:artw-wedderburn, @thm:csa-tensor, @thm:csa-double-centralizer, @prop:csa-subfield-splits). From A5 you need infinite Galois theory (@def:igal-krull, @thm:igal-fundamental).

From Chapter 1 you need the Tate groups and their long exact sequence (@thm:tcoh-long-exact), the periodicity of cyclic groups (@thm:tcoh-periodic) and the Herbrand quotient (@prop:tcoh-herbrand-exact, @prop:tcoh-herbrand-finite). You also need the additive group of a Galois extension (@cor:tcoh-additive) and the test for cohomologically trivial modules (@thm:tcoh-vanishing). From Chapter 2 you need the definition of a class formation (@def:clfm-formation) and the isomorphism $\delta \colon \operatorname{Hom}_c(G, \mathbb{Q}/\mathbb{Z}) \to H^2(G, \mathbb{Z})$ of a profinite group (@eq:clfm-delta-characters).

In this chapter a local field is a field $K$ that is complete for a discrete valuation with a finite residue field (@def:lcmp-local-field). It may have characteristic $0$ or $p$. We write $v$ for its valuation with $v(K^\times) = \mathbb{Z}$, $\pi$ for a uniformizer, $\mathcal{O}_K$ for its ring of integers, $k$ for its residue field with $q$ elements, and $U_K^{(i)}$ for its unit groups. We fix a separable closure $K^{\mathrm{sep}}$, and all finite extensions of $K$ lie in it. $K_n$ is the unramified extension of degree $n$, and $\operatorname{Frob}$ is its arithmetic Frobenius, with $\operatorname{Frob}(x) \equiv x^q$ modulo the maximal ideal. We write the elements of $\mathbb{Q}/\mathbb{Z}$ as fractions, and when we need one number we take it in $[0, 1)$. The fields $\mathbb{R}$ and $\mathbb{C}$ appear only in Section 6 and in a few exercises.
