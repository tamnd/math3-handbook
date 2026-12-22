---
title: Notes
---

## History

The bound of @thm:dsc-random follows from the tail bound of W. Hoeffding [@hoeffding1963]. K. F. Roth proved in 1964 that every coloring of $[n]$ has a progression with a sum of order $n^{1/4}$ at least [@roth1964]. J. Beck showed in 1981 that this order is nearly sharp, and for this he introduced the method of partial colorings. In the same year Beck and T. Fiala proved @thm:dsc-beck-fiala with the floating coloring and stated their conjecture [@beckfiala1981].

J. Spencer proved in 1985 that $n$ sets on $n$ points have discrepancy at most $6 \sqrt{n}$, in a paper with the title "Six standard deviations suffice" [@spencer1985]. E. D. Gluskin found another proof with the geometry of convex bodies a few years later. L. Lovász, J. Spencer and K. Vesztergombi defined the hereditary and linear discrepancy and proved @thm:dsc-lindisc in 1986 [@lovaszspencervesztergombi1986]. J. Matoušek and J. Spencer showed in 1996 that the discrepancy of the progressions in $[n]$ is of order $n^{1/4}$ [@matousekspencer1996]. W. Banaszczyk proved in 1998 the bound $O(\sqrt{t \log n})$ for systems in which each point lies in at most $t$ sets [@banaszczyk1998].

For 25 years the proofs of Spencer's theorem gave no efficient algorithm. N. Bansal gave the first one in 2010 [@bansal2010]. S. Lovett and R. Meka found the edge walk of @sec:dsc-algorithms in 2012, and the journal version appeared in 2015 [@lovettmeka2015].

## Where it goes

Chapter 11 of this volume finds a coloring with the bound of @thm:dsc-random by a deterministic algorithm, with pessimistic estimators. The entropy behind the box count belongs to information theory, which a later volume treats.

## Other books

[@alon2016, Chapter 13] treats discrepancy, with Spencer's theorem, the Beck-Fiala theorem and linear discrepancy. [@matousek1999, Chapter 4] treats combinatorial discrepancy, with partial colorings and the bounds of Lovász, Spencer and Vesztergombi.
