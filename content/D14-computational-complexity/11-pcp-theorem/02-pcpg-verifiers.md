---
title: Proofs of which you read three bits
---

## Coins and places

::: definition def:pcpg-verifier (PCP verifier) {lean="none: Mathlib has no probabilistic machines"}
Let $r, q \colon \mathbb{N} \to \mathbb{N}$ be functions with values at most a polynomial in $n$, and let a machine compute them from $1^n$ in time polynomial in $n$. A [[pcp-verifier|**PCP verifier**]] $V$ with $r$ coins and $q$ questions is a deterministic machine that runs in time polynomial in $n = |x|$. It gets the input $x$ and a word $\rho \in \{0, 1\}^{r(n)}$ of fair coins. Without seeing the proof, it writes a list of $q(n)$ *places*, which are positive integers in binary. Then it receives the bits of the *proof* $\pi \colon \{1, 2, 3, \dots\} \to \{0, 1\}$ at these places, and it accepts or rejects.

The class $\mathrm{PCP}(r, q)$ has all sets $A$ for which there is such a verifier with these two properties.

1. *Completeness.* If $x \in A$, then there is a proof $\pi$ that $V$ accepts for all coins.
2. *Soundness.* If $x \notin A$, then $V$ rejects each proof with probability at least $\frac12$.
:::

@fig:pcpg-verifier shows a run. The proof is an infinite word for convenience only. A verifier can look at no more than $q(n) \, 2^{r(n)}$ places for one $x$, and nobody has to write the other bits. The verifier may ask for the same place twice, so it can always fill up its list to exactly $q(n)$ places.

::: figure fig:pcpg-verifier {fig=d14-pcpg-verifier width=0.95}
A run of a verifier with three questions. The input and the coins fix the three places. The answer depends on the input, the coins and the three bits.
:::

We write $\mathrm{PCP}(O(\log n), O(1))$ for the union of the classes $\mathrm{PCP}(c \lceil \log_2 (n + 2) \rceil, c)$ over all constants $c \geq 1$, and $\mathrm{PCP}(\mathrm{poly}(n), O(1))$ for the union of the classes $\mathrm{PCP}(n^c + c, c)$.

*Places that depend on answers.* Our verifier fixes all places before it reads. Let a verifier choose each place after it has seen the earlier bits, with $q$ questions. For fixed $x$ and $\rho$ its questions form a binary tree with at most $2^q - 1$ places. A verifier of our kind can ask for all of them. So for a constant $q$ both kinds give the same class $\mathrm{PCP}(O(\log n), O(1))$, and the price is the factor $\frac{2^q - 1}{q}$ in the number of questions.

*A smaller error.* Run $V$ for $k$ times with new coins and accept if all runs accept. This costs $k \, r(n)$ coins and $k \, q(n)$ questions. A false claim passes with probability at most $2^{-k}$, since the proof is the same word in all runs and the runs are independent. In the same way, if $V$ rejects false claims only with probability at least $\eta > 0$, then $\lceil 1/\eta \rceil$ runs bring the error below $\frac12$, because $(1 - \eta)^{1/\eta} \leq e^{-1} < \frac12$.

::: proposition prop:pcpg-in-np (Such proofs are certificates) {lean="none: Mathlib has no probabilistic machines"}
$\mathrm{PCP}(O(\log n), O(1)) \subseteq \mathrm{NP}$.
:::

::: proof
Let $V$ have $r(n) = c \lceil \log_2(n + 2) \rceil$ coins and $c$ questions. There are $2^{r(n)} \leq (2n + 4)^c$ coin words. A certificate for $x$ is a list of pairs of a place and a bit, with each place that $V$ can ask for exactly once. It has at most $c \, (2n + 4)^c$ pairs of polynomial length. A machine in polynomial time runs $V$ with all coin words, takes the bits from the list, and checks that $V$ accepts each time. If $x \in A$, such a list exists by completeness. If $x \notin A$, then each list makes $V$ reject for at least half of the coin words.
:::

The [[pcp-theorem|**PCP theorem**]] is the other inclusion: $\mathrm{NP} \subseteq \mathrm{PCP}(O(\log n), O(1))$. We prove it in @sec:pcpg-proof as @thm:pcpg-main.

## A gap

The verifier turns into a statement about formulas if we write down what it does for each word of coins.

::: definition def:pcpg-csp (Constraint satisfaction, gap problem) {lean="none: only used for a problem on words"}
Let $q \geq 1$. An instance $I$ of a [[constraint-satisfaction-problem|**constraint satisfaction problem**]] with $q$ bits in each constraint has $v \geq 1$ variables with values in $\{0, 1\}$ and a list of $m \geq 1$ *constraints*. A constraint is a list of $q$ variables, which may repeat, and a set of accepted words in $\{0, 1\}^q$, written as a table with $2^q$ bits. The number $\mathrm{val}(I)$ is the largest part of the constraints that one assignment satisfies.

