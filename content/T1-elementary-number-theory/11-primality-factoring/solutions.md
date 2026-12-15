---
title: Solutions
---

## Check yourself

::: answer chk:prt-cost
1. $560 = (1000110000)_2$ has 10 binary digits, three of them 1. So 9 squarings and 2 multiplications.
2. The odd numbers up to $\sqrt{10^{20}} = 10^{10}$, about $5 \cdot 10^9$ divisions.
3. About 8 milliseconds, since the cost grows as the cube of the number of digits.
:::

::: answer chk:prt-fermat
1. $4^{14} = 16^7 \equiv 1 \pmod{15}$, so 15 is a pseudoprime to the base 4. But $2^{14} \equiv 4 \pmod{15}$, so not to the base 2.
2. $2821$ is squarefree, and $6$, $12$ and $30$ divide $2820$. So it is a Carmichael number.
3. $\lambda_C(561) = \operatorname{lcm}(2, 10, 16) = 80$, and $560 = 7 \cdot 80$.
:::

::: answer chk:prt-solovay
1. Since $5 \equiv 1 \pmod 4$, reciprocity gives $\left(\frac{5}{561}\right) = \left(\frac{561}{5}\right) = \left(\frac{1}{5}\right) = 1$, but $5^{280} \equiv 67 \not\equiv 1$.
2. $1^{(n-1)/2} = 1 = \left(\frac{1}{n}\right)$. For $n \equiv 1 \pmod 4$, $(n - 1)/2$ is even, so $(-1)^{(n-1)/2} = 1 = \left(\frac{-1}{n}\right)$.
3. A base with $\left(\frac{a}{n}\right) = 0$ has $\gcd(a, n) > 1$, so $n$ is composite, and the base must give that answer. The congruence by itself could pass it: for $n = 9$ and $a = 3$, $3^4 = 81 \equiv 0 = \left(\frac{3}{9}\right)$.
:::

::: answer chk:prt-miller-rabin
1. $1104 = 2^4 \cdot 69$, and the chain is $967, 259, 781, 1, 1$. Since $781^2 \equiv 1$ and $781 \not\equiv \pm 1$, $\gcd(780, 1105) = 65$ and $\gcd(782, 1105) = 17$ are proper factors.
2. $8 = 2^3 \cdot 1$. A liar has $a \equiv 1$, or $a \equiv -1$, or $a^2 \equiv -1$, or $a^4 \equiv -1 \pmod 9$. The squares of units modulo 9 are 1, 4 and 7, and the fourth powers 1, 4 and 7, so neither is $8$. The liars are 1 and 8.
3. $4^{-t} \leq 2^{-128}$ for $t \geq 64$.
:::

::: answer chk:prt-proofs
1. $96 = 2^5 \cdot 3$. Then $5^{96} = (5^{48})^2 \equiv 1$, while $5^{48} \not\equiv 1$ and $5^{32} \not\equiv 1$, so 97 is prime. With $a = 3$ the condition for $q = 2$ fails, so the test proves nothing; 3 is not a primitive root modulo 97.
2. $4, 14, 194 \equiv 8, 62 \equiv 0$. So $s_3 \equiv 0$, and 31 is prime.
3. $2^{20} - 1 = 1048575$ squarings.
:::

::: answer chk:prt-factoring
1. $x = 78, 79, 80$ give $125$, $282$ and $441 = 21^2$. So $5959 = 59 \cdot 101$, after three values.
2. $L = \operatorname{lcm}(1, \dots, 10) = 2520$, and $60 = 2^2 \cdot 3 \cdot 5$ divides it, so $61 \mid 3^{2520} - 1$. The order of 3 modulo 67 is 22, which does not divide 2520, so $67 \nmid 3^{2520} - 1$.
3. Modulo 83 the terms are $2, 5, 26, 13, 4, 17, 41, 22, 70, 4, 17, \dots$, with $t = 4$ and $c = 5$. The least $i$ is 5, with $x_5 \equiv x_{10} \equiv 17$.
:::

::: answer chk:prt-rsa
1. $2753 = 45 \cdot 60 + 53 = 52 \cdot 52 + 49$, and $53 \cdot 38 = 2014 = 33 \cdot 61 + 1$.
2. $\gcd(3233, 4087) = 61$, so $3233 = 61 \cdot 53$ and $4087 = 61 \cdot 67$.
3. It needs $p$ and $q$. Finding them from the public $n$ means factoring $n$.
:::

## Exercises

