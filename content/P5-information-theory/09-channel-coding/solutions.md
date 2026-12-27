---
title: Solutions
---

## Check yourself

::: answer chk:ccth-opening
1. $3 \cdot 0.2^2 \cdot 0.8 + 0.2^3 = 0.104$.
2. Only if all $n$ copies are lost, with the chance $\alpha^n$. For $\alpha = 0.1$ and $n = 3$ this is 0.001. Then the receiver guesses, so the error is 0.0005. The symmetric channel had 0.028. A loss that the receiver can see does less harm than a flip.
3. Both copies are wrong with the chance 0.01. The two outputs are different with the chance $2 \cdot 0.1 \cdot 0.9 = 0.18$, and then half of the guesses are wrong. The sum is $0.01 + 0.09 = 0.1$.
:::

::: answer chk:ccth-joint
1. All words are typical, and the pair needs $p(x^n, y^n) > 0$. So exactly the pairs with $x^n = y^n$ are jointly typical, for each $\varepsilon$. Here $I(X; Y) = 1$ and the true pair is always in the set. Part 3 gives a chance between $2^{-n (1 + 3 \varepsilon)}$ and $2^{-n (1 - 3 \varepsilon)}$. The exact chance is $2^{-n}$.
2. Here $I(X; Y) = 0$. The upper bound is $2^{3 n \varepsilon} \ge 1$ and says nothing. In fact the two pairs of words have the same law, so both have the same chance.
3. Take @ex:ccth-joint-bsc and $x^n = y^n$. Every word is typical for itself. But $t = 0$, and the third number is $0.1 \cdot \log 9 = 0.317 > 0.01$.
4. In @eq:ccth-pointwise. For a pair with $p(x^n, y^n) = 0$ and $p(x^n) q(y^n) > 0$ the right inequality is false. Such pairs can add to the chance for independent words, and nothing bounds them.
:::

