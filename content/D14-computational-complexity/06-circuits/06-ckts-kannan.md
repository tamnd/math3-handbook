---
title: Lower bounds from a collapse
---

The Karp-Lipton theorem speaks about a case that probably does not occur. But one can use it for theorems without a condition. First we extend its idea to exponential time.

::: theorem thm:ckts-meyer (Meyer) {lean="none: Mathlib has no Boolean circuits and no time classes"}
If $\mathrm{EXP} \subseteq \mathrm{P/poly}$, then $\mathrm{EXP} = \Sigma_2^p$.
:::

The table of a machine for $\mathrm{EXP}$ has exponentially many entries. If a small circuit computes them, then we can guess the circuit and test all entries with one quantifier "for all". Karp and Lipton published this theorem of A. R. Meyer in their paper.

::: proof
*The table.* Let $A \in \mathrm{EXP}$. By @prop:tihi-one-tape a machine $M$ of F5 with one tape decides $A$ in at most $t = 2^{n^k + k}$ steps, for some $k \geq 1$. Let $R(i, j)$ be the entries of its table on $x$, for $0 \leq i \leq t$ and $|j| \leq t$, coded with $w$ bits, and let $F$ be the function that gives an entry from the three entries above it, as in the proof of @lem:ckts-table.

*The set of all bits.* Let $B$ be the set of all $\langle x, i \, j \, v \rangle$ such that the bit number $v$ of $R(i, j)$ is $1$. Here $i$, $j + t$ and $v$ are written with fixed numbers of digits that depend only on $n$. These words have a length $m$ that is polynomial in $n$ and depends only on $n$. A machine that runs $M$ for $i$ steps decides $B$ in time $2^{n^{k'} + k'}$ for some $k'$, so $B \in \mathrm{EXP}$. By the hypothesis there is a polynomial $p$ such that a circuit with at most $p(n)$ gates decides $B$ for the length $m$.

*The formula.* A circuit $C$ with $m$ inputs claims a table: let $R_C(i, j)$ be the word of the $w$ values $C(\langle x, i \, j \, v \rangle)$. Then $x \in A$ exactly if there is a circuit $C$ with at most $p(n)$ gates such that for all $i$ and $j$:

1. $R_C(0, j)$ is the right entry of row $0$ for the input $x$;
2. $R_C(i, j) = F \big( R_C(i - 1, j - 1), R_C(i - 1, j), R_C(i - 1, j + 1) \big)$ if $i \geq 1$, where entries outside of the table are blank;
3. $R_C(t, j)$ does not have the head in a state or on a symbol that means "no".

If $x \in A$, then a circuit for $B$ passes all tests. Conversely, let $C$ pass them. By 1, 2 and induction on $i$, we have $R_C = R$. The run has halted after $t$ steps, so row $t$ contains the head in one cell, and by 3 the answer is yes. For given $C$, $i$ and $j$ the tests take polynomial time. So $A \in \Sigma_2^p$.

The other inclusion holds without a hypothesis: $\Sigma_2^p \subseteq \mathrm{PSPACE} \subseteq \mathrm{EXP}$ (@exr:phie-ph-pspace, @thm:spcx-space-time).
:::

::: corollary cor:ckts-meyer (An algorithm gives a lower bound) {lean="none: Mathlib has no Boolean circuits and no time classes"}
If $\mathrm{P} = \mathrm{NP}$, then some set in $\mathrm{EXP}$ is not in $\mathrm{P/poly}$.
:::

::: proof
If $\mathrm{P} = \mathrm{NP}$, then $\mathrm{PH} = \mathrm{P}$ (@exr:phie-p-np). If also $\mathrm{EXP} \subseteq \mathrm{P/poly}$, then $\mathrm{EXP} = \Sigma_2^p = \mathrm{P}$, against @cor:tihi-p-exp.
:::

So a fast algorithm for one problem shows that another has no small circuits. @exr:ckts-exp-hard improves this to exponential size.

## A set that beats a fixed polynomial

R. Kannan found a theorem without any hypothesis [@kannan1982].

::: theorem thm:ckts-kannan (Kannan) {lean="none: Mathlib has no Boolean circuits and no polynomial hierarchy"}
For each $k \geq 1$ there is a set $A \in \Sigma_2^p$ with the following property. For no constant $c$ is $A$ decided by a family of circuits with at most $c \, n^k + c$ gates.
:::

With enough quantifiers we can name the first function of a given size. If $\mathrm{SAT}$ has small circuits, then the hierarchy collapses and two quantifiers are enough. If it has not, then $\mathrm{SAT}$ itself is hard.

::: proof
*A hard set with four quantifiers.* Fix $k$. For each $n$ call a circuit with $n$ inputs *small* if it has at most $n^{k+1}$ gates, and *large* if it has at most $n^{k+1} + n$ gates. All codes of large circuits have the same length, so we can order them as words. A large circuit is *hard* if no small circuit computes the same function. Let $C^*_n$ be the first hard large circuit, if there is one. Let $L_k$ be the set of all $x$ such that $C^*_{|x|}$ exists and has the value $1$ at $x$.

By @thm:ckts-shannon the largest size $S_n$ is above $2^n / (2n)$, and this is above $n^{k+1}$ for all large $n$. Then @thm:ckts-size-hierarchy with $s = n^{k+1}$ gives a hard large circuit. So for all large $n$, circuits for $L_k$ need more than $n^{k+1}$ gates. For each constant $c$ this is more than $c \, n^k + c$ if $n > 2c$ and $n \geq 1$.

We count the quantifiers. The word $x$ is in $L_k$ exactly if there is a large circuit $C$ with $C(x) = 1$ and two properties. It is hard: for each small $D$ there is an $a$ with $D(a) \neq C(a)$. And no large $C'$ before $C$ is hard: there is a small $D'$ with $D'(a') = C'(a')$ for all $a'$. Together:
$$ \exists C \; \forall (D, C') \; \exists (a, D') \; \forall a' \; \bigl[ C(x) = 1 \wedge D(a) \neq C(a) \wedge ( C' \geq C \vee D'(a') = C'(a') ) \bigr] . $$ {#eq:ckts-kannan}
All words have lengths that are polynomial in $n$, so $L_k \in \Sigma_4^p$.

*Two cases.* If $\mathrm{NP} \not\subseteq \mathrm{P/poly}$, take $A = \mathrm{SAT}$. It is in $\mathrm{NP} \subseteq \Sigma_2^p$, and by @prop:ckts-closure it has no family of polynomial size at all. If $\mathrm{NP} \subseteq \mathrm{P/poly}$, then $\mathrm{PH} = \Sigma_2^p$ by @thm:ckts-karp-lipton. So $L_k \in \Sigma_4^p = \Sigma_2^p$, and we take $A = L_k$.
:::

The proof gives two sets and does not say which one works. It also does not give one set that beats all polynomials, because $L_k$ changes with $k$. On 25 December 2026 it was not even known if some set in $\mathrm{NEXP}$ is not in $\mathrm{P/poly}$.

::: check chk:ckts-kannan
1. Why does Condition 1 in the proof of @thm:ckts-meyer need only polynomial time, although row $0$ has $2t + 1$ entries?
2. In @eq:ckts-kannan the circuit $D'$ may depend on $C'$. Which order of the quantifiers makes this possible?
3. Which case of the proof of @thm:ckts-kannan is the right one if $\mathrm{P} = \mathrm{NP}$?
:::
