---
title: Summary
---

- Many counts obey a recurrence: cut an object of size $n$ into a smaller object and a small part. The towers of Hanoi need $T_n = 2T_{n-1} + 1 = 2^n - 1$ moves (@prop:hanoi-moves), $n$ lines in general position make $L_n = L_{n-1} + n = 1 + n(n+1)/2$ regions (@prop:lines-regions), and the tilings of a $1 \times n$ strip by squares and dominoes number $F_{n+1}$ (@prop:rec-square-domino).
- A linear recurrence of order $k$ with constant coefficients gives $a_n$ as $c_1 a_{n-1} + \dots + c_k a_{n-k} + f(n)$ (@def:linear-recurrence). Its first $k$ terms fix the solution, and for $f = 0$ sums and multiples of solutions are solutions (@prop:rec-solutions).
- The characteristic polynomial is $x^k - c_1 x^{k-1} - \dots - c_k$ (@def:recurrence-characteristic-polynomial), and $r^n$ is a solution exactly when $r$ is a root (@prop:rec-geometric-solution). With $k$ distinct roots the solutions are $b_1 r_1^n + \dots + b_k r_k^n$ (@thm:distinct-roots-solution); the roots may be complex.
- A root $r$ of multiplicity $m$ contributes $q(n) r^n$ with a polynomial $q$ of degree less than $m$ (@thm:repeated-roots-solution). The proof peels off one root at a time with $(\Delta_r a)_n = a_{n+1} - r a_n$ (@lem:rec-peel, @lem:rec-step).
- With an extra term $f(n)$, every solution is one particular solution plus a homogeneous one (@thm:inhomogeneous-solution). For $f(n) = Q(n) s^n$ try $n^m q(n) s^n$, where $m$ is the multiplicity of $s$ as a root (@prop:rec-particular). Fit the start values last.
- The golden ratio $\phi = (1 + \sqrt{5})/2$ and $\psi = (1 - \sqrt{5})/2$ are the roots of $x^2 - x - 1$ (@def:golden-ratio). Binet's formula reads $F_n = (\phi^n - \psi^n)/\sqrt{5}$ (@thm:binet), so $F_n$ is the integer nearest to $\phi^n/\sqrt{5}$ and $F_{n+1}/F_n - \phi = \psi^n / F_n$.
- Fast doubling computes $F_n$ in about $\log_2 n$ rounds from $F_{2k} = F_k(2F_{k+1} - F_k)$ and $F_{2k+1} = F_k^2 + F_{k+1}^2$ (@prop:rec-doubling, @alg:fast-doubling). Binet's formula in `float64` fails first at $n = 76$.
- Some rules that are not linear become linear after a change of the sequence, such as $b_n = \log a_n$ or $b_n = 1/a_n$, or of the index, such as $n = 2^j$ for divide and conquer. A guess from the first terms needs a proof (@pit:rec-guess).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\phi$ | the golden ratio $(1 + \sqrt{5})/2$ | @sec:binet |
| $\psi$ | the other root $(1 - \sqrt{5})/2$ of $x^2 - x - 1$ | @sec:binet |
