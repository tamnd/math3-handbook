---
title: The coding theorem with a power limit
---

Why should $C$ be the border? A picture of balls gives a first answer. Send a word $x^n$. The noise has a mean square near $N$, so the output lies near a sphere of the radius $\sqrt{nN}$ around $x^n$. The words have the power $P$, so all outputs lie in or near a ball of the radius $\sqrt{n(P + N)}$. If the receiver shall not confuse the words, the small balls should hardly overlap. A ball in $\mathbb{R}^n$ with the radius $r$ has the volume $c_n r^n$. So the number of small balls is about
$$ \Big( \frac{\sqrt{n (P + N)}}{\sqrt{nN}} \Big)^n = \Big( 1 + \frac PN \Big)^{n/2} = 2^{nC} . $$ {#eq:gchn-spheres}

@fig:gchn-spheres draws this for $n = 2$. The picture is no proof. It suggests that not more than $2^{nC}$ words fit, but it does not show that so many words can be found. We prove this now.

::: figure fig:gchn-spheres {fig=p5-gchn-spheres width=0.7}
The idea of the count for $n = 2$. The large disk holds the outputs, the small disks are the likely outputs of the single words. The ratio of the areas limits the number of small disks. In high dimension most of the noise lies near the edge of its ball.
:::

::: theorem thm:gchn-coding (Coding theorem for the Gaussian channel) {lean="none: not in Mathlib"}
Let $N > 0$, $P > 0$ and $0 \le R < C = \frac12 \log(1 + \frac PN)$. For each $n \ge 1$ there is an $(n, M_n)$ code with $M_n \ge 2^{nR}$ in which each word satisfies the power constraint $P$, such that the maximal errors of these codes go to 0 for $n \to \infty$.
:::

The plan has four lines. We replace the normal input by a finite set of levels, since then the codebooks are a finite set. The central limit theorem gives levels that lose almost nothing. Then the bound for one use from Chapter 9 yields a random code. At the end we throw out the bad words and the words with too much power.

## Levels from fair signs

Let $B_1, B_2, \ldots$ be independent fair signs, with the values $1$ and $-1$. For $0 < \delta < P$ let
$$ X_k = \sqrt{P - \delta} \cdot \frac{B_1 + \cdots + B_k}{\sqrt k} . $$ {#eq:gchn-sign-sum}
This variable has $k + 1$ values, the mean 0 and the mean square $P - \delta$.

::: lemma lem:gchn-levels (Finite sets of levels are nearly best) {lean="none: not in Mathlib"}
Let $q_k$ be the density of $X_k + Z$, and let $q$ be the density of $\mathcal{N}(0, P - \delta + N)$. Then $q_k \to q$ uniformly on $\mathbb{R}$, and
$$ I(X_k; X_k + Z) \to \frac12 \log \Big( 1 + \frac{P - \delta}N \Big) \qquad \text{for } k \to \infty . $$ {#eq:gchn-levels-limit}
:::

::: proof
*The densities.* Let $X$ have the law $\mathcal{N}(0, P - \delta)$, and let $F_k$ and $F$ be the distribution functions of $X_k$ and $X$. By @thm:clt-mgf the largest distance $\varepsilon_k = \sup_t |F_k(t) - F(t)|$ goes to 0.

Fix $y$ and let $g(x) = \varphi_N(y - x)$. For each $x$ we have $g(x) = -\int_x^\infty g'(t) \, dt$. Put $X_k$ for $x$ and take the mean over its $k + 1$ values. The place $t$ counts if $X_k \le t$. So $\mathbb{E} g(X_k) = -\int g'(t) F_k(t) \, dt$. The same formula holds for $X$, by integration by parts, since $F'$ is the density of $X$. By @lem:gchn-output and @ex:jd-normal-sum these means are $q_k(y)$ and $q(y)$. Hence
$$ |q_k(y) - q(y)| \le \varepsilon_k \int |g'(t)| \, dt = 2 \varepsilon_k \, \varphi_N(0) , $$ {#eq:gchn-uniform}
because $g$ rises to its largest value $\varphi_N(0)$ and falls back to 0. The bound does not depend on $y$.

*The entropies.* Let $K = \varphi_N(0)$. By @lem:gchn-output $0 < q_k \le K$ and $0 < q \le K$. So $q_k \log \frac K{q_k} \ge 0$, and the integral of this function is $h(q_k) + \log K$. For each $L > 0$ it is at least the integral over $[-L, L]$. The function $t \log \frac Kt$ is continuous on $[0, K]$, so it is uniformly continuous. With $q_k \to q$ uniformly we get
$$ \int_{-L}^L q_k \log \frac K{q_k} \, dy \to \int_{-L}^L q \log \frac Kq \, dy \qquad \text{for } k \to \infty . $$
For large $L$ the right side is as close to $h(q) + \log K$ as we like. So for each $\varepsilon > 0$ we have $h(q_k) \ge h(q) - \varepsilon$ for all large $k$. We subtract $h(Z)$. On the other side, @thm:gchn-capacity-formula with $P - \delta$ in place of $P$ gives $h(q_k) \le h(q)$.
:::

Here $h(q)$ stands for the entropy of a variable with the density $q$. @fig:gchn-constellation shows how fast this goes. For $P - \delta = 4$ and $N = 1$ the limit is 1.1610. For $k = 1$, $4$ and $16$ signs the information is 0.9128, 1.1558 and 1.1608.

::: figure fig:gchn-constellation {fig=p5-gchn-constellation width=1.0 panels=3}
The density of $X_k + Z$ for $k = 1$, $4$ and $16$ signs, with the mean square 4 of the levels and the noise power 1. The dashed curve is the normal density with the variance 5. The short bars at the bottom are the levels.
:::

## The proof

::: proof (The coding theorem)
*Choices.* Take $\delta$ in $(0, P)$ so small that $\frac12 \log(1 + \frac{P - \delta}N) > R$. By @lem:gchn-levels there is a $k$ with $J = I(X_k; X_k + Z) > R$. Let $\varepsilon = \frac13 (J - R)$. The numbers $\delta$, $k$ and $\varepsilon$ do not depend on $n$. Let $p$ be the law of $X_k$ and $i(x; y) = \log \frac{\varphi_N(y - x)}{q_k(y)}$.

*The random code.* Let $M = 2 \lceil 2^{nR} \rceil$. Draw $M$ independent words, each with $n$ independent letters of the law $p$. The input alphabet is the finite set of levels, and the output has the positive continuous density $\varphi_N(y - x)$. So @cor:ccth-real-output holds, and we take $\gamma = n \varepsilon$. For each table of words it gives a decoder, such that for each message $m$ the mean of the error $\lambda_m$ over the tables is at most
$$ a_n = \mathbb{P}\Big( \sum_{j=1}^n i(X_j; Y_j) \le \log M + n \varepsilon \Big) + 2^{-n \varepsilon} . $$ {#eq:gchn-random-code}
Here the pairs $(X_j, Y_j)$ are independent, and each has the law of $(X_k, X_k + Z)$.

*The first term.* The variable $i(X_j; Y_j)$ has the mean $J$ by @eq:gchn-mean-divergence. Its variance $v$ is finite. Indeed $p(x) \varphi_N(y - x) \le q_k(y) \le \varphi_N(0)$, so $|i(x; y)|$ is at most a polynomial of degree 2 in $y$. And $\log M \le nR + 2$. For $n \ge \frac2\varepsilon$ we have $\log M + n \varepsilon \le nR + 2n\varepsilon = nJ - n\varepsilon$. So by @thm:chebyshev-inequality the first term is at most $\frac v{n \varepsilon^2}$, and $a_n \to 0$.

*The power.* If the word of a message has a power above $P$, we count the error of this message as 1. The squares of its letters are independent with the mean $P - \delta$ and a finite variance $s$. So by @thm:chebyshev-inequality the sum of the squares is above $nP$ with a chance of at most $\frac s{n \delta^2}$. With this new count the mean error of each message is at most $b_n = a_n + \frac s{n \delta^2}$, and $b_n \to 0$. So the mean of the average error over the tables is at most $b_n$ too. At least one table is not worse than this mean. We keep it.

*The better half.* More than half of the messages cannot have a new error above $2 b_n$, because then the average would be above $b_n$. Keep $\lceil 2^{nR} \rceil$ messages with a new error of at most $2 b_n$, with their sets $D_m$. For $2 b_n < 1$ their words satisfy the power constraint, and the maximal error is at most $2 b_n$. For the finitely many other $n$ take any code that satisfies the power constraint, for example with all words equal to 0.
:::

The factor 2 in $M$ and the round number of messages add at most 2 to $\log M$. For long words this is less than $n\varepsilon$, so it costs nothing in the rate. As in Chapter 9 the proof shows that good codes exist, but it gives no fast decoder.

::: example ex:gchn-thousand (A thousand uses)
Let $N = 1$, $P = 1$ and $n = 1000$, so $C = \frac12$. For words of 1000 letters with the levels $1$ and $-1$ each word has the power 1 exactly, and nothing is lost by the power limit. The information is $J = 0.486$ (@ex:gchn-levels). So for long words these two levels reach each rate below 0.486, which is 97 percent of $C$.
:::

::: check chk:gchn-coding
1. How many small balls does @eq:gchn-spheres allow for $n = 100$ and $\frac PN = 3$?
2. Why does the proof draw the letters with the mean square $P - \delta$ and not $P$?
3. Which step would fail if the letters were drawn from the normal law $\mathcal{N}(0, P - \delta)$?
4. Where does the proof use that the levels $X_k$ do not depend on $n$?
:::
