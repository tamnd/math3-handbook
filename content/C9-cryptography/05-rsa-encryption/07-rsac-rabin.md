---
title: Squares instead of cubes
---

No one knows if the RSA problem is as hard as factoring. Rabin showed in 1979 that for the exponent $e = 2$ the answer is known: inverting $x \mapsto x^2 \bmod N$ is as hard as factoring $N$ [@rabin1979]. Squaring is not a permutation of the units, but this section shows that the four square roots are what make the proof work. Then it turns squares into the first scheme with a proof of semantic security [@goldwassermicali1984].

## Square roots and factors

Let $N = pq$ with distinct odd primes $p$ and $q$. By @prop:qres-mod-n-count, each square unit modulo $N$ has exactly four square roots. In the coordinates of the Chinese remainder theorem they are $(\pm r_p, \pm r_q)$, where $r_p$ and $r_q$ are roots modulo $p$ and $q$. So squaring maps the units four to one, and one quarter of the units are squares. @fig:rsac-rabin shows this for $N = 21$.

::: figure fig:rsac-rabin {fig=c9-rsac-rabin width=0.8}
The map $x \mapsto x^2$ on the 12 units modulo $21 = 3 \cdot 7$. Each of the three squares $1$, $4$ and $16$ has four roots: $1$ has $1, 8, 13, 20$, then $4$ has $2, 5, 16, 19$, and $16$ has $4, 10, 11, 17$. The roots of a square come in pairs $\pm x$, and two roots of the same square that are not in one pair give the factors of 21.
:::

The owner of $p$ and $q$ finds square roots fast when $p \equiv q \equiv 3 \pmod 4$. For a square $y$, @prop:qres-root-3-mod-4 gives the roots $\pm y^{(p+1)/4}$ modulo $p$ and $\pm y^{(q+1)/4}$ modulo $q$, and @alg:zn-crt joins them. Without the factors, a third root gives them away, as in @sec:rsac-assumption: if $z^2 \equiv x^2 \pmod N$ and $z \not\equiv \pm x$, then $N$ divides $(z - x)(z + x)$ but neither factor, so $\gcd(z - x, N)$ is $p$ or $q$.

::: theorem thm:rsac-rabin (Square roots are as hard as factoring)
Let $N = pq$ with distinct odd primes. Let $\mathcal{A}$ be an algorithm that, given $N$ and $y = x^2 \bmod N$ for a uniform unit $x$, outputs a square root of $y$ modulo $N$ with probability $\varepsilon$. Then the following algorithm $\mathcal{B}$ outputs $p$ or $q$ with probability at least $\varepsilon/2$, with one call to $\mathcal{A}$ and work polynomial in $\log N$ besides.

1. Draw $x \leftarrow \{1, \ldots, N - 1\}$. If $g = \gcd(x, N) > 1$, output $g$.
2. Run $\mathcal{A}(N, x^2 \bmod N)$ and get $z$.
3. If $z^2 \equiv x^2$ and $z \not\equiv \pm x \pmod N$, output $\gcd(z - x, N)$.
:::

::: proof
Let $u$ be the probability that $x$ is a unit. If it is not, step 1 outputs $p$ or $q$. If it is, then $x$ is a uniform unit, and $y = x^2$ has the distribution of the theorem, so $\mathcal{A}$ returns a root $z$ of $y$ with probability $\varepsilon$. Fix $y$. The four roots of $y$ are equally likely to be $x$, since each unit has the same probability and each root squares to $y$. The input of $\mathcal{A}$ is $(N, y)$, so $z$ is independent of which root $x$ is. If $z$ is a root, then $x \equiv \pm z$ for two of the four equally likely values of $x$. So given $y$ and that $z$ is a root, $z \not\equiv \pm x$ with probability $1/2$, and step 3 outputs a factor by the argument before the theorem. In all, $\mathcal{B}$ succeeds with probability at least $(1 - u) + u\varepsilon/2 \ge \varepsilon/2$.
:::

