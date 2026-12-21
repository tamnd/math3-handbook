---
title: What diagonalization cannot do
---

The diagonal argument separated the decidable sets from the c.e. sets, and @prop:pnp-bounded-halting-decidable used it to separate P from $\mathrm{BH}_2$. Why does it not separate P from NP? Both proofs survive if every machine may ask questions about a fixed set, and that is the obstacle.

An *oracle machine* is a Turing machine with a second tape, the query tape, and three more states $q_?$, $q_{\mathrm{yes}}$ and $q_{\mathrm{no}}$. A run has an oracle $A \subseteq \{ 0, 1 \}^*$. In the state $q_?$ the machine goes in one step to $q_{\mathrm{yes}}$ if the word on the query tape is in $A$, and to $q_{\mathrm{no}}$ if it is not. This is the register machine of @def:ahier-oracle with a query tape in place of $\mathrm{ask}$, and with a price of one step for each question. $\mathrm{P}^A$ is the class of the sets decided by oracle machines with the oracle $A$ in polynomial time. $\mathrm{NP}^A$ is defined by verifiers that are oracle machines with the oracle $A$.

::: theorem thm:pnp-baker-gill-solovay (Baker, Gill and Solovay, stated)
There are sets $A$ and $B$ with $\mathrm{P}^A = \mathrm{NP}^A$ and $\mathrm{P}^B \ne \mathrm{NP}^B$ [@baker1975].
:::

We sketch the two constructions. For $A$ we may take $\mathrm{BH}_2$, with halting in place of the answer $1$. With this oracle a machine asks in one step whether a run of $2^{n^k}$ steps halts, since $\mathrm{bin}(2^{n^k})$ has $n^k + 1$ digits. So $\mathrm{P}^A$ contains every set decided in time $2^{n^k}$ for some $k$. Conversely, a verifier with the oracle $A$ makes polynomially many queries, each answered in exponential time, and trying all certificates takes exponential time as well. So every set in $\mathrm{NP}^A$ is decided in time $2^{n^k}$ for some $k$, and $\mathrm{NP}^A \subseteq \mathrm{P}^A$. The other inclusion holds for every oracle.

For $B$ let $L_B = \{ 1^n : B \text{ has a word of length } n \}$. $L_B \in \mathrm{NP}^B$, with a word of length $n$ in $B$ as the certificate, checked by one query. $B$ is built in stages against the oracle machines $M_1, M_2, \dots$ with clocks $n^1, n^2, \dots$. At stage $i$ pick $n$ larger than every word queried so far, with $n^i < 2^n$. Run $M_i$ on $1^n$ with the part of $B$ built so far. If it answers $1$, put no word of length $n$ in $B$. If it answers $0$, put in a word of length $n$ that it did not query, which exists since it asked fewer than $2^n$ questions. Either way $M_i$ is wrong on $1^n$, and later stages do not change the answers it saw. So $L_B \notin \mathrm{P}^B$. @fig:pnp-oracles shows a stage.

::: figure fig:pnp-oracles {fig=f5-pnp-oracles width=1.0}
Left: an oracle machine, with a work tape, a query tape and the oracle answering yes or no. Right: a stage of the construction of $B$ with $n = 3$. The machine queries $3$ of the $8$ words of length $3$ and answers $0$, so a word it did not query goes into $B$.
:::

A proof *relativizes* if it stays correct when every machine in it gets the same oracle. Simulation and diagonalization relativize. A universal oracle machine runs any oracle machine, and the diagonal machine asks the oracle the questions that the machine it simulates asks. So for every $A$, the halting problem for oracle machines is not computable in $A$, the jump theorem (@thm:ahier-jump). In the same way $\mathrm{BH}_2^A \notin \mathrm{P}^A$, where $\mathrm{BH}_2^A$ is bounded halting for oracle machines with the oracle $A$.

A proof of $\mathrm{P} \ne \mathrm{NP}$ that relativizes would prove $\mathrm{P}^A \ne \mathrm{NP}^A$, which is false. A proof of $\mathrm{P} = \mathrm{NP}$ that relativizes would prove $\mathrm{P}^B = \mathrm{NP}^B$, which is false too. So simulation and diagonalization, by themselves, cannot settle P against NP. They do prove that more time decides more sets. D14 proves the time hierarchy theorem by a diagonal argument with clocks, as @thm:pnp-hierarchy states.

::: check chk:pnp-relativize
1. Why does the oracle $A = \mathrm{BH}_2$ give $\mathrm{P}^A$ every set decided in exponential time, while $\mathrm{P}$ does not contain $\mathrm{BH}_2$?
2. In the construction of $B$, why must $n$ be larger than every word queried at earlier stages?
:::
