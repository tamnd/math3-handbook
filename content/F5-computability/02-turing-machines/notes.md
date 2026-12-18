---
title: Notes
---

## History

Turing's paper "On computable numbers, with an application to the Entscheidungsproblem" was received in May 1936 and published at the end of that year, with a correction in 1937 [@turing1937]. It defined the machines, argued in Section 9 that they capture every computation by a person, built a universal machine, and proved that no machine decides whether a given machine ever prints the symbol $0$. Church had reached the same answer to Hilbert's problem a few months earlier with the λ-calculus, and Turing proved in an appendix that the two notions agree. Post's "worker" of the same year moves along boxes and marks them, a machine in all but name [@post1936]. Gödel, who had not accepted Church's definition as the definition of all algorithms, accepted Turing's analysis.

The variants of @sec:turm-variants were studied in the 1950s and 1960s, when machines with several tapes became the standard model for counting steps. Shannon showed in 1956 that two symbols, or two states, suffice for a universal machine. Minsky proved that two counters suffice [@minsky1961], and Hennie proved the square lower bound for the palindromes on one tape [@hennie1965]. Rabin and Scott studied the finite automata [@rabinscott1959], and they and Shepherdson showed independently that a head that moves both ways but cannot write gains nothing [@shepherdson1959].

Radó defined the busy beaver in 1962 as a simple example of a function that no machine computes [@rado1962]. Lin settled $n = 3$ in his thesis of 1963 [@lin1965], and Brady settled $n = 4$ [@brady1983]. Marxen and Buntrock found the champion with five states in 1989, and the collaboration bbchallenge proved in 2024 that no machine with five states runs longer [@bbchallenge2026].

## Where it goes

Chapter 4 states the Church-Turing thesis, with @thm:turm-equivalence as its first evidence. Chapter 6 builds a universal Turing machine, a machine that runs any machine from its table, proves that the halting problem is undecidable, and shows that $\Sigma$ grows faster than every computable function. Chapter 7 reduces the halting problem to other problems, often by coding the configurations of @def:turm-configuration. Chapter 12 measures the information in a word by the length of the shortest program that prints it. Chapter 14 counts steps with the machines of @def:turm-multitape, and the square of @thm:turm-multitape is why the class P does not depend on the number of tapes. The Cook-Levin theorem of D12 writes the space-time diagram of a run as a formula of propositional logic, one variable for each cell, step and symbol.

## Other books

[@cutland1980, Chapter 3] presents Turing machines and their equivalence with the unlimited register machine, at the level of @sec:turm-equivalence. [@minsky1967] treats Turing machines, universal machines and the machines with two registers with many diagrams. Turing's paper [@turing1937] is long but readable, with some errors in the first universal machine that later readers corrected.

Mathlib has several kinds of Turing machines in the namespace `Turing` [@mathlib2026]. `Turing.TM0.Machine` is a machine with one tape close to @def:turm-machine, with `Turing.TM0.step` for a step and `Turing.TM0.eval` for the output of a run. The tape is `Turing.Tape`, with the directions `Turing.Dir` and the lemma `Turing.Tape.move_left_right` of @exr:turm-lean. Richer machines with several stacks are compiled into simpler ones, as in @sec:turm-variants: `Turing.TM1to0.tr_eval` and `Turing.TM2to1.tr_eval` say that the compiled machine has the same output. `Turing.PartrecToTM2.tr_eval` compiles the partial recursive functions of Chapter 4 into such machines, a form of @thm:turm-simulates-regm.
