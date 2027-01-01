---
title: Notes
---

## History

Metropolis, Rosenbluth, Rosenbluth, Teller and Teller sent their paper from Los Alamos in March 1953 [@metropolis1953]. They moved $224$ hard discs in a square one at a time on the MANIAC and accepted a move by a game of chance. Hastings allowed proposals that are not symmetric in 1970 [@hastings1970]. The bound for colourings with $q > 2\Delta$ is due to Jerrum [@jerrum1995], and independently to Salas and Sokal, as Levin, Peres and Wilmer report [@levin2017, Notes to Chapter 14]. Bubley and Dyer made the method of path coupling general in 1997 [@bubleydyer1997]. Propp and Wilson found coupling from the past in 1996 and used it, through the random cluster model, for an Ising state at the critical temperature on a $4200 \times 4200$ grid [@proppwilson1996].

## The versions we read

- For [@levin2017] we read the PDF of the second edition. Theorem 5.9 is the bound of @prop:mcmc-hardcore-fast, Theorem 14.10 is @thm:mcmc-colourings, Theorem 15.1 is @exr:mcmc-ising-high, and Remark 25.1 is the warning about new inputs.
- For [@proppwilson1996] we read the PostScript file on Propp's home page. We cite its Theorem 5. Its Section 5.1 bounds the mean time, and @exr:mcmc-cftp-time proves a bound of the same form.
- For [@luciermolloy2011] we read the version of 1 August 2010 on Molloy's home page, with Theorems 1.1 to 1.3 and the lower bound of Section 7.
- For [@metropolis1953] we read the journal version.
- For [@chenchenyinzhang2025] we read the arXiv version 2411.03413v3, and for [@carlsonvigoda2025] the arXiv version 2407.04870v3.
- For [@sly2010], [@slysun2014], [@galanisstefankovicvigoda2016], [@anariliuoveisgharan2020] and [@chenliuvigoda2021] we read the abstracts.
- We did not obtain [@jerrum1995], [@vigoda2000], [@weitz2006], [@bubleydyer1997] and [@hastings1970]. We cite them for what [@levin2017], [@sly2010] and [@carlsonvigoda2025] say about them.

## Two preprints

As of 2026-12-31 two preprints claim more for colourings, and neither is refereed. Yang claims that for each $\gamma > 0$ and all large $\Delta$, Glauber dynamics has the spectral gap $\Omega_\gamma(1/n)$ and the mixing time $O_\gamma(n^2 \ln q)$ when $q \ge (1 + 1/e + \gamma)\Delta$ [@yang2026glauber]. Boban, Chen, Feng, Guo, Liu, Liu, Yang and Zhang claim the mixing time $O(n \ln n)$ when $q \ge (1 + \delta)\Delta$ and $\Delta$ is large enough for $\delta$ [@bobanetal2026]. They also report that sampling is $\mathrm{NP}$-hard on bipartite graphs with $\Delta > q \ge 3$. We read the two abstract pages on 31 December 2026.

## Where it goes

Chapter 10 turns samplers into counters, for problems that reduce to smaller copies of themselves. Chapter 11 proves fast mixing for the chain on matchings by canonical paths, a method that also works where no contracting coupling is known. Chapter 5 studied the simple random walk on a graph, and @exr:mcmc-metropolis-uniform changes its stationary law by the Metropolis rule. Chapter 8 gave exact samplers of another kind: partial rejection sampling, which, like coupling from the past, is a Las Vegas algorithm. The proofs of the results of @sec:mcmc-known by spectral independence belong to high-dimensional expanders, a subject of P14.

## Other books

Levin, Peres and Wilmer [@levin2017] treat path coupling in Chapter 14, the Ising model in Chapter 15 and coupling from the past in Chapter 25. Jerrum's lectures [@jerrum2003] link sampling and counting, the subject of the next chapters.

Mathlib has `Matrix.vecMul`, used in @exr:mcmc-lean, and the names in the Lean notes of the boxes of this chapter. We checked these names at the pinned version [@mathlib2026]. We did not find Markov chains with mixing times in it.
