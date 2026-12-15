---
title: Solutions
---

## Check yourself

::: answer chk:pc-primes
1. $51 = 3 \cdot 17$ and $57 = 3 \cdot 19$ are composite. 53 and 59 are prime: none of 2, 3, 5 and 7 divides them, and $7^2 = 49 \leq 59 < 64 = 8^2$, so these primes are enough (@prop:pc-trial-division).
2. Since $14^2 = 196 \leq 199 < 225 = 15^2$, you must try the primes up to 14: 2, 3, 5, 7, 11 and 13. None of them divides 199, so 199 is prime.
3. $a = 4$ and $b = 5$. Euclid's lemma is about a prime divisor, and 10 is not prime.
4. Apply @thm:euclid-lemma to the product $a \cdot a$: $p \mid a$ or $p \mid a$.
:::

::: answer chk:pc-infinite
1. $N = 2 \cdot 7 + 1 = 15 = 3 \cdot 5$. The proof gives the new primes 3 and 5.
2. A number $N \geq 2$ has a prime divisor. The number 1 has none.
3. With $n = 7$: the numbers $7! + 2 = 5042$ up to $7! + 7 = 5047$.
:::

::: answer chk:pc-fta
1. $1001 = 7 \cdot 11 \cdot 13$, $720 = 2^4 \cdot 3^2 \cdot 5$ and $2024 = 2^3 \cdot 11 \cdot 23$.
2. $(4 + 1)(2 + 1)(1 + 1) = 30$.
3. The gcd is $2 \cdot 3^2 = 18$, and the lcm is $2^3 \cdot 3^4 \cdot 5 \cdot 7 = 22680$.
4. $k = 1$ means that $n$ is prime, and so does $l = 1$. A prime cannot be a product of two or more primes, because such a product has a divisor strictly between 1 and itself.
:::

::: answer chk:pc-congruences
1. All three hold: $39 - 4 = 35 = 5 \cdot 7$, $-3 - 11 = -14 = -2 \cdot 7$ and $100 - 1 = 99 = 9 \cdot 11$.
2. $2^3 = 8 \equiv 1 \pmod{7}$, so $2^{20} = (2^3)^6 \cdot 2^2 \equiv 4$. The remainder is 4.
3. $3^4 = 81 \equiv 1 \pmod{10}$ and $2026 = 4 \cdot 506 + 2$, so $3^{2026} \equiv 3^2 = 9$. The last digit is 9.
4. If $n = 2k$, then $n^2 = 4k^2 \equiv 0$. If $n = 2k + 1$, then $n^2 = 4(k^2 + k) + 1 \equiv 1 \pmod{4}$.
:::

::: answer chk:pc-fermat
1. $4 \cdot 7 = 28 = 3 \cdot 9 + 1$, so the inverse is 7.
2. The classes coprime to 12: 1, 5, 7 and 11. Each one is its own inverse: $5^2 = 25$, $7^2 = 49$ and $11^2 = 121$ are all $\equiv 1 \pmod{12}$.
3. $5^{12} \equiv 1 \pmod{13}$ by Fermat's little theorem, and $100 = 8 \cdot 12 + 4$. So $5^{100} \equiv 5^4 = 625 = 48 \cdot 13 + 1 \equiv 1$.
4. $\varphi(15) = 8$, counting 1, 2, 4, 7, 8, 11, 13 and 14.
:::

::: answer chk:pc-crt
1. The numbers $\equiv 2 \pmod{5}$ are 2, 7, 12, 17, and so on. The first one that is $\equiv 1 \pmod{4}$ is 17. So $x \equiv 17 \pmod{20}$.
2. The conditions modulo 2, 3, 4 and 6 follow from $x \equiv 1 \pmod{12}$, so the system is $x \equiv 1 \pmod{60}$ and $x \equiv 0 \pmod{7}$. Try $61, 121, 181, 241, 301$: the first multiple of 7 is $301 = 43 \cdot 7$.
3. Of the numbers from 1 to 100, 50 are even, 20 are multiples of 5, and 10 are both. So $50 + 20 - 10 = 60$ share a factor with 100, and $100 - 60 = 40$ are coprime to 100.
:::

