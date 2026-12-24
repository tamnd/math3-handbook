---
title: "Link: one tape and regular languages"
---

This section is for the readers of D2 Combinatorics. The later chapters do not depend on it. It shows what a machine with one tape can do in little more than $n$ steps.

## Little time on one tape {#sec:tihi-link-one-tape link=D2}

D2 Combinatorics counts words with [[finite-automaton|finite automata]] (@def:tfm-automaton). Such a machine reads its input once from left to right and has its states and no other memory. The sets that finite automata decide are the [[regular-language|regular languages]]. An automaton needs $n$ steps. What can a machine with a tape do if it gets only a little more time?

For one tape the answer is: nothing more. J. Hartmanis proved the following in 1968 [@hartmanis1968]. We state it here, and @exr:tihi-crossing leads through a proof.

::: theorem thm:tihi-regular (Little time on one tape) {lean="none: Mathlib has regular languages and has no machine with one tape and a count of its steps that decides a set"}
If a machine with one tape, on which the input is written, decides $A$ in time $o(n \log n)$, then $A$ is a regular language.
:::

The proof counts how often the head crosses a border between two cells. The *crossing sequence* at a border is the list of the states in which the head crosses it, in the order of time. F5 used these lists for its lower bound for the palindromes. They contain all that one side of the tape learns about the other. If the crossing sequences at two borders of a word are equal, we can cut out the part between them, and the machine does not notice it.

The time is the sum of the lengths of all crossing sequences. If the time is $o(n \log n)$, then on average a sequence is shorter than any fixed multiple of $\log n$. There are fewer than $n$ different sequences that are so short, so some of them occur again and again. One can then shorten each word without losing its longest crossing sequence. It follows that the crossing sequences of all words together have a bounded length. A finite automaton can then guess them from left to right, one border after another, and check that neighbors fit together.

The bound is sharp. The set $\{ 0^k 1^k : k \geq 0 \}$ is not regular. A machine with one tape decides it in time $O(n \log n)$. It checks that no $0$ comes after a $1$, and then it sweeps over the word again and again. In each sweep it compares the parity of the number of remaining zeros with the parity of the number of remaining ones, and it erases every second $0$ and every second $1$. After about $\log n$ sweeps nothing remains, and the two numbers were equal exactly if all parities agreed.

With a second tape this is false. The machine Pal2 of @sec:tihi-opening decides the palindromes in $3n + 4$ steps, and they are not a regular language.

::: check chk:tihi-link-one-tape
1. A machine with one tape decides a set that is not regular. What do we know about its time $T(n)$?
2. How many sweeps does the machine for $\{ 0^k 1^k : k \geq 0 \}$ need for $0^5 1^5$, if a sweep erases every second letter of each kind, starting with the first?
:::
