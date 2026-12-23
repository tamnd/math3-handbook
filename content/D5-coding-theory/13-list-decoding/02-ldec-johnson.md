---
title: The Johnson bound
---

Codewords near a common word $y$ are also near each other. If they must keep a distance $d$, there cannot be many of them (@fig:ldec-ball).

Let $A$ have $q \ge 2$ letters, and let $\theta = 1 - 1/q$ as in @eq:cbd-theta. For $0 \le \delta \le \theta$ put
$$ J_q(\delta) = \theta \Bigl( 1 - \sqrt{1 - \frac{\delta}{\theta}} \Bigr) . $$ {#eq:ldec-johnson-radius}
For $\delta > \theta$ the root does not exist. There the Plotkin bound (@thm:cbd-plotkin) already gives at most $d/(d - \theta n)$ codewords in the whole code.

::: figure fig:ldec-ball {fig=d5-ldec-ball width=0.62}
The ball around $y$ has a radius larger than half the minimum distance. It holds several codewords, which are far from each other. The small circles have radius $d/2$.
:::

::: theorem thm:ldec-johnson (Johnson bound) {lean="none: needs the embedding of the words in a real space and a bound for the sum of the inner products; the proof is long"}
Let $C \subseteq A^n$, and suppose that any two different words of $C$ have distance at least $d$, with $1 \le d \le \theta n$. Let $e \ge 0$ be an integer with $e/n < J_q(d/n)$. Then for every $y \in A^n$
$$ |C \cap B(y, e)| \le \frac{d}{d - 2e + e^2/(\theta n)} \le qdn . $$ {#eq:ldec-johnson}
:::

This is the **Johnson bound**.

::: proof
*Words as vectors.* Give each letter $a \in A$ the vector $u_a \in \mathbb{R}^q$ that has the entry $1 - 1/q$ at the place $a$ and $-1/q$ at the other places. Then $u_a \cdot u_a = \theta$, and $u_a \cdot u_b = -1/q = \theta - 1$ for $a \ne b$. Write the vectors of the $n$ letters of $x \in A^n$ one after another. This gives a vector $\varphi(x) \in \mathbb{R}^{qn}$ with
$$ \varphi(x) \cdot \varphi(z) = \theta n - d(x, z) . $$ {#eq:ldec-inner}

*Two estimates.* Let $c_1, \dots, c_M$ be the codewords in $B(y, e)$, with $M \ge 1$, and let $S = \sum_i \varphi(c_i)$. The $M$ products with $i = j$ are $\theta n$, and the others are at most $\theta n - d$. So
$$ S \cdot S \le M^2 (\theta n - d) + Md , \qquad S \cdot \varphi(y) = \sum_i \bigl( \theta n - d(c_i, y) \bigr) \ge M(\theta n - e) . $$
Since $e < n J_q(d/n) \le \theta n$, the last number is positive.

*Cauchy-Schwarz.* By @thm:cauchy-schwarz, $(S \cdot \varphi(y))^2 \le (S \cdot S)(\varphi(y) \cdot \varphi(y))$, and $\varphi(y) \cdot \varphi(y) = \theta n$. We divide by $M$ and get $M (\theta n - e)^2 \le \theta n \bigl( M(\theta n - d) + d \bigr)$. This is the same as
$$ M (\theta n d - 2 \theta n e + e^2) \le \theta n d . $$ {#eq:ldec-johnson-count}

*The sign.* The condition $e < n J_q(d/n)$ says that $\theta n - e > \sqrt{\theta n (\theta n - d)}$. Both sides are at least 0, so $(\theta n - e)^2 > \theta n(\theta n - d)$. So the bracket in @eq:ldec-johnson-count is positive, and division gives the first inequality of @eq:ldec-johnson.

*The second inequality.* The bracket times $q$ is an integer, since $q\theta = q - 1$. It is positive, so it is at least 1. Then $M \le q \theta n d = (q - 1)nd \le qdn$.
:::

The bracket in @eq:ldec-johnson-count is also positive above its larger root. There $e > \theta n$, and the proof does not work.

::: example ex:ldec-johnson (Two codes)
For $\operatorname{RS}_5[5, 2]$ we have $d = 4 = \theta n$, so $J_5(4/5) = 4/5$ and all $e \le 3$ are allowed. The bound is 4 for $e = 2$ and 16 for $e = 3$. A search through all $5^5$ words finds at most 2 and at most 10 codewords. For $\operatorname{RS}_{32}[32, 4]$ and $e = 22$ the bound is 47.
:::

## How large the radius is

::: proposition prop:ldec-johnson-range (Between half and all of the distance)
Let $0 < \delta \le \theta$. Then $\delta/2 < J_q(\delta) \le \delta$, and $J_q(\delta) = \delta$ only for $\delta = \theta$.
:::

::: proof
Put $s = \delta/\theta$, so $0 < s \le 1$. From $1 - s < (1 - s/2)^2$ we get $\sqrt{1 - s} < 1 - s/2$. Since $0 \le 1 - s < 1$, we have $\sqrt{1 - s} \ge 1 - s$, with equality only for $s = 1$. So $s/2 < 1 - \sqrt{1 - s} \le s$. Multiply by $\theta$.
:::

::: lean prop:ldec-johnson-range
:::

So a list of at most $qdn$ codewords always covers more errors than half the distance (@fig:ldec-johnson).

::: figure fig:ldec-johnson {fig=d5-ldec-johnson width=0.62}
The relative radius $J_2(\delta)$ of the Johnson bound for binary codes. It lies between $\delta/2$ and $\delta$.
:::

::: proposition prop:ldec-rs-johnson (The radius for Reed-Solomon codes) {lean="none: rests on thm:ldec-johnson"}
1. If $0 \le \delta \le \theta$, then $1 - \sqrt{1 - \delta} \le J_q(\delta)$.
2. Let $k \ge 2$. For every $e < n - \sqrt{n(k - 1)}$, each ball of radius $e$ holds at most $qdn$ codewords of $\operatorname{RS}_q[n, k]$, where $d = n - k + 1$.
:::

::: proof
For part 1 let $g(\tau) = \tau - \sqrt{\tau^2 - \tau\delta}$ for $\tau \ge \delta$, $\tau > 0$. Then $g(\theta) = J_q(\delta)$ and $g(1) = 1 - \sqrt{1 - \delta}$. For $\tau > \delta$ the derivative is $g'(\tau) = 1 - (2\tau - \delta)/(2\sqrt{\tau^2 - \tau\delta})$. It is at most 0, because $(2\tau - \delta)^2 = 4(\tau^2 - \tau\delta) + \delta^2$. So $g$ does not increase, and $g(1) \le g(\theta)$.

For part 2 let $\delta = d/n = 1 - (k - 1)/n$. Since $k \ge 2$ and $n \le q$, we have $\delta \le 1 - 1/n \le \theta$. Also $n(1 - \sqrt{1 - \delta}) = n - \sqrt{n(k - 1)}$. So $e/n < 1 - \sqrt{1 - \delta} \le J_q(\delta)$ by part 1, and @thm:ldec-johnson applies.
:::

The form $1 - \sqrt{1 - \delta}$ does not depend on $q$. For a Reed-Solomon code of rate $R = k/n$ it is a little more than $1 - \sqrt{R}$. For $k = 1$ the codewords are the constant words. At most $n/(n - e)$ of them lie within distance $e < n$ of $y$, since each needs $n - e$ letters of $y$.

## The Elias-Bassalygo bound

If a code is large, some ball holds many codewords, and by @thm:ldec-johnson this cannot be. So we can prove @prop:cbd-elias from Chapter 4.

::: proposition prop:ldec-elias-bassalygo (Elias-Bassalygo bound, proved) {lean="none: rests on thm:ldec-johnson"}
Let $q \ge 2$ and $0 < \delta < \theta$. Then $\alpha_q(\delta) \le 1 - h_q(J_q(\delta))$, with $\alpha_q(\delta)$ from @eq:cbd-alpha.
:::

::: proof
Let $d = \lceil \delta n \rceil$, and let $n$ be so large that $d \le \theta n$. Let $C \subseteq A^n$ have $|C| = A_q(n, d)$ and minimum distance at least $d$. Take $\rho$ with $0 < \rho < J_q(\delta)$ and put $e = \lfloor \rho n \rfloor$. Since $J_q$ increases, $e/n \le \rho < J_q(\delta) \le J_q(d/n)$.

Count the pairs of a word $y$ and a codeword in $B(y, e)$. Each codeword lies in $V_q(n, e)$ balls. By @thm:ldec-johnson each ball holds at most $qdn \le qn^2$ codewords. So
$$ |C| \, V_q(n, e) \le q^n \cdot q n^2 . $$ {#eq:ldec-average}
We have $e/n \le \theta$, so @thm:chan-ball-entropy gives $V_q(n, e) \ge q^{h_q(e/n) n}/(n + 1)$. Then
$$ \frac{1}{n} \log_q |C| \le 1 - h_q\Bigl( \frac{e}{n} \Bigr) + \frac{1}{n} \log_q \bigl( q n^2 (n + 1) \bigr) . $$
For $n \to \infty$ we have $e/n \to \rho$, and the last term tends to 0. Since $h_q$ is continuous, $\alpha_q(\delta) \le 1 - h_q(\rho)$. This holds for every $\rho < J_q(\delta)$. Let $\rho \to J_q(\delta)$.
:::

By @prop:ldec-johnson-range the number $J_q(\delta)$ is larger than $\delta/2$, so this bound is better than the Hamming bound for long codes with $0 < \delta < \theta$.

::: check chk:ldec-johnson
1. Compute $J_2(3/8)$. For a binary code of length 16 with $d = 6$, which $e$ does @thm:ldec-johnson allow, and what is the bound for the largest one? The theorem needs $d \le \theta n$.
2. Where does the proof of @thm:ldec-johnson use that the words of $C$ are different?
3. Which numbers $e$ satisfy the condition of @prop:ldec-rs-johnson for $\operatorname{RS}_{64}[64, 4]$?
:::
