---
title: Solutions
---

## Check yourself

::: answer chk:entr-opening
1. Ask about the horses with the chances $\frac12$, $\frac14$ and $\frac18$ in this order. The numbers of questions are 1, 2, 3 and 3, and the mean is $\frac12 + \frac24 + \frac38 + \frac38 = 1.75$. The sum has the same terms, so it is 1.75 too.

2. It needs exactly 3 questions for each winner, so 3 on the average. Its first answer is "yes" with the chance $\frac{15}{16}$. This answer is easy to guess, so the question tells little.

3. The answer is "no" with the chance $\frac{15}{16}$. It nearly always leaves the four horses 1 to 4.
:::

::: answer chk:entr-variables
1. Divide the first row by 0.5: the chances of 1, 2 and 3 are 0.6, 0.2 and 0.2.

2. There is only one law, with the chance 1 for the letter $x_0$. The variable is independent of each other variable $Y$, since $\mathbb{P}(X = x_0, Y = y) = \mathbb{P}(Y = y)$.

3. If $p(x^n) = 0$, a beginning $x^{i-1}$ of the word can have the chance 0. Then $p(x_i \mid x^{i-1})$ is not defined.
:::

::: answer chk:entr-entropy
1. $\frac12 \cdot 1 + \frac14 \cdot 2 + \frac18 \cdot 3 + \frac18 \cdot 3 = 1.75$ bits.

2. The left side is $\log 2 = 1$. The right side is $\frac12 \log 4 + \frac12 \log 4 = 2$. The two letters outside the support do not enter the sums, but they take half of the total of $q$.

3. One of the values has the chance 1.

4. Yes. A fair flip has 1 bit. Let a variable have a thousand values. Let one of them have the chance 0.999, and each other value the chance $0.001/999$. The entropy is $0.999 \log \frac1{0.999} + 0.001 \log 999000 = 0.0014 + 0.0199 = 0.021$.
:::

::: answer chk:entr-chain-rule
1. $Y$ is a function of $X$, so $H(Y \mid X) = 0$ and $H(X, Y) = H(X) = \log 6 = 2.585$. Since $H(Y) = 1$, part 1 gives $H(X \mid Y) = 1.585 = \log 3$: given $Y$, three results are equally likely.

2. Yes, by part 1, since $H(Y \mid X)$ is a mean of entropies and so at least 0.

3. Then $X_i$ is a function of $X_1$ for each $i$, and $H(X^n) = 1$ for each $n \ge 1$. The formula of the example agrees, since $h(1) = 0$.
:::

::: answer chk:entr-conditioning
1. The left side is $H(X \mid Y) = 0$, and the right side is $H(X) = 1$.

2. No. Then the mean $H(X \mid Y)$ would be larger than $H(X)$, against @thm:entr-conditioning.

3. The square is one-to-one on the support exactly if $-1$ and $1$ are not both in the support. So the condition is $p(-1) = 0$ or $p(1) = 0$.

4. No. Independent flips have the entropy $1 + 1 = 2$ (@cor:entr-subadditivity).
:::

::: answer chk:entr-axioms
1. Take the one letter and the eight others as two groups: $H = 1 + \frac12 \cdot 0 + \frac12 \log 8 = 2.5$.

2. The law of the groups is the sure law on one letter, and so is the law inside the group. So $F = F + 1 \cdot F$ for this value $F$, and $F = 0$.

3. Continuity. The law $(1 - t, t)$ has the value $\log 2 = 1$ for each $t$ with $0 < t < 1$, but the value 0 for $t = 0$. The grouping rule fails too: for $(\frac12, \frac14, \frac14)$ the value is $\log 3$, but the two steps give $1 + \frac12$.
:::

::: answer chk:entr-concavity
1. Both laws have the entropy 0, so the lower bound is 0 and the upper bound is $h(\frac14) = 0.811$. The supports are disjoint, so the entropy of the mixture is the upper bound.

2. The mixture with $\lambda = \frac12$ is $(\frac12, \frac12)$, with the entropy 1. By @thm:entr-concave, $1 \ge \frac12 h(p) + \frac12 h(1 - p) = h(p)$.

3. The two letters exchange their chances, and the entropy stays the same.
:::

