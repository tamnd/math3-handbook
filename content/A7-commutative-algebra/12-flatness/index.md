---
title: Flatness
---

A ring map $A \to B$ gives a family of rings, the fibres $B \otimes_A k(\mathfrak{p})$, one for each prime $\mathfrak{p}$ of $A$. The curves $xy = t$ form such a family over the $t$-line. For $t \ne 0$ the curve is a hyperbola, and at $t = 0$ it is a pair of lines, still a curve (@fig:flt-opening). In the blow-up of the plane at the origin the fibres are points, until one of them is a whole line. The figure shows one chart, with empty fibres over $(0, b)$ for $b \neq 0$. What condition on $A \to B$ allows the first family and forbids the second?

::: figure fig:flt-opening {fig=a7-flt-opening width=0.95}
Left: the curves $xy = t$ for $t = -1$ (dashed), $t = 0$ (thick) and $t = 1$ (thin). Every member is a curve. Right: the $(x, u)$-plane with the map $(x, u) \mapsto (x, xu)$. The thick line $x = 0$ is the fibre over the origin, and the fibre over $(1, 1)$ is the single dot.
:::

The condition is that $B$ is a flat $A$-module: tensoring with $B$ keeps injective maps injective. This chapter tests flatness by ideals and by linear equations, and shows that a finitely presented module is flat exactly when it is locally free. It then turns to ring maps. A flat map has going down, and the dimensions of base, fibre and total space add up, which settles the case of equality that Chapter 7 left open.

## Goals

After this chapter you can:

- test a module for flatness with the ideals of the ring, and with the linear relations of the module;
- decide when a finitely presented module is flat, by local freeness and by its Fitting ideals;
- tell flat maps from faithfully flat maps, and prove that a flat local homomorphism is surjective on spectra;
- prove going down for flat maps, and compute dimensions with $\dim B = \dim A + \dim B/\mathfrak{m}B$;
- show that the completion of a Noetherian ring is flat over it;
- decide flatness over a principal ideal domain by torsion, and check it on families of curves.

## Prerequisites

From A6 you need the [[tensor-product-modules|tensor product]] and its right exactness (Chapter 5), and [[flat-module|flat modules]], [[injective-module|injective modules]] and [[character-module|character modules]] (Chapter 7). You also need [[projective-module|projective modules]] (Chapter 3), [[fitting-ideal|Fitting ideals]] (Chapter 8) and Nakayama's lemma (Chapter 12). @exr:flt-local-criterion uses modules of finite length (Chapter 9). From A4 you need torsion-free modules and the Smith normal form (Chapter 9). From this book you need the [[prime-spectrum|spectrum]] (Chapter 1), and the [[ring-localization|localization]], [[local-property|local properties]] and [[ring-map-fibre|fibres]] (Chapter 2). The later sections use [[going-down|going down]] (Chapter 5), the inequality for fibres (Chapter 7) and the [[adic-completion|completion]] (Chapter 8). One example uses the [[hilbert-polynomial|Hilbert polynomial]] (Chapter 9), and one proof uses Dedekind domains (Chapter 10).
