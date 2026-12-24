---
title: Turing machines, time and the hierarchy theorems
---

A palindrome reads the same in both directions. @fig:tihi-palindromes shows two machines that check one palindrome of ten letters. The machine with one tape carries each letter over the rest of the word. The machine with two tapes copies the word and then compares it with the copy in one pass.

::: figure fig:tihi-palindromes {fig=d14-tihi-palindromes width=0.95}
The positions of the heads against the time, on the palindrome $0110110110$. Left, the head of the machine Pal of F5 with one tape, which takes $67$ steps. Right, the two heads of a machine with two tapes, which takes $34$ steps. The solid line is the head of the first tape, and the dashed line is the head of the second.
:::

For ten letters the second machine is twice as fast. For a million letters it is more than a hundred thousand times as fast. So the time of a problem depends on the machine that we allow. How much? And if we fix the machines, can they solve more problems when they get more time?

## Goals

After this chapter you can:

- define the class $\mathrm{DTIME}(T)$, and prove that constant factors do not matter in it;
- add a clock to a machine;
- simulate many tapes on two tapes at the cost of a logarithm, with head moves that do not depend on the input;
- prove the time hierarchy theorem, and derive from it that $\mathrm{P} \neq \mathrm{EXP}$;
- prove the hierarchy theorem for nondeterministic time;
- explain why these theorems need a bound that a machine can compute;
- carry an equality of two classes to larger time bounds.

## Prerequisites

From F5 you need Turing machines with one tape and with several tapes (Chapter 2), the halting problem (Chapter 6) and the class $\mathrm{TIME}(t)$ (Chapter 14). From D12 you need the classes $\mathrm{P}$ and $\mathrm{NP}$, verifiers, and reductions in polynomial time (Chapter 11). One count uses the binary counter of D12, Section 1.4.