::: answer chk:entr-coins
1. The root has a leaf with the first letter and a second node. This node has a leaf with the second letter and a third node, and the third node has the two last letters as leaves. The mean depth is $\frac12 + \frac24 + \frac38 + \frac38 = 1.75$, the entropy of the law.

2. The digits of $\frac38$ give $\frac24 + \frac38 = \frac78$, and those of $\frac58$ give $\frac12 + \frac38 = \frac78$. The mean is 1.75 flips, against the entropy 0.954.

3. The bound $p < 2^{-(m-1)}$ with a strict sign would fail for the infinite form. For $p = \frac12 = 0.0111\ldots$ the first digit 1 is at $m = 2$, and $p = 2^{-(m-1)}$. The infinite form also gives larger trees: for the law $(\frac12, \frac12)$ it needs 3 flips in the mean, and not 1.
:::

## Exercises

::: solution exr:entr-loaded-die
From the definition, $H = \frac12 \log 2 + 5 \cdot \frac1{10} \log 10 = \frac12 + \frac12 \cdot 3.322 = 2.161$ bits.

With the grouping rule, take the groups $\{6\}$ and $\{1, 2, 3, 4, 5\}$. Each has the total $\frac12$, and the second one is uniform on five letters. So $H = 1 + \frac12 \log 5 = 1 + 1.161 = 2.161$. Since $\log 6 = 2.585$, the loss is 0.424 bits.
:::

::: solution exr:entr-heads
For two flips the law is $(\frac14, \frac12, \frac14)$, and $H(K) = \frac14 \cdot 2 + \frac12 \cdot 1 + \frac14 \cdot 2 = 1.5$.

For three flips the law is $(\frac18, \frac38, \frac38, \frac18)$, and $H(K) = \frac28 \cdot 3 + \frac68 \log \frac83 = 0.75 + 0.75 \cdot 1.415 = 1.811$.

The number of heads is a function of the word of flips, and this function is not one-to-one: $HT$ and $TH$ have the same number of heads. So $H(K)$ is less than the entropy of the word, which is 2 or 3, by @prop:entr-functions.
:::

::: solution exr:entr-function-equality
The cube is one-to-one, so $H(X^3) = H(X) = \log 5 = 2.322$.

The square has the values 0, 1 and 4 with the chances $\frac15$, $\frac25$, $\frac25$. So $H(X^2) = \frac15 \log 5 + \frac45 \log \frac52 = 1.522$. By @prop:entr-functions, $H(X \mid X^2) = 2.322 - 1.522 = 0.8$. The definition gives the same: with the chance $\frac45$ the square is 1 or 4, and then the sign is a fair bit.

Equality holds exactly if the square is one-to-one on the support. So at most one of $1$ and $-1$ has a positive chance, and at most one of $2$ and $-2$.
:::

::: solution exr:entr-sum-pair
The map $(x, y) \mapsto (x, x + y)$ is one-to-one, since $y = (x + y) - x$. So $H(X, X + Y) = H(X, Y)$ by @prop:entr-functions, and this is $H(X) + H(Y)$ by independence.

For two dice, $H(X, X + Y) = 2 \log 6 = 5.170$. The chain rule gives $H(X \mid X + Y) = H(X, X + Y) - H(X + Y) = 5.170 - 3.274 = 1.896$ bits.
:::

::: solution exr:entr-submodular
By the chain rule, $H(X, Y, Z) - H(Y, Z) = H(X \mid Y, Z)$ and $H(X, Y) - H(Y) = H(X \mid Y)$. So the claim is $H(X \mid Y, Z) \le H(X \mid Y)$, which is part 2 of @thm:entr-conditioning.

Equality holds exactly if for each $y$ with $p(y) > 0$ the variables $X$ and $Z$ are independent under the conditional law given $Y = y$.
:::

::: solution exr:entr-twelve-coins
1. Let $X$ be the case, uniform on 24 values. The results $R_1$ and $R_2$ of two weighings have three values each, also if the second weighing depends on the first result. So $H(R_1, R_2) \le \log 9$ by @thm:entr-bounds. If they determine $X$, then $X$ is a function of $(R_1, R_2)$, and $\log 24 = H(X) \le \log 9$, which is false.

