---
title: Alternation
---

The quantifiers of the hierarchy can move into the machine. A nondeterministic machine makes guesses for a player who wants it to accept. An alternating machine also makes guesses for a second player who wants it to reject, and the two players take turns as the states tell them. With $k$ turns in polynomial time this gives $\Sigma_k^p$ (@rem:phie-blocks), and with any number of turns it gives $\mathrm{PSPACE}$.

## Alternating machines

An alternating machine may guess in two kinds of states. In an *existential* state it accepts if one choice leads to acceptance, and in a *universal* state it accepts if both choices do.

::: definition def:phie-alternating (Alternating machine) {lean="none: Mathlib has no such machines"}
An *alternating machine* is a nondeterministic machine of @def:tihi-ntime, with two transition functions $\delta_0$ and $\delta_1$, whose states other than $q_{\mathrm{acc}}$ and $q_{\mathrm{rej}}$ are divided into *existential* and *universal* states. On an input $x$, the *children* of a configuration are the configurations after one step with $\delta_0$ and with $\delta_1$. The set of the *accepting configurations* is the least set $\mathcal{A}$ of configurations with three properties:

1. every configuration with the state $q_{\mathrm{acc}}$ is in $\mathcal{A}$;
2. a configuration with an existential state is in $\mathcal{A}$ if at least one of its children is in $\mathcal{A}$;
3. a configuration with a universal state is in $\mathcal{A}$ if both of its children are in $\mathcal{A}$.

The machine *accepts* $x$ if its start configuration is in $\mathcal{A}$. It *uses time* $T$ if on each input of length $n$ every path halts within $T(n)$ steps, and it *uses space* $S$ if every path halts and visits at most $S(n)$ cells of the work tapes. $\mathrm{ATIME}(T)$ and $\mathrm{ASPACE}(S)$ are the classes of the sets that an alternating machine decides in time $c \, T$ and in space $c \, S$, for a constant $c$. Let
$$ \mathrm{AP} = \bigcup_{k \geq 1} \mathrm{ATIME}(n^k) , \qquad \mathrm{AL} = \mathrm{ASPACE}(\log n) , \qquad \mathrm{APSPACE} = \bigcup_{k \geq 1} \mathrm{ASPACE}(n^k) . $$
:::

This is the [[alternating-turing-machine|**alternating Turing machine**]] of Chandra, Kozen and Stockmeyer (@chandrakozenstockmeyer1981). The least set exists: it is the intersection of all sets with the three properties. If all states are existential, the machine accepts exactly if some path ends in $q_{\mathrm{acc}}$, as in @def:tihi-ntime. If all paths halt, the configurations form a finite tree, and $\mathcal{A}$ is computed from the leaves up: a leaf is in $\mathcal{A}$ if it accepts, an existential node if one child is in $\mathcal{A}$, and a universal node if both children are.

The least set also gives a meaning to paths that never halt: a configuration from which a path never halts is accepted only if the three rules force it. For example, a universal configuration whose second child starts a loop without $q_{\mathrm{acc}}$ is not accepted. For a time-constructible $T$, a machine may run a clock (@lem:tihi-clock) and reject when $c \, T(n)$ steps have passed. Then all its paths halt. If the machine without the clock accepts $x$ with a finite tree of depth at most $c \, T(n)$, so does the machine with the clock. All machines built below halt on every path without a clock.

::: example ex:phie-mod-three (Ones divisible by 3 in logarithmic space)
Let $A$ be the set of words in which the number of ones is divisible by $3$. An alternating machine works with *claims* $(i, j, r)$: "the letters $x_i \cdots x_{j-1}$ contain $r$ ones, modulo $3$". It starts with the claim $(1, n + 1, 0)$. For a claim with $j \leq i + 1$ it reads the letter $x_i$, or no letter if $j = i$, and it accepts if the claim is right. Otherwise let $h = \lfloor (i + j)/2 \rfloor$. In an existential state the machine guesses $r_1 \in \{0, 1, 2\}$, and in a universal state it chooses one of the claims $(i, h, r_1)$ and $(h, j, r - r_1 \bmod 3)$.

