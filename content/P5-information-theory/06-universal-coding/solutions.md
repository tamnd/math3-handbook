---
title: Solutions
---

## Check yourself

::: answer chk:lziv-opening
1. The chances are $\frac12$, $\frac14$, $\frac12$ and $\frac58$, and the product is $\frac5{128}$. It is the same as for 0010 and 1000, since all three texts have three zeros and a one.
2. The count is $k = 0$, which takes 10 bits. There is only one word with no ones, so the second part has $\lceil \log 1 \rceil = 0$ bits. The sum is 10 bits.
3. The reader must compute the same chances, and he knows only the bits before the present one.
:::

::: answer chk:lziv-redundancy
1. The law gives $q^* = \frac1{3 \cdot 2} = \frac16$. The best coin is $\theta = \frac12$ and gives $\frac14$. The regret is $\log \frac64 = 0.585$.
2. The uniform law itself. Its regret is 0 for each word. For any other law some word has a smaller probability than $2^{-n}$, so its regret is positive.
3. For each word and each law $p$ in $\mathcal{P}$ we have $q(x^n) \ge \frac1M p(x^n)$. So $\log \frac{p(x^n)}{q(x^n)} \le \log M$.
:::

::: answer chk:lziv-kt
1. The estimator gives $\frac{1/2}6 = \frac1{12}$. The rule that adds 1 gives $\frac17$.
2. $\kappa(2, 2) = \frac{(\frac12 \cdot \frac32)^2}{4!} = \frac3{128}$. There are six such texts, and together they get $\frac{18}{128} = \frac9{64}$.
3. Half of the bits are 1. So without contexts the cost is $1000$ bits plus a regret of about 5.3 bits, in all about 1005 bits. With $k = 1$ the first bit costs 1 bit. After a 0 there is always a 1, 500 times, and after a 1 always a 0, 499 times. By @eq:lziv-kt-zeros each of the two lists costs about $\frac12 \log (500 \pi) = 5.3$ bits. The sum is about 12 bits.
:::

::: answer chk:lziv-price
1. For $n = 1$ the count $K$ is the bit itself, so the redundancy is $\log 2 - h(\theta) = 1 - h(\theta)$. It is largest for $\theta = 0$ and $\theta = 1$, where it is 1 bit.
2. If the redundancy were below a number $r$ for all coins, the mean would be below $r$ too.
3. The law $q$ is at least half of each of the two laws. So it pays at most 1 bit at $\theta = 0.3$, and at most $\frac12 \log n + 2$ bits at each other coin.
:::

::: answer chk:lziv-parsing
1. The phrases are $0 \mid 01 \mid 011 \mid 1 \mid 010$, and the pairs are $(0, 0), (1, 1), (2, 1), (0, 1), (2, 0)$.
2. The pointer has $\lceil \log 200 \rceil = 8$ bits and the letter has $\lceil \log 26 \rceil = 5$ bits, in all 13 bits.
3. A new phrase is one letter longer than some phrase before it. So phrase $j$ has at most $j$ letters, and this also holds for an old last phrase. This gives $n \le 1 + 2 + \cdots + c = \frac{c (c + 1)}2 < \frac{(c + 1)^2}2$.
:::

::: answer chk:lziv-optimal
1. For $k = 0$ all phrases have the same empty state, and all seven are new. Two phrases have the length 1, four have the length 2, and one has the length 3. The sum is $2 \log 2 + 4 \log 4 + 0 = 10$.
2. In the first step. The frequency of each word of $k + 1$ letters must tend to its probability.
3. The model with $Q(0) = 1$. The proposition says $c \log c \le n \eta_0(n)$. The left side is about $\sqrt{2n} \log \sqrt{2n}$, which is far smaller than $n \eta_0(n)$ for large $n$.
:::

::: answer chk:lziv-recurrence
1. By Kac's lemma it is $\frac1{0.01} = 100$.
2. $E(1) = 1$, $E(2) = 0100$, $E(3) = 0101$ and $E(4) = 01100$.
3. $R = 1$. The reader copies the letter that stands one place back. After the first copy this is the letter that he wrote one step before, so he can go on.
:::

## Exercises

::: solution exr:lziv-cut
The phrases are $0 \mid 00 \mid 1 \mid 10 \mid 100 \mid 1$, and the last one is old. The pairs are
$$ (0, 0), (1, 0), (0, 1), (3, 0), (4, 0), (3, \cdot) . $$
The pointers have 0, 1, 2, 2, 3 and 3 bits. The code word is 0, 10, 001, 110, 1000, 011 without the commas. It has $11 + 5 = 16$ bits.
:::

