---
title: "Link: the class number formula"
---

This section is for the readers of T2. The later chapters do not depend on it.

## Siegel's theorem and quadratic fields {#sec:ansg-t2-link link=T2}

*One field.* Let $D$ be a fundamental discriminant and $K = \mathbb{Q}(\sqrt D)$. The zeta function of $K$ is $\zeta_K(s) = \zeta(s) L(s, \chi_D)$, the case of a quadratic field in @thm:dzet-factorization. The class number formula of T2 gives its residue at $s = 1$, and this residue is $L(1, \chi_D)$. For $D < 0$ the result is $L(1, \chi_D) = \frac{2 \pi h}{w \sqrt{|D|}}$, which Section 8.7 quotes. Here $h$ is the number of ideal classes of $K$, and the ideal with the basis $a$, $\frac{-b + \sqrt D}{2}$ belongs to the reduced form $(a, b, c)$. T2 also turns the formula into a finite sum (@thm:dzet-finite-formula).

*Two fields.* Let $D_1 \neq D_2$ be coprime fundamental discriminants and $M = \mathbb{Q}(\sqrt{D_1}, \sqrt{D_2})$, a field of degree $4$. Then the product of four functions in @lem:ansg-four-factors is the zeta function of $M$. So $b(n)$ is the number of ideals of norm $n$ in $M$, and this shows again $b(n) \ge 0$. For $D_1 = -3$ and $D_2 = -4$ the field is $\mathbb{Q}(e^{2 \pi i / 12})$. A prime $p \equiv 1 \pmod{12}$ splits into four ideals of norm $p$, and $b(p) = 4$.

*Real fields.* For $D > 0$ the formula is $L(1, \chi_D) = \frac{2 h \log \varepsilon_D}{\sqrt D}$ with the fundamental unit $\varepsilon_D > 1$. Siegel's theorem then bounds only the product $h \log \varepsilon_D$ from below. It is an open problem whether $h = 1$ for infinitely many real quadratic fields.
