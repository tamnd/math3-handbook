---
title: Exercises
---

::: exercise exr:dlgc-exchange {level=1}
Compute $572^{456} \bmod 2039$ and $1777^{123} \bmod 2039$ by repeated squaring, and check that both give the shared value 348 of @ex:dlgc-exchange. How many multiplications modulo 2039 does each power need?
:::

::: exercise exr:dlgc-decrypt {level=1}
The receiver of @ex:dlgc-elgamal has the secret key $x = 123$. Decrypt the ciphertext $(1777, 930)$ step by step: find $1777^{123} \bmod 2039$, its inverse modulo 2039, and the message.
:::

::: exercise exr:dlgc-parity {level=1}
Let $p = 2039$ and $r = 7$, a primitive root. Use only Euler's criterion to find the parity of the index of $2$, of $5$ and of $11$ to the base 7. Compare the first two answers with the logarithms $L_2 = 1344$ and $L_5 = 664$ of @ex:dlgc-index-calculus.
:::

::: exercise exr:dlgc-order {level=2}
Prove @prop:dlgc-order. In part 1, count the group operations of the power $(g^b)^a$ with repeated squaring. In part 2, show that the distinguisher returns 1 with probability exactly $\varepsilon$ in the real world and with probability exactly $1/q$ in the random world.
:::

