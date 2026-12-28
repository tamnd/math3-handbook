---
title: Solutions
---

## Check yourself

::: answer chk:ratd-opening
1. By symmetry each place is wrong with the same chance. Four other bits decide against $x_1$ if at least 3 of them differ from it. This has the chance $\frac{4 + 1}{16} = 0.3125$. The first plan has the share $\frac{4}{5} \cdot \frac12 = 0.4$.
2. The best guess is always tails. It is wrong with the chance 0.1.
3. $V_0 = \frac14$ and $V_1 = \frac34$. The sum is $(\frac34)^2 + (\frac14)^2 = \frac{10}{16} = 0.625$ wrong bits.
:::

::: answer chk:ratd-function
1. The closest answers have the distortions 0, 1, 0, so $D_{\min} = \frac13$. The answer 1 has the mean $\frac{0 + 1 + 4}3 = \frac53$, and the answer 3 has the same mean. So $D_{\max} = \frac53$.
2. $D_{\min} = D_{\max} = 0$, so $R(D) = 0$ for all $D \ge 0$.
3. The condition $2 d(p, W) \le D$ is $d(p, W) \le \frac D2$. So $R_{\text{new}}(D) = R(\frac D2)$.
4. The constant answer $\hat x$ has the mean distortion $\sum_x p(x) \min_a d(x, a) = D_{\min}$. It is allowed for $D_{\min}$, and it has no information about $X$.
:::

::: answer chk:ratd-examples
1. For $p = \frac12$: $1 - h(\frac14) = 0.189$. For $p = \frac14$ we have $D = p$, so $R = 0$.
2. $r = p$ and the noise is 0, so $\hat X = X$. The information is $h(p)$.
3. By @eq:ratd-uniform with $m = 4$: $2 - 1 - \frac12 \log 3 = 0.208$ bits.
4. No. Each ball has $1 + 5 = 6$ words, and $3 \cdot 6 = 18 < 32$.
:::

::: answer chk:ratd-converse
1. The rate is 0.5, so the least share $D$ solves $\log 6 - h(D) - D \log 5 = 0.5$.
2. In the second equality of the first display: $H(X^n) = \sum_i H(X_i)$. Let $X_1 = X_2$ be one fair bit and $\hat X = (X_1, X_1)$. Then $I(X^2; \hat X^2) = 1$, but the sum of the two single informations is 2.
3. No. $R(D_{\max}) = 0$.
:::

::: answer chk:ratd-coding
1. In the choice of $\varepsilon > 0$ with $I + 3 \varepsilon < R$. Then $bM$ grows like $2^{n (R - I - 3 \varepsilon)}$, and some row fits nearly always.
2. The left side is $(\frac34)^2 = 0.5625$. The right side is $\frac12 + e^{-1} = 0.868$.
3. Nothing gets worse. For each table and each source word the smallest distortion is at most the one of the first row that fits. So the same bound holds.
4. The rows must look like the output of the best test channel. For the coin with $p = 0.2$ and $D = 0.1$ the best rows have a share of 12.5 percent ones, and not 20 percent. Also, the answers may be other letters than the source letters.
:::

::: answer chk:ratd-gaussian
1. $\frac12 \log \frac{64}1 = 3$ bits.
2. $D$ is divided by 4, so its root is halved.
3. $a = \frac34$, and $V$ is normal with the variance $a \sigma^2 = \frac34$.
4. @thm:ratd-coding is proved for finite alphabets only. Rounding makes a finite source and finitely many answers, and @eq:ratd-gaussian-distortion shows that the error changes by as little as we like.
:::

::: answer chk:ratd-computing
1. With $z = \frac19$: $Z_r(0) = 0.875 + \frac{0.125}9 = \frac89$ and $Z_r(1) = \frac{0.875}9 + 0.125 = \frac29$. So $c_r(0) = 0.8 \cdot \frac98 + 0.2 \cdot \frac19 \cdot \frac92 = 0.9 + 0.1 = 1$ and $c_r(1) = 0.8 \cdot \frac19 \cdot \frac98 + 0.2 \cdot \frac92 = 0.1 + 0.9 = 1$.
2. By @eq:ratd-stop between $0.8132 - \log 1.0007 = 0.8122$ and 0.8132.
3. $\frac{\log 256}t \le 0.01$ holds for $t \ge 800$. In practice @eq:ratd-stop usually ends a run earlier.
4. Now we compare $1 + z^2$ with $2z$. The difference is $(1 - z)^2 > 0$ for $s > 0$. So the factor of "?" is smaller than the factor of the bits, and the best law for a slope $s > 0$ never uses "?".
:::

