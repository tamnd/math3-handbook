---
title: Exercises
---

::: exercise exr:owfn-taps {level=1}
A shift register of length 4 gives the bits $10001111$, and its bits satisfy @eq:owfn-recurrence with $n = 4$ over $\mathbb{F}_2$. Find $c_0, c_1, c_2, c_3$ as in @ex:owfn-register, and predict the next four bits. What is the period of the sequence?
:::

::: exercise exr:owfn-integer-square {level=1}
Read a word $x$ of $\lambda$ bits as a number $0 \le x < 2^\lambda$, and let $f(x)$ be the binary form of the integer $x^2$, with no modulus. Give an inverter that always wins and needs at most $\lambda$ squarings of numbers below $2^\lambda$. Why does this inverter fail for $x \mapsto x^2 \bmod N$?
:::

::: exercise exr:owfn-feistel-numbers {level=1}
Take blocks of 8 bits, written as two numbers from 0 to 15, with the round functions $g_1(r) = 3r + 1$ and $g_2(r) = r^2 + 5$ modulo 16, applied in this order. Encrypt the block $(6, 11)$ with two rounds, and decrypt the result with @eq:owfn-feistel-inverse. Is $g_2$ a bijection of $\{0, \ldots, 15\}$?
:::

::: exercise exr:owfn-feistel {level=2}
Prove @prop:owfn-feistel. Then show that the inverse of the network $\Phi_{f_r} \circ \cdots \circ \Phi_{f_1}$ is $\tau\, \Phi_{f_1} \circ \cdots \circ \Phi_{f_r}\, \tau$: the same circuit with the round functions in the opposite order, between two exchanges.
:::

