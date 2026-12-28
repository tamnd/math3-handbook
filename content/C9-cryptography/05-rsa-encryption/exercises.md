---
title: Exercises
---

::: exercise exr:rsac-running-key {level=1}
Use the running key @eq:rsac-running-key.

1. Encrypt $m = 123456$.
2. Decrypt your ciphertext with the CRT form of @ex:rsac-crt-form: compute $c \bmod p$, $c \bmod q$, $m_1$, $m_2$ and $h$.
3. Why may the receiver also use $d = 686811$? Which of the two exponents costs fewer products?
:::

::: exercise exr:rsac-broadcast-numbers {level=1}
A sender encrypts one message with $e = 3$ for three users with the moduli
$$ N_1 = 1050589 = 1019 \cdot 1031, \qquad N_2 = 1112989 = 1049 \cdot 1061, \qquad N_3 = 1203373 = 1091 \cdot 1103 . $$
The ciphertexts are $c_1 = 221436$, $c_2 = 814763$ and $c_3 = 229854$. Find the message with @alg:zn-crt and an integer cube root, without the factors of the moduli. Which of the three ciphertexts were needed?
:::

::: exercise exr:rsac-roots-of-one {level=1}
Find the four square roots of 1 modulo $N = 1032247 = 1019 \cdot 1013$ with the Chinese remainder theorem, in the form $x = b + 1013 h$ of @ex:rsac-crt-form. For each root $x$, compute $\gcd(x - 1, N)$, and compare with @fig:rsac-square-roots.
:::

::: exercise exr:rsac-oaep-invert {level=1}
Let $G : \{0,1\}^{k_0} \to \{0,1\}^{k - k_0}$ and $H : \{0,1\}^{k - k_0} \to \{0,1\}^{k_0}$ be any two functions. For $M \in \{0,1\}^{k - k_0}$ and $r \in \{0,1\}^{k_0}$, put $s = M \oplus G(r)$ and $t = r \oplus H(s)$, as in @eq:rsac-oaep with $M$ in place of $m \,\|\, 0^{k_1}$.

1. Prove that $(M, r) \mapsto (s, t)$ is a bijection, and write down its inverse.
2. Take the toy sizes $k = 10$, $k_0 = 4$ and $k_1 = 2$. How many messages are there? How many strings $s \,\|\, t$ of 10 bits pass the check of the zeros in decryption, and what fraction of all strings is that?
:::

::: exercise exr:rsac-one-message {level=2}
Prove @prop:rsac-one-message. Take care of three points. The adversary $\mathcal{A}$ chooses each pair after it has seen the answers to the pairs before. It may send fewer than $t$ pairs. In the game with chosen ciphertexts, each query of $\mathcal{A}$ must be an allowed query of $\mathcal{B}$.
:::

::: exercise exr:rsac-broadcast-general {level=2}
1. Let $e \ge 2$, let $N_1, \ldots, N_e$ be pairwise coprime, let $0 \le m < \min_i N_i$, and let $c_i = m^e \bmod N_i$. Prove that $m$ can be computed from the pairs $(N_i, c_i)$ in time polynomial in $\log M$ and $e$, where $M = N_1 \cdots N_e$.
2. Show by an example that $e - 1$ moduli are not always enough for the method of part 1.
3. How many users does the method need for $e = 65537$, and what does this say about the choice of $e$ in @pit:rsac-small-e?
:::

::: exercise exr:rsac-common-modulus {level=2}
Two users have the same modulus $N$ and the coprime exponents $e_1$ and $e_2$. One message $m$, a unit, is sent to both, as $c_1 = m^{e_1} \bmod N$ and $c_2 = m^{e_2} \bmod N$.

1. Show that anyone can compute $m$ from $N$, $e_1$, $e_2$, $c_1$ and $c_2$, with no secret key.
2. Take $N = 1032247$, $e_1 = 3$, $e_2 = 5$, $c_1 = 461920$ and $c_2 = 991695$. Find $m$.
3. Does the attack need $m$ to be a unit?
:::