2. After the first weighing two weighings are left. They have at most 9 pairs of results, so at most 9 cases can be left after each result. Suppose that the first weighing compares groups of different sizes, and that the difference in weight is less than the weight of a true coin. Then the side with more coins goes down in all 24 cases. So 24 cases are left, more than 9. Hence both groups have the same size $k$. The result "left is heavier" leaves $2k$ cases: a heavy coin on the left, or a light coin on the right. The result "equal" leaves the $2(12 - 2k)$ cases of the other coins. So $2k \le 9$ and $24 - 4k \le 9$. The first gives $k \le 4$, and the second gives $k \ge 3.75$. Hence $k = 4$.

3. Number the coins from 1 to 12, and compare

- first: 1, 2, 3, 4 with 5, 6, 7, 8;
- second: 1, 9, 10, 11 with 3, 4, 7, 8;
- third: 4, 7, 11, 12 with 2, 6, 8, 9.

Write $+$ if the left side is heavier, $-$ if the right side is heavier, and 0 for equal. If the coins 1 to 12 are heavy, one after the other, the three results are
$$ {+}{+}0, \; {+}0{-}, \; {+}{-}0, \; {+}{-}{+}, \; {-}00, \; {-}0{-}, \; {-}{-}{+}, \; {-}{-}{-}, \; 0{+}{-}, \; 0{+}0, \; 0{+}{+}, \; 00{+} . $$
For a light coin all signs are reversed. The 12 words and their 12 reversed words are all different, so the results name the coin and say if it is heavy or light. The program checks this list. The entropy is $\log 24 = 4.585$ bits, and three weighings can give at most $3 \log 3 = 4.755$. So there is almost no room for waste.
:::

::: solution exr:entr-given-mean
Let $a = \frac{\mu}{1 + \mu}$, so $0 < a < 1$, and let $q(k) = (1 - a) a^k$ for $k = 0, 1, 2, \ldots$ This is a law, by the geometric series. By @lem:entr-gibbs,
$$ H(X) \le \sum_k p(k) \Big( \log \frac1{1 - a} + k \log \frac1a \Big) = \log \frac1{1 - a} + \mu \log \frac1a . $$
Here $\frac1{1 - a} = 1 + \mu$ and $\frac1a = \frac{1 + \mu}\mu$. So the right side is $\log(1 + \mu) + \mu \log(1 + \mu) - \mu \log \mu$, as claimed. It is finite, so $H(X)$ is finite, and equality holds exactly for $p = q$. The mean of $q$ is $\frac{a}{1 - a} = \mu$, so $q$ is one of the allowed laws.

For $\mu = 1$ the bound is 2 bits, and $q(k) = 2^{-k-1}$ is the law of the number of tails before the first head of a fair coin.
:::

::: solution exr:entr-sum
Given $Y = y$, the variable $X + Y$ is $X + y$. The conditional law of $X$ given $Y = y$ is the law of $X$, by independence, and adding $y$ only renames the letters. So $H(X + Y \mid Y = y) = H(X)$ for each $y$ with $p(y) > 0$, and $H(X + Y \mid Y) = H(X)$. By @thm:entr-conditioning, $H(X + Y) \ge H(X + Y \mid Y) = H(X)$. Exchange $X$ and $Y$ to get $H(X + Y) \ge H(Y)$.

Let $X$ be a fair choice from $\{0, 1\}$, and let $Y = -X$. Then $H(X) = H(Y) = 1$, but $X + Y = 0$ is sure, so $H(X + Y) = 0$.
:::

::: solution exr:entr-determined
1. $H(Y \mid X)$ is a sum of nonnegative terms $p(x) H(Y \mid X = x)$. It is 0 exactly if $H(Y \mid X = x) = 0$ for each $x$ with $p(x) > 0$. By @thm:entr-bounds this means that given $X = x$ one value $f(x)$ of $Y$ has the conditional chance 1. Take these values, and any value of $f$ at the other $x$. Then $\mathbb{P}(Y = f(X)) = \sum_x p(x) \cdot 1 = 1$. Conversely, if $\mathbb{P}(Y = f(X)) = 1$, then $\mathbb{P}(Y = f(x) \mid X = x) = 1$ for each $x$ with $p(x) > 0$, since otherwise the sum $\sum_x p(x) \, \mathbb{P}(Y = f(x) \mid X = x)$ would be below 1. So each conditional law is a sure law, and $H(Y \mid X) = 0$.

