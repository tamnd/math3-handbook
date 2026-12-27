---
title: Notes
---

## History

L. Babai, L. Fortnow, L. Levin and M. Szegedy wrote in 1991 on checking computations in polylogarithmic time [@babaietal1991]. S. Arora and S. Safra characterized $\mathrm{NP}$ by proofs that are checked with a logarithmic number of coins and a sublogarithmic number of bits [@arorasafra1998]. Building on this, Arora, C. Lund, R. Motwani, M. Sudan and Szegedy came to a constant number of bits [@aroraetal1998]. The two journal papers have the date 1998. The connection between such proofs and the difficulty of approximation is from U. Feige, S. Goldwasser, L. Lovász, Safra and Szegedy [@feigeetal1996]. The linearity test is from M. Blum, M. Luby and R. Rubinfeld [@blumlubyrubinfeld1993]. M. Bellare, D. Coppersmith, J. Håstad, M. Kiwi and Sudan related its probability of rejection to the distance with Fourier coefficients [@bellareetal1996].

In 2007, I. Dinur published the proof by gap amplification [@dinur2007]. Her paper also gives short proofs: a verifier for $3$-SAT with $\log_2(n \cdot \mathrm{polylog}(n))$ coins and a constant number of questions. Proofs of length $n \cdot \mathrm{polylog}(n)$ for circuits of size $n$, checked with $\mathrm{polylog}(n)$ questions, are in a paper of E. Ben-Sasson and Sudan [@bensassonsudan2008]. The assignment testers are from I. Dinur and O. Reingold [@dinurreingold2006].

## Where it goes

Chapter 12 starts from @cor:pcpg-max-three-sat and asks how well a solution can be approximated.

## Other books

[@arora2009, Chapter 11] introduces the PCP theorem and the difficulty of approximation, and Chapter 22 of the same book gives proofs with the Fourier transform. J. Radhakrishnan and Sudan wrote a survey of Dinur's proof [@radhakrishnansudan2007].
