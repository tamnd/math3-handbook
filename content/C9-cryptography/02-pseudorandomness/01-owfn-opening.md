---
title: Randomness that is good enough
---

## Randomness that is good enough {#sec:owfn-opening}

The one-time pad needs a key as long as the message. Can a short random key replace a long one? The idea is old: feed the short key into a program that produces many bits, and use these bits as the pad. The question is which programs are good enough.

A shift register is the cheapest such program. Take the register of $x^4 + x + 1$ of @def:ffld-lfsr. The bits that leave it satisfy $z_{k+4} = z_k + z_{k+1}$ modulo 2. From the start $0001$ it gives
$$ 000100110101111\ 000100110101111 \ldots $$
A period has 15 bits. It holds 8 ones and 7 zeros, and each nonzero word of 4 bits occurs one time in it. The generator RANDU (@alg:randu) passes simple counts too. From the seed 1, there are 49673 numbers below $1/2$ among the first 100000, and each of ten equal bins gets between 9790 and 10136 of them.

An adversary does not count. It knows the design of the register, but not the taps, the cells that enter the sum. It writes $z_{k+4} = c_0 z_k + c_1 z_{k+1} + c_2 z_{k+2} + c_3 z_{k+3}$ with four unknown bits $c_i$. Eight output bits give four equations, as @fig:owfn-lfsr shows.

::: figure fig:owfn-lfsr {fig=c9-owfn-lfsr width=1.0}
(a) A shift register of length 4. The first two cells are added modulo 2, and the sum enters at the right. (b) The first eight bits $00010011$ give one equation in each row. The unknowns are $c_0, \ldots, c_3$, and the shaded bit is the right side.
:::

::: example ex:owfn-register (A register of length 4 from 8 bits)
The bits $00010011$ give the equations $c_3 = 0$, $c_2 = 0$, $c_1 = 1$ and $c_0 + c_3 = 1$. So $c = (1, 1, 0, 0)$, and the adversary knows the taps. It predicts $z_8 = z_4 + z_5 = 0$, $z_9 = z_5 + z_6 = 1$, $z_{10} = z_6 + z_7 = 0$, and so on without an error.
:::

