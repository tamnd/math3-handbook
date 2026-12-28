---
title: "Serre duality"
---

Let $k$ be a field, and let $C$ be a plane curve of degree $4$ over $k$. For each integer $m$ we compute the dimensions of $H^0(C, \mathcal{O}_C(m))$ and of $H^1(C, \mathcal{O}_C(m))$. We write these numbers in two rows (@fig:sdua-quartic). The second row is the first row, read from the right. Why?

::: figure fig:sdua-quartic {fig=g14-sdua-quartic width=0.95}
The numbers $h^0(\mathcal{O}_C(m))$ and $h^1(\mathcal{O}_C(m))$ of a plane curve of degree $4$. A half turn about the centre, which lies between $m = 0$ and $m = 1$, exchanges the rows.
:::

If $C$ is smooth, its canonical sheaf is $\mathcal{O}_C(1)$. So the picture says that $H^1(\mathcal{O}_C(m))$ has the dimension of $H^0(\omega_C \otimes \mathcal{O}_C(-m))$. This is no accident of dimensions. The two spaces are dual to each other, by a pairing that ends in one map $H^1(C, \omega_C) \to k$, the trace. And the curve $C$ need not be smooth. For four lines, or for one line that counts four times, the numbers are the same, although no canonical sheaf of differentials is there.

In this chapter we find what replaces the canonical sheaf. For a projective scheme $X$ of dimension $n$ we ask for a coherent sheaf $\omega^\circ_X$ such that $H^n(X, \mathcal{F})$ is dual to $\operatorname{Hom}(\mathcal{F}, \omega^\circ_X)$ for each coherent sheaf $\mathcal{F}$. Such a sheaf always exists. It rules the top degree. In the lower degrees the duality can fail. It holds in all degrees exactly when all components of $X$ have the dimension $n$ and the local rings of $X$ satisfy an algebraic condition, the condition of Cohen and Macaulay.

First we build the tool that the lower degrees need, the groups $\operatorname{Ext}^i(\mathcal{F}, \mathcal{G})$ and the sheaves $\mathcal{E}xt^i(\mathcal{F}, \mathcal{G})$. Then we prove duality for $\mathbb{P}^n$, and carry it to a closed subscheme $X \subseteq \mathbb{P}^N$. After that we compute $\omega^\circ_X$: for smooth schemes it is the canonical sheaf, and for complete intersections it is a twist of $\mathcal{O}_X$. For curves we find the trace map again, as a sum of residues.

## Goals

After this chapter you can:

- compute $\operatorname{Ext}$ groups of coherent sheaves from local $\operatorname{Ext}$ modules and from resolutions;
- state and prove duality on $\mathbb{P}^n_k$ for all coherent sheaves;
- construct the dualizing sheaf of a projective scheme from an embedding, and prove that it does not depend on the embedding;
- decide with regular sequences or with $\operatorname{Ext}$ if a ring is Cohen-Macaulay;
- prove that duality holds in all degrees exactly if $X$ is Cohen-Macaulay with all components of the same dimension, and deduce that ample divisors are connected;
- find the dualizing sheaf of a complete intersection, of a smooth scheme and of a singular curve;
- prove the residue theorem for curves in every characteristic, and use it to describe $H^1$ by principal parts.

## Prerequisites

From Chapter 1 you need enough injective sheaves of modules (@thm:shfc-injectives), the extension by zero (@prop:shfc-extension-zero, @eq:shfc-open-closed) and extensions of sheaves (@prop:shfc-ext-one). You also need the cohomology of a sheaf on a closed subset (@eq:shfc-closed) and the vanishing above the dimension (@thm:shfc-vanishing).

From Chapter 2 you need affine schemes (@thm:cech-affine), covers by few affine sets (@cor:cech-bound), affine morphisms (@cor:cech-affine-morphism) and products (@thm:cech-kunneth). One solution uses the projection formula (@prop:cech-projection).

From Chapter 3 you need the cohomology of $\mathcal{O}(m)$ (@thm:cpsp-cohomology), the trace and the pairing on $\mathbb{P}^n$ (@prop:cpsp-trace, @thm:cpsp-pairing, @cor:cpsp-duality) and the Hodge numbers of $\mathbb{P}^n$ (@thm:cpsp-bott). An example comes back to the twisted cubic (@ex:cpsp-twisted-cubic). The solutions also use the numbers of $\mathbb{P}^n$ (@cor:cpsp-numbers), complete intersections (@prop:cpsp-hypersurface, @thm:cpsp-intersection) and the splitting of bundles on $\mathbb{P}^1$ (@thm:cpsp-splitting).

From Chapter 4 you need the theorems of Serre (@thm:sfin-serre) and the global functions (@cor:sfin-functions). The solutions also use @prop:sfin-ample-finite, @eq:sfin-gap and the curve $C_4$ of Section 4.1.

From G13 you need coherent sheaves on affine and on projective schemes (@prop:qcoh-tilde-rules, @thm:qcoh-serre, @cor:qcoh-graded-presentation) and closed points (@prop:mph-closed-points). You also need ample sheaves (@thm:lbd-ample) and associated points (@lem:lbd-associated). For differentials you need @prop:smo-sheaf-rules, @prop:smo-locally-free, @thm:smo-regular, @lem:smo-det, @cor:smo-hypersurface and @prop:smo-fields, and in the solutions @prop:smo-permanence and @exr:smo-products. Curves also need @thm:vlc-proper, @thm:vlc-extend and @prop:vlc-image, and connected schemes need @prop:lrs-idempotents.

From A10 you need derived functors (@thm:drvf-universal, @thm:drvf-flasque, @prop:drvf-closed), resolutions (@thm:resl-comparison, @thm:resl-horseshoe) and $\operatorname{Ext}$ of modules (@def:exto-ext, @thm:exto-ext-balance, @thm:exto-extensions). You also need the Koszul complex (@eq:exto-koszul-d, @thm:exto-koszul-regular), the spectral sequence of Grothendieck (@thm:grss-grothendieck) and the five lemma (@thm:chcx-five).

From A7 you need associated primes (@prop:pdec-ass-nonempty, @prop:pdec-ass-finite, @thm:pdec-zero-divisors), prime avoidance (@prop:kpit-avoidance) and dimension (@prop:nlst-catenary, @prop:hsam-hypersurface, @prop:hsam-parameters-exist). You also need regular local rings (@thm:rlr-domain, @prop:rlr-quotient, @prop:rlr-polynomial, @prop:rlr-polynomial-local) and, for curves, completions (@prop:acmp-tensor) and integral closure (@prop:dede-closure). From A6 you need the lemma of Nakayama (@thm:jrad-nakayama) and determinants (@prop:talg-det-top).

Section 5.8 compares its results with the repartitions, the residues and the theorem of Riemann and Roch in G7 (@def:cdiv-repartition, @prop:cdiv-residues, @thm:cdiv-riemann-roch). You can read it without them.
