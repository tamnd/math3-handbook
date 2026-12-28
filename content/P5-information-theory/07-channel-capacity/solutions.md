---
title: Solutions
---

## Check yourself

::: answer chk:cpty-opening
1. $H(Y \mid X) = \log 3$ for each law of the keys, and $H(Y) \le \log 26$ with equality for the uniform law. So the largest value is $\log 26 - \log 3 = \log \frac{26}3 = 3.115$.
2. Two safe keys need a distance of at least 3 in the circle. So $k$ safe keys need $3k \le 26$, and every third key gives $k = 8$. Then $\log 8 = 3$, which is less than 3.115.
:::

::: answer chk:cpty-channels
1. The rows after the Z-channel are $(1, 0)$ and $(\frac12, \frac12)$. The second channel makes them $(0.9, 0.1)$ and $(0.5, 0.5)$.
2. The outputs 0, ? and 1 have the chances $\frac{1 - \alpha}4$, $\alpha$ and $\frac{3(1 - \alpha)}4$.
3. The output is $(Z, Z)$, so $(0, 1)$ has the chance 0. For the binary symmetric channel with the noise $\frac12$, $W^2((0, 1) \mid (0, 0)) = \frac14$.
:::

::: answer chk:cpty-capacity
1. No two rows are positive in the same column, so $C = \log 3$ by @ex:cpty-noiseless.
2. By part 2 of @thm:cpty-exists, $C \le \log 2 = 1$. If $C = 1$, a best law has $H(Y) = 1$ and $H(Y \mid X) = 0$. So each letter in use has a sure output, and both outputs occur. The condition is that one row is $(1, 0)$ and another one is $(0, 1)$.
3. Each law is a limit of laws with rational entries. The information is continuous, so the numbers $I(p, W)$ for rational laws come as close to $C$ as we like. No such number is larger than $C$, so their supremum is $C$.
:::

::: answer chk:cpty-kkt
1. The output law is $q = (\frac12, \frac12)$. The divergences are 1, 1 and 0. The first two are equal and the third is not larger, so the law is best and $C = 1$.
2. $D(W_0 \,\Vert\, r) = \log \frac43 = 0.415$ and $D(W_1 \,\Vert\, r) = \frac12 \log \frac23 + \frac12 \log 2 = 0.208$. So $C \le 0.415$. The uniform law has the output law $r$, and $I(p, W)$ is the mean 0.311. The distance is 0.104.
3. Not always. A second best law must also have the output law $q^*$. Take the rows $(a, b, c)$ and $(b, a, c)$ and a third row with a last entry $c' \ne c$. Then $q^*$ has the last entry $c$. The last entry of $pW$ is $c + p(3) (c' - c)$, so $p(3) = 0$ for each best law, also if the third row has the divergence $C$ from $q^*$.
:::

::: answer chk:cpty-examples
1. Yes, with the classes $\{1, 3\}$ and $\{2\}$. The uniform law gives $q = (\frac38, \frac14, \frac38)$, and $C = \frac12 \log \frac43 + \frac14 \log \frac23 = 0.0613$.
2. Not always. Take the rows $(0.5, 0.3, 0.2)$, $(0.5, 0.2, 0.3)$ and $(0.3, 0.5, 0.2)$. No two columns are permutations of each other, so each class has one column. But then the entries of each column would have to be equal.
3. For $x = 0$ the output is 0, and for $x = 1$ it is a fair bit. This is the Z-channel with the error $\frac12$, so $C = \log \frac54$.
:::

::: answer chk:cpty-blahut
1. The output law is $(\frac34, \frac14)$, and the two divergences are $\log \frac43$ and $\frac12 \log \frac43$. So the weights $\frac12$ are multiplied by $\frac43 = 1.3333$ and $\sqrt{4/3} = 1.1547$. The new chance of 1 is $\frac{1.1547}{1.3333 + 1.1547} = 0.4641$, as in the table.
2. Nothing. The uniform law has equal divergences, so all weights get the same factor. Both bounds are equal to $C$ in the first step.
3. The rule multiplies each weight. A weight 0 stays 0, also if the letter is needed.
:::