::: answer chk:ratd-quantizers
1. $H_\Delta \approx h(X) + \log \frac1\Delta = 2.047 + 3.322 = 5.37$ bits.
2. The cells are $[0, \frac14)$ and $[\frac14, 1]$, with the means $\frac18$ and $\frac58$. Both points move by $\frac18$, so by @eq:ratd-lloyd the error falls by $\frac1{64}$.
3. Divide $X$ and the grid by $\sigma$. The cell numbers do not change, so the entropy is the same. The squared error is divided by $\sigma^2$, and $\frac{\sigma^2}{D_\Delta}$ does not change.
:::

::: answer chk:ratd-separation
1. $R(0.1) = 0.531 > 0.5$, so 0.1 is impossible for each length. $R(0.12) = 0.471 < 0.5$. By continuity some $D$ slightly below 0.12 also has $R(D) < \frac12$, and part 1 with $\delta = 0.12 - D$ gives the share 0.12 for long words.
2. $R(D) < 2C$. In part 1 the channel code has $2n$ uses, and in part 2 the last bound is $2nC$.
3. The source code gives some numbers more often than others. If only the average error over all numbers is small, the frequent numbers can be the bad ones.
:::

## Exercises

::: solution exr:ratd-quarter
1. The rate is $\frac12$. Half of the tosses are right, and the others are wrong with the chance $\frac12$. So the share is $\frac14$.
2. $R(\frac14) = 1 - h(\frac14) = 0.1887$, so about 188,700 bits are enough for a million tosses, up to an arbitrarily small excess of the rate. The plan of part 1 uses 500,000 bits. We need 38 percent of them.
3. By @eq:ratd-backward $r = \frac12$, so $\hat X$ is a fair bit and $X = \hat X \oplus Z$ with $\mathbb{P}(Z = 1) = \frac14$. Read forward, this is the symmetric channel that flips each bit with the chance $\frac14$. Its information is $H(X) - H(X \mid \hat X) = 1 - h(\frac14)$.
:::

::: solution exr:ratd-dmin
1. The smallest entries of the rows are 1, 1, 0. So $D_{\min} = \frac12 + \frac14 = \frac34$. The three constant answers have the means $\frac12 + \frac34 + \frac24 = \frac74$, $1 + \frac14 + \frac34 = 2$ and $2 + \frac14 + 0 = \frac94$. So $D_{\max} = \frac74$.
2. For each test channel $d(p, W) = d'(p, W) + \sum_x p(x) \min_a d(x, a) = d'(p, W) + D_{\min}$. So $d(p, W) \le D$ is the same condition as $d'(p, W) \le D - D_{\min}$, and the two minima are equal.
:::

::: solution exr:ratd-zero
1. $\mathbb{E} \, d(X, \hat X) = \mathbb{P}(\hat X \ne X) = 0$ means $\hat X = X$ with probability one. So $I(X; \hat X) = H(X)$ for each allowed channel.
2. Let the answers be $a$ and $b$, with $d(1, a) = d(2, a) = d(3, b) = 0$ and all other entries 1. The answer without damage tells if $X = 3$. So $R(0) = h(\frac13) = 0.918 < \log 3 = 1.585$.
3. The condition is: no answer has the distortion 0 for two different letters. If it holds and $D = 0$, the answer determines the letter, so $H(X \mid \hat X) = 0$ and $R(0) = H(X)$. If it fails, let the answer $a$ be free for $x_1$ and $x_2$. Send both to $a$ and each other letter to an answer without damage. Then $H(X \mid \hat X) > 0$, and $R(0) \le I(X; \hat X) < H(X)$.
:::

