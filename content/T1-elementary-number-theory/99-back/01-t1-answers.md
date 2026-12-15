---
title: Answers to the test
---

## Are you ready?

These are the answers to @sec:t1-are-you-ready at the start of the book. After each answer, the brackets name the section that teaches the skill. If you missed a question, read that section, and then do the question again.

1. Assume that $\sqrt{3} = a/b$ with integers $a$ and $b > 0$ and $\gcd(a, b) = 1$. Then $a^2 = 3b^2$, so 3 divides $a^2$, and by Euclid's lemma 3 divides $a$. Write $a = 3c$. Then $9c^2 = 3b^2$, so $b^2 = 3c^2$, and 3 divides $b$ in the same way. So 3 divides both $a$ and $b$, which contradicts $\gcd(a, b) = 1$. (F1, Sections 3.4 and 9.1.)
2. $a - a = 0 = 5 \cdot 0$, so $\sim$ is reflexive. If $a - b = 5k$, then $b - a = 5(-k)$, so $\sim$ is symmetric. If $a - b = 5k$ and $b - c = 5l$, then $a - c = 5(k + l)$, so $\sim$ is transitive. The classes are the five sets $[r] = \{5k + r : k \in \mathbb{Z}\}$ for $r = 0, 1, 2, 3, 4$. (F1, Sections 6.2 and 6.3.)
3. $391 = 1 \cdot 299 + 92$, $299 = 3 \cdot 92 + 23$ and $92 = 4 \cdot 23$, so $d = 23$. Back substitution gives $23 = 299 - 3 \cdot 92 = 299 - 3 \cdot (391 - 299) = 4 \cdot 299 - 3 \cdot 391$, so $u = -3$ and $v = 4$. (F1, Sections 8.4 and 8.5.)
4. By Bézout's identity there are integers $u$ and $v$ with $au + bv = 1$. Then $c = acu + bcv$. The number $a$ divides $acu$, and it divides $bcv$ since $a \mid bc$. So $a$ divides the sum $c$. (F1, Section 8.5.)
5. $1260 = 2^2 \cdot 3^2 \cdot 5 \cdot 7$. A divisor is $2^i 3^j 5^k 7^l$ with $0 \le i, j \le 2$ and $0 \le k, l \le 1$, so there are $3 \cdot 3 \cdot 2 \cdot 2 = 36$ divisors. (F1, Section 9.3.)
6. $7 \cdot 13 = 91 = 3 \cdot 30 + 1$, so the inverse of 7 modulo 30 is 13. Multiply both sides by 13: $x \equiv 13 \cdot 4 = 52 \equiv 22 \pmod{30}$. Check: $7 \cdot 22 = 154 = 5 \cdot 30 + 4$. (F1, Section 9.5.)
7. $2^{12} \equiv 1 \pmod{13}$ by Fermat's little theorem, and $1000 = 83 \cdot 12 + 4$, so $2^{1000} \equiv 2^4 = 16 \equiv 3 \pmod{13}$. (F1, Section 9.5.)
8. $100 = 2^2 \cdot 5^2$, so $\varphi(100) = 100 \cdot \tfrac{1}{2} \cdot \tfrac{4}{5} = 40$. Since $\gcd(3, 100) = 1$, Euler's theorem gives $3^{40} \equiv 1 \pmod{100}$. Also $2002 = 50 \cdot 40 + 2$, so $3^{2002} \equiv 3^2 = 9 \pmod{100}$, and the last two digits are 09. (F1, Section 9.5.)
9. The numbers $x \equiv 2 \pmod 5$ are $2, 7, 12, 17, \dots$, and the first of them that is $1$ modulo 4 is 17, so the first two congruences say $x \equiv 17 \pmod{20}$. Also $17 = 2 \cdot 7 + 3$, so 17 satisfies the third congruence too. By the Chinese remainder theorem the solutions are the integers $x \equiv 17 \pmod{140}$. (F1, Section 9.6.)
10. $\varphi(55) = 4 \cdot 10 = 40$, and $3 \cdot 27 = 81 = 2 \cdot 40 + 1$, so $d = 27$. The ciphertext is $c = 8^3 = 512 = 9 \cdot 55 + 17$, so $c = 17$. To decrypt, compute $17^{27}$ modulo 5 and modulo 11. Modulo 5, $17 \equiv 2$ and $2^{27} = (2^4)^6 \cdot 2^3 \equiv 8 \equiv 3$. Modulo 11, $17 \equiv 6$ and $6^{27} = (6^{10})^2 \cdot 6^7 \equiv 6^7$; from $6^2 \equiv 3$ we get $6^6 \equiv 27 \equiv 5$ and $6^7 \equiv 30 \equiv 8$. The number modulo 55 that is 3 modulo 5 and 8 modulo 11 is 8, the message. (F1, Sections 9.6 and 9.7.)
11. For $n = 1$ both sides are 1. Assume that $1 + 3 + \dots + (2n - 1) = n^2$. Add $2n + 1$ to both sides: the left side is the sum up to $2(n + 1) - 1$, and the right side is $n^2 + 2n + 1 = (n + 1)^2$. (F1, Section 7.2.)
12. $k! \, (p - k)! \binom{p}{k} = p!$, and $p$ divides $p!$. Each factor of $k!$ and of $(p - k)!$ is less than $p$, so $p$ divides none of them, and by Euclid's lemma $p$ does not divide $k! \, (p - k)!$. Euclid's lemma again gives that $p$ divides $\binom{p}{k}$. (F1, Sections 7.6 and 9.1.)
13. There are 10 possible remainders on division by 10, and 11 integers. By the pigeonhole principle two of the integers have the same remainder, and their difference is divisible by 10. (F1, Section 10.2.)
14. By the binomial theorem with $x = y = 1$, the $2n + 1$ numbers $\binom{2n}{k}$ for $k = 0, \dots, 2n$ have the sum $2^{2n} = 4^n$. The largest of them is at least their mean $4^n/(2n + 1)$, and the largest is $\binom{2n}{n}$. (F1, Section 7.6.)
15. By Vieta's formulas $r + s = 5$ and $rs = 3$, so $r^2 + s^2 = (r + s)^2 - 2rs = 25 - 6 = 19$. Next, $x^2 + 6x + 2 = (x + 3)^2 - 9 + 2 = (x + 3)^2 - 7$. By de Moivre's formula $\omega^3 = \cos 2\pi + i \sin 2\pi = 1$. Then $(\omega - 1)(1 + \omega + \omega^2) = \omega^3 - 1 = 0$, and $\omega \ne 1$, so $1 + \omega + \omega^2 = 0$. (S15, Sections 7.2 and 11.1; S23, Sections 9.1 and 10.3.)
