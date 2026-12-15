---
title: Notes
---

## History

A. de Moivre used series in the 1720s to solve linear recurrences, the method of Section 3. L. Euler made the method a tool for counting. In 1748 a whole chapter of his Introductio in analysin infinitorum [@euler1748] treats the partitions of numbers. There he finds the product of @thm:euler-partition-product and proves @thm:odd-equals-distinct by the cancellation of Section 5. He also found the pentagonal number theorem of @exr:gf-pentagonal by computing many terms, and he needed several more years to prove it. P. S. Laplace gave the name "generating function" in his work on probability in the early nineteenth century.

Euler counted the triangulations of a convex polygon in the 1750s, and J. A. von Segner found the rule of @eq:gf-catalan-rule for them. E. Catalan studied the bracketings of a product in 1838 [@catalan1838], and the numbers carry his name since the twentieth century. The book of R. P. Stanley [@stanley2015] collects more than two hundred families of objects counted by $C_n$, with their history.

The bijections came later than the series. J. W. L. Glaisher gave the map of @fig:gf-glaisher in 1883 [@glaisher1883], with other identities of the same kind, as in @exr:gf-glaisher-three. F. Franklin proved the pentagonal number theorem with the bijection of @exr:gf-pentagonal in 1881 [@franklin1881]. G. H. Hardy and S. Ramanujan found the growth of $p(n)$ in 1918 [@hardyramanujan1918]. P. A. MacMahon computed $p(n)$ up to $n = 200$ by hand to check their formula, and Ramanujan saw the divisibility of @exr:gf-partitions-compute in this table.

## Where it goes

Chapter 8 returns to the set partitions of Section 6 and to the integer partitions of Section 5. It studies the Stirling numbers, the Bell numbers of @exr:gf-bell-egf and the conjugate of a partition, which reflects its Ferrers diagram. Chapter 11 counts the rooted trees and returns to the binary trees of Section 4. In probability, a random variable with values in $\{0, 1, 2, \dots\}$ has the series $\sum_n P(X = n) x^n$, and sums of independent variables multiply their series as in @ex:gf-dice. In the analysis of algorithms, the growth of the coefficients comes from the singularities of the function, the idea of Section 7. In number theory, the series of Section 5 lead to modular forms, which explain the divisibility found by Ramanujan. Mathlib has formal power series as `PowerSeries`, and the theorems on `catalan` and `Nat.Partition` that the Lean exercise uses.

## Other books

[@graham1994, Chapter 7] is a long chapter on generating functions with many worked problems, among them the change for a dollar and the Catalan numbers. [@wilf2006] is a short book on the same method, freely available, and it treats both kinds of series. [@levin2019] has a section on generating functions at the level of Sections 1 to 3. [@stanley2012, Chapter 1] builds the formal power series with care and treats the partitions and the exponential series at a higher level. [@andrews1976] is the standard text on integer partitions, from Euler's products to the work of Hardy and Ramanujan. [@stanley2015] is the reference on the Catalan numbers, with exercises on each family.
