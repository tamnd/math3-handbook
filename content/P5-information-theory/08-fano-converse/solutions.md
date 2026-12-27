---
title: Solutions
---

## Check yourself

::: answer chk:cnvs-opening
1. The capacity is $1 - 0.4 = 0.6$, so 1000 uses carry at most 600 bits about the message. At least $700 - 600 = 100$ bits are left.
2. A decoder that always answers $00 \ldots 0$ passes this test too. The error of a code is a statement about all messages, for example the mean over equally likely ones.
3. Nothing. The rate 0.5 is below 0.531, and the theorems speak only about rates above capacity. They do not promise that this code is good.
:::

::: answer chk:cnvs-inequality
1. $1 - \frac{2 + 1}{\log 32} = 1 - \frac35 = 0.4$.
2. At most $h(\frac14) = 0.811$, since $\log (2 - 1) = 0$. A copy of the bit that is wrong with the chance $\frac14$ reaches this.
3. The guess need not be a good one. It can be wrong more often than a random guess. For $k = 2$ say the opposite letter, then the error is $1 - e < \frac12$.
4. The laws differ by $\frac12$ in two places, so $t = \frac12$. The bound is $h(\frac12) + \frac12 \log 2 = 1.5$. Both entropies are 1, so their difference is 0. Laws that are far apart can have the same entropy.
:::

::: answer chk:cnvs-codes
1. $M = 2^{10} = 1024$.
2. The first three bits are $a = b = c = 1$. Then $a + b$ and $a + c$ are 0 modulo 2, but the last two bits are 1. Both checks fail, so the decoder flips $a$ and answers $(0, 1, 1)$.
3. The errors have the sum $100 \cdot 0.01 = 1$. So the maximal error can be 1, if one message is always wrong and all others are always right.
4. Now the decoder is right only if no bit is wrong, so the error is $1 - 0.9^5 = 0.410$. The answer is a wrong message if the pattern of the changed bits is one of the other 7 codewords. They have the weights 2, 2, 3, 3, 3, 3, 4. The chance is $2 \cdot 0.1^2 \cdot 0.9^3 + 4 \cdot 0.1^3 \cdot 0.9^2 + 0.1^4 \cdot 0.9 = 0.018$.
:::

::: answer chk:cnvs-converse
1. $1 - \frac{0.5}{0.8} = 0.375$.
2. For $M = 2$ the bound is $1 - 0 - 1 = 0$, so it says nothing. For $M = 1024$ it is $1 - \frac1{10} = 0.9$. All rows of the channel are equal, so the output does not depend on the message. Then each decoder is right with the average chance $\frac1M$ at best, and the least error is $1 - \frac1M$. This is 0.5 and 0.999.
3. In the step $I(X^n; Y^n) \le nC$. In @ex:cpty-one-noise this fails: $C = 0$ for a single use, but a word can carry $n - 1$ bits.
4. The proposition gives $2C (1 - h(b)) \le C$, so $h(b) \ge \frac12$. And $h(0.11) = 0.49992 < \frac12$. The function $h$ increases up to $\frac12$, so $b > 0.11$.
:::

::: answer chk:cnvs-feedback
1. Now $Y_1 = X_1$ and $Y_2 = X_2 = Y_1$, so $I(X^2; Y^2) = H(Y^2) = 1$, and $2C = 2$. The sender wastes the second use, because it repeats what the receiver knows.
2. No. All rows are equal, so $C = 0$, and with feedback the bound is still $1 - \frac1{nR}$. The output word does not depend on the message at all.
3. More than three uses are needed if the first three are lost. The chance is $0.4^3 = 0.064$.
4. Yes. The functions $f_i$ may ignore the last outputs, so late feedback is a special case.
:::

::: answer chk:cnvs-strong-converse
1. The success is at most $\frac{13^{10}}M = 2^{-10 \cdot 0.5} = \frac1{32}$.
2. The step in which the numbers $Q(D_m)$ have a sum of at most 1. For lists this sum can be as large as $L$.
3. The bound is $2^{-10000 \cdot 0.1} + \frac1{10000 \cdot 0.01}$, which is 0.01 up to a tiny number.
4. No, it speaks about the average. A decoder that always answers 1 is always right for the message 1. But only a small share of the messages can have a large chance of success.
:::

