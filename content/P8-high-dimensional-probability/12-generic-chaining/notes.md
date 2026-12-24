---
title: Notes
---

## History

Xavier Fernique showed in 1975 that the entropy integral gives the right order for stationary Gaussian processes [@fernique1975]. In the same work he bounded general processes by an integral with a measure, the right side of @prop:gnc-measure. He asked whether each bounded Gaussian process has such a measure. Michel Talagrand gave the proof in 1987 [@talagrand1987]. In 1996 he used the name generic chaining in the title of a paper [@talagrand1996b]. In 2001 he replaced the measure by sequences of partitions [@talagrand2001].

The question about random signs was open for about 25 years. Witold Bednorz and Rafał Latała answered it in 2014 [@bednorzlatala2014]. Jinyoung Park and Huy Tuan Pham proved @thm:gnc-selector in a paper of 2024 [@parkpham2024b], and this theorem also was a conjecture of Talagrand.

The matrix deviation inequality is from a paper of Christopher Liaw, Abbas Mehrabian, Yaniv Plan and Roman Vershynin [@liaw2017]. An application outside this volume is the cover time of a graph: the mean time in which a random walk visits all vertices. Jian Ding, James Lee and Yuval Peres showed that a Gaussian process on the vertices determines it up to a constant factor, and their proof uses $\gamma_2$ [@dingleeperes2012].

## Where it goes

N46 and G42 study convex bodies in high dimension, and their random sections and projections are random matrices on a set. P15 uses the matrix deviation inequality for designs that are not Gaussian.

## Other books

Talagrand's book is the standard reference for the subject, and its Chapters 2 and 3 contain Sections 12.2 to 12.5 and most of Section 12.6 [@talagrand2021]. Vershynin's book states the majorizing measure theorem and shows many of its uses [@vershynin2018, Sections 8.5 to 9.2].

## Lean

Mathlib has Gaussian measures and covering numbers, but no $\gamma_2$, no Slepian inequality and no majorizing measure theorem [@mathlib2026]. @def:gnc-gamma needs only a distance, so it is planned as a new tie together with the counting facts of @exr:gnc-lean-sums.
