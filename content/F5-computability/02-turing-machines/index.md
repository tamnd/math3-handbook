---
title: "Turing machines"
---

Chapter 1 defined an algorithm as a register program, and nothing in that definition shows that it captures every algorithm. Why should a machine with $\mathrm{inc}$ and $\mathrm{dec}$ do all that a person with paper and pencil can do? In 1936 Turing answered a question of this kind from the other end. He looked at a person who computes, cut the work down to its smallest steps, and found a machine that takes the same steps. @fig:turm-opening shows his machine adding $1$ to the number $1011$ in binary, one step per row.

::: figure fig:turm-opening {fig=f5-turm-opening width=1.0}
The run of the machine Succ of @prop:turm-binary-successor on the input $1011$, the number eleven in binary. Each row is the tape after one more step, with time going down the page; the framed cell is under the head, and the state is on the right. The machine walks right to the end of the input, adds $1$ from the right with a carry, and walks back. After $10$ steps the tape holds $1100$, twelve.
:::

This chapter defines the Turing machine and its runs, and it shows that the machine computes the same partial functions as the register machine of Chapter 1. The first section reads Turing's argument that his machine can do whatever a person can do by rule. The next two define the machine, its configurations and the functions it computes, and they run machines for the successor, for copying and for the palindromes, with the space-time diagram as the picture of a run. The fourth section adds tapes, heads and symbols, and shows that none of them adds power, at the cost of at most a square in time. The fifth compiles register programs into Turing machines and Turing machines into register programs. The sixth, a link to D2, shows that a finite automaton is a Turing machine whose head only moves right. The last section runs all small machines on a blank tape and meets the busy beaver, a function that grows too fast for any machine. The Go package `examples/F5/tm` runs every machine of the chapter, prints its configurations and its space-time diagrams, and counts its steps, so that each number in the text can be checked on your own.

## Goals

After this chapter you can:

- state the steps of Turing's analysis of a person who computes, and say what each step contributes to the definition of the machine;
- run a Turing machine by hand, write its configurations as $u\,q\,v$, and draw its space-time diagram;
- write Turing machines for the successor in binary, for copying a string and for the palindromes, and count their steps;
- simulate a machine with several tapes by a machine with one tape, with the bound on the number of steps, and explain why a one-way tape and two symbols suffice;
- compile a register program into a Turing machine and a Turing machine into a register program, and prove that both models compute the same partial functions;
- see a finite automaton as a Turing machine that only moves right, and prove that the palindromes are decidable but not regular;
- define the busy beaver functions $\Sigma(n)$ and $S(n)$, and find their values for $n \le 3$ by a search over all machines.

## Prerequisites

From Chapter 1 you need register machines and programs (@def:rgm-program), configurations and runs (@def:rgm-configuration), partial functions and computable functions (@def:rgm-partial-function, @def:rgm-computable), the macros of @sec:rgm-macros and the decidable sets (@def:rgm-decidable). From F1 you need functions, induction and the pigeonhole principle. Words over an alphabet and their lengths are used as in F2. The Turing machine of D12 (@def:npc-turing-machine) and the finite automaton of D2 (@def:tfm-automaton) appear beside the machines of this chapter, and the chapter recalls what it uses from them.
