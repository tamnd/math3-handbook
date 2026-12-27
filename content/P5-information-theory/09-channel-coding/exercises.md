---
title: Exercises
---

::: exercise exr:ccth-small-table {level=1}
Let $p(0, 0) = \frac12$, $p(0, 1) = p(1, 1) = \frac14$ and $p(1, 0) = 0$. Take $n = 2$ and $\varepsilon = 0.4$.

1. Find all pairs of words in $A_\varepsilon^2$.
2. Which probability does this set have for the true pair, and which for two independent words with the same marginals?
3. Compare with the bounds of @thm:ccth-joint-aep.
:::

::: exercise exr:ccth-table-size {level=1}
A random code with the rate $\frac12$ and words of $n$ bits is stored as a table. A decoder reads a billion rows in one second.

1. Let $n = 60$. How many gigabytes does the table need, and how long does the decoder read?
2. Answer the same for $n = 128$, with years in place of seconds.
3. How many bits does a generator matrix with $k = 64$ and $n = 128$ need?
:::

::: exercise exr:ccth-polar-four {level=1}
Let $\alpha = 0.3$.

1. Compute the four numbers $Z_2(i)$ and check their mean.
2. Choose the two best places. Find the codeword for the bits $u_3$ and $u_4$, and the exact error of the code. Compare it with the bound of @prop:ccth-polar-code.
:::

::: exercise exr:ccth-bsc-rate {level=1}
Take the binary symmetric channel with the noise 0.2.

1. Which of the rates $\frac15$, $\frac14$ and $\frac3{10}$ are achievable?
2. You want to send 1000 bits with 3000 uses. What does the weak converse say?
3. Send each bit three times, and let the majority decide. This makes a new channel with less noise, and each of its uses costs three old ones. Which rates for each old use can codes for the new channel reach?
:::

::: exercise exr:ccth-nearest-word {level=2}
Draw $M$ words of $n$ fair bits, all bits independent, for the binary symmetric channel with the noise $0 < p < \frac12$. The decoder takes the word with the smallest distance to the output. If several words are equally close, it chooses one of them, each with the same chance.

1. The noise flips $t$ bits. Let $a$ be the chance that a random word has the distance $t$ from the output, and $b$ the chance of a larger distance. Show that the decoder is right with the chance $\frac{(a + b)^M - b^M}{M a}$.
2. Compute the mean error for $n = 3$, $M = 2$ and $p = 0.1$.
3. Let $R < 1 - h(p)$ and $M = \lceil 2^{nR} \rceil$. Show with @cor:aepr-ball that the mean error goes to 0. This proves the coding theorem for this channel without typical sets.
:::

::: exercise exr:ccth-feinstein {level=2 source=polyanskiywu2025}
Let $W$ be a channel, $p$ a law on $\mathcal{X}$, $M \ge 1$, $\gamma > 0$ and
$$ \varepsilon = \mathbb{P}\big( i(X; Y) \le \log M + \gamma \big) + 2^{-\gamma} . $$
For $\varepsilon < 1$ we choose the words one after the other. For an input $x$ let $B_x$ be the set of the outputs $y$ with $i(x; y) > \log M + \gamma$. Let $x_1, \ldots, x_k$ be chosen, with disjoint sets $D_1, \ldots, D_k$. Take as $x_{k+1}$ any input with $W(D_{k+1} \mid x_{k+1}) \ge 1 - \varepsilon$, where $D_{k+1}$ is the set $B_{x_{k+1}}$ without $D_1, \ldots, D_k$.

1. Show that $q(B_x) \le \frac{2^{-\gamma}}M$ for each $x$.
2. Show that this procedure does not stop before it has $M$ words. So there is a code with a *maximal* error of at most $\varepsilon$.
3. Compare with @cor:ccth-simple. What do you gain?
:::

::: exercise exr:ccth-erasure-exponent {level=2}
Take the erasure channel with $0 < \alpha < 1$ and fair input bits.

1. Show that $E_0(\rho) = - \log \big( (1 - \alpha) \, 2^{-\rho} + \alpha \big)$.
2. Let $E(R) = \max_{0 \le \rho \le 1} (E_0(\rho) - \rho R)$. Show that the best $\rho$ is 1 exactly if $R \le \frac{1 - \alpha}{1 + \alpha}$.
3. Show that $E(R) = d(1 - R \,\Vert\, \alpha)$ for $\frac{1 - \alpha}{1 + \alpha} \le R < 1 - \alpha$. What does this say about the lost bits?
4. Let $\alpha = \frac12$. Compute $E(0.25)$ and $E(0.4)$. Which length is enough for $R = 0.4$ and an error of at most $10^{-6}$?
:::

::: exercise exr:ccth-two-words {level=2}
A code for the binary symmetric channel with the noise $0 < p < \frac12$ has only two words. They differ at $D$ places. Let $r = 2 \sqrt{p (1 - p)}$.

