---
title: A verifier that asks
---

## The rules

::: definition def:ipsp-protocol (Verifier, prover, conversation) {lean="none: Mathlib has no machines that exchange messages"}
Let $p$ be a polynomial with $p(n) \geq 1$. A *verifier* $V$ with the bound $p$ is a deterministic machine. For an input $x$ of length $n$ it has a word $r \in \{0, 1\}^{p(n)}$ of fair coins. From $x$, $r$ and the list of the answers so far, it computes one of three things: the next question, the result "accept", or the result "reject". It makes at most $p(n)$ steps in the whole conversation. An answer that is longer than $p(n)$ is cut after $p(n)$ letters.

A *prover* $P$ is a function. It takes $x$ and the questions $q_1, \dots, q_i$ and gives the answer $a_i$.

The *conversation* of $V$ and $P$ on $x$ with the coins $r$ is the list $q_1, a_1, q_2, a_2, \dots$ that they produce, until $V$ accepts or rejects. A question with its answer is a *round*.
:::

The bound on the steps is a clock as in @lem:tihi-clock. A verifier that has not stopped after $p(n)$ steps rejects. So there are at most $p(n)$ rounds, and each question has at most $p(n)$ letters. @fig:ipsp-rounds shows the messages.

::: figure fig:ipsp-rounds {fig=d14-ipsp-rounds width=0.9}
A conversation with two rounds, read from top to bottom. The coins stay on the side of the verifier.
:::

Three points of the definition matter. The coins are *private*: the prover sees the questions, but not $r$. The prover remembers all earlier questions, and also its own answers, since it can compute them again. And there is no bound on the time for $P$. A prover may even be a function that no machine computes. A prover that tosses coins of its own does not do better than the best function, because its chance is an average over functions.

For fixed $V$, $P$ and $x$ the probability that $V$ accepts is a count: the number of $r \in \{0, 1\}^{p(n)}$ with an accepting conversation, divided by $2^{p(n)}$.

::: definition def:ipsp-class (The class IP) {lean="none: Mathlib has no interactive proofs"}
A set $A$ is in the [[complexity-class-ip|**class IP**]], written $\mathrm{IP}$, if there is a verifier $V$ with these two properties.

1. *Completeness.* There is a prover $P$ such that for each $x \in A$ the verifier accepts $x$ with probability at least $\frac23$ in the conversation with $P$.
2. *Soundness.* For each $x \notin A$ and for each prover $P^*$, the verifier accepts $x$ with probability at most $\frac13$ in the conversation with $P^*$.
:::

The prover in Part 1 is called the *honest prover*. C9 Cryptography, Chapter 9, uses the same kind of conversation for another aim. There completeness has probability $1$, and the soundness error is a function of $n$.

::: pitfall pit:ipsp-soundness (Test the verifier against liars)
A program that plays $V$ against the honest prover tests completeness only. Soundness speaks about each function $P^*$. A liar does not have to send polynomials, permutations or numbers of the form that the text describes. So a verifier must check the form of each answer before it uses it.
:::

## Conversations without coins

::: proposition prop:ipsp-deterministic (Without coins the class is NP) {lean="none: a statement about interactive machines"}
A set is in $\mathrm{NP}$ if and only if it is in $\mathrm{IP}$ with a verifier that ignores its coins.
:::

::: proof
Let $A \in \mathrm{NP}$. The verifier asks one empty question, takes the answer as a certificate, and checks it. The error is $0$.

Conversely, let $V$ ignore its coins. Then each conversation is accepted with probability $0$ or $1$. So $x \in A$ if and only if there is a list of answers $a_1, a_2, \dots$ with which $V$ accepts. The list is a certificate: it has at most $p(n)$ words of length at most $p(n)$, and a deterministic machine plays $V$ with these answers.
:::

So questions are of no use to a verifier whose questions can be computed in advance. The power comes from the coins.

## Repeated runs

::: proposition prop:ipsp-repeat (Small error) {lean="none: Mathlib has no interactive proofs"}
Let $A \in \mathrm{IP}$ and let $q$ be a polynomial with $q(n) \geq 1$. Then there is a verifier for $A$ whose error is at most $2^{-q(n)}$ for each input of length $n$, both for the honest prover and for each other prover.
:::

::: proof
The new verifier runs $V$ for $k = 12 q(n)$ times, one run after the other, each time with new coins. It accepts if more than $\frac k2$ runs accept. The honest prover treats each run as if it were the first.

