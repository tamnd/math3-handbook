---
title: Two formulas
---

For two sources we can find $R(D)$ with a pencil: a coin, and a letter with a uniform law. In both cases the damage is the share of errors. The proofs have two halves. An inequality shows that no test channel has less information. Then we exhibit a channel that reaches the bound.

## A coin

The second half has a trick. We need a channel from $X$ to $\hat X$, but we build it *backward*. We start with the answer $\hat X$, add noise to it, and choose the law of $\hat X$ such that the sum has the law of the source. @fig:ratd-backward shows this for one coin.

::: figure fig:ratd-backward {fig=p5-ratd-backward width=1.0 panels=2}
The best channel for the coin $p = 0.2$ and $D = 0.1$. (a) Backward: the answer $\hat X$ is one with the chance 0.125, and noise 0.1 turns it into $X$. (b) Forward: the same pair of letters, read from $X$ to $\hat X$. A zero is nearly always kept, and a one is lost with the chance 0.4375.
:::

::: theorem thm:ratd-binary (A coin) {lean="none: a new tie, not in Mathlib"}
Let $X$ be a bit with $\mathbb{P}(X = 1) = p$ and $0 \le p \le \frac12$, and let $d$ be the share of errors. Then
$$ R(D) = \begin{cases} h(p) - h(D) & \text{for } 0 \le D \le p , \\ 0 & \text{for } D \ge p . \end{cases} $$ {#eq:ratd-binary}
:::

::: proof
For $D \ge p$ the constant answer 0 is allowed, so $R(D) = 0$. For $D = p$ this agrees with $h(p) - h(p)$.

*The bound.* Let $D \le p$, and let $W$ be a test channel with $e = \mathbb{P}(\hat X \ne X) \le D$. Let $Z = X \oplus \hat X$ be the sum modulo 2, so $\mathbb{P}(Z = 1) = e$. If $\hat X$ is known, then $X$ and $Z$ determine each other. So
$$ I(X; \hat X) = H(X) - H(X \mid \hat X) = h(p) - H(Z \mid \hat X) \ge h(p) - H(Z) = h(p) - h(e) \ge h(p) - h(D) . $$ {#eq:ratd-binary-bound}
The first inequality is @thm:entr-conditioning. The second holds because $h$ increases on $[0, \frac12]$ and $e \le D \le \frac12$.

*The channel.* Let $D < p$. Then $1 - 2D > 0$, and
$$ r = \frac{p - D}{1 - 2D} $$ {#eq:ratd-backward}
lies in $[0, 1]$, because $p - D \le 1 - 2D$ is the same as $p + D \le 1$. Let $\hat X$ be one with the chance $r$. Let $Z$ be a bit that is independent of $\hat X$, with $\mathbb{P}(Z = 1) = D$. Put $X = \hat X \oplus Z$. Then
$$ \mathbb{P}(X = 1) = r (1 - D) + (1 - r) D = D + r (1 - 2D) = p . $$
So $X$ has the law of the source, and the pair $(X, \hat X)$ belongs to some test channel. Its share of errors is $\mathbb{P}(Z = 1) = D$. Both inequalities in @eq:ratd-binary-bound are equalities, since $Z$ is independent of $\hat X$ and $e = D$.
:::

For $p > \frac12$ we exchange heads and tails, so $1 - p$ takes the place of $p$. For the fair coin the formula is $R(D) = 1 - h(D)$. This is the equation @eq:ratd-half of the opening.

::: example ex:ratd-coin (The coin with the chance 0.2)
To store 1000 tosses without errors we need about $1000 \cdot h(0.2) = 722$ bits. We accept a share of errors of 0.1. Then $R(0.1) = h(0.2) - h(0.1) = 0.7219 - 0.4690 = 0.2529$, so about 253 bits are enough. Half of the damage of a blind guess saves two thirds of the bits.

Here $r = \frac{0.1}{0.8} = 0.125$. The coin shows a one in 20 percent of the cases, but the best answers contain only 12.5 percent ones. The rare letter is rarer still in the answers. The forward channel makes a one from a zero with the chance $\frac{0.125 \cdot 0.1}{0.8} = 0.0156$, and a zero from a one with the chance $\frac{0.875 \cdot 0.1}{0.2} = 0.4375$. For a fair coin and $D = 0.1$ we get $R = 0.5310$, the capacity of the channel with the noise 0.1.
:::

## A uniform letter

::: proposition prop:ratd-uniform (A uniform letter) {lean="none: not in Mathlib"}
Let $X$ be uniform on $m \ge 2$ letters, let the answers be the same letters, and let $d$ be the share of errors. Then
$$ R(D) = \log m - h(D) - D \log(m - 1) \qquad \text{for } 0 \le D \le 1 - \frac1m , $$ {#eq:ratd-uniform}
and $R(D) = 0$ for $D \ge 1 - \frac1m$.
:::

::: proof
A constant answer is wrong with the chance $1 - \frac1m$. This gives the last claim.

Let $D \le 1 - \frac1m$, and let $W$ be a test channel with $e = \mathbb{P}(\hat X \ne X) \le D$. Read $\hat X$ as a guess for $X$. Fano's inequality (@thm:cnvs-fano) says that $H(X \mid \hat X) \le \varphi_m(e)$ with $\varphi_m(e) = h(e) + e \log(m - 1)$. The function $\varphi_m$ increases on $[0, 1 - \frac1m]$, so $I(X; \hat X) \ge \log m - \varphi_m(D)$.

For the equality let $\hat X$ be uniform. Given $\hat X$, let $X = \hat X$ with the chance $1 - D$, and let $X$ be each other letter with the chance $\frac D{m-1}$. By symmetry $X$ is uniform. The share of errors is $D$, and $H(X \mid \hat X) = \varphi_m(D)$. For $D = 1 - \frac1m$ all letters have the chance $\frac1m$ given $\hat X$, and the formula gives 0.
:::

For a fair die and $D = \frac12$ this is $2.585 - 1 - \frac12 \cdot 2.322 = 0.424$ bits. So 424 bits are enough to repeat about 500 of 1000 throws. A guess without any bits gets 167 of them.

## A picture for the fair coin

The number $1 - h(D)$ also comes from a count. The $2^n$ words of $n$ bits are the points of a space, and the Hamming distance counts the places where two words differ. Take a table with $M$ words. The words within the distance $Dn$ of one row form a ball. If every word has a row within this distance, the balls cover the space.

@fig:ratd-cover shows the smallest case that is not trivial, with $n = 3$ and two balls. This is the majority code of @ex:ratd-three-bits.

::: figure fig:ratd-cover {fig=p5-ratd-cover width=1.0 panels=2}
The eight words of three bits as the corners of a cube. (a) The ball around 000 holds the words with at most one error. (b) The balls around 000 and 111 cover the cube, and they do not overlap.
:::

::: proposition prop:ratd-cover (Balls that cover) {lean="none: not in Mathlib"}
Let $0 \le a \le \frac12$. If each of the $2^n$ words of $n$ bits has a distance of at most $an$ from one of $M$ words, then $M \ge 2^{n (1 - h(a))}$.
:::

::: proof
By @cor:aepr-ball a ball holds at most $2^{n h(a)}$ words. The $M$ balls together hold all $2^n$ words, so $M \cdot 2^{n h(a)} \ge 2^n$.
:::

For $n = 1000$ and $a = 0.1$ a ball has $2^{464.6}$ words, so a table needs at least $2^{535.4}$ rows. The bound of the proposition is $2^{531.0}$. The proposition asks for a small distance for *every* word. The function $R(D)$ asks only for a small mean. By @thm:ratd-converse the lower bound for the rate is the same for the mean.

::: check chk:ratd-examples
1. Compute $R(\frac14)$ for the coin with $p = \frac12$, and then for the coin with $p = \frac14$.
2. In the proof of @thm:ratd-binary, what is $\hat X$ for $D = 0$?
3. A letter is uniform on 4 letters, and half of the answers may be wrong. How many bits for each letter are needed?
4. Three words of 5 bits are given. Can the balls with the radius 1 around them cover all 32 words?
:::
