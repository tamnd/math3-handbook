---
title: Notes
---

## History

Lemke and Howson published their algorithm in 1964 [@lemke1964]. We know the paper from its abstract. It gives a constructive algebraic proof that a bimatrix game has an equilibrium point, and the proof leads to a scheme of computation. In the nondegenerate case the number of equilibrium points is finite and odd. Von Stengel's survey of 2002 follows Shapley's geometric account of 1974 [@shapley1974; @vonstengel2002, Section 2], and so do we in @sec:lmkh-polytopes and @sec:lmkh-algorithm. The survey also reports that Lemke and Howson took negative payoffs and unbounded polyhedra. It also gives an example of Wilson, from Shapley, in which the paths for all dropped labels together do not reach all equilibria. Wilson extended the method in 1971 to games with $N$ players; his abstract says that it finds in turn an equilibrium of related games with $k$ players for $k = 1, \dots, N$ [@wilson1971]. Shapley introduced the index of an equilibrium and showed that the two ends of a Lemke-Howson path have opposite index [@veghvonstengel2015, Section 1]. We did not open the papers of Lemke and Howson, Wilson and Shapley.

Savani and von Stengel found the games of @thm:lmkh-savani-von-stengel in 2006 [@savanivonstengel2006]. They name the work of Morris of 1994 as the closest to theirs: Morris used dual cyclic polytopes to make long Lemke paths for the symmetric form of the algorithm. Papadimitriou defined PPAD in 1994 [@papadimitriou1994a]. Daskalakis, Goldberg and Papadimitriou proved PPAD-completeness for three players, and Chen, Deng and Teng for two [@daskalakis2009; @chendengteng2009]. We know the paper of Papadimitriou from its catalog data and the other two from their abstracts, and we did not read their proofs. The history of the bounds for approximate equilibria in @sec:lmkh-approximate is from Section 1 of [@deligkasfasoulakismarkakis2023].

## Where it goes

Chapter 5 computes equilibria of games in extensive form, and the sequence form makes the size of the problem that of the game tree. Chapter 8 computes correlated equilibria with a linear program and studies learning in repeated play. The volume D14 treats TFNP and its subclasses, PPAD and PLS among them, and the volume C34 treats the computation of mechanisms and auctions. The Lemke-Howson path is a case of complementary pivoting, and Lemke's method for linear complementarity problems extends it [@veghvonstengel2015, Section 1].

## Other books

Von Stengel's book of 2021 treats mixed equilibria of bimatrix games and the best-response condition in Chapter 6 [@vonstengel2021]. We know two more books only from the abstracts of their publishers. The book edited by Nisan, Roughgarden, Tardos and Vazirani has chapters by more than 40 researchers, from algorithmic methods for equilibria to mechanism design [@nisan2007]. Roughgarden's twenty lectures grew out of a course at Stanford and are a short introduction to algorithmic game theory [@roughgarden2016a]. Von Stengel's survey [@vonstengel2002] covers the Lemke-Howson algorithm, degenerate games and the enumeration of all equilibria in more detail than this chapter.
