---
title: Solutions
---

## Check yourself

::: answer chk:gsq-same-factor
1. (a) Geometric, $r = 5$. (b) Not geometric: the ratios $4$ and $\frac94$ differ. (c) Geometric: $\frac{a_{n+1}}{a_n} = \frac{1}{-4}$, so $r = -\frac14$.
2. $48, -24, 12, -6, 3$.
3. No. The rule $a_n = n^2 - n + 2$ also starts $2, 4, 8$, and its next term is 14.
4. $a_n^2 = a_n \cdot a_n$ has the ratio $3 \cdot 3 = 9$. The quotient of the constant sequence 1 (ratio 1) by $a_n$ has the ratio $\frac13$.
:::

::: answer chk:gsq-nth-term
1. $r = 2$, so $a_6 = \frac14 \cdot 2^5 = 8$.
2. $r^2 = \frac{10}{40} = \frac14$, so $r = \frac12$ or $r = -\frac12$. Then $a_1 = \frac{40}{r^3}$ is $320$ or $-320$.
3. It would need $r^2 = \frac{-20}{5} = -4$, and no real number has a negative square.
4. $a_n = 1.1^{n-1} > 100$ when $n - 1 > \frac{2}{\log 1.1} \approx 48.3$, so the first such term is $a_{50} \approx 106.7$.
:::

::: answer chk:gsq-ratio-sign
1. $a_1 = -6 < 0$ and $r = 2 > 1$, so the sequence is decreasing: $-6, -12, -24, \dots$.
2. The terms of $a_n$ change sign at each step and their sizes pass every level. The terms of $b_n$ change sign at each step and their sizes get as close to 0 as we wish.
3. $n > \frac{\log 0.01}{\log 0.95} \approx 89.8$, so from $n = 90$ on.
4. $r = \frac34$ and $a_{100} = 4 \cdot 0.75^{99} \approx 1.7 \cdot 10^{-12}$, which is much less than 0.0001.
:::

::: answer chk:gsq-middle
1. $x = \sqrt{3 \cdot 27} = 9$.
2. No: $x^2 = -100$ has no solution. Yes: $x^2 = 100$ gives $-5, 10, -20$ with $r = -2$ and $-5, -10, -20$ with $r = 2$.
3. $2 + 9 = 4 + 7 = 1 + 10$, so both products are 50, by @prop:gsq-pairs.
4. $r^3 = \frac{40}{5} = 8$, so $r = 2$, and the numbers are 10 and 20.
:::

::: answer chk:gsq-uses
1. A3 is three halvings from A0, so its area is $\frac18 \text{ m}^2$. Its sides are $2^{-7/4} \approx 0.297$ m and $2^{-5/4} \approx 0.420$ m, that is, 297 by 420 mm.
2. $2^{k/12} = 2^{1/3}$ gives $k = 4$ semitones.
3. $50\,000 \cdot 1.02^n$. It is a geometric sequence with ratio 1.02.
4. Lan has $1000 + 50 \cdot 40 = 3000$, and Minh has $1000 \cdot 1.05^{40} \approx 7039.99$.
:::

## Exercises

::: solution exr:gsq-which
(a) Geometric, $r = 3$. (b) Not geometric: the ratios $\frac12$ and $\frac23$ differ. (c) Geometric, $r = -\frac12$. (d) Not geometric: the ratios $8$ and $\frac{27}{8}$ differ. (e) $3^{2n} = 9^n$, geometric with $r = 9$.
:::

::: solution exr:gsq-terms
(a) $3, 6, 12, 24, 48$ and $a_{10} = 3 \cdot 2^9 = 1536$. (b) $1000, -100, 10, -1, 0.1$ and $a_{10} = 1000 \cdot (-0.1)^9 = -0.000001$.
:::

::: solution exr:gsq-formula
$r = 3$, so $a_n = \frac23 \cdot 3^{n-1} = 2 \cdot 3^{n-2}$, and $a_9 = 2 \cdot 3^7 = 4374$.
:::

::: solution exr:gsq-from-two
$r^3 = \frac{162}{6} = 27$, so $r = 3$, $a_1 = \frac63 = 2$ and $a_7 = 2 \cdot 3^6 = 1458$.
:::

::: solution exr:gsq-is-term
$a_n = 8 \cdot \left(\frac12\right)^{n-1} = 2^{4-n}$. Since $\frac{1}{1024} = 2^{-10}$, we get $4 - n = -10$, so it is the 14th term. The number $\frac34$ is not a power of 2, so it is not a term.
:::