::: solution exr:ratd-hamming
1. The words with a single one are among the columns, so the $r$ rows of $H$ are independent. So the solutions of $Hx = 0$ have the dimension $n - r$. Let $x$ be any word. If $Hx = 0$, it is in $K$. Otherwise $Hx$ is the column number $i$ for one $i$. Flip the bit $i$ of $x$, and the new word is in $K$. Two words of $K$ within the distance 1 of $x$ would have a sum $z \ne 0$ with $Hz = 0$ and at most two ones. Then a column is zero, or two columns are equal. Both are false.
2. The rate is $\frac{n - r}n$. Of the $n + 1$ words in a ball, $n$ get one wrong bit. The share of errors is $\frac1n \cdot \frac n{n+1} = \frac1{n + 1} = 2^{-r}$.
3. The excess is $n - r - n (1 - h(2^{-r})) = n h(2^{-r}) - r$. Write $N = 2^r = n + 1$. Then
$$ n h \Big( \frac1N \Big) = \frac nN \log N + \frac{n^2}N \log \frac Nn = r - \frac rN + \frac nN \cdot n \log \Big( 1 + \frac1n \Big) . $$
So the excess tends to $\log e = 1.443$ bits for a whole block. For $r = 3$ it is 0.805, and for $r = 10$ it is 1.431.
:::

::: solution exr:ratd-erasure-sign
1. If $\hat X = x$, the letter is known. So $H(X \mid \hat X) = \mathbb{P}(\hat X = {?}) \, H(X \mid \hat X = {?}) \le D \log m$, and $I(X; \hat X) \ge (1 - D) \log m$. For equality hide each letter with the chance $D$, whatever it is. Given "?", the letter is still uniform.
2. Given "?", the entropy is at most 1. So $I \ge h(0.2) - 0.4 = 0.3219$. For equality the letter must be fair given "?". Always hide a one, and hide a zero with the chance $\frac14$. Then "?" has the chance $0.2 + 0.2 = 0.4$, and both letters have equal parts in it. The other price is $0.6 \cdot 0.7219 = 0.4332$. It is cheaper to choose which tosses to hide.
:::

::: solution exr:ratd-shift
1. $D_{\min} = \min g$, and a constant answer with the least $g$ reaches it. So $R(D) = 0$ for all $D \ge \min g$.
2. $d'(p, W) = d(p, W) + G$ with $G = \sum_x p(x) g(x)$, for each test channel. So $R'(D) = R(D - G)$ for $D \ge D_{\min} + G$.
3. The new table has the rows $(0, 2)$ and $(1, 1)$. For both letters the answer 0 is a closest one. So $D_{\min} = \frac12$, and the constant answer 0 reaches it. So $R(D) = 0$ for all $D \ge \frac12$, while the old function has positive values on $[0, \frac12)$. No shift turns one into the other.
:::

::: solution exr:ratd-dmax
If $D \ge D_{\max}$, a constant answer is allowed, and $R(D) = 0$. Conversely let $R(D) = 0$. The minimum exists, so some $W$ with $d(p, W) \le D$ has $I(p, W) = 0$. Then $X$ and $\hat X$ are independent by @thm:mutu-nonnegative and @def:mutu-information. Let $r$ be the law of $\hat X$. So
$$ D \ge \mathbb{E} \, d(X, \hat X) = \sum_{\hat x} r(\hat x) \sum_x p(x) d(x, \hat x) \ge D_{\max} . $$
So $R$ vanishes everywhere if and only if $D_{\max} = D_{\min}$. This means that one answer $\hat x$ has $\sum_x p(x) \big( d(x, \hat x) - \min_a d(x, a) \big) = 0$. All terms are nonnegative. So one answer must be a closest one for every letter with $p(x) > 0$.
:::

