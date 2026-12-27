---
title: A code that one can build
---

In 2009 Erdal Arıkan published codes with a proof that they reach capacity and with a fast encoder and decoder [@arikan2009]. We prove this for the binary erasure channel, where each step is a short computation. The channel loses a bit with the chance $\alpha$, and the receiver sees which bits are lost.

## One step

Take two uses of an erasure channel that loses a bit with the chance $z$. Do not send two bits $u_1, u_2$ directly. Send
$$ x_1 = u_1 + u_2 , \qquad x_2 = u_2 \qquad (\text{modulo } 2) . $$ {#eq:ccth-polar-step}
The receiver finds $u_1$ first, and then $u_2$.

- To know $u_1 = x_1 + x_2$, both bits must arrive. So $u_1$ is lost with the chance $1 - (1 - z)^2 = 2z - z^2$. This is worse than $z$.
- Suppose that $u_1$ is known. Then $u_2 = x_2 = x_1 + u_1$, so one of the two bits is enough. So $u_2$ is lost with the chance $z^2$. This is better than $z$.

The mean of the two chances is $\frac12 (2z - z^2 + z^2) = z$. Nothing is won or lost on average, but the two new channels are different, as @fig:ccth-polar-step shows. If we repeat the step, the numbers move apart until nearly all are close to 0 or to 1. This is **channel polarization**. Then we send data through the good channels and the fixed bit 0 through the bad ones.

::: figure fig:ccth-polar-step {fig=p5-ccth-polar-step width=1.0 panels=2}
Left: two bits are combined before they enter two copies of the channel. Right: the two new channels for $z = 0.5$. The first bit is lost with the chance 0.75, and the second one with 0.25 if the first is known.
:::

## The whole transform

Let $N = 2^n$. The transform $T_n$ turns a word $u$ of $N$ bits into a word $x$ of $N$ bits. $T_0$ changes nothing. For $n \ge 1$ form two words of $\frac N2$ bits,
$$ a_j = u_{2j - 1} + u_{2j} , \qquad b_j = u_{2j} , \qquad 1 \le j \le \tfrac N2 , $$ {#eq:ccth-polar-halves}
and let $T_n(u)$ be the word $T_{n-1}(a)$ followed by the word $T_{n-1}(b)$. We can go back from $(a, b)$ to $u$, so $T_n$ is a bijection. The numbers $Z_n(i)$ belong to it. Let $Z_0(1) = \alpha$ and
$$ Z_n(2j - 1) = 2z - z^2 , \qquad Z_n(2j) = z^2 , \qquad \text{with } z = Z_{n-1}(j) . $$ {#eq:ccth-polar-z}

::: lemma lem:ccth-polar-channels (Each place is an erasure channel) {lean="none: not in Mathlib"}
Let $U$ be a uniform word of $N = 2^n$ bits, and let $Y$ be the output when $T_n(U)$ goes through the erasure channel. Fix the set $E$ of the lost places and a number $i$. Then one of two cases holds, and $E$ and $i$ decide which.

- *Known.* $U_i$ is a function of $Y$ and $U_1, \ldots, U_{i-1}$.
- *Lost.* Given $Y$ and $U_1, \ldots, U_{i-1}$, the bit $U_i$ is a fair bit.

For a random set $E$ from the channel, the second case has the chance $Z_n(i)$.
:::

::: proof
We use induction on $n$. For $n = 0$ the bit $U_1$ is known if it arrives and fair if it is lost. Let $n \ge 1$, and let $A, B$ be the two words of @eq:ccth-polar-halves for $U$. They are independent and uniform. The first half $Y'$ of the output comes from $T_{n-1}(A)$ and the second half $Y''$ from $T_{n-1}(B)$. So $(A, Y')$ and $(B, Y'')$ are independent. To know $U_1, \ldots, U_{2j - 2}$ is the same as to know $A_1, \ldots, A_{j-1}$ and $B_1, \ldots, B_{j-1}$. Call this, together with $Y$, the past. By the induction hypothesis $A_j$ is known or lost, and so is $B_j$, and given the past they are independent.

*The place $2j - 1$.* Here $U_{2j - 1} = A_j + B_j$. If both bits are known, it is known. If at least one of them is lost, the sum of a fair bit and an independent bit is fair, so $U_{2j - 1}$ is lost. The two halves have independent losses, so this has the chance $1 - (1 - z)^2$ with $z = Z_{n-1}(j)$.

*The place $2j$.* Here $U_{2j} = B_j$, and $A_j + B_j$ belongs to the past now. If $B_j$ or $A_j$ is known, then $U_{2j}$ is known. If both are lost, the pair $(A_j, B_j)$ is uniform on four values. Given its sum, $B_j$ is still fair. This has the chance $z^2$.
:::

## The code

Choose a set $S$ of $K$ places. The $K$ message bits go to the places in $S$. All other places get the bit 0, and the receiver knows this. The transform gives the codeword of length $N$.

The decoder finds $u_1, u_2, \ldots, u_N$ in this order. For $i$ outside $S$ it takes $u_i = 0$. For $i$ in $S$ it computes $u_i$ if this place is known, and otherwise it stops and answers "I cannot decide".

::: proposition prop:ccth-polar-code (The error of the code) {lean="none: not in Mathlib"}
The code with the set $S$ has $2^K$ messages, and its maximal error is at most $\sum_{i \in S} Z_n(i)$. The encoder needs $\frac n2 N$ additions of bits, and the decoder needs at most $\frac32 n N$ steps of a fixed size.
:::

::: proof
*The error.* The rule for a known place is a function that gives the right bit for each word $u$, so also for words with zeros outside $S$. So the decoder finds the whole word if all places in $S$ are known. Whether a place is known depends only on the lost places, not on the message. By the union bound each message has an error of at most $\sum_{i \in S} Z_n(i)$.

*The encoder.* Let $c_n$ be the number of additions. The step @eq:ccth-polar-halves needs $\frac N2$ of them, so $c_n = 2 c_{n-1} + \frac N2$ and $c_0 = 0$. The solution is $c_n = \frac n2 N$.

*The decoder.* It runs two decoders of half the length, one for $a$ and one for $b$. For each $j$ they report $a_j$ and $b_j$, each as a bit or as "lost". The decoder computes $u_{2j - 1}$, then $u_{2j}$, and it tells the small decoders the true values $a_j = u_{2j - 1} + u_{2j}$ and $b_j = u_{2j}$. These are 3 steps for each $j$. So $d_n = 2 d_{n-1} + \frac32 N$ and $d_0 = 0$, which gives $d_n = \frac32 n N$.
:::

::: example ex:ccth-polar-eight (Eight channels)
Let $\alpha = \frac12$. One step gives 0.75 and 0.25. Two steps give 0.9375, 0.5625, 0.4375 and 0.0625. Three steps give

| $i$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $Z_3(i)$ | 0.9961 | 0.8789 | 0.8086 | 0.3164 | 0.6836 | 0.1914 | 0.1211 | 0.0039 |

The four best places are 8, 7, 6 and 4. With them the code sends 4 bits in 8 uses, and its error is at most 0.633. This is a poor code. For $N = 1024$ the picture is better: the 309 best places have the sum 0.00093. So 309 bits go through with an error below 0.001. The encoder needs 5120 additions, and the decoder needs at most 15,360 steps.
:::

@fig:ccth-polar shows how the numbers move toward 0 and 1.

::: figure fig:ccth-polar {fig=p5-ccth-polar width=1.0 panels=3}
The numbers $Z_n(i)$ for $\alpha = \frac12$, sorted by size, for $n = 4$, $n = 8$ and $n = 12$. The horizontal axis is the share of the places. The middle part between 0 and 1 becomes narrower. The dashed line is at the share $1 - \alpha$.
:::

## The proof that it reaches capacity

::: theorem thm:ccth-polar-bec (Polar codes for the erasure channel) {lean="none: not in Mathlib"}
Let $0 < \alpha < 1$ and $0 \le R < 1 - \alpha$. For each $n \ge 1$ let $S_n$ be a set of $\lceil RN \rceil$ places with the smallest numbers $Z_n(i)$, where $N = 2^n$. Then $\sum_{i \in S_n} Z_n(i) \to 0$ for $n \to \infty$. So these codes have the length $N$, a rate of at least $R$, and maximal errors that go to 0.
:::

For $\alpha = 0$ all numbers are 0, and for $\alpha = 1$ the capacity is 0.

::: proof
Choose a place $i$ at random, with the same chance for each of the $N$ places, and let $Z_n$ be its number. By @eq:ccth-polar-z we get $Z_n$ also in this way: start with $Z_0 = \alpha$ and toss a fair coin $n$ times. Each toss turns $z$ into $2z - z^2$ or into $z^2$. So a statement on the share of the places is a statement on a chance.

*Step 1: the mean stays.* The mean of $2z - z^2$ and $z^2$ is $z$. So $\mathbb{E}(Z_n) = \alpha$ for each $n$.

*Step 2: the middle dies out.* Let $f(z) = \sqrt{z (1 - z)}$. This is large in the middle and 0 at both ends. We have
$$ f(z^2) = f(z) \sqrt{z + z^2} , \qquad f(2z - z^2) = f(z) \sqrt{(1 - z) + (1 - z)^2} . $$ {#eq:ccth-polar-f}
Let $g(u) = \sqrt{u + u^2}$. For $u > 0$ its second derivative is $- \frac1{4 g(u)^3} < 0$, so $g$ is concave on $[0, 1]$. Hence $\frac12 (g(z) + g(1 - z)) \le g(\frac12) = \frac{\sqrt3}2$. So a coin toss multiplies $f$ on average by at most $\frac{\sqrt3}2$, and with $f(\alpha) \le \frac12$
$$ \mathbb{E} f(Z_n) \le \tfrac12 \Big( \frac{\sqrt3}2 \Big)^n . $$ {#eq:ccth-polar-mean}

*Step 3: most numbers are near the ends.* Let $n \ge 11$, $m = \lfloor \frac n{11} \rfloor$ and $n_0 = n - m$. Then $n_0 \ge 10 m$ and $n_0 \ge 10$. By @thm:markov-inequality
$$ \mathbb{P}\big( f(Z_{n_0}) \ge 0.9^{n_0} \big) \le \tfrac12 \Big( \frac{\sqrt3}{1.8} \Big)^{n_0} \le \tfrac12 \cdot 0.9623^{n_0} . $$
Otherwise $Z_{n_0} (1 - Z_{n_0}) < 0.81^{n_0}$. One of the two factors is at least $\frac12$, so the other one is less than $\eta = 2 \cdot 0.81^{n_0}$. So $Z_{n_0}$ is in the *lower group*, below $\eta$, or in the *upper group*, above $1 - \eta$. Here $\eta < 0.25$. By step 1, $\alpha \ge (1 - \eta) \, \mathbb{P}(\text{upper group})$. Therefore
$$ \mathbb{P}(\text{lower group}) \ge 1 - \frac\alpha{1 - \eta} - \tfrac12 \cdot 0.9623^{n_0} , $$ {#eq:ccth-polar-lower}
and the right side tends to $1 - \alpha$.

*Step 4: the last $m$ steps.* Suppose that $Z_{n_0}$ is in the lower group. Let $L = - \log Z$. A step to $z^2$ doubles $L$. A step to $2z - z^2 \le 2z$ lowers $L$ by at most 1. Let $L_0$ be the value after $n_0$ steps. After more steps with $\ell$ losses and $d$ doublings we have $L \ge (L_0 - \ell) \, 2^d$. This follows by induction: a doubling is clear, and for a loss $(L_0 - \ell) 2^d - 1 \ge (L_0 - \ell - 1) 2^d$. So the worst case is that all losses come first. Now
$$ L_0 > - \log \eta = n_0 \log \tfrac1{0.81} - 1 \ge 10 m \cdot 0.304 - 1 = 3.04 m - 1 . $$
So after $m$ steps with $d$ doublings $L \ge (L_0 - m) \, 2^d \ge (2.04 m - 1) \, 2^d \ge m \, 2^d$, since $m \ge 1$.

The number $d$ counts the heads in $m$ tosses that are independent of $Z_{n_0}$. By @thm:hoeffding, $\mathbb{P}(d < \frac m3) \le e^{-2 m / 36} = e^{-m/18}$. So
$$ \mathbb{P}\big( Z_n \le 2^{-m \, 2^{m/3}} \big) \ge \mathbb{P}(\text{lower group}) - e^{-m/18} . $$ {#eq:ccth-polar-good}

*The end.* The right side of @eq:ccth-polar-good tends to $1 - \alpha > R$. So for large $n$ at least $\lceil RN \rceil$ places have $Z_n(i) \le 2^{-m \, 2^{m/3}}$, and the places in $S_n$ have this property too. From $n \le 11 m + 10$ we get
$$ \sum_{i \in S_n} Z_n(i) \le N \cdot 2^{-m \, 2^{m/3}} \le 2^{11 m + 10 - m \, 2^{m/3}} \to 0 . $$
The rest is @prop:ccth-polar-code.
:::

The proof has generous constants. For $n = 121$ the term $e^{-m/18}$ is still 0.54, so the bound says nothing for lengths of real use. The exact numbers are easy to compute instead, and they are much better.

::: example ex:ccth-polar-speed (How fast is it?)
Let $\alpha = \frac12$ and allow the sum $\sum Z \le 0.001$. The table shows the largest share of places, which is the rate.

| $n$ | 10 | 12 | 14 | 16 | 18 | 20 |
| --- | --- | --- | --- | --- | --- | --- |
| $N$ | 1024 | 4096 | 16,384 | 65,536 | 262,144 | 1,048,576 |
| rate | 0.302 | 0.352 | 0.390 | 0.420 | 0.442 | 0.458 |

The capacity is 0.5. At $N = 1024$ the bound of @thm:ccth-one-shot promises a code with 461 bits, a rate of 0.450, for the same error. So the simple decoder has a price: these codes need more length than the best codes. @exr:ccth-polar-gap proves a limit for the speed.
:::

## What else is known

We state some results without proof. Arıkan proved polarization for each discrete memoryless channel with two input letters. We take the symmetric ones. For these the codes with the simple decoder have a block error that goes to 0 for each rate below capacity [@arikan2009]. Arıkan and Emre Telatar showed that for each $\beta < \frac12$ and each such rate the error is at most $2^{-N^\beta}$ for large $N$ [@arikantelatar2009]. Emmanuel Abbe and Colin Sandon proved in 2023 that Reed-Muller codes, an old family with a similar matrix, also reach the capacity of these channels [@abbesandon2023]. Polar codes are in use: the standard of the fifth generation of mobile phones has them for control messages [@etsi2018]. P19 (Modern Coding Theory) continues here.

::: check chk:ccth-polar
1. Compute the word $T_2(u)$ for $u = (u_1, u_2, u_3, u_4)$.
2. For which $z$ is $2z - z^2 = z$? What does this say about the numbers that do not move?
3. Why must the decoder find $u_1$ before $u_2$?
4. In step 4, start with $L_0 = 10$. Compare one loss and then two doublings with two doublings and then one loss.
:::
