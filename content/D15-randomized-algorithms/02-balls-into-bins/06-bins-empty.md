---
title: Empty bins and the coupon collector
---

The last two sections studied the fullest bin. This section studies the empty bins. How many bins stay empty after $m$ balls, and how many balls are needed until no bin is empty? In a [[hash-table|hash table]] with $m$ keys in $n$ slots, the [[load-factor|load factor]] is $\alpha = m/n$, and the first question asks how many slots are unused.

::: proposition prop:bins-empty (Empty bins) {lean="none: planned for Math3/D15/Ch02BallsBins.lean, which is not written yet"}
Throw $m \ge 1$ balls into $n \ge 1$ bins as in @def:bins-model, and let $Z$ be the number of empty bins. Then

$$ \mathbb{E}Z = n\Bigl(1 - \frac{1}{n}\Bigr)^{m} , $$ {#eq:bins-empty-mean}

and for each $c > 0$

$$ \mathbb{P}\bigl(|Z - \mathbb{E}Z| \ge c\sqrt{m}\bigr) \le 2e^{-2c^2} . $$ {#eq:bins-empty-tail}
:::

::: proof
The bin $j$ is empty when none of the $m$ balls goes into it. The balls are independent, and each misses the bin $j$ with probability $1 - \frac{1}{n}$. So the bin $j$ is empty with probability $(1 - \frac{1}{n})^m$. The number $Z$ is the sum of the $n$ indicators of these events, and linearity of expectation (@thm:linearity-expectation) gives @eq:bins-empty-mean.

For the tail, let $B_t \in \{1, \dots, n\}$ be the bin of the ball $t$. The $B_t$ are independent, each takes values in a finite set, and $Z = F(B_1, \dots, B_m)$ for a function $F$. If we change one coordinate $B_t$, one ball moves from one bin to another. This can make at most one bin empty and at most one bin nonempty, so $Z$ changes by at most $1$. The bounded differences inequality (@thm:expo-bounded-differences, D4 Chapter 7) with $c_t = 1$ for each $t$ and $C = m$ gives
$$ \mathbb{P}(Z - \mathbb{E}Z \ge c\sqrt{m}) \le e^{-2c^2 m/m} = e^{-2c^2} , $$
and the same bound for $\mathbb{P}(Z - \mathbb{E}Z \le -c\sqrt{m})$. The union bound (@thm:union-bound) over the two events gives @eq:bins-empty-tail.
:::

Since $1 - \frac{1}{n} \le e^{-1/n}$, the mean is at most $ne^{-m/n} = ne^{-\alpha}$. For large $n$ and a fixed load factor $\alpha$, the share of empty bins tends to $e^{-\alpha}$. For $\alpha = 1$ this is $e^{-1} = 0.368$. The Poisson model of @sec:bins-poisson gives the same number at once: a $\operatorname{Poisson}(\alpha)$ load is $0$ with probability $e^{-\alpha}$.

::: example ex:bins-empty-thousand (Empty bins among a thousand)
Let $m = n = 1000$. Then $\mathbb{E}Z = 1000 \cdot 0.999^{1000} = 367.695$, and the run of @sec:bins-opening left $367$ bins empty. With $c = 2$ we get $c\sqrt{m} = 63.2$. So $|Z - 367.695| < 63.2$ fails with probability at most $2e^{-8} = 6.70925 \cdot 10^{-4}$. The bound is not sharp. The bounded differences inequality uses only that one ball moves $Z$ by at most $1$, and it does not use the fact that most moves change $Z$ by $0$.
:::

Now keep throwing balls until no bin is empty. Let $T$ be the number of balls that this takes. This is the coupon collector's problem: each cereal box holds one of $n$ coupons at random, and $T$ is the number of boxes that we must buy to own all $n$ coupons. In D1 Chapter 15, @prop:coupon-collector shows that $\mathbb{E}T = nH_n$, where $H_n = 1 + \frac{1}{2} + \dots + \frac{1}{n}$. Since $\ln n \le H_n \le \ln n + 1$, the mean is $n\ln n + O(n)$. The tail above the mean falls fast.

::: proposition prop:bins-coupon-tail (The tail of the coupon collector) {lean="none: planned for Math3/D15/Ch02BallsBins.lean, which is not written yet"}
Throw balls one by one into $n \ge 1$ bins, each ball into a bin chosen uniformly at random and independently of the other balls. Let $T$ be the number of balls that are thrown until no bin is empty. Then for each integer $t \ge 0$,

$$ \mathbb{P}(T > t) \le n\Bigl(1 - \frac{1}{n}\Bigr)^{t} . $$ {#eq:bins-coupon-tail}

In particular, for each real $c \ge 0$ and each integer $t \ge n\ln n + cn$, $\mathbb{P}(T > t) \le e^{-c}$.
:::

::: proof
We have $T > t$ exactly when some bin is still empty after the first $t$ balls. These $t$ balls follow @def:bins-model with $m = t$. By the union bound over the $n$ bins, and by the first step of the proof of @prop:bins-empty, $\mathbb{P}(T > t) \le n(1 - \frac{1}{n})^t$. For $t \ge n\ln n + cn$ we use $1 - \frac{1}{n} \le e^{-1/n}$:
$$ n\Bigl(1 - \frac{1}{n}\Bigr)^{t} \le n e^{-t/n} \le n e^{-\ln n - c} = e^{-c} . $$
:::

The probability that $T$ is far below its mean is also small, but the proof needs a different tool. @exr:bins-coupon-lower uses Chebyshev's inequality to show that $T \ge n\ln n - cn$ with probability at least $1 - \pi^2/(6c^2)$.

::: example ex:bins-die (Rolling a die)
A die has $n = 6$ faces. The mean number of rolls until every face has come up is $6H_6 = 6 \cdot \frac{49}{20} = \frac{147}{10} = 14.7$, while $6\ln 6 = 10.75$. The exact tail follows from inclusion and exclusion over the set of faces that are missing:
$$ \mathbb{P}(T > t) = \sum_{j=1}^{6} (-1)^{j+1}\binom{6}{j}\Bigl(1 - \frac{j}{6}\Bigr)^{t} . $$
The table compares it with @eq:bins-coupon-tail and with $e^{-c}$, for the least integer $t \ge 6\ln 6 + 6c$.

| $c$ | $t$ | exact $\mathbb{P}(T > t)$ | $6(5/6)^t$ | $e^{-c}$ |
| --- | --- | --- | --- | --- |
| $1$ | $17$ | $0.255368$ | $0.270439$ | $0.367879$ |
| $2$ | $23$ | $0.089235$ | $0.090570$ | $0.135335$ |
| $3$ | $29$ | $0.030214$ | $0.030332$ | $0.049787$ |

The union bound $6(5/6)^t$ is close to the exact value. The first term of the inclusion and exclusion sum is the union bound, and the other terms are small, since two faces are rarely both missing.
:::

::: pitfall pit:bins-coupon-mean (The mean is not a deadline)
The mean $nH_n$ is not a time by which all bins are full with high probability. For the die, $\mathbb{P}(T > 14) = 0.417$, although $14$ is close to the mean $14.7$. To be sure with probability $1 - e^{-c}$ we need the extra $cn$ balls of @prop:bins-coupon-tail.
:::

::: check chk:bins-empty

1. Throw $m = 2n$ balls into $n$ bins with $n$ large. About what share of the bins stays empty?
2. In the proof of @prop:bins-empty, why does moving one ball change $Z$ by at most $1$?
3. For $n = 100$ bins, how many balls does @prop:bins-coupon-tail need to fill all bins with probability at least $0.99$?
:::
