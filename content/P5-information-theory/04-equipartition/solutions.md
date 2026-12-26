---
title: Solutions
---

## Check yourself

::: answer chk:aepr-opening
1. The word of zeros is $9^{100}$ times more likely than the other word. But $100$ ones have the probability $0.0420$, and $0$ ones have $1.7 \cdot 10^{-46}$.
2. All $2^{1000}$ words have the same probability. So $0.898 \cdot 2^{1000}$ words are needed, which is $2^{999.8}$. Nothing can be saved.
3. It is $2^{464.4} \cdot 2^{-469.0}$, the number of words with $100$ ones times the probability of each. So it is the probability of exactly $100$ ones, about $0.042$.
:::

::: answer chk:aepr-theorem
1. The condition is $\frac{0.6875}{n \cdot 0.01} \le 0.01$, so $n \ge 6875$.
2. With one letter $p(X^n) = 1$, and both sides are $0$ for all $n$. For the uniform law on $6$ letters $p(x^n) = 6^{-n}$ for each word, so the quotient is $\log 6 = 2.585$ for each $n$, without any error.
3. For each word $q(x^n) = 2^{-n}$, so the limit is $1$. And $H(p) = 0.469$ and $D(p \,\Vert\, q) = \log 2 - H(p) = 0.531$ have the sum $1$.
:::

::: answer chk:aepr-typical
1. Each word has the probability $\lvert \mathcal{X} \rvert^{-n}$, so its exponent for each letter is $\log \lvert \mathcal{X} \rvert = H(p)$. The difference is $0$ for each word.
2. There are at most $2^{2n}$ stored numbers, so at most $2^{2n}$ words come back without an error. Since $2 < 2.1$, this is less than $N_n(\delta)$ for each fixed $\delta < 1$ and all large $n$. So the error probability tends to $1$.
3. For two events $\mathbb{P}(A \cap T) \ge \mathbb{P}(A) + \mathbb{P}(T) - 1$. Put in $1 - \delta$ and $1 - \frac V{n \varepsilon^2}$.
:::

::: answer chk:aepr-speed
1. It is $\sqrt{687.5} \cdot 2.326 = 61.0$ bits. So about $1811$ bits are needed in place of $1750$.
2. For $\delta = 0.01$ we have $Q^{-1}(\delta) > 0$, so the source with the larger varentropy needs more bits. For $\delta = 0.99$ the number $Q^{-1}(\delta)$ is negative, and this source needs fewer.
3. The proof divides by $\sqrt{nV}$, and the central limit theorem needs a positive variance.
:::

::: answer chk:aepr-types
1. There are $\binom{n + 2}2$ types, by @thm:stars-and-bars. The class has $\binom42 = 6$ words.
2. The type $P$ has the mass $1$ at the letter $6$, so $H(P) = 0$, and $D(P \,\Vert\, q) = \log 6$ for the fair die. The class has one word, and its probability is $6^{-n} = 2^{-n \log 6}$. The exponent is $\log 6 = 2.585$.
3. For $a > \frac12$ the quotient $\frac a{1 - a}$ is larger than $1$, so $\bigl( \frac a{1-a} \bigr)^k \ge \bigl( \frac a{1-a} \bigr)^{an}$ is false for $k < an$. The bound $2^n$ always holds. It is good, since for $a \ge \frac12$ the sum contains at least half of all words.
:::

::: answer chk:aepr-rate
1. After one step the place in the block is uniform again, so the law of the next letters is the same. The chance of a $1$ is $\frac23$, and $H(X_1) = h(\frac13) = 0.918$. After $0$ the next letter is $1$. After $1$ it is $1$ or $0$ with equal chances. So $H(X_2 \mid X_1) = \frac23$. From the first two letters we know the place, so $H(X_n \mid X^{n-1}) = 0$ for $n \ge 3$, and $\overline H = 0$.
2. $0 \le \overline H \le 1.2$. The block $X^{10}$ has at most $1.5 + 9 \cdot 1.2 = 12.3$ bits and at least $H(X_1) + H(X_2 \mid X_1) = 2.7$ bits.
3. A shift of $Y$ by one place is a shift of $X$ by two places, and it does not change the law. Also $H(Y^n) = H(X^{2n})$, so $\frac1n H(Y^n) = 2 \cdot \frac1{2n} H(X^{2n}) \to 2 \overline H$.
:::

