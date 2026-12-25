---
title: Alternation
---

A nondeterministic machine makes guesses for a player who wants it to accept. An alternating machine also makes guesses for a second player who wants it to reject. In polynomial time $k$ turns give $\Sigma_k^p$ (@rem:phie-blocks), and any number of turns gives $\mathrm{PSPACE}$.

## Alternating machines


::: definition def:phie-alternating (Alternating machine) {lean="none: Mathlib has no such machines"}
An *alternating machine* is a nondeterministic machine of @def:tihi-ntime, with two transition functions $\delta_0$ and $\delta_1$, whose states other than $q_{\mathrm{acc}}$ and $q_{\mathrm{rej}}$ are divided into *existential* and *universal* states. On an input $x$, the *children* of a configuration are the configurations after one step with $\delta_0$ and with $\delta_1$. The set of the *accepting configurations* is the least set $\mathcal{A}$ of configurations with three properties:

1. every configuration with the state $q_{\mathrm{acc}}$ is in $\mathcal{A}$;
2. a configuration with an existential state is in $\mathcal{A}$ if at least one of its children is in $\mathcal{A}$;
3. a configuration with a universal state is in $\mathcal{A}$ if both of its children are in $\mathcal{A}$.

The machine *accepts* $x$ if its start configuration is in $\mathcal{A}$. It *uses time* $T$ if on each input of length $n$ every path halts within $T(n)$ steps. It *uses space* $S$ if every path halts and visits at most $S(n)$ cells of the work tapes. $\mathrm{ATIME}(T)$ and $\mathrm{ASPACE}(S)$ are the classes of the sets that an alternating machine decides in time $c \, T$ and in space $c \, S$, for a constant $c$. Let
$$ \mathrm{AP} = \bigcup_{k \geq 1} \mathrm{ATIME}(n^k) , \qquad \mathrm{AL} = \mathrm{ASPACE}(\log n) , \qquad \mathrm{APSPACE} = \bigcup_{k \geq 1} \mathrm{ASPACE}(n^k) . $$
:::

This is the [[alternating-turing-machine|**alternating Turing machine**]] of Chandra, Kozen and Stockmeyer (@chandrakozenstockmeyer1981). The least set exists: it is the intersection of all sets with the three properties. If all states are existential, the machine accepts exactly if some path ends in $q_{\mathrm{acc}}$. If all paths halt, the runs on $x$ form a finite tree, and $\mathcal{A}$ is computed from the leaves up. All machines built below halt on every path.

::: example ex:phie-mod-three (Ones divisible by 3 in logarithmic space)
Let $A$ be the set of words in which the number of ones is divisible by $3$. An alternating machine works with *claims* $(i, j, r)$: "the letters $x_i \cdots x_{j-1}$ contain $r$ ones, modulo $3$". It starts with the claim $(1, n + 1, 0)$. For a claim with $j \leq i + 1$ it reads the letter $x_i$, or no letter if $j = i$, and it accepts if the claim is right. Otherwise let $h = \lfloor (i + j)/2 \rfloor$. In an existential state the machine guesses $r_1 \in \{0, 1, 2\}$, and in a universal state it chooses one of the claims $(i, h, r_1)$ and $(h, j, r - r_1 \bmod 3)$.

The work tapes hold $i$, $j$, $h$ and $r$, which is $O(\log n)$ cells. By induction on $j - i$, the claim $(i, j, r)$ is accepted exactly if it is right. If it is right, the true value of $r_1$ makes both new claims right. If it is wrong, every value of $r_1$ makes at least one new claim wrong. @fig:phie-alternation shows the tree for $x = 1011$.
:::

::: figure fig:phie-alternation {fig=d14-phie-alternation width=0.95}
The game tree of @ex:phie-mod-three for $x = 1011$. Each existential node guesses the number $r_1$ of ones in the left half, and each universal node checks both halves. The tree shows only the right guesses, and all leaves accept, since $1011$ has three ones.
:::

The proofs below have the same shape: one player cuts a claim into smaller claims, and the other checks one of them.

## Time and space

::: theorem thm:phie-alternation (Alternation, time and space) {lean="none: Mathlib has no such machines"}
Let $T$ be time-constructible, and let $S$ be space-constructible with $S(n) \geq \log n$.

