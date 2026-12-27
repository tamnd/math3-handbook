---
title: A random oracle
---

One oracle makes $\mathrm{P}$ and $\mathrm{NP}$ equal, and one keeps them apart. What does an oracle do that nobody has designed? In this section we toss a fair coin for each word.

::: definition def:barr-random-oracle (Random oracle) {lean="none: Mathlib has no classes defined by time"}
A [[random-oracle-set|**random oracle**]] is a random set $A \subseteq \{0, 1\}^*$: each word is in $A$ with probability $\frac12$, independently of all other words.
:::

Here a random oracle is a tool to compare complexity classes. The random oracle model of cryptography is something else: there all parties of a protocol share a random function.

## A set that is easy to guess

For $x \in \{0, 1\}^n$ with $n \geq 1$ let $W_x = \{ x \, 1^j \, 0^{n-j} : 1 \leq j \leq n \}$. These are $n$ words of length $2n$. Call $x$ a *witness* in $A$ if $W_x \subseteq A$, and let
$$ L_A = \{ 1^n : n \geq 1, \text{ some } x \in \{0, 1\}^n \text{ is a witness in } A \} . $$
A nondeterministic machine guesses $x$ and asks $n$ questions. So $L_A \in \mathrm{NP}^A$ for each $A$.

A word $x$ is a witness with probability $2^{-n}$, and there are $2^n$ words $x$ (@fig:barr-random). The sets $W_x$ are disjoint, so the events are independent.

::: figure fig:barr-random {fig=d14-barr-random width=0.6}
A random oracle on the words of length $6$ that decide if $1^3 \in L_A$. The row $x$ and the column $j$ belong to the word $x \, 1^j \, 0^{3-j}$. A filled cell is in $A$. Here only the row $x = 100$ is full, so $100$ is the only witness.
:::

::: example ex:barr-no-witness (No witness among 1024)
For $n = 10$ there are $1024$ words $x$, and each is a witness with probability $\frac{1}{1024}$. So the average number of witnesses is $1$. No witness exists with probability
$$ \left( 1 - 2^{-10} \right)^{1024} = 0.36770 \ldots , $$
near the limit $\frac1e = 0.36788 \ldots$ for large $n$. So both answers for $1^n$ are common, and a constant answer is often wrong.
:::

Let $Z_n$ be the event that there is no witness of length $n$. Its probability is $(1 - \frac1N)^N$ with $N = 2^n$. This grows with $N$, by the inequality between the arithmetic and the geometric mean for the $N + 1$ numbers $1 - \frac1N, \dots, 1 - \frac1N, 1$. So $\Pr[Z_n] \geq \frac14$ for all $n \geq 1$.

The idea of the proofs is to hide a witness. Take an oracle without a witness of length $n$, choose $x$ at random, and put all of $W_x$ into $A$. A fast machine does not notice this. But we must show that the new oracle is not a rare one.

::: lemma lem:barr-plant (Hiding a witness) {lean="none: a count of finite sets; Mathlib has no oracle machines"}
Let $n \geq 1$, and fix for all words outside of $\bigcup_x W_x$, with $|x| = n$, if they are in $A$. Let $x$ be uniform in $\{0, 1\}^n$ and independent of $A$. For each set $F$ of oracles
$$ \Pr[ A \in Z_n \text{ and } A \cup W_x \in F ] \leq \Pr[A \in F] . $$
:::

::: proof
There are $n 2^n$ words that are not fixed, so each oracle $A$ has the probability $q = 2^{- n 2^n}$. A pair $(A, x)$ has the probability $2^{-n} q$. Let $B$ be an oracle, and count the pairs with $A \in Z_n$ and $A \cup W_x = B$. The only witness of length $n$ in $B$ is $x$, so $B$ determines $x$. The set $A$ is equal to $B$ outside of $W_x$, and it contains a proper subset of $W_x$. So there are at most $2^n - 1$ pairs, and $B$ arises with probability less than $q = \Pr[A = B]$. The sum over all $B \in F$ gives the claim.
:::

## P and NP

::: theorem thm:barr-random-oracle (Bennett and Gill) {lean="none: Mathlib has no classes defined by time"}
For a random oracle $A$, $\mathrm{P}^A \neq \mathrm{NP}^A$ with probability $1$.
:::

::: proof
We show for each machine that it decides $L_A$ with probability $0$. As in @sec:phie-two-oracles there is one list $P_1, P_2, \dots$ of deterministic oracle machines with clocks that decide all sets of $\mathrm{P}^A$, for each $A$. If $\mathrm{P}^A = \mathrm{NP}^A$, then some $P_i$ with the oracle $A$ decides $L_A$. A countable union of events with probability $0$ has probability $0$, so this is enough.