::: answer chk:ccth-coding
1. In the second event: $Y^n$ depends on $X^n(m)$ and the noise, and it must be independent of $X^n(m')$. Only pairs of words occur. The union bound does not ask for more.
2. It keeps $\lceil \frac72 \rceil = 4$ messages, and it promises a maximal error of at most 0.1.
3. All rates $R < 0.3$. The proof uses only that $R'$ can be put between $R$ and $I(p, W)$.
4. Yes. If the decoder picks one of the fitting messages, it is right sometimes, while the answer 0 is always wrong. For the average error this can only help. The proof does not need it.
:::

::: answer chk:ccth-one-shot
1. The density is $\log k$ with probability one, and $t = \log \frac{k - 1}2$. So the bound is $\frac{k - 1}{2k}$, nearly $\frac12$ for large $k$. The best error is 0. The mean over random tables is bad here because letters repeat.
2. If the bit arrives, $i(X; Y) = \log \frac{1 - \alpha}{(1 - \alpha)/2} = 1$. If it is lost, $i(X; Y) = \log \frac\alpha\alpha = 0$. So $V = \alpha (1 - \alpha)$.
3. A code with at least $0.02 \cdot 13^n$ messages and an average error of at most 0.01. The code with every second letter has $13^n$ words and no error.
4. $\frac{0.214}{0.5} = 0.43$, so 43 percent, if we trust the bound of the table.
:::

::: answer chk:ccth-exponent
1. The outputs 0 and 1 give $(\frac12 \sqrt{1/2})^2 = \frac18$ each, and the sign for a loss gives $\frac12$. So $E_0(1) = - \log \frac34 = 0.415$.
2. In the step with the mean over codes. The function $u \mapsto u^\rho$ is concave only for $\rho \le 1$.
3. More digits of the table give $E_r(0.25) = 0.08196$. We need $n \cdot 0.08196 \ge \log 10^6 = 19.93$, so $n = 244$ is enough.
4. All rows of $W$ are equal, so the inner sum is $W(y \mid x)^{1/(1 + \rho)}$ and $E_0(\rho, p) = - \log 1 = 0$. The bound is $(M - 1)^\rho \ge 1$ and says nothing.
:::

::: answer chk:ccth-linear
1. The first row must not be 0, which has the chance $\frac78$. The second row must not be 0 or the first row, which has the chance $\frac68$. The product is $\frac{21}{32} = 0.656$.
2. Two codewords $c \ne c'$ differ exactly where $c + c'$ has a one. This sum is a codeword and not 0. Conversely, each codeword $c \ne 0$ has as many ones as its distance from the codeword 0.
3. At two places. The shift by $v_n$ changes no error because the flips do not depend on the input. And the event that the word of flips is a leader has the same chance for each message.
:::

::: answer chk:ccth-polar
1. Here $a = (u_1 + u_2, u_3 + u_4)$ and $b = (u_2, u_4)$. So $T_2(u) = (u_1 + u_2 + u_3 + u_4, \; u_3 + u_4, \; u_2 + u_4, \; u_4)$, modulo 2.
2. Only for $z = 0$ and $z = 1$. A number between 0 and 1 moves at each step, up or down. So the numbers can come to rest only at the two ends.
3. The bit $u_2$ has the chance $z^2$ only for a receiver who knows $u_1$. Without $u_1$ the output $x_1$ says nothing about $u_2$, and $u_2 = x_2$ is lost with the chance $z$.
4. One loss first: $(10 - 1) \cdot 4 = 36$. The loss last: $10 \cdot 4 - 1 = 39$.
:::

::: answer chk:ccth-separation
1. The entropy is $H = 1.75$ bits. A binary symmetric channel has $C \le 1$, so one use is not enough. Three uses for each letter carry $3 (1 - h(p))$ bits, by @exr:ccth-kappa. This is more than 1.75 for $h(p) < 0.4167$, so for $p < 0.0842$ or $p > 0.9158$.
2. The bound is $0.4 - \frac1n$. For $n = 5$ it is 0.2, and it tends to 0.4.
3. The words of the source are not equally likely. A code with a small average error can have a few bad messages, and the source may use these more often than others.
4. For $k = 2$ both uses must succeed. So $2 (1 - 0.81) = 0.38$ bits are lost on average. Without a code $2 \cdot 0.1 = 0.2$ bits are lost.
:::

## Exercises

::: solution exr:ccth-small-table
The marginals are $p(0) = \frac34$, $p(1) = \frac14$ and $q(0) = q(1) = \frac12$. The entropies are $H(X) = 0.811$, $H(Y) = 1$ and $H(X, Y) = 1.5$.

1. Every word $y^2$ has $\frac12 \log \frac1{q(y^2)} = 1$, so the second condition holds always. For $x^2$ with no 1, one 1 and two 1s the first number is 0.415, 1.208 and 2. The distances from 0.811 are 0.396, 0.396 and 1.189, so $x^2 = 11$ is out. For the pair let $s$ be the number of places with $(0, 0)$. Such a place adds 1 bit, and each other possible place adds 2 bits. So the third number is 1, 1.5 or 2 for $s = 2, 1, 0$, and only $s = 1$ is allowed. The set has four pairs: $(00, 01)$, $(00, 10)$, $(01, 01)$ and $(10, 10)$.
2. Each of the four pairs has the probability $\frac12 \cdot \frac14 = \frac18$, together $\frac12$. For independent words the first two have $\frac9{16} \cdot \frac14$ and the last two $\frac3{16} \cdot \frac14$. The sum is $\frac{24}{64} = 0.375$.
3. Part 1 says nothing here, since $\frac{0.471 + 0 + 0.25}{2 \cdot 0.16} = 2.25$ is more than 1. Part 2 allows $2^{2 \cdot 1.9} = 13.9$ pairs, and there are 4. Here $I(X; Y) = 0.311$, and part 3 gives the bounds $\frac12 \cdot 2^{-2 \cdot 1.511} = 0.062$ and $2^{2 \cdot 0.889} = 3.43$. The number 0.375 is between them. For such a short word the upper bound says nothing.
:::

::: solution exr:ccth-table-size
1. The table has $2^{30}$ rows with 60 bits. These are $6.44 \cdot 10^{10}$ bits, or 8.05 gigabytes. The decoder reads for 1.07 seconds.
2. The table has $2^{64}$ rows with 16 bytes each, so $2.95 \cdot 10^{20}$ bytes or 295 billion gigabytes. The decoder reads for $1.84 \cdot 10^{10}$ seconds, which is 585 years.
3. $64 \cdot 128 = 8192$ bits, or 1024 bytes.
:::

::: solution exr:ccth-polar-four
1. One step gives $2 \cdot 0.3 - 0.09 = 0.51$ and 0.09. The second step gives $1.02 - 0.2601 = 0.7599$, then 0.2601, then $0.18 - 0.0081 = 0.1719$, and 0.0081. The sum is 1.2, so the mean is 0.3.
2. The best places are 3 and 4, and $u_1 = u_2 = 0$. By @eq:ccth-polar-halves, $a = (0, u_3 + u_4)$ and $b = (0, u_4)$. So the codeword is $(u_3 + u_4, u_3 + u_4, u_4, u_4)$. The receiver needs one of the first two bits and one of the last two. This has the chance $(1 - 0.09)^2 = 0.8281$, so the error is 0.1719. The bound is $0.1719 + 0.0081 = 0.18$.
:::

::: solution exr:ccth-bsc-rate
1. $C = 1 - h(0.2) = 0.278$. So $\frac15$ and $\frac14$ are achievable, and $\frac3{10}$ is not.
2. The rate is $\frac13$. The average error is at least $1 - 3 \cdot 0.27807 - \frac1{1000} = 0.1648$.
3. The new channel is symmetric with the noise 0.104, and its capacity is $1 - h(0.104) = 0.518$. One old use carries a third of this, 0.173. So codes for the new channel reach each rate below 0.173 and none above it. The old channel allows 0.278. The majority forgets whether the vote was 3 to 0 or 2 to 1, and this information is lost.
:::

::: solution exr:ccth-nearest-word
1. The sent word has the distance $t$ from the output. The other $M - 1$ words are independent of the output and of each other. The decoder can be right only if none of them is closer. If exactly $s$ of them have the distance $t$ too, it is right with the chance $\frac1{s + 1}$. So the chance is
$$ \sum_{s=0}^{M-1} \binom{M-1}s a^s b^{M-1-s} \frac1{s + 1} = \frac1{Ma} \sum_{s=0}^{M-1} \binom M{s + 1} a^{s+1} b^{M-1-s} = \frac{(a + b)^M - b^M}{Ma} , $$
since $\frac1{s + 1} \binom{M-1}s = \frac1M \binom M{s+1}$. The last step is the binomial theorem without its term for $b^M$.

2. For $M = 2$ the chance is $\frac{(a + b)^2 - b^2}{2a} = b + \frac a2$. For $t = 0, 1, 2, 3$ we have $a = \frac18, \frac38, \frac38, \frac18$ and $b = \frac78, \frac12, \frac18, 0$, so the chances are $\frac{15}{16}, \frac{11}{16}, \frac5{16}, \frac1{16}$. The noise has the weights 0.729, 0.243, 0.027 and 0.001. The mean is 0.859, and the error is 0.141.

3. Choose $\beta$ with $p < \beta < \frac12$ and $h(\beta) < 1 - R$. If $t \le \beta n$, an error needs a wrong word with a distance of at most $t$. By @cor:aepr-ball one random word has this property with a chance of at most $2^{-n} \, 2^{n h(\beta)}$. There are $M - 1 \le 2^{nR}$ wrong words, so the error is at most $2^{-n (1 - R - h(\beta))}$. This goes to 0. The chance of $t > \beta n$ goes to 0 by @thm:hoeffding. So the mean error over the codes goes to 0, and for each $n$ one code is not worse than the mean.
:::

::: solution exr:ccth-feinstein
1. For $y$ in $B_x$ we have $q(y) = W(y \mid x) \, 2^{-i(x; y)} < W(y \mid x) \, \frac{2^{-\gamma}}M$. Add this over $B_x$. The sum of $W(y \mid x)$ is at most 1.
2. Suppose the procedure stops with $k < M$ words. Let $D$ be the union of $D_1, \ldots, D_k$. For each input $x$ the set $B_x$ without $D$ has a chance below $1 - \varepsilon$ under $W_x$. Take the mean over $x$ with the law $p$. So
$$ \mathbb{P}(Y \in B_X) < 1 - \varepsilon + \mathbb{P}(Y \in D) . $$
Each $D_j$ is a part of $B_{x_j}$. By part 1, $\mathbb{P}(Y \in D) = q(D) \le \frac kM 2^{-\gamma} < 2^{-\gamma}$. So $\mathbb{P}(Y \in B_X) < 1 - \varepsilon + 2^{-\gamma} = 1 - \mathbb{P}(i(X; Y) \le \log M + \gamma)$. But $Y \in B_X$ means $i(X; Y) > \log M + \gamma$, so both sides are equal. This is a contradiction.

   The decoder answers $m$ for $y$ in $D_m$, and 0 if $y$ is in none of the sets. The message $m$ has an error of at most $\varepsilon$ by the choice of $x_m$.
3. The bound is the same number, but now it holds for each message. With random coding we had to throw away half of the words and to double the bound. For the noise 0.11, $n = 1000$ and $\log M = 390$ the choice $\gamma = 13$ gives $\varepsilon = 0.00088$. So the rate 0.390 is possible with a maximal error below 0.001.
:::

::: solution exr:ccth-erasure-exponent
1. The output 0 has the inner sum $\frac12 (1 - \alpha)^{1/(1 + \rho)}$, and its power is $2^{-1 - \rho} (1 - \alpha)$. The output 1 gives the same. The sign for a loss has the inner sum $\alpha^{1/(1 + \rho)}$ and the power $\alpha$. The sum of the three is $(1 - \alpha) 2^{-\rho} + \alpha$.
2. The derivative is
$$ E_0'(\rho) = \frac{(1 - \alpha) \, 2^{-\rho}}{(1 - \alpha) \, 2^{-\rho} + \alpha} . $$
It decreases from $1 - \alpha$ at $\rho = 0$ to $\frac{1 - \alpha}{1 + \alpha}$ at $\rho = 1$. The function $E_0(\rho) - \rho R$ has its maximum at $\rho = 1$ exactly if its derivative there is at least 0, that is $R \le \frac{1 - \alpha}{1 + \alpha}$.
3. Now the maximum is at the point with $E_0'(\rho) = R$. Let $A = (1 - \alpha) \, 2^{-\rho} + \alpha$. Then $\frac\alpha A = 1 - R$ and $\frac{(1 - \alpha) \, 2^{-\rho}}A = R$. So $- \log A = \log \frac{1 - R}\alpha$ and $- \rho = \log \frac R{1 - \alpha} + \log A$. Hence
$$ E(R) = - \log A - \rho R = (1 - R) \log \frac{1 - R}\alpha + R \log \frac R{1 - \alpha} = d(1 - R \,\Vert\, \alpha) . $$
By @lem:aepr-type-class this is the exponent of the chance that the share $1 - R$ of all letters is lost. Then only $nR$ letters arrive. If still fewer arrive, no code can deliver $nR$ bits without guessing. So a random code fails about as often as every code must fail.
4. The border is $\frac13$. For $R = 0.25$ the best $\rho$ is 1, and $E(0.25) = 0.415 - 0.25 = 0.165$. For $R = 0.4$ we get $E(0.4) = d(0.6 \,\Vert\, 0.5) = 1 - h(0.6) = 0.02905$. We need $n \ge \frac{19.93}{0.02905}$, and $n = 687$ is enough.
:::

::: solution exr:ccth-two-words
1. Let $x$ be sent, and let $x'$ be the other word. The best decoder is wrong only for outputs with $W^n(y \mid x') \ge W^n(y \mid x)$. For these $1 \le \sqrt{W^n(y \mid x') / W^n(y \mid x)}$, so the error is at most $\sum_y \sqrt{W^n(y \mid x) W^n(y \mid x')}$. This is a product over the places. A place where the words agree gives $p + (1 - p) = 1$, and a place where they differ gives $2 \sqrt{p (1 - p)} = r$.
2. Each place differs with the chance $\frac12$, independently. So the mean of $r^D$ is $(\frac{1 + r}2)^n$. And $2^{-E_0(1)} = \frac12 (\sqrt p + \sqrt{1 - p})^2 = \frac12 (1 + r)$.
3. Here $r = 0.6$. The exponent of the mean is $- \log 0.8 = 0.322$. For $D = \frac n2$ it is $- \frac12 \log 0.6 = 0.368$, and for $D = n$ it is 0.737.
4. The mean is $\sum_d \binom nd 2^{-n} r^d$. The terms are proportional to a binomial law with the chance $\frac r{1 + r} = 0.375$. So distances near $0.375 n$ decide the mean, although such close pairs are rare. A few unlucky codes make the mean worse than a typical code. At rates near 0 it pays to remove words that are too close to others.
:::