::: answer chk:aepr-markov
1. Each row has the entropy $h(0.25) = 0.811$, so the rate is $0.811$ for each stationary law.
2. All rows $P(x, \cdot)$ with $\pi(x) > 0$ must have the entropy $0$. So from each state that occurs the chain has only one next state. For an irreducible chain this means that it goes round one cycle.
3. Then $Y_1$ gives $X_1$, so both sides are $H(Y_2 \mid Y_1) = H(X_2 \mid X_1)$. The bounds meet at $n = 2$.
:::

::: answer chk:aepr-ergodic
1. It is not ergodic: the frequency of $1$ is $0$ or $1$ and not $\frac12$. But $p(X^n) = \frac12$, so $\frac1n \log \frac1{p(X^n)} = \frac1n \to 0 = \overline H$. So a source without ergodicity can have the equipartition property.
2. The sequence is $0101\ldots$ or $1010\ldots$. The frequency of $0$ tends to $\frac12$, and this is $\mathbb{P}(X_1 = 0)$. The word $01$ starts at every second place, so its frequency tends to $\frac12$, and $\mathbb{P}(X_1 X_2 = 01) = \frac12$.
3. Both coins have the entropy $h(0.1) = 0.469$. A word of the first coin has under the second one a much larger exponent, so the larger term is the one of the coin that was chosen. The limit is $0.469$ with probability one, although the source is not ergodic.
:::

## Exercises

::: solution exr:aepr-four-tosses
Here $H = h(\frac14) = 0.811$. A word with $k$ ones has the exponent $\frac k4 \cdot 2 + (1 - \frac k4) \log \frac43 = 0.415 + 0.396 k$ for each letter. For $k = 0, 1, 2, 3, 4$ this is $0.415$, $0.811$, $1.208$, $1.604$ and $2$.

For $\varepsilon = 0.1$ only $k = 1$ is allowed. The set has the $4$ words $1000$, $0100$, $0010$, $0001$, and its probability is $4 \cdot \frac14 \cdot \frac{27}{64} = 0.422$.

For $\varepsilon = 0.4$ the values $k = 0, 1, 2$ are allowed, since the distances are $0.396$, $0$ and $0.396$. The set has $1 + 4 + 6 = 11$ words and the probability $\frac{81 + 108 + 54}{256} = 0.949$.

The most likely word is $0000$. It belongs to $T_{0.4}^4$ and not to $T_{0.1}^4$.
:::

::: solution exr:aepr-count-types
1. The number of ones can be $0, 1, \ldots, n$, and it determines the type. So there are $n + 1$ types.
2. For $(\frac12, \frac12)$ the class has $\binom{10}5 = 252$ words, and $2^{nH(P)} = 2^{10} = 1024$. For $(\frac15, \frac45)$ it has $\binom{10}2 = 45$ words, and $2^{10 h(0.2)} = 2^{7.219} = 149$. In both cases the quotient is far above the bound $\frac1{121}$ of the lemma.
:::

::: solution exr:aepr-triangle
The columns of the transition matrix also have the sum $1$, so the uniform law is stationary. Each row has the entropy $h(a)$, so $\overline H = h(a)$ by @thm:aepr-markov-rate. This is largest for $a = \frac12$, where it is $1$. It is $0$ for $a = 0$ and $a = 1$, when the walker goes round in one direction.
:::

::: solution exr:aepr-uniform-variance
For the uniform law $\log \frac1{p(X)} = \log k$ always, so $V = 0$. For $(\frac12, \frac14, \frac14)$ the logarithm is $1$ or $2$, each with the chance $\frac12$. So $H = 1.5$ and $V = \frac14$. For $n = 400$ the correction is $\sqrt{100} \cdot 2.326 = 23.3$ bits beside $nH = 600$.
:::

::: solution exr:aepr-graph-walk
1. The stationary law is $\pi(v) = \frac{\deg v}{2m}$ by @ex:markov-graph-walk. The row of $v$ is uniform on $\deg(v)$ neighbours, so its entropy is $\log \deg(v)$. Put both into @eq:aepr-markov-rate.

2. In a star the centre has the degree $m$ and each leaf has the degree $1$. So the rate is $\frac1{2m} m \log m = \frac12 \log m$. Every second step is a free choice of a leaf, and the others are forced.

