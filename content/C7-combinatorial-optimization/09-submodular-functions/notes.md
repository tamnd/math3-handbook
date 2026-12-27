---
title: Notes
---

## History

Edmonds studied polyhedra with submodular right sides in 1970. His paper has the greedy algorithm for them and the theorem on two functions; we cite the reprint of 2003 [@edmonds1970]. Wolfe published his method for the nearest point in a polytope in 1976, for polytopes in general [@wolfe1976]. Nemhauser, Wolsey and Fisher analyzed the greedy choice for a monotone function in 1978 [@nemhauserwolseyfisher1978].

Grötschel, Lovász and Schrijver showed in 1981 how the ellipsoid method finds a smallest set in polynomial time [@grotschellovaszschrijver1981]. Lovász wrote about submodular functions and convexity in a survey of 1983 [@lovasz1983]. The extension that now has his name is in it. The discrete separation theorem goes back to a paper of Frank from 1982 [@frank1982]. In 1985 Cunningham published a paper on submodular function minimization [@cunningham1985]. Schrijver's algorithm and the one of Iwata, Fleischer and Fujishige appeared in 2000 and 2001 [@schrijver2000; @iwatafleischerfujishige2001]. Queyranne's algorithm for symmetric functions is from 1998 [@queyranne1998].

## Where it goes

How many questions does the smallest value need? For integer values of size at most $M$, there is an algorithm with about $n M^3 \log n$ questions [@chakrabarty2017]. In the other direction, each deterministic algorithm needs at least a constant times $n \log n$ questions [@chakrabartygraur2022]. On December 27, 2026 we found no larger lower bound for one question at a time.

C34 studies goods with submodular values: a buyer gives less for one more thing if she has more already. D13 looks at matroids for their own sake. In statistics and machine learning, coverage and entropy help to choose a few good places for measurements, and [@bach2013] shows more uses of this kind.

## Other books

[@schrijver2003, Chapters 44 to 49] covers submodular functions, their minimization and two functions. Chapter 60 there has submodular functions on directed graphs. The book [@fujishige2005] is about the whole subject, with many facts on the base polytope and its nearest point. For the ellipsoid method see [@grotschellovaszschrijver1988, Chapter 10]. [@bach2013] starts from convex analysis and compares algorithms for the minimization.

Mathlib has no general definition of a submodular function on sets, as far as we found [@mathlib2026]. It has the equation for the sizes of two sets as `Finset.card_union_add_card_inter`, and the submodular inequality for the rank of a matroid as `Matroid.eRk_inter_add_eRk_union_le`.