::: answer chk:cnvs-minimax
1. Here $s = 0.1$ and $\log M = 10$, so the bound is $0.1 \cdot (1 - \frac5{10}) = 0.05$.
2. Then $I = 0$, and the bound is $s (1 - \frac1{\log M})$. The data say nothing about the index. Whatever $T(Z)$ is, it can be closer than $s$ to at most one of the $M$ points. So for all $j$ except at most one the distance is at least $s$, also for a constant estimator.
3. In the bound $\frac1{128} \cdot \frac d{\sqrt n}$ the number $n$ becomes $4n$. So the bound is halved.
:::

## Exercises

::: solution exr:cnvs-fair-bit
1. By @thm:cnvs-fano with $k = 2$, $H(X \mid Y) \le h(0.1) = 0.469$. So $I(X; Y) \ge 1 - 0.469 = 0.531$.
2. The output of the binary symmetric channel with the noise 0.1. The best guess is $Y$ itself, and $H(X \mid Y) = h(0.1)$.
3. If the bit is lost, the guess is wrong with the chance $\frac12$. So the error is $\frac\alpha2$, and $\alpha = 0.2$. Then $H(X \mid Y) = 0.2$, far below 0.469. The receiver knows here which guesses are uncertain.
:::

::: solution exr:cnvs-hundred-words
1. $R = \frac{\log 100}{20} = \frac{6.644}{20} = 0.332$.
2. $2^{10} = 1024$.
3. We need $\frac{\log 100}n \ge \frac12$, so $n \le 13.29$. The largest length is 13.
:::

::: solution exr:cnvs-table-decoder
1. By @prop:cnvs-ml take the largest entry in each column. For $a$ this is message 1 with 0.5, for $b$ message 2 with 0.5, and for $c$ message 3 with 0.4. The success is $\frac13 (0.5 + 0.5 + 0.4) = 0.467$, and the error is 0.533.
2. Now compare the products of the chance of the message and the entry. For $a$ they are 0.30, 0.04, 0.06. For $b$ they are 0.18, 0.10, 0.06, and for $c$ they are 0.12, 0.06, 0.08. Message 1 wins each time. The best decoder ignores the output, and it is right with the chance 0.6.
:::

::: solution exr:cnvs-erasure-bound
1. $C = 0.6$, so the bound is $1 - \frac{0.6}{0.75} - \frac1{750} = 0.1987$.
2. Here $M = 2^{10}$ and $R = 1$, and the bound is $1 - 0.6 - 0.1 = 0.3$. Exactly: a bit that arrives is right, and a lost bit is guessed with the chance $\frac12$. So each bit is right with the chance $1 - \frac\alpha2 = 0.8$, and the block with the chance $0.8^{10} = 0.107$. The error is 0.893.
:::

::: solution exr:cnvs-equality
1. The proof of @thm:cnvs-fano has two estimates. The first is $H(E \mid \hat X) \le H(E)$. It is an equality exactly if $E$ and $\hat X$ are independent (@thm:entr-conditioning), that is, if the error given $\hat X = \hat x$ is $e$ for each $\hat x$ with a positive chance. Since $0 < e$, the event $E = 1$ then has a positive chance for each such $\hat x$. The second estimate is an equality exactly if the law of $X$ given $E = 1$ and $\hat X = \hat x$ has the entropy $\log (k - 1)$ for each such $\hat x$. By @thm:entr-bounds this law is then uniform on the $k - 1$ other letters. Both conditions together are the claim.
2. Let $Y$ take the value $X$ with the chance $1 - e$ and each other letter with the chance $\frac e{k - 1}$, and let $\hat X = Y$. Then $H(X \mid Y) = H(X \mid \hat X)$. Both $X$ and $Y$ are uniform, so given $Y = y$ the law of $X$ is the same kind of row, and part 1 applies.
:::