1. $\mathrm{ATIME}(T) \subseteq \mathrm{SPACE}(T)$.
2. $\mathrm{SPACE}(T) \subseteq \mathrm{ATIME}(T^2)$.
3. $\mathrm{ASPACE}(S) = \bigcup_{c \geq 1} \mathrm{DTIME}(2^{c \, S})$.
:::

@fig:phie-square shows the theorem for the usual classes. A time-constructible $T$ has $T(n) \geq n + 1$ (@def:tihi-constructible).

::: proof
*Part 1.* We write $T$ and $S$ for $T(n)$ and $S(n)$. Let an alternating machine $M$ decide $A$ in time $c \, T$. A deterministic machine $D$ evaluates the tree of $M$ on $x$ from the leaves up, depth first. One work tape holds the word $b$ of the choices from the start to the current node, and for each letter of $b$ one bit with the value of the child already done. To find the configuration of a node, $D$ runs $M$ from the start with the choices $b$ on further tapes. This run visits $O(T)$ cells, and $D$ erases them afterwards. When the value of a node is known, $D$ goes back to its parent and combines the values by "or" for an existential node and "and" for a universal node. The space is $O(T)$.

*Part 2.* Let a deterministic machine $M$ decide $A$ in space $c \, T$. We may let $M$ erase its tapes and move its heads to cell $0$ before it accepts, so that it has one accepting configuration $C_{\mathrm{acc}}$. As in the proof of @thm:spcx-space-time, a configuration of $M$ on $x$ is a word of one length $m = O(T)$; the position of the input head needs $\ell(n + 2) \leq T$ letters. By @lem:spcx-configurations, $M$ halts within $2^{i_0}$ steps for some $i_0 = O(T)$. The alternating machine $M'$ computes $T$, $m$ and $i_0$ in time $O(T)$, and runs the procedure Reach of @thm:spcx-savitch with alternation:

Reach($C$, $D$, $i$): if $i = 0$, accept if $C = D$ or if $C$ is a configuration and $D$ follows from it in one step. If $i > 0$, guess a word $E$ of length $m$ in existential states; then choose in a universal state between $(C, E)$ and $(E, D)$, and continue with this pair and $i - 1$.

By induction on $i$, $M'$ accepts at Reach($C$, $D$, $i$) exactly if $M$ has a path with at most $2^i$ steps from $C$ to $D$. So $M'$ accepts at Reach($C_{\mathrm{start}}$, $C_{\mathrm{acc}}$, $i_0$) exactly if $x \in A$. Unlike Savitch's procedure, $M'$ keeps no stack: the universal choice replaces the two calls one after the other. Each of the $i_0$ levels takes time $O(m)$. At a leaf, $M'$ moves its input head to the position in $C$, in time $O(n + m)$, and compares. So every path halts within $O(T^2)$ steps.

*Part 3, the inclusion $\subseteq$.* Let an alternating machine $M$ decide $A$ in space $c_0 S$. Its configurations on $x$ are words of one length $m = O(S)$, where the position of the input head uses $S \geq \log n$. As in the proof of @thm:spcx-space-time, a deterministic machine lists the at most $2^m$ configurations that $M$ reaches from the start, with all children of each entry. It marks the entries with $q_{\mathrm{acc}}$. Then it marks, again and again, each existential entry with a marked child and each universal entry with two marked children, until a round gives no new mark. It accepts if the start is marked.

The marked entries are in $\mathcal{A}$, by the three rules. Conversely, the marked entries together with all configurations outside the list have the three properties, so each entry of $\mathcal{A}$ is marked. There are at most $2^m + 1$ rounds, each in time $2^{O(m)} + O(n)$, and $n \leq 2^{S + 1}$. So the time is $2^{O(S)}$.

