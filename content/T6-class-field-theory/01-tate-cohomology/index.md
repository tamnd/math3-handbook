---
title: Tate cohomology
---

Let a finite group $G$ act on an abelian group $M$. The sum $N_G = \sum_{g \in G} g$ maps $M$ into the fixed points $M^G$, and it kills every element $gm - m$. So it gives a map from the coinvariants $M_G$ to the invariants $M^G$. Homology ends on the left with $M_G$, and cohomology starts on the right with $M^G$. In this chapter we join the two sequences at this map, and we get one sequence of groups $\widehat{H}^q(G, M)$ for all $q \in \mathbb{Z}$. @fig:tcoh-complete shows the resolution that does the join.

::: figure fig:tcoh-complete {fig=t6-tcoh-complete width=0.95}
The complete resolution of $\mathbb{Z}$ over $\mathbb{Z}[G]$. On the right is a free resolution $P$, and on the left is its dual $P^*$. The augmentation $\varepsilon$ and its dual $\varepsilon^*$ join them through $\mathbb{Z}$. After we apply $\operatorname{Hom}_G(-, M)$, the map in the middle becomes the norm $N_G$, with the kernel and the cokernel that give $\widehat{H}^{-1}$ and $\widehat{H}^0$.
:::

The new groups agree with the old ones in the degrees $q \geq 1$ and $q \leq -2$, but they have two new properties. First, a short exact sequence of modules gives one long exact sequence that is infinite in both directions. Second, a module of the form $\mathbb{Z}[G] \otimes A$ has no Tate cohomology at all, in any degree. With these two facts we move between degrees: each statement in one degree gives a statement in all degrees.

Class field theory needs exactly this. The additive group of a Galois extension is such a module, by the normal basis theorem. For a cyclic group the groups repeat with period $2$, and a single number, the Herbrand quotient, compares the two groups that remain. The chapter ends with a test that lets you prove $\widehat{H}^q = 0$ for all $q$ from two groups, $H^1$ and $H^2$. Chapter 2 uses this test for the theorem of Tate on cup products.

## Goals

After this chapter you can:

- compute $\widehat{H}^0$ and $\widehat{H}^{-1}$ from the norm map, and use the exact sequence that joins them;
- build a complete resolution, and find $\widehat{H}^q(G, M)$ in each degree from it or by a program;
- shift the degree with the modules $I_G$ and $J_G$, and use that induced modules have no Tate cohomology;
- compute restriction, corestriction and the transfer in low degrees with coset representatives;
- use the periodicity of a cyclic group and the Herbrand quotient to find the order of a cohomology group;
- decide that a module is cohomologically trivial from its groups $H^1$ and $H^2$.

## Prerequisites

You need the cohomology and homology of groups from A10. This means the definitions with a resolution (@def:grco-cohomology, @def:grco-homology, @eq:grco-resolution), the bar resolution (@thm:grco-bar), and the first homology group (@prop:grco-h1-homology). It also means restriction, corestriction and Shapiro's lemma (@thm:grco-shapiro, @thm:grco-cor-res), and the cyclic groups (@thm:grco-cyclic). From the earlier chapters of A10 you need the long exact sequence (@thm:lexh-long-exact, @prop:lexh-natural), the snake lemma (@thm:chcx-snake) and the comparison theorem (@thm:resl-comparison). Section 5 uses the inflation and restriction sequence (@cor:grss-inflation-restriction). From A5 you need Dedekind's lemma on characters (@thm:ftgt-dedekind), and from A3 the Sylow subgroups (@thm:syl-first) and the series of a $p$-group (@prop:jh-p-group-series).

In this chapter $G$ is a finite group, and a $G$-module is a left module over the group ring $\mathbb{Z}[G]$. We keep the conventions of A10. For a complex $P$ of $G$-modules, $P \otimes_G M$ uses the right action $pg = g^{-1}p$, and the differential of $\operatorname{Hom}_G(P, M)$ is $f \mapsto f d$, without a sign. The letter $\delta$ is always a connecting map of these complexes. We write $\varepsilon\colon \mathbb{Z}[G] \to \mathbb{Z}$ for the augmentation, $I_G$ for its kernel, $M^G$ for the invariants and $M_G = M/I_GM$ for the coinvariants. A subgroup is always written $H$, and $[G : H]$ is its index. The letter $h$ is an element of $H$, except in Section 7, where $h(M)$ is the Herbrand quotient.
