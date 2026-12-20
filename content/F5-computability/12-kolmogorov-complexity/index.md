---
title: "Kolmogorov complexity"
---

Some strings have short descriptions and some do not. The string $0101 \cdots 01$ of length $64$ is "$01$ thirty-two times", but a string of $64$ coin flips almost always has no description much shorter than itself. This chapter measures a string by the length of the shortest program that prints it.

::: figure fig:kolm-opening {fig=f5-kolm-opening width=1.0}
Three strings of length $64$: a pattern, the first $64$ binary digits of $\pi$, and $64$ bits from SHA-256 in place of coin flips. On the right, the length of the shortest program for each in the small language $D$ of @sec:kolm-descriptions. $D$ finds the pattern and nothing else, so $\pi$ costs as much as the flips.
:::

The measure depends on the machine only up to a constant, and most strings cannot be compressed. Berry's paradox shows that the measure is not computable, and it gives Chaitin's incompleteness theorem. The Go package is `examples/F5/kolm`.

## Goals

After this chapter you can:

- define $C(x)$ and prove the invariance theorem;
- count programs to show that most strings are close to incompressible;
- prove that $C$ is not computable but is computable from above;
- prove Chaitin's incompleteness theorem;
- define $K(x)$ and $\Omega$, and decide halting from the bits of $\Omega$;
- prove lower bounds with incompressible strings.

## Prerequisites

Turing machines and Pal (@def:turm-machine, @prop:turm-palindromes), the universal function (@thm:halt-universal), dovetailing (@alg:halt-dovetail), c.e. sets (@thm:cenum-equivalent-forms) and $\Sigma_1$-completeness (@thm:ginc-sigma-one-complete). The Kraft inequality of D12 (@prop:grd-kraft) is recalled in @sec:kolm-prefix.