1. Show that the error of the best decoder is at most $r^D$.
2. Draw the two words from fair bits. Show that the mean of $r^D$ is $2^{-n E_0(1)}$ with @eq:ccth-e0-bsc.
3. Let $p = 0.1$. Compare the exponent of part 2 with the exponents of $r^D$ for $D = \frac n2$ and for $D = n$.
4. Most random pairs have $D \approx \frac n2$. Which distances decide the mean in part 2? What does this teach about random codes at rates near 0?
:::

::: exercise exr:ccth-one-type {level=2}
Let $W$ be a discrete memoryless channel.

1. Show that each $(n, M)$ code contains a code with at least $\frac M{(n + 1)^{|\mathcal{X}|}}$ messages whose codewords all have the same type, and that its maximal error is not larger.
2. The input alphabet has two letters, $n = 1000$ and $M = 2^{500}$. How many bits of $\log M$ are lost at most?
3. All codewords of an $(n, M)$ code with $M \ge 2$ have the type $P$, and its average error is $e < 1$. Show that $\log M \le \frac{n I(P, W) + 1}{1 - e}$.
:::

::: exercise exr:ccth-linear-distance {level=2}
Let $G$ be a matrix of independent fair bits with $k$ rows and $n$ columns, and $0 < a < \frac12$.

1. Show that with a chance of at least $1 - 2^{k - n (1 - h(a))}$ each word $uG$ with $u \ne 0$ has more than $an$ ones.
2. Let $k = \lceil nR \rceil$. For which $a$ does this bound go to 1? Compute the upper limit of these $a$ for $R = \frac12$ and $R = \frac14$.
3. Show with @thm:ms-packing-bound that for large $n$ no code with the rate $R$ has a smallest distance of $an$ or more, if $a < 1$ and $h(\frac a2) > 1 - R$. Compare with part 2.
4. A code of the rate $\frac12$ has the smallest distance $0.11 n$. How many flips can it correct for sure? Which noise can a good code of this rate stand, by @thm:ccth-linear?
:::

::: exercise exr:ccth-kappa {level=2}
A source with letters in $\mathcal{V}$, $|\mathcal{V}| \ge 2$, may use the channel $\kappa$ times for each letter, where $\kappa > 0$ is a real number. So $n$ letters get $\lfloor \kappa n \rfloor$ uses.

1. Let $H$ be as in part 1 of @thm:ccth-separation, and $H < \kappa C$. Show that the word error can go to 0.
2. Let the source be stationary with $\overline H > \kappa C$. Find a lower bound for the word error.
3. The source has independent letters with the law $(\frac12, \frac14, \frac18, \frac18)$, and the channel is the binary symmetric one with the noise 0.1. Which $\kappa$ are enough?
:::

::: exercise exr:ccth-exact-match {level=2}
A source gives fair bits. The binary symmetric channel with the noise $0 < p < \frac12$ is used once for each bit. The bit error is the mean share of wrong bits.

1. Send each bit as it is. Find the bit error and the word error for $n$ bits.
2. Show that no source-channel code of any length has a smaller bit error.
3. A plan sends only the first of every three bits, but three times. The receiver guesses the other two. Find its bit error for $p = 0.1$, and compare.
:::

::: exercise exr:ccth-own-inverse {level=2}
Number the places from 0 to $N - 1$ and write them in the base 2 with $n$ digits. For $x = T_n(u)$ let $i_1, \ldots, i_n$ be the digits of a place $i$ of $x$ and $j_1, \ldots, j_n$ the digits of a place $j$ of $u$, with the highest digit first.

1. Write $T_1$ and $T_2$ as sums, and check that $T_2(T_2(u)) = u$.
2. Show that $x_i$ is the sum modulo 2 of the $u_j$ with $i_1 \le j_n$, $i_2 \le j_{n-1}$, ..., $i_n \le j_1$.
3. Show that $T_n(T_n(u)) = u$ for each $n$ and each word $u$.
:::

::: exercise exr:ccth-concave-exponent {level=3 source=gallager1965}
Let $p$ be a law on $\mathcal{X}$ and $W$ a channel. We show that $\rho \mapsto E_0(\rho, p)$ is concave on $[0, 1]$.

1. Let $a_i, b_i \ge 0$ be finitely many numbers and $0 < \lambda < 1$. Show that $\sum_i a_i^\lambda b_i^{1 - \lambda} \le (\sum_i a_i)^\lambda (\sum_i b_i)^{1 - \lambda}$.
2. Let $\rho = \lambda \rho_1 + (1 - \lambda) \rho_2$ and $\theta = \frac{\lambda (1 + \rho_1)}{1 + \rho}$. Show that $\frac1{1 + \rho} = \frac\theta{1 + \rho_1} + \frac{1 - \theta}{1 + \rho_2}$.
3. Let $A_y(\rho) = \sum_x p(x) W(y \mid x)^{1/(1 + \rho)}$. Show that $A_y(\rho)^{1 + \rho} \le A_y(\rho_1)^{\lambda (1 + \rho_1)} A_y(\rho_2)^{(1 - \lambda)(1 + \rho_2)}$, and prove the claim.
4. Conclude that $E_0(\rho, p) \le \rho I(p, W)$. For which rates is Gallager's bound with this $p$ of no use?
:::

