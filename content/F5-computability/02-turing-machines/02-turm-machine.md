---
title: The machine
---

This section turns the machine of @fig:turm-machine into a definition. It defines the configurations and the runs, as Chapter 1 did for register machines, and it says when a machine computes a partial function. At the end it compares the machine with the one of D12.

## Tapes, states and transitions

::: definition def:turm-machine (Turing machine)
A **Turing machine** $M$ is given by

1. a finite set $\Gamma$, the tape alphabet, which contains a symbol $\sqcup$, the blank;
2. a finite set $Q$ of states, with a start state $q_0 \in Q$;
3. a partial function $\delta \colon Q \times \Gamma \rightharpoonup \Gamma \times \{ \mathrm{L}, \mathrm{R} \} \times Q$, the transition function.

The input alphabet is a set $\Sigma \subseteq \Gamma \setminus \{ \sqcup \}$. The machine has a tape of cells numbered by the integers, each holding a symbol of $\Gamma$, and a head over one cell. If $\delta(q, a) = (b, D, p)$, then in the state $q$ with $a$ under the head, the machine writes $b$ in that cell, moves the head one cell left ($D = \mathrm{L}$) or right ($D = \mathrm{R}$), and enters the state $p$. Where $\delta(q, a)$ is undefined, the machine halts.
:::

::: lean def:turm-machine
:::

We write a transition $\delta(q, a) = (b, D, p)$ as a row $q, a \mapsto b, D, p$, and the table of a machine is the list of its rows. Most machines have a state $h$ with no rows at all. Entering $h$ halts the machine, whatever the symbol under the head, so $h$ serves as the halting state. A machine with $n$ states and $m$ symbols has at most $nm$ rows, so a machine is a finite object, like a register program.

The tape has no end in either direction, but at every moment only finitely many cells hold a symbol other than $\sqcup$. This is the unbounded memory that a register machine has in its registers. Here the memory is a row of cells with symbols from a fixed finite set, not a few cells with numbers of any size.

## Configurations and runs

A tape is a function $\tau \colon \mathbb{Z} \to \Gamma$ with $\tau(i) = \sqcup$ for all but finitely many $i$.

::: definition def:turm-configuration (Configuration, step, run)
Let $M$ be a Turing machine.

