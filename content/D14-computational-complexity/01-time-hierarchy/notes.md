---
title: Notes
---

## History

J. Hartmanis and R. E. Stearns founded the subject with a paper of 1965 [@hartmanis1965]. It defines the time classes for machines with several tapes, proves the linear speedup theorem, and gives a first hierarchy theorem, in which the larger bound is of the order of the square of the smaller one. In the same year F. C. Hennie proved that machines with one tape need time of the order of $n^2$ for some simple sets [@hennie1965]. The simulation of 1966 by Hennie and Stearns reduced the square to a logarithm [@henniestearns1966]. A. Cobham proposed in 1965 to study the class of the functions that can be computed in polynomial time [@cobham1965].

M. Blum treated all measures of cost at once, with two axioms, and he proved the speedup theorem in this setting [@blum1967]. B. A. Trakhtenbrot found the gap theorem in 1964, and A. Borodin found it again [@borodin1972].

The hierarchy for nondeterministic time has three proofs. S. A. Cook proved $\mathrm{NTIME}(n^a) \neq \mathrm{NTIME}(n^b)$ for $1 \leq a < b$ by padding [@cook1973a]. J. I. Seiferas, M. J. Fischer and A. R. Meyer found the general theorem [@seiferas1978], and S. Žák gave a short proof of it with a delayed diagonal [@zak1983]. The proof in this chapter, with a tree of choices, is from the paper of L. Fortnow and R. Santhanam of 2011 [@fortnowsanthanam2011]. That $\mathrm{DTIME}(n) \neq \mathrm{NTIME}(n)$ is a theorem of W. J. Paul, N. Pippenger, E. Szemerédi and W. T. Trotter [@paul1983]. Hartmanis proved in 1968 that one tape and time $o(n \log n)$ give only regular languages [@hartmanis1968].

## Where it goes

Chapter 2 writes the run of an oblivious machine as a short formula, and it uses the timetable of this chapter. Chapter 3 proves a hierarchy theorem for memory, where a simulation costs only a constant factor. Chapter 6 turns oblivious machines into circuits. Chapter 9 shows that all proofs of this chapter stay true with an oracle, and that such proofs cannot settle whether $\mathrm{P} = \mathrm{NP}$. Chapter 11 uses the hierarchy for nondeterministic time to prove lower bounds for circuits.

It is not known if the logarithm in @thm:tihi-hennie-stearns is necessary. A universal machine that loses only a constant factor would give a finer hierarchy theorem.

## Other books

[@arora2009, Chapters 1 and 3] has the universal machine with zones and the hierarchy theorems. [@sipser2013, Chapter 9] proves the hierarchy theorems for machines with one tape and explains their use slowly and with many examples. The survey [@fortnow2009] tells how the question of $\mathrm{P}$ and $\mathrm{NP}$ came to be seen in the first forty years.
