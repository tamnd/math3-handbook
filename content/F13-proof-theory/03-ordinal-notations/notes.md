---
title: Notes
---

## History

G. Cantor found the normal form and the ordinals $\varepsilon$ with $\omega^\varepsilon = \varepsilon$ in the second of his two last papers on sets [@cantor1897]. G. Hessenberg defined the natural sum in his book of 1906 [@hessenberg1906]. For a long time both were used as tools for infinite sets only.

G. Gentzen gave the codes a new task. His consistency proof of 1936 gives an ordinal to each derivation, and a finitary reader must be able to handle these ordinals [@gentzen1936]. So he did not speak about sets. He wrote the ordinals below $\varepsilon_0$ as finite decimal numbers, and the order of the ordinals was the usual order of these numbers. Later authors use the sums of powers of $\omega$, as we do. Goodstein used them for his sequences [@goodstein1944], which are the subject of Chapter 6. The textbook of Takeuti discusses at length why one can accept that the order of the codes has no infinite descent [@takeuti1987].

That the type of an order says little about its use in proof theory was a theme of G. Kreisel [@kreisel1968]. Later authors credit to him the orders like the one in @sec:onot-pathological, with a consistency statement in the definition. The survey of Rathjen discusses it too [@rathjen1999]. N. Dershowitz and Z. Manna brought the multiset order into computer science in 1979, as a method to prove that programs stop [@dershowitzmanna1979]. The number of rooted trees goes back to Cayley [@cayley1857].

## Where it goes

Chapter 4 uses all of this. The heights of infinite derivations are codes. The cut elimination there has a natural sum in one step and the power $2^\alpha$ of @exr:onot-two-power in the next. It also shows which cases of transfinite induction $\mathsf{PA}$ proves. In Chapter 5 the walks measure the growth of functions, and the norm says how short the codes on a descending sequence must be. Chapter 6 finds walks in Goodstein sequences and in the battles with the hydra. Chapter 11 has codes beyond $\varepsilon_0$, up to the ordinal $\Gamma_0$, and it comes back to @exr:onot-descent-back.

D2 counts rooted trees by the methods of combinatorics (@sec:smb-trees).

## Other books

The book of Schwichtenberg and Wainer [@schwichtenbergwainer2012] uses ordinals below $\varepsilon_0$ for the provably total functions of arithmetic, in its Chapter 4. Buchholz, Cichon and Weiermann [@buchholzcichonweiermann1994] compare two ways to define functions along the ordinals: with a norm and with fundamental sequences. Their paper is a good next step after @lem:onot-norm-step. The survey of Rathjen [@rathjen1999] shows how the subject continues with much larger ordinals.