::: solution exr:prt-fermat-91
Modulo 7, $2^{90} = (2^3)^{30} \equiv 1$; modulo 13, $2^{90} = 2^{84} \cdot 2^6 \equiv 64 \equiv -1$. So $2^{90} \not\equiv 1 \pmod{91}$, and the base 2 proves that 91 is composite. For the base 3, $3^6 \equiv 1$ modulo 7 and $3^3 \equiv 1$ modulo 13, so $3^{90} \equiv 1 \pmod{91}$, and 91 is a pseudoprime to the base 3.
:::

::: solution exr:prt-fermat-6077
$\lceil \sqrt{6077} \rceil = 78$. The values $x = 78, 79, 80, 81$ give $7$, $164$, $323$ and $484 = 22^2$. So $6077 = (81 - 22)(81 + 22) = 59 \cdot 103$.
:::

::: solution exr:prt-561-direct
Let $\gcd(a, 561) = 1$. By Fermat's theorem $a^2 \equiv 1 \pmod 3$, $a^{10} \equiv 1 \pmod{11}$ and $a^{16} \equiv 1 \pmod{17}$. Since 2, 10 and 16 divide 560, $a^{560} \equiv 1$ modulo 3, 11 and 17, hence modulo 561 by @thm:chinese-remainder.
:::

::: solution exr:prt-carmichael-small
$1105 = 5 \cdot 13 \cdot 17$, and 4, 12 and 16 divide $1104$. $1729 = 7 \cdot 13 \cdot 19$, and 6, 12 and 18 divide $1728$. For 1729, $1728 = 2^6 \cdot 27$, and the base 2 gives the chain $645, 1065, 1, \dots$. Since $1065 \not\equiv \pm 1$, the base 2 exposes it, with $\gcd(1064, 1729) = 133$.
:::

::: solution exr:prt-carmichael-shape
By the proof of @thm:prt-korselt, an even composite $n$ is not a Carmichael number. A Carmichael number is squarefree and not prime, so it has at least two prime factors. If $n = pq$ with $p < q$, then $n - 1 = p(q - 1) + (p - 1) \equiv p - 1 \pmod{q - 1}$, and $0 < p - 1 < q - 1$. So $q - 1 \nmid n - 1$, against Korselt's criterion.
:::

::: solution exr:prt-chain-2047
$2046 = 2 \cdot 1023$, and $3^{1023} \equiv 1565$, $3^{2046} \equiv 1013 \pmod{2047}$. So 2047 is not even a pseudoprime to the base 3, and not a strong one.
:::

::: solution exr:prt-pepin-small
Modulo 257 the powers $3^{2^k}$ for $k = 0, \dots, 7$ are $3, 9, 81, 136, 249, 64, 241, 256$. The last is $3^{128} \equiv -1$, so 257 is prime. Modulo 65537, $3^{32768} \equiv 65536 = -1$, so 65537 is prime.
:::

::: solution exr:prt-chain-prime
By @thm:fermat-little, $a^{2^s d} = a^{n-1} \equiv 1$. Suppose $a^d \not\equiv 1$, and let $r$ be the least index with $a^{2^{r+1} d} \equiv 1$, so $r < s$. Then $x = a^{2^r d}$ has $x^2 \equiv 1$ and $x \not\equiv 1$. Modulo a prime this forces $x \equiv -1$. So every base satisfies the condition of @def:prt-strong-pseudoprime, and a composite $n$ that fails it for some base cannot be prime.
:::

::: solution exr:prt-chernick
The product is $n = 1296k^3 + 396k^2 + 36k + 1$, so $n - 1 = 36k(36k^2 + 11k + 1)$. This is a multiple of $36k$, hence of $6k$, $12k$ and $18k$. The factors are distinct primes, so $n$ is a Carmichael number by @thm:prt-korselt. The first $k$ are 1, giving $7 \cdot 13 \cdot 19 = 1729$, and 6, giving $37 \cdot 73 \cdot 109 = 294409$.
:::