2. The pair is at least as uncertain as its first part, also under a condition. So by part 3 of the chain rule and part 2 of @thm:entr-conditioning,
$$ H(X \mid Z) \le H(X, Y \mid Z) = H(Y \mid Z) + H(X \mid Y, Z) \le H(Y \mid Z) + H(X \mid Y) . $$

3. Then $H(X \mid Z) = 0$. In words: if $X$ is a function of $Y$ and $Y$ is a function of $Z$, each with probability 1, then $X$ is a function of $Z$ with probability 1.
:::

::: solution exr:entr-transpositions
1. The order $\Pi_t$ is a function of the $t$ choices, which are independent and uniform on $\binom n2$ pairs. So $H(\Pi_t) \le t \log \binom n2$ by @prop:entr-functions. Each exchange changes the sign of the permutation. So $\Pi_t$ is always in one of the two classes of even and odd permutations, relative to the first order, and each class has $n!/2$ elements for $n \ge 2$. By @thm:entr-bounds, $H(\Pi_t) \le \log(n!/2)$.

2. Here $\binom{52}2 = 1326$ with $\log 1326 = 10.373$, and $\log(52!/2) - 1 = 225.58 - 2 = 223.58$. By part 1 we need $t \cdot 10.373 > 223.58$, so $t > 21.55$ and $t \ge 22$. After 21 steps the entropy is at most $21 \cdot 10.373 = 217.83$ bits. This is only a lower bound, and the shuffle needs many more steps to come near the uniform law.

3. Let $J_i$ be the place chosen in step $i$. There are $n (n - 1) \cdots 2 = n!$ lists $(J_1, \ldots, J_{n-1})$, all equally likely. Two different lists give different orders. To see this, take the first step $i$ at which they differ. Before it the decks agree. After it different cards stand at place $i$, and the later steps do not touch this place. So each of the $n!$ orders comes from exactly one list, and the order is uniform. The choices have the entropy $\sum_{i=1}^{n-1} \log(n - i + 1) = \log n!$, the same as the order. No choice is wasted.
:::

::: solution exr:entr-doubly-stochastic
1. Let $r = pM$ and $\varphi(t) = t \log(1/t)$. By part 1 of @prop:entr-transfer, $-\varphi$ is a convex function on $[0, 1]$. For a fixed $y$ the numbers $M(x, y)$ are weights with the sum 1, since the columns have the sum 1. So Jensen's inequality for finite sums (@prop:jensen-finite) gives
$$ \varphi(r(y)) = \varphi\Big( \sum_x M(x, y) p(x) \Big) \ge \sum_x M(x, y) \varphi(p(x)) . $$
Sum over $y$. Since the rows have the sum 1, $H(r) \ge \sum_x \varphi(p(x)) = H(p)$.

2. Let $p$ be the sure law on the letter $x$. Then $pM$ is the row $M(x, \cdot)$, and its entropy is $H(p) = 0$. So by @thm:entr-bounds one entry of the row is 1, and the others are 0. This holds for each row. Each column has the sum 1, and its entries are 0 or 1, so it has exactly one entry 1.
:::

::: solution exr:entr-largest-atom
1. For each $x$ in the support, $\log(1/p(x)) \ge \log(1/P)$. The mean of the left side is $H(X)$, so $H(X) \ge \log(1/P)$. Equality holds exactly if $p(x) = P$ for each $x$ in the support, that is, if $X$ is uniform on its support.

2. Give the chance $\frac12$ to one letter, and share the other $\frac12$ equally among $2^m$ letters. The grouping rule gives $H(X) = 1 + \frac12 m$, and $P = \frac12$ for $m \ge 1$. Take $m \ge 2B$. The guess is right half of the time, but $2^{-H(X)}$ is as small as we like.
:::

