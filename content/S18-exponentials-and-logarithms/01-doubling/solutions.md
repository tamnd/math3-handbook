---
title: Solutions
---

## Check yourself

::: answer chk:dbl-chessboard
1. Square 10 holds $2^9 = 512$ grains. Squares 1 to 10 hold $2^{10} - 1 = 1023$ grains.
2. $1024 = 2^{10}$, so the sum is $1 + 2 + \dots + 2^{10} = 2^{11} - 1 = 2047$.
3. $2^{30} = \left(2^{10}\right)^3 \approx 10^9$. The true value $1\,073\,741\,824$ is larger, since $1024 > 1000$.
4. After $n$ days she has $2^n - 1$ coins. Since $2^9 - 1 = 511$ and $2^{10} - 1 = 1023$, the total first passes 1000 on day 10.
:::

::: answer chk:dbl-growth-factor
1. $7 \cdot 2^n$, and $7 \cdot 2^5 = 224$.
2. The ratios are $\frac64 = \frac96 = \frac{13.5}{9} = 1.5$. So yes: $Q_n = 4 \cdot 1.5^n$.
3. $1.08$, and $2$.
4. $1.05^2 = 1.1025$, so the price grew by 10.25 %.
:::

::: answer chk:dbl-halving
1. The decay factor is $0.85$, so the value is $12\,000 \cdot 0.85^n$.
2. The ratios are $\frac{54}{81} = \frac{36}{54} = \frac{24}{36} = \frac23$. So $Q_n = 81 \cdot \left(\frac23\right)^n$.
3. We need $2^n > 1000$. Since $2^9 = 512$ and $2^{10} = 1024$, ten halvings are needed.
4. The factor $0.5$ is undone by the factor $2$, a rise of 100 %.
:::

::: answer chk:dbl-linear
1. We compare $1000 + 50n$ with $3^n$. At $n = 6$: $1300 > 729$. At $n = 7$: $1350 < 2187$. The second row passes the first at step 7.
2. $1.5^4 = 5.0625$ and $1 + 4 \cdot 0.5 = 3$. The gap is $2.0625$.
3. $(1 - 4)^3 = -27$ and $1 + 3 \cdot (-4) = -11$. Since $-27 < -11$, the inequality fails for $r = -4$.
4. Yes. Here $\frac{1}{0.9} = 1 + \frac19$, so $r = \frac19$, and the proof asks for $n > \frac{1}{r\varepsilon} = 9000$. So $n = 9001$ works. In fact $n = 66$ is already enough.
:::

::: answer chk:dbl-back-in-time
1. $640 \cdot 2^{-4} = 40$.
2. $\left(\frac13\right)^{-2} = 9$ and $3^{-2} = \frac19$.
3. $1.02^{12} \approx 1.268$.
4. Two hours are 4 steps of 30 minutes, so the factor is $3^4 = 81$. For 15 minutes we need $c^2 = 3$, so $c = \sqrt3 \approx 1.732$.
:::

## Exercises

::: solution exr:dbl-squares
Square $n$ holds $2^{n-1}$ grains: 16 on square 5, $2^{11} = 2048$ on square 12, and $2^{19} = 524\,288$ on square 20. Squares 1 to 20 hold $2^{20} - 1 = 1\,048\,575$ grains.
:::

::: solution exr:dbl-tables
(a) Ratios 5: $Q_n = 2 \cdot 5^n$, a growth. (b) Ratios $\frac34$: $Q_n = 64 \cdot 0.75^n$, a decay. (c) Ratios 4, then $\frac94$: no fixed factor. (d) Ratios $0.7$, then $\frac47$: no fixed factor. The differences are all $-3$, so this row is linear.
:::

::: solution exr:dbl-factors
(a) $1.12$, growth. (b) $0.88$, decay. (c) $3$, growth. (d) $0.975$, decay.
:::

::: solution exr:dbl-values
$P_0 = 3$, $P_4 = 48$, $P_{10} = 3072$. $R_0 = 50$, $R_1 = 40$, $R_3 = 50 \cdot 0.512 = 25.6$.
:::

::: solution exr:dbl-past
$Q(-1) = 24$, $Q(-3) = 6$ and $Q(-4) = 3$. They are the sizes of the quantity 1, 3 and 4 years ago.
:::