A path with $m$ edges has $m - 1$ inner vertices of the degree $2$ and two ends of the degree $1$. The rate is $\frac{2(m - 1)}{2m} = 1 - \frac1m$.
:::

::: solution exr:aepr-mean-falls
Let $h_k = H(X_k \mid X^{k-1})$, with $h_1 = H(X_1)$. By the chain rule $H(X^n) = h_1 + \cdots + h_n$. By @eq:aepr-decrease each $h_k$ with $k \le n$ is at least $h_{n+1}$, so $H(X^n) \ge n h_{n+1}$. Hence
$$ n H(X^{n+1}) = n H(X^n) + n h_{n+1} \le n H(X^n) + H(X^n) = (n + 1) H(X^n) . $$
Divide by $n(n + 1)$.

Equality needs $h_1 + \cdots + h_n = n h_{n+1}$, and this means $h_1 = h_2 = \cdots = h_{n+1}$. As in part 3 of @thm:aepr-rate-exists, this holds exactly if $X_1, \ldots, X_{n+1}$ are independent.
:::

::: solution exr:aepr-hoeffding
1. Let $L_i = \log \frac1{p(X_i)}$. With probability one these numbers lie in the interval from $\log \frac1{p_{\max}}$ to $\log \frac1{p_{\min}}$, which has the length $\Delta > 0$. They are independent with the mean $H(p)$. Now @thm:hoeffding for the mean of $L_1, \ldots, L_n$ gives the bound for $\mathbb{P}(\lvert \frac1n \sum L_i - H(p) \rvert \ge \varepsilon)$. The probability outside $T_\varepsilon^n$ is not larger.

2. Here $\Delta = \log 9 = 3.170$, and the exponent is $2n \cdot 0.0025/10.05 = 0.000498 \, n$. The bounds of Hoeffding are $1.22$, $0.166$ and $0.014$. Those of Chebyshev are $0.362$, $0.072$ and $0.036$. For $n = 1000$ Hoeffding's bound says nothing. It becomes better between $n = 5000$ and $n = 10{,}000$, and then it falls much faster.
:::

::: solution exr:aepr-random-box
The logarithm turns the product into a sum: $\ln W_n^{1/n} = \frac1n \sum_{i=1}^n \ln X_i$. The variables $\ln X_i$ are independent with one law. Their mean is $\int_0^1 \ln x \, dx = -1$, and $\mathbb{E} (\ln X_i)^4 = \int_0^1 (\ln x)^4 \, dx = 24$ is finite. So the fourth moment about the mean is finite too, and @thm:strong-law-fourth-moment gives $\frac1n \sum \ln X_i \to -1$ with probability one. The exponential function is continuous, so $W_n^{1/n} \to e^{-1} = 0.368$.

By independence $\mathbb{E} W_n = 2^{-n}$, so a cube with this volume has the side $\frac12$. This is larger. The mean of the volume comes from a few rare boxes that are much larger than the usual ones. The same happens with the mean of $p(X^n)$ in @sec:aepr-theorem.
:::

::: solution exr:aepr-function-rate
1. The source $Y$ is stationary, since its words are functions of the words of $X$. The word $Y^n$ is a function of $X^n$, so $H(Y^n) \le H(X^n)$ by @prop:entr-functions. Divide by $n$ and let $n \to \infty$.

2. Let $S_1, S_2, \ldots$ be independent fair bits, $X_i = (S_i, S_{i+1})$ and $f(s, t) = s$. Then $H(X_1) = 2$ and $H(Y_1) = 1$. The word $X^n$ is the same as $S^{n+1}$, so $H(X^n) = n + 1$, and the rate is $1$. The source $Y$ is $S$ itself, with the rate $1$.
:::

::: solution exr:aepr-golden
The stationary law satisfies $\pi(1) = a \pi(0)$, so $\pi(0) = \frac1{1 + a}$. The row of $0$ has the entropy $h(a)$ and the row of $1$ has the entropy $0$. So the rate is $\frac{h(a)}{1 + a}$.