::: exercise exr:rsac-multiplicative {level=2}
The adversary of part 3 of @prop:rsac-textbook-fails may multiply the challenge by any $r^e$.

1. Under the running key the challenge is $c^* = 777777$. The adversary queries $c' = c^* \cdot 3^3 \bmod N$ and gets the answer $819837$. Find $c'$ and the message $m_b$.
2. Let $r$ be a uniform unit. Show that $c^* r^e \bmod N$ is a uniform unit, independent of $c^*$. Why can a receiver not tell such a query from an honest ciphertext?
3. A receiver answers only queries $c$ with $c < N/2$, as integers in $\{0, \ldots, N - 1\}$. Does this stop the attack?
:::

::: exercise exr:rsac-gm-xor {level=2}
Let $(N, z)$ be a public key of the Goldwasser-Micali scheme of @def:rsac-goldwasser-micali.

1. Let $c_1$ and $c_2$ be encryptions of the bits $b_1$ and $b_2$, with independent choices. Show that $c_1 c_2 \bmod N$ is an encryption of $b_1 \oplus b_2$, with the law of a fresh encryption.
2. Show that anyone can turn a ciphertext $c$ into a fresh ciphertext of the same bit, without the secret key.
3. Use part 2 to give an adversary with one decryption query and advantage $\frac12$ in the game with chosen ciphertexts.
4. With $N = 1032247$ and $z = 2$, the bit $0$ and the bit $1$ were encrypted as $1000000$ and $967753$ in @ex:rsac-gm. Which bit does $1000000 \cdot 967753 \bmod N$ encrypt? Check your answer with Euler's criterion modulo $1019$.
:::

::: exercise exr:rsac-wiener-hand {level=2}
The owner of the public key $(N, e) = (1300547, 826163)$ chose a small secret exponent $d$, an inverse of $e$ modulo $\varphi(N)$ as in @thm:rsac-wiener. The two primes satisfy $q < p < 2q$. You do not know them.

1. Compute the partial quotients $a_0, \ldots, a_5$ of $e/N$ with the Euclidean algorithm, and the convergents $k_i/d_i$ for $i \le 5$ with @thm:cfr-recurrence.
2. Run @alg:rsac-wiener on these convergents and find $d$, $p$ and $q$. You may use a calculator for the products and the integer square roots.
3. Check that $d < N^{1/4}/3$. Compute $kN - ed$ and $|e/N - k/d|$, and compare the second number with the bound $1/(2d^2)$ of @lem:rsac-legendre-rational.
:::

::: exercise exr:rsac-kem-plain-hash {level=2}
In the RSA mechanism of @sec:rsac-padding, replace the random oracle by the fixed function $H(x) = x \bmod 2^\ell$, with $2 \le \ell$ and $2^\ell < N$. Let $x^*$ be the point of the challenge.

1. Show that the query $c' = 2^e c^* \bmod N$ is allowed, and that its answer is $k' = (2x^* \bmod N) \bmod 2^\ell$. For the running key with $x^* = 2024$ and $\ell = 8$, compute $c'$ and $k'$.
2. Show how $k'$ gives $x^* \bmod 2^{\ell - 1}$. Hint: $2x^* \bmod N$ is $2x^*$ or $2x^* - N$, and $N$ is odd.
3. Build an adversary with one query and the advantage $\frac12 - 2^{-\ell}$.
4. Which step of the proof of @thm:rsac-rsa-kem fails for this $H$, and which fact about the oracle of @sec:hmsg-random-oracle does it need?
:::

::: exercise exr:rsac-rabin-redundancy {level=2}
A receiver uses the Rabin cryptosystem of @sec:rsac-rabin with $N = 1203373 = 1091 \cdot 1103$. Both primes are $\equiv 3 \pmod 4$. A message is a block $m_0$ of 10 bits written twice, $m = 2^{10} m_0 + m_0 = 1025 m_0$ with $0 \le m_0 < 1024$. So the 20 bits of $m$ have two equal halves. The receiver gets the ciphertext $c = 873854$.