::: solution exr:entr-log-moment
1. Let $q(k) = \frac1{k(k + 1)} = \frac1k - \frac1{k + 1}$. The partial sums are $1 - \frac1{k + 1}$, so $q$ is a law on $\{1, 2, \ldots\}$. Since $k (k + 1) \le 2 k^2$, we have $\log(1/q(k)) \le 1 + 2 \log k$. By @lem:entr-gibbs,
$$ H(X) \le \sum_k p(k) \log \frac1{q(k)} \le 1 + 2 \sum_k p(k) \log k = 1 + 2 \, \mathbb{E}[\log X] . $$

2. Take the law $p(k) = \frac{c}{k (\log k)^2}$ for $k \ge 2$ of @ex:entr-infinite, with $H(X) = \infty$. Then
$$ \mathbb{E}[(\log X)^s] = \sum_{k \ge 2} \frac{c}{k (\log k)^{2 - s}} . $$
The terms decrease, so by @prop:ser-condensation the series converges together with $\sum_j c \, j^{-(2 - s)}$. Since $2 - s > 1$, there is a rational number $r$ with $1 < r < 2 - s$. The terms are at most $c \, j^{-r}$, and this series converges by @prop:p-series.

3. If $p$ does not increase, then $1 \ge p(1) + \cdots + p(k) \ge k \, p(k)$, so $\log(1/p(k)) \ge \log k$ whenever $p(k) > 0$. Take the mean: $H(X) \ge \mathbb{E}[\log X]$.

Without the condition this can fail. Let $X = 2^{2^j}$ with the chance $2^{-j}$ for $j = 1, 2, \ldots$ Then $H(X) = \sum j \, 2^{-j} = 2$, but $\mathbb{E}[\log X] = \sum 2^{-j} \cdot 2^j = \infty$.
:::

::: solution exr:entr-two-letters
1. Take the list $(\frac12, \frac12, 0)$. With the first two numbers together we get $F(1, 0) + 1 \cdot F(\frac12, \frac12)$. The order does not matter, so we may also put $\frac12$ and 0 together. This gives $F(\frac12, \frac12) + \frac12 F(1, 0)$. So $F(1, 0) = \frac12 F(1, 0)$, and $F(1, 0) = 0$.

Let a list with at least 3 numbers have a 0. Put it together with a positive number $p_1$: then $F(p_1, 0, p_3, \ldots) = F(p_1, p_3, \ldots) + p_1 F(1, 0) = F(p_1, p_3, \ldots)$. So zeros can be left out as long as two numbers remain, and $F(1, 0) = 0$ allows us to set $F(1) = 0$.

Next we show, by induction on the number $r$ of letters in a group with the total $s > 0$, that
$$ F(p_1, \ldots, p_r, p_{r+1}, \ldots, p_m) = F(s, p_{r+1}, \ldots, p_m) + s \, F\Big( \frac{p_1}s, \ldots, \frac{p_r}s \Big) . $$
Here $m > r$. The case $r = 1$ holds by $F(1) = 0$, and $r = 2$ is the assumption when $m \ge 3$. Let $r \ge 3$. Order the numbers so that $u = p_1 + p_2 > 0$. The assumption, and then the induction hypothesis for the group $u, p_3, \ldots, p_r$ with $r - 1$ letters, give
$$ F(p_1, \ldots, p_m) = F(s, p_{r+1}, \ldots, p_m) + s \, F\Big( \frac us, \frac{p_3}s, \ldots, \frac{p_r}s \Big) + u \, F\Big( \frac{p_1}u, \frac{p_2}u \Big) . $$
The assumption for the list $(\frac{p_1}s, \ldots, \frac{p_r}s)$ says that the last two terms together are $s \, F(\frac{p_1}s, \ldots, \frac{p_r}s)$. This is the formula. If $m = r$, there is one group, $s = 1$, and the formula is $F(p) = F(1) + F(p)$. Use the formula for one group after the other: this is the grouping rule for each cut, where a group with the total 0 is left out. For the uniform law on $mn$ letters in $m$ groups it gives $A(mn) = A(m) + A(n)$, as in the proof of @thm:entr-uniqueness.