::: solution exr:ratd-two-sources
1. Let $W$ be a test channel for the pair, with the answers $\hat X_1, \hat X_2$ and $D_i = \mathbb{E} \, d_i(X_i, \hat X_i)$, so $D_1 + D_2 \le D$. As in @lem:ratd-words, the independence of $X_1$ and $X_2$ gives $I(X_1, X_2; \hat X_1, \hat X_2) \ge I(X_1; \hat X_1) + I(X_2; \hat X_2) \ge R_1(D_1) + R_2(D_2)$. We may raise $D_1$ until the sum is $D$, since $R_1$ does not increase. For the other direction use the best channels for $D_1$ and $D_2$ side by side, independent of each other. Their informations add. The minimum exists, because $R_1$ and $R_2$ are continuous and $D_1$ runs through a closed interval.
2. For $D = 0.3$ first let $D_1 \le \frac12$ and $D_2 \le 0.2$. The sum is $1 + h(0.2) - h(D_1) - h(D_2)$. The function $h$ is concave, so $h(D_1) + h(D_2) \le 2 h(0.15)$, with equality for $D_1 = D_2 = 0.15$. If $D_2 > 0.2$, then $R_2 = 0$ and $D_1 < 0.1$, and the sum is more than $1 - h(0.1) = 0.531$. So $R(0.3) = 1 + h(0.2) - 2 h(0.15) = 0.5022$, and both coins get the same share.

For $D = 0.5$ equal shares are not possible with $D_2 \le 0.2$. For $D_2 \le 0.2$ we have $D_2 < D_1 = 0.5 - D_2$. If $D_2$ grows, $h(D_2) + h(0.5 - D_2)$ grows, since $h'$ falls. So $D_2 = 0.2$ is best there. A larger $D_2$ does not lower $R_2 = 0$, but it raises $R_1$. So $D_2 = 0.2$, $D_1 = 0.3$ and $R(0.5) = 1 - h(0.3) = 0.1187$. The second coin gets no bits at all.
:::

::: solution exr:ratd-lower-bound
1. Let $f_c$ be the density of $\mathcal{N}(c, D)$, and put $s(x, c) = \log \frac{f_c(x)}{f(x)}$ where $f(x) > 0$. Then $\mathbb{E} \, 2^{s(X_1, c)} = \int_{f > 0} f_c \le 1$. As in the theorem, the sum $Y$ of $2^{S(X, c)}$ over the $M$ words has a mean of at most $M$. The tangent of the logarithm at $M$ gives $\mathbb{E} \, S(X, c(X)) \le \log M$. Here
$$ s(x, c) = \log \frac1{f(x)} - \frac12 \log (2 \pi D) - \frac{\log e}{2D} (x - c)^2 . $$
Let $D' \le D$ be the mean squared error. So the mean of $S$ is
$$ n h(X_1) - \frac n2 \log (2 \pi D) - \frac{n \log e}2 \cdot \frac{D'}D \ge n h(X_1) - \frac n2 \log (2 \pi e D) . $$
2. Here $h(X_1) = 0$. With the midpoints the error is $D = \frac1{12 k^2}$, and the rate is $\log k$. The bound is $\frac12 \log \frac{12 k^2}{2 \pi e} = \log k - \frac12 \log \frac{2 \pi e}{12}$. So the distance is 0.2546 bits for *each* $k$, the number of @prop:ratd-quarter-bit.
:::

::: solution exr:ratd-uniform-cells
1. Let the cells have the widths $w_1, \ldots, w_k$ with the sum 1. For a cell of the width $w$ the integral of $(x - c)^2$ is least for the midpoint, and then it is $\frac{w^3}{12}$. The function $w^3$ is strictly convex on $[0, 1]$, so the inequality of @prop:jensen-finite is strict unless all $w_i$ are equal. The mean of the numbers $w_i^3$ is at least $\frac1{k^3}$, so the error is at least $\frac k{12} \cdot \frac1{k^3} = \frac1{12 k^2}$. There is equality if and only if all widths are $\frac1k$ and all points are midpoints.
2. The points are $\frac t2$ and $\frac{1 + t}2$. The middle between them is $t' = \frac{1 + 2t}4$, so $t' - \frac12 = \frac12 (t - \frac12)$. Each round halves the distance to $\frac12$. So the method goes to the best quantizer with two cells, from each start with $0 < t < 1$.
:::

::: solution exr:ratd-laplace
1. $\mathbb{E} \lvert X \rvert = 2 \int_0^\infty \frac x{2b} e^{-x/b} \, dx = b$. Let $f_c(x) = \frac1{2D} e^{-\lvert x - c \rvert / D}$. This is a density, so $s(x, c) = \log \frac{f_c(x)}{f(x)}$ has $\mathbb{E} \, 2^{s(X, c)} = 1$. The proof of the theorem gives $\mathbb{E} \, S(X, c(X)) \le \log M$. Here $s(x, c) = \log \frac bD + \big( \frac{\lvert x \rvert}b - \frac{\lvert x - c \rvert}D \big) \log e$. With the mean absolute error $D' \le D$ the left side is $n \log \frac bD + n (1 - \frac{D'}D) \log e \ge n \log \frac bD$.
2. Let $g$ be the density of the sum of two independent Laplace variables with the scales $b$ and $D$. For $x \ge 0$, @thm:convolution-density gives $g(x) = \frac1{4bD} \int e^{-\lvert v \rvert / b - \lvert x - v \rvert / D} \, dv$. We cut the integral at 0 and at $x$. With $A = e^{-x/b}$ and $B = e^{-x/D}$ the three parts are
$$ \frac{bD}{b + D} B , \qquad \frac{bD}{b - D} (A - B) , \qquad \frac{bD}{b + D} A . $$
So $g(x) = \frac14 \Big( \frac{2b}{b^2 - D^2} A - \frac{2D}{b^2 - D^2} B \Big) = \frac{b A - D B}{2 (b^2 - D^2)}$. The density of $V + Z$ at $x$ is
$$ \frac{D^2}{b^2} \cdot \frac1{2D} B + \Big( 1 - \frac{D^2}{b^2} \Big) g(x) = \frac{D B}{2 b^2} + \frac{b A - D B}{2 b^2} = \frac1{2b} e^{-x/b} . $$
By symmetry this holds for negative $x$ also. The pair replaces the backward channel: $V$ is the answer, $X = V + Z$ is the source letter, and $\mathbb{E} \lvert X - V \rvert = \mathbb{E} \lvert Z \rvert = D$.
:::