::: exercise exr:owfn-two-rounds {level=2}
Prove @prop:owfn-two-rounds. For part 2 ask the two queries $(L, R)$ and $(L', R)$ with $L \ne L'$. Count exactly how often your test passes for a uniform permutation.
:::

::: exercise exr:owfn-switching {level=2}
Prove @lem:owfn-switching. Answer each query by a uniform word $y$. In the world of the permutation, draw a new uniform word among the unused values when $y$ was already an answer. Use @lem:secd-difference, and explain why you may assume that all queries are different.
:::

::: exercise exr:owfn-copy-bit {level=2}
Let $G$ be a secure pseudorandom generator with the stretch $\ell$, and let $G'(s) = G(s) \,\|\, w_1$, where $w_1$ is the first bit of $w = G(s)$. Give a distinguisher against $G'$ with advantage $\frac12$. Show more generally that $G(s) \,\|\, \beta(G(s))$ is not secure for any bit $\beta(w)$ that is computed from $w$ in polynomial time.
:::

::: exercise exr:owfn-generator-one-way {level=2}
Let $G$ be a secure pseudorandom generator with the stretch $2\lambda$. Show that $G$, as a function from $\lambda$ bits to $2\lambda$ bits, is a one-way function. In exact form: an inverter $\mathcal{A}$ gives a distinguisher $\mathcal{D}$ with $\mathrm{Adv}(\mathcal{D}) \ge \Pr[\mathcal{A} \text{ wins}] - 2^{-\lambda}$.
:::

::: exercise exr:owfn-prefix {level=2}
Let $G = G_0 \,\|\, G_1$ double its input, and let $F$ be defined by @alg:owfn-ggm on all words $x$ with $1 \le \lvert x \rvert \le n$.

1. Give an adversary with two queries whose advantage is at least $1 - 2^{-\lambda}$.
2. Where does the proof of @thm:owfn-ggm break for this $F$?
3. Let $e(x) = x\,1\,0^{n - 1 - \lvert x \rvert}$ for $\lvert x \rvert \le n - 1$. Show that $e$ is injective, and that $x \mapsto F_k(e(x))$, with $F$ on words of exactly $n$ bits, is pseudorandom on all words of fewer than $n$ bits.
:::

::: exercise exr:owfn-affine {level=2}
Let each round function be affine over $\mathbb{F}_2$: $f_i(R) = M_i R \oplus c_i$, with a matrix $M_i$ of $n \times n$ bits and a word $c_i$.

1. Show that every Feistel network with such rounds, of any number of rounds, satisfies $P(x \oplus y) = P(x) \oplus P(y) \oplus P(0)$ for all blocks $x$ and $y$.
2. Give an adversary with four queries and advantage $1 - 1/(2^{2n} - 3)$ against all these networks.
3. Why does this not contradict @thm:owfn-luby-rackoff?
:::

::: exercise exr:owfn-stretch {level=3}
Prove @prop:owfn-stretch with the hybrids that the text describes after it. Check that $\mathcal{B}$ runs $G$ at most $\ell - 1$ times, and that its advantage is exactly $\mathrm{Adv}(\mathcal{D})/\ell$.
:::

::: exercise exr:owfn-first-bit {level=3}
Let $h$ and $g$ be one-way functions.

1. Show that $f(x_1, x_2) = (x_1, h(x_2))$ of @pit:owfn-hides is one-way, and that the first bit of its input is not hard-core.
2. On inputs $(x, a)$ with $x \in \{0, 1\}^n$ and $a \in \{1, \ldots, n\}$, drawn uniformly, let $f(x, a) = (g(x), a, x_a)$. Show that $f$ is one-way, and that for each $i$ an adversary guesses $x_i$ from $f(x, a)$ with advantage $1/(2n)$.
:::

::: exercise exr:owfn-inner-loop {level=3}
Fix $x \in \{0, 1\}^n$, and let an oracle answer $\langle x, r \rangle$ correctly for at least 90 percent of the words $r$.

1. For a uniform $r$, show that the xor of the answers to $r$ and to $r \oplus e_i$ is $x_i$ with probability at least $0.8$.
2. For each $i$, take $k$ independent words $r$ and a majority vote of the $k$ xors. Use @thm:secd-amplify to find a $k$ for which all $n$ bits are right with probability at least $0.9$. Compute $k$ and the number of questions for $n = 128$.
3. Why does the same loop fail for an oracle that is right for only $\frac12 + \varepsilon$ of the words, with $\varepsilon \le \frac14$?
:::

::: exercise exr:owfn-three-rounds {level=3}
Let $E$ be a Feistel network with three rounds on blocks of $2n$ bits, with any round functions.

1. Ask $(L_1, R)$ and $(L_2, R)$ with $L_1 \ne L_2$, with the answers $(Y_1, Z_1)$ and $(Y_2, Z_2)$. Then ask the inverse query $(Y_2, Z_2 \oplus L_1 \oplus L_2)$. Show that the right half of its answer is $R \oplus Y_1 \oplus Y_2$.
2. Show that a uniform permutation passes this test with probability at most $3 \cdot 2^{-n}$. So three rounds are not a strong pseudorandom permutation.
3. With four rounds the answer is $(Z, Y \oplus f_4(Z))$. Explain why the attack fails there.
:::

::: exercise exr:owfn-discrete-log {level=4 source=blummicali1984}
Let $p$ be an odd prime with a primitive root $g$, and write each unit as $y = g^x$ with $0 \le x \le p - 2$. Let $h(x) = 1$ if $x \ge (p - 1)/2$ and $h(x) = 0$ otherwise. Blum and Micali proved that $h$ is a hard-core bit of $x \mapsto g^x \bmod p$ if the discrete logarithm is hard [@blummicali1984].

1. Show that the last bit of $x$ is easy to find from $y$, with @thm:qres-euler-criterion.
2. Let $y = g^{2t}$ with $0 \le t < (p - 1)/2$. Show that the two square roots of $y$ are $g^t$ and $g^{t + (p - 1)/2}$, and that $h$ tells them apart.
3. Let an oracle compute $h(x)$ from $y$ without error. Find all of $x$ with about $\log_2 p$ questions, square roots by @alg:qres-sqrt and part 1.
4. Let the oracle be right only for $\frac12 + \varepsilon$ of the units. Explain why the questions $y g^{c}$ for random $c$ help, and which difficulty remains.
:::

::: exercise exr:owfn-weak-strong {level=4 source=goldreich2001}
Prove @prop:owfn-weak-strong, as in [@goldreich2001, Section 2.3]. Let $\mathcal{A}$ invert $g$ with probability $\delta \ge 1/q(\lambda)$ for infinitely many $\lambda$. Call $x$ good if, for some place $i$, the tuple with $f(x)$ at place $i$ and $f$ of uniform words elsewhere is inverted with probability at least $1/(2t\,q(\lambda))$.

1. Give an inverter for $f$ that succeeds on each good $x$ with probability at least $1 - e^{-\lambda}$.
2. Show that the good words have probability at least $1 - 1/(2p(\lambda))$ for these $\lambda$, when $\lambda$ is large. Bound $\Pr[\mathcal{A} \text{ wins}]$ by the cases that some $x_i$ is bad and that all are good.
3. Conclude that $g$ is one-way.
:::

::: exercise exr:owfn-compute {level=2 compute=true}
The functions `BBS`, `StatePeriod` and `BitPeriod` of the package `prng` compute the generator of @alg:owfn-bbs and its periods. Take $N = 1050589$.

1. Find the period of the states and of the bits for the seed 2024, and count the ones in one period.
2. Run `StatePeriod` for each seed from 2 to 1000. Which periods occur, and how often?
3. Explain the periods with the orders of @ex:owfn-bbs. Why does no seed give a period above 25908?
:::

::: exercise exr:owfn-lean {level=2 lean=true}
Write a half block as a function `Fin n → Bool` and the xor as `xor` for each place. The round of @eq:owfn-feistel is the exchange of the two halves after the map $(L, R) \mapsto (L \oplus f(R), R)$. Prove in Lean that this map is an involution, and that the round is a bijection. Mathlib has `Bool.xor_self`, `Function.Involutive.bijective` and `Prod.swap_bijective`.

```lean
example {n : ℕ} (f : (Fin n → Bool) → (Fin n → Bool)) :
    Function.Involutive (fun p : (Fin n → Bool) × (Fin n → Bool) =>
      ((fun i => xor (p.1 i) (f p.2 i)), p.2)) := by
  sorry

example {n : ℕ} (f : (Fin n → Bool) → (Fin n → Bool)) :
    Function.Bijective (fun p : (Fin n → Bool) × (Fin n → Bool) =>
      (p.2, (fun i => xor (p.1 i) (f p.2 i)))) := by
  sorry
```
:::