*One length.* Let $P$ be a machine of the list with the polynomial time bound $p$, and let $2 \, p(n) \leq 2^n$. Fix the answers for all words outside of $\bigcup_x W_x$, with $|x| = n$. Consider two events:

- $E$: there is no witness of length $n$, and $P$ accepts $1^n$;
- $E'$: there is a witness of length $n$, and $P$ rejects $1^n$.

In both cases $P$ is wrong on $1^n$. Let $A \in Z_n$, and let $P$ reject $1^n$. The run asks at most $p(n)$ words, and each word is in at most one set $W_x$. So a random $x$ has the property that no word of $W_x$ is asked with probability at least $1 - p(n) 2^{-n} \geq \frac12$. For such an $x$ the run with the oracle $A \cup W_x$ is the same, and it rejects. But $x$ is a witness in $A \cup W_x$, so $A \cup W_x \in E'$. By @lem:barr-plant
$$ \tfrac12 \Pr[Z_n \text{ and } P \text{ rejects } 1^n] \leq \Pr[E'] . $$
So $\frac14 \leq \Pr[Z_n] \leq \Pr[E] + 2 \Pr[E']$, and $P$ is wrong on $1^n$ with probability $\Pr[E] + \Pr[E'] \geq \frac18$.

*Many lengths.* Choose $n_1 < n_2 < \dots$ with $2 \, p(n_r) \leq 2^{n_r}$ for all $r$ and $2 n_r > p(n_s)$ for all $s < r$. Let $C_r$ be the event that $P$ is right on $1^{n_r}$. For $s < r$ the event $C_s$ depends only on words of length at most $\max(p(n_s), 2 n_s) < 2 n_r$. In the step for one length with $n = n_r$ these words were fixed, and in an arbitrary way. So the bound holds under the condition $C_1 \cap \dots \cap C_{r-1}$ too: $C_r$ has the conditional probability at most $\frac78$. The product shows $\Pr[C_1 \cap \dots \cap C_r] \leq (\frac78)^r$ for each $r$. So $P$ is right on all inputs with probability $0$.
:::

All events here have a probability: a run on one input depends on finitely many words, and $\mathrm{P}^A = \mathrm{NP}^A$ is built from such events by countable unions and intersections.

## NP and coNP

::: theorem thm:barr-np-conp (NP and coNP for a random oracle) {lean="none: Mathlib has no classes defined by time"}
For a random oracle $A$, $\mathrm{NP}^A \neq \mathrm{coNP}^A$ with probability $1$.
:::

::: proof
The complement of $L_A$ is in $\mathrm{coNP}^A$. We show that a nondeterministic oracle machine $N$ with the polynomial time bound $p$ decides this complement with probability $0$. There are countably many such machines with clocks. So this is enough.

Only the step for one length changes. Now $N$ should accept $1^n$ exactly if there is no witness of length $n$. Let $E$ be the event that $A \in Z_n$ and $N$ rejects $1^n$, and let $E'$ be the event that there is a witness and $N$ accepts $1^n$. In both cases $N$ is wrong.

Let $A \in Z_n$, and let $N$ accept $1^n$. All paths together may ask exponentially many words. But one accepting path is enough, and we take the first one in the order of the choices. This path asks at most $p(n)$ words. So for a random $x$ it asks no word of $W_x$ with probability at least $\frac12$. Then it is also an accepting path for the oracle $A \cup W_x$, and $A \cup W_x \in E'$. @lem:barr-plant gives $\frac12 \Pr[Z_n \text{ and } N \text{ accepts } 1^n] \leq \Pr[E']$, and the rest is as before.
:::

This proof does not work for a machine that should accept if there *is* a witness, and it must not, since $L_A \in \mathrm{NP}^A$. A path that rejects does not decide the answer.

C. H. Bennett and J. Gill also proved that $\mathrm{P}^A = \mathrm{BPP}^A$ with probability $1$ [@bennettgill1981].

::: pitfall pit:barr-random-oracle (A random oracle is not a proof)
A statement that is true with probability $1$ for a random oracle can be false without an oracle. Take the statement "some set of $\mathrm{PSPACE}$ is not reducible to $\mathrm{TQBF}$". Without an oracle it is false (@thm:spcx-tqbf). For a random oracle it is true with probability $1$. The set $A$ is in $\mathrm{PSPACE}^A$. There are only countably many sets that are reducible to $\mathrm{TQBF}$, and $A$ is equal to one of them with probability $0$.
:::

::: check chk:barr-random-oracle
1. Compute the probability of $Z_1$ and of $Z_2$.
2. In @lem:barr-plant, why must $A$ have no witness? What could go wrong if $A$ already has five?
3. In the proof of @thm:barr-random-oracle, why is one length not enough?
:::