2. Put one letter of the uniform law on $n \ge 2$ letters in one group, and the others in a second one: $A(n) = \delta_n + \frac{n - 1}n A(n - 1)$. So $n A(n) - (n - 1) A(n - 1) = n \delta_n$. Add these equations: $n A(n) = \sum_{k=2}^n k \delta_k$.

By continuity at $t = 0$, $\delta_n = F(\frac1n, 1 - \frac1n) \to F(0, 1) = F(1, 0) = 0$. Let $\varepsilon > 0$, and let $|\delta_k| < \varepsilon$ for $k > k_0$. Then $\frac1{n^2} \sum_{k \le n} k |\delta_k| \le \frac{C}{n^2} + \varepsilon$, where $C$ is the sum over $k \le k_0$. So $\frac1n A(n) = \frac1{n^2} \sum_{k=2}^n k \delta_k \to 0$. Finally,
$$ A(n) - A(n - 1) = \delta_n - \frac1n A(n - 1) \to 0 . $$

3. The function $g$ satisfies $g(mn) = g(m) + g(n)$, and $g(2) = 0$ since $A(2) = 1$. Let $\varepsilon_n = g(n) - g(n - 1)$ for $n \ge 2$. Then $\varepsilon_n \to 0$, because $\log n - \log(n - 1) \to 0$.