::: solution exr:ccth-one-type
1. There are at most $(n + 1)^{|\mathcal{X}|}$ types for the length $n$, see @sec:aepr-types. So some type belongs to at least $\frac M{(n + 1)^{|\mathcal{X}|}}$ messages. Keep these. The decoder answers 0 if the old answer was another message. The errors of the kept messages do not change.
2. For two letters the type is fixed by the number of ones, so there are $n + 1 = 1001$ types. The loss is at most $\log 1001 = 9.97$ bits of 500.
3. Let the message $m$ be uniform, and let $X^n$ be its codeword. Let $p_i$ be the law of $X_i$. Each codeword has the type $P$, so the mean of $p_1, \ldots, p_n$ is $P$. By @thm:mutu-data-processing, @thm:cpty-n-letters and part 1 of @thm:mutu-concave-convex,
$$ I(m; Y^n) \le \sum_{i=1}^n I(p_i, W) \le n \, I(P, W) . $$
By @thm:cnvs-fano, $H(m \mid Y^n) \le 1 + e \log M$. The sum of both is at least $\log M$. So $(1 - e) \log M \le n I(P, W) + 1$.
:::

::: solution exr:ccth-linear-distance
1. For $u \ne 0$ the word $uG$ is uniform, as in the proof of @lem:ccth-linear-pairs. By @cor:aepr-ball it has at most $an$ ones with a chance of at most $2^{-n} \, 2^{n h(a)}$. There are fewer than $2^k$ words $u \ne 0$. The union bound gives the claim.
2. We have $k - n (1 - h(a)) \le 1 - n (1 - R - h(a))$. So the bound goes to 1 if $h(a) < 1 - R$. For $R = \frac12$ this means $a < 0.110$, and for $R = \frac14$ it means $a < 0.215$, both rounded.
3. Let $d \ge an$ be the smallest distance of a code with $M \ge 2^{nR}$ words, and let $e = \lceil \frac{an}2 \rceil - 1$. Then $2e + 1 \le d$, because $2e < an \le d$. By @thm:ms-packing-bound, $M \binom ne \le 2^n$. By @lem:aepr-type-class, $\binom ne \ge \frac{2^{n h(e/n)}}{(n + 1)^2}$. So $R + h(\frac en) \le 1 + \frac2n \log (n + 1)$. For $n \to \infty$ we have $\frac en \to \frac a2$, and $h$ is continuous. So $h(\frac a2) \le 1 - R$ if there are such codes for arbitrarily large $n$. This is false by assumption. The limits are twice the numbers of part 2: 0.220 for $R = \frac12$ and 0.429 for $R = \frac14$. A random matrix reaches half of what the packing bound allows.
4. It corrects each pattern with fewer than $0.055 n$ flips, since two words with the distance $d$ have disjoint balls of the radius $\frac{d - 1}2$. By @thm:ccth-linear there are good codes of the rate $\frac12$ for each noise with $h(p) < \frac12$, that is $p < 0.110$. There the channel flips up to about $0.11 n$ bits. So a good code corrects most patterns far beyond the radius for which it can give a guarantee.
:::

