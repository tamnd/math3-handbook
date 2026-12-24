---
title: "Link: Pell's equation"
---

## Pell's equation in T1 {#sec:mrdp-link-pell link=T1}

This section links the chapter to [[pell-equation|Pell's equation]] in T1 (@def:pell-equation), and the rest of the volume does not depend on it. T1 solves $x^2 - d y^2 = 1$ for every $d \ge 2$ that is not a square. By @thm:pell-all-solutions, the integer solutions are the pairs with $x + y \sqrt{d} = \pm \varepsilon^n$, $n \in \mathbb{Z}$, where $\varepsilon = x_1 + y_1 \sqrt{d}$ is the fundamental solution (@def:pell-fundamental), the positive one with the least $y_1$. For $d = a^2 - 1$ that solution is $(a, 1)$, since $y = 1$ already gives $x^2 = a^2$. The solutions in $\mathbb{N}$ are then the $\varepsilon^n$ with $n \ge 0$, so @thm:mrdp-pell-solutions is the case $d = a^2 - 1$ of T1's theorem. The addition formulas of @sec:mrdp-pell with $m = 1$ are @prop:pell-recurrence with $(x_1, y_1) = (a, 1)$.

The case $d = a^2 - 1$ suits the proof because the fundamental solution is a polynomial in $a$, and part 2 of @prop:mrdp-congruences can change $a$ while keeping residues. For general $d$, T1 finds the fundamental solution by continued fractions.

T1 Chapter 9 treats [[diophantine-equation|Diophantine equations]] one family at a time, by factoring, congruences, size and descent. @thm:mrdp-tenth says that this is unavoidable, since no single method decides them all.


## Other rings {#sec:mrdp-link-rings link=T1}

Over $\mathbb{Z}$ the problem is the same as over $\mathbb{N}$, by @sec:mrdp-problem. Over $\mathbb{Q}$ no refereed answer is known as of December 2026. A preprint of OpenAI, dated October 6, 2026, claims that there is no algorithm over $\mathbb{Q}$ either [@openai2026aa], and this chapter does not use it. Julia Robinson showed that $\mathbb{Z}$ is definable in the field $\mathbb{Q}$ by a first-order formula [@robinson1949], so the full first-order theory of $\mathbb{Q}$ is undecidable (@prop:ginc-robinson-q). Her formula uses universal quantifiers, so it gives no Diophantine definition of $\mathbb{Z}$ in $\mathbb{Q}$. Over the ring of integers of a number field, Koymans and Pagano proved in 2024 that no algorithm exists, and so for every infinite ring finitely generated over $\mathbb{Z}$ [@koymanspagano2024]. Alpöge, Bhargava, Ho and Shnidman gave an independent proof for rings of integers [@alpogebhargavahoshnidman2025].