::: answer chk:cpty-composition
1. Each channel has the capacity $\frac12$. Used together they have the capacity 1. As a choice they have $\log(2 \cdot 2^{1/2}) = 1.5$.
2. It is 0. Each word can arrive as the word of signs ? only, so all words can be confused and $\alpha_n = 1$.
3. No. It is less, because $Y_1$ and $Y_2$ depend on each other, and so $H(Y^2) < H(Y_1) + H(Y_2)$. The two outputs agree with the chance $0.9^2 + 0.1^2 = 0.82$. So $H(Y^2) = 1 + h(0.82)$ and $I(X^2; Y^2) = 1 + h(0.82) - 2h(0.1) = 0.742$.
:::

::: answer chk:cpty-redundancy
1. The rows have no common column, so $R(\Theta) = \log 3$ with equal weights, and $q = (\frac13, \frac13, \frac13)$.
2. Nothing. For the same $q$ the new source has the redundancy 0, so the test still holds with the weight 0 for it.
3. The mixture $q$ has $q(x) \ge \frac1k p_\theta(x)$ for each $\theta$ and $x$. So $\log \frac{p_\theta(x)}{q(x)} \le \log k$ whenever $p_\theta(x) > 0$, and the mean is at most $\log k$.
:::

## Exercises

::: solution exr:cpty-random-bit
1. The rows are $(\frac12, \frac12, 0, 0)$, $(0, \frac12, \frac12, 0)$ and $(0, 0, \frac12, \frac12)$.
2. Take $p = (\frac12, 0, \frac12)$. The output law is uniform on four outputs. Each row has the divergence $2 \cdot \frac12 \log 2 = 1$ from it. By @thm:cpty-kkt the law is best and $C = 1$. By @cor:cpty-minimax each best law has the uniform output law. The first output has the chance $\frac12 p(0) = \frac14$, and the last one has $\frac12 p(2) = \frac14$. So $p(0) = p(2) = \frac12$, and there is no other best law.
:::

