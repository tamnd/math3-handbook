---
title: Solutions
---

## Check yourself

::: answer chk:chan-opening
1. The groups $110$, $000$, $101$ and $111$ have the majorities 1, 0, 1 and 1, so the receiver returns $1011$.
2. $0000000$ and $1110000$ differ in three places, and $0000000$ and $1101001$ differ in four.
3. Add a fixed word $a$ to every word of the set. Two words $u + a$ and $v + a$ differ exactly where $u$ and $v$ differ. With $a$ equal to one word of the set, that word becomes $000000$, and the new set has the same size and the same distances.
:::

::: answer chk:chan-distance
1. $1101001 + 0101010 = 1000011$, of weight 3, and the two words differ at the positions 1, 6 and 7. So both numbers are 3, as @prop:chan-weight-distance says.
2. $00$, $10$, $20$, $01$ and $02$. The formula gives $1 + \binom{2}{1} \cdot 2 = 5$.
3. Take $n = 1$, $x = z = 0$ and $y = 1$. Then $D(x, z)$ is empty, and $D(x, y) \cup D(y, z) = \{1\}$.
:::

::: answer chk:chan-codes
1. $R = (\log_2 8)/6 = 1/2$, $d = 3$ and $\delta = 1/2$.
2. We need $2t + e \le 6$: $t = 1$ with $e \le 4$, $t = 2$ with $e \le 2$, and $t = 3$ with $e = 0$.
3. Let $c$ and $c'$ differ in four places. Change two of them in $c$ to the letters of $c'$. The word $y$ that results is at distance 2 from both, so two errors from $c$ give a word that is as near to $c'$ as to $c$.
:::

::: answer chk:chan-channel
1. $d(x, y) = 2$, so $\mathbb{P}(y \mid x) = 0.2^2 \cdot 0.8^3 = 0.02048$.
2. The word $10110$ has three 1s. For $p = 0.1$ the nearest codeword is $11111$, so the decoder returns 1. For $p = 0.9$ the likely codeword is the farthest one, $00000$, so it returns 0.
3. With two errors, $d(y, c) = 2$. The balls of radius 1 around the 16 codewords hold all 128 words, so $y$ lies within distance 1 of a codeword, and that codeword is not $c$. The decoder returns it.
:::

::: answer chk:chan-entropy
1. $h(1/4) = 0.811$ and $h_3(1/3) = \frac{1}{3} \log_3 2 + \frac{1}{3} \log_3 3 + \frac{2}{3} \log_3 \frac{3}{2} = 0.790$.
2. Here $x = 1/2$ and $h(1/2) = 1$, so the bounds are $16/5 = 3.2$ and $16$, and $V_2(4, 2) = 1 + 4 + 6 = 11$ lies between them.
3. It needs $x/((q - 1)(1 - x)) \le 1$, so that the powers of this number shrink as $i$ grows. Without it the bound fails: for $q = 2$ and $r = n$ the ball has $2^n$ words, but $2^{h(1) n} = 1$.
:::

::: answer chk:chan-shannon
1. $1 - h(0.05) = 0.714$. The rate $0.8$ is above it. By @prop:chan-shannon-converse the failure probability is at least $1 - 0.714/0.8 - 1/(0.8 n)$, which tends to $0.11$, so no.
2. The last step deletes up to half of the words. Starting with $2^{k+1}$ words leaves $2^k$, so the rate stays at least $R$.
3. It needs $r/n \le 1/2$ to apply @thm:chan-ball-entropy with $q = 2$ and to use that $h$ increases on $[0, 1/2]$, so that $h(r/n) \le h(p + \gamma)$.
:::

::: answer chk:chan-limits
1. The parity code at $(0.67, 0.67)$ and the repetition codes at $(1, 1/n)$ lie above the line $R = 1 - \delta$. The $(6, 8, 3)$ code and the Hamming code of length 7 lie on it. The Hamming code of length $2^r - 1$ has $R - (1 - \delta) = (3 - r)/n$, so for $r \ge 4$ it lies below.
2. $d \ge 2 \cdot 10 + 1 = 21$.
3. Its syndrome $Hr$ is the position of the error in base two. Computing it takes 21 products of bits, not a comparison with all 16 codewords.
:::

## Exercises