::: proposition prop:owfn-linear-fails (Linear generators are predictable)
Let $F$ be a field, and let $z_0, z_1, \ldots$ in $F$ and $c = (c_0, \ldots, c_{n-1}) \in F^n$ satisfy
$$ z_{k+n} = c_0 z_k + c_1 z_{k+1} + \cdots + c_{n-1} z_{k+n-1} \quad \text{for all } k \ge 0 . $$ {#eq:owfn-recurrence}

1. Let $c' \in F^n$ satisfy the $n$ equations of @eq:owfn-recurrence with $k = 0, \ldots, n - 1$. Then $c'$ satisfies them for all $k$. So the first $2n$ terms determine all later terms.
2. Let $F = \mathbb{F}_2$ and $t \ge 1$. One distinguisher reads $2n + t$ bits and tells each sequence with @eq:owfn-recurrence, whatever $c$ and the start are, from uniform bits with advantage at least $1 - 2^{-t}$.
3. One distinguisher reads three states of RANDU in a row, and tells them from three independent uniform elements of $\{0, \ldots, 2^{31} - 1\}$ with advantage $1 - 2^{-31}$.
:::

::: proof
1. Let $v_k = (z_k, \ldots, z_{k+n-1})$. By @eq:owfn-recurrence there is one matrix $M$ with $v_{k+1} = M v_k$ for all $k$. By the theorem of Cayley and Hamilton (@thm:minp-cayley-hamilton), $M^n$ is a linear combination of $I, M, \ldots, M^{n-1}$. So by induction each $v_k = M^k v_0$ is a linear combination of $v_0, \ldots, v_{n-1}$. Put $d = c' - c$. For $k < n$ both $c$ and $c'$ give the value $z_{k+n}$, so $d \cdot v_k = 0$. Then $d \cdot v_k = 0$ for all $k$, and $c'$ predicts $z_{k+n}$ for all $k$.
2. The distinguisher solves the $n$ equations for the first $2n$ bits by elimination. If there is no solution, it returns 0. Otherwise it takes one solution, computes the next $t$ bits with it, and returns 1 if all of them agree with the bits that it reads. On a sequence with @eq:owfn-recurrence it returns 1 always, by part 1. On uniform bits the last $t$ bits are independent of the first $2n$, and at most one word of $t$ bits passes. So it returns 1 with probability at most $2^{-t}$.
3. The multiplier of RANDU is $a = 65539 = 2^{16} + 3$, and $a^2 = 2^{32} + 6 \cdot 2^{16} + 9 \equiv 6a - 9 \pmod{2^{31}}$. So three states satisfy $x_{k+2} \equiv 6x_{k+1} - 9x_k \pmod{2^{31}}$. The distinguisher returns 1 if this holds. For independent uniform numbers it holds with probability $2^{-31}$.
:::

The register of @def:ffld-lfsr with the feedback polynomial $f = x^n + c_{n-1}x^{n-1} + \cdots + c_0$ satisfies @eq:owfn-recurrence. Its state after $k$ steps is $x^k s$ modulo $f$, the output is a linear function of the state, and $x^n \equiv c_{n-1}x^{n-1} + \cdots + c_0$. A long period does not help it. A register of 128 cells can have the period $2^{128} - 1$ (@prop:ffld-lfsr-period), and 256 bits of its output give away all the rest.

So a finite list of tests is the wrong demand. We ask that no efficient test succeeds.

::: definition def:owfn-prg (Secure pseudorandom generator)
Let $\ell$ be a polynomial with $\ell(\lambda) > \lambda$ for all $\lambda \ge 1$. Let $G$ be a deterministic polynomial-time algorithm that sends each word $s$ of $\lambda$ bits, the seed, to a word $G(s)$ of $\ell(\lambda)$ bits. The adversary is a distinguisher $\mathcal{D}$. It knows the algorithm $G$. It sees $1^\lambda$ and one word $w$ of $\ell(\lambda)$ bits, and it returns a bit. Its advantage against $G$ is
$$ \mathrm{Adv}(\mathcal{D}) = \bigl\lvert \Pr[\mathcal{D}(1^\lambda, G(s)) = 1] - \Pr[\mathcal{D}(1^\lambda, u) = 1] \bigr\rvert , $$ {#eq:owfn-prg}
with $s \leftarrow \{0, 1\}^\lambda$ and $u \leftarrow \{0, 1\}^{\ell(\lambda)}$. $G$ is a **secure pseudorandom generator** if $\mathrm{Adv}(\mathcal{D})$ is negligible for each efficient $\mathcal{D}$. The function $\ell$ is its stretch.
:::

In the words of @def:secd-indistinguishable, the output $G(s)$ and a uniform word are computationally indistinguishable. The generator of @def:pseudorandom-generator is another notion. It is a step and an output on a finite set of states, its quality is measured by fixed tests, and no adversary occurs in its definition. RANDU is a generator in that sense, and it is not a secure one.

The two laws in @eq:owfn-prg are far apart. $G$ has at most $2^\lambda$ values among $2^{\ell(\lambda)}$ words. With $B$ the set of these values, @prop:secd-tv-optimal gives
$$ \Delta(G(s), u) \ge 1 - 2^{\lambda - \ell(\lambda)} \ge \tfrac12 . $$ {#eq:owfn-far}
So a secure generator is an example for the converse of rule 3 in @prop:secd-indist-equivalence: two families that no efficient distinguisher separates, at a distance of at least $1/2$. A distinguisher without a time bound tries all seeds and wins.

Does a secure generator exist? Nobody knows. The question whether $w = G(s)$ has a solution $s$ is in NP, with the seed as the certificate. If $\mathrm{P} = \mathrm{NP}$, it is answered in polynomial time, and by @eq:owfn-far the answer is a distinguisher with advantage at least $1/2$. So a proof that some $G$ is secure would prove $\mathrm{P} \ne \mathrm{NP}$. We need an assumption, and the next section gives the weakest one that is useful.

::: check chk:owfn-opening
1. A register of length 3 gives the bits $001011$. Find its coefficients and the next two bits.
2. $G$ has the stretch $\ell(\lambda) = \lambda + 10$. How far is $G(s)$ from uniform, at least?
3. Somebody tests a generator with one hundred statistical tests, and it passes all of them. Which part of @def:owfn-prg is still open?
:::
