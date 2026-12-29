---
title: Notes
---

## History

This note follows the notes to Chapter 9 of [@odonnell2014]. By these notes, the work of Ben-Or and Linial came from game theory and from a problem of distributed computing. It motivated the paper of Kahn, Kalai and Linial of 1988 [@kahnkalailinial1988]. That paper proved @thm:kkln-kkl. The same notes say that the level-$k$ inequalities can probably be credited to it, and that it miscredited the hypercontractive inequality to Beckner. The notes name a form of the theorem that bounds the largest influence by the ratio $\mathbf{I}[f]/\operatorname{Var}(f)$, close to @prop:kkln-edge, and they say that Talagrand first proved it explicitly [@talagrand1994]. The notes add that Talagrand found it possibly independently of Kahn, Kalai and Linial, and that he also treated biased bits.

By the same notes, no proof of @thm:kkln-kkl is known that avoids real-valued functions, but several analytic proofs are. Falik and Samorodnitsky gave one, which they call combinatorial [@faliksamorodnitsky2007], and Rossignol gave another [@rossignol2006]. The constant $\frac{1}{2}$ of @sec:kkln-kkl first appeared in the paper of Falik and Samorodnitsky. Bourgain, Kahn, Kalai, Katznelson and Linial carried the theorem to general product spaces in 1992 [@bourgainetal1992].

Friedgut's theorem dates from 1998 [@friedgut1998]. By the same notes, Li-Yang Tan made the remark of @prop:kkln-tail independently in 2011: the size of the junta improves when the tail above a low degree is small. The paper of Benjamini, Kalai and Schramm on noise sensitivity of 1999 contains @thm:kkln-bks [@benjaminikalaischramm1999]. Bourgain proved his bound on the tails in 2002 [@bourgain2002], and Dinur, Friedgut, Kindler and O'Donnell proved @thm:kkln-dfko [@dinurfriedgutkindlerodonnell2007].

## Where it goes

Chapter 8 takes bits with bias $p$. There a form of @thm:kkln-kkl for transitive up-sets bounds the width of the threshold of a property of random graphs, as @cor:kkln-transitive does here for fair bits. Chapter 8 also states the criteria of Friedgut, Bourgain and Hatami for coarse thresholds. Chapter 9 bounds the error of the invariance principle by the sum of the squares of the influences, the quantity of @prop:kkln-noise. Chapter 10 asks which balanced function with all influences small is the most stable, and the answer is the majority.

Outside this volume, Talagrand's inequality reaches first passage percolation, as @sec:kkln-known says.

## Other books

O'Donnell's *Analysis of Boolean Functions*, Chapter 9, proves the theorem of Kahn, Kalai and Linial and Friedgut's theorem by the same route as this chapter [@odonnell2014]. Its Chapter 8 treats general product spaces and biased bits, and its Chapter 10 carries hypercontractivity and the sharp thresholds to them. Garban and Steif, *Noise Sensitivity of Boolean Functions and Percolation*, lead from Fourier analysis on the cube to the noise sensitivity of percolation [@garbansteif2014].