::: answer chk:pc-rsa
1. $n = 55$ and $\varphi(n) = 4 \cdot 10 = 40$. Since $3 \cdot 27 = 81 = 2 \cdot 40 + 1$, $d = 27$. Encryption gives $2^3 = 8$, and decryption gives $8^{27} \bmod 55 = 2$.
2. Bob needs an inverse $d$ of $e$ modulo $\varphi(n)$, and by @prop:inverse-mod-n it exists only when $\gcd(e, \varphi(n)) = 1$.
3. Fermat's little theorem needs $p \nmid m$, so the case $p \mid m$ needs its own argument. Example: $m = 61$.
:::

## Exercises

::: solution exr:pc-compute-mod
1. $1234 \equiv 1 + 2 + 3 + 4 = 10 \equiv 1 \pmod{9}$, so $-1234 \equiv -1 \equiv 8$. Also $1234 = 112 \cdot 11 + 2$, so $1234 \equiv 2$ and $-1234 \equiv 9 \pmod{11}$.
2. $5 \cdot 8 = 40 = 3 \cdot 13 + 1$, so 8 is the inverse of 5. Multiply by 8: $x \equiv 24 \equiv 11$. The only solution is $x = 11$, and $5 \cdot 11 = 55 = 4 \cdot 13 + 3$.
3. If $9 \mid 6x - 4$, then $3 \mid 6x - 4$, and so $3 \mid 6x - (6x - 4) = 4$. This is false.
4. $50 = 3 \cdot 16 + 2$, so $2^{50} \equiv 2^2 = 4$. By squaring: $2^2 \equiv 4$, $2^4 \equiv 2$, $2^8 \equiv 4$, $2^{16} \equiv 2$, $2^{32} \equiv 4$, and $50 = 32 + 16 + 2$ gives $2^{50} \equiv 4 \cdot 2 \cdot 4 = 32 \equiv 4$.
:::

::: solution exr:pc-last-digits
1. $7^4 \equiv 1 \pmod{10}$ and $2026 \equiv 2 \pmod{4}$, so $7^{2026} \equiv 7^2 \equiv 9$. The powers $2^1, 2^2, 2^3, 2^4, \dots$ end in $2, 4, 8, 6$, and then repeat. So $2^{2026}$ ends in 4.
2. $3^{10} = 59049 \equiv 49 \pmod{100}$, so $3^{20} \equiv 49^2 = 2401 \equiv 1$. Then $3^{100} = (3^{20})^5 \equiv 1 \pmod{100}$.
3. Modulo 5, $2^{2026} \equiv 4$, so $2^{2026} + 1 \equiv 0$: yes. Modulo 3, $2 \equiv -1$, so $2^{2026} + 1 \equiv 1 + 1 = 2$: no.
:::

::: solution exr:pc-factor
1. $2310 = 2 \cdot 3 \cdot 5 \cdot 7 \cdot 11$, $4096 = 2^{12}$ and $9999 = 3^2 \cdot 11 \cdot 101$.
2. $2^5 = 32$, $13$ and $3 \cdot 2 \cdot 2 = 12$ divisors.
3. The gcd is $3 \cdot 11 = 33$, and the lcm is $2 \cdot 3^2 \cdot 5 \cdot 7 \cdot 11 \cdot 101 = 699930$. Euclid: $9999 = 4 \cdot 2310 + 759$, $2310 = 3 \cdot 759 + 33$ and $759 = 23 \cdot 33$.
:::

::: solution exr:pc-sieve-hand
Since $13^2 = 169 > 150$, a composite number up to 150 has a prime factor at most 11 (@prop:pc-trial-division). So cross out the multiples of 2, 3, 5, 7 and 11. The primes are 101, 103, 107, 109, 113, 127, 131, 137, 139 and 149. The multiples of 11 in the range are 110, 121, 132 and 143. Of these, 110 and 132 are even, so only $121 = 11^2$ and $143 = 11 \cdot 13$ are crossed out for the first time by 11.
:::