::: solution exr:cnvs-list
1. By @thm:mutu-data-processing, $H(X \mid Y) \le H(X \mid \Lambda)$. Let $E = 1$ if $X \notin \Lambda$ and $E = 0$ otherwise. As in the text, $H(X \mid \Lambda) = H(E \mid \Lambda) + H(X \mid E, \Lambda)$ and $H(E \mid \Lambda) \le h(e)$. If $E = 0$, then $X$ is one of the $L$ letters on the list. If $E = 1$, it is one of the other $k - L$ letters. So $H(X \mid E, \Lambda) \le (1 - e) \log L + e \log (k - L)$.
2. We use $h(e) \le 1$ and $k - L \le M$. Then $\log M - I(X; Y) \le 1 + \log L + e (\log M - \log L)$. Solve for $e$.
3. $1 - \frac{3 + 1}{\log 100} = 1 - \frac4{6.644} = 0.398$.
:::

::: solution exr:cnvs-best-error
1. Fix a value $y$ with a positive chance, and let $\mu$ be the largest chance of a letter given $Y = y$. Each letter with a positive chance has $\log \frac1{p(x \mid y)} \ge \log \frac1\mu$, so $H(X \mid Y = y) \ge \log \frac1\mu$. And $-\ln \mu \ge 1 - \mu$, so $\log \frac1\mu \ge (1 - \mu) \log e$. Here $1 - \mu$ is the error of the best guess for this $y$. The mean over $y$ gives $H(X \mid Y) \ge e^* \log e$. The proof never counts the letters. For a countable alphabet the largest chance $\mu$ still exists, since only finitely many letters can have a chance above any positive number.
2. Let $X_1 = 0$. For $n \ge 2$ let $X_n = 0$ with the chance $1 - \frac1n$, and otherwise let $X_n$ be uniform on $\{1, \ldots, 2^{n^2}\}$. The guess 0 has the error $\frac1n$. The letters other than 0 contribute $\frac1n \log (n \, 2^{n^2}) \ge \frac1n \cdot n^2 = n$ to the entropy. So $H(X_n) \ge n$.
3. The bound of the theorem contains $\log (k - 1)$, and here $k = 2^{n^2} + 1$ grows with $n$. The law of $X_n$ has the distance $\frac1n$ from the law of the sure letter 0. So on an infinite alphabet laws can converge in total variation while their entropies go to $\infty$.
:::

::: solution exr:cnvs-average-maximal
1. If $a = 0$, all errors are 0, and we keep any $\lceil \frac M2 \rceil$ messages. Let $a > 0$. If $M'$ messages have an error above $2a$, then the sum of the errors is $Ma \ge M' \cdot 2a$, with a strict sign if $M' > 0$. So $M' < \frac M2$, and more than $\frac M2$ messages have an error of at most $2a$. Keep $\lceil \frac M2 \rceil$ of them with their codewords. If the old decoder names a removed message, the new one answers 0. The errors of the messages that we keep do not change.
2. Let $(n, M_n)$ codes with $M_n \ge 2^{nR}$ have average errors $a_n \to 0$, and let $0 \le R' < R$. By part 1 there are codes with at least $2^{nR - 1}$ messages and maximal errors of at most $2a_n \to 0$. For $n \ge \frac1{R - R'}$ we have $nR - 1 \ge nR'$. For the finitely many smaller $n$ take any code with enough messages. So $R'$ is achievable. Conversely an achievable rate has average errors that go to 0, because the average is at most the maximum.
:::

::: solution exr:cnvs-source
1. Let $F$ be the file. The guess is made from $F$, so $X^n \to F \to \hat X^n$ is a Markov triple. The alphabet of $X^n$ has $k^n$ letters. By @thm:cnvs-fano, $H(X^n \mid F) \le 1 + e \, n \log k$. Also $H(X^n) = nH$ and $I(X^n; F) \le H(F) \le nR$. So $nH \le nR + 1 + e \, n \log k$.
2. $h(0.11) = 0.4999$ and $\log k = 1$. The bound is $0.4999 - 0.4 - 0.001 = 0.0989$.
:::

