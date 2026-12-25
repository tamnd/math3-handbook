---
title: coNP and what is open
---

## The class coNP

A certificate proves a yes answer. For CLIQUE a no answer, "$G$ has no clique of $k$ vertices", has no obvious short proof. A list of all sets of $k$ vertices, each with a missing edge, is too long. The no answers form a class of their own. For a problem $L$, let $\overline L = \{0, 1\}^* \setminus L$ be its complement.

::: definition def:npc-class-conp (The class coNP)
The **class coNP** is the set of the decision problems $L$ such that $\overline L \in \mathrm{NP}$.
:::

::: lean def:npc-class-conp
:::

So $L \in \mathrm{coNP}$ when its no instances have certificates that a verifier checks in polynomial time. The graphs with no Hamiltonian cycle form a problem in coNP. So do the primes, since their complement, the composites and the strings that are not numbers in the right form, is in NP. A problem is coNP-complete if it is in coNP and every problem in coNP reduces to it. Since $x \in A \iff f(x) \in B$ is the same as $x \in \overline A \iff f(x) \in \overline B$, a reduction from $A$ to $B$ is also one from $\overline A$ to $\overline B$. So the complement of an NP-complete problem is coNP-complete. The graphs with no Hamiltonian cycle are an example, once Chapter 12 shows that HAM-CYCLE is NP-complete.

P is closed under complements: a machine for $L$ with the answers exchanged decides $\overline L$. So $\mathrm{P} = \mathrm{coP} \subseteq \mathrm{coNP}$, and
$$
\mathrm{P} \subseteq \mathrm{NP} \cap \mathrm{coNP} .
$$
If $\mathrm{P} = \mathrm{NP}$, then $\mathrm{NP} = \mathrm{coNP}$ (@exr:npc-p-np-conp). Whether $\mathrm{NP} = \mathrm{coNP}$ is also open. If an NP-complete problem were in coNP, then $\mathrm{NP} = \mathrm{coNP}$. So a problem in $\mathrm{NP} \cap \mathrm{coNP}$ is not expected to be NP-complete.

@fig:npc-landscape draws the classes as they are believed to be. Some problems in $\mathrm{NP} \cap \mathrm{coNP}$ have algorithms in polynomial time that were hard to find. The primes are one of them, as the next part shows. A problem in $\mathrm{NP} \cap \mathrm{coNP}$ for which no such algorithm is known is factoring, in the decision form "does $x$ have a prime factor at most $d$?". A yes certificate is such a factor, and a no certificate is the full factorization of $x$ with certificates that the factors are prime, as in the Link section at the end of the chapter.

::: figure fig:npc-landscape {fig=d12-npc-landscape width=1.0}
The classes P, NP and coNP, drawn under the guess that $\mathrm{P} \ne \mathrm{NP}$. The shaded bands hold the NP-complete and the coNP-complete problems. P lies in $\mathrm{NP} \cap \mathrm{coNP}$. Factoring is in $\mathrm{NP} \cap \mathrm{coNP}$, and whether it is in P is not known.
:::

## The open problem

The question whether $\mathrm{P} = \mathrm{NP}$ is the **P versus NP problem**. S. A. Cook stated it in 1971 [@cook1971], and it is one of the central open questions of mathematics. A proof that $\mathrm{P} \ne \mathrm{NP}$ would show that the NP-complete problems have no algorithms in polynomial time. A proof that $\mathrm{P} = \mathrm{NP}$ would make every certificate as easy to find as to check, up to a polynomial. L. Fortnow surveys the question and the attempts to settle it [@fortnow2009]. @fig:npc-landscape shows the picture that most researchers expect.

Three results limit what is possible.

- R. E. Ladner proved in 1975: if $\mathrm{P} \ne \mathrm{NP}$, then there are problems in NP that are neither in P nor NP-complete [@ladner1975]. So $\mathrm{P} \ne \mathrm{NP}$ would not split NP into two parts.
- T. Baker, J. Gill and R. Solovay proved in 1975 that there are oracles $A$ and $B$ with $\mathrm{P}^A = \mathrm{NP}^A$ and $\mathrm{P}^B \ne \mathrm{NP}^B$ [@baker1975]. Here a machine with the oracle $A$ may ask in one step whether a string is in $A$. A proof that works for machines with any oracle cannot settle the question. Most proofs of this chapter, such as simulations and the search through all certificates, work with any oracle.
- M. Agrawal, N. Kayal and N. Saxena proved in 2004 that the primes are in P [@agrawal2004]. The primes had been known to be in $\mathrm{NP} \cap \mathrm{coNP}$ since 1975, and the proof that they are in P took almost 30 more years.

The third result shows that a problem in $\mathrm{NP} \cap \mathrm{coNP}$ can turn out to be in P. The first shows that if $\mathrm{P} \ne \mathrm{NP}$, then some problems lie strictly between P and the NP-complete problems. Which natural problems lie there is not known.

::: check chk:npc-conp
1. Give a short certificate for the no answer of the instance $(2, 4, 6;\ 5)$ of SUBSET-SUM. Why does this not show that SUBSET-SUM is in coNP?
2. Show that a problem $L$ is in coNP if and only if $\overline L \le_p \text{CLIQUE}$, once CLIQUE is known to be NP-complete.
3. Which of P, NP and coNP is the problem "$G$ has no clique of $k$ vertices" known to be in?
:::