::: solution exr:gsq-mean
(a) $\sqrt{2 \cdot 50} = 10$, and $2, 10, 50$ has the ratio 5 at both steps. (b) $r^3 = \frac{192}{3} = 64$, so $r = 4$, and the numbers are 12 and 48.
:::

::: solution exr:gsq-paper
From A1 to A5 there are 4 halvings, so one A1 sheet gives $2^4 = 16$ sheets of A5. Each step divides the long side by $\sqrt2$, so the ratio is $\left(\sqrt2\right)^4 = 4$.
:::

::: solution exr:gsq-even-gap
$r^4 = \frac{80}{5} = 16$, so $r = 2$ or $r = -2$, and $a_1 = \frac{5}{r}$. The sequences are $2.5, 5, 10, 20, 40, \dots$ and $-2.5, 5, -10, 20, -40, \dots$.
:::

::: solution exr:gsq-level
$5 \cdot 1.2^{n-1} > 1000$ means $1.2^{n-1} > 200$, so $n - 1 > \frac{\log 200}{\log 1.2} \approx 29.06$ and $n = 31$. Check: $a_{30} \approx 989.07$ and $a_{31} \approx 1186.88$.
:::

::: solution exr:gsq-medicine
The amount is $400 \cdot 0.85^n$ mg. We need $0.85^n < 0.125$. The logarithm of 0.85 is negative, so $n > \frac{\log 0.125}{\log 0.85} \approx 12.8$. After 13 hours, about 48.4 mg is left. After 12 hours, about 56.9 mg was left.
:::

::: solution exr:gsq-ball
After the 5th bounce it rises $3 \cdot 0.6^5 \approx 0.233$ m. We need $3 \cdot 0.6^k < 0.05$, so $k > \frac{\log(1/60)}{\log 0.6} \approx 8.02$. After the 8th bounce it still rises about 5.04 cm, and after the 9th about 3.02 cm. So the answer is the 9th bounce.
:::

::: solution exr:gsq-three-terms
By @prop:gsq-middle, $(x + 6)^2 = x(x + 18)$, so $x^2 + 12x + 36 = x^2 + 18x$ and $x = 6$. The sequence is $6, 12, 24$ with $r = 2$.
:::

::: solution exr:gsq-arith-geo
The numbers are $4 - d$, 4, $4 + d$. Then $5 - d$, 6, $10 + d$ is geometric, so $36 = (5 - d)(10 + d)$, that is, $d^2 + 5d - 14 = 0$, with $d = 2$ or $d = -7$. The triples are $2, 4, 6$ (which gives $3, 6, 12$) and $11, 4, -3$ (which gives $12, 6, 3$).
:::

::: solution exr:gsq-product
Let $P$ be the product. Write it forwards and backwards and multiply: $P^2 = (a_1 a_n)(a_2 a_{n-1}) \cdots (a_n a_1)$. Each bracket is $a_1 a_n$ by @prop:gsq-pairs, so $P^2 = (a_1 a_n)^n$. The terms are positive, so $P = (a_1 a_n)^{n/2}$. Check: $(2 \cdot 162)^{5/2} = 18^5 = 1\,889\,568 = 2 \cdot 6 \cdot 18 \cdot 54 \cdot 162$.
:::

::: solution exr:gsq-right-triangle
The longest side $ar^2$ is the hypotenuse, so $a^2 + a^2 r^2 = a^2 r^4$, and $r^4 - r^2 - 1 = 0$. This is a quadratic equation in $r^2$, with the positive solution $r^2 = \frac{1 + \sqrt5}{2}$. So $r = \sqrt{\frac{1 + \sqrt5}{2}} \approx 1.272$. The number $\frac{1 + \sqrt5}{2}$ returns in Chapter 7.
:::

::: hint exr:gsq-whole-ratio
(a) Start with $2^4 = 16$. (b) Write $r = \frac{p}{q}$ in lowest terms with $q \ge 2$. Then $a_n = \frac{a_1 p^{n-1}}{q^{n-1}}$, so $q^{n-1}$ divides $a_1$ for every $n$.
:::

::: hint exr:gsq-primes
If $p, q, s$ are such primes in a row, then $q^2 = ps$. The prime $q$ divides $ps$, so it divides $p$ or $s$.
:::

::: hint exr:gsq-two-three-five
If $2 = a_k$, $3 = a_l$ and $5 = a_m$, then $\frac32 = r^{l-k}$ and $\frac52 = r^{m-k}$. Raise them to suitable powers to get an equation $\left(\frac32\right)^{u} = \left(\frac52\right)^{v}$ with whole numbers $u, v \ne 0$, then compare the factors 3 and 5.
:::