The work tapes hold $i$, $j$, $h$ and $r$, which is $O(\log n)$ cells. By induction on $j - i$, the claim $(i, j, r)$ is accepted exactly if it is right: if it is right, the true value of $r_1$ makes both new claims right, and if it is wrong, every value of $r_1$ makes at least one new claim wrong. @fig:phie-alternation shows the tree for $x = 1011$.
:::

::: figure fig:phie-alternation {fig=d14-phie-alternation width=0.95}
The game tree of the machine of @ex:phie-mod-three on $x = 1011$. Each existential node guesses the number $r_1$ of ones in the left half, and each universal node checks both halves. The tree shows only the right guesses; each leaf reads one letter. Since all leaves accept, the claim $(1, 5, 0)$ is accepted: $1011$ has three ones.
:::

A deterministic machine for $A$ only counts modulo $3$. The example shows the shape of the proofs below: one player cuts a claim into two claims, and the other player checks one of them.

## Time and space

::: theorem thm:phie-alternation (Alternation, time and space) {lean="none: Mathlib has no such machines"}
Let $T$ be time-constructible, and let $S$ be space-constructible with $S(n) \geq \log n$.

1. $\mathrm{ATIME}(T) \subseteq \mathrm{SPACE}(T)$.
2. $\mathrm{SPACE}(T) \subseteq \mathrm{ATIME}(T^2)$.
3. $\mathrm{ASPACE}(S) = \bigcup_{c \geq 1} \mathrm{DTIME}(2^{c \, S})$.
:::

So alternating time is deterministic space, up to a square, and alternating space is deterministic time, one exponential up (@fig:phie-square). A time-constructible $T$ has $T(n) \geq n + 1$ (@def:tihi-constructible).

::: proof
*Part 1.* Let an alternating machine $M$ decide $A$ in time $c \, T$, with $k$ work tapes. A deterministic machine $D$ evaluates the tree of $M$ on $x$ from the leaves up, depth first. One work tape holds the word $b$ of the choices from the start to the current node, at most $c \, T(n)$ letters, and for each letter one more bit with the value of the child already done. To find the configuration of a node, $D$ runs $M$ from the start with the choices $b$ on $k$ further tapes, and erases them afterwards. These runs take at most $c \, T(n)$ steps and so visit at most $k (c \, T(n) + 1)$ cells. When the value of a node is known, $D$ goes back to its parent and combines the values by "or" for an existential node and "and" for a universal node. The space is $O(T(n))$. This part does not use that $T$ is time-constructible, nor that $T(n) \geq n$.

*Part 2.* Let a deterministic machine $M$ decide $A$ in space $c \, T$. We may let $M$ erase its tapes and move its heads to cell $0$ before it accepts, so that it has one accepting configuration $C_{\mathrm{acc}}$. As in the proof of @thm:spcx-space-time, a configuration of $M$ on $x$ is a word of one length $m = O(T(n))$; the position of the input head needs $\ell(n + 2) \leq T(n)$ letters. By @lem:spcx-configurations, $M$ halts within $2^{i_0}$ steps for some $i_0 = O(T(n))$. The alternating machine $M'$ has tapes for three configurations and one for a number $i$. It computes $\operatorname{bin}(T(n))$ in time $O(T(n))$, then $m$ and $i_0$, and runs the procedure Reach of @thm:spcx-savitch with alternation:

Reach($C$, $D$, $i$): if $i = 0$, accept if $C = D$ or if $C$ is a configuration and $D$ follows from it in one step. If $i > 0$, guess a word $E$ of length $m$ in existential states; then choose in a universal state between $(C, E)$ and $(E, D)$, and continue with this pair and $i - 1$.