::: solution exr:lziv-decode
1. The phrases are $a$, $ab$, $b$, $aba$, $abab$, $b$, so the text is $aabbabaababb$.
2. The first phrase is the letter 1. The next pointer has one bit, 1, and the letter is 0. This gives 10. Then come the pointer 01 and the letter 1, so 11. Then come the pointer 00 and the letter 0, so 0. Now there are 6 letters. The pointer 011 means 11, and the letter 1 gives 111. The text is 110110111, and it has 9 bits.
:::

::: solution exr:lziv-by-hand
For 001 the chances are $\frac12$, $\frac34$ and $\frac{1/2}3 = \frac16$. For 010 they are $\frac12$, $\frac14$ and $\frac{3/2}3 = \frac12$. For 100 they are $\frac12$, $\frac14$ and $\frac12$. Each product is $\frac1{16}$.

The best coin has the chance $\frac13$ for a 1. The regret is $4 - 3 h(\frac13) = 4 - 2.755 = 1.245$. The bound is $\frac12 \log 3 + 1 = 1.792$.
:::

::: solution exr:lziv-zeros
We have $\kappa(n, 0)^2 = \prod_{i=1}^n \frac{(2i - 1)^2}{(2i)^2}$.

For the lower bound use $(2i - 1)^2 = 4i(i - 1) + 1 \ge 4 i (i - 1)$ for $i \ge 2$. These factors are at least $\frac{i - 1}i$, and their product is at least $\frac1n$. The factor for $i = 1$ is $\frac14$.

For the upper bound use $(2i)^2 \ge (2i - 1)(2i + 1)$. Each factor is at most $\frac{2i - 1}{2i + 1}$, and the product of these numbers is $\frac1{2n + 1}$.

The best coin for the text gives it the probability 1, so the regret is $-\log \kappa(n, 0)$. It lies between $\frac12 \log (2n + 1)$ and $\frac12 \log (4n) = \frac12 \log n + 1$.
:::

::: solution exr:lziv-round
1. The logarithm is concave, so by @thm:jensen
$$ D(p \,\Vert\, q) \le \log \Big( \frac{t^2}\theta + \frac{(1 - t)^2}{1 - \theta} \Big) = \log \Big( 1 + \frac{(t - \theta)^2}{\theta (1 - \theta)} \Big) , $$
and $\log(1 + z) \le z \log e$.

2. Let $t = \frac kn$. The code for the coin $\theta_j$ pays $n D(p \,\Vert\, q)$ bits more than the best coin. Each $t$ in $[0, 1]$ has a $\theta_j$ with $\lvert t - \theta_j \rvert \le \frac1{2M} \le \frac1{2 \sqrt n}$. So the cost of the rounding is at most $n \log e \cdot \frac1{4n} \cdot \frac1{\theta_j (1 - \theta_j)}$.

For $n = 1000$ we have $M = 32$, and the number $j$ takes 5 bits. The nearest value to 0.1 is $\theta_4 = \frac{3.5}{32} = 0.109$. The rounding costs $1000 \cdot D = 0.67$ bits, and the bound is 3.70. So the extra cost is 5.67 bits. For a fixed $t$ between 0 and 1 the whole price is $\log M = \frac12 \log n$ plus a bounded number.

3. The nearest value is $\theta_1 = \frac1{2M}$. The text costs $n \log \frac1{1 - 1/(2M)}$ bits, about $\frac{\sqrt n}2 \log e$. For $n = 1000$ this is 22.7 bits. The grid is too coarse near the ends. A grid that is finer there, for example $\theta_j = \sin^2 \frac{\pi (j - 1/2)}{2M}$, repairs this.
:::

::: solution exr:lziv-letters
1. Let the source have the chances $p_1, \ldots, p_m$. Question $i$ is asked when the letter is not one of $1, \ldots, i - 1$, and under the source its answer is yes with the chance $r_i = \frac{p_i}{p_i + \cdots + p_m}$. (If the denominator is 0 and the source gives the text a positive probability, the question is never asked.) The probability of a letter is the product of the chances of its answers. So the cost of the text under the source is the sum over $i$ of the costs of the answers to question $i$ for the coin $r_i$.

