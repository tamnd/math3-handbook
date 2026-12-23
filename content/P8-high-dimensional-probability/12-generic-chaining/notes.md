---
title: Notes
---

## History

Xavier Fernique showed in 1975 that the entropy integral gives the right order for stationary Gaussian processes [@fernique1975]. In the same work he bounded general processes by an integral with a measure, the right side of @prop:gnc-measure. He asked whether each bounded Gaussian process has such a measure. Michel Talagrand gave the proof in 1987 [@talagrand1987]. In 1996 he replaced the measure by partitions and called the method generic chaining [@talagrand1996b].

The question about random signs was open for about twenty years. Witold Bednorz and Rafał Latała answered it in 2014 [@bednorzlatala2014]. Jinyoung Park and Huy Tuan Pham proved @thm:gnc-selector in 2024 [@parkpham2024b], and this theorem also was a conjecture of Talagrand.

The matrix deviation inequality is from a paper of Christopher Liaw, Abbas Mehrabian, Yaniv Plan and Roman Vershynin [@liaw2017]. An application outside this volume is the cover time of a graph: the mean time in which a random walk visits all vertices. Jian Ding, James Lee and Yuval Peres showed that a Gaussian process on the vertices determines it up to a constant factor, and their proof uses $\gamma_2$ [@dingleeperes2012].

## Where it goes

N46 studies convex bodies in high dimension, and there $\gamma_2$ measures how large a random section or projection is. G42 treats convex bodies with the tools of concentration from Chapters 3 and 5. Both need the comparison theorem of this chapter. P15 uses the matrix deviation inequality for designs that are not Gaussian.

## Other books

Talagrand's book is the standard reference for the subject, and its Chapters 2 and 3 contain Sections 12.2 to 12.6 [@talagrand2021]. Vershynin's book states the majorizing measure theorem and shows many of its uses [@vershynin2018, Sections 8.5 to 9.2]. Our proof of the lower bound follows the partition scheme of Talagrand with a simpler count along a branch, and it gives up good constants for this.

## Lean

Mathlib has Gaussian measures and covering numbers, but no $\gamma_2$, no Slepian inequality and no majorizing measure theorem [@mathlib2026]. @def:gnc-gamma needs only a distance, so it is planned as a new tie together with the counting facts of @exr:gnc-lean-sums. @thm:gnc-partition also has no probability in it, and it would be a good next goal.
