---
title: Circuits and advice
---

## Circuits

::: definition def:ckts-circuit (Boolean circuit) {lean="none: Mathlib has no Boolean circuits"}
Let $n \geq 0$. A [[boolean-circuit|**Boolean circuit**]] $C$ with $n$ inputs is a finite sequence of *gates* $g_1, \dots, g_s$ and a list of *outputs*. Its *nodes* are the constants $0$ and $1$, the inputs $x_1, \dots, x_n$ and the gates. Each gate $g_i$ has a *type*, which is one of the $16$ functions $\{0, 1\}^2 \to \{0, 1\}$, and an ordered pair of nodes that are constants, inputs or gates $g_j$ with $j < i$. The two nodes may be equal. The outputs are nodes. If nothing else is said, there is one output.

For $x \in \{0, 1\}^n$ each node has a *value*: a constant has its own value, the input $x_i$ has the $i$-th letter of $x$, and a gate applies its type to the values of its two nodes. The value $C(x)$ is the value of the output.

1. The [[circuit-size|**size of a circuit**]] is its number $s$ of gates. The *size of a function* $f \colon \{0, 1\}^n \to \{0, 1\}$ is the least size of a circuit with $C(x) = f(x)$ for all $x$.
2. Constants and inputs have the depth $0$. A gate has the depth $1 + \max(d, d')$, if its nodes have the depths $d$ and $d'$. The [[circuit-depth|**depth of a circuit**]] is the largest depth of a node.
:::

Constants, inputs and copies of values are free. A negation is a gate and costs $1$, but the next gate can often contain it: $a \wedge \neg b$ is one gate. This is the measure of @sec:ckts-opening, and all bounds of the chapter use it. With only the gates $\wedge$, $\vee$ and $\neg$, the size grows by a factor of at most $4$, since for example $a \oplus b = (a \vee b) \wedge \neg (a \wedge b)$.

The formulas of @sec:npcr-short count clauses. A gate says that $u = o(a, b)$ for three bits. This is a list of at most four clauses with three literals, one for each value of $(a, b)$. So a circuit with $s$ gates gives a formula with at most $4s + 1$ clauses. For a fixed $x$ it is satisfiable exactly if $C(x) = 1$.

*Codes.* A circuit is written as a word: for each gate its type and the binary numbers of its two nodes, and then the outputs. We pad these words, so that for fixed $n$ and $s$ all circuits with $n$ inputs, one output and at most $s$ gates have codes of one length. This length is $O((s + 1) \log (n + s + 2))$. A word of this length that is not a code shall stand for the circuit that always gives $0$. So "there is a circuit with at most $s$ gates" is a quantifier over all words of one length. From $x$ and a code, a machine computes $C(x)$ in polynomial time, gate by gate.

## One circuit for each length

::: definition def:ckts-p-poly (The class P/poly) {lean="none: Mathlib has no Boolean circuits"}
A *family of circuits* is a sequence $C_0, C_1, C_2, \dots$, where $C_n$ has $n$ inputs. It *decides* the set $A \subseteq \{0, 1\}^*$ if $C_n(x) = 1$ holds exactly if $x \in A$, for all $n$ and all words $x$ of length $n$. The family has *polynomial size* if there is a $k$ such that $C_n$ has at most $n^k + k$ gates for all $n$. The [[p-poly-class|**class P/poly**]], written $\mathrm{P/poly}$, is the class of all sets that a family of polynomial size decides.
:::

The definition does not ask how to find $C_n$. The name comes from a second description, in which a machine gets a help that depends only on the length of the input.

::: theorem thm:ckts-advice (Circuits and advice) {lean="none: Mathlib has no Boolean circuits"}
For $A \subseteq \{0, 1\}^*$ the following are equivalent.

1. $A \in \mathrm{P/poly}$.
2. There are a set $D \in \mathrm{P}$, a polynomial $q$ and words $a_0, a_1, a_2, \dots$ with $|a_n| \leq q(n)$ such that $x \in A \iff \langle x, a_{|x|} \rangle \in D$ for all words $x$.
:::

The word $a_n$ is the [[advice-string|**advice**]] for the length $n$. For a class $\mathcal{C}$ in the place of $\mathrm{P}$, Condition 2 defines the class $\mathcal{C}/\mathrm{poly}$. The theorem needs circuits that simulate a machine. We cut the run of the machine into small blocks that all look the same.

::: lemma lem:ckts-table (The circuit of a table) {lean="none: Mathlib has no Boolean circuits"}
Let $M$ be a machine of F5 with one tape. There is a constant $c$ such that for all $n \geq 0$ and $t \geq 1$ there is a circuit $C_{n,t}$ with $n$ inputs and at most $c \, t^2$ gates. It has $C_{n,t}(x) = 1$ exactly if $M$ halts on $x$ after at most $t$ steps with a $1$ under its head. A machine computes a code of $C_{n,t}$ from $1^n$ and $1^t$ in space $O(\log (n + t))$.
:::

::: proof
As in the proof of @thm:phie-alternation, let $R(i, j)$ be the symbol of cell $j$ after $i$ steps, together with the state if the head is on this cell. A halted run stays as it is. For $1 \leq i \leq t$ and $|j| \leq t$ we have
$$ R(i, j) = F \big( R(i - 1, j - 1), R(i - 1, j), R(i - 1, j + 1) \big) $$
with a function $F$ that depends only on $M$. In $t$ steps the head does not leave the cells $-t, \dots, t$, so we may replace the entries outside by blanks.

Code each entry by $w$ bits, with a constant $w$. Each function of $m$ bits has a circuit: ask for one bit after the other, and combine the two cases by $(v \wedge a) \vee (\neg v \wedge b)$. So there is a constant $b$ such that a block of $b$ gates computes $F$. The circuit has one block for each pair $(i, j)$ with $i \geq 1$. In row $0$, an entry depends on at most one letter of $x$, so each of its bits is $0$, $1$, an input or the negation of an input. At the end, a block for each entry of row $t$ tests if the head is there, in a state that halts, on a $1$. Then $2t$ gates $\vee$ join the $2t + 1$ results. All this has $O(t^2)$ gates.

Order the blocks by $i$ and then by $j$, and give all blocks of one kind the same size. Then the number of a gate is an explicit expression in $i$, $j$ and its place in the block. A machine that writes the code needs only counters for $i$, $j$ and the place, and it computes with numbers that have $O(\log (n + t))$ digits.
:::

::: proof (of @thm:ckts-advice)
*From circuits to advice.* Let $C_n$ have at most $n^k + k$ gates, and let $a_n$ be its code. Let $D$ be the set of all $\langle x, a \rangle$ such that $a$ is the code of a circuit with $|x|$ inputs that has the value $1$ at $x$. This set is in $\mathrm{P}$.

*From advice to circuits.* First pad the advice: replace $a_n$ by $a_n 1 0^{q(n) - |a_n|}$, and let $D$ ignore the end. Now $a_n$ has the length $q(n) + 1$, and $\langle x, a_n \rangle$ has the length $m = 2n + q(n) + 3$, which depends only on $n$. A machine with one tape decides $D$ in at most $m^k + k$ steps, for some $k \geq 1$. Take $C_{m,t}$ of @lem:ckts-table with $t = m^k + k$. Each letter of $\langle x, a_n \rangle$ is a letter of $x$ or does not depend on $x$. So we replace each input of $C_{m,t}$ by an input $x_i$ or by a constant. This costs no gate, and the size $c \, t^2$ is bounded by a polynomial in $n$.
:::

The advice may be empty, so $\mathrm{P} \subseteq \mathrm{P/poly}$. The converse is false in a strong sense.

::: proposition prop:ckts-tally (Tally sets) {lean="none: Mathlib has no Boolean circuits"}
Each tally set is in $\mathrm{P/poly}$. In particular $\mathrm{P/poly}$ contains sets that no machine decides.
:::

::: proof
Let $U$ be a tally set. If $1^n \in U$, let $C_n$ be the conjunction of all inputs. It has $n - 1$ gates for $n \geq 1$, and for $n = 0$ it is the constant $1$. If $1^n \notin U$, let $C_n$ be the constant $0$. This family decides $U$.

Now let $U$ be the set of all $1^m$ such that the machine with the number $m$ halts on the empty word. If a machine decided $U$, it would solve the halting problem (@thm:halt-halting), because from a machine and a word $w$ one computes a machine that does on the empty word what the first one does on $w$ (@thm:halt-smn).
:::

So a lower bound for circuits is a stronger statement than a lower bound for machines: it also holds against a new idea for each length. The next rule lets us speak about $\mathrm{SAT}$ in the place of all of $\mathrm{NP}$.

::: proposition prop:ckts-closure (Reductions) {lean="none: Mathlib has no Boolean circuits"}
If $A \leq_p B$ and $B \in \mathrm{P/poly}$, then $A \in \mathrm{P/poly}$. So $\mathrm{NP} \subseteq \mathrm{P/poly}$ exactly if $\mathrm{SAT} \in \mathrm{P/poly}$.
:::

::: proof
Let a machine compute the reduction $f$ in at most $r(n)$ steps on words of length $n$, with a polynomial $r$. Then $|f(x)| \leq r(|x|)$. Let $B$ have the advice $b_0, b_1, \dots$ as in @thm:ckts-advice. The advice for $A$ and the length $n$ is the list of $b_0, b_1, \dots, b_{r(n)}$. Its length is polynomial in $n$. A machine computes $f(x)$, takes the word $b_{|f(x)|}$ from the list and uses the machine for $B$. The second claim follows, because $\mathrm{SAT}$ is NP-complete.
:::

::: check chk:ckts-classes
1. Why does the advice in @thm:ckts-advice depend on $|x|$ and not on $x$? What sets would we get if it could depend on $x$?
2. Give a family of circuits for the set of the words with as many zeros as ones for the lengths $0$, $1$ and $2$.
3. In @lem:ckts-table the bound $c \, t^2$ does not contain $n$. What happens with the letters of $x$ if $n > t + 1$?
:::
