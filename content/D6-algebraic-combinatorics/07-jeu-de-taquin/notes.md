---
title: Notes
---

## History

Van Leeuwen gives a short history of the subject [@vanleeuwen1996, Section 0.1]. Schützenberger studied Schensted's construction in 1963 [@schutzenberger1963]. In the same paper he introduced a second algorithm, an involution on the tableaux of each shape, which is our evacuation. He also stated identities that connect the two algorithms. Knuth extended the construction to semistandard tableaux, and he found the relations of Knuth equivalence [@knuth1970]. Greene read the whole shape of the insertion tableau from the increasing subsequences [@greene1974]. Schützenberger then built the theory again on the results of Knuth and Greene [@schutzenberger1977]. In this approach the slides, and not the insertion, are at the center, as van Leeuwen reports. The joint work of Lascoux and Schützenberger on this structure led to the plactic monoid [@lascouxschutzenberger1981]. Thomas studied Schensted's construction in relation to the product of Schur functions [@thomas1978]. Van Leeuwen proves the identities of the two algorithms again, with tableaux as chains of partitions, and he deduces properties of the slides from them [@vanleeuwen1996].

## Where it goes

Chapter 12 uses @cor:jdtq-product-count to count the tableaux in a product of Schur functions, and it turns this count into the Littlewood-Richardson rule. @exr:jdtq-skew-count is a first step: the number of skew tableaux with a given rectification depends only on the shape of the rectification.

Promotion leads to the cyclic sieving phenomenon. Rhoades proves this phenomenon for promotion on the standard tableaux of a rectangular shape, and also on the semistandard ones [@rhoades2010, Theorems 1.3 and 1.4]. He works with the inverse of our $\partial$. It removes the largest entry, moves the hole to the cell $(1, 1)$ by a reverse slide, adds $1$ to each entry and writes $1$ in the hole. His Corollary 3.6 says that the $n$-th power of promotion fixes every standard tableau of a rectangular shape with $n$ cells. His Remark 3.2 notes that the order can be smaller than $n$. Besides one row and one column, the least such shape is $(2, 2)$. This agrees with @exr:jdtq-promotion.

## Other books

Fulton builds the calculus of tableaux from bumping and sliding, and he introduces the plactic monoid with words [@fulton1997, Chapters 1 and 2]. His Chapter 3 proves the main claims with increasing sequences, as in @sec:jdtq-rectification. Sagan treats insertion, slides and the related algorithms in the chapter on combinatorial algorithms of his book [@sagan2001, Chapter 3].