::: solution exr:cnvs-erasure-feedback
1. $S_k$ is a sum of $k$ independent geometric variables with the parameter $1 - \alpha$. One of them has the mean $\frac1{1 - \alpha}$ and the variance $\frac\alpha{(1 - \alpha)^2}$. So the mean is $\frac k{1 - \alpha}$ and the variance is $\frac{k \alpha}{(1 - \alpha)^2}$.
2. An error means $S_k > n$. The distance from the mean is more than $n - \frac k{1 - \alpha} \ge \frac{n (1 - \alpha - R)}{1 - \alpha} > 0$. By @thm:chebyshev-inequality the chance is at most
$$ \frac{k \alpha}{(1 - \alpha)^2} \cdot \frac{(1 - \alpha)^2}{n^2 (1 - \alpha - R)^2} \le \frac{\alpha R}{n (1 - \alpha - R)^2} . $$
So all rates below the capacity $1 - \alpha$ are achievable with feedback, by this simple plan.
3. The bound is $\frac{0.4 \cdot 0.5}{1000 \cdot 0.01} = 0.02$. For $R = 0.7 > C = 0.6$ each feedback code has an error of at least $1 - \frac{0.6}{0.7} - \frac1{700} = 0.141$.
:::

::: solution exr:cnvs-uniform-gap
1. $D(p \,\Vert\, u) = \sum_x p(x) \log (k \, p(x)) = \log k - H(p)$. The lower bound is @thm:mutu-pinsker. The upper bound is @thm:cnvs-continuity, since $H(u) = \log k$.
2. In part 2 of @exr:mutu-chi-square take $q = u$ and $q_0 = \frac1k$.
3. The lower bound is $\frac{0.0002}{\ln 2} = 0.00029$. The upper bounds are $h(0.01) + 0.01 \log 3 = 0.0966$ and $\frac{8 \cdot 0.0001}{\ln 2} = 0.00115$. Near the uniform law the second one is far better, because the entropy is flat at its largest value. The continuity bound must also serve laws near a sure letter, where the entropy is steep.
:::

::: solution exr:cnvs-noisy-scale
1. The message $m$ is the number of the heavy coin, so $M = N$. The plan and the earlier results decide which coins lie on which pan. So they decide, together with $m$, the true answer: "left", "right" or "equal". This is the input letter $x_i = f_i(m, y^{i-1})$. The output letter is what the scale shows.
2. The channel has three letters, and each row has the entries $1 - \varepsilon, \frac\varepsilon2, \frac\varepsilon2$ in some order. The row entropy is $h(\varepsilon) + \varepsilon$. The channel is symmetric, so $C = \log 3 - h(\varepsilon) - \varepsilon$ by @thm:cpty-symmetric. For $\varepsilon = 0.1$ this is $1.585 - 0.469 - 0.1 = 1.016$.
3. By @thm:cnvs-feedback, $0.1 \ge 1 - \frac{nC + 1}{\log 1000}$. So $n \ge \frac{0.9 \cdot 9.966 - 1}{1.016} = 7.84$, and at least 8 weighings are needed. Without errors of the scale, $n$ results can tell at most $3^n$ coins apart, and $3^6 = 729 < 1000$. So at least 7 weighings are needed if the answer has to be always right.
:::

::: solution exr:cnvs-good-bits
1. If bit $j$ is wrong, the block is wrong, so $b_j \le e$, and the mean satisfies $b \le e$. By @thm:union-bound, $e \le \sum_j b_j = kb$.
2. $e = 1 - 0.999^{1000} = 0.632$. The bound $kb$ is 1.
3. The bit error stays $b$, because each part has the same share of wrong bits on average. The parts use the channel independently, so all are right with the chance $(1 - e)^N$. The block error is $1 - (1 - e)^N$, and it tends to 1 if $e > 0$. So yes. A block error near 1 can mean only that long messages have a few wrong bits. For the rate above capacity @prop:cnvs-bit-error says more, because there the bits themselves are bad.
:::

