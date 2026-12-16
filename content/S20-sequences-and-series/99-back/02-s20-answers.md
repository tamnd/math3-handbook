---
title: Answers to the milestone check
---

These are the answers to @sec:s20-milestone-check. The answers to @sec:s20-are-you-ready are on the same page as its questions. After each answer, the brackets name the chapter and the section of this book to read again.

1. The differences are 4, 6, 8, 10, and the second differences are all 2. The $n$-th term is $n(n + 1)$, and the 20th term is $20 \cdot 21 = 420$. (Chapter 1, @sec:npt-differences.)
2. The difference is $\frac{39 - 11}{10 - 3} = 4$, and $a_1 = 11 - 2 \cdot 4 = 3$, so $a_n = 3 + 4(n - 1) = 4n - 1$. Then $4n - 1 = 2026$ gives $n = 506.75$, which is not a whole number, so 2026 is not a term. The terms from 100 to 1000 are $a_{26} = 103$ to $a_{250} = 999$, and there are $250 - 26 + 1 = 225$ of them. (Chapter 2, @sec:ari-nth-term.)
3. $\frac{200 \cdot 201}{2} = 20\,100$. The second sum has the terms $4k + 3$ for $k = 1$ to $99$, so it has 99 terms, and its value is $\frac{99 \cdot (7 + 399)}{2} = 20\,097$. (Chapter 3, @sec:gau-arith-series.)
4. The sum of the first $n$ terms is $\frac{n(n + 1)}{2}$. For $n = 44$ it is 990, and for $n = 45$ it is 1035. So you need 45 terms. (Chapter 3, @sec:gau-backwards.)
5. The ratio is $-2$, so $a_n = 3 \cdot (-2)^{n - 1}$ and $a_{10} = 3 \cdot (-2)^9 = -1536$. For $4, b, 25$ we need $b^2 = 4 \cdot 25 = 100$, so $b = 10$. (Chapter 4, @sec:gsq-nth-term and @sec:gsq-middle.)
6. $\frac{3^{11} - 1}{3 - 1} = \frac{177\,147 - 1}{2} = 88\,573$. (Chapter 5, @sec:gsm-formula.)
7. $\displaystyle\sum_{k=1}^{20} (3k - 1) = 3 \cdot \frac{20 \cdot 21}{2} - 20 = 610$. Next, $\frac{1}{k(k + 1)} = \frac{1}{k} - \frac{1}{k + 1}$, so the sum telescopes to $1 - \frac{1}{100} = \frac{99}{100}$. (Chapter 6, @sec:sig-rules and @sec:sig-telescoping.)
8. The terms are 1, 3, 7, 15, 31, 63, and the guess is $a_n = 2^n - 1$. The Fibonacci numbers are 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144. (Chapter 7, @sec:rcs-rules and @sec:rcs-rabbits.)
9. Base case: $a_1 = 1 = 2^1 - 1$. Induction step: assume $a_n = 2^n - 1$ for one $n \ge 1$. Then $a_{n+1} = 2(2^n - 1) + 1 = 2^{n+1} - 1$. (Chapter 8, @sec:dmn-principle.)
10. For $n = 1$ both sides are 2. If the formula holds for $n$, then adding $(n + 1)(n + 2)$ gives $\frac{n(n + 1)(n + 2)}{3} + (n + 1)(n + 2) = \frac{(n + 1)(n + 2)(n + 3)}{3}$. For the second statement, $5 - 1 = 4$, and $5^{n+1} - 1 = 5(5^n - 1) + 4$, which is divisible by 4 when $5^n - 1$ is. (Chapter 8, @sec:dmn-sums and @sec:dmn-divisibility.)
11. $\frac{20 \cdot 21 \cdot 41}{6} = 2870$ and $\left(\frac{10 \cdot 11}{2}\right)^2 = 55^2 = 3025$. (Chapter 9, @sec:sqc-squares-proof and @sec:sqc-cubes.)
12. Group the terms: $\frac13 + \frac14 > \frac12$, then $\frac15 + \dots + \frac18 > \frac12$, and so on. Each group adds more than $\frac12$, so the partial sums pass every number. The partial sums of $1 - 1 + 1 - 1 + \dots$ are $1, 0, 1, 0, \dots$, and they do not settle at one number, so the series has no sum. (Chapter 10, @sec:inf-without-bound and @sec:inf-no-sum.)
13. $200 \cdot \frac{1.005^{60} - 1}{0.005} \approx 13\,954.01$. (Chapter 5, @sec:gsm-savings.)
14. The payment $P$ satisfies $10\,000 = P \cdot \frac{1 - 1.01^{-12}}{0.01}$, so $P \approx 888.49$. The total interest is $12 \cdot 888.49 - 10\,000 = 661.88$. (Chapter 5, @sec:gsm-loans.)
15. $\frac{8}{1 - \frac12} = 16$, and $0.\overline{45} = \frac{45}{99} = \frac{5}{11}$. The ball falls 2 m, and then goes up and down $2 \cdot \left(1.5 + 1.5 \cdot \frac34 + \dots\right) = 2 \cdot \frac{1.5}{1 - \frac34} = 12$ m, so it travels 14 m in all. (Chapter 11, @sec:igs-formula, @sec:igs-decimals and @sec:igs-bounce.)