::: solution exr:ccth-kappa
1. Choose $\varepsilon > 0$ and $R < C$ with $H + \varepsilon < \kappa R$. Let $T$ be the set of typical words as in the proof of @thm:ccth-separation. It has at most $2^{n (H + \varepsilon)}$ words. For $N = \lfloor \kappa n \rfloor$ uses there are codes with at least $2^{NR}$ messages and maximal errors that go to 0. Here $NR \ge (\kappa n - 1) R \ge n (H + \varepsilon)$ for large $n$. So each word of $T$ has a codeword, and the word error is at most $\mathbb{P}(V^n \notin T) + \mu_N \to 0$.
2. In @eq:ccth-separation-chain the channel carries now at most $NC \le \kappa n C$ bits. So the word error is at least $\frac{\overline H - \kappa C}{\log |\mathcal{V}|} - \frac1{n \log |\mathcal{V}|}$.
3. The entropy is 1.75 and $C = 0.531$. Let $\kappa_0 = \frac{1.75}C$, which is about 3.296. All $\kappa > \kappa_0$ are enough, and for $\kappa < \kappa_0$ the word error stays away from 0.
:::

::: solution exr:ccth-exact-match
1. The bit error is $p$. A word is right with the chance $(1 - p)^n$, so the word error is $1 - (1 - p)^n$, and it tends to 1.
2. Such a code sends $n$ fair bits with $n$ uses, so its rate is 1. By @prop:cnvs-bit-error the bit error $b$ satisfies $1 - h(b) \le C = 1 - h(p)$, so $h(b) \ge h(p)$. Since $h$ increases on $[0, \frac12]$ and $p < \frac12$, we get $b \ge p$.
3. The first bit is wrong with the chance 0.028 and each other bit with $\frac12$. The mean is $\frac{0.028 + 1}3 = 0.343$, much more than 0.1. If the question is the share of wrong bits, the source and this channel fit together without a code, and no delay is needed.
:::

