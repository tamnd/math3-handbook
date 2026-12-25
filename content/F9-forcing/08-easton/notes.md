---
title: Notes
---

## History

In 1905 Julius König proved that the sum of an increasing sequence $\kappa_0 < \kappa_1 < \kappa_2 < \dots$ of nonzero cardinals, one for each natural number, is less than their product [@konig1905]. The general inequality has his name today, and the law of cofinality follows from it. The recursion formula for powers with a successor as the base is in a paper of Felix Hausdorff from 1904 [@hausdorff1904].

After Cohen's work Robert Solovay studied which cardinals $2^{\aleph_0}$ can be [@solovay1965]. He also gave values to finitely many of the powers $2^{\aleph_n}$ at the same time [@kanamori2008]. William Easton then took all regular cardinals at the same time. His thesis of 1964 at Princeton was published in 1970 [@easton1970]. The product with its special supports and the lemma of Section 8.4 come from this work.

Easton's theorem left the singular cardinals open. Jack Silver published his theorem in the proceedings of the congress in Vancouver of 1974 [@silver1975]. James Baumgartner and Karel Prikry found the elementary proof that we use, and it appeared in 1976 [@baumgartnerprikry1976]. Menachem Magidor started from large cardinals and showed in two papers of 1977 that SCH can fail at $\aleph_\omega$, and that $\aleph_\omega$ can be the first cardinal at which GCH fails [@magidor1977; @magidor1977a]. Saharon Shelah developed the theory of possible cofinalities, and his book of 1994 contains the bound $\aleph_{\omega_4}$ [@shelah1994].

## Where it goes

Sections 9.5 and 9.6 force with a sequence of posets, where each poset can depend on the filters before. The bad order of Section 8.3 is a sequence of this kind with two steps. Section 10.8 speaks about the large cardinals behind a failure of SCH. Stationary sets and Fodor's lemma come back in Chapter 10 for measurable cardinals.

## Other books

[@kunen2011, Chapter V] has Easton's theorem for a set of cardinals, with the lemma and the product. [@jech2003, Chapter 15] has the theorem for a class. Chapter 5 of the same book computes powers under SCH, and Chapter 8 has Silver's theorem.

Mathlib has König's inequality as `Cardinal.sum_lt_prod` and the law of cofinality as `Cardinal.lt_cof_ord_power` [@mathlib2026]. It has no forcing, so the theorem of Easton is not there.