Let $\varphi = \frac{1 + \sqrt5}2$. Then $\varphi^2 = \varphi + 1$, so $\frac1\varphi + \frac1{\varphi^2} = 1$, and $(\frac1\varphi, \frac1{\varphi^2})$ is a law. By @lem:entr-gibbs for the laws $(1 - a, a)$ and $(\frac1\varphi, \frac1{\varphi^2})$,
$$ h(a) \le (1 - a) \log \varphi + a \log \varphi^2 = (1 + a) \log \varphi . $$
So the rate is at most $\log \varphi = 0.694$. Equality holds exactly for $a = \frac1{\varphi^2} = 0.382$.

The number of words of length $n$ without $11$ is a Fibonacci number and grows like $\varphi^n$. So the best chain uses all of these words nearly equally.
:::

::: solution exr:aepr-exact-type
1. Stirling's formula says $\ln n! = n \ln n - n + \frac12 \ln(2 \pi n) + o(1)$. With $k = an$ and $l = (1 - a)n$, both of which tend to $\infty$, we get
$$ \ln \binom nk = n \ln n - k \ln k - l \ln l + \frac12 \ln \frac{2 \pi n}{2 \pi k \cdot 2 \pi l} + o(1) . $$
The first three terms are $-n(a \ln a + (1 - a) \ln(1 - a))$, and the fraction is $\frac1{2 \pi n a (1 - a)}$. Divide by $\ln 2$ to get the claim. For $n = 1000$ and $a = 0.1$ the formula gives $468.996 - 4.572 = 464.424$. The exact value is $464.423$.

2. The number of ones needs $\lceil \log(n + 1) \rceil$ bits, and the number in the list needs $\lceil \log \binom nk \rceil$ bits. For $k = an$ the sum is $n h(a) + \log n - \frac12 \log n + O(1)$. So this method costs about $\frac12 \log n$ bits more than $n h(\frac kn)$. For all $k$ we have $\log \binom nk \le n h(\frac kn)$ by @lem:aepr-type-class, so it never costs more than $n h(\frac kn) + \log(n + 1) + 2$ bits. It does not need to know the chance of a $1$. For $n = 1000$ and $k = 100$ it takes $10 + 465 = 475$ bits.
:::

::: solution exr:aepr-rate-zero
*Stationary.* Fix $M = m$. The sequence has ones exactly at the places $i$ with $i \equiv U$ modulo $m$, and $U$ is uniform modulo $m$. The shifted sequence $X_2, X_3, \ldots$ has the same form with $U - 1$ modulo $m$, which is uniform too. So for each $m$ the words have the same probability at both starts. The total probability is the sum over $m$ with the weights $2^{-m}$, so it is also the same.

*Rate $0$.* A word of length $n$ is determined by the places of its first and its second $1$, if they exist, because the distance of the two is $M$. So at most $1 + n + \binom n2 \le (n + 1)^2$ words can occur. By @thm:entr-bounds $H(X^n) \le 2 \log(n + 1)$, and $\frac1n H(X^n) \to 0$.

*Always some uncertainty.* Let $n \ge 1$. With positive probability $M = 2n$ and $U = n$, and then the first $n - 1$ letters are $0$ and $X_n = 1$. With positive probability $M = 2n$ and $U = n + 1$ (or $M = 2$ and $U = 0$ for $n = 1$). Then the first $n$ letters are $0$. So given the word of $n - 1$ zeros, $X_n$ takes both values with positive probability, and $H(X_n \mid X^{n-1}) > 0$.
:::

::: solution exr:aepr-graph-rate
1. All values $Q(x, y)$ are $\ge 0$, and $\sum_y Q(x, y) = \frac{\lambda v(x)}{\lambda v(x)} = 1$. They are positive exactly at the edges. The graph has a path from each vertex to each vertex, so the chain is irreducible. Let $\pi$ be its stationary law. For an edge, $\log \frac1{Q(x, y)} = \log \lambda + \log v(x) - \log v(y)$. So the rate is
$$ \sum_{x, y} \pi(x) Q(x, y) \log \frac1{Q(x, y)} = \log \lambda + \sum_x \pi(x) \log v(x) - \sum_y \pi(y) \log v(y) = \log \lambda , $$
where the last sum uses $\sum_x \pi(x) Q(x, y) = \pi(y)$.

2. Let $P$ be the matrix of a chain along the edges, and $\pi$ a stationary law of $P$. If $P(x, y) > 0$, then $Q(x, y) > 0$. By @lem:entr-gibbs for each row, $H(P(x, \cdot)) \le \sum_y P(x, y) \log \frac1{Q(x, y)}$. Multiply by $\pi(x)$ and add. The same calculation as in part 1, now with $\sum_x \pi(x) P(x, y) = \pi(y)$, gives the rate $\le \log \lambda$.

