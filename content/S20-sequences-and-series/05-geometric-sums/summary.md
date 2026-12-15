---
title: Summary
---

1. A geometric series is the sum $a + ar + \dots + ar^{n-1}$ of the first $n$ terms of a geometric sequence. For $r \ne 1$ the sum is $a \cdot \frac{r^n - 1}{r - 1}$, and for $r = 1$ it is $na$.
2. Count the terms before you use the formula. The exponent of the last term is $n - 1$, not $n$.
3. The sums of a geometric sequence follow a rule $S_n = c\left(r^n - 1\right)$, and each such rule with $c \ne 0$ comes from a geometric sequence.
4. The same algebra gives the factors $x^n - y^n = (x - y)\left(x^{n-1} + x^{n-2}y + \dots + y^{n-1}\right)$. So $2^n - 1$ is not prime when $n$ is not prime.
5. An annuity is a sequence of equal payments at equal steps of time. With $n$ payments $P$ at the rate $i$ for one period, it is worth $P \cdot \frac{(1 + i)^n - 1}{i}$ right after the last payment.
6. Use the rate for one period. A rate of 12 % a year paid monthly is 1 % a month, not 12 % and not 12 % divided by the number of years.
7. The present value of $A$ paid after $k$ periods is $A(1 + i)^{-k}$. The present values of $n$ payments $P$ add up to $P \cdot \frac{1 - (1 + i)^{-n}}{i}$.
8. A loan $L$ is paid back with $n$ equal payments $P = \frac{Li}{1 - (1 + i)^{-n}}$. In the repayment table, the parts that pay back the debt form a geometric sequence with ratio $1 + i$, so in a long loan the first payments are mostly interest.
9. If $P > iL$, the number of payments that clears a debt comes from a logarithm. If $P \le iL$, the debt never gets smaller.
10. To compare offers of payments at different times, move all the payments to the same time with the factor $(1 + i)$, and then compare.
