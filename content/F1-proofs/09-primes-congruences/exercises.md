---
title: Exercises
---

::: exercise exr:pc-compute-mod {level=1}
1. Find the remainders of 1234 and of $-1234$ modulo 9 and modulo 11.
2. Find all $x$ with $0 \leq x < 13$ and $5x \equiv 3 \pmod{13}$. Use the inverse of 5 modulo 13.
3. Prove that $6x \equiv 4 \pmod{9}$ has no solution.
4. Find $2^{50} \bmod 7$ in two ways: with $2^3 \equiv 1$, and with @alg:modpow.
:::

::: exercise exr:pc-last-digits {level=1}
1. Find the last digit of $7^{2026}$ and of $2^{2026}$.
2. Prove that $3^{100}$ ends in the two digits 01. Work modulo 100, and start from $3^{10} = 59049$.
3. Is $2^{2026} + 1$ divisible by 5? By 3?
:::

::: exercise exr:pc-factor {level=1}
1. Find the prime factorizations of 2310, 4096 and 9999.
2. Use @prop:pc-divisors to count the positive divisors of each.
3. Find $\gcd(2310, 9999)$ and $\operatorname{lcm}(2310, 9999)$ from the factorizations, and check the gcd with Euclid's algorithm.
:::

::: exercise exr:pc-sieve-hand {level=1}
Run the sieve of Eratosthenes by hand on the numbers from 100 to 150. Which primes do you need to cross out with, and why are they enough? List the primes you find. Which numbers in the range are crossed out for the first time by 11?
:::

::: exercise exr:pc-n5-n {level=2}
1. Prove that $n^5 \equiv n \pmod{2}$, $\pmod{3}$ and $\pmod{5}$ for each integer $n$.
2. Conclude that $30 \mid n^5 - n$ for each integer $n$.
3. Prove in the same way that $42 \mid n^7 - n$.
:::

::: exercise exr:pc-4k3 {level=2}
1. Prove that a product of numbers of the form $4k + 1$ has the form $4k + 1$.
2. Prove that there are infinitely many primes of the form $4k + 3$. Given such primes $p_1, \dots, p_r$, look at $N = 4 p_1 \cdots p_r - 1$.
3. Why does the same idea fail for primes of the form $4k + 1$?
:::

::: exercise exr:pc-div-tests {level=2}
Let $n$ have the decimal digits $d_k \dots d_1 d_0$.

1. Prove that $n \equiv d_k + \dots + d_1 + d_0 \pmod{3}$, and state a test for divisibility by 3.
2. Prove that $n \equiv d_0 - d_1 + d_2 - \dots + (-1)^k d_k \pmod{11}$, and state a test for divisibility by 11.
3. Use the tests on 918082. Is it divisible by 3, by 9, by 11?
:::

::: exercise exr:pc-lean-euclid {level=2 lean=true}
Here is Euclid's proof of @thm:infinitely-many-primes in Lean, with two gaps. For each $n$ it finds a prime $p > n$, namely the least prime factor `(n.factorial + 1).minFac` of $n! + 1$.

```lean
theorem exists_prime_gt (n : ℕ) : ∃ p, n < p ∧ p.Prime := by
  have hp : (n.factorial + 1).minFac.Prime := by
    sorry
  refine ⟨(n.factorial + 1).minFac, ?_, hp⟩
  by_contra h
  rw [not_lt] at h
  -- now h : (n.factorial + 1).minFac ≤ n
  sorry
```

1. Fill the first gap with `Nat.minFac_prime : n ≠ 1 → n.minFac.Prime`. You need $n! + 1 \neq 1$, which follows from `Nat.factorial_pos n` and `omega`.
2. Fill the second gap. Mathlib has `Nat.Prime.dvd_factorial : p.Prime → (p ∣ n ! ↔ p ≤ n)`, `Nat.minFac_dvd n : n.minFac ∣ n` and `Nat.dvd_add_right : k ∣ m → (k ∣ m + n ↔ k ∣ n)`. Show that the prime divides 1, and get a contradiction from `hp.one_lt`.
3. Write each step of the Lean proof as a sentence of the proof in @sec:infinitely-many-primes.
:::

::: exercise exr:pc-rsa-compute {level=2 compute=true}
Use the Go package of @sec:rsa with $p = 101$, $q = 113$ and $e = 3$.

1. Find $n$, $\varphi(n)$ and $d$.
2. Check that decryption undoes encryption for every message $0 \leq m < n$.
3. Count the messages with $m^e \bmod n = m$, which encryption does not hide. Explain why 0, 1 and $n - 1$ are always among them.
4. Try $e = 5$ with the same primes. What goes wrong, and why?
:::

::: exercise exr:pc-sqrt-irrational {level=2}
1. Let $p$ be a prime. Prove that $\sqrt{p}$ is irrational, by counting the factors $p$ on both sides of $a^2 = p b^2$.
2. Prove that $\sqrt{n}$ is irrational for each natural number $n$ that is not a perfect square.
3. Prove that $\sqrt[3]{2}$ is irrational.
:::

::: exercise exr:pc-wilson {level=3}
Let $p$ be a prime. Prove Wilson's theorem: $(p - 1)! \equiv -1 \pmod{p}$.

