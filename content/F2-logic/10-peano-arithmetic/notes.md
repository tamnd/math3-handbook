---
title: Notes
---

## History

R. Dedekind characterized the natural numbers by the induction property in 1888, and proved that any two systems with this property are isomorphic [@dedekind1888]. G. Peano stated axioms for the natural numbers in a formal notation in 1889 [@peano1889]. Both used induction for all subsets. T. Skolem built a model of the true sentences of arithmetic that is not isomorphic to $\mathbb{N}$ [@skolem1934]. The weak theory $\mathsf{Q}$ carries the name of R. M. Robinson. M. Presburger proved the completeness and decidability of the theory of addition by an elimination of quantifiers [@presburger1929]. R. Goodstein introduced his sequences and proved with ordinals that each of them reaches $0$ [@goodstein1944]. L. Kirby and J. Paris proved that $\mathsf{PA}$ does not prove this [@kirby1982], and J. Paris and L. Harrington found the strengthened Ramsey theorem that $\mathsf{PA}$ does not prove [@paris1977]. Tennenbaum's theorem and the order type of countable nonstandard models are treated in R. Kaye's book [@kaye1991].

## Where it goes

Chapter 11 codes formulas and proofs by numbers. It states that each computable function is defined in $\mathfrak{N}$ by a $\Sigma_1$ formula, and it uses the fact of @sec:pa-proves that $\mathsf{Q}$ proves each true $\Sigma_1$ sentence. From these it states Gödel's incompleteness theorems, which give sentences that $\mathsf{PA}$ does not decide. F3, Set Theory, builds the ordinals below $\varepsilon_0$ and proves part 1 of @thm:pa-goodstein with them. F5, Computability, defines the computable functions of @sec:pa-independent. F8, Model Theory, studies the models of $\mathsf{PA}$ further. F13, Proof Theory, measures the strength of $\mathsf{PA}$ by the ordinal $\varepsilon_0$, which explains the results on Goodstein sequences.

## Other books

R. Kaye, *Models of Peano Arithmetic* [@kaye1991], is the standard text on nonstandard models: it treats overspill, the order type, Tennenbaum's theorem and the Paris-Harrington theorem. H. Enderton, *A Mathematical Introduction to Logic* [@enderton2001], studies the theories of the natural numbers with successor, with order, with addition and with multiplication, in order of strength. H.-D. Ebbinghaus, J. Flum and W. Thomas, *Mathematical Logic* [@ebbinghaus2021], and D. van Dalen, *Logic and Structure* [@vandalen2013], treat nonstandard models of arithmetic and the limits of first-order axioms for $\mathbb{N}$.
