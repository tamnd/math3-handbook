---
title: The Baire category theorem and nowhere differentiable functions
---

In 1872 Weierstrass showed the Berlin Academy a continuous function with no derivative at any point. @fig:baire-opening shows his function near its largest value, in three windows, each a third as wide and half as high as the one before. The three pictures look alike, and each has corners at every scale. Such functions seemed strange at the time. This chapter shows that they are the rule. In the complete space $C[0, 1]$, the functions with a derivative at some point form a small set.

::: figure fig:baire-opening {fig=n3-baire-opening width=1}
Weierstrass's function $W(x) = \sum_{k \ge 0} 2^{-k} \cos(3^k \pi x)$ near its largest value $W(0) = 2$. (a) The window $|x| \le \tfrac13$. (b) The dashed box of (a), a third as wide and half as high. (c) The dashed box of (b). Since $W(x) = \cos \pi x + \tfrac12 W(3x)$, each window holds a smaller copy of the one before, and the graph has corners at every scale.
:::

The word small needs a meaning. A set is nowhere dense when each ball contains a smaller ball that misses it, and meagre when it is a countable union of nowhere dense sets. The theorem of Baire says that a complete metric space is not meagre: a countable intersection of dense open sets is dense. The proof uses the nested closed balls of Chapter 3.

The theorem has many uses, and the chapter gives the first ones. A complete space without isolated points is uncountable. The rationals are not a countable intersection of open sets, so no function is continuous exactly at the rationals. The proof of Weierstrass for his function, and a sawtooth argument of Banach for the typical function, show that nowhere differentiable functions exist and are dense. A pointwise limit of continuous functions, such as a derivative, is continuous at most points. The last section proves the uniform boundedness principle of Banach and Steinhaus, and uses it to find a continuous function whose Fourier series diverges at a point.

## Goals

After this chapter you can:

- decide whether a set is nowhere dense, meagre or residual, and write sets as $G_\delta$ or $F_\sigma$ sets;
- prove the Baire category theorem with nested balls, and use its forms with dense open sets and with closed covers;
- show that a complete space without isolated points is uncountable, and that the rationals are not a $G_\delta$ set;
- prove that the points of continuity of a function form a $G_\delta$ set, and that a pointwise limit of continuous functions is continuous on a residual set;
- prove that Weierstrass's function has no derivative, and that the nowhere differentiable functions form a residual set of $C[0, 1]$;
- compute difference quotients of Weierstrass's and Takagi's functions at many scales with a program;
- prove the uniform boundedness principle, and use it for Fourier series.

## Prerequisites

From Chapter 2 you need the interior, the closure, dense sets and isolated points (@def:mtop-interior, @def:mtop-closure, @def:mtop-dense, @def:mtop-isolated-point). From Chapters 3 and 4 you need Cantor's intersection theorem, the completeness of $C[a, b]$ and the Cantor set (@thm:cmpl-cantor-intersection, @cor:cmpl-continuous-functions, @def:cpt-cantor-set). From Chapter 7 you need Banach spaces and bounded linear maps (@def:nsp-banach-space, @def:nsp-bounded-operator). From N1 you need Thomae's and Takagi's functions, the M-test and the Weierstrass approximation theorem (@prop:cont-thomae, @thm:fs-takagi-nowhere, @thm:weierstrass-m-test, @thm:weierstrass-approximation).