::: solution exr:cnvs-strong-feedback
Fix the message $m$. Then $X_i = f_i(m, Y^{i-1})$ is a function of the earlier outputs, and the output word has the law $P(y^n \mid m)$ of @eq:cnvs-feedback-law. Let $g$ be any function of $y^{i-1}$. Given $Y^{i-1} = y^{i-1}$ the letter $x = X_i$ is fixed and $Y_i$ has the law $W_x$, so
$$ \mathbb{E}[g(Y^{i-1}) U_i] = \sum_{y^{i-1}} \mathbb{P}(Y^{i-1} = y^{i-1}) \, g(y^{i-1}) \sum_y W(y \mid x) \big( i(x; y) - D(W_x \,\Vert\, q^*) \big) = 0 , $$
because the inner sum is the mean of $i(x; Y)$ minus itself. Terms with $W(y \mid x) = 0$ are left out. For $g = 1$ this says $\mathbb{E}[U_i] = 0$. For $j < i$ the variable $U_j$ is a function of $Y^{i-1}$, so $g = U_j$ gives $\mathbb{E}[U_j U_i] = 0$. The same sum with the square gives $\mathbb{E}[U_i^2] \le V$. So $U_1 + \cdots + U_n$ has the mean 0 and a variance of at most $nV$.

Let $B_m$ be the set of the words with $P(y^n \mid m) > 2^{n (C + \delta)} Q(y^n)$. On this set $\sum_i i(X_i; Y_i) > n (C + \delta)$. Since $D(W_{X_i} \,\Vert\, q^*) \le C$ for each $i$, this forces $\sum_i U_i > n \delta$. By @thm:chebyshev-inequality the chance of $B_m$ is at most $\frac V{n \delta^2}$. Outside of $B_m$ the old argument works: the sum over $D_m$ is at most $2^{n (C + \delta)} Q(D_m)$, and the numbers $Q(D_m)$ have a sum of at most 1.
:::

::: solution exr:cnvs-exponent
1. In the proof of @thm:cnvs-strong-converse the variables $i(x_i; Y_i)$ are independent, and each lies in an interval of length $c$. By @thm:hoeffding the chance that their sum is above its mean by at least $n \delta$ is at most $e^{-2 (n \delta)^2 / (n c^2)} = e^{-2 n \delta^2 / c^2}$. This replaces the bound of Chebyshev, and nothing else changes.
2. Take any $\delta$ with $0 < \delta < R - C$, and let $E$ be the smaller one of $R - C - \delta$ and $\frac{2 \delta^2 \log e}{c^2}$. Both are positive. For the noise 0.1 the two values of $i$ differ by $c = \log 9 = 3.170$. For $R = 0.75$ the gap is $R - C = 0.219$. The two numbers are equal for $\delta = 0.2067$, and then $E = 0.01227$. For $n = 1000$ the bound is $2 \cdot 2^{-12.27} = 0.00041$. The table in the text has 0.0214, which is about 50 times larger.
3. Let the code have $M_0 = 2^{n R_0}$ messages. Add messages with any codewords until there are $M = 2^{nR}$ (rounded up to an integer, with $R$ as the exact rate). The decoder stays the same and never names a new message. The old messages have a success of at least $\frac12$ each. So the average success is at least $\frac{M_0}M \cdot \frac12 = \frac12 \cdot 2^{-n (R - R_0)}$. Chapter 9 gives such codes for each $R_0 < C$ and all large $n$.
:::

