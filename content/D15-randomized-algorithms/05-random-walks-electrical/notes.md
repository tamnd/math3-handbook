---
title: Notes
---

## History

Kirchhoff wrote down the laws of currents in 1847, and in the same paper he counted the spanning trees of a network by a determinant [@kirchhoff1847]. The link between walks and networks is the theme of the book of Doyle and Snell [@doylesnell1984]. Tetali expressed each hitting time by effective resistances [@tetali1991; @lyonsperes2016], and Chandra et al. used the commute-time identity for cover times [@chandraetal1996; @lyonsperes2016]. Matthews gave his bound in 1988 [@matthews1988; @levin2017], and Schöning presented his algorithm at FOCS in 1999 [@schoning1999]. Aldous and Broder published their algorithm for uniform spanning trees in 1990 and 1989 [@aldous1990; @broder1989], and Wilson presented his at STOC in 1996 [@wilson1996].

## The versions we read

- For [@lyonsperes2016] we read the online version of the book on the web page of Lyons. Its Section 4.1 has the stacks of @sec:rwg-wilson, and its Notes to Chapter 4 have the proof of @thm:rwg-aldous-broder that we follow, as Corollary 4.9. Its Corollary 2.21 has the identity of Chandra et al., and its Exercise 2.108 the formula of Tetali.
- For [@levin2017] we read the second edition. Its Chapter 11 and the Notes to it give the facts on cover times in @sec:rwg-known.
- For [@doylesnell1984] we read the arXiv version math/0001057.
- For [@schoning1999] we read the FOCS paper. It states the walk with $3n$ steps and the bases of @thm:rwg-schoening.
- For [@wilson1996] we read the STOC paper, which states the mean time as the mean commute time.
- For [@openai2026am] we read the preprint of 23 September 2026.
- For [@brightwellwinkler1990] and [@feige1995] we read only the abstracts.
- We did not obtain [@tetali1991], [@chandraetal1996], [@matthews1988], [@papadimitriou1991], [@aldous1990], [@broder1989] and [@aleliunas1979]. We cite them for what [@lyonsperes2016], [@levin2017] and [@schoning1999] say about them.

## Where it goes

Walks return in Chapter 9, where they draw samples, and in Chapter 11, which bounds how fast they forget their start. Chapter 8 repairs false clauses at random, as Schöning's walk does. D16 removes the coins from the walk for connectivity, and D22 studies the eigenvalues of graphs and expanders.

## Other books

The book [@levin2017] treats hitting, commute and cover times in Chapters 9 to 11, with the method of Matthews. [@lyonsperes2016] develops the networks of this chapter on infinite graphs, with uniform spanning forests.

Mathlib has the Laplacian of a simple graph as `SimpleGraph.lapMatrix`, walks in a graph as `SimpleGraph.Walk`, and stopping times as `MeasureTheory.IsStoppingTime`; we checked all three at the pinned version [@mathlib2026]. We did not find effective resistance, commute times or cover times in it. @exr:rwg-lean proves the step of @ex:rwg-path by `ring`.
