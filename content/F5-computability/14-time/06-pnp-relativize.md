---
title: What diagonalization cannot do
---

The diagonal argument separated the decidable sets from the c.e. sets, and P from $\mathrm{BH}_2$. It does not separate P from NP, because both proofs survive when every machine may ask questions about a fixed set.

An *oracle machine* is a Turing machine with a second tape, the query tape, and three more states $q_?$, $q_{\mathrm{yes}}$ and $q_{\mathrm{no}}$. A run has an oracle $A \subseteq \{ 0, 1 \}^*$. From $q_?$ the machine goes in one step to $q_{\mathrm{yes}}$ if the word on the query tape is in $A$, and to $q_{\mathrm{no}}$ if not. This is the oracle machine of @def:ahier-oracle with a query tape in place of $\mathrm{ask}$. $\mathrm{P}^A$ and $\mathrm{NP}^A$ are defined as P and NP with oracle machines and the oracle $A$.

::: theorem thm:pnp-baker-gill-solovay (Baker, Gill and Solovay, stated)
There are sets $A$ and $B$ with $\mathrm{P}^A = \mathrm{NP}^A$ and $\mathrm{P}^B \ne \mathrm{NP}^B$ [@baker1975].
:::

We sketch the two oracles (@fig:pnp-oracles). For $A$ take $\mathrm{BH}_2$, for machines that halt in place of answering $1$. A machine asks in one step whether a run of $2^{n^k}$ steps halts, since $\mathrm{bin}(2^{n^k})$ has $n^k + 1$ digits. So $\mathrm{P}^A$ contains every set decided in time $2^{n^k}$ for some $k$. A verifier with the oracle $A$ makes polynomially many queries, each answered in exponential time, and trying all certificates takes exponential time too. So $\mathrm{NP}^A \subseteq \mathrm{P}^A$.

For $B$ let $L_B = \{ 1^n : B \text{ has a word of length } n \}$, which is in $\mathrm{NP}^B$ with one query. $B$ is built in stages against the oracle machines $M_i$ with clocks $n^i$. At stage $i$ pick $n$ larger than every word queried so far, with $n^i < 2^n$, and run $M_i$ on $1^n$. If it answers $1$, put no word of length $n$ in $B$. If it answers $0$, put in a word of length $n$ that it did not query. Either way $M_i$ is wrong on $1^n$, so $L_B \notin \mathrm{P}^B$ (@exr:pnp-baker1975).

::: figure fig:pnp-oracles {fig=f5-pnp-oracles width=1.0}
The same oracle machine attached to the two oracles of @thm:pnp-baker-gill-solovay. With $A = \mathrm{BH}_2$ one query settles a run of exponential length, and $\mathrm{P}^A = \mathrm{NP}^A$. With $B$ built in stages, $1^n \in L_B$ is hidden among the $2^n$ words of length $n$, and $\mathrm{P}^B \ne \mathrm{NP}^B$.
:::

A proof *relativizes* if it stays correct when every machine in it gets the same oracle. Simulation and diagonalization relativize: the universal machine passes the queries on. So for every $A$ the halting problem for oracle machines is not computable in $A$ (@thm:ahier-jump), and bounded halting in binary for oracle machines is not in $\mathrm{P}^A$. A relativizing proof of $\mathrm{P} \ne \mathrm{NP}$ would prove $\mathrm{P}^A \ne \mathrm{NP}^A$, and one of $\mathrm{P} = \mathrm{NP}$ would prove $\mathrm{P}^B = \mathrm{NP}^B$. So simulation and diagonalization, by themselves, cannot settle P against NP. D14 shows what they can prove.

::: check chk:pnp-relativize
1. Why does $\mathrm{P}^{\mathrm{BH}_2}$ contain $\mathrm{BH}_2$, while P does not?
2. In the construction of $B$, why must $n$ be larger than every word queried at earlier stages?
:::
