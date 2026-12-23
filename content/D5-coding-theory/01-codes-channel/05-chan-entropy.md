---
title: The entropy function and the volume of a ball
---

On the binary symmetric channel the noise $z$ has about $pn$ ones. About $2^{h(p) n}$ words have about $pn$ ones, and this section finds the exponent.

::: definition def:chan-entropy (Entropy functions)
The **binary entropy function** is
$$ h(x) = -x \log_2 x - (1 - x) \log_2 (1 - x) \quad (0 \le x \le 1) , $$
with $0 \log_2 0 = 0$. For an integer $q \ge 2$, the **q-ary entropy function** is
$$ h_q(x) = x \log_q (q - 1) - x \log_q x - (1 - x) \log_q (1 - x) \quad (0 \le x \le 1) . $$
:::

::: lean def:chan-entropy
:::

So $h_2 = h$, with $h(0.01) = 0.0808$, $h(0.1) = 0.4690$ and $h(1/2) = 1$. Mathlib uses the natural logarithm: `Real.binEntropy` is $h \ln 2$ and `Real.qaryEntropy q` is $h_q \ln q$.

::: proposition prop:chan-entropy-increasing (The shape of $h_q$)
The function $h_q$ is continuous on $[0, 1]$, with $h_q(0) = 0$ and $h_q(1 - 1/q) = 1$. It is strictly increasing on $[0, 1 - 1/q]$, so it maps this interval one to one onto $[0, 1]$.
:::

::: proof
Continuity at the ends comes from $x \log_q x \to 0$ as $x \to 0$. At $x = 1 - 1/q$, put $\log_q x = \log_q (q - 1) - 1$ and $\log_q (1 - x) = -1$ into the definition to get $h_q(x) = 1$. For $0 < x < 1$, the terms $\pm 1/\ln q$ in the derivative cancel, and
$$ h_q'(x) = \log_q \frac{(q - 1)(1 - x)}{x} . $$
This is positive when $(q - 1)(1 - x) > x$, that is, when $x < 1 - 1/q$.
:::

::: lean prop:chan-entropy-increasing
:::

@fig:chan-entropy draws $h_q$ for $q = 2, 3, 4$.

::: figure fig:chan-entropy {fig=d5-chan-entropy width=1}
The entropy functions $h_2 = h$, $h_3$ and $h_4$ on $[0, 1]$. Each rises to its peak 1 at $x = 1 - 1/q$ (dots) and falls to $\log_q (q - 1)$ at $x = 1$.
:::

## The volume of a ball

::: theorem thm:chan-ball-entropy (Balls and entropy) {lean="none: Mathlib has no estimate of the sums of binomial coefficients by the entropy function; the proof is long"}
Let $q \ge 2$ and $n \ge 1$, and let $r$ be an integer with $0 \le r \le (1 - 1/q) n$. Put $x = r/n$. Then
$$ \frac{1}{n + 1} \, q^{h_q(x) n} \le V_q(n, r) \le q^{h_q(x) n} . $$ {#eq:chan-ball-entropy}
:::

::: proof
For $x = 0$ both bounds hold, since $V_q(n, 0) = 1$. Let $x > 0$. Taking $\log_q$ shows that
$$ \Bigl( \frac{x}{q - 1} \Bigr)^{r} (1 - x)^{n - r} = q^{-h_q(x) n} , $$ {#eq:chan-entropy-term}
since $r = xn$ and $n - r = (1 - x) n$.

For the upper bound, expand $1 = (x + (1 - x))^n$ and keep the terms with $i \le r$:
$$ 1 \ge \sum_{i=0}^{r} \binom{n}{i} x^i (1 - x)^{n - i} = \sum_{i=0}^{r} \binom{n}{i} (q - 1)^i \, (1 - x)^n \Bigl( \frac{x}{(q - 1)(1 - x)} \Bigr)^{i} . $$
The number in the bracket is at most 1, since $x \le 1 - 1/q$, so its power $i$ is at least its power $r$. By @eq:chan-entropy-term each term is at least $\binom{n}{i} (q - 1)^i q^{-h_q(x) n}$, and $1 \ge V_q(n, r) \, q^{-h_q(x) n}$.

For the lower bound, the $n + 1$ numbers $T_i = \binom{n}{i} x^i (1 - x)^{n - i}$ add up to 1, so the largest is at least $1/(n + 1)$. The largest is $T_r$, since
$$ \frac{T_{i+1}}{T_i} = \frac{(n - i) \, x}{(i + 1)(1 - x)} \ge 1 \iff i \le xn - 1 + x = r - 1 + x $$
and $0 < x < 1$, so the terms rise up to $T_r$ and fall after it. By @eq:chan-entropy-term,
$$ V_q(n, r) \ge \binom{n}{r} (q - 1)^r = T_r \, q^{h_q(x) n} \ge \frac{1}{n + 1} \, q^{h_q(x) n} . $$
:::

For $n = 100$ and $r = 10$ the volume is $V_2(100, 10) = 1.94 \cdot 10^{13}$, and @eq:chan-ball-entropy gives $1.3 \cdot 10^{12} \le V_2(100, 10) \le 1.3 \cdot 10^{14}$. The factor $n + 1$ between the bounds is small next to the volume. So $\frac{1}{n} \log_2 V_2(n, xn)$ lies between $h(x) - \frac{1}{n} \log_2 (n + 1)$ and $h(x)$. For $x = 0.1$ it is $0.4414$ at $n = 100$ and $0.4646$ at $n = 1000$, against $h(0.1) = 0.4690$ (@fig:chan-ball-volume, @exr:chan-ball-entropy-limit).

::: figure fig:chan-ball-volume {fig=d5-chan-ball-volume width=1}
The exponent $\frac{1}{n} \log_2 V_2(n, \lfloor xn \rfloor)$ for $n = 20, 100, 1000$, and $h(x)$ (dark curve) on $[0, 1/2]$. The curves lie below $h$ and approach it as $n$ grows.
:::

For the channel, the noise lies in a set of about $2^{h(p) n}$ words. A code that the receiver can decode keeps these sets around different codewords apart, so its rate is at most about $1 - h(p)$.

::: check chk:chan-entropy
1. Compute $h(1/4)$ and $h_3(1/3)$ to three digits.
2. Check @eq:chan-ball-entropy for $q = 2$, $n = 4$ and $r = 2$.
3. Why does the proof of the upper bound need $x \le 1 - 1/q$?
:::