::: solution exr:dbl-fold-metre
After 7 folds the stack is $128 \cdot 0.1 = 12.8$ mm thick. We need $2^n \cdot 0.1 > 1000$, that is, $2^n > 10\,000$. Since $2^{13} = 8192$ and $2^{14} = 16\,384$, the answer is 14 folds.
:::

::: solution exr:dbl-half-sum
Divide the identity $1 + 2 + \dots + 2^{n-1} = 2^n - 1$ by $2^n$. The terms on the left become $\frac{1}{2^n}, \frac{1}{2^{n-1}}, \dots, \frac12$, and the right side becomes $1 - \frac{1}{2^n}$.
:::

::: solution exr:dbl-triple-sum
(a) Let $S = 1 + 3 + \dots + 3^{n-1}$. Then $3S = 3 + 9 + \dots + 3^n$, and $3S - S = 3^n - 1$. So $2S = 3^n - 1$. (b) In the same way, $bS - S = b^n - 1$, so $(b - 1)S = b^n - 1$. Divide by $b - 1 \ne 0$.
:::

::: solution exr:dbl-two-values
$ab^2 = 18$ and $ab^5 = 486$. Dividing gives $b^3 = 27$, so $b = 3$, and then $a = \frac{18}{9} = 2$.
:::

::: solution exr:dbl-offers
In year $n + 1$, job A pays $2000 + 100n$ and job B pays $2000 \cdot 1.04^n$. For $n = 11$: $3100$ and about $3079$. For $n = 12$: $3200$ and about $3202$. Job B first pays more in year 13.
:::

::: solution exr:dbl-up-down
Both end at $1.1 \cdot 0.9 = 0.9 \cdot 1.1 = 0.99$ times the start, 1 % below it. In general, with $q = \frac{p}{100}$, the factor is $(1 + q)(1 - q) = 1 - q^2 < 1$, since $q \ne 0$.
:::

::: solution exr:dbl-bernoulli-two
For $n = 0$ both sides are 1. Suppose the bound holds for $n$. Multiply by $1 + r \ge 1 > 0$:
$$ (1 + r)^{n+1} \ge \left(1 + nr + \tfrac{n(n-1)}{2} r^2\right)(1 + r) = 1 + (n + 1)r + \left(\tfrac{n(n-1)}{2} + n\right) r^2 + \tfrac{n(n-1)}{2} r^3. $$
Here $\frac{n(n-1)}{2} + n = \frac{(n+1)n}{2}$, and the last term is not negative. So the bound holds for $n + 1$.
:::

::: solution exr:dbl-medicine-tenth
We need $0.7^n < 0.1$. Since $0.7^6 \approx 0.118$ and $0.7^7 \approx 0.082$, the answer is 7 hours. It does not depend on the dose, because the dose $a$ cancels in $a \cdot 0.7^n < 0.1a$.
:::

::: solution exr:dbl-century
A century is 4 steps of 25 years, so the factor is $2^4 = 16$. In 2000: 16 million. In 1850, two steps back: $10^6 \cdot 2^{-2} = 250\,000$.
:::

::: hint exr:dbl-rows
(a) Use @prop:dbl-sum for squares 1 to $8k$ and for squares 1 to $8k - 8$, and subtract. (b) The last row holds $2^{64} - 2^{56}$ grains. Compare with $2^{64} - 1$.
:::

::: hint exr:dbl-hanoi
To free the largest disc, the other $n$ discs must all sit on one other peg. This takes at least $M_n$ moves, then one move for the largest disc, then at least $M_n$ moves to bring the others on top of it. Then use the method of @prop:dbl-sum, or show that $M_n + 1$ doubles at each step.
:::

::: hint exr:dbl-equality
Look at the term $nr^2$ that the proof of @prop:dbl-bernoulli drops. Try $n = 0$, $n = 1$ and $r = 0$ first.
:::

::: hint exr:dbl-slow-factor
Take $b = 1.01$, $c = 0$ and $d = 1000$. The proof throws away the terms with $r^3, r^4, \dots$, and for $r = 0.01$ they matter only when $n$ is large.
:::

::: hint exr:dbl-squaring
(a) $\left(2^{k-1}\right)^2 = 2^{2k-2}$. (b) The chain is 2, 3, 5, 9, 17, 33, and one more squaring gives $2^{64}$. (c) Count five squarings and then the products of the six factors.
:::