*A liar.* Let $x \notin A$. A prover may use in run $i$ what it has seen in the earlier runs, so the runs need not be independent. Let $X_i$ be $1$ if run $i$ accepts, and $0$ otherwise. Fix all coins of the runs $1, \dots, i - 1$. Then the conversation before run $i$ is fixed, and in run $i$ the prover is a fixed function of the questions of this run. That is one of the provers in Part 2 of @def:ipsp-class. So under this condition $X_i = 1$ has probability at most $\frac13$, and the mean of $2^{X_i}$ is at most $1 + \frac13 = \frac43$. This holds for all values of the earlier coins. So we can take the factors away one after the other, the last one first, and get for $S = X_1 + \dots + X_k$
$$ \mathbb{E} \bigl[ 2^{S} \bigr] \leq \Bigl( \frac43 \Bigr)^k . $$
By Markov's inequality (@thm:markov-inequality)
$$ \Pr \Bigl[ S \geq \frac k2 \Bigr] \leq \Bigl( \frac43 \Bigr)^k 2^{-k/2} = \Bigl( \frac89 \Bigr)^{k/2} = \Bigl( \frac89 \Bigr)^{6 q(n)} < 2^{-q(n)} , $$ {#eq:ipsp-repeat}
since $\bigl( \frac89 \bigr)^6 = 0.493\ldots < \frac12$.

*The honest prover.* Let $x \in A$. The same computation with the number of runs that reject gives the same bound for the probability that at least $\frac k2$ runs reject.
:::

## The best prover

How well can a prover do? This is a game between chance and one player. A small case shows how to compute its value.

::: example ex:ipsp-game (A verifier with two coins)
The verifier has the coins $b$ and $c$. It sends the question $q = bc$, the product. It accepts if the answer is $b$.

The question $1$ comes only from the coins $11$, and the answer $1$ is right. The question $0$ comes from $00$, $01$ and $10$. The answer $0$ is right for two of these words, and the answer $1$ for one of them. So the best prover is right for $1 + 2 = 3$ words out of $4$. @fig:ipsp-game-tree shows the tree. At a question the numbers of the branches are added, since chance selects the branch. At an answer the prover takes the maximum.
:::

::: figure fig:ipsp-game-tree {fig=d14-ipsp-game-tree width=0.95}
The game of @ex:ipsp-game. Each leaf has the number of coin words that lead to it and are accepted. The heavy branches are the choices of the best prover, and the value of the game is $\frac34$.
:::

::: proposition prop:ipsp-in-pspace (IP is in PSPACE) {lean="none: Mathlib has no interactive proofs and no space classes"}
$\mathrm{IP} \subseteq \mathrm{PSPACE}$. Moreover, for each verifier there is a prover that reaches the largest probability of acceptance for each input, and a machine computes its answers in polynomial space.
:::

::: proof
Fix $V$ and $x$, and put $p = p(n)$. A *history* is a list $h = (q_1, a_1, \dots, q_i, a_i)$ of questions and answers of length at most $p$, also with $i = 0$. A coin word $r$ *fits* $h$ if $V$ with the coins $r$ asks exactly $q_1, \dots, q_i$ when it gets the answers $a_1, a_2, \dots$. Let $N(h)$ be the largest number of coin words that fit $h$ and lead to acceptance if a prover continues the conversation from $h$. The maximum exists: answers are cut after $p$ letters and there are at most $p$ rounds, so only finitely many functions differ in their effect on $x$.

Let $c(h)$ be the number of coin words that fit $h$ and with which $V$ accepts at once after $h$. We claim
$$ N(h) = c(h) + \sum_{q} \max_{a} N(h, q, a) , $$ {#eq:ipsp-tree}
where $q$ and $a$ run through all words of length at most $p$. Each coin word that fits $h$ makes $V$ stop or ask one question $q$. These cases exclude each other. After different questions the prover may give answers that have nothing to do with each other. So the maximum of the sum is the sum of the maxima.

*Space.* The recursion @eq:ipsp-tree has depth at most $p$. Each level stores $h$, $q$, $a$, a partial sum and a maximum. The numbers are at most $2^p$, so they have at most $p + 1$ bits. The machine finds $c(h)$ by running $V$ with all coin words, one after the other. So polynomial space is enough, and all numbers are exact.

*The class.* Let $V$ be a verifier for $A$. Then $x \in A$ if and only if $3 N(h_0) \geq 2 \cdot 2^p$ for the empty history $h_0$.

*The prover.* After the history $h$ and the question $q$ the prover answers with the first word $a$ for which $N(h, q, a)$ is largest. By @eq:ipsp-tree and induction it reaches $N(h_0)$. It computes its own earlier answers again to know $h$.
:::

Chance and the prover alternate as the quantifiers $\forall$ and $\exists$ do in a formula of $\mathrm{TQBF}$ (@sec:spcx-tqbf). Only here $\forall$ becomes a sum. In @sec:ipsp-shamir we go the other way, from quantifiers to a conversation.

The proofs of this section relativize (@def:phie-relativized). If $V$ has an oracle $A$, then @prop:ipsp-in-pspace gives $\mathrm{IP}^A \subseteq \mathrm{PSPACE}^A$, since a machine in polynomial space with the oracle $A$ can play $V$.

::: check chk:ipsp-protocols
1. In which place of @def:ipsp-class does the prover depend on $x$, and why does nobody have to compute it?
2. Why is the bound in @eq:ipsp-repeat true even if the prover learns all coins of the runs that are over?
3. Compute the value of the game in @ex:ipsp-game if the verifier sends $q = b + c$, a number from $0$ to $2$, and still wants $b$.
:::