::: solution exr:ccth-own-inverse
All sums are modulo 2.

1. $T_1(u) = (u_0 + u_1, u_1)$ and $T_2(u) = (u_0 + u_1 + u_2 + u_3, \; u_2 + u_3, \; u_1 + u_3, \; u_3)$. Let $x = T_2(u)$. Then $x_0 + x_1 + x_2 + x_3 = u_0 + 2 u_1 + 2 u_2 + 4 u_3 = u_0$. In the same way $x_2 + x_3 = u_1$, $x_1 + x_3 = u_2$ and $x_3 = u_3$.
2. We use induction on $n$. For $n = 1$ the place 0 has $u_0 + u_1$ and the place 1 has $u_1$, so $x_{i_1}$ is the sum of the $u_{j_1}$ with $i_1 \le j_1$. Let $n \ge 2$. The digit $i_1$ says whether $x_i$ is in $T_{n-1}(a)$ or in $T_{n-1}(b)$. Let $l$ be a place with the digits $l_1, \ldots, l_{n-1}$. The bit $a_l$ is the sum of the two $u_j$ with $j_1 = l_1, \ldots, j_{n-1} = l_{n-1}$ and $j_n \ge 0$. The bit $b_l$ is the same sum with $j_n \ge 1$. Both rules say $i_1 \le j_n$. By the induction hypothesis $x_i$ is the sum of the $a_l$ or $b_l$ with $i_2 \le l_{n-1}, \ldots, i_n \le l_1$. This is the claim.
3. Let $w = T_n(T_n(u))$. By part 2, $w_l$ is a sum of terms $u_j$, and $u_j$ occurs once for each place $i$ with
$$ l_{n + 1 - k} \le i_k \le j_{n + 1 - k} \qquad \text{for } k = 1, \ldots, n . $$
The digits of $i$ can be chosen one by one. If $l$ and $j$ agree in the digit $n + 1 - k$, there is one choice for $i_k$. If the digit is 0 in $l$ and 1 in $j$, there are two choices, and if it is 1 in $l$ and 0 in $j$, there is none. So the number of places $i$ is odd only for $j = l$, and then it is 1. Hence $w_l = u_l$.
:::