So if factoring numbers $N$ from a key generator is hard, then no efficient algorithm finds square roots modulo $N$ with probability more than negligible. This is a proof of the kind that RSA lacks. The **Rabin cryptosystem** uses it. It is the scheme with $pk = N$, $sk = (p, q)$ and $p \equiv q \equiv 3 \pmod 4$ that encrypts $m$ as $c = m^2 \bmod N$. It decrypts with the four roots and a rule that picks one, such as a fixed pattern of bits in each message.

::: example ex:rsac-rabin (The four roots of 944809)
Take $N = 1050589 = 1019 \cdot 1031$, with both primes $\equiv 3 \pmod 4$. The message $2024$ gives $c = 2024^2 \bmod N = 944809$. The owner computes $c \bmod 1019 = 196$ and $196^{255} \bmod 1019 = 14$, and $c \bmod 1031 = 413$ and $413^{258} \bmod 1031 = 993$. The four pairs $(\pm 14, \pm 993)$ give the roots
$$ 2024, \quad 354626, \quad 695963, \quad 1048565 . $$ {#eq:rsac-rabin-roots}
Here $2024 = (1005, 993)$ and $354626 = (14, 993)$, and $\gcd(2024 - 354626, N) = 1031$. Also $\gcd(2024 - 695963, N) = 1019$. The roots $2024$ and $1048565 = -2024$ give only the trivial divisors.
:::

The proof of @thm:rsac-rabin is also an attack. A decryption oracle that returns a root of any $c$ is the algorithm $\mathcal{A}$ with $\varepsilon = 1$. An adversary in the game with chosen ciphertexts squares its own $x$, asks for a root, and gets a factor with probability $1/2$ for each query. So plain Rabin encryption is not secure under chosen ciphertexts, and like textbook RSA it is deterministic. The proof of security and the attack are the same reduction, read in two directions.

## The Goldwasser-Micali scheme

Goldwasser and Micali built the first scheme with a proof of semantic security. It encrypts one bit at a time. Let $J_N$ be the set of units $y$ with Jacobi symbol $(y/N) = 1$ (@def:rcp-jacobi), and let $QR_N$ be the set of square units. A square has symbol 1, so $QR_N \subseteq J_N$. In the coordinates $(y \bmod p, y \bmod q)$, the set $J_N$ holds the units whose Legendre symbols are $(1, 1)$ or $(-1, -1)$, and $QR_N$ is the first kind. So exactly half of $J_N$ is in $QR_N$.

::: definition def:rsac-goldwasser-micali (The Goldwasser-Micali cryptosystem)
The **Goldwasser-Micali cryptosystem** encrypts bits.

- Gen: take $N = pq$ from a key generator for RSA moduli, and draw $z$ uniformly from $J_N \setminus QR_N$, by drawing units until both Legendre symbols are $-1$. Output $pk = (N, z)$ and $sk = (p, q)$.
- Enc: for a bit $b$, draw a unit $x$ uniformly and output $c = z^b x^2 \bmod N$.
- Dec: output $0$ if $c^{(p-1)/2} \equiv 1 \pmod p$, and $1$ otherwise.
:::

Decryption is correct by Euler's criterion (@thm:qres-euler-criterion): $x^2$ is a square modulo $p$ and $z$ is not, so $c$ is a square modulo $p$ exactly when $b = 0$.

The Jacobi symbol does not help an adversary, since every ciphertext is in $J_N$, and the symbol is easy to compute (@alg:rcp-jacobi). The question is whether an element of $J_N$ is a square. In the **quadratic residuosity assumption** the challenger takes $N$ from the key generator and a bit $\beta$. It gives the distinguisher $\mathcal{D}$ the pair $(N, y)$ with $y$ uniform in $QR_N$ if $\beta = 0$ and uniform in $J_N \setminus QR_N$ if $\beta = 1$. Then $\mathcal{D}$ outputs a bit $\beta'$, and $\mathrm{Adv}_{QR}(\mathcal{D}) = |\Pr[\beta' = \beta] - 1/2|$ as in @def:secd-advantage. The assumption is that this advantage is negligible for every efficient $\mathcal{D}$. Factoring $N$ breaks it, by Euler's criterion modulo $p$.

