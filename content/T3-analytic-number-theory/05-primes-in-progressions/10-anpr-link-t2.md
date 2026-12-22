---
title: "Link: the class number formula"
---

This section is for the readers of T2. The later chapters do not depend on it.

## Real characters and quadratic fields {#sec:anpr-t2-link link=T2}

Section 5.4 uses the numbers $r(n) = \sum_{d \mid n} \chi_D(d)$. For a fundamental discriminant $D$ they have a meaning: $r(n)$ is the number of ideals of norm $n$ in the ring of integers of $K = \mathbb{Q}(\sqrt D)$. So it is clear that $r(n) \ge 0$, and that the ideal $(m)$ gives $r(m^2) \ge 1$. The zeta function of $K$ is $\zeta_K(s) = \zeta(s)\, L(s, \chi_D)$.

The class number formula of T2 says that $\zeta_K$ has a simple pole at $s = 1$, and its residue is a product of positive numbers. By the factorization the residue is $L(1, \chi_D)$. So $L(1, \chi_D) > 0$. For $D < 0$ the formula is
$$ L(1, \chi_D) = \frac{2 \pi h}{w \sqrt{|D|}} , $$
with the class number $h$ and the number $w$ of roots of unity in $K$. For $D = -4$ we have $h = 1$ and $w = 4$, and the value is $\frac\pi4$. For $D = -163$ we have $h = 1$ and $w = 2$, and the value is $\frac{\pi}{\sqrt{163}} = 0.246069\ldots$ So the least value in Section 5.4 belongs to a field with class number 1.

Since $h \ge 1$, we get $L(1, \chi_D) \ge \frac{\pi}{\sqrt{|D|}}$ for $D < -4$. This is better than @thm:anpr-lower-bound by a factor $\log |D|$, and Dirichlet himself used the class number for this purpose.

T2 treats all characters modulo $q$ in one step (@thm:dzet-factorization, @cor:dzet-nonvanishing). The zeta function of the field $\mathbb{Q}(e^{2\pi i/q})$ is the product of the functions $L(s, \chi)$ for the primitive characters behind the characters modulo $q$. It has a simple pole at $s = 1$, and only $\zeta(s)$ can give it. So no other factor is 0. Dirichlet's theorem follows as in Section 5.2 (@thm:dzet-dirichlet). The proof in this chapter needs no number field, and it is the one that later chapters make quantitative.
