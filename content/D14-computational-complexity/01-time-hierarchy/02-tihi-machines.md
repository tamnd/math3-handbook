---
title: Machines with several tapes
---

## The machine of this volume

The machines of F5 write on the tape that holds the input. Here the input gets a tape of its own, which the machine can only read. Then we can speak of the memory of a machine without its input, as Chapter 3 needs, and each later kind of machine is a small change of this one.

::: definition def:tihi-machine (Machine) {lean="none: Mathlib has machines with several stacks, Turing.FinTM2, and no machine with a read-only input tape"}
A *machine* $M$ has a read-only input tape and $k \geq 1$ work tapes. The cells of each tape are numbered by the integers, and each tape has one head.

1. The input is a word $x \in \{0, 1\}^*$ of length $n$. It is in the cells $1, \dots, n$ of the input tape, and all other cells of this tape are blank. The input head starts on the cell $1$. It never leaves the cells $0, \dots, n + 1$: a move out of this range has no effect.
2. The work tapes are blank at the start, and each cell can hold a symbol of a finite alphabet $\Gamma$, which contains $0$, $1$ and the blank.
3. $M$ has a finite set of states with a start state, an accepting state $q_{\mathrm{acc}}$ and a rejecting state $q_{\mathrm{rej}}$. In the last two it halts.
4. In every other state, a transition function $\delta$ looks at the state and at the $k + 1$ symbols under the heads. It gives the new state, the $k$ symbols that $M$ writes on the work tapes, and a move for each of the $k + 1$ heads: one cell left, one cell right, or stay.

$M$ *accepts* $x$ if it halts in $q_{\mathrm{acc}}$. It *decides* a set $A \subseteq \{0, 1\}^*$ if it halts on every $x$ and accepts exactly the $x \in A$. A machine that *computes* a function has one more tape, the output tape. It writes the value there from left to right and never reads it.
:::

Later chapters change one point each. In @sec:tihi-ntime there are two transition functions, and the machine may use either one at each step. In Chapter 3 we count the cells of the work tapes that the machine visits. In Chapter 4 a further tape holds questions to an oracle, and in Chapter 5 a coin chooses between two transition functions.

::: definition def:tihi-dtime (Deterministic time) {lean="none: Mathlib has only Turing.TM2ComputableInTime and Turing.TM2ComputableInPolyTime, for machines with stacks, and no time classes"}
Let $T \colon \mathbb{N} \to \mathbb{N}$ be a function with $T(n) \geq n + 1$. A machine runs *in time* $T$ if it halts on each input of each length $n$ after at most $T(n)$ steps. The [[multitape-time-class|**class DTIME**]]$(T)$ is the class of all sets $A$ for which there are a constant $c$ and a machine that decides $A$ in time $c \, T$.
:::

The number of work tapes and the alphabet may depend on the set, but not on the input. The condition $T(n) \geq n + 1$ gives the machine the time to read its input and to see the blank after it. When a formula is smaller than $n + 1$ for some $n$, we mean the larger of the two numbers. So $\mathrm{DTIME}(n)$ means $\mathrm{DTIME}(n + 1)$, and $\mathrm{DTIME}(2^n)$ is as it stands. In the same way $\log m$ inside a bound means at least $1$.

A change of finitely many answers costs nothing. The machine can hold a finite table of words in its states and look at the table while it reads the input. So a bound that holds for all large $n$ is enough to prove that a set is in $\mathrm{DTIME}(T)$.

::: proposition prop:tihi-one-tape (One tape and several tapes) {lean="none: Mathlib has no time classes, and its machines have stacks"}
Let $T(n) \geq n + 1$. With the class $\mathrm{TIME}$ of @def:pnp-time-class for machines with one tape,
$$ \mathrm{TIME}(T) \subseteq \mathrm{DTIME}(T) \subseteq \mathrm{TIME}(T^2) . $$
In particular $\mathrm{P} = \bigcup_{k \geq 1} \mathrm{DTIME}(n^k)$, and so $\mathrm{P}$ does not depend on the number of tapes.
:::

::: proof
Let a machine of F5 with one tape decide $A$ in at most $c \, T(n)$ steps. A machine of @def:tihi-machine copies the input to a work tape in $n + 1$ steps, walks back in $n + 1$ steps, and then does on the work tape what the first machine does. When that machine halts, it reads the answer under the head and enters $q_{\mathrm{acc}}$ or $q_{\mathrm{rej}}$. This takes at most $(c + 2) T(n) + 1$ steps.

Conversely, let a machine $M$ with $k$ work tapes decide $A$ in at most $c \, T(n)$ steps, with $c \geq 1$. A machine of F5 with $k + 1$ tapes can treat its first tape as an input tape, and at the end it writes the answer there. It first reads the input once, so that it takes at least $n$ steps. By @thm:pnp-multitape a machine with one tape decides $A$ in $O(T(n)^2)$ steps. The statement on $\mathrm{P}$ follows, because the square of a polynomial is a polynomial.
:::

## A code for each machine

A diagonal argument needs a list of all machines. We write the table of a machine $M$ as a word $u \in \{0, 1\}^*$, in one fixed way, and call $u$ the *description* of $M$. The word $u$ lists the number of work tapes, the size of the alphabet, the states, and all values of $\delta$. A *code* of $M$ is each word $u10^j$ with $j \geq 0$. Every word that is not of this form, with a description $u$, is by definition a code of the machine that rejects at its first step. We write $M_\alpha$ for the machine with the code $\alpha$. This gives two facts, which we use many times.

