---
title: Summary
---

- An element $b \in B$ is integral over $A$ when it is a root of a monic polynomial over $A$. This holds exactly when $A[b]$ is a finite $A$-module, or when $b$ acts on a faithful $A[b]$-module that is finite over $A$ (@thm:intx-integral-criteria). The proof is the determinant trick (@lem:intx-determinant-trick).
- Sums and products of integral elements are integral, and integral extensions compose in towers (@prop:intx-tower). So the integral closure of $A$ in $B$ is a subring.
- A unique factorization domain is integrally closed (@prop:intx-ufd-normal). The integral closure of $\mathbb{Z}$ in $\mathbb{Q}(\sqrt d)$ is $\mathbb{Z}[\sqrt d]$ for $d \equiv 2, 3 \pmod 4$ and $\mathbb{Z}[(1 + \sqrt d)/2]$ for $d \equiv 1 \pmod 4$ (@prop:intx-quadratic).
- Integral closure commutes with localization, and being integrally closed is a local property (@prop:intx-normal-local).
- In an integral extension of domains, $A$ is a field exactly when $B$ is (@prop:intx-field). Lying over, incomparability and going up hold for every integral extension (@thm:intx-lying-over, @prop:intx-incomparability, @thm:intx-going-up), so $\dim B = \dim A$ (@cor:intx-dimension).
- Going down holds for an integral extension $A \subseteq B$ when $B$ is a domain and $A$ is integrally closed (@thm:intx-going-down). Without the second condition it can fail (@exr:intx-going-down-fails).
- Over a prime $p$, $\mathbb{Z}[i]$ has one prime when $p = 2$, two when $p \equiv 1 \pmod 4$, and one when $p \equiv 3 \pmod 4$. The fibre is read from $x^2 + 1$ modulo $p$, and $efg = 2$ (@prop:intx-gaussian-fibres).
- Let $A$ be an integrally closed Noetherian domain, and $L$ a finite separable extension of its field of fractions. The integral closure of $A$ in $L$ is a finite $A$-module (@thm:intx-finite-closure). The proof uses the trace form, which is nondegenerate (@lem:intx-trace-form).
- The discriminant of $\mathbb{Z}[\sqrt d]$ is $4d$, and that of $\mathbb{Z}[(1 + \sqrt d)/2]$ is $d$. A subring of index $m$ has $m^2$ times the discriminant (@prop:intx-discriminant).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\overline{A}$ | the integral closure of a domain $A$ in its field of fractions | @sec:intx-closure |
| $\mathcal{O}$ | the integral closure of $\mathbb{Z}$ in $\mathbb{Q}(\sqrt d)$ | @sec:intx-closure |
| $\operatorname{disc}(w_1, \dots, w_n)$ | the discriminant of a basis, $\det(\operatorname{Tr}(w_i w_j))$ | @sec:intx-finite |
| $\mathcal{O}_L$ | the ring of integers of a number field $L$ | @sec:intx-closure |
