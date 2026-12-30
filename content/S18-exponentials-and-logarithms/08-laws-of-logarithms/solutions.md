---
title: Solutions
---

## Check yourself

::: answer chk:logl-product
1. $16 \cdot 32 = 512 = 2^9$, and $\log_2 16 + \log_2 32 = 4 + 5 = 9$.
2. $\log 12 = 2 \log 2 + \log 3 \approx 1.0791$ and $\log 0.5 = -\log 2 \approx -0.3010$.
3. $\log_5 (4 \cdot 6.25) = \log_5 25 = 2$.
4. At $10 \log 4 \approx 6.02$ cm. Since $4 = 2 \cdot 2$, $\log 4 = 2 \log 2$.
:::

::: answer chk:logl-quotient-power
1. $\log_6 36 = 2$.
2. $\sqrt[3]{16} = 2^{4/3}$, so $\frac43$. Next, $\log 10^{-4.5} = -4.5$.
3. $2 \ln x + \ln y - 3$.
4. $\log_2 \frac{216}{27} = \log_2 8 = 3$.
5. $50 \cdot 0.4771 \approx 23.86$, so 24 digits.
:::

::: answer chk:logl-change-base
1. $\log_7 100 = \frac{2}{\log 7} \approx 2.367$, and $7^{2.367} \approx 100.1$.
2. $\log_{27} 3 = \frac13$, since $27^{1/3} = 3$. Next, $\log_9 27 = \frac{\log_3 27}{\log_3 9} = \frac32$.
3. $\log_{25} x = \frac{\log_5 x}{\log_5 25} = \frac12 \log_5 x$.
4. $\frac{\ln 5}{\ln 2} \cdot \frac{\ln 8}{\ln 5} = \frac{\ln 8}{\ln 2} = \log_2 8 = 3$.
:::

::: answer chk:logl-pitfalls
1. No. $\log 2 + \log 3 = \log 6 \approx 0.778$, and $\log 5 \approx 0.699$.
2. $(\log 0.01)^2 = (-2)^2 = 4$ and $\log(0.01^2) = \log 10^{-4} = -4$.
3. $\frac{\log 81}{\log 3} = 4 = \log_3 81$ by the change of base, and $\log 27 \approx 1.431$.
4. For every $x > 0$. For $x < 0$ the right side has no value.
:::

::: answer chk:logl-tables
1. $\log 2.93 \approx 0.4669$ and $\log 0.0293 \approx -2 + 0.4669 = -1.5331$.
2. $0.3424 + 0.3979 = 0.7403$. This is $\log 5.5$, because $2.2 \cdot 2.5 = 5.5$. The last decimal differs from $0.7404$ by 1, because each value of the table is rounded.
3. $3 \cdot 2.5 = 7.5$.
4. The mark $x$ is at the distance $k \log x$. From 1 to 2 the distance is $0.301\,k$, and from 9 to 10 it is $0.046\,k$. Equal lengths on the scale are equal ratios, not equal differences.
:::

## Exercises

::: solution exr:logl-evaluate
$\log_2 8 = 3$, $\log_6 36 = 2$, $\log 100 = 2$, $\log_3 27 = 3$ and $\log_5 125^{1/4} = \frac34$.
:::

::: solution exr:logl-from-two
$\log 6 \approx 0.7781$, $\log 1.5 \approx 0.1761$, $\log 0.25 \approx -0.6020$, $\log 72 = 3\log 2 + 2\log 3 \approx 1.8572$, $\log 5 = 1 - \log 2 \approx 0.6990$ and $\log \sqrt{12} \approx 0.5396$.
:::

::: solution exr:logl-expand
1. $2 + 3 \log x$
2. $\log_2 x - 2 - \log_2 y$
3. $2 + \frac12 \ln x$
4. $2 \log_3 x + \frac13 \log_3 y - 2 - 4 \log_3 z$
:::

::: solution exr:logl-combine
1. $\log \frac{x y^2}{z^3}$
2. $\log_3 \frac{\sqrt{x}}{9}$
3. $\ln \frac{ae}{b}$
4. $\log \frac{8 \cdot 5}{10} = \log 4$
:::

