---
title: "Kolmogorov complexity"
---

Some strings have short descriptions and some do not. The string $0101 \cdots 01$ of length $64$ is "$01$ thirty-two times", but a string of $64$ coin flips has no description much shorter than itself. This chapter measures a string by the length of the shortest program that prints it.

::: figure fig:kolm-opening {fig=f5-kolm-opening width=1.0}
Three strings of length $64$: a pattern, the first $64$ binary digits of $\pi$, and $64$ bits from SHA-256 in place of coin flips. On the right, the length of the shortest program for each in the small language $D$ of @sec:kolm-descriptions. $D$ finds the pattern and nothing else, so $\pi$ costs as much as the flips.
:::

The measure depends on the machine only up to a constant, and most strings cannot be compressed at all. The measure is not computable, and Berry's paradox becomes the proof. The same search gives Chaitin's form of the incompleteness theorem, and the halting probability $\Omega$ packs the halting problem into one real number. The last section uses incompressible strings to prove lower bounds. The Go package is `examples/F5/kolm`.

## Goals

After this chapter you can:

- define the complexity $C(x)$ of a string and prove the invariance theorem;
- count programs to show that incompressible strings exist and that most strings are close to incompressible;
- prove that $C$ is not computable, though it is computable in the limit from above;
- prove Chaitin's incompleteness theorem and compare it with Chapter 9;
- define prefix-free machines, the complexity $K(x)$ and Chaitin's $\Omega$, and decide halting from the bits of $\Omega$;
- use incompressible strings to prove that there are infinitely many primes and that palindromes need of the order of $n^2$ steps on one tape.

## Prerequisites

From Chapter 2: one-tape Turing machines (@def:turm-machine) and the machine Pal (@prop:turm-palindromes). From Chapters 6 and 8: the universal function (@thm:halt-universal), dovetailing (@alg:halt-dovetail) and c.e. sets (@thm:cenum-equivalent-forms). From Chapters 9 and 10: $\Sigma_1$-completeness (@thm:ginc-sigma-one-complete) and limit computable functions (@def:ahier-limit-computable). The Kraft inequality of D12 (@prop:grd-kraft) appears beside @sec:kolm-prefix, and the chapter recalls what it uses from it.
