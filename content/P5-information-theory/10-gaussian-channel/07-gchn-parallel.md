---
title: Several channels, and a band
---

A modem for a copper wire splits its band into many narrow channels. Some of them are quiet, others are disturbed by a radio station. The modem has one budget of power for all of them. Should it repair the bad channels with extra power, or feed the good ones?

## Water-filling

Take $k$ independent Gaussian channels with the noise powers $N_1, \ldots, N_k > 0$. In each use the sender puts one number into each channel. A code of the length $n$ gives each message numbers $x_{ij}$ for the use $i$ and the channel $j$, with $\sum_{i,j} x_{ij}^2 \le nP$. The power limit is one budget for all channels together.

If the channel $j$ gets the share $P_j$, then @thm:gchn-coding gives it all rates below $C_j = \frac12 \log(1 + \frac{P_j}{N_j})$. Which shares have the largest sum of these numbers? Think of a tank whose bottom has the height $N_j$ at the place $j$. Pour in water of the amount $P$. It settles at one level $\nu$, and a place that is higher than $\nu$ stays dry. @fig:gchn-water shows this for the noise powers 1, 2 and 5 and the budget 4.

::: figure fig:gchn-water {fig=p5-gchn-water width=0.8}
Three channels with the noise powers 1, 2 and 5 and the budget 4. The shaded columns are the noise. The water above them has the amount 4 and the level 3.5. The third channel stays dry.
:::

::: theorem thm:gchn-water-filling (Water-filling) {lean="none: not in Mathlib"}
Let $N_1, \ldots, N_k > 0$ and $P > 0$.

