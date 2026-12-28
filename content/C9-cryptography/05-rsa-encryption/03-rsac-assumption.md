---
title: The RSA assumption
---

A public-key scheme needs a map that everybody can compute and nobody can undo, except the owner of a secret. This section gives the map a name, states the assumption that RSA rests on, and shows that the secret exponent is as good as the factors of $N$.

::: definition def:rsac-trapdoor-permutation (Trapdoor permutation)
A **trapdoor permutation** consists of three efficient algorithms.

- $\mathrm{Gen}$ takes $1^\lambda$ and returns a pair $(I, \tau)$. The public part $I$ fixes a finite set $D_I$, from which a uniform element can be drawn efficiently, and a permutation $f_I$ of $D_I$. The secret part $\tau$ is the trapdoor.
- Given $I$ and $x \in D_I$, the value $f_I(x)$ can be computed efficiently.
- $\mathrm{Inv}$ takes $\tau$ and $y \in D_I$ and returns $f_I^{-1}(y)$.

The permutation is one-way if for each efficient adversary $\mathcal{A}$ the probability
$$ \Pr\bigl[\mathcal{A}(I, f_I(x)) = x\bigr], \qquad (I, \tau) \leftarrow \mathrm{Gen}(1^\lambda), \ x \leftarrow D_I , $$ {#eq:rsac-one-way}
is negligible in $\lambda$.
:::

The adversary has the public part and the image of a uniform point, and it must find the point. This is a game where $\mathcal{A}$ must find a string, so by @def:secd-advantage its advantage is the probability of success. A trapdoor permutation is not yet an encryption scheme: it has no random choice, and @prop:rsac-deterministic rules it out. @sec:rsac-padding builds schemes from it.

## Correct decryption with Carmichael's function

For RSA the public part is $I = (N, e)$ and the map is $x \mapsto x^e \bmod N$. F1 proves that it is a permutation when $ed \equiv 1 \pmod{(p - 1)(q - 1)}$. The proof uses only that $p - 1$ and $q - 1$ divide $ed - 1$. So it works for a smaller $d$.

::: lemma lem:rsac-carmichael (Decryption with $\lambda_C(N)$)
Let $N = pq$ with primes $p \ne q$, and let $e, d \ge 1$ with $ed \equiv 1 \pmod{\lambda_C(N)}$. Then $x^{ed} \equiv x \pmod N$ for every integer $x$. So $x \mapsto x^e$ is a permutation of $\mathbb{Z}/N\mathbb{Z}$ with inverse $y \mapsto y^d$, and it maps the units $(\mathbb{Z}/N\mathbb{Z})^{\times}$ onto themselves.
:::

::: proof
By @prop:ord-carmichael-formula, $\lambda_C(N) = \operatorname{lcm}(p - 1, q - 1)$, so $p - 1$ divides $ed - 1$. Write $ed - 1 = k(p - 1)$ with $k \ge 0$. If $p \mid x$, both sides of $x^{ed} \equiv x$ are $0$ modulo $p$. Otherwise $x^{p-1} \equiv 1 \pmod p$ by Fermat's little theorem, and $x^{ed} = x \cdot (x^{p-1})^k \equiv x \pmod p$. In the same way $x^{ed} \equiv x \pmod q$, and the Chinese remainder theorem (@thm:zn-crt-map) gives $x^{ed} \equiv x \pmod N$. So $y \mapsto y^d$ is a left and right inverse of $x \mapsto x^e$. A power of a unit is a unit, so both maps send units to units.
:::

The least such $d$ is the inverse of $e$ modulo $\lambda_C(N)$, and it can be smaller than the inverse modulo $\varphi(N)$. For the running key the two are $171703$ and $686811$. Both decrypt, by @lem:rsac-carmichael and by @prop:pc-rsa-correct.

::: example ex:rsac-crt-form (The running key in CRT form)
@prop:prt-rsa-crt decrypts with two small powers in place of one large power. For the running key @eq:rsac-running-key,
$$ \begin{aligned} d_p &= 171703 \bmod 1018 = 679, \\ d_q &= 171703 \bmod 1012 = 675, \\ q' &= 1013^{-1} \bmod 1019 = 849 . \end{aligned} $$ {#eq:rsac-crt-key}
The ciphertext $c = 461920$ has $c \bmod p = 313$ and $c \bmod q = 1005$. Then $m_1 = 313^{679} \bmod 1019 = 1005$ and $m_2 = 1005^{675} \bmod 1013 = 1011$. Next $h = 849 \cdot (1005 - 1011) \bmod 1019 = 1$, since $849 \cdot 6 = 5094 = 5 \cdot 1019 - 1$. So $m = 1011 + 1 \cdot 1013 = 2024$. The two powers have exponents of about 10 bits, against 18 bits for $d$, and moduli of half the size.
:::

## The RSA problem

The adversary of RSA sees $N$ and $e$, never $p$, $q$ or $d$. The algorithm $\mathrm{GenRSA}$ makes the key. On input $1^\lambda$ it draws two different primes $p$ and $q$ of $\lambda$ bits each, for example with the test of Miller and Rabin (@alg:prt-miller-rabin). It puts $N = pq$, chooses $e > 1$ with $\gcd(e, \lambda_C(N)) = 1$, and computes $d = e^{-1} \bmod \lambda_C(N)$ with the extended Euclidean algorithm. It returns $(N, e, d)$. The choice of $e$ may be fixed, as $e = 3$ or $e = 65537$, as long as $\mathrm{GenRSA}$ then draws primes with $\gcd(e, p - 1) = \gcd(e, q - 1) = 1$.

::: definition def:rsac-rsa-problem (The RSA problem)
In the **RSA problem** an algorithm $\mathcal{A}$ gets $(N, e, y)$, where $(N, e, d) \leftarrow \mathrm{GenRSA}(1^\lambda)$ and $y \leftarrow (\mathbb{Z}/N\mathbb{Z})^{\times}$, and it must find $x$ with $x^e \equiv y \pmod N$. The advantage of $\mathcal{A}$ is the probability that its answer is right, over the choices of $\mathrm{GenRSA}$, of $y$ and of $\mathcal{A}$. The **RSA assumption** for $\mathrm{GenRSA}$ says that each efficient $\mathcal{A}$ has a negligible advantage.
:::

By @lem:rsac-carmichael, $x \mapsto x^e$ is a permutation of the units, so $x$ is unique and uniform, and $y$ is its image. In the words of @def:rsac-trapdoor-permutation, the RSA assumption says that $\mathrm{GenRSA}$ with $D_I = (\mathbb{Z}/N\mathbb{Z})^{\times}$, $f_I(x) = x^e$ and the trapdoor $\tau = d$ is a one-way trapdoor permutation. A uniform unit can be drawn efficiently: draw $x$ from $\{1, \ldots, N - 1\}$, and draw again if $\gcd(x, N) > 1$. Of the numbers $1, \ldots, N - 1$, exactly $p + q - 2$ are not units, so this happens with probability $(p + q - 2)/(N - 1) < 1/p + 1/q < 2^{2 - \lambda}$.

Whoever factors $N$ solves the RSA problem. From $p$ and $q$ comes $\lambda_C(N)$, then $d$, then $x = y^d$. Is the converse true? Nobody knows. No efficient method is known that solves the RSA problem without factoring $N$, and no proof is known that every such method gives the factors. @sec:rsac-rabin shows a map where the converse holds. What is known is weaker but useful: the secret exponent $d$ gives the factors.

## The factors from the secret exponent

Suppose that $d$ leaks, or that a user gets a new pair $(e, d)$ for the old modulus. Is the modulus still safe for others? No. The tool is the square roots of 1. By @prop:qres-mod-n-count the congruence $x^2 \equiv 1 \pmod N$ has $(1 + 1)(1 + 1) = 4$ solutions, as @fig:rsac-square-roots shows. Two of them are $\pm 1$. A third root $x$ gives the factors: $N$ divides $x^2 - 1 = (x - 1)(x + 1)$ but neither factor. So $p$ divides one factor and $q$ the other, and $\gcd(x - 1, N)$ is $p$ or $q$.

::: figure fig:rsac-square-roots {fig=c9-rsac-square-roots width=0.8}
The units modulo $N = 1019 \cdot 1013$ as points of the product of two cycles, with $x \bmod p$ across and $x \bmod q$ up. The opposite edges are glued, so the four corners are close together. The four square roots of 1 are $1 = (1, 1)$, $687826 = (1, -1)$, $344421 = (-1, 1)$ and $1032246 = (-1, -1)$. The arrow shows the last step of @ex:rsac-factor-from-d: $695976 = (-1, 45)$ squares to $687826$.
:::

The idea of @alg:rsac-factor-from-d is the test of Miller and Rabin (@alg:prt-miller-rabin), run with $ed - 1$ in place of $N - 1$. The number $ed - 1$ is a multiple of $\lambda_C(N)$, so each unit $a$ has $a^{ed - 1} \equiv 1$. Take the odd part $t$ of $ed - 1$, and square $a^t$ until 1 appears. The term before the first 1 is a square root of 1.

::: algorithm alg:rsac-factor-from-d (The factors from $e$ and $d$)
1. input: $N = pq$ with odd primes $p \ne q$, and $e, d$ with $ed \equiv 1 \pmod{\lambda_C(N)}$
2. write $ed - 1 = 2^s t$ with $t$ odd
3. repeat:
4. $\quad$ draw $a \leftarrow \{2, \ldots, N - 2\}$, and put $g := \gcd(a, N)$
5. $\quad$ if $g > 1$: return $g$ and $N/g$
6. $\quad$ $x := a^t \bmod N$
7. $\quad$ for $i = 1, \ldots, s$:
8. $\quad\quad$ $y := x^2 \bmod N$
9. $\quad\quad$ if $y = 1$ and $x \ne 1$ and $x \ne N - 1$: put $g := \gcd(x - 1, N)$ and return $g$ and $N/g$
10. $\quad\quad$ $x := y$
:::

::: theorem thm:rsac-factor-from-d (The secret exponent gives the factors)
Let $N = pq$ with odd primes $p \ne q$, and let $ed \equiv 1 \pmod{\lambda_C(N)}$. Each round of the loop of @alg:rsac-factor-from-d returns $p$ and $q$ with probability at least $\frac12$. So the expected number of rounds is at most 2, and each round costs at most $2 \log_2 (ed)$ products modulo $N$ and two computations of a gcd.
:::

::: proof
If a round returns, the answer is right: in step 5, $g$ is a proper divisor of $N$, so it is $p$ or $q$. In step 9, $x$ is a square root of 1 other than $\pm 1$, and $g$ is $p$ or $q$ by the argument before @fig:rsac-square-roots.

Let $a$ be a unit, else step 5 returns. Put $x_i = a^{2^i t} \bmod N$ for $0 \le i \le s$. The loop computes $x_0, x_1, \ldots$ and returns at the first $i$ with $x_{i+1} = 1$, if $x_i \ne \pm 1$. Let $o_p$ be the order of $a$ modulo $p$, and write $o_p = 2^{u_p} w_p$ with $w_p$ odd. Define $u_q$ in the same way. The order $o_p$ divides $p - 1$, which divides $2^s t$, so $u_p \le s$ and $w_p \mid t$. Hence $x_i \equiv 1 \pmod p$ exactly when $o_p \mid 2^i t$, that is, when $i \ge u_p$. The same holds for $q$.

Suppose first that $u_p \ne u_q$, say $u_p < u_q$. Let $i = u_q - 1$. Then $x_{i+1} \equiv 1$ modulo $p$ and modulo $q$, so $x_{i+1} = 1$, and $i$ is the first index with this property. Also $x_i \equiv 1 \pmod p$ and $x_i \not\equiv 1 \pmod q$. So $x_i \ne 1$, and $x_i \ne N - 1$ since $N - 1 \equiv -1 \not\equiv 1 \pmod p$. The round returns in step 9.

Suppose now that $u_p = u_q = u$. If $u = 0$, then $x_0 = 1$, and step 9 never sees $x \ne 1$. If $u \ge 1$, then $x_{u-1}$ has order 2 modulo $p$. By @thm:ord-primitive-p the group of units modulo $p$ is cyclic, and a cyclic group of even order has exactly one element of order 2, here $-1$. So $x_{u-1} \equiv -1$ modulo $p$ and modulo $q$, and $x_{u-1} = N - 1$. Then step 9 does not return. So the round succeeds exactly when $u_p \ne u_q$.

It remains to bound $\Pr[u_p = u_q]$. Write $p - 1 = 2^{s_p} m_p$ with $m_p$ odd, and let $g$ be a primitive root modulo $p$. The unit $g^j$ has order $(p - 1)/\gcd(j, p - 1)$. Its 2-part is $2^{s_p}$ when $j$ is odd, so exactly half of the units modulo $p$ have $u_p = s_p$. The other values of $u_p$ together cover the other half, so no value of $u_p$ has probability more than $\frac12$. By @thm:zn-crt-map a uniform unit modulo $N$ is a pair of independent uniform units modulo $p$ and modulo $q$. So for each fixed value of $u_q$, the probability that $u_p$ takes this value is at most $\frac12$, and $\Pr[u_p = u_q] \le \frac12$. Step 4 leaves out the units $1$ and $N - 1$, which both have $u_p = u_q$. If $F \le \varphi(N)/2$ units have $u_p = u_q$, then a unit from step 4 has this property with probability $(F - 2)/(\varphi(N) - 2) \le \frac12$. If $a$ is not a unit, the round returns in step 5.

A round computes $a^t$ with at most $2 \log_2 t$ products by @prop:zn-power-cost, then at most $s$ squarings. Since $2 \log_2 t + s \le 2 \log_2 (ed)$, the cost is as stated. The rounds use independent choices of $a$, so the number of rounds has a geometric law with mean at most 2.
:::

::: example ex:rsac-factor-from-d (The running key gives its factors)
For the running key, $ed - 1 = 515108 = 2^2 \cdot 128777$, so $s = 2$ and $t = 128777$. With $a = 2$ the chain is
$$ 2^{t} \bmod N = 695976, \qquad 695976^2 \bmod N = 687826, \qquad 687826^2 \bmod N = 1 . $$ {#eq:rsac-chain}
So $x = 687826$ is a square root of 1 other than $\pm 1$, and $\gcd(687825, N) = 1019$, $\gcd(687827, N) = 1013$. The base $a = 6$ gives $6^t \bmod N = 344421$ and then 1, and $\gcd(344420, N) = 1013$. The base $a = 13$ fails: $13^t \equiv -1$. The base $a = 14$ fails too, with $14^t \equiv 1$. Here $p - 1 = 2 \cdot 509$ and $q - 1 = 2^2 \cdot 253$, so $u_p$ is 0 or 1 with probability $\frac12$ each, and $u_q$ is 0, 1 or 2 with probabilities $\frac14, \frac14, \frac12$. The rounds fail with probability $\frac12 \cdot \frac14 + \frac12 \cdot \frac14 = \frac14$, and a count over all $1030216$ units gives exactly $257554$ failures, a quarter.
:::

T1 leaves the same fact as an exercise (@exr:prt-order-factor). The proof above also gives the factors from any multiple of $\lambda_C(N)$, such as $\varphi(N)$, and @exr:rsac-phi-factoring finds them from $N$ and $\varphi(N)$ in a faster way. So a user who knows $d$ for a modulus knows the factors. Two users must never share one modulus, even with different exponents. @exr:rsac-common-modulus shows a second danger of a shared modulus, which does not even need $d$.

::: pitfall pit:rsac-key-reuse (A new exponent is not a new key)
When a secret exponent may have leaked, changing $e$ and $d$ for the same $N$ does not help. By @thm:rsac-factor-from-d the old $d$ gives $p$ and $q$, and then every new $d$. A new key needs new primes.
:::

::: check chk:rsac-assumption
1. Find $\lambda_C(N)$ and the inverse of $e = 3$ modulo $\lambda_C(N)$ for $N = 11 \cdot 23$. Is it the same as the inverse modulo $\varphi(N)$?
2. Why does @alg:rsac-factor-from-d always fail with $a = N - 1$?
3. The modulus $N = 3 \cdot 5 \cdot 7$ has how many square roots of 1? Name two that are not $\pm 1$.
:::