1. Compute $c \bmod 1091$ and $c \bmod 1103$, and a square root of each with @prop:qres-root-3-mod-4.
2. Join the roots to the four square roots of $c$ modulo $N$ with @alg:zn-crt, in the form $x = b + 1103 h$ with $b = x \bmod 1103$.
3. Which root has the form of a message, and what is $m_0$? For each other root $z$, compute $\gcd(z - x, N)$, where $x$ is this root. Which roots give a factor?
4. How many numbers in $\{0, \ldots, N - 1\}$ have the form of a message? If a wrong root were a uniform number modulo $N$, how likely would it be to have this form? Why is this a heuristic and not a proof?
:::

::: exercise exr:rsac-phi-factoring {level=3}
Let $N = pq$ with distinct primes.

1. Show that $p$ and $q$ can be computed from $N$ and $\varphi(N)$ with a few products and one integer square root. Carry this out for $N = 1032247$ and $\varphi(N) = 1030216$.
2. Conclude that an algorithm that computes $\varphi(N)$ for moduli from $\mathrm{GenRSA}$ with probability $\varepsilon$ gives an algorithm that factors them with probability $\varepsilon$, and conversely.
3. Show that $\lambda_C(N)$ also gives the factors in expected polynomial time. Why does the method of part 1 not apply to it directly?
:::

::: exercise exr:rsac-order-bound {level=3}
Let $N$ be odd with exactly $k \ge 2$ distinct prime factors.

1. Prove that a uniform unit $a$ modulo $N$ fails in @prop:rsac-order-factoring with probability at most $2^{1-k}$.
2. Show that the bound is exact when every prime factor $p_i$ of $N$ has $p_i \equiv 3 \pmod 4$ and occurs to the first power.
3. What happens for $N = p^2$, where $k = 1$?
:::

::: exercise exr:rsac-crt-fault {level=3}
A receiver decrypts with the CRT form of @ex:rsac-crt-form. A fault in the hardware makes one of the two halves wrong, and the receiver sends the result back.

1. Under the running key the ciphertext is $c = 461920$. The half modulo $p$ is right, $m_1 = 1005$, but the half modulo $q$ gives $1010$ in place of $1011$. Compute the faulty result $m'$.
2. Show that $\gcd(m'^3 - c, N) = 1019$. Prove in general that if $m' \equiv m \pmod p$ and $m' \not\equiv m \pmod q$, then $\gcd(m'^e - c \bmod N, N) = p$, so that the adversary needs neither $m$ nor $d$.
3. Which check before the answer stops this attack, and what does it cost?
:::

::: exercise exr:rsac-self-reduction {level=3}
Let $(N, e)$ be an RSA key, and let $G$ be the set of units $y$ on which an algorithm $\mathcal{A}$ returns the $x$ with $x^e = y$. Suppose that $|G| \ge \varepsilon \varphi(N)$ with $\varepsilon > 0$.

1. Give an algorithm that, for each unit $y$, makes $t$ calls to $\mathcal{A}$ and finds $x$ with $x^e = y$ except with probability at most $(1 - \varepsilon)^t$. Hint: multiply $y$ by $r^e$ for a uniform unit $r$.
2. How large must $t$ be for an error probability below $\delta$?
3. Explain why this shows that the RSA problem for a fixed key is either hard for nearly all $y$ or easy for all $y$.
:::

::: exercise exr:rsac-sieve-step {level=3}
Run the last steps of @alg:rsac-quadratic-sieve on $N = 1607329$ with $B = 13$, so $s = \lfloor \sqrt N \rfloor = 1267$.

1. Find the factor base.
2. Five of the relations for $x = 1268, \ldots, 1327$ are
$$ \begin{aligned} Q(1268) &= 495, & Q(1273) &= 13200, & Q(1279) &= 28512, \\ Q(1313) &= 116640, & Q(1327) &= 153600 . \end{aligned} $$
Factor these values over the factor base and write their vectors modulo 2.
3. Find all nonempty sets $S$ of these five relations whose vectors add to zero, by Gaussian elimination over $\mathbb{F}_2$.
4. For each set, compute $X$ and $Y$ as in step 8 and $\gcd(X - Y, N)$. Which sets give a factor of $N$?
5. In the same range, $Q(1295) = 69696 = 264^2$. What does this relation give by itself, and why?
:::