::: solution exr:ratd-iteration
1. $Z_{r_1}(x) = \frac12 (1 + \frac14) = \frac58$ for both $x$. The factors are $\frac85 (\frac23 + \frac13 \cdot \frac14) = \frac65$ and $\frac85 (\frac23 \cdot \frac14 + \frac13) = \frac45$. So $r_2 = (\frac35, \frac25)$. Also $F(r_1) = \log \frac85 = 0.6781$, and the lower bound is $\log \frac85 - \log \frac65 = \log \frac43 = 0.4150$.
2. $Z_{r_2}(0) = 0.6 + 0.1 = 0.7$ and $Z_{r_2}(1) = 0.15 + 0.4 = 0.55$. So $F(r_2) = - \frac23 \log 0.7 - \frac13 \log 0.55 = 0.6305$.
3. The slope of $h(p) - h(D)$ is $- \log \frac{1 - D}D$. It is $-2$ for $D = \frac15$. Then @eq:ratd-backward gives the weight $r(1) = \frac{1/3 - 1/5}{3/5} = \frac29$. For $r = (\frac79, \frac29)$ we get $Z_r(0) = \frac79 + \frac1{18} = \frac56$ and $Z_r(1) = \frac7{36} + \frac29 = \frac5{12}$. The factors are $\frac23 \cdot \frac65 + \frac13 \cdot \frac14 \cdot \frac{12}5 = 0.8 + 0.2 = 1$ and $\frac23 \cdot \frac14 \cdot \frac65 + \frac13 \cdot \frac{12}5 = 0.2 + 0.8 = 1$. So $r$ is best. The value is $A(2) = \frac23 \log \frac65 + \frac13 \log \frac{12}5 = 0.5964$. This is also $h(\frac13) - h(\frac15) + 2 \cdot \frac15$.
:::

::: solution exr:ratd-over-erasure
1. $C = 0.7$. The equation $1 - h(D^*) = 0.7$ gives $D^* = 0.0532$.
2. The share is $0.3 \cdot \frac12 = 0.15$. In @ex:ccth-uncoded a lost bit costs 1, a wrong bit is forbidden, and the erasure channel is the best test channel for that damage. For the share of errors the best test channel spreads small errors over all bits. The erasure channel puts all the damage on 30 percent of the bits, and there the guess is worthless.
3. Now two uses carry up to $1.4 \ge 1 = R(0)$ bits. So for each $\delta > 0$ long codes reach a share of at most $\delta$. The plan with two copies loses a bit with the chance 0.09, so its share is 0.045.
:::