::: solution exr:prt-ll-converse
Since $p$ is odd, $M \equiv 3 \pmod 4$ and $M \equiv 2 - 1 = 1 \pmod 3$. By reciprocity $\left(\frac{3}{M}\right) = -\left(\frac{M}{3}\right) = -1$. Also $M \equiv 7 \pmod 8$, so $\left(\frac{2}{M}\right) = 1$. In $X$, Euler's criterion gives $(\sqrt 3)^M = 3^{(M-1)/2} \sqrt 3 = -\sqrt 3$, and $2^{(M-1)/2} = 1$. Since $M$ divides the binomial coefficients $\binom{M}{k}$ for $0 < k < M$, $(a + b\sqrt 3)^M = a^M + b^M (\sqrt 3)^M = a - b\sqrt 3$. Now $(1 + \sqrt 3)^2/2 = 2 + \sqrt 3 = \omega$, and
$$
\omega^{(M+1)/2} = \frac{(1 + \sqrt 3)(1 + \sqrt 3)^M}{2 \cdot 2^{(M-1)/2}} = \frac{(1 + \sqrt 3)(1 - \sqrt 3)}{2} = -1 .
$$
Here $(M + 1)/2 = 2^{p-1}$. So $s_{p-2} = \omega^{2^{p-2}} + \bar\omega^{2^{p-2}} = \bar\omega^{2^{p-2}}(\omega^{2^{p-1}} + 1) = 0$ in $X$, that is, $M \mid s_{p-2}$.
:::

::: solution exr:prt-order-factor
Since $\lambda_C(n) \mid k$, $a^{2^s t} = a^k \equiv 1$. The second part of the proof of @lem:prt-half works with $n - 1$ replaced by $k$: $\lambda_C(n)$ is even, so $s \geq 1$, and $b = -1$ has $b^t \equiv -1$. So at most half of the units have $a^t \equiv 1$ or meet $-1$ in the chain, and for the others the term $x$ before the first 1 has $x^2 \equiv 1$, $x \not\equiv \pm 1$, and $\gcd(x - 1, n)$ is a prime factor. For the key of @ex:pc-rsa-small, $k = 17 \cdot 2753 - 1 = 46800 = 2^4 \cdot 2925$. The base 2 gives $1514, 3232, 1$ and fails. The base 3 gives $2256, 794, 1$, and $\gcd(793, 3233) = 61$.
:::

::: solution exr:prt-miller-source
Miller gives the test of @sec:prt-miller-rabin with all bases up to a bound. If the generalized Riemann hypothesis holds, a composite $n$ has a base that exposes it below a constant times $(\log n)^2$, so the test runs in polynomial time. The paper proves this by showing that the liars lie in a proper subgroup, and that the hypothesis gives an element outside it of small size [@miller1976].
:::

::: solution exr:prt-rabin-source
Rabin shows that at most a quarter of the bases are strong liars, so $t$ random bases give a wrong answer with probability at most $4^{-t}$. The probability comes from the random choice of the bases, not from the input, so it holds for every $n$, and more rounds make it as small as one wishes [@rabin1980].
:::

::: solution exr:prt-aks-source
For $\gcd(a, n) = 1$, $n$ is prime if and only if $(x + a)^n \equiv x^n + a$ modulo $n$, as polynomials. For a prime, the middle binomial coefficients vanish. For a composite $n$ with a prime $p$ and $p^k$ exactly dividing $n$, $p^k \nmid \binom{n}{p}$, so the coefficient of $x^p$ is not 0. The test checks the identity modulo $x^r - 1$ and $n$ for a small $r$ and a few $a$, and shows that this still decides primality [@agrawal2004].
:::

::: solution exr:prt-carmichael-source
They choose $L$ with many divisors, and find many primes $p$ with $p - 1 \mid L$. The residues of these primes modulo $L$ lie in the group of units modulo $L$, and a counting argument shows that many products of distinct such primes are $\equiv 1 \pmod L$. Each such product $n$ has $p - 1 \mid L \mid n - 1$ for each of its primes, so it is a Carmichael number by Korselt's criterion [@alford1994].
:::

::: solution exr:prt-rsa250-source
Both used the number field sieve, with the program CADO-NFS. The sieving, which collects the relations, took most of the time, and the linear algebra the rest. RSA-240 took about 900 core-years and RSA-250 about 2700 core-years, measured on processors at 2.1 GHz [@boudot2020].
:::

::: solution exr:prt-compute-test
Both tests agree. Exactly two of the numbers are prime, $10^{100} + 267$ and $10^{100} + 949$. Since $\log 10^{100} \approx 230$, the prime number theorem predicts about $1000/230 \approx 4.3$ primes.
:::

::: solution exr:prt-compute-rho
$2^{59} - 1 = 179951 \cdot 3203431780337$, found with $c = 1$ after 444 steps of Floyd's method, against $\sqrt{179951} \approx 424$. With `math/big`, $2^{67} - 1 = 193707721 \cdot 761838257287$, after 5528 steps, against $\sqrt{193707721} \approx 13918$.
:::
