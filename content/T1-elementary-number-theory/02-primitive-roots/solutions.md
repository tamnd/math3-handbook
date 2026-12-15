---
title: Solutions
---

## Check yourself

::: answer chk:ord-order
1. $3^3 = 27 \equiv 1$, so $\operatorname{ord}_{13}(3) = 3$. For 2 we test the divisors of 12: $2^2 = 4$, $2^3 = 8$, $2^4 \equiv 3$ and $2^6 = 64 \equiv 12$ are not 1, so $\operatorname{ord}_{13}(2) = 12$.
2. Exactly when $3 \mid m$. Since $100 = 3 \cdot 33 + 1$, $2^{100} \equiv 2 \pmod 7$.
3. $a^8$ has order $12/\gcd(8, 12) = 3$, and $a^5$ has order $12/\gcd(5, 12) = 12$.
:::

::: answer chk:ord-counting
1. The divisors of 20 are 1, 2, 4, 5, 10 and 20, and $1 + 1 + 2 + 4 + 4 + 8 = 20$.
2. $\varphi(5) = 4$ units have order 5 and $\varphi(6) = 2$ have order 6. None has order 7, since 7 does not divide 30.
3. The units of order 2 modulo 15 are 4, 11 and 14. That is three, more than $\varphi(2) = 1$, because 15 is not a prime.
:::

::: answer chk:ord-primitive-p
1. 3 and 5. The powers of 3 are $3, 2, 6, 4, 5, 1$, and $5 \equiv 3^5$ with $\gcd(5, 6) = 1$.
2. $28 = 2^2 \cdot 7$, so we test the exponents 14 and 4. $2^4 = 16$, and $2^7 = 128 \equiv 12$, so $2^{14} \equiv 144 \equiv -1$. Neither is 1.
3. The powers $3^k$ with $k$ odd: 3, 10, 5, 11, 14, 7, 12 and 6.
:::

::: answer chk:ord-which-n
1. $18 = 2 \cdot 9$, $25$, $50 = 2 \cdot 25$ and $54 = 2 \cdot 27$ have one. $28 = 4 \cdot 7$ and $100 = 4 \cdot 25$ have none.
2. Modulo 9, $2^2 = 4$ and $2^3 = 8$ are not 1, so 2 has order $6 = \varphi(9)$. Since $2^{3-1} = 4 \not\equiv 1 \pmod 9$, part 1 of @prop:ord-lift-prime-power shows that 2 is a primitive root modulo 27 too.
3. $5^2 = 25 \equiv 9$, and $7 \equiv -9$, so $7 \equiv -5^2 \pmod{16}$.
:::

::: answer chk:ord-indices
1. $\operatorname{ind}_2(10) = 10$ and $\operatorname{ind}_2(12) = 6$. Now $120 \equiv 3 \pmod{13}$, and $\operatorname{ind}_2(3) = 4 \equiv 10 + 6 \pmod{12}$.
2. Here $\gcd(3, 12) = 3$, so a unit is a cube exactly when its index is a multiple of 3. So 2 (index 1) is not a cube, while 5 (index 9) and 8 (index 3) are: $7^3 \equiv 5$ and $2^3 = 8$.
3. The key is $19^3 \bmod 23$. Now $19^2 = 361 \equiv 16$ and $16 \cdot 19 = 304 \equiv 5$, so the key is 5.
:::

::: answer chk:ord-carmichael
1. $\lambda_C(100) = \operatorname{lcm}(\lambda_C(4), \lambda_C(25)) = \operatorname{lcm}(2, 20) = 20$, and $\lambda_C(1001) = \operatorname{lcm}(6, 10, 12) = 60$.
2. 2 has order 4 modulo 15: $2^2 = 4$ and $2^4 = 16 \equiv 1$.
3. $\lambda_C(65) = \operatorname{lcm}(\lambda_C(5), \lambda_C(13)) = \operatorname{lcm}(4, 12) = 12$.
:::