3. Let $A w = \mu w$ with $w \ne 0$, where $\mu$ and $w$ can be complex. Let $c$ be the largest of the numbers $\frac{\lvert w(x) \rvert}{v(x)}$, and let it be attained at $x$. Then $c > 0$, and
$$ \lvert \mu \rvert \, c \, v(x) = \Bigl\lvert \sum_y A(x, y) w(y) \Bigr\rvert \le \sum_y A(x, y) \, c \, v(y) = c \lambda v(x) . $$
So $\lvert \mu \rvert \le \lambda$. In @exr:aepr-golden the edges are $0 \to 0$, $0 \to 1$ and $1 \to 0$. The equations are $v(0) + v(1) = \lambda v(0)$ and $v(0) = \lambda v(1)$, so $\lambda^2 = \lambda + 1$ and $\lambda = \varphi$. The best rate is $\log \varphi$, as we found.
:::

::: solution exr:aepr-universal-exponent
By @eq:aepr-universal, $-\frac1n \log p^n(A_n^c) \ge E - \frac{\lvert \mathcal{X} \rvert}n \log(n + 1)$. So it is enough to find for each $\eta > 0$ a lower bound of $p^n(A_n^c)$ with the exponent $E + 2\eta$.

Since $R < \log \lvert \mathcal{X} \rvert$, there are laws with $H(P) \ge R$, and all divergences from $p$ are finite because $p$ is positive. Let $P^*$ be a law with $H(P^*) \ge R$ and $D(P^* \,\Vert\, p) = E$. Let $r$ be the uniform law and $P_t = (1 - t) P^* + t r$ for $0 < t < 1$. The entropy is concave (@thm:entr-concave), so $H(P_t) \ge (1 - t) R + t \log \lvert \mathcal{X} \rvert > R$. The function $P \mapsto D(P \,\Vert\, p)$ is continuous for a positive $p$. So we can choose $t$ with $D(P_t \,\Vert\, p) < E + \eta$.

For each $n$ there is a type $Q_n$ for the length $n$ with $\lvert Q_n(a) - P_t(a) \rvert \le \frac1n$ for all $a$. To find it, round all $n P_t(a)$ down. The sum is then too small by a whole number less than $\lvert \mathcal{X} \rvert$, and we add $1$ at so many letters. By continuity $H(Q_n) \to H(P_t) > R$ and $D(Q_n \,\Vert\, p) \to D(P_t \,\Vert\, p)$. So for all large $n$ the class $T(Q_n)$ lies in $A_n^c$, and $D(Q_n \,\Vert\, p) < E + 2 \eta$. By part 3 of @lem:aepr-type-class
$$ p^n(A_n^c) \ge p^n(T(Q_n)) \ge (n + 1)^{-\lvert \mathcal{X} \rvert} \, 2^{-n(E + 2\eta)} . $$
So for large $n$ the exponent lies between $E - \eta$ and $E + 3 \eta$, for each $\eta > 0$.
:::

::: solution exr:aepr-zero-variance
1. Each word that can occur has the probability $k^{-n}$, so a set has at least the probability $1 - \delta$ exactly if it has at least $y = (1 - \delta) k^n$ of these words. Hence $N_n(\delta) = \lceil y \rceil$, and $\log y \le \log N_n(\delta) \le \log(y + 1)$. Here $nH(p) = n \log k$, so $\log y = nH(p) + \log(1 - \delta)$. Since $k \ge 2$ we have $y \to \infty$, and $\log(y + 1) - \log y = \log(1 + \frac1y) \to 0$.

2. Suppose that $V(p) > 0$. By @thm:aepr-second-order the difference divided by $\sqrt n$ tends to $\sqrt V \, Q^{-1}(\delta)$. This is not $0$, because $Q^{-1}(\delta) = 0$ only for $\delta = \frac12$. So the difference is not bounded. Hence $V(p) = 0$, and $p$ is uniform on its support by @rem:aepr-zero-variance.

