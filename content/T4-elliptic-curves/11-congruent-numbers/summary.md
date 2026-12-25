---
title: Summary
---

- An integer $n$ is congruent when it is the area of a right triangle with rational sides. It suffices to treat squarefree $n$. The numbers 5, 6 and 7 are congruent, and 1, 2 and 3 are not (@prop:cnum-five-six-seven, @prop:cnum-one-two-three).
- The triangles of area $n$, with signs, match the points of $E_n : y^2 = x^3 - n^2x$ with $y \neq 0$, by explicit maps both ways (@def:cnum-curve, @thm:cnum-triangles-points).
- So $n$ is congruent exactly when $E_n(\mathbb{Q})$ has positive rank (@thm:cnum-congruent-rank).
- The torsion of $E_n(\mathbb{Q})$ is always the four points $O$, $(0, 0)$, $(\pm n, 0)$, by reduction modulo primes $p \equiv 3 \pmod 4$. So one triangle gives infinitely many, and their sizes grow fast, as for the multiples of $(-3, 9)$ on $E_6$; even the first triangle can be large, as for $n = 157$ (@thm:cnum-torsion, @prop:cnum-infinitely-many).
- The curve $E_n$ is the quadratic twist of $E_1$ by $n$, and $\#E_n(\mathbb{F}_p) = p + 1 - (n/p)\,a_p(E_1)$ (@def:cnum-twist, @prop:cnum-twist-count).
- For squarefree $n$, the root number of $E_n$ is $-1$ exactly for $n \equiv 5, 6, 7 \pmod 8$. If Ш is finite, the rank is odd exactly in these classes (@thm:cnum-parity, stated).
- Tunnell's theorem: a squarefree congruent $n$ satisfies $A(n) = 2B(n)$ if $n$ is odd and $C(n/2) = 2D(n/2)$ if $n$ is even. The converse holds under the conjecture of Birch and Swinnerton-Dyer. The counts settle every squarefree $n \leq 50$ (@thm:cnum-tunnell, stated, @prop:cnum-tunnell-table).
- The primes $p \equiv 5, 7 \pmod 8$ and the numbers $2p$ with $p \equiv 3 \pmod 4$ are congruent. Tian found infinitely many congruent numbers with any number of prime factors in each of the classes 5, 6, 7 (@prop:cnum-heegner, @prop:cnum-tian, both stated).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $E_n$ | the congruent number curve $y^2 = x^3 - n^2 x$ | @sec:cnum-curve |
| $\mathcal{T}_n$ | the rational triples $(a, b, c)$ with $a^2 + b^2 = c^2$ and $ab = 2n$ | @sec:cnum-curve |
| $T_1, T_2, T_3$ | the points $(0, 0)$, $(n, 0)$, $(-n, 0)$ of order 2 on $E_n$ | @sec:cnum-curve |
| $E^{(d)}$ | the quadratic twist of $E$ by $d$ | @sec:cnum-twists |
| $a_p(E)$ | the trace $p + 1 - \#E(\mathbb{F}_p)$ | @sec:cnum-twists |
| $w(E)$ | the root number of $E$, the sign of its functional equation | @sec:cnum-twists |
| $s$ | the 2-Selmer rank of $E_n$, with $2^{s + 2}$ elements in the 2-Selmer group | @sec:cnum-twists |
| $A(m)$ | the number of integer points of $x^2 + 2y^2 + 8z^2 = m$ | @sec:cnum-tunnell |
| $B(m)$ | the number of integer points of $x^2 + 2y^2 + 32z^2 = m$ | @sec:cnum-tunnell |
| $C(m)$ | the number of integer points of $x^2 + 4y^2 + 8z^2 = m$ | @sec:cnum-tunnell |
| $D(m)$ | the number of integer points of $x^2 + 4y^2 + 32z^2 = m$ | @sec:cnum-tunnell |