::: solution exr:chan-distances-five
Write $a = 10110$, $b = 01101$, $c = 11000$ and $e = 00011$. Then $d(a, b) = 4$, $d(a, c) = 3$, $d(a, e) = 3$, $d(b, c) = 3$, $d(b, e) = 3$ and $d(c, e) = 4$. The weights are 3, 3, 2 and 2. So $d(C) = 3$, $R = (\log_2 4)/5 = 0.4$ and $\delta = 0.6$, and $C$ corrects one error by @thm:chan-correct-detect. A $(5, 5, 3)$ code needs 5 disjoint balls of $V_2(5, 1) = 6$ words, that is, 30 of the 32 words, which the count allows. The search shows that the largest such code has 4 words, so the count is not always sharp.
:::

::: solution exr:chan-ball-small
$B(0000000, 1)$ holds $0000000$ and the 7 words with a single 1. $B(0000, 1)$ holds $0000$ and the 8 words with one letter 1 or 2 and three letters 0. The formula gives $1 + 7 = 8$, $1 + 4 \cdot 2 = 9$ and $1 + 10 + 45 = 56$. Then $16 \cdot 8 = 128 = 2^7$ and $9 \cdot 9 = 81 = 3^4$. Chapter 3 shows that both products describe perfect codes.
:::

::: solution exr:chan-six
By @thm:chan-correct-detect it detects $s = 5$ errors and corrects $t = 2$, since $6 \ge 5 + 1$ and $6 \ge 2 \cdot 2 + 1$. If at most 2 errors happen, then $d(y, c) \le 2$, and every other codeword $c'$ has $d(y, c') \ge 6 - 2 = 4$, so the decoder returns $c$. If exactly 3 errors happen, then $d(y, c) = 3$ and $d(y, c') \ge 6 - 3 = 3$ for every $c' \ne c$. So no codeword lies within distance 2 of $y$, and the decoder reports an error.
:::

::: solution exr:chan-entropy-values
$h(0.01) = 0.081$, $h(0.1) = 0.469$ and $h(0.25) = 0.811$, so $1 - h(0.01) = 0.919$ and $1 - h(0.1) = 0.531$. The two terms of $h(1 - x)$ are the two terms of $h(x)$ in the other order. Since $h$ increases on $[0, 1/2]$, bisection finds the one $p$ with $h(p) = 1/2$: $p = 0.11$, since $h(0.11) = 0.4999$.
:::

::: solution exr:chan-metric-equality
Suppose $y_i \in \{x_i, z_i\}$ for every $i$. A position in $D(x, y) \cap D(y, z)$ would have $y_i \ne x_i$ and $y_i \ne z_i$, so the two sets are disjoint. If $i \in D(x, y)$, then $y_i = z_i$, so $x_i \ne z_i$ and $i \in D(x, z)$. In the same way $D(y, z) \subseteq D(x, z)$. With the inclusion of the proof of @prop:chan-metric, $D(x, z)$ is the disjoint union of $D(x, y)$ and $D(y, z)$, which gives equality. Conversely, if equality holds, then both inequalities of that proof are equalities, so $D(x, y)$ and $D(y, z)$ are disjoint, and no $i$ has $y_i \notin \{x_i, z_i\}$. To count, $y_i = x_i$ is forced where $x_i = z_i$, and $y_i$ has 2 choices at each of the $d(x, z)$ other positions. In $Q_n$ these $y$ are the vertices on shortest paths from $x$ to $z$: such a path flips the positions of $D(x, z)$ once each, in some order.
:::

::: solution exr:chan-ml-qary
A position where $y_i = x_i$ has probability $1 - p$, and a position where $y_i \ne x_i$ has probability $p/(q - 1)$. So
$$ \mathbb{P}(y \mid x) = (1 - p)^{n - d} \Bigl( \frac{p}{q - 1} \Bigr)^{d} = (1 - p)^n \lambda^d , \quad \lambda = \frac{p}{(q - 1)(1 - p)} , $$
with $d = d(x, y)$. For $0 < p < 1$ we have $\lambda > 0$, and $\lambda < 1$ exactly when $p < (q - 1)(1 - p)$, that is, $p < 1 - 1/q$. So the proof of @prop:chan-ml-nearest goes through. For $p = 1 - 1/q$ each output letter has probability $1/q$, whatever the input. The output is uniform and says nothing about the input.
:::

::: solution exr:chan-correct-sharp
Changing $c$ in the $d$ positions where it differs from $c'$ gives $c'$. These $d$ errors produce a codeword, so they are not detected. For the second claim, let $y$ be $c$ with $\lceil d/2 \rceil$ of these positions changed to the letters of $c'$. Then $d(y, c) = \lceil d/2 \rceil \le t$, and $d(y, c') = \lfloor d/2 \rfloor \le d(y, c)$. So $c'$ is at least as near to $y$ as $c$.
:::