::: answer chk:ord-decimals
1. $\operatorname{ord}_{21}(10) = \operatorname{lcm}(\operatorname{ord}_3(10), \operatorname{ord}_7(10)) = \operatorname{lcm}(1, 6) = 6$, and $1/21 = 0.047619\ldots$. Since $1000 = 37 \cdot 27 + 1$, $\operatorname{ord}_{27}(10) = 3$, and $1/27 = 0.037037\ldots$.
2. 4 is a square. For an odd prime $p$, $4^{(p-1)/2} = 2^{p-1} \equiv 1$, so the order of 4 is at most $(p - 1)/2$.
3. The period is 5 exactly when $p \mid 10^5 - 1$ and $p \nmid 10 - 1$. So $p = 41$ or $p = 271$: $1/41 = 0.02439\ldots$ and $1/271 = 0.00369\ldots$.
:::

## Exercises

::: solution exr:ord-by-hand
Modulo 17, $2^4 = 16 \equiv -1$, so $2^8 \equiv 1$, and the order of 2 is 8. Next $3^4 = 81 \equiv 13$ and $3^8 \equiv 169 \equiv -1$, so 3 has order 16. Also $5^2 \equiv 8$, $5^4 \equiv 13$ and $5^8 \equiv -1$, so 5 has order 16. Modulo 20, $3^2 = 9$ and $3^4 = 81 \equiv 1$, so 3 has order 4. And $7^2 = 49 \equiv 9$, so $7^4 \equiv 1$, and 7 has order 4.
:::

::: solution exr:ord-find-roots
Modulo 13: 2, 6, 7 and 11, which is $\varphi(12) = 4$ roots. Modulo 17: 3, 5, 6, 7, 10, 11, 12 and 14, which is $\varphi(16) = 8$. Modulo 25: 2 is a primitive root modulo 5, and $2^4 = 16 \not\equiv 1 \pmod{25}$, so 2 is one modulo 25 by @prop:ord-lift-prime-power. All the primitive roots modulo 25 are the $2^k$ with $\gcd(k, 20) = 1$: 2, 3, 8, 12, 13, 17, 22 and 23, which is $\varphi(20) = 8$.
:::

::: solution exr:ord-small-periods
The periods are 6, 6 and 16, since $\operatorname{ord}_7(10) = 6$, $\operatorname{ord}_{13}(10) = 6$ and $\operatorname{ord}_{17}(10) = 16$. The decimals of $k/7$ are $0.142857\ldots$, $0.285714\ldots$, $0.428571\ldots$, $0.571428\ldots$, $0.714285\ldots$ and $0.857142\ldots$. Multiplying $1/7$ by $10^j$ shifts its digits $j$ places to the left, and the fractional part of $10^j/7$ is $r/7$ with $r = 10^j \bmod 7$. Since 10 is a primitive root modulo 7, $r$ runs through $1, \dots, 6$, so every $k/7$ is a shift of the block of $1/7$.
:::

::: solution exr:ord-index-solve
For $x^2 \equiv 10$: $2y \equiv \operatorname{ind}_2(10) = 10 \pmod{12}$, so $y \equiv 5 \pmod 6$, $y = 5$ or 11, and $x \equiv 6$ or 7. Indeed $36 \equiv 49 \equiv 10$. For $5^x \equiv 8$: $9x \equiv 3 \pmod{12}$, so $3x \equiv 1 \pmod 4$ and $x \equiv 3 \pmod 4$. Modulo 12, $x = 3, 7, 11$, since 5 has order 4.
:::

::: solution exr:ord-product-roots
Let $g$ be a primitive root. The primitive roots are $g^k$ with $1 \leq k < p - 1$ and $\gcd(k, p - 1) = 1$, so their product is $g^S$ with $S$ the sum of these $k$. The map $k \mapsto p - 1 - k$ pairs them, so $S = \varphi(p - 1)(p - 1)/2$. For $p > 3$, $\varphi(p - 1)$ is even, so $p - 1$ divides $S$, and $g^S \equiv 1$. For $p = 3$ the only primitive root is $2 \equiv -1$.
:::