::: solution exr:cnvs-state-feedback
1. Let the message $m$ be uniform and $X_i$ the input letter number $i$. Let $\lambda_i$ be the chance that $X_i$ is 0 or 1. Suppose the state is $A$. The output is a function of the input word, so $I(m; Y^n) \le H(Y^n) \le \sum_i H(Y_i)$. The letter $Y_i$ is ? with the chance $1 - \lambda_i$, and otherwise it is one of two letters, so $H(Y_i) \le h(\lambda_i) + \lambda_i$. In the state $B$ we get $h(\lambda_i) + 1 - \lambda_i$ in the same way. The code does not depend on the state, so the $\lambda_i$ are the same. Let $I_A$ and $I_B$ be the two numbers $I(m; Y^n)$. Then
$$ \frac{I_A + I_B}2 \le \sum_{i=1}^n \Big( h(\lambda_i) + \frac12 \Big) \le \frac32 n . $$
Let $e_A$ and $e_B$ be the average errors in the two states. By @cor:cnvs-uniform-guess in each state, the average error satisfies $\frac12 (e_A + e_B) \ge 1 - \frac{3n/2 + 1}{nR}$. For $R > \frac32$ it does not go to 0.
2. Let $n$ be even. Choose a pattern with $\frac n2$ places for the letters 0, 1 and $\frac n2$ places for the letters 2, 3. Choose also a word $w$ of $\frac n2$ bits. Send $w$ in the first kind of places as 0 and 1, and send the same $w$ in the second kind of places as 2 and 3. In each state the receiver sees which places are lost, so the pattern is known, and $w$ arrives in the other places. There is no error. The number of messages is $\binom n{n/2} 2^{n/2}$. The largest of the $n + 1$ binomial coefficients is at least $\frac{2^n}{n + 1}$, so the rate is at least $\frac32 - \frac1n \log (n + 1)$. For odd $n$ do not use the last letter. So each rate below $\frac32$ is achievable. (For small $n$ take any code with enough messages.)
3. *A code.* Send the letter 0 first. The feedback is 0 in the state $A$ and ? in the state $B$, so both sides know the state from now on. In the state $A$ the letters 0, 1, 2 give the outputs 0, 1, ?, and in the state $B$ the letters 2, 3, 0 give 2, 3, ?. These are three letters without errors. So $3^{n - 1}$ messages are possible, and the rate is $\frac{n - 1}n \log 3$. *The bound.* In each state the output has only three possible letters for each use, so $I(m; Y^n) \le H(Y^n) \le n \log 3$, also with feedback. @cor:cnvs-uniform-guess in each state shows that no rate above $\log 3$ is achievable.

For a sender without feedback the third letter ? is spoiled, since the sender does not know which letters produce it.
:::

::: solution exr:cnvs-random-codes
We use the generator PCG of Go's package `math/rand/v2` with the seed $(8, 10)$, started again for each $M$. The numbers are checked in `examples/P5/converse/`.

1. The rates are 0.5, 0.6 and 0.8. The table has the mean errors and the lower bounds.

| $M$ | mean error | bound of @cor:cnvs-bsc |
| --- | --- | --- |
| 32 | 0.256 | $-0.262$ |
| 64 | 0.358 | $-0.052$ |
| 256 | 0.581 | 0.211 |

2. The bound says something only for the last rate, and there it is far below the true error. For such a short code the term $\frac1{nR}$ costs too much.
3. The length 10 is short. The chance of two or more changed bits is $1 - 0.9^{10} - 10 \cdot 0.1 \cdot 0.9^9 = 0.264$. For $M = 32$ a set $D_m$ has 32 words on average. A codeword has 10 words at the distance 1 and 45 at the distance 2. A set of 32 words that holds the codeword and these 10 words has room for at most 21 of the 45. The capacity is a statement about long codes.
:::

::: solution exr:cnvs-lean-converse
The three hypotheses give $nR \le 1 + e \, nR + nC$. We divide by $nR > 0$.

```lean
import Mathlib.Tactic

theorem weak_converse_arith (n R C H I e : ℝ) (hn : 0 < n) (hR : 0 < R)
    (hsplit : n * R ≤ H + I) (hfano : H ≤ 1 + e * (n * R))
    (hinfo : I ≤ n * C) : 1 - C / R - 1 / (n * R) ≤ e := by
  have hnR : 0 < n * R := mul_pos hn hR
  have h : 1 - C / R - 1 / (n * R) = (n * R - n * C - 1) / (n * R) := by
    field_simp
  rw [h, div_le_iff₀ hnR]
  linarith
```
:::