::: solution exr:logl-calculator
$\log_5 17 \approx 1.760$, $\log_{0.5} 10 \approx -3.322$ and $\log_{12} 1000 \approx 2.780$.
:::

::: solution exr:logl-swap
$1$, $\frac12$, $-4$ and $\frac{\log_2 8}{\log_2 \sqrt{2}} = \frac{3}{1/2} = 6$.
:::

::: solution exr:logl-true-false
1. False: for $x = 10$, $\log 20 \approx 1.301$ and $2 \log 10 = 2$.
2. True, by the law of the quotient and $\log 10 = 1$.
3. False: for $x = 10$, $\log 20 \ne 2$.
4. True, by the law of the power with $r = \frac12$.
5. False: for $x = 100$, $\log 10^6 = 6$ and $2^3 = 8$.
:::

::: solution exr:logl-count-digits
$40 \cdot 0.84510 \approx 33.80$, so $7^{40}$ has 34 digits. $1000 \cdot 0.30103 \approx 301.03$, so $2^{1000}$ has 302 digits.
:::

::: solution exr:logl-paper-rule
The results are 6, 7.5 and 3.2. To divide 8 by 2.5, put the 2.5 of the C scale above the 8 of the D scale, and read the D scale below the 1 of the C scale.
:::

::: solution exr:logl-chain
Change all three logarithms to the base $e$: $\frac{\ln b}{\ln a} \cdot \frac{\ln c}{\ln b} \cdot \frac{\ln a}{\ln c} = 1$.
:::

::: solution exr:logl-power-base
By the change of base to the base $b$, $\log_{b^m} x = \frac{\log_b x}{\log_b b^m} = \frac{1}{m} \log_b x$. So $\log_8 32 = \frac13 \log_2 32 = \frac53$ and $\log_{\sqrt{3}} 27 = 2 \log_3 27 = 6$.
:::

::: solution exr:logl-swap-powers
The logarithm to the base $b$ of the left side is $\log_b c \cdot \log_b a$, by the law of the power. The logarithm of the right side is $\log_b a \cdot \log_b c$. Equal logarithms give equal numbers. Check: $4^{\log_2 8} = 4^3 = 64$ and $8^{\log_2 4} = 8^2 = 64$.
:::

::: solution exr:logl-quotient-again
$\log_b \frac{x}{y} = \log_b \left(x \cdot \frac1y\right) = \log_b x + \log_b \frac1y = \log_b x - \log_b y$.
:::

::: solution exr:logl-sum-true
The equation holds when $a + b = ab$, so when $b(a - 1) = a$. For $a \le 1$ there is no positive $b$. For $a > 1$, $b = \frac{a}{a - 1} > 1$. Two pairs: $a = b = 2$, and $a = 3$, $b = 1.5$.
:::

::: solution exr:logl-bounds
$2^{10} > 10^3$ gives $10 \log 2 > 3$, and $2^{13} < 10^4$ gives $13 \log 2 < 4$. Since $\log_2 10 = \frac{1}{\log 2}$, we get $3.25 < \log_2 10 < \frac{10}{3}$.
:::

::: hint exr:logl-not-fraction
Since $\log_2 3 > 0$, suppose that $\log_2 3 = \frac{p}{q}$ with $p, q \ge 1$. Then $3^q = 2^p$, and one side is odd while the other side is even. For $\log 2 = \frac{p}{q}$, you get $2^q = 10^p = 2^p 5^p$. Divide by $2^p$.
:::

::: hint exr:logl-squares-scale
The mark $x^2$ of the A scale is at the distance $\frac{k}{2} \log x^2 = k \log x$. For $\sqrt{20}$, find 20 on the right half of the A scale, and read about 4.47 on the D scale. The left half of the A scale runs from 1 to 10, and the right half from 10 to 100.
:::

::: hint exr:logl-product-base
By @prop:logl-swap, $\frac{1}{\log_{ab} x} = \log_x (ab)$. Use the law of the product. The example gives $\frac16 + \frac13 = \frac12$, so $\log_8 x = 2$ and $x = 64$.
:::
