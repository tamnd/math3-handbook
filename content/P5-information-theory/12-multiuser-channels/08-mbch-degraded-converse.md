---
title: Clouds are the best plan
---

To show that no code beats the clouds, we have to find a letter $U$ in an arbitrary code. No one put it there. The trick is to read it off from what the strong receiver has seen so far.

## The converse

::: theorem thm:mbch-degraded-converse (The region of a degraded broadcast channel) {lean="none: not in Mathlib"}
The capacity region of a degraded broadcast channel is the closure of $\mathcal{D}$. More precisely, if an $(n, M_1, M_2)$ code has the average error $e$ and $R_j = \frac1n \log M_j$, then the point with the coordinates $r_j = \max\big( (1 - e) R_j - \frac1n, \, 0 \big)$ lies in $\mathcal{D}$, for the physically degraded channel.
:::

::: proof
Assume that the channel is physically degraded. The messages are independent and uniform.

*The strong receiver.* We have $\log M_1 = H(m_1 \mid m_2)$. As in @eq:mbch-fano-one, Fano's inequality gives $(1 - e) \log M_1 - 1 \le I(m_1; Y^n \mid m_2)$. Put
$$ U_i = (m_2, Y^{i-1}) , \qquad i = 1, \ldots, n . $$ {#eq:mbch-auxiliary}
Given $X_i$, the pair $(Y_i, Z_i)$ does not depend on the messages and on the earlier outputs. So $U_i \to X_i \to Y_i \to Z_i$. The chain rule for the information gives
$$ I(m_1; Y^n \mid m_2) = \sum_{i=1}^n I(m_1; Y_i \mid U_i) \le \sum_{i=1}^n I(X_i; Y_i \mid U_i) . $$ {#eq:mbch-strong-sum}
The last step holds because $H(Y_i \mid U_i, m_1) \ge H(Y_i \mid U_i, m_1, X_i) = H(Y_i \mid X_i) = H(Y_i \mid U_i, X_i)$.

*The weak receiver.* Fano's inequality gives $(1 - e) \log M_2 - 1 \le I(m_2; Z^n)$. By the chain rule
$$ I(m_2; Z^n) = \sum_{i=1}^n I(m_2; Z_i \mid Z^{i-1}) \le \sum_{i=1}^n I(m_2, Z^{i-1}, Y^{i-1}; Z_i) . $$
By @eq:mbch-physically each $Z_l$ is made from $Y_l$ with a separate noise. So given $(m_2, Y^{i-1})$, the word $Z^{i-1}$ says nothing more about $Z_i$, and
$$ (1 - e) \log M_2 - 1 \le \sum_{i=1}^n I(U_i; Z_i) . $$ {#eq:mbch-weak-sum}

*One letter for all places.* Let $J$ be uniform on $\{1, \ldots, n\}$ and independent of everything else. Put $U = (J, U_J)$, $X = X_J$, $Y = Y_J$ and $Z = Z_J$. Then $U$ has finitely many values, and $U \to X \to Y \to Z$ with the channel $W$. The two sums become
$$ \frac1n \sum_{i=1}^n I(X_i; Y_i \mid U_i) = I(X; Y \mid U) , \qquad \frac1n \sum_{i=1}^n I(U_i; Z_i) = I(U_J; Z \mid J) \le I(U; Z) . $$ {#eq:mbch-one-letter}
So $(r_1, r_2)$ satisfies @eq:mbch-degraded-pairs with this $U$, and it lies in $\mathcal{D}$.

*The region.* Let $(R_1, R_2)$ be achievable. With each point $\mathcal{D}$ contains all points with smaller coordinates $\ge 0$. So we may lower the rates of the codes to $R_1$ and $R_2$, and the points of $\mathcal{D}$ that we get tend to $(R_1, R_2)$. Hence the region lies in the closure. @thm:mbch-degraded-coding gives the other half, and @prop:mbch-marginals gives the claim for all degraded channels.
:::

The number of values of $U$ in this proof grows with $n$. It is known that $\min(|\mathcal{X}|, |\mathcal{Y}|, |\mathcal{Z}|) + 1$ values are enough [@elgamalkim2010]. We do not prove this and do not use it. For the binary symmetric channels we now find the best $U$ in another way.

## Mrs. Gerber's lemma

The weak receiver sees $Y$ with more noise. How much does the noise raise an entropy $H(Y \mid U)$? If $U$ is constant and $Y$ is a bit with the entropy $v$, the answer is a formula. The function $h$ rises from 0 to 1 on $[0, \frac12]$. Let $h^{-1}(v) \in [0, \frac12]$ be its inverse there. For $0 \le q \le \frac12$ put
$$ f_q(v) = h\big( h^{-1}(v) * q \big) , \qquad 0 \le v \le 1 . $$ {#eq:mbch-gerber-function}
This is the entropy after noise $q$. @fig:mbch-gerber shows it for three values of $q$. For general $U$ we need that it is convex. This is the main part of **Mrs. Gerber's lemma**.

::: figure fig:mbch-gerber {fig=p5-mbch-gerber width=0.75}
The entropy $f_q(v)$ of a bit after noise, as a function of its entropy $v$ before, for $q = 0.02$, $q = 0.11$ and $q = 0.25$. Each curve starts at $h(q)$, ends at $(1, 1)$ and is convex. The dashed line is the case $q = 0$.
:::

::: lemma lem:mbch-gerber (Mrs. Gerber's lemma) {lean="none: not in Mathlib"}
Let $0 \le q \le \frac12$.

1. The function $f_q$ is continuous, convex and does not decrease on $[0, 1]$.
2. Let $U$ have finitely many values, let $Y$ be a bit, and let $Z = Y \oplus B$, where the bit $B$ is 1 with the chance $q$ and is independent of $(U, Y)$. Then
$$ H(Z \mid U) \ge f_q\big( H(Y \mid U) \big) . $$ {#eq:mbch-gerber}
:::

::: proof
*Part 1.* The function $h$ is continuous and rises strictly on $[0, \frac12]$, so $h^{-1}$ is continuous, and so is $f_q$. For $q = 0$ we have $f_q(v) = v$, and for $q = \frac12$ we have $f_q(v) = 1$. Let $0 < q < \frac12$, put $c = 1 - 2q$, and take $0 < v < 1$. Let $w = h^{-1}(v)$ and $x = 1 - 2w$, so $0 < x < 1$. By @eq:mutu-star $1 - 2 (w * q) = c x$. Put $L(x) = \ln \frac{1 + x}{1 - x}$. Then $h'(w) = \log \frac{1 - w}w = L(x) / \ln 2$, and the chain rule of calculus gives
$$ f_q'(v) = \frac{c \, h'(w * q)}{h'(w)} = \frac{c \, L(c x)}{L(x)} > 0 . $$ {#eq:mbch-gerber-slope}
If $v$ rises, then $w$ rises and $x$ falls. So we have to show that $L(cx) / L(x)$ falls when $x$ rises. Since $L'(x) = \frac2{1 - x^2}$, the derivative of its logarithm is
$$ \frac{c L'(cx)}{L(cx)} - \frac{L'(x)}{L(x)} = \frac1x \Big( \frac1{g(cx)} - \frac1{g(x)} \Big) \qquad \text{with} \quad g(x) = \frac{(1 - x^2) \, L(x)}{2x} . $$ {#eq:mbch-gerber-log}
The series $\frac12 L(x) = x + \frac{x^3}3 + \frac{x^5}5 + \cdots$ gives
$$ g(x) = (1 - x^2) \Big( 1 + \frac{x^2}3 + \frac{x^4}5 + \cdots \Big) = 1 - \sum_{j=1}^\infty \Big( \frac1{2j - 1} - \frac1{2j + 1} \Big) x^{2j} . $$
So $g$ falls strictly on $(0, 1)$, and $g(cx) > g(x) > 0$. The difference in @eq:mbch-gerber-log is negative. Hence $f_q'$ rises, and $f_q$ is convex on $(0, 1)$ by @prop:convex-second-derivative. By continuity the inequality of convexity also holds at the ends 0 and 1.

*Part 2.* Given $U = u$, let $Y$ be 1 with the chance $w_u$. Then $Z$ is 1 with the chance $w_u * q$. If $w_u \le \frac12$, then $H(Z \mid U = u) = h(w_u * q) = f_q(h(w_u))$. If $w_u > \frac12$, the same holds, because $(1 - w_u) * q = 1 - (w_u * q)$ and $h$ has the same value at $s$ and $1 - s$. The mean over $u$ and @prop:jensen-finite give
$$ H(Z \mid U) = \sum_u p(u) f_q\big( H(Y \mid U = u) \big) \ge f_q\Big( \sum_u p(u) H(Y \mid U = u) \Big) = f_q\big( H(Y \mid U) \big) . $$
:::

So for a given entropy $H(Y \mid U)$ the noise raises the entropy least if $Y$ has the same noise for each $u$. The entropy power inequality @eq:gchn-epi says something similar for normal noise. There the normal laws are the best ones, and here it is the binary symmetric channel.

## The region of two binary symmetric channels

::: theorem thm:mbch-bsc-broadcast (Two binary symmetric channels) {lean="none: not in Mathlib"}
Let the channels to $Y$ and $Z$ be binary symmetric with the noises $0 \le p_1 < p_2 < \frac12$. The capacity region is the set of all pairs $(R_1, R_2)$ of numbers $\ge 0$ for which some $\beta \in [0, \frac12]$ satisfies
$$ R_1 \le h(\beta * p_1) - h(p_1) , \qquad R_2 \le 1 - h(\beta * p_2) . $$ {#eq:mbch-bsc-region}
:::

The plan has four lines. The clouds of @ex:mbch-bsc-clouds reach all these pairs. For any other $U$ measure the size of the cloud by $H(Y \mid U)$, and call it $h(\beta * p_1)$. Mrs. Gerber's lemma then bounds $H(Z \mid U)$ from below. The set in the theorem is closed, so taking the closure adds no point.

::: proof
Let $\mathcal{S}$ be the set in the theorem. By @ex:mbch-bsc-clouds and @thm:mbch-degraded-coding it lies in the region.

Now let $(r_1, r_2) \in \mathcal{D}$, with some $U$. We may take $Z = Y \oplus B$, where $B$ is independent of $(U, X, Y)$ and is 1 with the chance $q$ of @eq:mbch-extra-noise. Then $H(Y \mid U) \ge H(Y \mid U, X) = h(p_1)$ and $H(Y \mid U) \le 1$. The function $\beta \mapsto h(\beta * p_1)$ is continuous on $[0, \frac12]$ and runs from $h(p_1)$ to 1. By @thm:intermediate-value there is a $\beta$ with $H(Y \mid U) = h(\beta * p_1)$. So
$$ r_1 \le H(Y \mid U) - H(Y \mid X) = h(\beta * p_1) - h(p_1) . $$
Since $\beta * p_1 \le \frac12$, it is the value of $h^{-1}$ at $H(Y \mid U)$. By @lem:mbch-gerber $H(Z \mid U) \ge h\big( (\beta * p_1) * q \big) = h(\beta * p_2)$. And $H(Z) \le 1$, so $r_2 \le H(Z) - H(Z \mid U) \le 1 - h(\beta * p_2)$. Hence $\mathcal{D} \subseteq \mathcal{S}$.

It remains to show that $\mathcal{S}$ is closed. Let points of $\mathcal{S}$ with the values $\beta_k$ tend to $(R_1, R_2)$. A subsequence of the $\beta_k$ tends to some $\beta \in [0, \frac12]$. All functions in @eq:mbch-bsc-region are continuous, so $(R_1, R_2)$ satisfies the conditions with this $\beta$. By @thm:mbch-degraded-converse the region is the closure of $\mathcal{D}$, and it lies in $\mathcal{S}$.
:::

@fig:mbch-region compares the region with the turns. For $\beta = 0.05$, 0.1, 0.2 and 0.3 the strong receiver gets 0.167, 0.298, 0.492 and 0.618. With turns and the same rate for the weak receiver it gets 0.144, 0.269, 0.468 and 0.606.

::: figure fig:mbch-region {fig=p5-mbch-region width=0.8}
The capacity region for the noises 0.05 and 0.2. The curve belongs to the clouds, with $\beta$ from 0 at the upper left end to $\frac12$ at the lower right end. The dashed line shows the turns. The points mark $\beta = 0.05$, 0.1, 0.2 and 0.3.
:::

::: check chk:mbch-degraded-converse
1. Where does the proof of @thm:mbch-degraded-converse use that $m_1$ and $m_2$ are independent?
2. Why is $I(U_i; Z_i)$ not smaller than $I(m_2; Z_i \mid Z^{i-1})$?
3. A bit $Y$ has $H(Y \mid U) = 0.469 = h(0.1)$ and passes a binary symmetric channel with $q = 0.2$. What is the least possible value of $H(Z \mid U)$?
4. What do the two bounds in @eq:mbch-bsc-region say for $p_1 = p_2$?
:::