::: exercise exr:dlgc-randomize {level=2}
Prove @lem:dlgc-randomize. Fix the exponents $(x, y, z)$ of the triple. Show that for $d = 0$ each Diffie-Hellman triple comes from exactly $q$ choices of $(u, v, w)$. Show that for $d \ne 0$ the map $(u, v, w) \mapsto (x', y', z')$ of @eq:dlgc-randomize is a bijection of $(\mathbb{Z}/q\mathbb{Z})^3$. Where does the proof use that $q$ is prime?
:::

::: exercise exr:dlgc-double {level=2}
Without the secret key, change the ciphertext $(1777, 930)$ of @ex:dlgc-elgamal into a ciphertext of $2m$, where $m$ is the unknown message, and check with $x = 123$ that it decrypts to $1060$. Then show how anyone can change an ElGamal ciphertext of $m$ into a ciphertext of $m$ that has the law of a fresh encryption of $m$.
:::

::: exercise exr:dlgc-elgamal-bit {level=2}
Run ElGamal in the full group $(\mathbb{Z}/p\mathbb{Z})^\times$ with a primitive root $g$ and the messages $1, \ldots, p - 1$. Show that the Legendre symbol of $m$ can be computed from $pk$ and the ciphertext with $O(\log p)$ multiplications. Then give an adversary with advantage $\frac12$ in the game with chosen plaintexts.
:::

::: exercise exr:dlgc-pohlig-hellman {level=2}
The number $5$ is a primitive root modulo the prime $2017$, and $2016 = 2^5 \cdot 3^2 \cdot 7$. Use @prop:eccr-pohlig-hellman to find $x$ with $5^x \equiv 1000 \pmod{2017}$: find $x$ modulo $32$ bit by bit, $x$ modulo $9$ digit by digit and $x$ modulo $7$, and join them. Why is a group of this order a bad choice for the exchange?
:::

::: exercise exr:dlgc-index-target {level=2}
Use the logarithms $L_2 = 1344$, $L_3 = 1278$, $L_5 = 664$ and $L_7 = 1$ of @ex:dlgc-index-calculus to find the index of $1777$ to the base 7 modulo 2039. Then find $y$ with $4^y \equiv 1777$, as at the end of the example. The program finds the first smooth value of $1777 \cdot 7^s$ at $s = 36$.
:::

::: exercise exr:dlgc-safe-prime {level=2}
Let $p = 2q + 1$ where $q > 2$ and $p$ are primes, and let $\mathbb{G}$ be the group of squares modulo $p$.

1. Show that $\mathbb{G}$ is the only subgroup of order $q$ of $(\mathbb{Z}/p\mathbb{Z})^\times$, and that $y \in \mathbb{G}$ if and only if $y^q \equiv 1 \pmod p$.
2. Show that $-1$ is not a square modulo $p$. Deduce that for each $m \in \{1, \ldots, q\}$ exactly one of $m$ and $p - m$ lies in $\mathbb{G}$, so this gives a way to encode the integers $1, \ldots, q$ as elements of $\mathbb{G}$ and back.
3. In the running group, encode $3$ and $7$.
:::

::: exercise exr:dlgc-squares {level=3}
Let $\mathbb{G}$ be a cyclic group of odd prime order $q$ with generator $g$. The square problem asks for $g^{a^2}$ given $g^a$.

1. Show that an algorithm that always solves the square problem gives an algorithm for the computational problem with three calls.
2. Let the algorithm for squares succeed with probability $\varepsilon$ on a uniform $g^a$. Randomize each call and show that the computational problem is solved with probability at least $3\varepsilon - 2$ on every input.
3. Show that, conversely, an algorithm for the computational problem with advantage $\varepsilon$ gives an algorithm for the square problem that succeeds with probability $\varepsilon$ on every input.
:::

::: exercise exr:dlgc-hashed-elgamal {level=3}
Prove @prop:dlgc-hashed-elgamal. Write out the games $G_0$ and $G_1$, and show that they agree until the event $E$. Then show that $\mathcal{B}$ answers the oracle queries of $\mathcal{A}$ with the right law, including the queries that $\mathcal{A}$ makes after the challenge.
:::

::: exercise exr:dlgc-generic-cdh {level=3}
In the generic group model, a generic algorithm for the computational problem gets $\sigma(1)$, $\sigma(x)$ and $\sigma(y)$ for independent uniform $x, y$, and it wins if it returns the string $\sigma(xy)$. Show that with at most $m$ oracle calls it wins with probability at most
$$ \frac{(m + 3)(m + 2)}{2q} + \frac{2}{q} + \frac{1}{q - m - 3} . $$
Use the proof of @thm:dlgc-generic-bound with polynomials $a + bX + cY$, and the fact that a nonzero polynomial of total degree $k$ in two variables over $\mathbb{Z}/q\mathbb{Z}$ vanishes at a uniform point with probability at most $k/q$.
:::

::: exercise exr:dlgc-light-fails {level=3}
Show that the light scheme of Cramer and Shoup (@def:dlgc-cramer-shoup) is not secure under chosen ciphertexts in the sense of @def:rsac-pke-security. Give an adversary that makes one decryption query after the challenge and has advantage $\frac12$. Why does the same query fail against the full scheme, unless the adversary finds a collision of the hash?
:::

::: exercise exr:dlgc-cramer-shoup-full {level=4 source=cramershoup1998}
Prove @prop:dlgc-cramer-shoup-full with a bound of the form
$$ \mathrm{Adv}(\mathcal{A}) \le \mathrm{Adv}_{\mathrm{DDH}}(\mathcal{B}_1) + \mathrm{Adv}_{\mathrm{CR}}(\mathcal{B}_2) + \frac{Q + 1}{q} . $$
Follow the three steps of the proof of @thm:dlgc-cramer-shoup. The queries after the challenge fall into three cases: the same $(u_1, u_2, e)$ as the challenge, a different triple with the same hash, and a different hash.
:::

::: exercise exr:dlgc-relations {level=4 source=adleman1979}
Let $\Psi(x, B)$ be the count of $B$-smooth integers in $[1, x]$. Assume that $\Psi(x, x^{1/u}) = x\, u^{-u(1 + o(1))}$ when $u \to \infty$ and $u < (\ln x)^{1/2}$, that a power $r^k \bmod p$ is smooth with the probability that a uniform integer below $p$ is smooth, and that about $\pi(B)$ relations reach full rank. Assume also that the test whether one integer below $p$ is $B$-smooth costs $L_p[1/2, o(1)]$ operations. Last, assume that a sparse system of $n$ equations is solved with $n^{2 + o(1)}$ operations. Put $B = L_p[1/2, c]$. Show that the relations cost $L_p[1/2, c + 1/(2c)]$ and the linear algebra $L_p[1/2, 2c]$, and that the choice $c = 1/\sqrt{2}$ gives the total $L_p[1/2, \sqrt{2}]$. What do the cost of the relations and the total become if each test is plain trial division by the $\pi(B)$ primes up to $B$?
:::

::: exercise exr:dlgc-compute {level=2 compute=true}
The function `Kangaroo` of the package `dlog` runs @alg:dlgc-kangaroo. Find $\log_4 572$ modulo 2039 with $(k, N) = (5, 20)$, $(6, 32)$, $(7, 48)$ and $(8, 64)$, and count the jumps. For each setting, run it on all 1019 targets and count the failures. One setting fails on most targets. Explain why the failures of one setting are not independent from target to target.
:::

::: exercise exr:dlgc-lean {level=2 lean=true}
The exponents of a group element matter only modulo its order. Prove it in Lean for an element of order 1019, the order of the running group. Mathlib has `pow_eq_pow_iff_modEq`, which says that `x ^ n = x ^ m ↔ n ≡ m [MOD orderOf x]`.

```lean
example {G : Type*} [Group G] (g : G) (a b : ℕ) (h : orderOf g = 1019) :
    g ^ a = g ^ b ↔ a % 1019 = b % 1019 := by
  sorry
```
:::