3. For $\delta = \frac12$ the theorem says only that the difference divided by $\sqrt n$ tends to $0$. It does not say whether the difference is bounded. The numbers of @exr:aepr-least-table suggest that it grows like $\log n$ for a biased coin, but we have not proved this.
:::

::: solution exr:aepr-exponential
1. The probability of $X^n = x^n$ and $Y^{n-1} = y^{n-1}$ together is $\pi(x_1) \prod_{i=1}^{n-1} P(x_i, x_{i+1})$ if $f(x_i) = y_i$ for all $i \le n - 1$, and $0$ otherwise. For $j \le n - 1$ let $\beta_j(x)$ be the probability of $Y_j^{n-1} = y_j^{n-1}$ given $X_j = x$, and let $\beta_n(x) = 1$. By the Markov property, given $Y^{n-1} = y^{n-1}$ and $X_1, \ldots, X_i$ with $X_i = x$, the next state is $x'$ with the chance
$$ K_i(x, x') = \frac{P(x, x') \, \beta_{i+1}(x')}{\sum_z P(x, z) \, \beta_{i+1}(z)} . $$
It depends only on $x$, so the states form a chain under this condition. The sum in the denominator is positive for each $x$, because $P$ is positive and $\beta_{i+1}$ is not $0$ everywhere: the word $y^{n-1}$ has a positive probability.

2. The numerator is at least $m \beta_{i+1}(x')$, and the denominator is at most $M \sum_z \beta_{i+1}(z)$. So $K_i(x, x') \ge \theta \nu_i(x')$ with $\nu_i(x') = \frac{\beta_{i+1}(x')}{\sum_z \beta_{i+1}(z)}$, which is a law.

3. All information here is under the condition $Y^{n-1} = y^{n-1}$. If $\theta = 1$, then $K_i(x, \cdot) = \nu_i$, and $X_{i+1}$ is independent of $X_1$. Let $\theta < 1$. Then $K_i(x, \cdot) = \theta \nu_i + (1 - \theta) K'_i(x, \cdot)$, where $K'_i(x, \cdot)$ is a law. So we can produce $X_{i+1}$ in two steps. First $X_i$ passes an erasure channel, which replaces it by $e$ with the chance $\theta$. The result is $Z$. If $Z = e$, we draw $X_{i+1}$ with the law $\nu_i$. Otherwise we draw it with the law $K'_i(Z, \cdot)$. So $X_1 \to X_i \to Z \to X_{i+1}$, and by @thm:mutu-data-processing and @exr:mutu-erasure
$$ I(X_1; X_{i+1}) \le I(X_1; Z) = (1 - \theta) \, I(X_1; X_i) . $$
We start with $I(X_1; X_1) = H(X_1 \mid Y^{n-1} = y^{n-1})$. After $n - 1$ steps $I(X_1; X_n) \le (1 - \theta)^{n-1} H(X_1 \mid Y^{n-1} = y^{n-1})$.

The letter $Y_n$ is a function of $X_n$, so $I(X_1; Y_n) \le I(X_1; X_n)$ under the same condition. Take the mean over the words $y^{n-1}$. Then
$$ H(Y_n \mid Y^{n-1}) - H(Y_n \mid Y^{n-1}, X_1) = I(X_1; Y_n \mid Y^{n-1}) \le (1 - \theta)^{n-1} H(X_1 \mid Y^{n-1}) \le (1 - \theta)^{n-1} H(X_1) . $$
For the noisy view in @sec:aepr-markov we have $m = 0.01$ and $M = 0.81$, so $\theta = 0.012$. The true speed is much better than this bound. The statement is that the speed is exponential.
:::

::: solution exr:aepr-least-table
The function `LogLeast` in `examples/P5/typical/` gives the exact values. The table shows them, and in brackets the amount by which $nH + \sqrt{nV} \, Q^{-1}(\delta)$ is too large.

| $n$ | $nH$ | $\delta = 0.01$ | $\delta = 0.1$ | $\delta = 0.5$ |
| --- | --- | --- | --- | --- |
| $100$ | $46.90$ | $62.86$ ($6.17$) | $54.68$ ($4.41$) | $42.95$ ($3.95$) |
| $200$ | $93.80$ | $118.49$ ($6.60$) | $105.49$ ($5.55$) | $89.36$ ($4.44$) |
| $500$ | $234.50$ | $277.01$ ($6.96$) | $256.07$ ($5.68$) | $229.40$ ($5.10$) |
| $1000$ | $469.00$ | $531.54$ ($7.42$) | $501.11$ ($6.42$) | $463.40$ ($5.60$) |
| $2000$ | $937.99$ | $1029.19$ ($7.74$) | $985.51$ ($6.99$) | $931.89$ ($6.10$) |
| $5000$ | $2344.98$ | $2493.00$ ($8.41$) | $2423.51$ ($7.65$) | $2338.22$ ($6.76$) |

From $n = 500$ to $n = 5000$ the error grows by $1.45$, $1.97$ and $1.66$ bits. The term $\frac12 \log n$ grows by $1.66$. So a good guess for the third term is $-\frac12 \log n$, with an error that stays bounded. For $\delta = 0.5$ the error is $\frac12 \log n + 0.62$ in all rows, up to $0.02$. For the other values the amounts jump a little, because the set usually ends inside a class of words with the same number of ones.
:::

::: solution exr:aepr-lean-choose
Put $p = \frac kn$, which lies strictly between $0$ and $1$. One term of the binomial sum gives $\binom nk p^k (1 - p)^{n - k} \le 1$. And $e^{n h(p)}$ is the inverse of $p^k (1 - p)^{n - k}$, since $np = k$ and $n(1 - p) = n - k$. The first theorem below is the step with one term.

```lean
import Mathlib.Analysis.SpecialFunctions.BinaryEntropy
import Mathlib.Data.Nat.Choose.Sum
import Mathlib.Tactic

/-- One term of the binomial sum is at most the whole sum. -/
theorem choose_term_le_one {n k : ℕ} (hkn : k ≤ n) {p q : ℝ} (hp : 0 ≤ p) (hq : 0 ≤ q)
    (hpq : p + q = 1) : p ^ k * q ^ (n - k) * (n.choose k : ℝ) ≤ 1 := by
  have h := add_pow p q n
  rw [hpq, one_pow] at h
  rw [h]
  have hk : k ∈ Finset.range (n + 1) := Finset.mem_range.mpr (by omega)
  refine Finset.single_le_sum (f := fun m => p ^ m * q ^ (n - m) * (n.choose m : ℝ)) ?_ hk
  intro m _
  exact mul_nonneg (mul_nonneg (pow_nonneg hp _) (pow_nonneg hq _)) (Nat.cast_nonneg _)

theorem choose_le_exp_binEntropy {n k : ℕ} (hk : 0 < k) (hkn : k < n) :
    (n.choose k : ℝ) ≤ Real.exp (n * Real.binEntropy (k / n)) := by
  have hn : (0 : ℝ) < n := by exact_mod_cast hk.trans hkn
  have hk' : (0 : ℝ) < k := by exact_mod_cast hk
  have hkn' : (k : ℝ) < n := by exact_mod_cast hkn
  obtain ⟨p, hp⟩ : ∃ p : ℝ, p = k / n := ⟨_, rfl⟩
  have hp0 : 0 < p := hp ▸ div_pos hk' hn
  have hp1 : 0 < 1 - p := by
    rw [hp, sub_pos, div_lt_one hn]
    exact hkn'
  have hnp : (k : ℝ) = n * p := by
    rw [hp]
    field_simp
  have term := choose_term_le_one hkn.le hp0.le hp1.le (add_sub_cancel p 1)
  have e1 : p ^ k = Real.exp (k * Real.log p) := by
    rw [← Real.log_pow, Real.exp_log (pow_pos hp0 k)]
  have e2 : (1 - p) ^ (n - k) = Real.exp (((n - k : ℕ) : ℝ) * Real.log (1 - p)) := by
    rw [← Real.log_pow, Real.exp_log (pow_pos hp1 _)]
  have weight : p ^ k * (1 - p) ^ (n - k) = Real.exp (-(n * Real.binEntropy p)) := by
    rw [e1, e2, ← Real.exp_add, Nat.cast_sub hkn.le, Real.binEntropy, Real.log_inv,
      Real.log_inv, hnp]
    congr 1
    ring
  rw [← hp]
  rw [weight, Real.exp_neg, inv_mul_le_iff₀ (Real.exp_pos _), mul_one] at term
  exact term
```

For $k = 0$ and $k = n$ both sides are $1$, since Mathlib has $\ln 0 = 0$.
:::
