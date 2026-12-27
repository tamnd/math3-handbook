---
title: Notes
---

## History

The first papers on the greedy algorithm for set cover are from 1974 and 1975. Johnson studied fast methods for many problems and compared the worst result with the optimum [@johnson1974]. One of his problems is about clauses, and its method has a constant ratio. Lovász compared the greedy cover with the fractional one [@lovasz1975b]. Chvátal proved the ratio $H_k$ for all costs in 1979 [@chvatal1979]. The halves of the vertex cover program are from Nemhauser and Trotter [@nemhausertrotter1975]. Hochbaum used the dual program for the rounding of set cover and vertex cover [@hochbaum1982]. Bar-Yehuda and Even found the method with one look at each edge [@baryehudaeven1981].

Raghavan and Thompson introduced randomized rounding for paths in a network [@raghavanthompson1987], and Raghavan showed how to remove the coin [@raghavan1988]. The ratio $\frac34$ with the better of two coins is from Goemans and Williamson [@goemanswilliamson1994].

Agrawal, Klein and Ravi found the growing moats for the Steiner forest [@agrawalkleinravi1995]. Goemans and Williamson made a general method out of it [@goemanswilliamson1995a]. The two phases for facility location are from Jain and Vazirani [@jainvazirani2001]. The corners for jobs on machines are from Lenstra, Shmoys and Tardos [@lenstrashmoystardos1990], and iterative rounding is from Jain [@jain2001].

## Where it goes

Chapter 11 of this volume replaces the linear program by a program with vectors, and it rounds with a random plane instead of coins. Chapter 12 uses the cuts of Section 10.6 with the right side 2 for the travelling salesman problem. The volume D14 has the theory of the limits. Two texts of OpenAI from September 2026 belong to this subject, and both are claims without a referee. One claims that vertex cover has no ratio below 2 if P and NP differ [@openai2026az]. The other one claims the exact threshold $1 + \frac2e$ for the metric $k$-median problem, which is close to facility location [@openai2026median].

## Other books

[@williamsonshmoys2011] is the standard book on the design of such algorithms. Its Chapter 1 introduces rounding, dual fitting and the primal-dual method with set cover, Chapter 4 rounds programs, Chapter 5 is on random choices, Chapter 7 on the primal-dual method and Chapter 11 on corners and iterative rounding. [@vazirani2001, Chapters 13 to 24] treats many problems of this kind, each with its program. [@lauravisingh2011] is about iterative rounding and also proves many exact theorems with it.

Mathlib has vertex covers as `SimpleGraph.IsVertexCover` and harmonic numbers as `harmonic` [@mathlib2026]. As far as we found, it has no linear programs for covers and none of the ratios of this chapter. @exr:lpro-lean-cover proves one of them.
