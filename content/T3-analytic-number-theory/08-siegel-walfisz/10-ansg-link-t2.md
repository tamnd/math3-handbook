---
title: "Link: the class number formula"
---

This section is for the readers of T2. The later chapters do not depend on it.

## Siegel's theorem and quadratic fields {#sec:ansg-t2-link link=T2}

*One field.* Let $D$ be a fundamental discriminant and $K = \mathbb{Q}(\sqrt D)$. The zeta function of $K$ is $\zeta_K(s) = \zeta(s) L(s, \chi_D)$, the case of a quadratic field in @thm:dzet-factorization. The class number formula of T2 gives its residue at $s = 1$, and this residue is $L(1, \chi_D)$. For $D < 0$ the result is $L(1, \chi_D) = \frac{2 \pi h}{w \sqrt{|D|}}$, which Section 8.7 quotes. Here $h$ is the number of ideal classes of $K$. The classes of ideals correspond to the reduced forms: the ideal with the basis $a$, $\frac{-b + \sqrt D}{2}$ belongs to the form $(a, b, c)$. T2 also turns the formula into a finite sum (@thm:dzet-finite-formula). For $D < -4$ it reads $h = -\frac{1}{|D|} \sum_{a < |D|} a \, \chi_D(a)$.

*Two fields.* The product of four functions in @lem:ansg-four-factors has a meaning too. Let $D_1 \neq D_2$ be fundamental discriminants and $M = \mathbb{Q}(\sqrt{D_1}, \sqrt{D_2})$, a field of degree $4$. It contains three quadratic fields, and the third one has the character that induces $\chi_{D_1} \chi_{D_2}$. If $D_1$ and $D_2$ are coprime, the product is exactly the zeta function of $M$. So $b(n)$ is the number of ideals of norm $n$ in $M$, and now it is clear that $b(n) \ge 0$. For $D_1 = -3$ and $D_2 = -4$ the field is $\mathbb{Q}(e^{2 \pi i / 12})$. A prime $p \equiv 1 \pmod{12}$ splits into four ideals of norm $p$, and $b(p) = 4$.

*Real fields.* For $D > 0$ the formula is $L(1, \chi_D) = \frac{2 h \log \varepsilon_D}{\sqrt D}$ with the fundamental unit $\varepsilon_D > 1$. Siegel's theorem then bounds only the product $h \log \varepsilon_D$ from below. It cannot separate the two factors. It is an open problem whether $h = 1$ for infinitely many real quadratic fields.