*Part 3, the inclusion $\supseteq$.* Let a deterministic machine decide $A$ in time $2^{c S}$. Since $2^{c S} \geq 2^{\ell(n)} \geq n + 1$, @prop:tihi-one-tape gives a machine $M$ of F5 with one tape that decides $A$ in at most $t_0 = 2^{2 c S + d}$ steps, for a constant $d$. The run of $M$ has a *table*: the entry $R(t, j)$ is the symbol of cell $j$ after $t$ steps, together with the state if the head is on cell $j$. Here $0 \leq t \leq t_0$ and $-t_0 \leq j \leq t_0$, and a halted run stays as it is. Row $0$ holds $x$ in the cells $0, \dots, n - 1$, with the head on cell $0$ in the start state. Since each step changes only the cell under the head and moves the head by one cell, there is a function $F$, given by the table of $M$, with
$$ R(t, j) = F\big( R(t - 1, j - 1), \, R(t - 1, j), \, R(t - 1, j + 1) \big) , $$
where cells outside the range count as blank. The alternating machine $M'$ checks claims $R(t, j) = \lambda$:

Check($t$, $j$, $\lambda$): if $t = 0$, compare $\lambda$ with row $0$, reading the letter of $x$ in cell $j$ if $0 \leq j < n$, and accept if the claim is right. If $t > 0$, guess entries $\lambda_{-1}, \lambda_0, \lambda_1$ with $F(\lambda_{-1}, \lambda_0, \lambda_1) = \lambda$ in existential states; then choose $e \in \{-1, 0, 1\}$ in universal states, and continue with Check($t - 1$, $j + e$, $\lambda_e$).

By induction on $t$, Check($t$, $j$, $\lambda$) is accepted exactly if $R(t, j) = \lambda$. If the claim is right, the true entries make all three new claims right. If it is wrong, then every guess differs from the true entries in some place $e$, because $F$ of the true entries is not $\lambda$; the claim for this $e$ is wrong. First $M'$ guesses a cell $j$ and an entry $\lambda$ with the head on a $1$ in a state in which $M$ halts, and it runs Check($t_0$, $j$, $\lambda$). It accepts exactly if $M$ halts with $1$ under its head, that is, if $x \in A$. The work tapes hold $t$ and $j$ in binary and some entries, which is $O(S)$ cells. Since $S$ is space-constructible, $M'$ also computes $t_0$ in this space. Each path halts, since $t$ goes down.
:::

Part 3 needs one tape for $M$: with several tapes, a step depends on cells far apart. The proof of Part 3 does not relativize in this form, since the answer of an oracle depends on the whole question.

::: corollary cor:phie-ap (Alternating classes) {lean="none: Mathlib has no such machines"}
$\mathrm{AP} = \mathrm{PSPACE}$, $\mathrm{AL} = \mathrm{P}$ and $\mathrm{APSPACE} = \mathrm{EXP}$.
:::

::: proof
Parts 1 and 2 with $T(n) = n^k + 1$ for all $k$ give $\mathrm{AP} = \mathrm{PSPACE}$. Part 3 with $S(n) = \ell(n)$ gives $\mathrm{AL} = \bigcup_c \mathrm{DTIME}(2^{c \ell(n)})$, and $n^c < 2^{c \ell(n)} \leq (2n)^c$ for $n \geq 1$, so this is $\mathrm{P}$. Part 3 with $S(n) = n^k$ gives the union of the classes $\mathrm{DTIME}(2^{c n^k})$ over $c$ and $k$, which is $\mathrm{EXP}$ (@def:tihi-exp).
:::

::: figure fig:phie-square {fig=d14-phie-square width=0.85}
Classes of deterministic time on the left and of deterministic space on the right. An arrow adds alternation to the machines of a class. Alternating space is deterministic time one exponential up, and alternating time is deterministic space.
:::

::: remark rem:phie-blocks (Blocks of quantifiers as blocks of states)
A set is in $\Sigma_k^p$ exactly if an alternating machine decides it in polynomial time such that each path starts in existential states and changes between existential and universal states at most $k - 1$ times. The machine guesses $y_1$ in existential states, $y_2$ in universal states, and so on, and then runs the matrix. Conversely, let $y_i$ be the word of the choices in block $i$, padded to the time bound, and let the matrix run the machine with these choices.
:::

::: check chk:phie-alternation
1. In @ex:phie-mod-three, on the input $x = 1101$, what does the first universal node check if the existential node guesses $r_1 = 2$? Is the claim $(1, 5, 0)$ accepted?
2. In Part 2 of the proof, why does the machine need no stack, while Savitch's procedure does?
3. Which part of @thm:phie-alternation gives $\mathrm{PSPACE} \subseteq \mathrm{AP}$, and with which function $T$?
:::
