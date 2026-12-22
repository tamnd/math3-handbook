---
title: Lie algebra and Hochschild cohomology
---

A small change of a product can change an algebra at once (@fig:lieh-opening). For other algebras no small change matters. A cohomology group tells the cases apart.

::: figure fig:lieh-opening {fig=a10-lieh-opening width=0.9}
The zeros of $x^2 - t$ for $t = 0$, a double point, and for some $t > 0$, two points. The algebra $\mathbb{C}[x]/(x^2 - t)$ is $\mathbb{C} \times \mathbb{C}$ for each $t \neq 0$.
:::

This chapter studies $\operatorname{Ext}$ for Lie algebras and for associative algebras. In low degrees both theories count invariants, derivations and extensions. When the second group is $0$, the radical splits off.

## Goals

After this chapter you can:

- compute the cohomology of a Lie algebra from the Chevalley-Eilenberg complex;
- read $H^1$ as derivations and $H^2$ as abelian extensions;
- prove Whitehead's lemmas for $\mathfrak{sl}_2$, and get complete reducibility from them;
- compute Hochschild cohomology from the bar complex or from a smaller resolution;
- classify first order deformations by $HH^2$, and find the obstruction in $HH^3$;
- compute the Hochschild homology of a polynomial ring as differential forms.

## Prerequisites

You need the long exact sequence (@thm:lexh-long-exact), the comparison of resolutions (@thm:resl-comparison), $\operatorname{Ext}$ and $\operatorname{Tor}$ (@def:exto-ext, @def:exto-tor), and the [[koszul-complex|Koszul complex]] of a regular sequence (@thm:exto-koszul-regular). From A2 we use the tensor and exterior algebras (@def:talg-tensor-algebra, @thm:talg-exterior-basis), and from A6 semisimple rings and the radical (@cor:artw-closed, @thm:jrad-artinian-nilpotent). The last section is for readers of A9.
