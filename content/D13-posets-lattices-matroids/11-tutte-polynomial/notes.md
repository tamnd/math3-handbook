---
title: Notes
---

## History

W. T. Tutte's paper of 1954 on chromatic polynomials defines the *dichromate* $\chi(G, x, y)$ of a connected graph [@tutte1954b]. He numbers the edges, defines the internal and external activities of each spanning tree, and puts $\chi(G, x, y) = \sum x^{r(T)} y^{s(T)}$ over the spanning trees $T$, where $r(T)$ and $s(T)$ count the active edges. He then proves that the sum does not depend on the numbering. In his paper an edge is active when it is the *largest* edge of its cycle or its cut. This chapter uses the least edge, as in @sec:glt-broken-circuits, and the two choices give the same polynomial by @thm:ttp-activities. The same paper notes that $\chi(G, 1, 1)$ is the number of spanning trees. It counts the *colour-cycles* over the residues modulo $n$, which are the nowhere-zero $\mathbb{Z}_n$-flows of @def:ttp-flow, and expresses their number by the dichromate. It conjectures that each graph without a bridge has such a flow for each $n \ge 5$, and it shows that $5$ cannot be replaced by $4$, because of the Petersen graph [@tutte1954b].

The survey of J. A. Ellis-Monaghan and C. Merino credits the polynomial to Tutte's papers of 1947, 1954 and 1967 [@ellismonaghanmerino2011]. It names his paper of 1947 [@tutte1947b], his thesis of 1948 and his paper of 1967 for the rule of deletion and contraction. For proofs of the universal property it sends the reader to T. Brylawski [@brylawski1972] and later authors, and it calls matroids the natural domain of $T$ and names a paper of H. H. Crapo [@crapo1969] for the reasons. We did not open the papers of 1947, 1967, 1969 and 1972, so these notes do not say what each of them proves.

The same survey reports that F. Jaeger proved in 1976 that each graph without a bridge has a nowhere-zero flow with eight values, before P. D. Seymour reduced eight to six [@seymour1981]. T. Johnsen, J. Roksvold and H. Verdure state that the relation between weight enumerators and the Tutte polynomial was first established by C. Greene [@greene1976; @johnsenroksvoldverdure2016]. J. MacWilliams proved her identity for the weights of a code and its dual in 1963 [@macwilliams1963].

## Where it goes

The characteristic polynomial, the value of $T$ on the line $y = 0$, is the subject of the next two chapters on arrangements of hyperplanes. The proof of @thm:ttp-universal by induction is the model for many other invariants with a rule of deletion and contraction. The survey [@ellismonaghanmerino2011] lists many of them, among them polynomials from network theory, biology and physics.

## Other books

- J. Oxley, Matroid Theory, second edition [@oxley2011]. The standard text on matroids. It treats minors, duality and representable matroids, which this chapter uses.
- J. A. Ellis-Monaghan and C. Merino, "Graph polynomials and their applications I: the Tutte polynomial" [@ellismonaghanmerino2011]. A survey for graphs, with the universal property, flows, reliability and the complexity of the values, and with a long list of references.