::: solution exr:pc-n5-n
1. Modulo 2, $n \equiv 0$ or 1, and both satisfy $n^5 = n$. Modulo 3, $n^3 \equiv n$ by Fermat in the form $a^p \equiv a$, so $n^5 = n^3 n^2 \equiv n^3 \equiv n$. Modulo 5 it is Fermat's theorem.
2. So 2, 3 and 5 divide $n^5 - n$. They are pairwise coprime, so $30 \mid n^5 - n$ by @cor:div-coprime-product, used twice.
3. Modulo 7 this is Fermat. Modulo 3, $n^7 = (n^3)^2 n \equiv n^2 \cdot n = n^3 \equiv n$. Modulo 2, $n^7 \equiv n$ as in part 1. Since $42 = 2 \cdot 3 \cdot 7$, $42 \mid n^7 - n$.
:::

::: solution exr:pc-4k3
1. $(4a + 1)(4b + 1) = 4(4ab + a + b) + 1$. By induction this extends to any number of factors.
2. Let $p_1, \dots, p_r$ be primes of the form $4k + 3$, and let $N = 4 p_1 \cdots p_r - 1$. Then $N \equiv 3 \pmod{4}$, and $N$ is odd, so each prime factor of $N$ has the form $4k + 1$ or $4k + 3$. They cannot all have the form $4k + 1$, by part 1. So some prime $q \equiv 3 \pmod{4}$ divides $N$. If $q = p_i$, then $q$ divides $4 p_1 \cdots p_r - N = 1$, which is impossible. So $q$ is a new prime of the form $4k + 3$. Start with the list 3.
3. A number $4k + 1$ need not have a prime factor of the form $4k + 1$: for example $21 = 3 \cdot 7$. So the argument finds no new prime of that form.
:::

::: solution exr:pc-div-tests
1. $10 \equiv 1 \pmod{3}$, so $10^i \equiv 1$, and $n = \sum d_i 10^i \equiv \sum d_i$. So $3 \mid n$ if and only if 3 divides the sum of the digits.
2. $10 \equiv -1 \pmod{11}$, so $10^i \equiv (-1)^i$, and $n \equiv \sum (-1)^i d_i$. So $11 \mid n$ if and only if 11 divides the alternating sum of the digits, taken from the last digit.
3. The digit sum is 28, which is $\equiv 1 \pmod{3}$ and $\pmod{9}$, so 918082 is divisible by neither. The alternating sum is $2 - 8 + 0 - 8 + 1 - 9 = -22$, so 11 divides it. Indeed $918082 = 11 \cdot 83462$.
:::

::: solution exr:pc-lean-euclid
```lean
theorem exists_prime_gt (n : ℕ) : ∃ p, n < p ∧ p.Prime := by
  have hp : (n.factorial + 1).minFac.Prime :=
    Nat.minFac_prime (by have := Nat.factorial_pos n; omega)
  refine ⟨(n.factorial + 1).minFac, ?_, hp⟩
  by_contra h
  rw [not_lt] at h
  have h1 : (n.factorial + 1).minFac ∣ n.factorial := (hp.dvd_factorial).mpr h
  have h2 := Nat.minFac_dvd (n.factorial + 1)
  have h3 := (Nat.dvd_add_right h1).mp h2
  exact hp.one_lt.ne' (Nat.dvd_one.mp h3)
```

In words: let $p$ be the least prime factor of $n! + 1$, which is prime because $n! + 1 \neq 1$. Suppose that $p \leq n$. Then $p \mid n!$ (`h1`). Also $p \mid n! + 1$ (`h2`), so $p \mid 1$ (`h3`). Then $p = 1$, but a prime is greater than 1.
:::

