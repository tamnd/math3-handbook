---
title: Injective and flat modules, and localization
---

Chapter 3 studied the projective modules $P$, for which $\operatorname{Hom}_R(P, -)$ is exact. Chapters 5 and 6 showed that $\operatorname{Hom}_R(-, N)$ and $- \otimes_R N$ lose exactness at one end. This chapter studies the modules that keep it. A module $E$ is injective when $\operatorname{Hom}_R(-, E)$ is exact, and a module $N$ is flat when $- \otimes_R N$ is exact. Over $\mathbb{Z}$, the group $\mathbb{Q}$ is injective and flat, $\mathbb{Z}$ is flat and not injective, $\mathbb{Q}/\mathbb{Z}$ is injective and not flat, and $\mathbb{Z}/6$ is neither. A test of Baer reduces injectivity to maps from ideals. Over $\mathbb{Z}$ it says that a group is injective exactly when each of its elements can be divided by each $n \geq 1$. The localizations $S^{-1}R$ are flat, and localization lets us study a module one prime at a time. @fig:injf-opening shows the property that defines injective modules.

::: figure fig:injf-opening {fig=a6-injf-opening width=0.95}
Extending maps into a module. (a) $E$ is injective when, for each injective map $i: A \to B$, each map $f: A \to E$ extends to a map $g: B \to E$ with $gi = f$. (b) The inclusion $2\mathbb{Z} \subset \mathbb{Z}$ and the map $f$ with $f(2) = 1$. Into $\mathbb{Q}$, $f$ extends by $g(1) = 1/2$. Into $\mathbb{Z}$ it does not extend, since no integer $g(1)$ has $2g(1) = 1$.
:::

## Goals

After this chapter you can:

- decide whether a module is injective, with the extension property, Baer's criterion and, over a principal ideal domain, divisibility;
- compute in $\mathbb{Q}/\mathbb{Z}$ and in the Prüfer groups $\mathbb{Z}(p^\infty)$, and put each module inside an injective module;
- decide whether a module is flat, and use that over a principal ideal domain flat means torsion-free;
- build the localization $S^{-1}M$, compute the localizations of a finite abelian group, and identify $S^{-1}M$ with $S^{-1}R \otimes_R M$;
- show that a module is zero, or that a map is injective or surjective, by a check at each maximal ideal.

## Prerequisites

From Chapter 6 you need left exactness of Hom and the tensor-Hom adjunction (@thm:hadj-left-exact, @thm:hadj-adjunction). From Chapter 5 you need the [[tensor-product-modules|tensor product of modules]] and its rules (@def:tnsm-tensor-product, @thm:tnsm-universal, @prop:tnsm-unit, @prop:tnsm-direct-sums, @thm:tnsm-right-exact). From Chapter 3 you need [[projective-module|projective modules]] (@def:proj-projective, @thm:proj-equivalent), and from Chapter 2 [[short-exact-sequence|short exact sequences]] (@ex:exsq-two). From A4 you need [[multiplicative-set|multiplicative sets]] and [[ring-of-fractions|rings of fractions]] (@def:idom-multiplicative-set, @def:idom-ring-of-fractions, @prop:idom-local), [[torsion-element|torsion elements]] (@def:modh-torsion), [[maximal-ideal|maximal ideals]] (@prop:rquo-maximal-exists), direct summands (@prop:modh-summand), and @prop:snf-crt-split and @cor:snf-torsion-free. From A2 you need [[zorns-lemma|Zorn's lemma]] (@thm:fld-zorn).
