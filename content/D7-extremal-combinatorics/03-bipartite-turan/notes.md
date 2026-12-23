---
title: Notes
---

## History

P. Erdős met the first problem of this kind in 1938 [@erdos1938a]. He asked how many whole numbers up to $n$ one can choose such that all products of two of them are different, and for this he bounded the number of edges of a graph without $C_4$. K. Zarankiewicz asked his question about matrices in 1951. T. Kővári, V. T. Sós and P. Turán answered it with the bound of @sec:zara-matrix in 1954 [@kovari1954], and I. Reiman found the case of equality for $s = t = 2$ in 1958 [@reiman1958].

W. G. Brown found the right order for $K_{3,3}$ in 1966, from spheres in a space over a finite field [@brown1966]. Thirty years later J. Kollár, L. Rónyai and T. Szabó defined the norm graphs, which work for every $s$ [@kollar1996], and N. Alon, Rónyai and Szabó improved them in 1999 [@alonronyai1999].

J. A. Bondy and M. Simonovits published the bound for even cycles in 1974, and their paper has @lem:zara-ab-paths [@bondysimonovits1974]. The form of the proof in @sec:zara-even-cycles is close to that of J. Verstraëte [@verstraete2000]. C. T. Benson's graphs are from 1966 [@benson1966], and the construction of @sec:zara-wenger is from R. Wenger's paper of 1991 [@wenger1991].

## Where it goes

Graphs without $C_4$ return in Chapter 12. It counts all graphs of this kind on $n$ labeled vertices, and the largest one from @sec:zara-reiman gives the scale of the answer. The volume on combinatorial geometry (D23) treats unit distances and the related counts of points on lines. The volume on designs and finite geometry (D19) treats projective planes. The method of random polynomial equations of B. Bukh and D. Conlon joins the deletion method of D4 to algebraic geometry [@bukhconlon2018].

## Other books

The survey of Z. Füredi and M. Simonovits [@furedisimonovits2013] is the standard source for the whole subject, with many open problems and the history. Y. Zhao [@zhao2023, Chapter 1] proves the bound of Kővári, Sós and Turán, constructs graphs for $K_{2,2}$, $K_{3,3}$ and $K_{s,t}$, and treats even cycles, also with the points and lines of Wenger.

Mathlib defines the function `zarankiewicz` in the file `Zarankiewicz.lean` of `Mathlib/Combinatorics/SimpleGraph/Extremal` [@mathlib2026]. The definition speaks of bipartite graphs, and it forbids every copy of $K_{s,t}$. So for $s \ne t$ its value can be smaller than ours, as @pit:zara-order explains, and for $s = t$ the two functions are equal. The theorems `two_mul_extremalNumber_le_zarankiewicz_symm` and `zarankiewicz_le_extremalNumber` are the two parts of @prop:zara-graphs for that function. The version that we used has no bound of Kővári, Sós and Turán, no norm graph and no bound for even cycles. @exr:zara-lean proves the smallest interesting case of @thm:zara-reiman by hand.