::: solution exr:pc-rsa-compute
1. $n = 11413$, $\varphi(n) = 100 \cdot 112 = 11200$, and $d = 7467$, since $3 \cdot 7467 = 22401 = 2 \cdot 11200 + 1$.
2. The loop over all $m < 11413$ finds no failure, as @prop:pc-rsa-correct promises.
3. There are 9 such messages: 0, 1, 1920, 4746, 4747, 6666, 6667, 9493 and 11412. Always $0^e = 0$ and $1^e = 1$. Since $e$ is odd, $(n - 1)^e \equiv (-1)^e = -1 \equiv n - 1$.
4. $\gcd(5, 11200) = 5$, so 5 has no inverse modulo 11200, and `NewKey` returns an error. Encryption with $e = 5$ also sends different messages to the same $c$, so no $d$ could undo it.
:::

::: solution exr:pc-sqrt-irrational
1. If $\sqrt{p} = a/b$, then $a^2 = p b^2$. The exponent of $p$ in $a^2$ is even, and in $p b^2$ it is odd. This contradicts @thm:fundamental-theorem-arithmetic.
2. If $n$ is not a perfect square, then some prime $p$ has an odd exponent in $n$. In $a^2 = n b^2$, the exponent of $p$ is even on the left and odd on the right.
3. In $a^3 = 2 b^3$, the exponent of 2 is a multiple of 3 on the left, and 1 more than a multiple of 3 on the right.
:::

::: hint exr:pc-wilson
For part 2, $p \mid a^2 - 1 = (a - 1)(a + 1)$, and Euclid's lemma applies. For part 3, the numbers $2, \dots, p - 2$ fall into pairs $\{a, a^{-1}\}$ with $a \neq a^{-1}$, and each pair has product $\equiv 1$. What is left is $1 \cdot (p - 1) \equiv -1$. For part 4, if $n = ab$ with $1 < a < n$, then $a \mid (n - 1)!$, so $a \nmid (n-1)! + 1$.
:::

::: hint exr:pc-divisor-count
Use @prop:pc-divisors: a divisor is a choice of each exponent $b_i$ from $0, \dots, a_i$. For part 2, the product $(a_1 + 1) \cdots (a_r + 1)$ is odd exactly when each $a_i$ is even. The pairing $d \leftrightarrow n/d$ has a fixed point only when $d^2 = n$. For part 3, expand the product: each term is one divisor. $\sigma(28) = 56$, and the least $n$ with $\tau(n) = 12$ is 60.
:::

::: hint exr:pc-necklace-proof
For part 2, rotation by $k$ and then by $k$ again is rotation by $2k$. If $kx \equiv 1 \pmod{p}$, then rotation by $kx$ is rotation by 1. For part 4, try the string with colours $A, B, A, B$.
:::

::: hint exr:pc-lean-congr
`congr_iff_modEq` is `Int.modEq_iff_dvd.symm`. For `Congr.add`, use the witness `k + l` and `linear_combination hk + hl`. For `Congr.mul`, write $bd - ac = c(b - a) + b(d - c)$. This suggests the witness `c * k + b * l` and `linear_combination c * hk + b * hl`.
:::

::: hint exr:pc-phi-formula
For part 1, use @prop:pc-phi-multiplicative and $\varphi(p^k) = p^k (1 - 1/p)$. For part 2, each prime $p \mid n$ gives a factor $p - 1$ of $\varphi(n)$, so $p \in \{2, 3, 5\}$. The answers are 5, 8, 10 and 12. For part 3, a factor $p - 1$ with $p$ odd is even, and $\varphi(2^k) = 2^{k-1}$. For part 4, the fractions with denominator $d$ in lowest terms are $a/d$ with $\gcd(a, d) = 1$.
:::

::: hint exr:pc-zagier
For part 2, the cases $x = y - z$ and $x = 2y$ cannot happen: they give $p = (y + z)^2$ or $p = 4y(y + z)$. For part 3, a fixed point lies in the middle case with $x = y$, so $p = x(x + 4z)$, and $x = 1$. For part 5, $g$ is an involution of $S$ too, and an involution of a set with an odd number of elements has a fixed point. Then $p = x^2 + (2y)^2$. For $p = 13$ you get $9 + 4$, and for $p = 29$ you get $25 + 4$.
:::
