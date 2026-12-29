---
title: Notes
---

## History

The proof of @thm:brmk-compact by a cut with a hyperplane follows Hadwiger and Ohmann [@hadwigerohmann1956]. Figalli, Maggi and Pratelli see a mass transportation argument in one dimension at the basis of this proof [@figallimaggipratelli2009, Section 1].

Branko Grünbaum proved @thm:brmk-grunbaum in 1960 [@grunbaum1960]. He took the plane case, the bound $\frac49$, as well known, and his main aim was the step to higher dimensions. He remarks that examples which show that the bounds are best possible are easy to find [@grunbaum1960, Remark (i)].

C. A. Rogers and G. C. Shephard proved the upper bound for the difference body in 1957 [@rogersshephard1957]. Kuperberg uses it in the proof of his Corollary 1.8, a lower bound for the volume product of a convex body and its polar [@kuperberg2008]. Abardia-Evéquoz and Saorín Gómez characterize the difference body by this inequality [@abardiasaoringomez2017, Corollary 1.2]. For $n \ge 2$ the maps $K \mapsto \lambda (K - K)$ with $\lambda \ge 0$ are the only continuous maps from convex bodies to bodies symmetric about $0$ that commute with invertible linear maps and satisfy an inequality of this kind.

The quantitative @thm:brmk-stability is due to Figalli, Maggi and Pratelli [@figallimaggipratelli2009]. They build on their earlier proof of a quantitative isoperimetric inequality by mass transportation [@figallimaggipratelli2010]. Barthe proved a reverse form of the inequality of Brascamp and Lieb with the measure preserving maps of Brenier. He notes that the inequality of Prékopa and Leindler is a case of it [@barthe1998, Remark 2].

## Where it goes

The inequality of Brunn and Minkowski has its home in volume N20, which proves it together with the isoperimetric inequality. This chapter gives its own proof, since the later chapters need the case of equality for convex bodies. Volume N20 also homes the functional form of Prékopa and Leindler, in its Section 7.4. The volume G42 Asymptotic Convex Geometry takes up convex bodies in high dimension.

Chapters 6 and 11 use @thm:brmk-equality and @thm:brmk-first. Chapter 7 uses @thm:brmk-compact, @thm:brmk-sections and @thm:brmk-equality on the way to the Alexandrov-Fenchel inequality. Chapter 8 compares the Minkowski content with the surface area and proves the isoperimetric inequality. Chapter 10 uses Brunn's theorem on sections and the equality case.

Mathlib [@mathlib2026] has the inequality of the weighted means, `Real.geom_mean_le_arith_mean_weighted`, which @lem:brmk-means uses, and `Convex.addHaar_frontier`, which says that the boundary of a convex set has measure $0$. A search of Mathlib for the names Brunn, Prekopa and Leindler finds only the title of a book in a comment. So Mathlib has no Brunn-Minkowski inequality, and @exr:brmk-lean-boxes proves the case of intervals and of boxes.

## Other books

The open course notes of Hug and Weil [@hugweil2011] are dated January 24, 2011. They prove the inequality for convex bodies with its equality case as Theorem 3.4.2, by induction on the dimension with sections. Their book [@hugweil2020] is a first course on convex bodies.