::: solution exr:chan-hamming-fail
For $p = 0.01$ the probability is $0.002031$, and for $p = 0.001$ it is $0.0000209$. The failure is the event of at least 2 errors, so it is $\sum_{i \ge 2} \binom{7}{i} p^i (1 - p)^{7 - i} = 21 p^2 (1 - p)^5 + O(p^3) = 21 p^2 + O(p^3)$. The number $21 = \binom{7}{2}$ counts the pairs of positions that can both flip. Without a code the 4 bits fail with probability $0.0394$ and $0.0040$. The code divides the failure by about $4/(21 p)$, which is 19 for $p = 0.01$ and 190 for $p = 0.001$.
:::

::: solution exr:chan-weight-parity
A position contributes 1 to $\operatorname{wt}(x + y)$ when exactly one of $x_i$ and $y_i$ is 1. It contributes 1 to $\operatorname{wt}(x) + \operatorname{wt}(y)$ in that case, and 2 when both are 1, which is what $2 \operatorname{wt}(x \wedge y)$ removes. So $d(x, y) = \operatorname{wt}(x + y)$ has the parity of $\operatorname{wt}(x) + \operatorname{wt}(y)$, which is even when both weights are even. In the new code of length 8 all weights are even, so all distances are even. Adding a bit does not lower a distance, so all distances are at least 3, hence at least 4. The codewords $0000000$ and $1110000$ become $00000000$ and $11100001$, at distance 4. So the code is an $(8, 16, 4)$ code.
:::

::: solution exr:chan-repetition-bound
$P_5 = 10 p^3 (1 - p)^2 + 5 p^4 (1 - p) + p^5 = 0.0081 + 0.00045 + 0.00001 = 0.00856$, and the bound is $0.1 \cdot 0.36^2 = 0.01296$. The computer gives $P_{21} = 1.35 \cdot 10^{-6}$ and $P_{23} = 4.7 \cdot 10^{-7}$, so $n = 23$, with the rate $1/23 = 0.043$.
:::

::: solution exr:chan-compute-bsc
With the seed 1 the counts are as follows, with the prediction and its standard deviation $\sqrt{10^5 P (1 - P)}$ in brackets. For $p = 0.01$: repetition 107 (119.1, sd 10.9), Hamming 212 (203.1, sd 14.2). For $p = 0.05$: repetition 2799 (2868.6, sd 52.8), Hamming 4399 (4438.1, sd 65.1). For $p = 0.2$: repetition 35471 (35548.6, sd 151.4), Hamming 42402 (42328.3, sd 156.2). All counts lie within 1.4 standard deviations.

The answer to the last question is no. The repetition scheme succeeds with probability $(1 - 3p^2 + 2p^3)^4 = (1 - p)^8 (1 + 2p)^4$, and the Hamming scheme with probability $(1 - p)^7 + 7p(1 - p)^6 = (1 - p)^6 (1 + 6p)$. Divide both by $(1 - p)^6$ and subtract:
$$ (1 - p)^2 (1 + 2p)^4 - (1 + 6p) = p^2 (9 - 8p - 24p^2 + 16p^4) . $$
The factor in brackets has derivative $-8 - 48p + 64p^3 < 0$ on $[0, 1/2]$, and it is 0 at $p = 1/2$. So it is positive for $0 < p < 1/2$, and the repetition scheme fails less often there. At $p = 1/2$ both fail with probability $15/16$. The repetition scheme pays with 12 bits instead of 7.
:::

