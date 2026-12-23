---
title: "Link: finite automata"
---

## Automata as Turing machines {#sec:turm-automata-link link=D2}

This section links the chapter to the [[finite-automaton|finite automata]] of D2 (@def:tfm-automaton), and the rest of the volume does not depend on it. An automaton reads a word one letter at a time, from left to right, and keeps nothing but its state. A Turing machine can do the same: it reads the letter under the head, moves right, and never looks back. So an automaton is a Turing machine whose head only moves right, and the head that can turn back is what the machine adds.

::: proposition prop:turm-automaton (Automata are Turing machines that move right) {lean="none: this library has no link yet between Mathlib's automata and the machines of this chapter"}
1. Let $A$ be a finite automaton over $\Sigma$ with the states $S$, the start $s_0$ and the transitions $\delta_A$. The Turing machine $M_A$ with the states $S$, the start $s_0$ and the rows $s, a \mapsto a, \mathrm{R}, \delta_A(s, a)$ for $s \in S$ and $a \in \Sigma$ has the following run. On every word $w$ it halts after $|w|$ steps, in the state in which $A$ ends on $w$.
2. Let $M$ be a Turing machine that moves its head right in every step, and let $H$ be a set of its states. The words $w \in \Sigma^*$ on which $M$ halts in a state of $H$ form a [[regular-language|regular language]].
:::

::: proof
1. Number the letters of $w$ as $a_1 \cdots a_n$, as D2 does, so that $a_i$ is on the cell $i - 1$. By induction on $i$, after $i \le |w|$ steps the head of $M_A$ is on cell $i$, the tape still holds $w$, and the state is the state $s_i$ in which $A$ is after reading $a_1 \cdots a_i$. After $|w|$ steps the head is on a blank, and $M_A$ has no row for a blank, so it halts in $s_{|w|}$.
2. Let $Q$ be the states of $M$. The head reads each cell of the input once, the first time it gets there. So the run up to the moment the head leaves the input is fixed by the letters one at a time. Build an automaton with the states $Q$ and a copy $[q]$ of each state, which means "$M$ has halted in $q$". From $q$ on the letter $a$ it goes to $p$ if $\delta(q, a) = (b, \mathrm{R}, p)$, and to $[q]$ if $\delta(q, a)$ is undefined; from $[q]$ it stays in $[q]$. When the input runs out in the state $q$, the head is on a blank with only blanks to its right, so the rest of the run does not depend on $w$. It halts within $|Q|$ steps in a state $g(q)$, or it repeats a state and never halts. The accepting states are the $[q]$ with $q \in H$ and the $q$ for which $g(q)$ is defined and lies in $H$.
:::

So with the halting state as the answer, the machines that only move right accept exactly the regular languages. A machine that writes its answer on the tape is as easy to build. Change the rows of $M_A$ to erase each letter. On the blank, add a row that writes $1$ in an accepting state and $0$ in the others, and a row that moves back onto it. The new machine decides the language of $A$ in $|w| + 2$ steps. So every regular language is decidable. @fig:turm-automaton runs $M_A$ for an automaton with two states.

::: figure fig:turm-automaton {fig=f5-turm-automaton width=1.0}
Left, the automaton with the states $e$ and $o$ that accepts the words over $\{ 0, 1 \}$ with an even number of $1$s. Right, the run on $1001$ of the Turing machine $M_A$ built from it. The tape never changes and the head never turns, and the run halts in $e$ after $4$ steps, so the word is accepted.
:::

The converse fails. The palindromes over $\{ 0, 1 \}$ are decidable by @prop:turm-palindromes, and they are not regular. Suppose an automaton with $m$ states accepted them. Among the $m + 1$ words $0^i$ for $i = 0, \dots, m$, two words $0^i$ and $0^j$ with $i < j$ lead it to the same state, by the pigeonhole principle. From that state it reads $1\,0^i$, so it ends in the same state on $0^i\,1\,0^i$ and on $0^j\,1\,0^i$. It accepts both or neither. But the first word is a palindrome and the second is not.

The proof shows what an automaton lacks. It must remember the first half of the word to compare it with the second half, and $m$ states hold only $m$ different memories. Pal has few states too, but it does not need to remember the word: the word stays on the tape, and Pal walks back to read it again. A machine that can move both ways but cannot write still accepts only the regular languages, as Rabin and Scott, and independently Shepherdson, proved in 1959 [@rabinscott1959; @shepherdson1959]. What it gains is the use of the tape as memory, and that takes both the head that turns and the head that writes.