Let question $i$ be asked $n_i \le n$ times. If $n_i \ge 1$, by @thm:lziv-kt its estimator pays at most $\frac12 \log n_i + 1$ bits more than the coin $r_i$. If $n_i = 0$, there is no cost. There are $m - 1$ questions, so the sum is at most $(m - 1)(\frac12 \log n + 1)$.

2. The denominators are $\frac m2, 1 + \frac m2, \ldots, n - 1 + \frac m2$ for a text of $n$ letters, in each order. The numerators of the letter $a$ are $\frac12, \frac32, \ldots, n_a - \frac12$ in this order, where $n_a$ is its count in the text. So the product depends on the counts only.
:::

::: solution exr:lziv-rule-one
1. The best coin gives the text the probability 1. The estimator has the regret $-\log \kappa(n, 0)$, about $\frac12 \log (\pi n)$. The other rule gives $\frac1{n + 1}$, so its regret is $\log (n + 1)$, nearly twice as much.

2. Let $a$ and $b$ be the counts. We have $\frac12 \cdot \frac32 \cdots (a - \frac12) = \frac{(2a)!}{4^a a!}$. With the value of $q^*$ in @eq:lziv-uniform-mixture
$$ \frac{\kappa(a, b)}{q^*} = \frac{(2a)! \, (2b)!}{4^n a! \, b! \, n!} \cdot \frac{(n + 1)!}{a! \, b!} = (n + 1) \, \binom{2a}a 4^{-a} \, \binom{2b}b 4^{-b} . $$
By @thm:stirling $\binom{2a}a 4^{-a} \sim \frac1{\sqrt{\pi a}}$ for $a \to \infty$. So the quotient tends to $\frac1{\pi \sqrt{t (1 - t)}}$. The rule that adds 1 is better if the quotient is below 1, that is, if $t (1 - t) > \frac1{\pi^2}$. The roots of $t (1 - t) = \frac1{\pi^2}$ are 0.114 and 0.886. So the rule that adds 1 wins between them. The text of @sec:lziv-opening has $t = 0.1$, a little outside, and there the estimator wins by 0.08 bits.
:::

::: solution exr:lziv-one-letter
1. The phrases of the zeros have $1, 2, 3, \ldots$ letters, and the last one may be shorter and old. So $c$ is the least number with $1 + 2 + \cdots + c \ge n$. This says $c^2 + c \ge 2n$, so $c \ge \frac{\sqrt{8n + 1} - 1}2$. For any text phrase $j$ has at most $j$ letters, by the third answer for @sec:lziv-parsing. So $\frac{c (c + 1)}2 \ge n$ holds for each text.

2. Since $\sqrt{8n + 1} \le \sqrt{8n} + 1$, we have $c < \sqrt{2n} + 1$. With two letters in the alphabet @eq:lziv-length gives a cost of at most $\frac{\sqrt{2n} + 1}n \big( \log (\sqrt{2n} + 1) + 2 \big)$ for each letter, and this tends to 0.
:::

