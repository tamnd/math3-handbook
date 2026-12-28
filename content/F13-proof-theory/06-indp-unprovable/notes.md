---
title: Notes
---

## History

R. L. Goodstein published his theorem in 1944 [@goodstein1944]. The paper came out of a study of Gentzen's proof that $\mathsf{PA}$ is consistent, and M. Rathjen has told its story from letters found by J. von Plato [@rathjen2015]. Goodstein sent it to A. Church in 1942, with the title "A note on Gentzen's theorem". The referee was P. Bernays. The first version claimed that a certain statement on descending sequences of ordinals has no proof in number theory. Bernays pointed out that this statement speaks about *all* descending sequences and so cannot even be written in the language of number theory. Goodstein took out the claim and changed the title. His sequences were more general than ours: the bases may go up in any way, as in @exr:indp-other-bases.

So for a long time there was no example of an unprovable statement from ordinary mathematics. The sentences of Gödel are about proofs. J. Paris and L. Harrington gave the first example in 1977, with the principle that now has their names [@paris1977]. Their proof goes through consistency: in $\mathsf{PA}$ the principle implies the sentence $\mathrm{Con}_{\mathsf{PA}}$, which $\mathsf{PA}$ does not prove. In 1981 J. Ketonen and R. Solovay compared the numbers $N$ of the principle with the functions $F_\alpha$ and found how fast they grow [@ketonen1981]. The idea of a colouring by the first differences of ordinals belongs to this work. M. Loebl and J. Nešetřil gave a short proof in 1992 [@loebl1992]. The version in @sec:indp-paris-harrington takes its descending sequence from Goodstein and measures it by coefficients. This makes the last count short, and we do not claim that its bounds are the best.

L. Kirby and J. Paris returned to Goodstein in 1982 [@kirby1982]. They showed with models of arithmetic that $\mathsf{PA}$ does not prove his theorem, already for the bases $2, 3, 4, \dots$, and they invented the hydra. A year later E. A. Cichon found the direct way through the Hardy hierarchy [@cichon1983], and @thm:indp-cichon is his observation. Rathjen shows how close Goodstein himself was in 1944: with tools of that time one can slow down a descending sequence until it is a Goodstein sequence [@rathjen2015].

H. Friedman found the finite form of the theorem of Kruskal. S. Simpson wrote down the proofs in 1985 [@simpson1985]. We did not read that paper. The bound $k + i$ in @thm:indp-friedman and the theory $\mathsf{ATR}_0$ are taken from Theorem 2.6 of a later paper by G. Lee [@lee2014]. It has the same notion of embedding and names Friedman and R. Smith as the source. A. Weiermann began in 2003 to look for the exact borders, with results of R. Otter, J. Matoušek and M. Loebl on the number and the embeddings of trees [@weiermann2003].

## Other conventions

The Goodstein sequence sometimes begins with base 2 and the index 0, sometimes with the index 1, and some books count the steps and not the bases. So the formula of @thm:indp-cichon looks different from book to book. If the fundamental sequence of $\omega$ is $\omega[n] = n$, a step from $\omega^{\eta + 1}$ gives $b$ terms and not $b + 1$, and the argument of the Hardy function must be moved by one. In some texts the hydra is only a set of nodes without an order of the children. For our theorems on all strategies this makes no difference.

The star in $[n, N] \to_* (m)^k_c$ is common in the literature. Without the star the arrow is the finite theorem of Ramsey.

Mathlib has a hydra too. `Relation.CutExpand` is the relation in which one member of a multiset is replaced by any finite number of smaller ones, and `WellFounded.cutExpand` says that it is well-founded if the relation of the members is. This is @thm:onot-multiset of Chapter 3. It covers the hydras of height 2 directly, and larger heights by repeating it.

## Where it goes

Chapter 8 divides $\mathsf{PA}$ into levels, and each level has its own part of the fast-growing hierarchy. Then one can ask the question of this chapter for each level. Chapter 10 has theories that speak about sets of numbers, such as $\mathsf{ATR}_0$. The infinite theorem of Ramsey can be written as a sentence there. Section 11.8 proves the theorem of Kruskal and compares embeddings of trees with ordinals larger than $\varepsilon_0$. Numbers for the theorem of Ramsey without the star belong to the planned volume D17, Ramsey Theory.

## Other books

Chapter 4 of the book of Schwichtenberg and Wainer [@schwichtenbergwainer2012] has Goodstein sequences and the principle of Paris and Harrington, with their own form of the hierarchies. The book of Graham, Rothschild and Spencer [@graham1990] is the standard text on the theorem of Ramsey and its bounds. The article of Rathjen [@rathjen2015] is short and can be read after this chapter.
