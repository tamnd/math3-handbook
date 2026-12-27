---
title: Notes
---

## History

L. Babai defined the classes with public coins in 1985 [@babai1985]. The paper of S. Goldwasser, S. Micali and C. Rackoff that defines interactive proofs and zero knowledge has the date 1989 in its journal version [@goldwassermicalirackoff1989]. In 1988 M. Ben-Or, Goldwasser, J. Kilian and A. Wigderson defined proofs with several provers [@benor1988].

One issue of the Journal of the ACM from 1992 has three papers behind @sec:ipsp-sum-check and @sec:ipsp-shamir in a row: C. Lund, L. Fortnow, H. Karloff and N. Nisan on algebraic methods [@lund1992], A. Shamir on $\mathrm{IP} = \mathrm{PSPACE}$ [@shamir1992], and A. Shen with a simplified proof [@shen1992]. We follow Shen.

## Where it goes

Chapter 11 is about proofs of which a verifier reads a few letters. The way to it goes through @thm:ipsp-mip and the last part of @sec:ipsp-many-provers. C9 Cryptography, Chapter 9, asks what a verifier learns.

## Other books

[@arora2009, Chapter 8] and [@goldreich2008, Chapter 9] treat interactive proofs. Both prove $\mathrm{IP} = \mathrm{PSPACE}$, and the second treats zero knowledge in the same chapter.