::: exercise exr:ccth-compound {level=3}
Two channels $W_1$ and $W_2$ have the same alphabets. Nature chooses one of them before the first use and keeps it. Neither the sender nor the receiver knows which one. A rate $R$ is achievable if there are $(n, M_n)$ codes with $M_n \ge 2^{nR}$ whose maximal errors go to 0 for *both* channels. Let
$$ C^* = \max_p \min\big( I(p, W_1), \, I(p, W_2) \big) . $$

1. Show that no rate $R > C^*$ is achievable.
2. Show that each rate $R < C^*$ is achievable. (Let a word fit the output if it passes the test of @thm:ccth-one-shot for at least one of the two channels.)
3. In $W_1$ the letter 0 always arrives, and 1 arrives as 0 or 1 with the chance $\frac12$ each. In $W_2$ the roles of 0 and 1 are exchanged. Find $C^*$ and compare with the two capacities.
:::

::: exercise exr:ccth-polar-gap {level=4 source=hassani2014}
How fast can the codes of @sec:ccth-polar come close to the capacity? Let $0 < \alpha < 1$, let $N = 2^n$, and let $Z_n$ be the random number in the proof of @thm:ccth-polar-bec. Let $S$ be a set of $K = RN$ places with $\sum_{i \in S} Z_n(i) \le \delta$. The *gap* is $1 - \alpha - R$.

1. Let $f(z) = \sqrt{z (1 - z)}$. Show that one step multiplies $f$ on average by at least $\frac1{\sqrt2}$, and that $\mathbb{E} f(Z_n) \ge \sqrt{\frac{\alpha (1 - \alpha)}N}$.
2. Show that $N (1 - \alpha - R) = \sum_{i \notin S} (1 - Z_n(i)) - \sum_{i \in S} Z_n(i)$. Conclude that the gap is at least $\frac{\alpha (1 - \alpha) - 2 \delta}N$.
3. Now use $\varphi(z) = z (1 - z)$ in place of $f$. Show that one step multiplies $\varphi$ on average by $1 - \varphi(z)$, and that
$$ 1 - \alpha - R \ge \alpha (1 - \alpha) \, N^{-0.416} - \frac{2 \delta}N . $$
4. Compare with the gap of the codes from @cor:ccth-dispersion. In what sense do you now have a limit for polar codes, and in what sense not?
:::

::: exercise exr:ccth-polar-program {level=2 compute=true}
Let $\alpha = \frac12$ and $N = 1024$.

1. Write a program that sorts the numbers $Z_{10}(i)$ and finds the $K$ best places. Compute the sum of their $Z$ for $K = 300$, 350 and 400.
2. Simulate the code with $K = 300$. Which share of the blocks fails? Name your generator, its seed and the number of blocks. (Only the pattern of the lost places matters. A machine word can hold 64 patterns: the two steps are then the operations "or" and "and".)
3. Do the same for $K = 350$ and $K = 400$. When is the sum of the $Z$ a good estimate of the error?
:::

::: exercise exr:ccth-lean-step {level=2 lean=true}
Step 2 of the proof of @thm:ccth-polar-bec needs an inequality for real numbers. Prove it in Lean without the word "concave":

```lean
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic

theorem polar_step (z : ℝ) (h0 : 0 ≤ z) (h1 : z ≤ 1) :
    √(z + z ^ 2) + √((1 - z) + (1 - z) ^ 2) ≤ √3 := by
  sorry
```

Which number replaces $\sqrt3$ if you only use that $(s + t)^2 \le 2 (s^2 + t^2)$?
:::

## Talk about it

- **Teach a classmate.** Make 8 random words of 10 bits with 80 coin tosses, and write them on a sheet. Let your classmate choose one of them and flip one or two bits in secret. Find the word, and explain why a random list works better than you would expect.
- **Discuss.** The proof of Shannon shows that nearly every table is good, and still it took decades to find good codes that a machine can decode. What is the difference between "most codes are good" and "I can write down a good code"? Do you know other places in mathematics where this happens?
- **Project.** Take a text file. Compress it with a program for ZIP files, and flip one random bit of the compressed file. Then flip one random bit of the original file. Which file can you still read? Explain what this says about the order of the two encoders in @fig:ccth-separation, and add a Hamming code (@ex:ccth-hamming) to repair the damage.
