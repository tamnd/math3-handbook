---
title: Notes
---

## History

Goldwasser, Micali and Rackoff defined interactive proofs, the knowledge that a proof gives, and the simulator, with a first version in 1985 [@goldwassermicalirackoff1989]. Their example was the proof that a number is a square modulo $N$, which is @exr:zkpf-squares. Goldreich, Micali and Wigderson gave the proofs for graph isomorphism and for two graphs that are not isomorphic, and the proof for a 3-coloring from commitments, so for every statement with an efficient check [@gmw1991]. Naor built a commitment from any pseudorandom generator [@naor1991], and Pedersen made the box $g^m h^r$ for the sharing of secrets [@pedersen1992].

Fiat and Shamir replaced the challenge of the verifier by a hash, first for a proof with square roots modulo $N$ [@fiatshamir1987]. Schnorr gave the protocol in a group of prime order, and the signature that comes from it [@schnorr1991]. Chaum and Pedersen proved equal logarithms [@chaumpedersen1993], and Cramer, Damgård and Schoenmakers split the challenge to prove one of several statements [@cramer1994]. Bernhard, Pereira and Warinschi showed in 2012 that a hash without the statement broke the proofs of a real voting system [@bernhard2012].

@lem:zkpf-schwartz-zippel was found by Schwartz [@schwartz1980] and by Zippel [@zippel1979]. Bootle, Cerulli, Chaidos, Groth and Petit gave the first folding argument of logarithmic size [@bootle2016], and Bünz and his coauthors brought it to $2 \log_2 n$ group elements in Bulletproofs [@bunz2018]. Kate, Zaverucha and Goldberg made the commitment to a polynomial of Section 9.8 [@kate2010].

## Where it goes

The proofs of Sections 9.1 and 9.2 need no assumption, and the proof of Section 9.4 with Naor's boxes needs only a pseudorandom generator. The later sections work in groups where discrete logarithms are hard. A quantum computer finds discrete logarithms in polynomial time, as Chapter 6 states. Chapter 11 turns to schemes for which no such attack is known. The Fiat-Shamir transform does not need a group: it applies to every Sigma protocol, and @thm:zkpf-fiat-shamir uses only the three properties of @def:zkpf-sigma and a first message that is hard to guess. Short proofs of computations combine @lem:zkpf-schwartz-zippel with a commitment to polynomials, as in Section 9.8.

## Other books

[@goldreich2001, Chapter 4] proves the results of Sections 9.1 to 9.4 with full care, and treats proofs of knowledge and parallel rounds. [@bonehshoup2023, Chapters 19 and 20] treats Sigma protocols, the Fiat-Shamir transform and proofs of relations in groups, with exact bounds. [@arora2009, Chapter 8] places interactive proofs in complexity theory.