::: solution exr:ccth-concave-exponent
1. Let $a = \sum_i a_i$ and $b = \sum_i b_i$. If $a = 0$ or $b = 0$, all products are 0. Otherwise $s^\lambda t^{1 - \lambda} \le \lambda s + (1 - \lambda) t$ for $s, t \ge 0$, because the logarithm is concave. Take $s = \frac{a_i}a$ and $t = \frac{b_i}b$ and add over $i$. This gives $\sum_i (\frac{a_i}a)^\lambda (\frac{b_i}b)^{1 - \lambda} \le \lambda + (1 - \lambda) = 1$.
2. We have $1 + \rho = \lambda (1 + \rho_1) + (1 - \lambda)(1 + \rho_2)$. So $1 - \theta = \frac{(1 - \lambda)(1 + \rho_2)}{1 + \rho}$, and the right side is $\frac\lambda{1 + \rho} + \frac{1 - \lambda}{1 + \rho}$.
3. Let $0 < \lambda < 1$, so $0 < \theta < 1$. By part 2, $p(x) W(y \mid x)^{1/(1 + \rho)}$ is the product of $\big( p(x) W(y \mid x)^{1/(1 + \rho_1)} \big)^\theta$ and $\big( p(x) W(y \mid x)^{1/(1 + \rho_2)} \big)^{1 - \theta}$. Part 1 with $\theta$ gives $A_y(\rho) \le A_y(\rho_1)^\theta A_y(\rho_2)^{1 - \theta}$. The power $1 + \rho$ of this is the claim for $A_y$. Add it over $y$, and use part 1 with $\lambda$ for the numbers $A_y(\rho_1)^{1 + \rho_1}$ and $A_y(\rho_2)^{1 + \rho_2}$. So
$$ 2^{-E_0(\rho, p)} \le \big( 2^{-E_0(\rho_1, p)} \big)^\lambda \big( 2^{-E_0(\rho_2, p)} \big)^{1 - \lambda} , $$
that is $E_0(\rho, p) \ge \lambda E_0(\rho_1, p) + (1 - \lambda) E_0(\rho_2, p)$.
4. By @prop:ccth-exponent-positive the function starts at 0 with the derivative $I(p, W)$. A concave function lies below its tangent. So for $R \ge I(p, W)$ the exponent $E_0(\rho, p) - \rho R$ is at most 0 for each $\rho$, and the bound does not go to 0. For $R < I(p, W)$ it is useful.
:::

::: solution exr:ccth-compound
The function $p \mapsto \min_j I(p, W_j)$ is continuous on a closed and bounded set, so the maximum exists.

