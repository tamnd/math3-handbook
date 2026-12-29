---
title: Degree, sensitivity and Huang's theorem
---

A Boolean function can be complex in several ways. A program may need to read many of its bits. Many single bits may change its value at one point. Its polynomial may have a high degree. This chapter defines five such measures and compares them. For almost thirty years one comparison was open, the comparison of the sensitivity with the others. In 2019 H. Huang closed it with a short argument about the cube and a matrix with signs.

::: figure fig:dsen-five {fig=d9-dsen-five width=0.5}
Five of the eight vertices of the cube $Q_3$, drawn as filled dots. The thick edges join two filled dots. The middle dot of the path has two filled neighbours, and no set of five vertices does better.
:::

## Goals

After this chapter you can:

- compute the depth $D(f)$, the certificate complexities $C^0(f)$, $C^1(f)$ and $C(f)$, the sensitivity $s(f)$, the block sensitivity $\mathrm{bs}(f)$ and the degree $\deg f$ of a small Boolean function, and prove the chain $s \le \mathrm{bs} \le C \le D$;
- prove $D \le C^0 C^1$, $C \le s \cdot \mathrm{bs}$ and $\deg f \le D(f)$, and give functions that show the gaps between the measures;
- use the integrality of the coefficients to prove that a Boolean function of degree $d$ depends on at most $d 2^{d-1}$ bits;
- prove the inequality of the Markov brothers and use it with a mean over the layers of the cube to prove $\mathrm{bs}(f) \le 2 (\deg f)^2$;
- prove Huang's theorem with a matrix with signs and an interlacing argument, and deduce $s(f) \ge \sqrt{\deg f}$ and $\mathrm{bs}(f) \le 2 s(f)^4$.

## Prerequisites

You need the Fourier expansion of Chapter 1: the [[fourier-expansion-cube|expansion]] and its uniqueness (@thm:wcub-expansion), Parseval's identity (@thm:wcub-parseval) and the coefficients of a [[random-restriction|restriction]] (@prop:wcub-restriction). From Chapter 2 you need the [[influence-of-coordinate|influence]] of a coordinate and the [[total-influence|total influence]] $\mathbf{I}[f]$ (@def:infl-influence) with their formulas by coefficients (@prop:infl-fourier). @sec:dsen-signs and @sec:dsen-huang use the [[hypercube-graph|hypercube]] $Q_n$ (@def:graph-hypercube), [[induced-subgraph|induced subgraphs]], the [[spectral-decomposition|spectral theorem]] for a real [[symmetric-matrix|symmetric matrix]] (@thm:spectral-real), the [[rayleigh-quotient|Rayleigh quotient]] (@thm:rayleigh) and the [[trace|trace]] as the sum of the eigenvalues (@thm:trace-det-eigenvalues). @sec:dsen-markov uses the mean value theorem and the fact that a nonzero polynomial of degree $m$ has at most $m$ roots.
