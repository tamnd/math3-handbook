---
title: Summary
---

- The statements $\pi(x) \sim \frac{x}{\log x}$, $\theta(x) \sim x$, $\psi(x) \sim x$ and $p_n \sim n \log n$ are equivalent (@prop:anpt-equivalents).
- An error term for $\psi(x)$ gives one for $\pi(x) - \operatorname{li}(x)$ (@prop:anpt-transfer), and $\operatorname{li}(x)$ has an expansion in powers of $\frac{1}{\log x}$ (@prop:anpt-li-expansion).
- $-\frac{\zeta'(s)}{\zeta(s)}$ has only the pole at 1 on the line $\sigma = 1$ (@lem:anpt-log-derivative). A zero there would contradict $\psi(x) \sim x$ (@prop:anpt-converse).
- A bounded function has a convergent integral if its Laplace transform continues across the line $\operatorname{Re} z = 0$ (@thm:anpt-newman). For $a_n \ge 0$ this gives $A(x) \sim cx$ (@thm:anpt-tauberian).
- The prime number theorem is the case $a_n = \Lambda(n)$ (@thm:anpt-prime-number).
- The theorem of Wiener and Ikehara needs no bound for $A(x)$ (@thm:anpt-wiener-ikehara, @prop:anpt-ikehara-smooth).
- $M(x) = o(x)$, $\sum \frac{\mu(n)}{n} = 0$ and $\sum \frac{\Lambda(n) - 1}{n} = -2\gamma$ (@thm:anpt-mobius).
- Selberg's formula has an elementary proof (@thm:anpt-selberg), and it leads to the theorem without complex numbers.
- There are about $\frac{x \log \log x}{\log x}$ products of two primes up to $x$ (@prop:anpt-two-primes).
- Legendre's recursion finds $\pi(x)$ in $O(x^{3/4})$ steps (@alg:anpt-prime-count).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{li}(x)$ | the logarithmic integral, the integral of $1/\log t$ from 2 to $x$ | @sec:anpt-opening |
| $M(x)$ | the sum of the Möbius function $\mu(n)$ over $n$ at most $x$ | @sec:anpt-mobius |