::: solution exr:lziv-period
1. For each length there are only two different words in the text, one that starts with 0 and one that starts with 1. Let $c'$ be the number of phrases without the last one if it is old. These words are different, so their lengths have at least the sum $1 + 1 + 2 + 2 + \cdots$ with $c'$ terms. For $c' = 2j$ the sum is $j (j + 1)$, and for $c' = 2j + 1$ it is $(j + 1)^2$. Both are larger than $\frac{c'^2}4$. So $c' < 2 \sqrt n$ and $c < 2 \sqrt n + 1$. By @eq:lziv-length the cost for each letter tends to 0. The entropy rate is 0 too, since $H(X^n) = 1$.

2. The number of ones is $\frac n2$ or $\frac{n \pm 1}2$. The regret is at least 0, so the cost is at least $n \, h(\frac kn)$, and this is $n (1 - o(1))$. It is about 1 bit for each letter.
:::

::: solution exr:lziv-clock
1. The uniform law is stationary: each hour is reached from its two neighbours with the chances $p$ and $1 - p$. The chain is irreducible, so with this start it is an ergodic source (@prop:aepr-chains-ergodic). By @thm:lziv-kac the mean time is 12 for each hour, whatever $p$ is. The walker forgets the time before his start, so the mean from a fixed start is 12 as well.

2. After a 0 the next letter is 0 with the chance 0.9. Otherwise the chain waits in the state 1, and $\mathbb{P}(R = r \mid X_1 = 0) = 0.1 \cdot 0.6^{r - 2} \cdot 0.4$ for $r \ge 2$. The mean is $0.9 + 0.1 \cdot (1 + \frac1{0.4}) = 1.25$. Kac's lemma gives $\frac1{0.8} = 1.25$.
:::

::: solution exr:lziv-integers
1. The reader reads $d$ and then knows the number $d - 1$ of the digits that follow. With $d = \lfloor \log k \rfloor + 1 \le 1 + \log k$ and @eq:lziv-integers for $d$ the length is at most
$$ \log k + \log (1 + \log k) + 2 \log \big( 1 + \log (1 + \log k) \big) + 1 . $$

2. By @thm:srcd-mcmillan $\sum_k 2^{-\ell(k)} \le 1$ for a uniquely decodable code. If $\ell(k) \le \log k + c$, then $2^{-\ell(k)} \ge 2^{-c} \cdot \frac1k$. The sum of the numbers $\frac1k$ is infinite (@prop:harmonic-diverges).

3. Now $2^{-\ell(k)} \ge 2^{-c} \cdot \frac1{k \log k}$ for $k \ge 2$. The numbers $\frac1{k \log k}$ fall. By @prop:ser-condensation their sum is finite exactly if the sum of $2^j \cdot \frac1{2^j j} = \frac1j$ over $j \ge 1$ is finite, and it is not.
:::

::: solution exr:lziv-betting
1. Let $q_i(x_i)$ be the part of the money on the bit that comes. The money is multiplied by $2 q_i(x_i)$. After $n$ bits it is $2^n \prod_i q_i(x_i)$. The parts may depend on the bits before, and before each bit they have the sum 1. So their product is a law $q$ on $\{0, 1\}^n$, by adding over the last bit first. The logarithm of the money is $n - \log \frac1{q(x^n)}$.

2. The cost of the text is 474.31 bits, so the logarithm is 525.69. The money doubles 525.69 times in effect. A player who knows the chance 0.1 from the start doubles 531.00 times.
:::

::: solution exr:lziv-orders
1. We have $q(x^n) \ge 2^{-j-1} q_j(x^n)$. Take the logarithm of 1 over both sides.

2. Let the source be stationary, let $k \ge 0$, and let $Q(\cdot \mid s)$ be the conditional law of $X_{k+1}$ given $X^k = s$. By part 1 and @prop:lziv-contexts the cost under $q$ is at most
$$ \sum_{i=k+1}^n \log \frac1{Q(X_i \mid X_{i-k} \ldots X_{i-1})} + 2k + 1 + 2^k \Big( \frac12 \log n + 1 \Big) . $$
The source is stationary, so the mean of each term of the sum is $H(X_{k+1} \mid X^k)$. The arithmetic code adds at most 2 bits. Divide by $n$. The upper limit of the mean cost for each letter is at most $H(X_{k+1} \mid X^k)$. This holds for each $k$, and by @thm:aepr-rate-exists these numbers fall to $\overline H$. The lower bound $\overline H$ holds for each code, as we saw after @def:lziv-universal.

3. After the bits $x^i$ the next bit is 1 with the chance
$$ \frac{\sum_j 2^{-j-1} q_j(x^i 1)}{\sum_j 2^{-j-1} q_j(x^i)} . $$
This is a mean of the chances that the estimators give, with the weights $2^{-j-1} q_j(x^i)$. An order that has guessed well so far gets a large weight. The sum is finite in effect: all orders $j > i$ have given the chance $\frac12$ to each bit and give it to the next one too, so they form one term with the weight $2^{-i-1} \cdot 2^{-i}$.
:::

::: solution exr:lziv-return
1. The blocks of $n$ letters at the places $1, 2, \ldots$ are a stationary source, and $R_n$ is the time until the first block comes back. By @thm:lziv-kac $\mathbb{E}(R_n \mid X^n = w) \le \frac1{p(w)}$. Markov's inequality (@thm:markov-inequality) gives
$$ \mathbb{P}\Big( R_n > \frac{2^{n \varepsilon}}{p(w)} \,\Big|\, X^n = w \Big) \le 2^{-n \varepsilon} $$
for each $w$. Take the mean over $w$.

2. The event says $X_{r + i} = X_i$ for $i = 1, \ldots, n$. Go through the letters $X_{r+1}, X_{r+2}, \ldots, X_{r+n}$ in this order. When all letters before $X_{r+i}$ are known, $X_i$ is known, and $X_{r+i}$ is independent of them. So it is equal to $X_i$ with the chance at most $\lambda$. The product of $n$ such factors is at most $\lambda^n$. Since $H > 0$, at least two letters have a positive chance, and $\lambda < 1$. This works for all $r \ge 1$.

3. *Upper side.* By @thm:aepr-iid $\frac1n \log \frac1{p(X^n)} \to H$ in probability. With part 1 the probability of $\frac1n \log R_n > H + 2 \varepsilon$ tends to 0.

*Lower side.* Let $0 < 2 \varepsilon < H$, and let $G_n$ be the event $p(X^n) \le 2^{-n (H - \varepsilon)}$. Its probability tends to 1. For $r \ge n$ the block at the place $r + 1$ is independent of $X^n$, so
$$ \mathbb{P}\big( G_n, \ X_{r+1} \ldots X_{r+n} = X^n \big) = \sum_w p(w)^2 \le 2^{-n (H - \varepsilon)} , $$
where the sum runs over the words with $p(w) \le 2^{-n(H - \varepsilon)}$. Add this over the numbers $r$ from $n$ to $2^{n (H - 2 \varepsilon)}$, and use part 2 for $r < n$. So
$$ \mathbb{P}\big( G_n, \ R_n \le 2^{n (H - 2 \varepsilon)} \big) \le n \lambda^n + 2^{-n \varepsilon} \to 0 . $$
:::

::: solution exr:lziv-long
1. At the start of a word $w$ in the list all shorter words have occurred as phrases, and $w$ has not. So the shortest new word that starts there is $w$. There are $2^j$ words of $j$ bits, so
$$ c = \sum_{j=1}^k 2^j = 2^{k+1} - 2 , \qquad n = \sum_{j=1}^k j \, 2^j = (k - 1) \, 2^{k+1} + 2 . $$

2. We have $\log c = k + 1 + \log (1 - 2^{-k})$. For $0 \le z \le \frac12$ the concave function $\log (1 - z)$ is at least $-2z$. So $c \log c \ge c (k + 1) - c \, 2^{1 - k} > c (k + 1) - 4$. Then
$$ c \log c - n > (k + 1) 2^{k+1} - 2 (k + 1) - 4 - (k - 1) 2^{k+1} - 2 = 2^{k+2} - 2k - 8 . $$
For $k = 2$ this is 4, and it grows with $k$. For example, $k = 2$ gives $n = 10$, $c = 6$ and $c \log c = 15.5$. Since $c (k + 1) \ge c \log c > n$ and $\frac{c (k + 1)}n \to 1$, also $\frac{c \log c}n \to 1$.

3. The model of order 0 with the chances $\frac12, \frac12$ has the cost $n$ on each text. So any number in the place of $\eta_0(n)$ is at least
$$ \frac{c \log c - n}n > \frac{2^{k+2} - 2k - 8}{(k - 1) 2^{k+1} + 2} . $$
Multiply by $\log n$, which is $k + 1 + \log(k - 1)$ up to a term that tends to 0. The product tends to 2 for $k \to \infty$. So it is larger than $2 - \varepsilon$ for infinitely many $n$.
:::

::: solution exr:lziv-best-law
1. By @eq:lziv-best-coin the best coin gives the word $x^n$ with $k$ ones the probability $2^{-n h(k/n)}$. The sum of these numbers over all words is $S_n$. So $q(x^n) = \frac{2^{-n h(k/n)}}{S_n}$ is a law, and its regret is $\log S_n$ for each word. Any other law has a smaller value than $q$ at some word, and there its regret is larger than $\log S_n$.

2. Write $j! = s_j \sqrt{2 \pi j} \, (\frac je)^j$ for $j \ge 1$. By @thm:stirling $s_j \to 1$. For $1 \le k \le n - 1$ the powers cancel, and
$$ \binom nk 2^{-n h(k/n)} = \frac{s_n}{s_k s_{n-k}} \, \sqrt{\frac n{2 \pi k (n - k)}} = \frac{s_n}{s_k s_{n-k}} \cdot \frac1{\sqrt{2 \pi n}} \, f\Big( \frac kn \Big) , \qquad f(t) = \frac1{\sqrt{t (1 - t)}} . $$

First we leave out the numbers $s$. The function $f$ falls on $(0, \frac12]$ and rises on $[\frac12, 1)$. So we can compare the sum $\frac1n \sum_{k=1}^{n-1} f(\frac kn)$ with the integral, interval by interval. It is at most $\int_0^1 f$, and at least $\int_{1/n}^{1 - 1/n} f$ minus the term $\frac1n \max(f)$ over the intervals next to $\frac12$, which tends to 0. So it tends to $\int_0^1 f(t) \, dt = \pi$, a value from the proof of @prop:lziv-kt-product. Hence
$$ \frac1{\sqrt{2 \pi n}} \sum_{k=1}^{n-1} f\Big( \frac kn \Big) \sim \frac{\pi n}{\sqrt{2 \pi n}} = \sqrt{\frac{\pi n}2} . $$

Now let $\varepsilon > 0$. There is a number $K$ such that $\frac{s_n}{s_k s_{n-k}}$ lies between $1 - \varepsilon$ and $1 + \varepsilon$ for all $n$ and $k$ with $K \le k \le n - K$. The other terms of $S_n$ are at most $2K$ many. Each of them is a probability of one count, so it is at most 1. The same terms without the numbers $s$ are bounded too. So they change the sum by a bounded number, while $\sqrt{\pi n/2} \to \infty$. This gives $S_n \sim \sqrt{\pi n/2}$, and the logarithm is the claim.

3. $S_2 = 1 + 2 \cdot \frac14 + 1 = \frac52$, so the best largest regret is $\log \frac52 = 1.322$. The estimator has $\kappa(2, 0) = \frac38$ and $\kappa(1, 1) = \frac18$. Its regrets are $\log \frac83 = 1.415$ and $\log 8 - 2 = 1$, so its largest regret is 1.415.

For $n = 1000$ we get $\log S_n = 5.333$, and $\frac12 \log (500 \pi) = 5.309$. This law is good, but its values for texts of length $n$ and $n + 1$ do not fit together, so it cannot be used letter by letter when $n$ is not known. Xie and Barron study such laws in detail [@xiebarron2000].
:::

::: solution exr:lziv-files
We used the functions `Parse`, `CodeLength` and `Cost` in `examples/P5/universal/`, and `Chain(1, 100000)` for the second file. The table has bits for each byte. The columns 0 to 3 are the estimators with the start value $\frac12$.

| File | Bytes | Phrases | Lempel-Ziv | 0 | 1 | 2 | 3 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| numbers | 108,894 | 20,036 | 3.931 | 3.357 | 3.241 | 3.629 | 4.940 |
| chain | 100,000 | 5622 | 1.099 | 0.735 | 0.591 | 0.609 | 0.638 |
| products | 144,696 | 22,317 | 3.321 | 3.525 | 2.833 | 2.768 | 3.396 |

With the start value $\frac1{32}$ the estimators give:

| File | 0 | 1 | 2 | 3 |
| --- | --- | --- | --- | --- |
| numbers | 3.346 | 3.161 | 3.200 | 3.900 |
| chain | 0.722 | 0.569 | 0.571 | 0.575 |
| products | 3.517 | 2.756 | 2.402 | 2.441 |

Each estimator must learn that most of the 256 bytes do not occur. With the start value $\frac12$ the bytes that never come hold between 121 and 127 counts together at the start of each context, and long contexts repeat this price many times. The value $\frac1{32}$ makes it smaller. For the chain the order 1 is the right one, and with $\frac1{32}$ it reaches the rate 0.569. The Lempel-Ziv code pays 8 bits for each new letter and loses more here. All numbers from 1 to 20000 in order have a short description, but no code in the table finds it, since none of them can count.
:::

::: solution exr:lziv-lean-order
Two texts are permutations of each other if we can reach one from the other by exchanges of neighbours. The type `List.Perm` has a case for each kind of step. For an exchange of two different bits both products contain the same three factors, and `ring` compares them. The counts $a$ and $b$ must be free in the induction, since they change when a bit is read.

```lean
import Mathlib.Data.List.Perm.Basic
import Mathlib.Tactic

def kt : ℕ → ℕ → List Bool → ℚ
  | _, _, [] => 1
  | a, b, false :: x => (a + 1 / 2) / (a + b + 1) * kt (a + 1) b x
  | a, b, true :: x => (b + 1 / 2) / (a + b + 1) * kt a (b + 1) x

theorem kt_perm {x y : List Bool} (h : x.Perm y) (a b : ℕ) :
    kt a b x = kt a b y := by
  induction h generalizing a b with
  | nil => rfl
  | cons c _ ih => cases c <;> simp only [kt, ih]
  | swap c d x =>
    cases c <;> cases d <;> simp only [kt] <;> push_cast <;> ring
  | trans _ _ ih₁ ih₂ => rw [ih₁, ih₂]

example : kt 0 0 [false, false, true, false] = 5 / 128 := by norm_num [kt]
```
:::