::: solution exr:ratd-water
1. The exponent is $\frac{\log e}{2 \theta} (2xc - c^2)$. For a normal variable $\mathbb{E} \, e^{tX} = e^{\sigma^2 t^2 / 2}$, by completing the square. With $t = \frac c\theta$ we get $\mathbb{E} \, 2^{s(X, c)} = \exp \big( \frac{\sigma^2 c^2}{2 \theta^2} - \frac{c^2}{2 \theta} \big) \le 1$, because $\sigma^2 \le \theta$.
2. Call the number $i$ *active* if $\sigma_i^2 > \theta$. For an active number take the function $s_i(x, c) = \frac12 \log \frac{\sigma_i^2}\theta + \frac{\log e}2 \big( \frac{x^2}{\sigma_i^2} - \frac{(x - c)^2}\theta \big)$ of @eq:ratd-gaussian-score, with $\mathbb{E} \, 2^{s_i} = 1$. For the others take the function of part 1. Let $S$ be the sum over all $kn$ numbers. All numbers are independent, so $\mathbb{E} \, 2^{S(X, c)} \le 1$ for each word $c$ of the table. As in @thm:ratd-gaussian this gives $\mathbb{E} \, S(X, c(X)) \le \log M$.

Let $E_i$ be the mean squared error of the number $i$ over the rounds, so $\sum_i E_i = E$. The mean of $s_i$ over the rounds is $\frac12 \log \frac{\sigma_i^2}\theta + \frac{\log e}{2 \theta} (\theta - E_i)$ for an active number, and $\frac{\log e}{2 \theta} (\sigma_i^2 - E_i)$ for the others. In both cases it is $\frac12 \log \frac{\sigma_i^2}{D_i} + \frac{\log e}{2 \theta} (D_i - E_i)$. Add over $i$. Since $\sum_i D_i = E = \sum_i E_i$, the last terms cancel, and $\frac{\log M}n \ge \sum_i \frac12 \log \frac{\sigma_i^2}{D_i}$.

3. Give each active number a rate slightly above $\frac12 \log \frac{\sigma_i^2}\theta$, such that the sum of the rates is at most the given rate. By @thm:ratd-gaussian there are codes with the error $\theta = D_i$ for all large $n$. For the others answer 0, with the error $\sigma_i^2 = D_i$ and no bits. Store the $n$ values of each number with its own code. The sum of the errors is at most $E$.
4. $\theta = \frac12$, since $\frac12 + \frac12 + \frac14 = \frac54$. The first number gets $\frac12 \log 8 = 1.5$ bits, the second gets $\frac12 \log 2 = 0.5$ bits, and the third gets nothing. In all these are 2 bits for each round.
:::

::: solution exr:ratd-two-steps
*The first number.* $R(D_1) = 1 - h(D_1)$ and $D_1 > 0 = D_{\min}$. So @cor:ratd-achievable gives a length $m$ and a code with at most $m (1 - h(D_1) + \delta)$ bits and a mean share of errors of at most $D_1$. Let $c(X^m)$ be its answer.

*The word of errors.* Let $Z^m = X^m \oplus c(X^m)$. Let $p_i = \mathbb{P}(Z_i = 1)$ and $\bar p = \frac1m \sum_i p_i \le D_1$. If $\bar p \le D_2$, the first number is enough for both claims. So let $\bar p > D_2$.

*A test channel for the block.* We treat $Z^m$ as one letter with $2^m$ values, with the share of wrong bits as the damage. Let $W$ be the best test channel of @thm:ratd-binary for the coin with the chance $\bar p \le \frac12$ and the distortion $D_2$. Send the $m$ bits of $Z^m$ through $m$ independent uses of $W$. For the place $i$ the mean distortion is a linear function of $p_i$. So the mean over the places is the one for $\bar p$, that is $D_2$. By @thm:cpty-n-letters, and since the information is concave in the input law (@thm:mutu-concave-convex),
$$ I(Z^m; \hat Z^m) \le \sum_{i=1}^m I(p_i, W) \le m \, I(\bar p, W) = m (h(\bar p) - h(D_2)) \le m (h(D_1) - h(D_2)) . $$
The last step uses $\bar p \le D_1 \le \frac12$. So the rate distortion function of the block letter at $D_2$ is at most $m (h(D_1) - h(D_2))$.