By induction on $i$, $M'$ accepts at Reach($C$, $D$, $i$) exactly if $M$ has a path with at most $2^i$ steps from $C$ to $D$. Indeed, such a path exists exactly if some $E$ splits it into two paths with at most $2^{i-1}$ steps each. So $M'$ accepts at Reach($C_{\mathrm{start}}$, $C_{\mathrm{acc}}$, $i_0$) exactly if $x \in A$. Unlike Savitch's procedure, $M'$ keeps no stack: the universal choice replaces the two calls one after the other. Each level writes $E$ and copies one pair, in time $O(m)$, and there are $i_0$ levels. At a leaf, $M'$ moves its input head to the position in $C$, in time $O(n + m)$, and compares. So every path halts within $O(T(n)^2)$ steps.

*Part 3, the inclusion $\subseteq$.* Let an alternating machine $M$ decide $A$ in space $c_0 S$. Its configurations on $x$ are words of one length $m = O(S(n))$, where the position of the input head uses $S(n) \geq \log n$. As in the proof of @thm:spcx-space-time, a deterministic machine makes the list $R$ of the configurations that $M$ reaches from the start, at most $2^m$ of them, with all children of each entry. It marks the entries with $q_{\mathrm{acc}}$. Then it goes through the list again and again: it marks an existential entry with a marked child, and a universal entry with two marked children. It stops after a round without a new mark, and accepts if the start is marked.

The marks only grow, so there are at most $2^m + 1$ rounds. The marked entries are in $\mathcal{A}$, by the three rules. Conversely, the set of the marked entries together with all configurations outside $R$ has the three properties, since the children of an entry of $R$ are in $R$. So it contains $\mathcal{A}$, and each entry of $\mathcal{A}$ in $R$ is marked. A round takes time $2^{O(m)} + O(n)$, and $n \leq 2^{S(n) + 1}$. So the time is $2^{O(S(n))}$.

*Part 3, the inclusion $\supseteq$.* Let a deterministic machine decide $A$ in time $2^{c S}$. Since $2^{c S(n)} \geq 2^{\ell(n)} \geq n + 1$, @prop:tihi-one-tape gives a machine $M$ of F5 with one tape that decides $A$ in at most $t(n) = 2^{2 c S(n) + d}$ steps, for a constant $d$. The change to one tape squares the time and so doubles the constant $c$ in the exponent. The run of $M$ has a *table*: the entry $R(t, j)$ is the symbol of cell $j$ after $t$ steps, together with the state if the head is on cell $j$. Here $0 \leq t \leq t(n)$ and $-t(n) \leq j \leq t(n)$, and a halted run stays as it is. Row $0$ holds $x$ in the cells $0, \dots, n - 1$, with the head on cell $0$ in the start state. Since each step changes only the cell under the head and moves the head by one cell, there is a function $F$, given by the table of $M$, with
$$ R(t, j) = F\big( R(t - 1, j - 1), \, R(t - 1, j), \, R(t - 1, j + 1) \big) , $$
where cells outside the range count as blank. The alternating machine $M'$ checks claims $R(t, j) = \lambda$:

Check($t$, $j$, $\lambda$): if $t = 0$, compare $\lambda$ with row $0$, reading the letter of $x$ in cell $j$ if $0 \leq j < n$, and accept if the claim is right. If $t > 0$, guess entries $\lambda_{-1}, \lambda_0, \lambda_1$ with $F(\lambda_{-1}, \lambda_0, \lambda_1) = \lambda$ in existential states; then choose $e \in \{-1, 0, 1\}$ in universal states, and continue with Check($t - 1$, $j + e$, $\lambda_e$).