1. A **configuration of a Turing machine** is a triple $(q, \tau, i)$: the state $q$, the tape $\tau$ and the cell $i$ under the head.
2. The configuration is *halting* if $\delta(q, \tau(i))$ is undefined. Otherwise, with $\delta(q, \tau(i)) = (b, D, p)$, one *step* leads to $(p, \tau', i \pm 1)$, where $\tau'$ is $\tau$ with $b$ in the cell $i$, and the sign is $-$ for $\mathrm{L}$ and $+$ for $\mathrm{R}$.
3. The *run* of $M$ on the word $w = a_0 a_1 \cdots a_{n - 1}$ over $\Sigma \cup \{ \sqcup \}$ starts from $(q_0, \tau_w, 0)$, where $\tau_w(j) = a_j$ for $0 \le j < n$ and $\tau_w(j) = \sqcup$ elsewhere. It takes steps as long as it can, and it halts after $t$ steps if the configuration after $t$ steps is halting. The list of its configurations is its trace.
:::

::: lean def:turm-configuration
:::

A configuration is written as a word $u\,q\,v$. Here $q$ is the state, and $v$ is the content of the tape from the head to the last cell that is not blank. The word $u$ is the content from the first cell that is not blank to the cell left of the head. So the start on $1011$ is $q_0\,1011$, and $10\,q\,11$ says that the head is on the third symbol. The word $v$ starts with the symbol under the head, even when that symbol is blank. A configuration is fixed by its word up to a shift of the tape, which changes nothing in the run.

Like a run of a register program, a run is fixed by the machine and the input, and it may go on for ever. A machine that comes back to a configuration never halts, by the argument of @sec:rgm-machines. The run is an algorithm on configurations, carried out by the Go package `examples/F5/tm`.

::: algorithm alg:turm-run (Run a Turing machine)
1. input: a machine $M$, a word $w$ and a bound $N$ on the number of steps
2. $c \leftarrow (q_0, \tau_w, 0)$, $t \leftarrow 0$
3. while $c$ is not halting: if $t = N$, stop and report that the run has not halted after $N$ steps; otherwise carry out one step on $c$ and set $t \leftarrow t + 1$
4. return $t$ and $c$
:::

The package keeps the tape as a slice that grows in both directions, and its function `Step` carries out one transition in place:

```go file=examples/F5/tm/tm.go region=step
a, ok := m.Delta[Key{c.State, c.Tape.Get(c.Head)}]
if !ok {
    return false
}
c.Tape.Set(c.Head, a.Write)
c.Head += int(a.Move)
c.State = a.Next
return true
```

## A machine that adds

The machine Add has the input alphabet $\{ 1 \}$ and the tape alphabet $\{ 1, \sqcup \}$. On the input $1^x \sqcup 1^y$, two blocks of $1$s with a blank between them, it fills the gap with a $1$, walks to the end, erases the last $1$ and walks back. Its table and its run on $11 \sqcup 1$ are in @fig:turm-trace. The run passes over the $x + y + 1$ symbols twice and takes a few steps to turn, in all $2x + 2y + 4$ steps. @exr:turm-add-proof asks for the proof by counting.

::: figure fig:turm-trace {fig=f5-turm-trace width=1.0}
The machine Add and its run on $11 \sqcup 1$, the input $2, 1$ in unary. Left, the seven rows of its table. Right, the configurations $u\,q\,v$ after $0, 1, \dots, 10$ steps, with the state in bold immediately left of the symbol under the head. The run halts in $h$ after $10 = 2 \cdot 2 + 2 \cdot 1 + 4$ steps, with the head on the first symbol of $111$.
:::

## Computing a function

A Turing machine reads and writes words. To compute a function on numbers it must write the numbers as words, and the simplest way is unary: the number $x$ is the word $1^x$ of $x$ ones.

::: definition def:turm-computable (Turing computable function)
Let $f \colon \mathbb{N}^k \rightharpoonup \mathbb{N}$ be a partial function. A Turing machine $M$ with $1 \in \Sigma$ *computes* $f$ if for every $x_1, \dots, x_k$, the run of $M$ on the word $1^{x_1} \sqcup 1^{x_2} \sqcup \cdots \sqcup 1^{x_k}$

1. halts exactly when $f(x_1, \dots, x_k) \downarrow$, and
2. then halts with $1^{f(x_1, \dots, x_k)}$ on the tape from the head to the first blank on its right, and with every other cell blank.

The function $f$ is **Turing computable** if some Turing machine computes it. In the same way $M$ computes a partial function $g \colon \Sigma^* \rightharpoonup \Sigma^*$ if its run on $w$ halts exactly when $g(w) \downarrow$, and then with $g(w)$ from the head to the first blank and every other cell blank.
:::

::: lean def:turm-computable
:::

So Add computes the function $(x, y) \mapsto x + y$, and it is Turing computable. The condition that every other cell be blank keeps a machine from leaving scratch work beside its answer. It makes the machines easier to combine: a machine that computes $g$ can be started on the output of a machine that computes $f$, and the two together compute $g \circ f$. The condition costs little, since a machine can mark the cells it has used and erase them before it halts. The package checks it in the function `Output`.

Numbers can also be written in binary, as words over $\{ 0, 1 \}$, and @sec:turm-examples does so. Whether a function on $\mathbb{N}$ is computable does not depend on the choice: a machine converts unary into binary and back (@exr:turm-unary-binary). The choice changes the number of steps, which is why Chapter 14 uses binary.

## The machine of D12

D12 defines a Turing machine for counting steps (@def:npc-turing-machine), and it differs from the one here in three details. Its tape has a left end, cell $0$, and a move left at cell $0$ keeps the head there. Its transition function is total, and it halts by entering one of the two states $q_{\mathrm{acc}}$ and $q_{\mathrm{rej}}$, which give the answer yes or no. It decides sets of words, while the machine here computes functions. None of these details changes what can be computed. A machine with partial $\delta$ becomes one with total $\delta$ by sending each missing pair to a halting state. Answers are words $1$ and $0$ on the tape. @thm:turm-one-way shows that each kind of tape simulates the other.

::: check chk:turm-machine
1. Write the configurations of the run of Add on $1 \sqcup$, the input $1, 0$. How many steps does it take, and is the count $2x + 2y + 4$?
2. A machine has the single row $q_0, \sqcup \mapsto \sqcup, \mathrm{R}, q_0$. What does it do on the empty word, and on the word $1$? Which function of one argument does it compute?
3. Write the configuration in which the tape holds $\sqcup 0 1 \sqcup \sqcup$ on the cells $-1, \dots, 3$, the head is on cell $2$ and the state is $q$.
:::
