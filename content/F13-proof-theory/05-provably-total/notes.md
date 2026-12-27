---
title: Notes
---

## History

G. H. Hardy defined functions along the countable ordinals in 1904, for a question about sets [@hardy1904]. At a successor he moved the argument by one, and at a limit he took a diagonal. He wanted a set of real numbers with the cardinal $\aleph_1$. That these functions measure proofs was found much later, and his name stayed with them.

A. Grzegorczyk divided the primitive recursive functions in 1953 into classes by a sequence of functions like $F_0, F_1, F_2, \dots$ [@grzegorczyk1953]. M. Löb and S. Wainer continued his sequence along the ordinals below $\varepsilon_0$, with a fixed fundamental sequence for each limit [@lobwainer1970a; @lobwainer1970b]. In the same volume Wainer showed that the classes of these functions are the classes that one gets from recursion along ordinals [@wainer1970]. H. Schwichtenberg proved a result of this kind at about the same time [@schwichtenberg1971].

The first description of the provably total functions of arithmetic is due to G. Kreisel in 1952 [@kreisel1952]. He used recursions along ordinals below $\varepsilon_0$ and the work of Ackermann on the substitution method. Together with the classification of these recursions this gives @thm:ptot-classification. W. Buchholz and S. Wainer found a direct path from a proof to the bound, without recursions along ordinals [@buchholzwainer1987]. They put the growth into the infinite derivations: an ordinal and a number stand at each sequent, and the rules say how the two may change. We keep the names of Chapter 4 as they are, follow one path, and measure this path by a controlled sequence. The two ways use the same functions and the same steps of cut elimination.

## The slow-growing hierarchy

There is another family of functions with the same ordinals, the *slow-growing hierarchy*:
$$ G_0(n) = 0 , \qquad G_{\alpha + 1}(n) = G_\alpha(n) + 1 , \qquad G_\lambda(n) = G_{\lambda[n]}(n) . $$

(These $G_\alpha$ are not the functions $G_k$ of @exr:ptot-n-iterations.) At a successor one does not repeat; one adds 1. The value $G_\alpha(n)$ is the number that comes out when one writes $n + 1$ in the place of each $\omega$ in the normal form of $\alpha$. So $G_{\varepsilon_0}$, with the sequence $e_n$, grows like a tower, and $F_4$ dominates it. With the same ordinals the two hierarchies are far from each other. J.-Y. Girard showed that the slow one catches up with the fast one in the end, at an ordinal much larger than $\varepsilon_0$ [@girard1981]. E. Cichon and S. Wainer compared the two in more detail [@cichonwainer1983]. The number $v(a)$ of @exr:ptot-inverse is a value of this kind, and it counts a walk of Hardy in which the number stays small.

## Other conventions

In many books $F_{\alpha + 1}(n)$ repeats $n$ times and $\omega[n]$ is $n$. By @exr:ptot-n-iterations this moves the argument by one and changes no theorem. In Mathlib the function is `ONote.fastGrowing`. It repeats $n$ times, but it has $\omega[n] = n + 1$. So its functions with the index 1 and 2 are $2n$ and $2^n n$, and its functions at limits are not those of this chapter, not even after a move of the argument by one. The function `ONote.fastGrowingε₀` takes the place of our $F_{\varepsilon_0}$; its first three values are 1, 2 and 2048. Since December 2026 this part of Mathlib has the mark *deprecated*. The function of Ackermann is `ack` in Mathlib, and `not_primrec₂_ack` says that it is not primitive recursive.

## Where it goes

Chapter 6 uses the classification as a test. There a statement about numbers or finite sets gives a function that grows faster than all $F_\alpha$ with $\alpha < \varepsilon_0$, and so $\mathsf{PA}$ does not prove the statement. Chapter 7 finds programs in proofs by another method. Chapter 8 allows less induction. There the bound on the quantifiers in the induction axiom gives a smaller ordinal, and the functions $F_k$ with natural numbers $k$ come back. Chapter 9 goes further down, to theories whose functions do not even grow like $2^x$.

## Other books

Chapter 4 of the book of Schwichtenberg and Wainer [@schwichtenbergwainer2012] treats the classification with the method of Buchholz and Wainer. It includes the fragments of arithmetic with restricted induction. The survey of Fairtlough and Wainer [@fairtloughwainer1998] compares several hierarchies and goes on to stronger theories. L. Beklemishev [@beklemishev2005] surveys reflection principles and their use for the ordinals of theories.