::: solution exr:chan-lean-triangle
```lean
import Mathlib.Data.ZMod.Defs
import Mathlib.InformationTheory.Hamming

/-- The Hamming distance is symmetric. -/
example {n : ℕ} (x y : Fin n → ZMod 2) : hammingDist x y = hammingDist y x :=
  hammingDist_comm x y

/-- The triangle inequality of the Hamming distance. -/
example {n : ℕ} (x y z : Fin n → ZMod 2) :
    hammingDist x z ≤ hammingDist x y + hammingDist y z :=
  hammingDist_triangle x y z

/-- The distance is the weight of the difference. -/
example {n : ℕ} (x y : Fin n → ZMod 2) : hammingDist x y = hammingNorm (x - y) := by
  rw [hammingDist_comm, hammingDist_eq_hammingNorm, neg_add_eq_sub]

/-- The distance is zero exactly for equal words. -/
example {n : ℕ} (x y : Fin n → ZMod 2) : hammingDist x y = 0 ↔ x = y :=
  hammingDist_eq_zero

/-- The words 10110 and 00101 differ in three places. -/
example : hammingDist (![1, 0, 1, 1, 0] : Fin 5 → ZMod 2) ![0, 0, 1, 0, 1] = 3 := by
  decide
```
:::

::: solution exr:chan-ball-entropy-limit
Let $r = \lfloor xn \rfloor$ and $x_n = r/n$. Then $x_n \le x \le 1 - 1/q$, so @thm:chan-ball-entropy applies with $x_n$ and gives
$$ h_q(x_n) - \frac{\log_q (n + 1)}{n} \le \frac{1}{n} \log_q V_q(n, r) \le h_q(x_n) . $$
Since $x - 1/n < x_n \le x$, we have $x_n \to x$, and $h_q(x_n) \to h_q(x)$ because $h_q$ is continuous. Also $\log_q(n + 1)/n \to 0$. Both sides tend to $h_q(x)$. For $x > 1 - 1/q$, the ball of radius $\lfloor xn \rfloor$ contains the ball of radius $\lfloor (1 - 1/q) n \rfloor$ and lies in $A^n$. So the quantity lies between the value for $1 - 1/q$, which tends to $h_q(1 - 1/q) = 1$, and $\frac{1}{n} \log_q q^n = 1$.
:::

::: hint exr:chan-shannon-bec
Follow the proof of @thm:chan-shannon-bsc. Choose $\gamma > 0$ with $\eta = 1 - p - \gamma - R > 0$. By Chebyshev's inequality the number of erasures exceeds $(p + \gamma) n$ with probability at most $p(1 - p)/(\gamma^2 n)$. Otherwise at least $(1 - p - \gamma) n$ bits arrive, and a uniform word $x_j$ agrees with $x_i$ on them with probability at most $2^{-(1 - p - \gamma) n}$. The mean number of such $j$ among $2^{k+1}$ words is at most $4 \cdot 2^{-\eta n}$. Then delete the worse half.
:::

::: solution exr:chan-bec-linear
Let $\bar{E}$ be the complement of $E$, and let $H_E$ and $H_{\bar{E}}$ be the matrices of the columns of $H$ with index in $E$ and in $\bar{E}$. A word $c$ with $c_i = y_i$ for $i \in \bar{E}$ lies in $C$ when $H c = H_E c_E + H_{\bar{E}} y_{\bar{E}} = 0$, that is, when $H_E c_E = H_{\bar{E}} y_{\bar{E}}$ over $\mathbb{F}_2$. The sent codeword gives one solution, so the solutions are that solution plus the null space of $H_E$. There is one solution exactly when that null space is $\{0\}$, that is, when the columns of $H_E$ are linearly independent. The columns of the Hamming matrix are the 7 nonzero vectors of $\mathbb{F}_2^3$. Two of them are independent, since they are distinct and nonzero, so every 2 erasures are corrected. The columns 1, 2 and 3 are dependent, since $001 + 010 = 011$, so $E = \{1, 2, 3\}$ is not corrected. The columns 1, 2 and 4 are $001$, $010$ and $100$, which are independent, so $E = \{1, 2, 4\}$ is corrected.
:::

::: hint exr:chan-shannon-words
1. Shannon subtracts the uncertainty that remains about a sent bit when the received bit is known. For one bit in 100 wrong this is $h(0.01) = 0.081$ bits for each bit sent, so 81 bits a second, and $1000 - 81 = 919$.
2. Use Markov's inequality on a uniform index, as in the last step of the proof. Conversely, a code whose codewords each fail with probability less than $\varepsilon$ has mean failure less than $\varepsilon$.
3. The rate $0.9$ is below $0.919$. Take the code of @thm:chan-shannon-bsc with $R = 0.9$, $\varepsilon = 10^{-9}$ and a large length $n$. Collect $\lceil 0.9 n \rceil$ bits of the source, send them as one codeword of $n$ bits in $n/1000$ seconds, and decode. The delay is about $n/1000$ seconds.
:::