1. Take an $(n, M)$ code with $M \ge 2$ whose average error is at most $e < 1$ for both channels. The message is uniform. Let $p_i$ be the law of the letter $i$ of its codeword, and let $\bar p$ be the mean of $p_1, \ldots, p_n$. These laws do not depend on the channel. As in @exr:ccth-one-type, for $j = 1, 2$,
$$ (1 - e) \log M \le 1 + \sum_{i=1}^n I(p_i, W_j) \le 1 + n \, I(\bar p, W_j) . $$
Use this for the $j$ with the smaller $I(\bar p, W_j)$. So $(1 - e) \log M \le 1 + n C^*$. If $M \ge 2^{nR}$ with $R > C^*$, then $e \ge 1 - \frac{C^*}R - \frac1{nR}$, and $e$ does not go to 0.
2. Let $0 \le R < R' < C^*$, let $p$ be a law that reaches the maximum, and let $R' < \tau < C^*$. Draw $M = \lceil 2^{nR'} \rceil$ words with independent letters from $p$. Let $i_j(x^n; y^n)$ be the density for $W_j^n$ and its output law $q_j^n$. The word $m$ fits $y^n$ if $i_1(x^n(m); y^n) > n \tau$ or $i_2(x^n(m); y^n) > n \tau$. The decoder takes the smallest $m$ that fits, and it answers 0 if there is none.

   *The right word.* Let the channel be $W_1$. The right word fails with a chance of at most $\mathbb{P}(i_1(X^n; Y^n) \le n \tau)$. The density is a sum of $n$ independent terms with the mean $I(p, W_1) \ge C^* > \tau$, so this goes to 0 by the weak law.

   *A wrong word.* It is independent of $Y^n$. So fix $y^n$. For $j = 1, 2$ with $q_j^n(y^n) > 0$ a random word $\tilde X^n$ from $p$ has
$$ \mathbb{P}\big( i_j(\tilde X^n; y^n) > n \tau \big) \le \sum_{x^n} p(x^n) \, 2^{-n \tau} \, \frac{W_j^n(y^n \mid x^n)}{q_j^n(y^n)} = 2^{-n \tau} . $$
For $q_j^n(y^n) = 0$ the chance is 0. So a wrong word fits with a chance of at most $2 \cdot 2^{-n \tau}$, whatever channel made $y^n$. All wrong words together have at most $2 \cdot 2^{-n (\tau - R')}$.

   *One code for both.* So the mean over the codes of the average error goes to 0 for $W_1$, and in the same way for $W_2$. The mean of the sum of both goes to 0 too. For each $n$ take a code for which this sum, $a_n$, is not larger than its mean. The message $m$ has the two errors $\lambda_m^1$ and $\lambda_m^2$, and $a_n$ is the average of $\lambda_m^1 + \lambda_m^2$. More than half of the messages have a sum of at most $2 a_n$. Keep $\lceil \frac M2 \rceil$ of them, as in expurgation. These are at least $2^{nR}$ for large $n$.
3. Let $g(s)$ be the information over $W_1$ if the letter 1 has the chance $s$. By symmetry $W_2$ gives $g(1 - s)$. The function $g$ is concave by @thm:mutu-concave-convex, so $\min(g(s), g(1 - s)) \le \frac12 (g(s) + g(1 - s)) \le g(\frac12)$. So $C^* = g(\frac12) = h(\frac14) - \frac12 = 0.311$. Each channel for itself has $C = \log \frac54 = 0.322$, the value of the Z-channel. It needs $s = \frac25$ for $W_1$ and $\frac35$ for $W_2$. Not knowing the channel costs 0.011 bits here.
:::

::: solution exr:ccth-polar-gap
1. By @eq:ccth-polar-f one step multiplies $f(z)$ on average by $\frac12 (g(z) + g(1 - z))$ with $g(u) = \sqrt{u + u^2}$. The function $g$ is concave on $[0, 1]$ with $g(0) = 0$ and $g(1) = \sqrt2$. So it lies above its chord, $g(u) \ge \sqrt2 \, u$. The sum is at least $\sqrt2 (z + 1 - z)$, and the factor is at least $\frac{\sqrt2}2 = \frac1{\sqrt2}$. After $n$ steps $\mathbb{E} f(Z_n) \ge 2^{-n/2} f(\alpha) = \sqrt{\frac{\alpha (1 - \alpha)}N}$.
2. The mean of $Z_n$ is $\alpha$, so $\sum_i (1 - Z_n(i)) = N (1 - \alpha)$ over all places. Therefore
$$ N (1 - \alpha - R) = \sum_i (1 - Z_n(i)) - K = \sum_{i \notin S} (1 - Z_n(i)) - \sum_{i \in S} Z_n(i) . $$
Let $\varphi(z) = z (1 - z) = f(z)^2$. It is at most $1 - z$ and at most $z$. So the sum of all $\varphi(Z_n(i))$ is at most $\sum_{i \notin S} (1 - Z_n(i)) + \sum_{i \in S} Z_n(i) \le N (1 - \alpha - R) + 2 \delta$. This means
$$ 1 - \alpha - R \ge \mathbb{E} \varphi(Z_n) - \frac{2 \delta}N . $$
A square has a mean of at least the square of the mean, so by part 1 $\mathbb{E} \varphi(Z_n) \ge (\mathbb{E} f(Z_n))^2 \ge \frac{\alpha (1 - \alpha)}N$.
3. We compute
$$ \varphi(z^2) + \varphi(2z - z^2) = z^2 (1 - z^2) + (2z - z^2)(1 - z)^2 = z (1 - z) \big( z + z^2 + (2 - z)(1 - z) \big) . $$
The bracket is $2 - 2z + 2z^2 = 2 (1 - \varphi(z))$. So the mean of the two values is $\varphi(z)(1 - \varphi(z))$. Since $\varphi(z) \le \frac14$, one step multiplies the mean by at least $\frac34$. So $\mathbb{E} \varphi(Z_n) \ge (\frac34)^n \, \alpha (1 - \alpha)$. With $N = 2^n$ we have $(\frac34)^n = N^{- \log (4/3)}$ and $\log \frac43 = 0.41504 < 0.416$. Put this into the inequality of part 2.
4. For the erasure channel $V = \alpha (1 - \alpha)$. So the codes of @cor:ccth-dispersion have a gap of at most about $\sqrt{\frac{\alpha (1 - \alpha)}N} \, Q^{-1}(\delta)$, of the order $N^{-0.5}$. The gap of a polar code is at least of the order $N^{-0.416}$, and this is larger for long words. For a small gap $g$ a polar code needs a length of at least the order $g^{-2.40}$, since $\frac1{0.416} = 2.40$. For the codes of @cor:ccth-dispersion the order $g^{-2}$ is enough.

   The limit holds for the codes of @sec:ccth-polar that are chosen by the sum of the $Z$. It says something about the true block error $e$ too. If a place in $S$ is lost, the decoder stops, so $Z_n(i) \le e$ for each $i$ in $S$ and $\delta \le RN e$. The gap is then at least $\alpha (1 - \alpha) N^{-0.416} - 2 R e$, which helps if $e$ is much smaller than $N^{-0.416}$. The limit says nothing about a better decoder or another matrix. It is also not sharp: for $\alpha = \frac12$, $n = 20$ and $\delta = 0.001$ it gives 0.00078, and the table in @ex:ccth-polar-speed has the gap 0.042. The method and the factor $\frac34$ are in @hassani2014. With polynomials of a higher degree in place of $\varphi$ the paper gets the exponent $\frac1{3.579} = 0.279$ in place of 0.416.
:::

::: solution exr:ccth-polar-program
The program `examples/P5/coding2/polar.go` has the functions `Erasures`, `Best` and `LostBlocks`. The generator is PCG of the package `math/rand/v2`. It starts with the seeds 9 and 11 for each $K$, and we use $2^{20} = 1{,}048{,}576$ blocks.

| $K$ | sum of the $Z$ | largest $Z$ | share of lost blocks |
| --- | --- | --- | --- |
| 300 | 0.000428 | 0.0000359 | 0.000434 |
| 350 | 0.0227 | 0.00161 | 0.0218 |
| 400 | 0.421 | 0.0195 | 0.309 |

1. The sums are in the second column.
2. For $K = 300$ we count 455 lost blocks, a share of 0.000434. The sum 0.000428 is an upper bound for the exact error, not for the measured share. This share has a random error of about $\sqrt{0.0004 / 2^{20}} = 0.00002$, and the two numbers agree within it.
3. The union bound counts a block twice if two of its places are lost. For a small sum this is rare, and the sum is a good estimate. For $K = 400$ several places are often lost together, and the bound is too large by about a third.
:::

::: solution exr:ccth-lean-step
Let $\varphi = z (1 - z)$, and let $s$ and $t$ be the two roots. Then $s^2 + t^2 = 2 - 2 \varphi$ and $s^2 t^2 = z (1 - z)(1 + z)(2 - z) = \varphi (2 + \varphi)$. We claim $s t \le \frac12 + \varphi$. The square of this is $2 \varphi + \varphi^2 \le \frac14 + \varphi + \varphi^2$, that is $\varphi \le \frac14$. So $(s + t)^2 \le 2 - 2 \varphi + 1 + 2 \varphi = 3$.

```lean
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic

theorem polar_step (z : ℝ) (h0 : 0 ≤ z) (h1 : z ≤ 1) :
    √(z + z ^ 2) + √((1 - z) + (1 - z) ^ 2) ≤ √3 := by
  have hA : 0 ≤ z + z ^ 2 := by positivity
  have hB : 0 ≤ (1 - z) + (1 - z) ^ 2 := by nlinarith
  have hAB : √(z + z ^ 2) * √((1 - z) + (1 - z) ^ 2) ≤ 1 / 2 + z * (1 - z) := by
    rw [← Real.sqrt_mul hA]
    apply Real.sqrt_le_iff.mpr
    constructor
    · nlinarith
    · nlinarith [sq_nonneg (2 * z - 1)]
  apply Real.le_sqrt_of_sq_le
  nlinarith [Real.sq_sqrt hA, Real.sq_sqrt hB]
```

The simple inequality gives $(s + t)^2 \le 4 - 4 \varphi$, so $s + t \le 2$. Then the factor of one step is only bounded by 1, and the proof of step 2 fails.
:::
