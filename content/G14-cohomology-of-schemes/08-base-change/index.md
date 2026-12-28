---
title: Cohomology and base change, semicontinuity
---

Two lines in $\mathbb{P}^3$ that do not meet have two independent global functions: $1$ on one line and $0$ on the other one, or the other way round. Now move one line until it meets the other one (@fig:cohb-skew). Two lines with a common point form a connected curve, and on it only the constants are global functions. Where has the second function gone?

::: figure fig:cohb-skew {fig=g14-cohb-skew width=0.95}
Two skew lines come together as a parameter $t$ goes from $1$ to $0$. At $t = 0$ they cross, and the limit has an embedded point with a tangent vector out of the plane. The scheme below consists of two lines over the $t$-axis, which cross over $t = 0$. It has one point for each connected component of a fibre.
:::

If the family is flat, then it has not gone. The limit has a nilpotent function at the common point, and this function remembers in which direction the lines came together. For flat families there is a theorem behind this: $h^0(\mathcal{O}) - h^1(\mathcal{O})$ is the same for all members, and at a special member $h^0$ can only be larger.

In this chapter a scheme or a sheaf varies with a parameter $y \in Y$. The members are the fibres of a proper morphism $f : X \to Y$. We compare the cohomology of a single fibre with the sheaves $R^if_\ast\mathcal{F}$, which belong to the whole family. The main tool is a finite complex of projective modules over the ring of the base. It computes the cohomology of all fibres at once and turns every question into one about ranks of matrices.

The second half has the applications. Line bundles in a family that are trivial on each fibre come from the base. The groups $H^1(X, \mathcal{O}_X)$, $H^1(X, \mathcal{T}_X)$ and $H^0(Z, \mathcal{N}_{Z/X})$ count the directions in which a line bundle, a smooth scheme and a closed subscheme can vary. At the end we look at a fibre together with all its infinitesimal neighbourhoods. This gives connected fibres, the structure of proper morphisms with finite fibres, and Zariski's main theorem.

## Goals

After this chapter you can:

- replace the Čech complex of a flat family by a finite complex of projective modules, and compute the cohomology of all fibres from it;
- decide where $h^i$ jumps, and prove that direct images are locally free if it does not jump;
- test at one point of the base if $R^if_\ast\mathcal{F}$ commutes with base change;
- find the line bundles on $\mathbb{P}(\mathcal{E})$ and on products with $\mathbb{P}^n$;
- compute first-order deformations of line bundles, of smooth schemes and of closed subschemes;
- use the theorem on formal functions, prove that fibres are connected, and factor a proper morphism through a finite one.

## Prerequisites

From Chapter 1 you need extensions as classes in $H^1$ (@prop:shfc-ext-one), line bundles as classes in $H^1$ (@cor:shfc-picard), direct limits (@thm:shfc-colimit) and the vanishing above the dimension (@thm:shfc-vanishing). From Chapter 2 you need affine schemes and the Čech complex (@thm:cech-affine, @cor:cech-reduced, @cor:cech-affine-morphism, @thm:cech-compare). You also need direct images (@thm:cech-direct-image, @prop:cech-projection), base change (@eq:cech-base-change, @thm:cech-flat-base-change) and the double covers of @ex:cech-double-cover. A solution uses @thm:cech-kunneth.

From Chapter 3 you need the cohomology of $\mathcal{O}(m)$ on $\mathbb{P}^n$ and on projective bundles (@thm:cpsp-cohomology, @thm:cpsp-projective-bundle), hypersurfaces and complete intersections (@prop:cpsp-hypersurface, @thm:cpsp-intersection) and bundles on the line (@thm:cpsp-splitting). From Chapter 4 you need Serre's theorems (@thm:sfin-serre, @thm:sfin-gamma-star) and the finiteness of direct images (@thm:sfin-proper, @cor:sfin-functions). Three remarks point to Chapters 5 and 6 (@cor:sdua-smooth, @lem:sdua-conormal, @thm:rrcv-riemann-roch). No proof uses them.

From G13 you need flat morphisms (@def:flm-flat, @prop:flm-affine, @lem:flm-slicing, @thm:flm-smooth) with two examples (@ex:flm-lines, @ex:flm-cubic). We prove the statement @thm:flm-hilbert. For quasi-coherent sheaves you need @prop:qcoh-tilde-rules, @thm:qcoh-affine, @prop:qcoh-nakayama, @thm:qcoh-constant-rank and @thm:qcoh-relative-spec. For differentials you need @prop:smo-sheaf-rules, @prop:smo-locally-free, @thm:smo-euler, @thm:smo-lifting, @lem:smo-lifts, @cor:smo-hypersurface, @thm:smo-regular and @thm:smo-adjunction. For proper and finite morphisms you need @prop:vlc-affine-intersection, @prop:vlc-constants, @prop:vlc-proper-rules, @prop:mph-finite-closed, @prop:mph-closed-points, @prop:fpr-image and @def:fpr-geometrically. You also need the blow-up of a point (@prop:prj-blow-up-pieces), line bundles on $\mathbb{P}^n$ (@cor:lbd-pic-pn) and two functors (@def:fop-tangent, @def:fop-hilbert). We compare with @thm:mph-zariski and @thm:vlc-nagata.

From A6 and A7 you need Nakayama's lemma (@thm:jrad-nakayama), projective modules (@prop:flt-projective), regular local rings (@thm:rlr-domain) and completions (@prop:acmp-rees-noetherian, @lem:acmp-stable-finite, @prop:acmp-same-topology, @lem:acmp-compare, @prop:acmp-local, @cor:acmp-embeds). From A10 you need the mapping cone (@def:lexh-cone, @cor:lexh-cone-qis), the five lemma (@thm:chcx-five) and flatness by $\operatorname{Tor}$ (@thm:exto-flat). The example of a cubic uses a result on curves from G7 (@cor:cdiv-one-pole).