*The second number.* Take $N$ blocks. Their words of errors are independent and have one law. By @thm:ratd-coding, for large $N$ there is a code with at most $Nm (h(D_1) - h(D_2) + \delta)$ bits and a mean share of at most $D_2 + \delta$ between $Z$ and its answer $\hat Z$. The first number is now the list of the $N$ numbers of the first code. The decoder with both numbers answers $c(X) \oplus \hat Z$. This word differs from $X$ exactly where $\hat Z$ differs from $Z$. So its share of errors is at most $D_2 + \delta$. The length is $n = Nm$.

*The cost.* The two rates have the sum $1 - h(D_2) + 2 \delta$. This is $R(D_2)$ up to $2 \delta$. So the detour costs nothing in the limit. For $D_1 = \frac14$ and $D_2 = 0.1$ the rates are $0.189 + 0.342 = 0.531$.
:::

::: solution exr:ratd-linear
We made this exercise for this chapter and did not take it from a book.

1. Let $a$ and $a'$ be two different nonzero words of $k$ bits, and let $aG$ be the sum of the $g_i$ with $a_i = 1$. Then $aG$ is uniform. We may exchange the two words, so let $a_i = 0$ and $a'_i = 1$ for some $i$. Then $a'G$ is uniform for each fixed value of all other $g_j$, and $aG$ depends on these only. So $aG$ and $a'G$ are independent. Let $N$ be the number of $a \ne 0$ with $aG$ within the distance $Dn$ of $x$. It is a sum of $2^k - 1$ indicators that are independent in pairs, each with the mean $V$. So $\mathbb{E} N = \mu$ and $\operatorname{Var} N \le \mu$. By @thm:chebyshev-inequality $\mathbb{P}(N = 0) \le \frac{\operatorname{Var} N}{\mu^2} \le \frac1\mu$.
2. Let $t = \lfloor Dn \rfloor$ and $k = \lfloor nR \rfloor$. By @lem:aepr-type-class $V \ge \frac{2^{n h(t/n) - n}}{(n + 1)^2}$. Since $\frac tn \to D$ and $h$ is continuous, $\mu \ge \frac12 \cdot 2^{k} V$ grows without bound. For each word $x$ the closest codeword has a share of at most $D$ if $N > 0$, and of at most 1 otherwise. So the mean share, over the code and over $x$, is at most $D + \frac1\mu$. At least one code is not above the mean.
3. Let $U$ be the set of the words without a near codeword. The new code is $K \cup (K + g)$. A word $y$ is near to $K + g$ if and only if $y + g$ is near to $K$. So $y$ is bad for the new code if and only if $y \in U$ and $y + g \in U$. For a uniform $g$ the word $y + g$ is uniform. So the mean of the new share is $2^{-n} \sum_{y \in U} Q = Q^2$.
4. Let $j$ be the smallest whole number with $2^j > n$, and use $k_0 = \lfloor nR \rfloor - j$ random words first. Since $j \le \log n + 1$, the number $\mu$ still grows without bound. By part 1 the mean of $Q$ is at most $\frac1\mu \le \frac12$ for all large $n$. So some code has $Q \le \frac12$. By part 3 we can add a generator such that the new share is at most $Q^2$. After $j$ such steps it is at most $2^{-2^j} < 2^{-n}$. The share is a multiple of $2^{-n}$, so it is 0.
5. For $k_0 = 506$ we have $\mu \approx 2^{1.5} = 2.8$, so $Q \le 0.37$ is possible. Since $2^{10} = 1024 > 1000$, ten more generators are enough. So 516 generators give each of the $2^{1000}$ words a codeword with at most 110 wrong bits. By the converse no code with this property has fewer than $1000 (1 - h(0.11)) = 500.1$ bits.
:::

