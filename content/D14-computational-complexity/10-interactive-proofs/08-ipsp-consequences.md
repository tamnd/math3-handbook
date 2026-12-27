---
title: What follows
---

## The prover as a circuit

The best prover for a set in $\mathrm{PSPACE}$ needs only polynomial space (@prop:ipsp-in-pspace). If such computations have small circuits, the whole prover fits into one message.

::: theorem thm:ipsp-pspace-ma (Small circuits for PSPACE) {lean="none: Mathlib has no circuits of polynomial size and no such classes"}
If $\mathrm{PSPACE} \subseteq \mathrm{P/poly}$, then $\mathrm{PSPACE} = \mathrm{MA}$.
:::

::: proof
*MA is in PSPACE.* Merlin's message is an answer to an empty question. So $\mathrm{MA} \subseteq \mathrm{IP}$, and @prop:ipsp-in-pspace applies.

*PSPACE is in MA.* Let $A \in \mathrm{PSPACE}$. By @thm:ipsp-shamir there is a verifier $V$ for $A$ with a bound $p$ and with completeness $1$. Let $P$ be a best prover for $V$ that works in polynomial space. Consider the set $B$ of all tuples of an input $x$, a list $h$ of questions, a number $i \leq p(|x|)$ and a sign $\sigma \in \{0, 1\}$ with this property: the answer of $P$ to $h$ has at least $i$ letters, and if $\sigma = 1$, its letter number $i$ is $1$. Then $B \in \mathrm{PSPACE}$. For inputs $x$ of length $n$ we write all these tuples as words of the same length $\ell(n)$, a polynomial in $n$.

By assumption $B$ has circuits of polynomial size. Merlin sends a circuit $C$ for the length $\ell(n)$. Arthur tosses the coins of $V$ and plays both sides: he runs $V$, and he finds the letters of each answer with $C$. He accepts if $V$ accepts.

If $x \in A$, the right circuit plays $P$, and Arthur accepts with probability $1$. If $x \notin A$, let Merlin send any circuit. It is fixed before the coins are tossed, so with it Arthur plays some function of the questions. That is a prover for $V$. So Arthur accepts with probability at most $\frac13$.
:::

By @thm:ckts-karp-lipton the assumption already gives $\mathrm{PH} = \Sigma_2^p$. The new conclusion says more: all of $\mathrm{PSPACE}$ then has proofs that are written down once and checked with coins. The power of the prover matters here. In Karp and Lipton's theorem a circuit for $\mathrm{SAT}$ can be checked, because it can be made to show an assignment. For $\mathrm{PSPACE}$ the interactive proof is the check.

## An oracle without interactive proofs

Three years after interactive proofs were defined, L. Fortnow and M. Sipser gave an oracle for which $\mathrm{coNP}$ has none [@fortnowsipser1988]. For an oracle $A$ the verifiers for $\mathrm{IP}^A$ are the machines of @def:ipsp-protocol with a query tape for $A$. A prover is any function, so it may know all of $A$.

::: theorem thm:ipsp-fortnow-sipser (Fortnow, Sipser) {lean="none: Mathlib has no oracle machines with clocks"}
There is a set $A$ with $\mathrm{coNP}^A \not\subseteq \mathrm{IP}^A$.
:::

The idea: a prover says that $A$ has no word of length $n$. It may know everything, but the verifier sees only the few words that it asks itself. If we add one word that is almost never asked, the conversation is almost always the same.

::: proof
For each set $A$ let $L_A = \{ 1^n : A \text{ has no word of length } n \}$. Then $L_A \in \mathrm{coNP}^A$, since a word of length $n$ in $A$ is a certificate for $1^n \notin L_A$. We build $A$ such that no verifier with the oracle $A$ is a verifier for $L_A$.

*The list.* As in @sec:phie-two-oracles there is a list $V_1, V_2, \dots$ of all verifiers with an oracle, each with a clock $p_i(n) = n^i + i$. The clock bounds the coins, the steps and so also the number and the length of the questions to the oracle, all in the whole conversation. Each verifier appears in the list with some clock that is large enough for it.

*The stages.* Start with $A_0 = \emptyset$. In stage $i \geq 1$ choose a number $n_i$ such that
$$ n_i > n_{i-1} , \qquad n_i > p_j(n_j) \text{ for all } j < i , \qquad 3 \, p_i(n_i) < 2^{n_i} , $$ {#eq:ipsp-stage}
where $n_0 = 0$. The set $A_{i-1}$ so far is finite and has no word of length $n_i$ or more. Let $V_i$ run on $x = 1^{n_i}$ with the oracle $A_{i-1}$.

*Case 1.* For no prover does $V_i$ accept $x$ with probability at least $\frac23$. Put $A_i = A_{i-1}$.

*Case 2.* There is such a prover $P$. We fix this function. For a word $w$ of length $n_i$ let $\pi(w)$ be the probability that $V_i$ asks the oracle for $w$ in its conversation with $P$. In each conversation $V_i$ asks at most $p_i(n_i)$ words. So the sum of all $\pi(w)$ is at most $p_i(n_i)$, and some $w$ has $\pi(w) \leq p_i(n_i) / 2^{n_i} < \frac13$. Put $A_i = A_{i-1} \cup \{w\}$.

*The result.* Let $A = \bigcup_i A_i$. In later stages only words of length at least $n_{i+1} > p_i(n_i)$ are added, and $V_i$ on $1^{n_i}$ cannot ask for them. So its conversations with the oracle $A$ are those with the oracle $A_i$.

In case 1, $A$ has no word of length $n_i$. So $1^{n_i} \in L_A$, but no prover convinces $V_i$ with probability $\frac23$. Completeness fails.

In case 2, $A$ has the word $w$, so $1^{n_i} \notin L_A$. Take the same prover $P$, and any coin word for which $w$ is not asked with the oracle $A_{i-1}$. With $A_i$ each oracle answer is the same, so each question to $P$ is the same, and the result too. So $V_i$ accepts $1^{n_i}$ with probability more than $\frac23 - \frac13 = \frac13$. Soundness fails.

No verifier with the oracle $A$ is right for $L_A$, so $L_A \notin \mathrm{IP}^A$.
:::

A proof of $\mathrm{coNP} \subseteq \mathrm{IP}$ that relativizes would hold for this $A$ too. So the proofs in @sec:ipsp-sum-check and @sec:ipsp-shamir do not relativize, and no change of wording will make them do so. There is no contradiction to @prop:ipsp-algebrizes. For this $A$ and an extension $\tilde{A}$, a verifier with $\tilde{A}$ has a protocol for $L_A$. One question at a random point of a large field depends on all $2^n$ words of the length $n$ at once.

::: check chk:ipsp-consequences
1. In the proof of @thm:ipsp-pspace-ma, why must Merlin send the circuit before the coins are tossed?
2. Where does the proof of @thm:ipsp-fortnow-sipser use that the prover $P$ does not change when $w$ is added?
3. Is $\overline{L_A} \in \mathrm{IP}^A$ for each $A$?
:::