1. Check it for $p = 2, 3, 5, 7$.
2. Prove that $a^2 \equiv 1 \pmod{p}$ only for $a \equiv 1$ and $a \equiv -1$.
3. Pair each of $2, 3, \dots, p - 2$ with its inverse modulo $p$, and finish the proof.
4. Prove the converse: if $n \geq 2$ and $(n - 1)! \equiv -1 \pmod{n}$, then $n$ is prime.
:::

::: exercise exr:pc-divisor-count {level=3}
Let $n = p_1^{a_1} \cdots p_r^{a_r}$, and let $\tau(n)$ be the number of positive divisors of $n$, and $\sigma(n)$ their sum.

1. Prove that $\tau(n) = (a_1 + 1) \cdots (a_r + 1)$.
2. Prove that $\tau(n)$ is odd if and only if $n$ is a perfect square. Give a second proof that pairs each divisor $d$ with $n / d$.
3. Prove that $\sigma(n) = \prod_i (1 + p_i + \dots + p_i^{a_i})$, and compute $\sigma(28)$.
4. Find the least $n$ with $\tau(n) = 12$.
:::

::: exercise exr:pc-necklace-proof {level=3}
Write out the counting proof of $a^p \equiv a \pmod{p}$ from @sec:fermat-euler. A string is a list $(c_0, \dots, c_{p-1})$ of colours, and its rotation by $k$ is $(c_k, c_{k+1}, \dots, c_{k-1})$, with the indices modulo $p$.

1. Prove that the relation "one string is a rotation of the other" is an equivalence relation.
2. Let a rotation by $k$ with $0 < k < p$ leave a string the same. Prove that the rotation by $1$ leaves it the same too, so that the string uses one colour. Use an inverse of $k$ modulo $p$.
3. Conclude that each class of a string with two or more colours has exactly $p$ strings, and finish the proof.
4. Where does the proof use that $p$ is prime? Find a string of 4 beads with only 2 rotations.
:::

::: exercise exr:pc-lean-congr {level=3 lean=true}
The book defines its own congruence and then connects it to Mathlib's `Int.ModEq`, written `a ≡ b [ZMOD n]`:

```lean
def Congr (n a b : ℤ) : Prop := n ∣ b - a

theorem congr_iff_modEq (n a b : ℤ) : Congr n a b ↔ a ≡ b [ZMOD n] := by
  sorry

theorem Congr.add {n a b c d : ℤ} (h1 : Congr n a b) (h2 : Congr n c d) :
    Congr n (a + c) (b + d) := by
  sorry

theorem Congr.mul {n a b c d : ℤ} (h1 : Congr n a b) (h2 : Congr n c d) :
    Congr n (a * c) (b * d) := by
  sorry
```

1. Prove `congr_iff_modEq` with `Int.modEq_iff_dvd : a ≡ b [ZMOD n] ↔ n ∣ b - a`.
2. Prove `Congr.add`. Take the witnesses apart with `obtain ⟨k, hk⟩ := h1`, and close the goal with `linear_combination`.
3. Prove `Congr.mul` in the same way. Which witness do you need? Compare with the proof of @prop:pc-congruence-arithmetic.
:::

::: exercise exr:pc-phi-formula {level=3}
1. Prove that $\varphi(n) = n \prod_{p \mid n} (1 - 1/p)$, where the product runs over the primes that divide $n$.
2. Find all $n$ with $\varphi(n) = 4$.
3. Prove that $\varphi(n)$ is even for each $n \geq 3$.
4. Check that $\sum_{d \mid 12} \varphi(d) = 12$, where $d$ runs over the positive divisors of 12. Explain it by sorting the fractions $1/12, 2/12, \dots, 12/12$ by their denominator in lowest terms.
:::

::: exercise exr:pc-zagier {level=4 source=zagier1990}
Let $p = 4k + 1$ be a prime. This exercise proves that $p = x^2 + y^2$ for some natural numbers $x$ and $y$, by an argument of Zagier. Let
$$ S = \{ (x, y, z) \in \mathbb{N}^3 : x, y, z \geq 1, \; x^2 + 4yz = p \} . $$

1. Prove that $S$ is finite.
2. Define $f$ on $S$ by
$$ f(x, y, z) = \begin{cases} (x + 2z, \, z, \, y - x - z) & \text{if } x < y - z, \\ (2y - x, \, y, \, x - y + z) & \text{if } y - z < x < 2y, \\ (x - 2y, \, x - y + z, \, y) & \text{if } x > 2y. \end{cases} $$
Prove that the three cases cover $S$, that $f$ maps $S$ to $S$, and that $f(f(s)) = s$ for each $s \in S$.
3. Prove that $f$ has exactly one fixed point, namely $(1, 1, k)$.
4. An involution pairs off the points that it does not fix. Conclude that $S$ has an odd number of elements.
5. Use the involution $g(x, y, z) = (x, z, y)$ to find a point with $y = z$, and finish the proof.
6. Find the point for $p = 13$ and for $p = 29$.
:::

## Talk about it

- Euclid proved that there are infinitely many primes, but not how to find the next one. Is a proof that something exists less useful than a proof that finds it?
- The integers modulo $n$ have their own addition and multiplication. In which ways is $\mathbb{Z}_7$ like $\mathbb{Q}$, and in which ways is $\mathbb{Z}_{10}$ unlike it?
- RSA is safe only if factoring is hard, and nobody has proved that. Should we trust a system that rests on a belief? What would change if someone found a fast way to factor?
- Number theory was long seen as the purest part of mathematics, with no use. Today Fermat's theorem runs in each phone. What does this tell you about which mathematics to study?
