---
title: Exercises
---

::: exercise exr:chan-distances-five {level=1}
Let $C = \{10110, 01101, 11000, 00011\}$. Compute the six distances, the weights, $d(C)$, the rate and the relative distance. How many errors does $C$ correct? Show that the count of @ex:chan-no-six does not rule out a $(5, 5, 3)$ code, although the search of `MaxCode` finds none.
:::

::: exercise exr:chan-ball-small {level=1}
List the 8 words of $B(0000000, 1)$ in $\{0, 1\}^7$ and the 9 words of $B(0000, 1)$ in $\{0, 1, 2\}^4$. Check $V_2(7, 1) = 8$, $V_3(4, 1) = 9$ and $V_2(10, 2) = 56$ with @eq:chan-ball-volume. Show that $2^4 \cdot V_2(7, 1) = 2^7$ and $3^2 \cdot V_3(4, 1) = 3^4$.
:::

::: exercise exr:chan-six {level=1}
A code has minimum distance 6. How many errors does it detect, and how many does nearest codeword decoding correct? The decoder returns the codeword within distance 2 of $y$ if there is one, and reports an error otherwise. Show that it corrects up to 2 errors and reports every pattern of 3 errors.
:::

::: exercise exr:chan-entropy-values {level=1}
Compute $h(0.01)$, $h(0.1)$ and $h(0.25)$ to three digits, and the numbers $1 - h(p)$ for $p = 0.01$ and $0.1$. Prove that $h(x) = h(1 - x)$. Find $p < 1/2$ with $1 - h(p) = 1/2$, to two digits.
:::

::: exercise exr:chan-metric-equality {level=2}
Let $x, y, z \in A^n$ for any alphabet $A$. Prove that $d(x, z) = d(x, y) + d(y, z)$ exactly when $y_i \in \{x_i, z_i\}$ for every $i$. Deduce that exactly $2^{d(x, z)}$ words $y$ give equality. For $A = \{0, 1\}$, explain this count with shortest paths in the cube $Q_n$.
:::

::: exercise exr:chan-ml-qary {level=2}
The $q$-ary symmetric channel with error probability $p$ keeps each letter with probability $1 - p$ and replaces it by each of the other $q - 1$ letters with probability $p/(q - 1)$, independently. Find $\mathbb{P}(y \mid x)$ in terms of $d(x, y)$. Prove that maximum likelihood decoding is nearest codeword decoding when $0 < p < 1 - 1/q$. What does the channel do when $p = 1 - 1/q$?
:::

::: exercise exr:chan-correct-sharp {level=2}
Let $C$ be a code with minimum distance $d$, and let $c, c' \in C$ be codewords with $d(c, c') = d$. Show that $C$ does not detect $d$ errors. For $2t \ge d$, find $y$ with $d(y, c) \le t$ such that $c$ is not the only codeword nearest to $y$. So @thm:chan-correct-detect is sharp.
:::

::: exercise exr:chan-hamming-fail {level=2}
Compute the failure probability $1 - (1 - p)^7 - 7p(1 - p)^6$ of the Hamming code for $p = 0.01$ and $p = 0.001$. Show that it is $21 p^2 + O(p^3)$ as $p \to 0$, explain the number 21, and compare with $1 - (1 - p)^4$ for 4 bits without a code.
:::

::: exercise exr:chan-weight-parity {level=2}
For $x, y \in \mathbb{F}_2^n$, let $x \wedge y$ have a 1 exactly where both $x$ and $y$ have a 1. Prove that $\operatorname{wt}(x + y) = \operatorname{wt}(x) + \operatorname{wt}(y) - 2 \operatorname{wt}(x \wedge y)$. Deduce that a binary code with all weights even has all distances even. Add to each word of the Hamming code a bit that makes its weight even, and show that the result is an $(8, 16, 4)$ code.
:::

::: exercise exr:chan-repetition-bound {level=2}
For $p = 0.1$, compute the failure probability $P_5$ of the repetition code of length 5 and compare it with the bound of @prop:chan-repetition. With a computer, find the least odd $n$ with $P_n < 10^{-6}$. What is the rate of that code?
:::

::: exercise exr:chan-compute-bsc {level=2 compute=true}
With `Simulate` from `examples/D5/channel`, send $10^5$ random data words of 4 bits (seed 1) through the binary symmetric channel with $p = 0.05$, with the repetition code and with the Hamming code. Compare the failure counts with the formulas of @sec:chan-channel, in standard deviations. Repeat for $p = 0.01$ and $p = 0.2$. Is there a $p < 1/2$ at which the Hamming scheme fails less often?
:::

::: exercise exr:chan-lean-triangle {level=2 lean=true}
In Lean 4 with Mathlib, prove that the Hamming distance on `Fin n → ZMod 2` is symmetric and has the triangle inequality, with `hammingDist_comm` and `hammingDist_triangle`. Prove that it is the weight of the difference (`hammingDist_eq_hammingNorm`), and compute a distance between two words of length 5 by `decide`.
:::

::: exercise exr:chan-ball-entropy-limit {level=3}
Let $q \ge 2$ and $0 \le x \le 1 - 1/q$. Prove that
$$ \lim_{n \to \infty} \frac{1}{n} \log_q V_q(n, \lfloor xn \rfloor) = h_q(x) . $$
Show also that for $1 - 1/q < x \le 1$ the limit is 1.
:::

::: exercise exr:chan-shannon-bec {level=3}
Let $0 \le p < 1$ and $0 < R < 1 - p$. Prove the form of @thm:chan-shannon-bsc for the binary erasure channel with erasure probability $p$. For all large $n$, find a code of length $n$ with $2^{\lceil Rn \rceil}$ codewords that fails with probability below $\varepsilon$ for every codeword. Use the decoder that returns the only codeword that agrees with $y$ on the bits that arrived.
:::

::: exercise exr:chan-bec-linear {level=3}
Let $H$ be an $r \times n$ matrix over $\mathbb{F}_2$, and let $C$ be its null space, as for the Hamming code of A1. A codeword $c$ is sent through the binary erasure channel, and the positions of a set $E$ are erased. Show that the codewords that agree with $y$ off $E$ solve a linear system in the unknowns $c_i$, $i \in E$, with one solution exactly when the columns of $H$ in $E$ are linearly independent. For the Hamming code, show that every 2 erasures are corrected, find a set of 3 erasures that is not, and find one that is.
:::

::: exercise exr:chan-shannon-words {level=4 source=shannon1948}
Shannon [@shannon1948] states that a source of $H$ bits per second can be sent over a channel of capacity $C \ge H$ bits per second with an arbitrarily small frequency of errors. His example sends 1000 bits a second and gets 1 bit in 100 wrong.

1. Shannon finds that the channel loses 81 bits a second and carries 919. Get these numbers from $h$.
2. His frequency of errors is a mean over the messages. Show that a code with $2^{k+1}$ codewords and mean failure below $\varepsilon/2$ contains $2^k$ codewords that each fail with probability below $\varepsilon$. So the mean form and @thm:chan-shannon-bsc give the same rates.
3. Explain, with @thm:chan-shannon-bsc, how to send a source of 900 bits a second over this channel with a frequency of errors below $10^{-9}$, if long delays are allowed.
:::