::: theorem thm:rsac-goldwasser-micali (The Goldwasser-Micali scheme is CPA-secure)
For each adversary $\mathcal{A}$ against the Goldwasser-Micali scheme in the game with chosen plaintexts and one challenge, there is a distinguisher $\mathcal{D}$ with about the same running time and
$$ \mathrm{Adv}_{QR}(\mathcal{D}) = \tfrac12 \mathrm{Adv}(\mathcal{A}) . $$ {#eq:rsac-gm-bound}
So under the quadratic residuosity assumption the scheme is CPA-secure, and by @prop:rsac-one-message it stays so for many challenges.
:::

::: proof
The messages are bits. If $\mathcal{A}$ chooses $m_0 = m_1$, its view does not depend on the bit $b$, and it wins with probability exactly $1/2$. The distinguisher $\mathcal{D}$ gets $(N, y)$. It gives $\mathcal{A}$ the public key $(N, y)$, gets $m_0$ and $m_1$, draws a bit $b$ and a unit $x$, and sends $c = y^{m_b} x^2 \bmod N$. When $\mathcal{A}$ outputs $b'$, $\mathcal{D}$ outputs $\beta' = 1$ if $b' = b$ and $\beta' = 0$ otherwise.

If $\beta = 1$, then $y$ is uniform in $J_N \setminus QR_N$, so the key and the ciphertext have the distributions of the real game, and $\Pr[\beta' = 1 \mid \beta = 1] = \Pr[\mathcal{A} \text{ wins}] = \tfrac12 \pm \mathrm{Adv}(\mathcal{A})$. If $\beta = 0$, then $y$ is a square. Since $x^2$ is uniform in $QR_N$ and $QR_N$ is a group, $c = y^{m_b} x^2$ is uniform in $QR_N$ for each value of $b$. So $c$ and the key say nothing about $b$, and $\Pr[\beta' = 1 \mid \beta = 0] = 1/2$. By @prop:secd-two-forms, $\mathrm{Adv}_{QR}(\mathcal{D}) = \tfrac12 |\Pr[\beta' = 1 \mid \beta = 1] - \Pr[\beta' = 1 \mid \beta = 0]| = \tfrac12 \mathrm{Adv}(\mathcal{A})$.
:::

::: example ex:rsac-gm (One bit under the running modulus)
Take $N = 1032247 = 1019 \cdot 1013$. Since $1019 \equiv 3$ and $1013 \equiv 5 \pmod 8$, the number 2 is a nonsquare modulo both primes, so $z = 2$ lies in $J_N \setminus QR_N$. With $x = 1000$, the bit $0$ becomes $c = 1000000$ and the bit $1$ becomes $c = 2 \cdot 10^6 \bmod N = 967753$. The owner computes $967753^{509} \bmod 1019 = 1018 = -1$ and decrypts it to $1$.
:::

The price of the proof is size: each bit costs a whole element modulo $N$, thousands of bits for one. The scheme also has a useful algebra: the product of two ciphertexts encrypts the sum of the bits modulo 2 (@exr:rsac-gm-xor). The same pattern, a scheme whose security rests on a decision problem, returns in Chapter 6 with a scheme of practical size.

::: pitfall pit:rsac-rabin-cca (A proof under one attack is not a proof under all)
@thm:rsac-rabin shows that recovering $m$ from $c = m^2$ is as hard as factoring. It says nothing about an adversary with a decryption oracle, and the reduction itself is the attack in that game. A scheme from squares needs a padding with a proof under chosen ciphertexts too.
:::

::: check chk:rsac-rabin
1. Modulo $21$, which units square to $4$, and which pair of them gives the factor 3 through a gcd?
2. In @ex:rsac-rabin, why is $1048565$ a root of $944809$ without any computation modulo $p$ and $q$?
3. In the Goldwasser-Micali scheme with $N = 1032247$ and $z = 2$, is $c = 1000000 \cdot 967753 \bmod N$ an encryption of 0 or of 1?
:::
