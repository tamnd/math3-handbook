---
title: Notes
---

## History

C. Ryll-Nardzewski proved in 1952 that Peano arithmetic has no finite list of axioms [@ryllnardzewski1952]. His proof uses models, and the one in @sec:frag-consistency uses consistency. D. Leivant showed later that induction for $\Pi_n$ cannot be replaced even by all true $\Pi_{n + 1}$ sentences together [@leivant1983].

C. Parsons compared collection and induction in a talk of 1968 [@parsons1970]. The paper of 1972 is about axioms and rules of induction with a given number of quantifiers [@parsons1972]. G. Mints found the theorem of @sec:frag-parsons independently and read programs from proofs [@mints1972]. G. Takeuti proves it in his book with the ordinals of Gentzen [@takeuti1987]. Parsons used the interpretation of Gödel from Chapter 7: for $\Sigma_1$ induction the terms need only the recursor $R_\mathbb{N}$. W. Sieg studied fragments of arithmetic with one method for sequents [@sieg1985]. The proof here follows S. R. Buss, who used witness functions first for arithmetic with bounded quantifiers.

J. Paris and L. Kirby studied collection with models [@pariskirby1978]. H. Lessan proved independently, in his thesis of the same year, that $\mathsf{I}\Sigma_n$ does not prove collection for $\Sigma_{n + 1}$. Parsons had shown before that $\mathsf{B}\Sigma_{n + 1}$ is weaker than $\mathsf{I}\Sigma_{n + 1}$. Who was the first to prove @thm:frag-paris-friedman? Many texts name J. Paris and H. Friedman, and we keep this name. The survey of Buss gives the theorem to Parsons in 1970, with a later proof by Paris and Kirby. We did not see a printed proof of Friedman.

*What we read.* We read the survey of Buss [@buss1998fragments] in the original, in the copy on the author's page, and the abstract of the paper of Leivant. For all other works of this section we checked the bibliographic data on 28 December 2026, but we could not open them. What we say about them follows the survey of Buss, and for Ryll-Nardzewski and Sieg general knowledge. Two results are stated without proof: @thm:frag-paris-friedman, and the first half of @thm:frag-strict. The wording of both agrees with the survey. The first one is used only for the second half of @thm:frag-strict, in one check question and in one exercise.

## Other conventions

Some books write $\mathsf{I}\Delta_0$ for our $\mathsf{I}\Sigma_0$. Some include in $\Sigma_n$ all formulas that are equivalent to one of our form in the theory at hand. Ours go by the form, so a program can decide them. Most books start with a stronger list of basic axioms, for example with the laws of order. This makes no difference, since $\mathsf{I}\Sigma_0$ proves them.

The name $\mathsf{PRA}$ is also used for a theory without quantifiers. By the theorem of Herbrand it proves the same formulas without quantifiers as ours.

## Where it goes

Chapter 9 goes below $\mathsf{I}\Sigma_1$, to induction for bounded formulas only. There $2^x$ is no longer total, and the witnessing method gives programs that run in polynomial time. Chapter 10 adds sets of numbers. Its theory $\mathsf{RCA}_0$ proves the same sentences of arithmetic as $\mathsf{I}\Sigma_1$, and so the partial result of @sec:frag-outlook also covers much of analysis.

## Other books

The survey of Buss [@buss1998fragments] proves the main theorems of this chapter on few pages. The book of P. Hájek and P. Pudlák [@hajekpudlak1993] is the standard work on fragments of arithmetic, with both proofs and models. R. Kaye [@kaye1991] treats collection and truth formulas from the side of models. W. W. Tait [@tait1981] argues for the thesis that finitary mathematics is that of $\mathsf{PRA}$.