A [[promise-problem|promise problem]] is a pair $(Y, N)$ of disjoint sets of words. It is $\mathrm{NP}$-hard if for each $A \in \mathrm{NP}$ there is a function $f$, computed in polynomial time, with $f(x) \in Y$ for $x \in A$ and $f(x) \in N$ for $x \notin A$. For $0 < \varepsilon < 1$ the [[gap-problem|**gap problem**]] with $q$ bits and the gap $\varepsilon$ is the promise problem with
$$ Y = \{ I : \mathrm{val}(I) = 1 \} , \qquad N = \{ I : \mathrm{val}(I) \leq 1 - \varepsilon \} . $$ {#eq:pcpg-gap}
:::

Nothing is required for instances between $Y$ and $N$. A machine that decides on $Y$ and $N$ correctly in polynomial time may do on them what it likes. If the gap problem is $\mathrm{NP}$-hard and such a machine exists, then $\mathrm{P} = \mathrm{NP}$. In @fig:pcpg-gap the reduction sends members to one end of the line and leaves an empty part between them and the others.

::: figure fig:pcpg-gap {fig=d14-pcpg-gap width=0.95}
A reduction to a gap problem. The words outside $A$ land at values of at most $1 - \varepsilon$, and no word lands in the empty part.
:::

::: theorem thm:pcpg-equivalence (Two forms of the PCP theorem) {lean="none: Mathlib has no probabilistic machines"}
The following are equivalent.

1. $\mathrm{NP} \subseteq \mathrm{PCP}(O(\log n), O(1))$.
2. There are $q \geq 1$ and $0 < \varepsilon < 1$ such that the gap problem with $q$ bits and the gap $\varepsilon$ is $\mathrm{NP}$-hard.
:::

::: proof
*From a verifier to a gap.* Take one $\mathrm{NP}$-complete set $L$, say $3$-SAT. By Statement 1 it has a verifier with $c \lceil \log_2(n + 2) \rceil$ coins and $c$ questions. Put $q = c$. For the input $x$ a machine writes an instance $I_x$. It runs through the coin words $\rho$, of which there is a polynomial number. For each one it computes the list of the $q$ places, and it runs the verifier with each of the $2^q$ possible answers. So it finds one constraint. The variables are the places that occur, with new numbers.

An assignment is a proof, as far as it can be read. The part of the satisfied constraints is the probability that the verifier accepts it. So $\mathrm{val}(I_x) = 1$ for $x \in L$, and $\mathrm{val}(I_x) \leq \frac12$ for $x \notin L$. For another set $A \in \mathrm{NP}$, first reduce $A$ to $L$. Hence the gap problem with $q$ bits and the gap $\frac12$ is $\mathrm{NP}$-hard. The number $q$ is one number for all of $\mathrm{NP}$, because we used only one verifier.

*From a gap to a verifier.* Let $A \in \mathrm{NP}$, and let $f$ be the reduction of $A$ to the gap problem. The instance $f(x)$ has $m$ constraints, and $m \leq p(n)$ for a polynomial $p$ with $p(n) \geq 1$ that depends only on the running time of $f$. Let $\ell(n)$ be the least number with $2^{\ell(n)} \geq p(n)$. The proof is an assignment for $f(x)$. One run of the verifier takes $\ell(n)$ coins, reads them as a number $\rho$ from $0$ to $2^{\ell(n)} - 1$, and checks the constraint with the number $\rho \bmod m$, counted from $0$.

If $x \in A$, the best assignment is accepted for all coins. Let $x \notin A$. Each constraint belongs to at least $\lfloor 2^{\ell} / m \rfloor$ of the coin words, and this is at least $\frac{2^\ell}{2m}$ because $2^\ell / m \geq 1$. At least $\varepsilon m$ constraints are violated, so one run rejects with probability at least $\frac{\varepsilon}{2}$. By the remark on repeated runs, $\lceil 2 / \varepsilon \rceil$ runs have an error below $\frac12$. This is a constant number of runs. So the verifier has $O(\log n)$ coins, exactly $\lceil 2 / \varepsilon \rceil \, \ell(n)$, and $\lceil 2 / \varepsilon \rceil \, q$ questions.
:::

To meet the exact form of our definition, the verifier takes $c \lceil \log_2(n + 2) \rceil$ coins with a large $c$ and ignores the coins that it does not need.

The first form is about reading, and the second about the difficulty of an approximation. The gap amplification works with the second form, and @sec:pcpg-proof translates its result back into a verifier. Only @sec:pcpg-exponential speaks about a verifier directly.

::: pitfall pit:pcpg-first-proof (The proof is written before the coins fall)
The person who writes $\pi$ knows the verifier and the input, but not the coins. In Chapter 10 a prover answered after it had seen a question, and it could answer the same question in two ways. A written proof cannot do this. That is why one place may be read in many different runs and always holds the same bit.
:::

::: check chk:pcpg-verifiers
1. A verifier has $10$ coins and $3$ questions. How many places of the proof can matter for one input?
2. A verifier with $3$ questions chooses each place after it has seen the earlier bits. How many places does it need if it must fix them at once?
3. Let $x \in A$. Which value has $\mathrm{val}(I_x)$ in the proof of @thm:pcpg-equivalence, and where was completeness $1$ used?
:::
