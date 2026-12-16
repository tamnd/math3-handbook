---
title: Exercises
---

::: exercise exr:npc-encode-graph {level=1}
Write the 4-cycle with the vertices 0, 1, 2, 3 as an adjacency matrix code and as a list of edges in binary, with the number of vertices first. How many bits does each code have? Give a string that is the code of no graph under each encoding.
:::

::: exercise exr:npc-certificates-hand {level=1}
Give certificates for these yes instances, and say what the verifier tests for each. The instances are CLIQUE for the graph of @fig:npc-complement and $k = 2$; HAM-CYCLE for the complement $\overline G$ of that figure; SUBSET-SUM for $(7, 11, 13, 17, 19;\ 50)$; COMPOSITE for 221.
:::

::: exercise exr:npc-reduce-hand {level=1}
Apply the reduction of @prop:npc-independent-clique to the path with the vertices 1, 2, 3, 4, 5 and $k = 3$. Draw $\overline G$, find a clique of 3 vertices in it, and check that it is an independent set of the path.
:::

::: exercise exr:npc-unary-subset-sum {level=2}
Let UNARY-SUBSET-SUM be SUBSET-SUM with all numbers written in unary, as $1^{a_1} 0 1^{a_2} 0 \cdots 0 1^t$. Show that it is in P. Why does this not show that SUBSET-SUM is in P?
:::

::: exercise exr:npc-divisor-search {level=2}
Let DIVISOR be the set of the pairs $(x, y)$ of numbers in binary such that $x$ has a divisor $d$ with $2 \le d \le y$. Show that DIVISOR is in NP. Show that a procedure that decides DIVISOR finds the prime factorization of $x$ with $O((\log x)^2)$ calls.
:::

::: exercise exr:npc-preorder {level=2}
Show that $A \le_p A$ for every $A$. Show that if $A \in \mathrm{P}$ and $B$ is neither $\emptyset$ nor $\{0, 1\}^*$, then $A \le_p B$. Why must $B$ be neither of these two sets?
:::

::: exercise exr:npc-union-intersection {level=2}
Show that NP is closed under union and intersection: if $A, B \in \mathrm{NP}$, then $A \cup B$ and $A \cap B$ are in NP. Show the same for P.
:::

::: exercise exr:npc-search-ham {level=2}
Let $D$ decide HAM-CYCLE. Give an algorithm that finds a Hamiltonian cycle of $G$, when there is one, with at most $m + 1$ calls of $D$ for a graph with $m$ edges. Prove that the edges left at the end form a Hamiltonian cycle.
:::

::: exercise exr:npc-one-tape {level=3}
Show that a Turing machine with $k$ tapes that runs in time $t(n) \ge n$ can be simulated by a one-tape machine in time $O(t(n)^2)$. Hint: keep the $k$ tapes on one tape in $k$ tracks, with a mark at the place of each head. Let one step of the simulation sweep over the used part of the tape twice.
:::

::: exercise exr:npc-space {level=3}
A machine works in polynomial space if it visits at most $p(n)$ cells on inputs of length $n$. Show that the search of @thm:npc-np-in-exp works in polynomial space, so that every problem in NP is decided in polynomial space. Why does the time not show the same?
:::

::: exercise exr:npc-p-np-conp {level=3}
Show that if $\mathrm{P} = \mathrm{NP}$, then $\mathrm{NP} = \mathrm{coNP}$. Show also that if some NP-complete problem is in coNP, then $\mathrm{NP} = \mathrm{coNP}$.
:::

::: exercise exr:npc-halting {level=3}
Let HALT be the set of the pairs $(M, x)$ such that the Turing machine $M$ halts on the input $x$. Show that HALT is NP-hard. Hint: for $A \in \mathrm{NP}$ with a verifier $V$, map $x$ to a machine that tries all certificates for $x$ and halts when one works.
:::

::: exercise exr:npc-edmonds-paper {level=4 source=edmonds1965}
Edmonds [@edmonds1965] explains in a digression what he means by an efficient, or good, algorithm. Read it. State his notion and his reasons for it, and compare it with the class P. Then explain why the Tutte-Berge formula for the size of a largest matching gives short certificates for both answers of "does $G$ have a matching of $k$ edges?". So this problem is in $\mathrm{NP} \cap \mathrm{coNP}$ even without his algorithm.
:::

::: exercise exr:npc-hartmanis-paper {level=4 source=hartmanis1965}
Hartmanis and Stearns [@hartmanis1965] define classes of problems by the time of multitape Turing machines. Read their definition of a time complexity class and their hierarchy theorem. State the theorem, and explain why it shows that P is a proper subset of EXP.
:::

::: exercise exr:npc-ladner-paper {level=4 source=ladner1975}
Ladner [@ladner1975] builds a problem in NP that is neither in P nor NP-complete when $\mathrm{P} \ne \mathrm{NP}$. Read the construction. The set agrees with an NP-complete problem on some ranges of input lengths and is empty on others, and the ranges are chosen by a slow computation. Explain why every machine in polynomial time fails on some range, why every reduction from the NP-complete problem fails on some range, and why the set stays in NP.
:::

::: exercise exr:npc-fortnow-paper {level=4 source=fortnow2009}
Fortnow [@fortnow2009] describes a world in which $\mathrm{P} = \mathrm{NP}$, and several approaches to proving $\mathrm{P} \ne \mathrm{NP}$ with the barriers they met. Summarize his description of that world, and list the approaches and the reasons each has not succeeded. Which of them meet the barrier of @sec:npc-conp, of Baker, Gill and Solovay?
:::

::: exercise exr:npc-adder-compute {level=2 compute=true}
Write a Turing machine that adds two binary numbers, and run it with `Run` from `examples/D12/np`. Put the input in columns: one symbol for each place, least significant first, that holds the two bits of that place. Count the steps for all pairs of numbers of $n$ bits, for $n \le 7$. Then compare with a one-tape machine that gets the input as $x + y$, the two numbers one after the other: how does its step count grow?
:::