::: solution exr:cpty-row-distance
By @eq:cpty-upper, $C \le \max_x D(W_x \,\Vert\, r)$ for each law $r$. Take $r = W_{x'}$ for any $x'$. This gives the claim, even with the least value over $x'$. If all rows are equal, the right side is 0 and $C = 0$. For the Z-channel with the error $\frac12$ we have $D(W_1 \,\Vert\, W_0) = \infty$, but $C = 0.3219$.
:::

::: solution exr:cpty-erasure
The uniform law has $q(y) = \frac{1 - \alpha}m$ for a letter $y$, and $q(?) = \alpha$. So
$$ D(W_x \,\Vert\, q) = (1 - \alpha) \log \frac{1 - \alpha}{(1 - \alpha)/m} + 0 = (1 - \alpha) \log m $$
for each $x$. The condition holds, and $C = (1 - \alpha) \log m$. A best law $p$ has the output law $q$ (@cor:cpty-minimax). So $(1 - \alpha) p(x) = \frac{1 - \alpha}m$, and since $\alpha < 1$, only the uniform law is best.
:::

::: solution exr:cpty-27-keys
1. As in @eq:cpty-typewriter, $I(X; Y) = H(Y) - 1$, and the uniform law makes the output uniform. So $C = \log 27 - 1 = \log 13.5 = 3.755$.
2. The pairs of letters of safe keys have no common letter. So $k$ safe keys need $2k \le 27$, and $k \le 13$. The keys $0, 2, \ldots, 24$ are 13 safe keys.
3. No. A law is best exactly if the output is uniform, that is, $\frac12 (p(y) + p(y - 1)) = \frac1{27}$ for each $y$. So $p(y + 1) = p(y - 1)$. Steps of 2 reach all 27 keys of the circle, since 27 is odd. So the uniform law is the only best law.
:::

::: solution exr:cpty-z-channel
1. By part 3 of @thm:cpty-exists, $C > 0$, so a best law uses both letters. Let $v = s(1 - \alpha)$ be the chance of the output 1. Then
$$ D(W_0 \,\Vert\, q) = \log \frac1{1 - v} , \qquad D(W_1 \,\Vert\, q) = -h(\alpha) + \alpha \log \frac1{1 - v} + (1 - \alpha) \log \frac1v . $$
They are equal exactly if $(1 - \alpha) \log \frac{1 - v}v = h(\alpha)$. Put $g = \frac{h(\alpha)}{1 - \alpha}$. Then $v = \frac1{1 + 2^g}$, and
$$ C = \log \frac1{1 - v} = \log \frac{1 + 2^g}{2^g} = \log(1 + 2^{-g}) . $$
From $-g = \frac{\alpha}{1 - \alpha} \log \alpha + \log(1 - \alpha)$ we get $2^{-g} = (1 - \alpha) \alpha^{\alpha/(1 - \alpha)}$. The chance of the noisy letter is
$$ s = \frac{v}{1 - \alpha} = \frac1{1 - \alpha + \alpha^{-\alpha/(1 - \alpha)}} . $$
Here $\alpha^{-\alpha/(1 - \alpha)} > 1$, so $0 < s < 1$, and the test of @thm:cpty-kkt is satisfied. For $\alpha = \frac12$ we get $2^{-g} = \frac14$ and $s = \frac1{1/2 + 2} = \frac25$ again.
2. For $\alpha \to 1$ the quotient $\frac{\ln \alpha}{1 - \alpha}$ goes to $-1$. So $\alpha^{-\alpha/(1 - \alpha)} = \exp\big( {-\alpha} \, \frac{\ln \alpha}{1 - \alpha} \big) \to e$ and $s \to \frac1{e} = 0.368$. A letter that nearly never arrives is still used more than a third of the time.
:::

::: solution exr:cpty-in-a-row
Let $\varepsilon_k$ be the chance that the bit is wrong after $k$ channels. It is wrong after $k + 1$ channels if exactly one of two things happens: it was wrong before, or the last channel flips it. So $\varepsilon_{k+1} = \varepsilon_k (1 - \varepsilon) + (1 - \varepsilon_k) \varepsilon$, and
$$ 1 - 2 \varepsilon_{k+1} = (1 - 2 \varepsilon_k)(1 - 2 \varepsilon) . $$
Hence $1 - 2 \varepsilon_k = (1 - 2 \varepsilon)^k$. The line is a binary symmetric channel with the noise $\varepsilon_k = \frac12 (1 - (1 - 2 \varepsilon)^k)$, and its capacity is $1 - h(\varepsilon_k)$.

For the bound let $X$ be a fair bit and $Y_k$ the bit after $k$ channels, with $Y_0 = X$. The capacity is $I(X; Y_k)$. By @thm:mutu-contraction, $I(X; Y_{k+1}) \le (1 - 2 \varepsilon)^2 I(X; Y_k)$. After $k$ steps we get $I(X; Y_k) \le (1 - 2 \varepsilon)^{2k} I(X; X)$, and $I(X; X) = H(X) = 1$.
:::

::: solution exr:cpty-processing
1. Let $X$ have a best law for $WV$, let $Y$ be the output of $W$ and $Z$ the output of $V$ for the input $Y$. Then $X \to Y \to Z$ is a Markov triple. By @thm:mutu-data-processing, $I(X; Z) \le I(X; Y) \le C(W)$. The same theorem gives $I(X; Z) \le I(Y; Z)$, because the order of a Markov triple can be reversed. And $I(Y; Z) \le C(V)$.
2. Let $W$ turn 0 into 0 or 1 with equal chances, and 1 into 2 or 3 with equal chances. Its rows have no common column, so $C(W) = 1$. Let $V$ turn 0 and 2 into 0, and 1 and 3 into 1. It reaches both outputs without noise, so $C(V) = 1$. But both rows of $WV$ are $(\frac12, \frac12)$, and $C(WV) = 0$.
:::

::: solution exr:cpty-mean-row
1. Both laws have the same output law, since $p'W - pW = p(z) \big( \sum_x a(x) W_x - W_z \big) = 0$. Call it $q$. By @eq:cpty-mean,
$$ I(p', W) - I(p, W) = p(z) \Big( \sum_x a(x) D(W_x \,\Vert\, q) - D(W_z \,\Vert\, q) \Big) . $$
The number $D(W_z \,\Vert\, q)$ is finite, because $p(z) > 0$. The law $a$ has the output law $aW = W_z$. So @lem:cpty-compensation for $a$ and $r = q$ says that the bracket is $I(a, W)$. This is at least 0. So for each law that uses $z$ there is a law without $z$ that is at least as good, and the capacity does not change.
2. By @eq:cpty-mean, $I(a, W) = \sum_x a(x) D(W_x \,\Vert\, W_z)$. By @thm:mutu-nonnegative this is 0 only if $W_x = W_z$ for each $x$ with $a(x) > 0$. Two of these rows are different, so $I(a, W) > 0$. If $p(z) > 0$, then $p'$ is better than $p$, and $p$ is not best.
3. Each mean of the first two rows has the last entry 0.1, and the new row has 0.11. The law of the example has the weight 0 on the third letter, so its output law $q$ and the first two divergences stay as they were. The third divergence is now 0.0015, and this is less than $C = 0.32198$. So the law is still best by @thm:cpty-kkt, and $q^* = q$. By @cor:cpty-minimax each best law has this output law. So by @thm:cpty-kkt a best law uses only letters with the divergence $C$ from $q^*$, and the third letter is not one of them. So an unused letter need not have a row that is a mean of other rows.
:::

::: solution exr:cpty-modulo
1. The entry for $x$ and $y$ is $\mathbb{P}(Z = y - x)$, with the difference modulo $m$. Each row and each column contains the same $m$ numbers in some order. So the channel is symmetric with one class, and @eq:cpty-one-class gives $C = \log m - H(Z)$.
2. Here $I(p, W) = H(Y) - 1$, so a law is best exactly if the output is uniform: $p(y) + p(y - 1) = \frac2m$ for each $y$. So $p(y + 2) = p(y)$ for each $y$. For odd $m$ steps of 2 reach every letter, and only the uniform law is best. For even $m$ the best laws are those with $p(y) = a$ for even $y$ and $p(y) = \frac2m - a$ for odd $y$, with any $a$ in $[0, \frac2m]$.
:::

::: solution exr:cpty-errors-erasures
With the outputs 0, ?, 1 the rows are $(1 - \alpha - \varepsilon, \alpha, \varepsilon)$ and $(\varepsilon, \alpha, 1 - \alpha - \varepsilon)$. The channel is symmetric with the classes $\{0, 1\}$ and $\{?\}$. So the uniform law is best, with $q = (\frac{1 - \alpha}2, \alpha, \frac{1 - \alpha}2)$. Put $r = \frac{\varepsilon}{1 - \alpha}$. This is the chance of an error if the bit is not lost. The row of 0 is $((1 - \alpha)(1 - r), \alpha, (1 - \alpha) r)$, so by @thm:cpty-symmetric
$$ C = D(W_0 \,\Vert\, q) = (1 - \alpha) \big( (1 - r) \log 2(1 - r) + r \log 2r \big) = (1 - \alpha)(1 - h(r)) . $$
:::

::: solution exr:cpty-all-best
1. By @cor:cpty-minimax, $D(W_x \,\Vert\, q^*) \le C$ for each $x$. Let $p$ be best. Then $pW = q^*$ by the same corollary, and by @thm:cpty-kkt each letter with $p(x) > 0$ has the divergence $C$. So $p(x) = 0$ if the divergence is smaller. Conversely, a law with the two properties satisfies @eq:cpty-kkt with $K = C$, so it is best.
2. The first two letters do the same. The law $(\frac14, \frac14, \frac12)$ has the output law $(\frac12, \frac12)$, and all rows have the same divergence $1 - h(0.1)$ from it. So $q^* = (\frac12, \frac12)$ and $C = 1 - h(0.1)$. No letter has a smaller divergence. The condition $pW = q^*$ says $0.9(p(1) + p(2)) + 0.1 p(3) = \frac12$, so $p(1) + p(2) = p(3) = \frac12$. The best laws are $(t, \frac12 - t, \frac12)$ with $0 \le t \le \frac12$.
:::

::: solution exr:cpty-cost
1. Let $p'$ be a law whose mean cost is at most the mean cost of $p$. By @lem:cpty-compensation, then by the condition, and then by $s \ge 0$,
$$ \begin{aligned} I(p', W) &\le \sum_x p'(x) D(W_x \,\Vert\, q) \le K + s \sum_x p'(x) b(x) \le K + s \sum_x p(x) b(x) \\ &= \sum_x p(x) D(W_x \,\Vert\, q) = I(p, W) . \end{aligned} $$
In the step to the last sum the condition holds with equality for each letter with $p(x) > 0$.
2. Without noise $D(W_x \,\Vert\, q) = \log \frac1{q(x)}$. Let $s$ solve $2^{-s} + 2^{-2s} = 1$. With $u = 2^{-s}$ this is $u + u^2 = 1$, so $u = \frac{\sqrt5 - 1}2$ and $2^s = \frac1u = \frac{1 + \sqrt5}2$. Take the law $q = (u, u^2)$ on the dot and the dash. Then $\log \frac1{q(x)} = s \, b(x)$ for both signs. For each law $p'$ this gives $I(p', W) \le s \sum_x p'(x) b(x)$, so the quotient is at most $s$. The law $p' = q$ reaches it. The largest value is $s = \log \frac{1 + \sqrt5}2 = 0.694$ bits in each second.
:::

::: solution exr:cpty-two-typewriters
1. The two typewriters have the capacities $\log 13$ and $\log 5$. By @prop:cpty-sum, $2^C = 13 + 5 = 18$ and $C = \log 18 = 4.170$. The chance of the large typewriter is $\frac{13}{18} = 0.722$.
2. Silence is a third channel with the capacity 0. The proposition for the sum of the desk and silence gives $2^C = 18 + 1$, so $C = \log 19 = 4.248$.
:::

::: solution exr:cpty-fixed-factor
*One best law.* Each best law $p$ satisfies $pW = q^*$. The rows are linearly independent, so this equation has at most one solution. Hence $p^*$ is the only best law, and $p_t \to p^*$ by @thm:cpty-blahut-arimoto.

*A lower bound for the gain.* For a vector $v$ let $|v|$ be its Euclidean length. The function $v \mapsto |vW|$ is continuous, since $vW$ is linear in $v$, and it is positive on the sphere $|v| = 1$, since the rows are linearly independent. The sphere is closed and bounded, so the function has a least value $a > 0$ there (@thm:cpt-heine-borel, @thm:mcont-extreme-value). So $|vW| \ge a |v|$ for each $v$. The number $d_{TV}(q^*, q_t)$ is half the sum of the numbers $|q^*(y) - q_t(y)|$, so it is at least $\frac12 |q^* - q_t|$. By @thm:mutu-pinsker,
$$ D(q^* \,\Vert\, q_t) \ge \frac2{\ln 2} \cdot \frac14 |q^* - q_t|^2 \ge \kappa |p^* - p_t|^2 , \qquad \kappa = \frac{a^2}{2 \ln 2} . $$

*An upper bound for the distance.* Let $D_t = D(p^* \,\Vert\, p_t)$. By $\ln s \le s - 1$,
$$ D_t \le \frac1{\ln 2} \sum_x p^*(x) \Big( \frac{p^*(x)}{p_t(x)} - 1 \Big) = \frac1{\ln 2} \sum_x \frac{(p^*(x) - p_t(x))^2}{p_t(x)} . $$
Let $m > 0$ be the least weight of $p^*$. Since $p_t \to p^*$, there is a $t_0$ such that all weights of $p_t$ are at least $\frac m2$ for $t \ge t_0$. Then $D_t \le K |p^* - p_t|^2$ with $K = \frac2{m \ln 2}$.

*The factor.* By @eq:cpty-gain and part 1 of the theorem, $D_t - D_{t+1} \ge D(q^* \,\Vert\, q_t)$. For $t \ge t_0$ this is at least $\kappa |p^* - p_t|^2 \ge \frac\kappa K D_t$. So $D_{t+1} \le \varrho D_t$ with $\varrho = \max(\frac12, 1 - \frac\kappa K) < 1$. The distance never increases, and $D_0 \le \log |\mathcal{X}|$. So $D_t \le \varrho^{t - t_0} \log |\mathcal{X}|$ for $t \ge t_0$.

The gain also gives $C - \log Z_t \le D_t$. With $I(p_{t+1}, W) \ge \log Z_t$ we get $C - I(p_{t+1}, W) \le D_t$. Put $c = \varrho^{-t_0 - 1} \log |\mathcal{X}|$. For $t \ge t_0 + 1$ we have $C - I(p_t, W) \le D_{t-1} \le c \, \varrho^t$. For $t \le t_0 + 1$ the error is at most $C \le \log |\mathcal{X}| \le c \, \varrho^t$.
:::

::: solution exr:cpty-convex
1. Let $X$ have the law $p$, and let $S$ be the choice of nature, independent of $X$. The reader who sees $(Y, S)$ has a channel whose row for $x$ consists of the numbers $\lambda W(y \mid x)$ and $(1 - \lambda) V(y \mid x)$. Its output law consists of the numbers $\lambda \, pW(y)$ and $(1 - \lambda) \, pV(y)$. In each quotient the factors $\lambda$ and $1 - \lambda$ cancel. So the divergence for the letter $x$ is $\lambda D(W_x \,\Vert\, pW) + (1 - \lambda) D(V_x \,\Vert\, pV)$, and by @eq:cpty-mean
$$ I(X; Y, S) = \lambda I(p, W) + (1 - \lambda) I(p, V) \le \lambda C(W) + (1 - \lambda) C(V) . $$
The largest value over $p$ is $C_2$, so the second inequality holds. The reader who sees only $Y$ forgets $S$, so $I(X; Y) \le I(X; Y, S) \le C_2$ by @thm:mutu-data-processing. The largest value of the left side is $C_1$. It is the capacity of the channel $\lambda W + (1 - \lambda) V$, so $C(\lambda W + (1 - \lambda) V) \le \lambda C(W) + (1 - \lambda) C(V)$.
2. The rows of $W$ are $(1, 0)$ and $(\frac12, \frac12)$, and those of $V$ are $(\frac12, \frac12)$ and $(0, 1)$. The mean has the rows $(\frac34, \frac14)$ and $(\frac14, \frac34)$, so $C_1 = 1 - h(\frac14) = 0.189$. For $C_2$ we need the largest value of $\frac12 (I(p, W) + I(p, V))$. It is concave in $p$, and it does not change if the two letters are exchanged. So the uniform law is best. By the symmetry both terms have the value 0.3113, and $C_2 = 0.311$. The right side is $C(W) = C(V) = 0.322$.
:::

::: solution exr:cpty-few-letters
Among all best laws let $p$ be one with the least number of letters with positive weight. Let $S$ be the set of these letters, and suppose $|S| > |\mathcal{Y}|$. The rows $W_x$ with $x \in S$ are more than $|\mathcal{Y}|$ vectors in a space of the dimension $|\mathcal{Y}|$. So there are numbers $c(x)$, not all 0, with $\sum_{x \in S} c(x) W_x = 0$. Put $c(x) = 0$ outside $S$. Add the entries of this vector: each row has the sum 1, so $\sum_x c(x) = 0$. So some $c(x)$ is negative.

For $t \ge 0$ the numbers $p(x) + t \, c(x)$ have the sum 1. Let $t$ grow from 0 until the first of them becomes 0. Then $p + tc$ is a law with fewer positive weights than $p$, and all of them belong to letters of $S$. Its output law is $pW + t \cdot 0 = q^*$. All letters of $S$ have the divergence $C$ from $q^*$. By @thm:cpty-kkt the law $p + tc$ is best. This contradicts the choice of $p$.
:::

::: solution exr:cpty-most-sources
Let $W$ be the channel with the rows $W_\theta = p_\theta$, as in @thm:cpty-redundancy. The idea is to mix $r$ with a law that is good for the sources outside $B$. Let $\beta = w(B)$. For $\beta = 0$ nothing is to prove. Let first $0 < \beta < 1$. Let $w'$ be the law $w$ restricted to the sources outside $B$ and divided by $1 - \beta$, and let $r'$ be its output law. Put $m = \beta r + (1 - \beta) r'$. By @lem:cpty-compensation for the best law $w$,
$$ R = I(w, W) \le \sum_\theta w(\theta) \, D(p_\theta \,\Vert\, m) . $$

For $\theta \in B$ we use $m(x) \ge \beta r(x)$. So $D(p_\theta \,\Vert\, m) \le D(p_\theta \,\Vert\, r) + \log \frac1\beta \le (1 - \varepsilon) R + \log \frac1\beta$. For $\theta \notin B$ we use $m(x) \ge (1 - \beta) r'(x)$. So $D(p_\theta \,\Vert\, m) \le D(p_\theta \,\Vert\, r') + \log \frac1{1 - \beta}$. The mean of $D(p_\theta \,\Vert\, r')$ under $w'$ is the information for the input law $w'$, and this is at most $R$. Together
$$ R \le \beta \Big( (1 - \varepsilon) R + \log \frac1\beta \Big) + (1 - \beta) \Big( R + \log \frac1{1 - \beta} \Big) , $$
that is, $\varepsilon \beta R \le \beta \log \frac1\beta + (1 - \beta) \log \frac1{1 - \beta}$. By $\ln s \le s - 1$ with $s = \frac1{1 - \beta}$ the last term is at most $\frac\beta{\ln 2} = \beta \log e$. Divide by $\beta$. This gives $\varepsilon R \le \log \frac{e}\beta$, and this is the claim.

For $\beta = 1$ all sources with $w(\theta) > 0$ lie in $B$. Then $R \le \sum_\theta w(\theta) D(p_\theta \,\Vert\, r) \le (1 - \varepsilon) R$, so $R = 0$, and the claim says $1 \le e$.

If $R$ is large, the bound is tiny. Then for each law $r$ nearly all sources, measured by $w$, cost more than $(1 - \varepsilon) R$. So the price is not caused by a few bad sources, and no code can avoid it for a large part of the family.
:::

::: solution exr:cpty-random-channels
We use the generator PCG of Go's package `math/rand/v2` with the seed $(7, 100)$. The numbers are checked in `examples/P5/capacity/`.

1. The least number of steps is 39, the middle one is 191, and the largest one is 7253.
2. Only 8 of the 100 channels have a best law that uses all four letters. For them the numbers of steps lie between 132 and 1370. The 5 slowest channels need at least 1529 steps. Each of them has an unused letter $x$ whose divergence is only a little smaller than the capacity, by less than 0.005. In each step the weight of such a letter is multiplied by $2^{D(W_x \Vert q_t)}/Z_t$, and this factor tends to $2^{D(W_x \Vert q^*) - C}$. If the exponent is close to 0, the weight falls slowly. The other 95 channels have no unused letter that is so close.
:::

::: solution exr:cpty-lean-half
Mathlib knows that the binary entropy has the value $\ln 2$ only at $\frac12$, and that it is strictly increasing on $[0, \frac12]$.

```lean
import Mathlib.Analysis.SpecialFunctions.BinaryEntropy
import Mathlib.Tactic

theorem bsc_capacity_eq_zero (p : ℝ) :
    1 - Real.binEntropy p / Real.log 2 = 0 ↔ p = 1 / 2 := by
  have h2 : Real.log 2 ≠ 0 := (Real.log_pos one_lt_two).ne'
  rw [sub_eq_zero, eq_comm, div_eq_one_iff_eq h2,
    Real.binEntropy_eq_log_two, one_div]

theorem bsc_capacity_lt {p q : ℝ} (hp : 0 ≤ p) (hpq : p < q)
    (hq : q ≤ 1 / 2) :
    1 - Real.binEntropy q / Real.log 2 <
      1 - Real.binEntropy p / Real.log 2 := by
  have hq' : q ≤ 2⁻¹ := by rwa [one_div] at hq
  have h : Real.binEntropy p < Real.binEntropy q :=
    Real.binEntropy_strictMonoOn ⟨hp, hpq.le.trans hq'⟩
      ⟨hp.trans hpq.le, hq'⟩ hpq
  have h2 : 0 < Real.log 2 := Real.log_pos one_lt_two
  exact sub_lt_sub_left (div_lt_div_of_pos_right h h2) 1
```
:::
