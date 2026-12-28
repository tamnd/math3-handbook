---
title: Notes
---

## History

R. Parikh asked in 1971 what a proof of existence says if the thing that exists is too large to be written, and he proved @thm:barm-parikh [@parikh1971]. A. Cobham described the functions in polynomial time by recursion on the digits already in 1965 [@cobham1965]. S. Cook put the two together: his theory of 1975 has equations between such functions and an induction on the digits, and he connected it with proofs in propositional logic [@cook1975]. J. Paris and A. Wilkie studied $\mathsf{I}\Delta_0$ and its extensions with models. One of the questions was whether there are infinitely many primes [@pariswilkiewoods1988].

S. Buss defined the theories $\mathsf{S}^i_2$ and $\mathsf{T}^i_2$ in his thesis of 1985, which was printed in 1986 [@buss1985; @buss1986]. There he proved the witnessing theorem for all $i \ge 1$. That $\mathsf{S}^{i + 1}_2$ and $\mathsf{T}^i_2$ prove the same $\Sigma^b_{i + 1}$ statements is from 1990 [@buss1990]. J. Krajíček, P. Pudlák and G. Takeuti found the connection with the collapse of the hierarchy [@krajicek1991], and Krajíček found the one for $\mathsf{S}^i_2$ and $\mathsf{T}^i_2$ [@krajicek1993].

*What we read.* We read in the original the survey of Buss [@buss1998fragments], his paper on the collapse [@buss1995a] and the paper of Krajíček of 1993. Of the paper of Krajíček, Pudlák and Takeuti we read the abstract, not the paper. The wording of part 1 of @thm:barm-collapse comes from this abstract, from Section 3.3.2 of the survey, and from the two other papers. That Cook used extended resolution, and that it is equivalent to extended Frege, comes from a survey of Krajíček [@krajicek2019]. For the other works of this section we checked the bibliographic data on 28 December 2026, and what we say about them follows the survey of Buss and his paper on the collapse. @thm:barm-higher and @thm:barm-collapse are stated without proof.

## Other conventions

Our theories have a sign for each function in $\mathsf{FP}$, and Buss has few signs (@rem:barm-buss-language). S. Cook writes $\mathsf{PV}$ for a theory with signs for all these functions, and some books write $\mathsf{S}^1_2(\mathsf{PV})$ for a theory like our $\mathsf{S}^1_2$. That our axioms in $\mathsf{BFP}$ are provable in the theories of Buss we have only stated, and we did not write out the proofs.

The bounded recursion of Cobham has the bound as a condition, and ours cuts the value off. Many books allow in $\Sigma^b_i$ also quantifiers with a bound $|t|$ at any place, and several quantifiers of one kind side by side. For $i \ge 1$ this gives no new sets. The names $\Sigma^b_i$ and $\Sigma^p_i$ are similar, but the first is a class of formulas and the second one of sets.

## Where it goes

D14 has the polynomial hierarchy and what is known about its collapse. The planned volume D24 is about the lengths of proofs in propositional logic, and the theories of this chapter come back there. Chapter 10 of this volume goes in the other direction. It adds sets of numbers and asks which axioms the theorems of analysis need.

## Other books

The survey of Buss [@buss1998fragments] is the best next step, with short proofs of nearly all that we only stated. His book [@buss1986] has all details for the original theories. J. Krajíček [@krajicek1995] treats the theories together with propositional proofs and circuits. P. Hájek and P. Pudlák [@hajekpudlak1993] put bounded arithmetic beside the stronger fragments of Chapter 8. S. Cook and P. Nguyen [@cooknguyen2010] use theories with two kinds of objects, numbers and strings, and treat many classes below P in the same way.
