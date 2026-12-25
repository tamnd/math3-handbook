---
title: Notes
---

## History

Cayley drew the graph of a finite group in 1878, with one kind of line for each generator [@cayley1878]. Dehn used this graph for infinite groups. In 1911 he posed the word problem for groups with generators and relations [@dehn1911]. Novikov in 1955 and Boone in 1959 gave finite presentations with an unsolvable word problem [@novikov1955; @boone1959]. Sabidussi recognized Cayley graphs by their symmetry in 1958 [@sabidussi1958].

Malcev proved in 1940 that finitely generated groups of matrices are residually finite and Hopfian [@malcev1940]. His argument gives @thm:wmet-malcev. Hopf had asked for a finitely generated group that is not Hopfian. The first examples, of B. H. Neumann and of Higman, came about 1950. In 1962 Baumslag and Solitar found examples with one relator [@baumslagsolitar1962]. The method of two searches in @thm:wmet-mckinsey is often credited to McKinsey, who used it in 1943 for classes of algebras [@mckinsey1943]. For groups, Dyson and Mostowski wrote it down in the 1960s. Linton and Nyberg-Brodda tell this history with its sources [@lintonnybergbrodda2025, Chapter 1].

## Where it goes

Chapter 2 replaces the bounded ratio of two word metrics by quasi-isometry. Chapter 3 studies the growth of $b(n)$, and Chapter 4 the groups with a linear Dehn function. Chapter 6 shows that $L_2$ is not finitely presented, and it finds normal forms for all groups $BS(m, n)$. In Chapter 11 the discs of the Cayley complex become cubes. F5 has the theory of computable functions behind @thm:wmet-word-problem, and G12 treats the Heisenberg group with real entries.

## Other books

Löh covers generators, Cayley graphs and quasi-isometry with many exercises [@loh2017, Chapters 2, 3 and 5]. Druţu and Kapovich treat finite presentations, areas and residual finiteness, and then distortion [@drutukapovich2018, Chapters 7 and 8]. Bridson and Haefliger use the Cayley complex and the Dehn function for groups that act on spaces [@bridsonhaefliger1999, Chapter I.8].

In Mathlib [@mathlib2026] the simple Cayley graph is `SimpleGraph.mulCayley`. Finitely presented groups are `Group.IsFinitelyPresented`, and residually finite groups are `Group.ResiduallyFinite`. Part 1 of @thm:wmet-finite-index is `Subgroup.fg_of_index_ne_zero`. The relation `Subgroup.Commensurable` compares two subgroups of one group, so it is narrower than @def:wmet-commensurable. The word length is `Group.Generators.wordLength`, and `Group.Generators.normedGroup` gives the word metric. We found no Cayley complex, Dehn function or Hopfian group there.