By induction on $t$, Check($t$, $j$, $\lambda$) is accepted exactly if $R(t, j) = \lambda$. If the claim is right, the true entries make all three new claims right. If it is wrong, then every guess differs from the true entries in some place $e$, because $M$ is deterministic and $F$ of the true entries is $R(t, j) \neq \lambda$; the claim for this $e$ is wrong. First $M'$ guesses a cell $j$ and an entry $\lambda$ with the head on a $1$ in a state in which $M$ halts, and it runs Check($t(n)$, $j$, $\lambda$). It accepts exactly if $M$ halts with $1$ under its head, that is, if $x \in A$. The work tapes hold $t$ and $j$ in binary, which is $O(S(n))$ cells, and a constant number of entries. Since $S$ is space-constructible, $M'$ writes $\operatorname{bin}(t(n))$ in space $O(S(n))$. Each path halts, since $t$ goes down.
:::

The bound $S(n) \geq \log n$ is used three times in Part 3: for the position of the input head in a configuration, for the time $O(n)$ of reading the input, and for $2^{c S(n)} \geq n + 1$ in @prop:tihi-one-tape. The bound $T(n) \geq n$ is used in Part 2, where reading one letter of the input at a leaf takes time $O(n)$, and computing $i_0$ needs that $T$ is time-constructible. For Part 3 one tape matters: with several tapes, a step of the machine would depend on cells far apart, and the claims would not be local.

::: corollary cor:phie-ap (Alternating classes) {lean="none: Mathlib has no such machines"}
$\mathrm{AP} = \mathrm{PSPACE}$, $\mathrm{AL} = \mathrm{P}$ and $\mathrm{APSPACE} = \mathrm{EXP}$.
:::

::: proof
For $T(n) = n^k + 1$, Parts 1 and 2 give $\mathrm{ATIME}(n^k) \subseteq \mathrm{SPACE}(n^k)$ and $\mathrm{SPACE}(n^k) \subseteq \mathrm{ATIME}((n^k + 1)^2)$; the union over $k$ gives $\mathrm{AP} = \mathrm{PSPACE}$. Part 3 with $S(n) = \ell(n)$ gives $\mathrm{AL} = \bigcup_c \mathrm{DTIME}(2^{c \ell(n)})$, and $n^c < 2^{c \ell(n)} \leq (2n)^c$, so this is $\mathrm{P}$. Part 3 with $S(n) = n^k$ gives the union of the classes $\mathrm{DTIME}(2^{c n^k})$ over $c$ and $k$, which is $\mathrm{EXP}$ (@def:tihi-exp).
:::

::: figure fig:phie-square {fig=d14-phie-square width=0.85}
The classes of deterministic and alternating machines as a square. Down the left, deterministic time; down the right, deterministic space. Alternating space is deterministic time one exponential up, and alternating time is deterministic space. So $\mathrm{AL} = \mathrm{P}$, $\mathrm{AP} = \mathrm{PSPACE}$ and $\mathrm{APSPACE} = \mathrm{EXP}$.
:::

The proofs do not relativize without care. In Part 3 the answer of an oracle depends on the whole question and not on three cells, and a machine with small space may write long questions. Chapter 9 treats machines with an oracle and a bound on the space.

::: remark rem:phie-blocks (Blocks of quantifiers as blocks of states)
A set is in $\Sigma_k^p$ exactly if an alternating machine decides it in polynomial time such that each path starts in existential states and changes between existential and universal states at most $k - 1$ times. For the direction from left to right, the machine guesses $y_1$ in existential states, $y_2$ in universal states, and so on, and then runs the matrix. For the other direction, let $y_i$ be the word of choices of the block $i$, padded to the length of the time bound. Within a block no choice of the other player comes in, so the player of the block may fix all its choices at once. The matrix runs the machine with these choices.
:::

::: check chk:phie-alternation
1. In @ex:phie-mod-three, on the input $x = 1101$, what does the first universal node check if the existential node guesses $r_1 = 2$? Is the claim $(1, 5, 0)$ accepted?
2. In Part 2 of the proof, why does the machine need no stack, while Savitch's procedure does?
3. Which part of @thm:phie-alternation gives $\mathrm{PSPACE} \subseteq \mathrm{AP}$, and with which function $T$?
:::