1. There is exactly one $\nu$ with $\sum_j \max(\nu - N_j, 0) = P$.
2. Let $P_j = \max(\nu - N_j, 0)$. Among all shares $P'_j \ge 0$ with $\sum_j P'_j \le P$, these shares are the only ones for which $\sum_j \frac12 \log(1 + \frac{P'_j}{N_j})$ is largest.
3. Let $C$ be this largest sum. Each rate below $C$ is achievable with the budget $P$, and no rate above $C$ is.
:::

::: proof
*The level.* The sum in part 1 is a continuous function of $\nu$. It is 0 up to the smallest $N_j$, and from there on it is strictly increasing and unbounded. So by @thm:intermediate-value it takes the value $P$ exactly once. In particular $\nu > 0$.

*The shares.* Since $\ln t \le t - 1$ with equality only for $t = 1$,
$$ \ln \Big( 1 + \frac{P'_j}{N_j} \Big) - \ln \Big( 1 + \frac{P_j}{N_j} \Big) = \ln \frac{N_j + P'_j}{N_j + P_j} \le \frac{P'_j - P_j}{N_j + P_j} \le \frac{P'_j - P_j}\nu . $$ {#eq:gchn-water}
For $P_j > 0$ the last step is an equality, because $N_j + P_j = \nu$. For $P_j = 0$ we have $N_j \ge \nu$ and $P'_j \ge 0$, so it holds as well. The sum over $j$ is at most $\frac1\nu (\sum_j P'_j - P) \le 0$. If the sum is 0, then the first inequality is an equality for each $j$, and so $P'_j = P_j$.

*Rates below $C$.* Let $0 \le R < C$ and $R_j = \frac RC \, C_j$. For each channel with $P_j > 0$ take codes of @thm:gchn-coding with the rate $R_j < C_j$ and the power $P_j$. The other channels always send 0. A message is a tuple with one part for each channel. There are at least $2^{n \sum_j R_j} = 2^{nR}$ tuples, and each has at most the power $\sum_j n P_j = nP$. The receiver decodes channel by channel. By the union bound (@thm:union-bound) the maximal error is at most the sum of at most $k$ errors, and each of them goes to 0.

*Rates above $C$.* Take a code with $M \ge 2$ messages and the average error $e$. We use @lem:gchn-product-bound for its $nk$ places, with $Q = \mathcal{N}(0, N_j + P_j)$ in the channel $j$. Fix a message and let $a_j = \sum_i x_{ij}^2$. By @eq:gchn-normal-divergence the divergences in the channel $j$ have the sum $nC_j + \frac{\log e}2 \cdot \frac{a_j - nP_j}{N_j + P_j}$. As in @eq:gchn-water this is at most $nC_j + \frac{\log e}{2\nu} (a_j - nP_j)$. The sum over $j$ is at most $nC$, since $\sum_j a_j \le nP$. So $(1 - e) \log M - 1 \le nC$. For the rate $R > C$ this gives $e \ge 1 - \frac CR - \frac1{nR}$, and $e$ cannot go to 0.
:::

::: example ex:gchn-water (Three channels)
Let the noise powers be 1, 2 and 5 and $P = 4$. If only the first two channels are wet, then $(\nu - 1) + (\nu - 2) = 4$, so $\nu = 3.5$. This is below 5, as it must be. The shares are 2.5, 1.5 and 0, and the sum is $\frac12 \log 3.5 + \frac12 \log 1.75 = 1.307$ bits for each use. Equal shares of $\frac43$ give only 1.150.
:::

So the modem feeds the good channels first. Channels with much noise get nothing until the level reaches them. If $P$ is large, all channels are wet, and the shares differ by the differences of the noise only (@exr:gchn-large-power).

## From a band to numbers

A signal in time is a function $f(t)$, not a list of numbers. Let $W > 0$. We say that $f$ is *in the band* $W$ if $f$ is continuous and square integrable and its Fourier transform is 0 for all frequencies above $W$ and below $-W$. The sampling theorem is proved in N8 Fourier Analysis, in the chapter on Poisson summation. It says that such an $f$ is known completely from its values at the times $\frac n{2W}$:
$$ f(t) = \sum_{n \in \mathbb{Z}} f\Big( \frac n{2W} \Big) \operatorname{sinc}(2Wt - n) , \qquad \int f(t)^2 \, dt = \frac1{2W} \sum_{n \in \mathbb{Z}} f\Big( \frac n{2W} \Big)^2 , $$ {#eq:gchn-sampling}
with $\operatorname{sinc}(u) = \frac{\sin \pi u}{\pi u}$ and $\operatorname{sinc}(0) = 1$. In the other direction, each choice of finitely many samples, with 0 for the others, gives a signal in the band. A band of the width $W$ that starts at another frequency, like that of a telephone line, can be moved to 0, and the number of samples stays the same [@shannon1949b].

So a sender in the band chooses $2W$ real numbers in each second. By the second formula a mean square of at most $P$ for the samples is a mean power of at most $P$ for the signal. One point needs care. A signal in the band that is 0 before some time and after some time is 0 everywhere. So a signal with $2WT$ free samples does not fit into exactly $T$ seconds. It has small tails outside. We do not follow this question further, and we state the result for the samples.

*The model.* The sender chooses $2W$ numbers in each second. In $T$ seconds these are $n = 2WT$ numbers, and the mean square of all of them together is at most $P$. The noise of each sample has the law $\mathcal{N}(0, N_0 W)$, and the samples of the noise are independent. The number $N_0$ is the power of the noise in a band of 1 Hz. So the noise grows with the band, but the power of the signal does not.

::: corollary cor:gchn-band (Bits in a second) {lean="none: not in Mathlib"}
In the model with $2W$ samples in a second let
$$ C_W = W \log \Big( 1 + \frac P{N_0 W} \Big) . $$ {#eq:gchn-band}

1. Let $n = 2WT$ be a whole number, and send $rT$ bits in $T$ seconds. If $r < C_W$, there are such codes with a maximal error that goes to 0 for $T \to \infty$. If $r > C_W$, the average error of all such codes goes to 1.
2. $C_W$ is strictly increasing in $W$, and $C_W \to \frac P{N_0} \log e$ for $W \to \infty$.
3. Let $r > 0$, and let $E_b = \frac Pr$ be the energy for one bit. If codes for the rate $r$ have an error that goes to 0, then $\frac{E_b}{N_0} > \ln 2 = 0.693$.
:::

::: proof
*Part 1.* The rate for each sample is $\frac{rT}n = \frac r{2W}$. The border for one sample is $\frac1{2W} C_W = \frac12 \log(1 + \frac P{N_0 W})$. So @thm:gchn-coding and @thm:gchn-strong-converse give the two halves.

*Part 2.* Let $t = \frac P{N_0 W}$. Then $C_W = \frac P{N_0} \log e \cdot \frac{\ln(1 + t)}t$, and $\frac{\ln(1 + t)}t = \int_0^1 \frac{ds}{1 + st}$. This integral is strictly decreasing in $t$ and tends to 1 for $t \to 0$. And $t$ falls to 0 when $W$ grows.

*Part 3.* By part 1 we have $r \le C_W$, and this is less than $\frac P{N_0} \log e$. So $\frac{E_b}{N_0} = \frac P{r N_0} > \frac1{\log e} = \ln 2$.
:::

In decibels $\ln 2$ is $-1.59$ dB. No radio link in this model can work with less energy for one bit, however wide its band is. @fig:gchn-band shows $C_W$.

::: figure fig:gchn-band {fig=p5-gchn-band width=0.8}
The number $C_W$ against the width $W$ of the band, for $\frac P{N_0} = 1$. For small $W$ the curve is steep. For large $W$ it comes near the limit $\log e = 1.443$, the dashed line.
:::

::: example ex:gchn-telephone (The telephone line)
Let $W = 3100$ and $\frac P{N_0 W} = 1000$. Then $C_W = 3100 \log 1001 = 30{,}898$ bits in a second, as @sec:gchn-opening promised. Twice the power gives 33,996, only 3098 more. Twice the band with the same power gives 55,606, although each sample now has twice the noise. With an endless band the limit is $3{,}100{,}000 \cdot \log e = 4{,}472{,}355$ bits in a second.
:::

::: check chk:gchn-parallel
1. Two channels have the noise 1 and 4, and the budget is 2. Find $\nu$ and the shares. From which budget on does the second channel get power?
2. Why does the budget in @thm:gchn-water-filling have no solution with a level below the smallest $N_j$?
3. A link has $\frac{E_b}{N_0} = 0.5$. What does @cor:gchn-band say about it?
4. A band becomes twice as wide, and the power becomes twice as large too. What happens to $C_W$?
:::
