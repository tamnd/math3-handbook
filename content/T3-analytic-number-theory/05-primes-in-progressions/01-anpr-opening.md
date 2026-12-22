---
title: Four last digits
---

A prime above 5 ends with 1, 3, 7 or 9. The table counts the primes up to $x$ by their last digit.

| $x$ | digit 1 | digit 3 | digit 7 | digit 9 |
| --- | --- | --- | --- | --- |
| $10^2$ | 5 | 7 | 6 | 5 |
| $10^3$ | 40 | 42 | 46 | 38 |
| $10^4$ | 306 | 310 | 308 | 303 |
| $10^5$ | 2 387 | 2 402 | 2 411 | 2 390 |
| $10^6$ | 19 617 | 19 665 | 19 621 | 19 593 |

There are 78 498 primes up to $10^6$. Without 2 and 5 a quarter of them is $19\,624$, and no count in the last row is more than 41 away from it.

The last digit is the class modulo 10. For a modulus $q \ge 1$ and an integer $a$ let
$$ \pi(x; q, a) = \sum_{\substack{p \le x \\ p \equiv a \, (q)}} 1 , \qquad \theta(x; q, a) = \sum_{\substack{p \le x \\ p \equiv a \, (q)}} \log p , \qquad \psi(x; q, a) = \sum_{\substack{n \le x \\ n \equiv a \, (q)}} \Lambda(n) . $$ {#eq:anpr-counts}
If $\gcd(a, q) = d > 1$, then every number in the class is a multiple of $d$, so the class contains at most one prime. So the primes that do not divide $q$ are in the $\varphi(q)$ classes with $\gcd(a, q) = 1$. T1 states the theorem that each of these classes contains infinitely many primes (@thm:cheb-dirichlet), and that they have equal shares in the limit. Now we prove both.

## Where Euclid's argument works

Euclid multiplies the primes of a list and adds 1. For some classes a small change of his argument is enough.

::: example ex:anpr-euclid (The class 3 modulo 4)
Let $p_1, \dots, p_k$ be primes with $p_i \equiv 3 \pmod 4$, and let $N = 4 p_1 \cdots p_k - 1$. Then $N \equiv 3 \pmod 4$ and $N \ge 3$. A product of numbers in the class 1 is in the class 1. So $N$ has a prime factor $p \equiv 3 \pmod 4$. It is not one of the $p_i$, since $p_i$ divides $N + 1$. So no finite list contains all primes of this class. For the list $3, 7, 11$ we get $N = 923 = 13 \cdot 71$, and the new prime is $71$.
:::

The class 1 modulo $q$ needs another idea. Take the polynomial $f(n) = n^4 + n^3 + n^2 + n + 1$. Its first values are
$$ f(1) = 5 , \quad f(2) = 31 , \quad f(3) = 11^2 , \quad f(4) = 11 \cdot 31 , \quad f(5) = 11 \cdot 71 . $$
Each prime factor is 5 or ends with 1. This holds for all $n$, because $f$ is the fifth cyclotomic polynomial, and T1 deduces from such polynomials that each class 1 modulo $q$ contains infinitely many primes (@thm:cheb-primes-one-mod-n).

## Where it stops

Now take the class 2 modulo 5. A number $N \equiv 2 \pmod 5$ can be a product of primes from other classes, for example $57 = 3 \cdot 19$ or $77 = 7 \cdot 11$. So the class of $N$ does not tell us that a prime of the class 2 divides $N$. The class $2$ generates the group of units modulo 5, and each class is a product of other classes.

::: pitfall pit:anpr-euclid
It is false in general that each number of the class $a$ has a prime factor of the class $a$. For the class 3 modulo 4 it is true, because the only other class of odd numbers is the class 1, and this class is closed under multiplication.
:::

So we need a tool that sees a single class. The formula @eq:anch-class-sum is such a tool. It writes a sum over one class as a combination of $\varphi(q)$ sums over all $n$, with the characters as coefficients. These sums are products over the primes, and we can study them as functions of $s$. For $q = 4$ this was the first example of Chapter 4: @ex:anch-two-classes shows that both odd classes contain infinitely many primes, because $L(s, \chi_{-4})$ stays between $\frac23$ and $1$ for $s > 1$. The next section does the same for all $q$, and it finds what is still missing.

::: check chk:anpr-opening
1. How many primes are in the class 3 modulo 9, and how many are in the class 6 modulo 9?
2. Show that a number $N \equiv 5 \pmod 6$ has a prime factor $p \equiv 5 \pmod 6$. Why is this step false for $N \equiv 5 \pmod{12}$ and the class 5 modulo 12?
3. Find $\psi(30; 5, 1)$ as a sum of logarithms.
:::