::: solution exr:ord-inverse-order
$(n - 1)^2 \equiv (-1)^2 = 1$, and $-1 \not\equiv 1$ for $n \geq 3$, so the order is 2. Also $(a^{-1})^k \equiv 1$ exactly when $a^k \equiv 1$, so $a$ and $a^{-1}$ have the same order. Let $a$ have odd order $d$. If $(-a)^m \equiv 1$ with $m$ odd, then $a^m \equiv -1$, so $a^{2m} \equiv 1$ and $d \mid 2m$, so $d \mid m$ and $a^m \equiv 1 \not\equiv -1$, a contradiction. So $m$ is even, $a^m \equiv 1$ and $d \mid m$, so $2d \mid m$. And $(-a)^{2d} = a^{2d} \equiv 1$. So $-a$ has order $2d$.
:::

::: solution exr:ord-fifth-powers
Here $\varphi(11) = 10$. For $k = 5$, $d = 5$, and $3^{10/5} = 9 \not\equiv 1$, so there is no solution. For $k = 3$, $d = 1$, so there is exactly one solution. As $3 \cdot 7 = 21 \equiv 1 \pmod{10}$, $x = 3^7$ works: $(3^7)^3 = 3^{21} = (3^{10})^2 \cdot 3 \equiv 3$. Since $3^5 = 243 \equiv 1$, $x \equiv 3^7 \equiv 9$, and $9^3 = 729 \equiv 3$. The fifth powers of units are $10/5 = 2$ classes, 1 and 10.
:::

::: solution exr:ord-fermat-primes
$p - 1 = 2^{2^m}$ has the single prime factor 2. By @prop:ord-test, $g$ is a primitive root exactly when $g^{(p-1)/2} \not\equiv 1$. By @thm:ord-power-residue with $k = 2$, $g$ is a square exactly when $g^{(p-1)/2} \equiv 1$. So the primitive roots are the nonsquares, and there are $\varphi(p - 1) = (p - 1)/2$ of them. Modulo 17, $3^8 \equiv -1$, so 3 is a primitive root.
:::

::: solution exr:ord-order-crt
Since $\gcd(m, n) = 1$, $a^e \equiv 1 \pmod{mn}$ exactly when $a^e \equiv 1$ modulo $m$ and modulo $n$, that is, when both orders divide $e$, by @prop:ord-divides. The least such $e$ is their least common multiple. So $\operatorname{ord}_{91}(2) = \operatorname{lcm}(3, 12) = 12$ and $\operatorname{ord}_{143}(3) = \operatorname{lcm}(5, 3) = 15$.
:::

::: solution exr:ord-safe-prime
$\varphi(q) = 2p$, so each order is 1, 2, $p$ or $2p$. Order 1 means $a = 1$. Order 2 means $a^2 \equiv 1$. By @thm:zn-lagrange, $x^2 - 1$ has only the roots $\pm 1$, so $a \equiv -1$. If $a$ has order $p$, then $(-a)^p = -a^p \equiv -1$ and $(-a)^2 = a^2 \not\equiv 1$, so $-a$ has order $2p$. If $a$ has order $2p$, then $a^p \equiv -1$, since its square is 1 and it is not 1, so $(-a)^p \equiv 1$ and $-a$ has order $p$. For $q = 23$, 5 has order 22, and $-5 \equiv 18$ has order 11.
:::

::: solution exr:ord-power-sums
Let $g$ be a primitive root. The units $1, \dots, p - 1$ are $g^0, \dots, g^{p-2}$, so the sum is $\sum_{i=0}^{p-2} r^i$ with $r = g^k$. If $(p - 1) \mid k$, then $r \equiv 1$ and the sum is $p - 1 \equiv -1$. Otherwise $r \not\equiv 1$, and $(r - 1) \sum_{i=0}^{p-2} r^i = r^{p-1} - 1 \equiv 0$. Since $r - 1$ is a unit, the sum is $\equiv 0$.
:::

