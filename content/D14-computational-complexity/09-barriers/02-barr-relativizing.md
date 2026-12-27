---
title: Proofs that relativize
---

We now say exactly when a theorem survives the test, and we apply it to the theorems of Chapters 1 to 7.

## Statements with an oracle

::: definition def:barr-relativizing (Holds with every oracle) {lean="none: Mathlib has no classes defined by time or space"}
Let $S$ be a statement about classes that are defined by machines or circuits. For $A \subseteq \{0, 1\}^*$ let $S^A$ be the statement in which all machines and circuits of all its classes get the oracle $A$. The statement $S$ *holds with every oracle* if $S^A$ is true for each $A$. The details are as follows.

1. A machine gets a query tape and three more states, as in @def:phie-relativized. If its space is bounded, the cells of the query tape that it visits count as space.
2. A circuit gets gates for $A$. Such a gate has any number $m \geq 0$ of input nodes and gives $1$ if the word of their values is in $A$. It counts as $m + 1$ gates.
3. A reduction ($\leq_p$ or $\leq_\ell$) is computed without the oracle.
:::

A [[relativizing-proof|**proof that relativizes**]] is a proof that stays correct, line by line, if all its machines and circuits get the same oracle. This second notion is about a text, and it is not exact. We use it only in one direction: if we have a proof that relativizes, its theorem holds with every oracle.

::: proposition prop:barr-relativization (Relativization barrier) {lean="none: Mathlib has no classes defined by time"}
Neither $\mathrm{P} = \mathrm{NP}$ nor $\mathrm{P} \neq \mathrm{NP}$ holds with every oracle. So no proof that relativizes decides if $\mathrm{P} = \mathrm{NP}$.
:::

::: proof
The first statement is false with the oracle $B$ of @thm:phie-baker-gill-solovay, and the second one with $\mathrm{TQBF}$.
:::

This is the [[relativization-barrier|**relativization barrier**]]. A question has this barrier if two oracles give it two different answers. For $\mathrm{P}$ and $\mathrm{PSPACE}$ the same two oracles work. We have $\mathrm{NP}^B \subseteq \mathrm{PSPACE}^B$. And $\mathrm{PSPACE}^{\mathrm{TQBF}} = \mathrm{PSPACE}$, because the query tape counts as space, so the questions have polynomial length and a machine can compute the answers itself. For $\mathrm{NP}$ and $\mathrm{coNP}$ the first oracle is again $\mathrm{TQBF}$, and @sec:barr-random-oracle gives the second.

::: example ex:barr-hierarchy (The time hierarchy, line by line)
@sec:tihi-hierarchy lists four facts that the proof of @thm:tihi-time-hierarchy needs. Let all machines have the oracle $A$.

1. *The list of machines.* A code now also lists the query tape and its three states. It is still a finite word that can have every large length.
2. *The simulation.* The universal machine $U$ keeps the query tape of $M$ as one more work tape. When $M$ asks, $U$ copies the question to its own query tape and asks $A$. A question of length $l$ costs $M$ at least $l$ steps, because the query tape is blank after each question. So a run of $t$ steps has questions of total length at most $t$, and copying costs as much as $O(t)$ further steps of $M$. The bound for $U$ changes by a constant factor.
3. *The clock.* It runs on tapes of its own and asks nothing.
4. *The opposite answer.* This changes two states and has nothing to do with $A$.

So the theorem holds with every oracle. If the query tape kept its word after a question, the second fact would need another proof: $M$ could change one letter and ask again.
:::

## The theorems of Chapters 1 to 7

A simulation that only runs a machine step by step, or that takes it as a subroutine, stays correct with an oracle. The table goes through some of the main theorems.