Let $n \ge 2$ and $n' = \lfloor n/2 \rfloor$. If $n$ is even, $g(n) = g(2) + g(n') = g(n')$. If $n$ is odd, $g(n) = \varepsilon_n + g(2n') = \varepsilon_n + g(n')$. Repeat this until the number is 1, where $g(1) = 0$. This takes at most $\log n$ steps, with the numbers $n > n' > n'' > \cdots$. So $|g(n)|$ is at most the sum of $|\varepsilon_j|$ over these different numbers $j \ge 2$. Let $\varepsilon > 0$, and let $|\varepsilon_j| < \varepsilon$ for $j > j_0$. The numbers $j \le j_0$ add at most $C' = \sum_{2 \le j \le j_0} |\varepsilon_j|$, and the others at most $\varepsilon \log n$. So $|g(n)| \le C' + \varepsilon \log n$, and $g(n)/\log n \to 0$.

4. Let $n \ge 2$. For each $a \ge 1$, $g(n^a) = a \, g(n)$ and $\log n^a = a \log n$. So $\frac{g(n)}{\log n} = \frac{g(n^a)}{\log n^a}$, and this tends to 0 as $a \to \infty$. The left side does not depend on $a$, so $g(n) = 0$.

5. Now $A(n) = \log n$. Step 2 in the proof of @thm:entr-uniqueness uses only the grouping rule and this formula, so $F(p) = H(p)$ for all rational chances above 0. For two letters, $F(t, 1 - t) = h(t)$ for each rational $t$ in $(0, 1)$, and both sides are continuous on $[0, 1]$. So they agree for each $t$. For more letters use induction on $m$. Let $m \ge 3$, and order the list so that $s = p_1 + p_2 > 0$. The assumption writes $F(p_1, \ldots, p_m)$ by values of $F$ for $m - 1$ and for 2 letters, and @prop:entr-grouping gives the same formula for $H$. So $F = H$.
:::

::: solution exr:entr-optimal-tree
1. The letter $x$ adds $\sum_k k \, c_k(x) 2^{-k}$, the sum over its leaves. Write $k$ as the number of the $j \ge 0$ with $j < k$, and exchange the order of the nonnegative terms:
$$ \sum_{k} k \, c_k(x) 2^{-k} = \sum_{j \ge 0} \sum_{k > j} c_k(x) 2^{-k} = \sum_{j \ge 0} t_j(x) . $$

2. We have $t_j(x) = p(x) - \sum_{k \le j} c_k(x) 2^{-k}$. The last sum is a multiple of $2^{-j}$, and it is at most $p(x)$. The largest such multiple is $2^{-j} \lfloor 2^j p(x) \rfloor$. So $t_j(x) \ge p(x) - 2^{-j} \lfloor 2^j p(x) \rfloor$.

For the digits, $2^j \sum_{k \le j} b_k(x) 2^{-k}$ is a whole number, and the rest $2^j \sum_{k > j} b_k(x) 2^{-k}$ is less than 1, since the finite form is used where there is one. So the whole number is $\lfloor 2^j p(x) \rfloor$, and equality holds for each $j$.

3. Add over $j$ and $x$. The mean number of flips of each tree is at least $\sum_x \sum_j \big( p(x) - 2^{-j} \lfloor 2^j p(x) \rfloor \big)$, and a tree of the digits has this mean.

Let the mean be finite. A tree reaches it exactly if $\sum_{k \le j} c_k(x) 2^{-k} = \sum_{k \le j} b_k(x) 2^{-k}$ for all $j$ and $x$. Take the differences for $j$ and $j - 1$: this means $c_k(x) = b_k(x)$ for all $k$ and $x$. So the best trees are those with one leaf for each digit 1. They differ only in the order of the nodes at each depth.
:::

::: solution exr:entr-unknown-bias
1. In one round, heads-tails and tails-heads both have the chance $p(1 - p)$. The rounds are independent. The first round that ends the method is round $i$ with the letter 0 with the chance $(1 - 2p(1-p))^{i-1} p(1-p)$, and the same for the letter 1. So the two letters are equally likely, for each $p$. The number of rounds is geometric with the success chance $2p(1 - p) > 0$ and the mean $\frac1{2p(1-p)}$ (@prop:dl-geometric-mean-variance). Each round has two flips, so the mean number of flips is $\frac1{p(1-p)}$.

2. Flip $n$ times. If there is exactly one head, give the letter with the number of its place. Otherwise begin again. A word with one head has the chance $p (1 - p)^{n-1}$, whatever its place is. So the letter is uniform. A round succeeds with the chance $n p (1-p)^{n-1} > 0$, so the number of rounds is geometric, and the method ends with probability 1.

A better form uses all words. Given $K = k$, all $\binom Nk$ words of $N$ flips are equally likely. Write $\binom Nk = a n + r$ with $0 \le r < n$, give each letter to $a$ of these words, and begin again for the last $r$ words. For $N \ge n$ and $k = 1$ we have $a \ge 1$, so a round succeeds with a positive chance.

3. Given $K = k$ and given that the word lies in a block of size $2^j$, the word is uniform in the block. Number the words of the block by the $2^j$ words of $j$ bits. Then the output is uniform on all words of $j$ bits. This holds for each $k$ and for each block of size $2^j$, so also given only $J = j$. A uniform word of $j$ bits is a word of $j$ independent fair bits. For $j = 0$ nothing is written.

4. *Upper bound.* Let $W$ be the output. It determines its length $J$, and given $J = j$ it is uniform on $2^j$ words. So $H(W \mid J) = \sum_j \mathbb{P}(J = j) \, j = \mathbb{E}[J]$. The output is a function of the $N$ flips, so $\mathbb{E}[J] = H(W \mid J) \le H(W) \le H(X^N) = N h(p)$.

*Lower bound.* Let $K = k$, and let $B = \binom Nk = \sum_i 2^{j_i}$ with different $j_i$. Then $J = j_i$ has the chance $2^{j_i}/B$. The logarithm of the inverse chance is $\log B - j_i$, so the entropy of $J$ given $K = k$ is $H_k = \log B - \mathbb{E}[J \mid K = k]$.

We show $H_k \le 2$. Let $m$ be the largest of the $j_i$, and let $I = m - J \ge 0$. By Gibbs' inequality with $q(i) = 2^{-(i + 1)}$, $H_k \le \mathbb{E}[I \mid K = k] + 1$. Let $b_i = 1$ if $2^{m - i}$ is one of the powers in the sum, and $b_i = 0$ if not, so $b_0 = 1$. Then
$$ \mathbb{E}[I - 1 \mid K = k] = \frac{2^m}B \sum_{i \ge 0} (i - 1) \, b_i 2^{-i} \le \frac{2^m}B \Big( -1 + \sum_{i \ge 2} (i - 1) 2^{-i} \Big) = 0 , $$
since the last sum is 1, as in the proof of @thm:entr-coins. So $\mathbb{E}[I \mid K = k] \le 1$ and $H_k \le 2$.

Hence $\mathbb{E}[J \mid K = k] \ge \log \binom Nk - 2$. Given $K = k$ the word $X^N$ is uniform on $\binom Nk$ words, so the mean of $\log \binom NK$ is $H(X^N \mid K)$. The number $K$ is a function of $X^N$ with at most $N + 1$ values. By @prop:entr-functions and @thm:entr-bounds,
$$ \mathbb{E}[J] \ge H(X^N \mid K) - 2 = N h(p) - H(K) - 2 \ge N h(p) - \log(N + 1) - 2 . $$

For $p = 0.3$ the program finds 0.210 bits for each flip with $N = 2$, 0.492 with $N = 10$ and 0.789 with $N = 50$, below $h(0.3) = 0.881$.
:::

::: solution exr:entr-text
1. The text has 1149 letters, and 23 of the 26 letters occur. The entropy is $H(p) = 4.038$ bits, below $\log 26 = 4.700$. The first 25, 100 and 400 letters give 3.483, 3.936 and 3.980.

2. The functions `Letters` and `Sampled` do the work, and the test `TestText` prints the results of 4000 repetitions. For $n = 100$ its mean error is $-0.164$. The table has the exact mean errors, and the standard deviations of the test:

| $n$ | 25 | 100 | 400 | 1600 |
| --- | --- | --- | --- | --- |
| mean error | $-0.63$ | $-0.17$ | $-0.04$ | $-0.01$ |
| standard deviation | 0.22 | 0.11 | 0.05 | 0.03 |

The estimate is too small in the mean, and four times as many letters make the error about four times smaller. A single estimate varies too, by the standard deviation in the last row.

3. Let $\hat p$ be the law of the frequencies of $n$ independent letters. Its possible values are finitely many laws $r$, with the chances $\lambda_r$. The mean of $\hat p(x)$ is $p(x)$ for each letter $x$, since each of the $n$ letters is $x$ with the chance $p(x)$. So $\sum_r \lambda_r r = p$. The form of @thm:entr-concave for several laws gives
$$ \mathbb{E}[H(\hat p)] = \sum_r \lambda_r H(r) \le H\Big( \sum_r \lambda_r r \Big) = H(p) . $$
The letters of a real text are not independent, so parts 2 and 3 do not apply to part 1 without care.
:::

::: solution exr:entr-lean-bound
The proof takes $t = \frac1{n p_i}$ in $\ln t \le t - 1$ for each letter with $p_i > 0$ and adds. For $p_i = 0$ the bound for one term is $0 \le \frac1n$.

```lean
example (n : ℕ) (p : Fin n → ℝ) (h0 : ∀ i, 0 ≤ p i) (h1 : ∑ i, p i = 1) :
    ∑ i, Real.negMulLog (p i) ≤ Real.log n := by
  have hn : 0 < n := by
    rcases Nat.eq_zero_or_pos n with rfl | h
    · simp at h1
    · exact h
  have hn' : (0 : ℝ) < n := by exact_mod_cast hn
  have key : ∀ i, Real.negMulLog (p i) ≤ p i * Real.log n + ((n : ℝ)⁻¹ - p i) := by
    intro i
    rcases (h0 i).eq_or_lt with h | h
    · rw [← h]
      simp
    · have h2 := Real.log_le_sub_one_of_pos (inv_pos.mpr (mul_pos hn' h))
      rw [Real.log_inv, Real.log_mul hn'.ne' h.ne'] at h2
      have h3 := mul_le_mul_of_nonneg_left h2 h.le
      have h4 : p i * ((↑n * p i)⁻¹ - 1) = (n : ℝ)⁻¹ - p i := by
        field_simp
      rw [h4] at h3
      unfold Real.negMulLog
      linarith
  calc ∑ i, Real.negMulLog (p i)
      ≤ ∑ i, (p i * Real.log n + ((n : ℝ)⁻¹ - p i)) :=
        Finset.sum_le_sum fun i _ => key i
    _ = Real.log n := by
        have hc : ∑ _i : Fin n, (n : ℝ)⁻¹ = 1 := by
          simp [hn'.ne']
        rw [Finset.sum_add_distrib, ← Finset.sum_mul, Finset.sum_sub_distrib, h1, hc]
        ring
```
:::