- Each word is the code of exactly one machine.
- Each machine has a code of every length from $|u| + 1$ on.

The second fact needs only more zeros at the end. F5 had the same fact for programs (@prop:halt-padding), but here the lengths matter too.

We also number the words. The $i$-th word, for $i \geq 1$, is the binary numeral of $i$ without its first digit $1$. So the words $\varepsilon, 0, 1, 00, 01, \dots$ have the numbers $1, 2, 3, 4, 5, \dots$. If $\alpha$ is the $i$-th word, we also write $M_i$ for $M_\alpha$. Then $M_1, M_2, \dots$ is a list of all machines, and each machine is in the list infinitely often.

The *pair* $\langle x, y \rangle$ of two words is $x$ with each letter doubled, then $01$, then $y$. For example $\langle 10, 111 \rangle = 1100\,01\,111$. Its length is $2|x| + 2 + |y|$, and one pass finds both parts.

## Constant factors do not matter

The definition of $\mathrm{DTIME}(T)$ has a factor $c$. One could ask for the exact time $T(n)$ instead. The next theorem shows that nothing changes if $T(n)$ grows faster than $n$: a machine can be made ten times as fast, or a million times. The method is old. A larger alphabet does more work in each step.

::: theorem thm:tihi-speedup (Linear speedup) {lean="none: Mathlib has no machine with several tapes and no count of its steps"}
Let $T(n) \geq n + 1$, and let $M$ decide a set $A$ in time $T$. For each real number $\varepsilon > 0$ there are a constant $c$ and a machine $M'$ that decides $A$ in at most
$$ (1 + \varepsilon) \, n + \varepsilon \, T(n) + c $$ {#eq:tihi-speedup}
steps. This is the [[linear-speedup-theorem|**linear speedup theorem**]].
:::

The idea is in @fig:tihi-speedup. One cell of $M'$ holds a block of $m$ cells of $M$. In $m$ steps a head of $M$ visits only its own block and one of the two neighbors. So $M'$ can read three blocks, find in its table what $M$ does in the next $m$ steps, and write the result.

::: figure fig:tihi-speedup {fig=d14-tihi-speedup width=0.9}
Six cells of $M$ in one cell of $M'$. Above, a tape of $M$ with its head in the middle block. The arrow shows how far the head can go in six steps. Below, the same tape for $M'$. Each cell of $M'$ holds a word of six letters as one symbol, and the state of $M'$ holds the position of the head of $M$ in the block, here $4$.
:::

::: proof
Fix a whole number $m \geq \frac 6\varepsilon$. The machine $M'$ has the $k$ work tapes of $M$ and one more, on which it keeps the input. On each work tape, one cell of $M'$ holds a block of $m$ cells of $M$. So the alphabet of $M'$ contains all words of length $m$ over the alphabet of $M$.

*The input.* $M'$ reads $x$ once. It collects $m$ letters in its state and then writes them on the extra tape as one symbol. It also marks the blank before $x$ and the blank after $x$, so that later it knows where the input head of $M$ must stop. This takes $n + 1$ steps, and at most $\frac nm + 2$ more steps bring the head of the extra tape back to the first block. From now on the extra tape plays the role of the input tape.

*One stage.* At the start of a stage each head of $M'$ is on the block in which the corresponding head of $M$ is, and the state of $M'$ holds the state of $M$ and the $k + 1$ positions of the heads inside their blocks. All heads of $M'$ move left, right, right, left, in four steps. After this the state of $M'$ knows three blocks of each tape. During the next $m$ steps each head of $M$ stays inside its three blocks. So the table of $M'$ can hold the result of these $m$ steps: the new blocks, the new positions, and the new state.

A head of $M$ does not visit both neighbors of its block in $m$ steps, because a way from one neighbor to the other has at least $m + 1$ moves. So at most two of the three blocks have changed, the middle one and one neighbor. $M'$ writes the middle block and moves to the neighbor that $M$ has visited, if there is one. Then it writes this neighbor and moves to the block in which the head of $M$ is now. These are two steps. If $M$ halts during these $m$ steps, $M'$ halts with the same answer instead.

*The count.* A stage has at most $6$ steps and does $m$ steps of $M$. So there are at most $\frac{T(n)}m + 1$ stages, and the total is at most
$$ n + \frac nm + \frac{6 \, T(n)}m + c $$
with a constant $c$. By the choice of $m$ this is at most @eq:tihi-speedup.
:::

For $\varepsilon = \frac1{10}$ we need $m = 60$. If $M$ has only the symbols $0$, $1$ and the blank, then $M'$ has the $3^{60} > 10^{28}$ words of length $60$ in its alphabet, and its table is longer still. So the theorem says nothing about real computers. It says that in this model a constant factor in a time bound has no meaning, and that a statement such as "at least $5n^2$ steps" cannot be true for every machine that decides a set.

The term $n$ in @eq:tihi-speedup stays, because the input is given with one letter in each cell. So the theorem has no force for $T(n) = 2n$, say. For machines with one tape there is a similar theorem with a further term (@exr:tihi-one-tape-speedup).

::: check chk:tihi-machines
1. Write the pair $\langle 011, 0 \rangle$. Which two words does $001101\,01$ give? Which number has the word $011$?
2. A machine runs in time $40 n^2$. Which $m$ does the proof of @thm:tihi-speedup take to stay below $n^2$ steps for all large $n$?
3. Where does the proof use that the head of $M$ starts a stage in the middle block?
:::