::: exercise exr:rsac-partial-message {level=4 source=coppersmith1997}
Let $(N, e)$ be an RSA key with $e = 3$, and use @prop:rsac-coppersmith as a tool.

1. The message is $m = m_0 + x_0$ with $m_0$ known and $0 \le x_0 < N^{1/3 - \epsilon}$. Show that the adversary finds $x_0$ from $c = m^3 \bmod N$ in time polynomial in $\log N$ and $1/\epsilon$.
2. Now the unknown part is in the middle: $m = A + 2^j x_0$ with $A$ known and $0 \le x_0 < N^{1/3 - \epsilon}$. Make the polynomial monic and finish the attack.
3. Why does this not contradict the RSA assumption, under which $m$ is hard to find from $m^3$?
4. With $e = 65537$, how many unknown bits does the same method find for $N$ of 2048 bits?
:::

::: exercise exr:rsac-bleichenbacher {level=4 source=bleichenbacher1998}
The attack of @alg:rsac-bleichenbacher [@bleichenbacher1998], in full. Let $N$ have $k \ge 12$ bytes and let $B = 256^{k-2}$, so that $N \ge 256 B$. The ciphertext $c = m^e \bmod N$ is honest, so $2B \le m < 3B$ and $s_0 = 1$.

1. Show that no $s$ with $2 \le s \le N/(3B)$ makes $c\,s^e \bmod N$ conforming.
2. Prove that $m$ lies in an interval of each $M_i$, and that the algorithm returns $m$ if it stops.
3. Show that each interval of $M_i$ has at most $\lfloor (B-1)/s_i \rfloor + 1$ integers, and that step 2c gives $s_i \ge 2s_{i-1} - 1$. Suppose that the steps $t+1, \ldots, t+j$ all use step 2c. How large must $j$ be so that each interval of $M_{t+j}$ is a single number?
4. Let $M_{i-1}$ be one interval $[a, b]$. Show that step 3 has at most $\lfloor (s_i (b - a) + B - 1)/N \rfloor + 1$ values of $r$. What does this give for $i = 1$?
5. Use the heuristic model: $ms \bmod N$ is uniform modulo $N$, and the last $k - 2$ bytes of a number in the window are uniform. Show that a number in the window is a well formed block with probability $p = (255/256)^8 (1 - (255/256)^{k-10})$. Compute $p$ for $k = 32$ and $k = 128$. How many queries does step 2a need on average if $N/B = 53164$ and $k = 32$, and if $N/B = 2^{16}$ and $k = 128$? The run of @ex:rsac-bleichenbacher needed 61047 queries for $s_1$. Is this surprising?
:::

::: exercise exr:rsac-order-compute {level=2 compute=true}
The functions `Order` and `FactorWithOrder` of the package `rsa` belong to @alg:rsac-order-factoring. For $N = 1032247$, find the order of 2 and the factors that it gives, as in @ex:rsac-order-factoring. Then do the same for $a = 3$ and $a = 6$. Which factor comes from $\gcd(a^{r/2} - 1, N)$ in each case, and how many products does each search for the order make?
:::

::: exercise exr:rsac-lean {level=2 lean=true}
@lem:rsac-carmichael rests on one fact modulo a prime: if $ed = (p - 1)k + 1$, then $x^{ed} = x$ for each $x$ in $\mathbb{Z}/p\mathbb{Z}$. Prove it in Lean with `ZMod.pow_card_sub_one_eq_one`, which is Fermat's little theorem for a unit $a \ne 0$ of `ZMod p`. Treat $x = 0$ by itself.

```lean
example (p : ℕ) [Fact p.Prime] (e d k : ℕ) (h : e * d = (p - 1) * k + 1) (x : ZMod p) :
    x ^ (e * d) = x := by
  sorry
```
:::