::: solution exr:ord-universal-exponent
1. Every order divides $\varphi(n)$, so their least common multiple does too. For $n \geq 3$, the unit $-1$ has order 2, so $2 \mid \lambda_C(n)$.
2. By @prop:ord-carmichael-formula, $\lambda_C(n)$ is the least common multiple of $\lambda_C(q)$ over the prime powers $q$ of $n$. So $\lambda_C(n) \leq 2$ exactly when each $\lambda_C(q) \leq 2$. Among odd prime powers only $q = 3$ has $\lambda_C(q) = p^{k-1}(p - 1) \leq 2$, and among powers of 2 only 2, 4 and 8 have it. So $\lambda_C(n) \leq 2$ exactly when $n \mid 24$, and $\lambda_C(n) = 2$ for the divisors $n \geq 3$ of 24.
:::

::: solution exr:ord-midy
1. For $0 < a < n$, the digits of $a/n$ repeat with period $j$ from the first digit exactly when $(10^j - 1)a/n$ is an integer. Since $\gcd(a, n) = 1$, this means $n \mid 10^j - 1$, as in @prop:ord-decimal-period. Adding an integer to $a/n$ does not change its digits after the point. So the period is $\operatorname{ord}_n(10)$. It is 42 for $1/49$ and $\operatorname{lcm}(6, 2) = 6$ for $1/77$.
2. $(10^k)^2 \equiv 1$ and $10^k \not\equiv 1$, so $10^k \equiv -1$ by @thm:zn-lagrange. Write $10^k = pt - 1$. Then the fractional part of $10^k/p$ is $1 - 1/p$. Let the block be $H \cdot 10^k + L$ with halves $H$ and $L$. The digits of $10^k/p$ after the point are those of $1/p$ shifted by $k$ places, so its fractional part is $(L \cdot 10^k + H)/(10^{2k} - 1)$. Now $1/p = (H \cdot 10^k + L)/(10^{2k} - 1)$, and $1/p$ and the fractional part of $10^k/p$ add up to 1. So $(H + L)(10^k + 1) = 10^{2k} - 1$, and $H + L = 10^k - 1$.
:::

::: hint exr:ord-hooley
The product over the primes below 1000 is about $0.37400$, and the full product is $0.3739558\ldots$, close to the count. For a prime $p$, 2 fails to be a primitive root exactly when $2^{(p-1)/q} \equiv 1$ for a prime $q \mid p - 1$, that is, when 2 is a $q$-th power residue, by @thm:ord-power-residue. Heuristically, $q \mid p - 1$ for a fraction $1/(q - 1)$ of the primes, and then 2 is a $q$-th power for a fraction $1/q$ of them. If these events were independent for different $q$, the proportion of primes with 2 as a primitive root would be $A$. Hooley's work shows that the error in this guess is small, under the hypothesis.
:::

::: hint exr:ord-heath-brown
1. The numbers 2, 3 and 5 are primes, and none is $-1$ or a square. At most two primes fail the conjecture, so one of the three satisfies it.
2. By @thm:ord-power-residue with $k = 2$, a unit is a square exactly when its index is even. If $\operatorname{ind}(a)$ and $\operatorname{ind}(b)$ are odd, then $\operatorname{ind}(ab) \equiv \operatorname{ind}(a) + \operatorname{ind}(b)$ is even modulo the even number $p - 1$. A square is not a primitive root, so if $a$ and $b$ are primitive roots, then $ab$ is not.
:::

::: hint exr:ord-diffie-hellman-paper
From $A$ the listener computes $a = \operatorname{ind}_g(A)$ and then the key $B^a$. With $p = 101$ and $g = 2$: $A = 2^{37} \bmod 101 = 55$ and $B = 2^{58} \bmod 101 = 47$, and both $47^{37}$ and $55^{58}$ are $\equiv 82$.
:::

::: solution exr:ord-least-roots-compute
Loop over the primes below $10^5$ from a sieve and call `PrimitiveRoot`. The largest least primitive root is 44, for $p = 71761$. Among the 9591 odd primes below $10^5$, 3603 have the least primitive root 2, a fraction of $0.3757$, close to Artin's constant $0.3739558$. The number 10 is a primitive root for a fraction $0.3772$ of the primes other than 2 and 5.
:::