::: solution exr:ratd-die
1. The answers 3 and 4 have the mean $\frac{2 + 1 + 0 + 1 + 2 + 3}6 = 1.5$. The answers 2 and 5 have $\frac{11}6$, and 1 and 6 have $\frac{15}6$. So $D_{\max} = 1.5$.
2. We stop when the two bounds for $A(s)$ differ by at most $10^{-7}$. The points $(D, R)$ are $(1.4142, 0.0213)$, $(1.0000, 0.3333)$ and $(0.4222, 1.1419)$. For the slope $-1$ the law converges slowly, and the numbers $D$ and $R$ are less exact than $A(s)$. They are right to about three digits. For the slope $-\frac12$ only the answers 3 and 4 occur.
3. Let $r = (0, \frac13, \frac16, \frac16, \frac13, 0)$ and $2^{-s} = \frac12$. For $x = 1$ we get $Z_r = \frac16 + \frac1{24} + \frac1{48} + \frac1{48} = \frac14$, for $x = 2$ we get $\frac13 + \frac1{12} + \frac1{24} + \frac1{24} = \frac12$, and for $x = 3$ we get $\frac16 + \frac16 + \frac1{12} + \frac1{12} = \frac12$. The other three values follow by symmetry. The factors are
$$ \begin{aligned} c_r(1) &= \frac16 \Big( 4 + 1 + \frac12 + \frac14 + \frac18 + \frac18 \Big) = 1 , \\ c_r(2) &= \frac16 \Big( 2 + 2 + 1 + \frac12 + \frac14 + \frac14 \Big) = 1 , \\ c_r(3) &= \frac16 \Big( 1 + 1 + 2 + 1 + \frac12 + \frac12 \Big) = 1 . \end{aligned} $$
By symmetry all factors are 1, so $r$ is best (@thm:ratd-kkt). Then $A(1) = \frac{2 \cdot 2 + 4 \cdot 1}6 = \frac43$. The channel $W^r$ has the mean distortions $\frac{19}{12}$, $\frac7{12}$, $\frac56$ for $x = 1, 2, 3$. The mean of these three is 1. So $R(1) = \frac43 - 1 = \frac13$.
:::

::: solution exr:ratd-lean
We show $(1 - ab)^m \le 1 - a + a (1 - b)^m$ by induction. For the step let $t = (1 - b)^m \in [0, 1]$ and multiply by $1 - ab \ge 0$. The new right side $1 - a + a t (1 - b)$ is at least the product $(1 - ab)(1 - a + at)$, because the difference is $ab (1 - a)(1 - t) \ge 0$.

```lean
import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Tactic

theorem many_trials (a b : ℝ) (ha0 : 0 ≤ a) (ha1 : a ≤ 1)
    (hb0 : 0 ≤ b) (hb1 : b ≤ 1) (M : ℕ) :
    (1 - a * b) ^ M ≤ 1 - a + Real.exp (-b * M) := by
  have hb : 0 ≤ 1 - b := by linarith
  have hab : 0 ≤ 1 - a * b := by nlinarith
  have line : ∀ m : ℕ, (1 - a * b) ^ m ≤ 1 - a + a * (1 - b) ^ m := by
    intro m
    induction m with
    | zero => simp
    | succ m ih =>
      have ht : (1 - b) ^ m ≤ 1 := pow_le_one₀ hb (by linarith)
      have hc : 0 ≤ a * b * (1 - a) :=
        mul_nonneg (mul_nonneg ha0 hb0) (by linarith)
      have h1 := mul_le_mul_of_nonneg_right ih hab
      rw [pow_succ, pow_succ]
      nlinarith [mul_nonneg hc (sub_nonneg.mpr ht)]
  have tail : (1 - b) ^ M ≤ Real.exp (-b * M) := by
    calc (1 - b) ^ M ≤ Real.exp (-b) ^ M :=
          pow_le_pow_left₀ hb (Real.one_sub_le_exp_neg b) M
      _ = Real.exp (-b * M) := by rw [← Real.exp_nat_mul, mul_comm]
  have h0 : 0 ≤ (1 - b) ^ M := pow_nonneg hb M
  nlinarith [line M, mul_nonneg (sub_nonneg.mpr ha1) h0]
```

For $M = 0$ it says $1 \le 1 - a + 1$, which is true. The proof does not need $M \ge 1$.
:::