| Theorem | With every oracle | Reason |
| --- | --- | --- |
| time hierarchies, @thm:tihi-time-hierarchy and @thm:tihi-ntime-hierarchy | yes | machines run other machines with a clock |
| sets between $\mathrm{P}$ and the complete sets, @thm:npcr-ladner | yes | the same, with a complete set of $\mathrm{NP}^A$ for $\mathrm{SAT}$ |
| Savitch and Immerman-Szelepcsényi, @thm:spcx-savitch and @thm:spcx-immerman-szelepcsenyi | yes | a configuration contains the query tape, so one question checks one step |
| if $\Sigma_k^p = \Pi_k^p$, the hierarchy collapses, @thm:phie-collapse | yes | quantifiers are joined; the machine is a subroutine |
| $\mathrm{BPP} \subseteq \Sigma_2^p \cap \Pi_2^p$, @thm:bppr-sigma-two | yes | the machine is a subroutine |
| $\mathrm{PH} \subseteq \mathrm{P}^{\mathrm{\#P}}$, @thm:shrp-toda | yes | certificates are joined and counted |
| each set of $\mathrm{NP}$ is reducible to $\mathrm{SAT}$, @thm:ckl-cook-levin and @thm:npcr-short-cook-levin | no | @prop:barr-fails, Part 1 |
| each set of $\mathrm{PSPACE}$ is reducible to $\mathrm{TQBF}$, @thm:spcx-tqbf | no | @prop:barr-fails, Part 1 |
| $\mathrm{DTIME}(T) \subseteq \mathrm{SPACE}(\sqrt{T \log T})$, @thm:spcx-williams | no | @prop:barr-fails, Part 2 |
| the parity is not in $\mathrm{AC}^0$, @thm:ckts-parity | no | if $A$ is the parity, one gate for $A$ is enough |

::: proposition prop:barr-fails (Three theorems that need more than a simulation) {lean="none: Mathlib has no classes defined by time or space"}
1. There is a set $A \in \mathrm{P}^A$ with neither $A \leq_p \mathrm{SAT}$ nor $A \leq_p \mathrm{TQBF}$.
2. Let $T(n) = n^2 + 2$. There is a decidable set $A$ with $\mathrm{DTIME}^A(T) \not\subseteq \mathrm{SPACE}^A(\sqrt{T \log T})$.
:::

::: proof
*Part 1.* Let $A$ be undecidable. A machine copies its input to the query tape and asks, so $A \in \mathrm{P}^A$. A set that is reducible to a decidable set is decidable, so $A$ is reducible neither to $\mathrm{SAT}$ nor to $\mathrm{TQBF}$.

*Part 2.* The idea is that a machine cannot ask a question that is longer than its space. Let $L_A = \{ 1^n : 1^{n^2} \in A \}$. On $1^n$ a machine writes $1^{n^2}$ and asks, in time $O(T)$. So $L_A \in \mathrm{DTIME}^A(T)$. Let $s(n) = \sqrt{T(n) \log T(n)}$. It grows more slowly than $n^2$.

Let $M_1, M_2, \dots$ be a list of all pairs of an oracle machine and a constant $c_i$. In stage $i$ take the least $n_i > n_{i-1}$ with $c_i \, s(n_i) < n_i^2$, where $n_0 = 0$. Run $M_i$ on $1^{n_i}$ with the present set $A$, as long as it uses at most $c_i \, s(n_i)$ cells, and stop if a configuration occurs twice. If it does not accept, put $1^{n_i^2}$ into $A$. The run asks no word as long as $1^{n_i^2}$, and all words of later stages are longer. So its answers stay correct for the final $A$, and $M_i$ does not decide $L_A$ within this space. Each stage is a finite computation, and the $n_i$ grow. So $A$ is decidable.
:::

In the three rows on machines with "no", the proof looks inside a step. The theorem of Cook and Levin writes a run as a formula, and one step touches a bounded number of letters. A question to $A$ touches the whole query tape in one step, and no bounded set of letters shows if the answer is right. This is the line that fails. For $\mathrm{TQBF}$ and for @thm:spcx-williams it is the same line.

A theorem with "no" is not weaker. It is the kind of theorem that a proof of $\mathrm{P} \neq \mathrm{NP}$ needs at least once. Shamir's theorem in Chapter 10 is a further one.

Two theorems need a remark. @thm:spcx-cook-mertz stays true if the machine $F$ that computes the tree asks an oracle, because its proof only uses $F$ as a subroutine. @thm:ckts-barrington turns circuits into programs, and with gates for $A$ it would first need a definition of a program with questions.

::: pitfall pit:barr-fixed-set (The wording counts)
"$\mathrm{SAT}$ is NP-complete" fails with some oracles because $\mathrm{SAT}$ is a fixed set. "$\mathrm{NP}$ has a complete set" holds with every oracle. The elements of a complete set of $\mathrm{NP}^A$ are triples: the code of a machine, an input $x$ and a word $1^t$. The machine with the oracle $A$ must accept $x$ on a path of at most $t$ steps.
:::

::: check chk:barr-relativizing
1. Can the set $A$ in Part 1 of @prop:barr-fails be empty? Can it be decidable?
2. Why must the query tape count as space in the row of Savitch's theorem? What could a machine with $O(\log n)$ work cells do otherwise?
3. Does "$\mathrm{NP} \subseteq \mathrm{EXP}$" hold with every oracle?
:::
