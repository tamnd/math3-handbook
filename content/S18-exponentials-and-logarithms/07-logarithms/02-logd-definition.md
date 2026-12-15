---
title: "The logarithm: an exponent with a name"
---

The number $x$ with $2^x = 10$ exists and is unique, by @thm:logd-exists. It deserves a name, because we cannot write it with roots and fractions. Its name is the logarithm of 10 to the base 2.

## The definition

::: definition def:logd-log (Logarithm)
Let $b > 0$ with $b \ne 1$, and let $y > 0$. The **logarithm** of $y$ to the base $b$ is the one real number $x$ with $b^x = y$. We write it $\log_b y$. So
$$\log_b y = x \quad \text{means} \quad b^x = y.$$
:::

The number $b$ is the **base of a logarithm**, as it is the base of the power. The logarithm itself is an exponent: $\log_b y$ is the exponent that turns $b$ into $y$. Read $\log_2 10$ as "the logarithm of 10 to the base 2", or "log base 2 of 10".

@fig:logd-scales shows the definition as two scales. On the upper scale stand the powers $2^x$. On the lower scale stand their exponents. The logarithm to the base 2 reads a number on the upper scale and gives the number below it.

::: figure fig:logd-scales {fig=s18-logd-scales width=1}
Two scales. The upper scale shows the powers $\frac{1}{4}, \frac{1}{2}, 1, 2, 4, 8, 16$, and the lower scale shows their exponents $-2, -1, 0, 1, 2, 3, 4$. The logarithm to the base 2 goes down: $\log_2 8 = 3$ and $\log_2 \frac{1}{4} = -2$. The number 10 stands above $\log_2 10 \approx 3.32$.
:::

::: example ex:logd-compute
Compute each logarithm. In each case, write the number as a power of the base.

(a) $\log_2 32 = 5$, because $2^5 = 32$.

(b) $\log_3 \frac{1}{9} = -2$, because $3^{-2} = \frac{1}{9}$.

(c) $\log_{10} 0.001 = -3$, because $10^{-3} = 0.001$.

(d) $\log_4 8 = \frac{3}{2}$, because $4^{3/2} = \left(\sqrt{4}\right)^3 = 8$.

(e) $\log_{1/2} 8 = -3$, because $\left(\frac{1}{2}\right)^{-3} = 2^3 = 8$.

(f) $\log_5 \sqrt{5} = \frac{1}{2}$, because $5^{1/2} = \sqrt{5}$.
:::

A logarithm turns a sentence about a power into a sentence about an exponent: $2^5 = 32$ says the same as $\log_2 32 = 5$. Since $b^0 = 1$ and $b^1 = b$, every base gives $\log_b 1 = 0$ and $\log_b b = 1$.

## Two rules that undo each other

The definition gives two rules at once. They say that the power and the logarithm undo each other.

::: proposition prop:logd-cancel (The power and the logarithm undo each other)
Let $b > 0$ with $b \ne 1$.

(a) For every $y > 0$, $b^{\log_b y} = y$.

(b) For every real number $x$, $\log_b b^x = x$.
:::

::: proof
(a) By @def:logd-log, $\log_b y$ is the number whose power with the base $b$ is $y$. So $b^{\log_b y} = y$.

(b) The number $b^x$ is positive, so its logarithm exists. By @def:logd-log, $\log_b b^x$ is the one exponent $t$ with $b^t = b^x$. The number $t = x$ has this property, and by @thm:logd-exists there is only one such number. So $\log_b b^x = x$.
:::

@fig:logd-machines shows the two rules as two machines in a row. The first machine raises $b$ to the input. The second takes the logarithm to the base $b$. Together they give the input back, in either order.

::: figure fig:logd-machines {fig=s18-logd-machines width=1}
The power and the logarithm undo each other. (a) The input 3 goes into the machine "$2$ to the power", and 8 comes out; the machine "$\log_2$" turns 8 back into 3. (b) In the other order, 10 becomes $\log_2 10 \approx 3.32$, and $2^{3.32\ldots}$ is 10 again.
:::

::: example ex:logd-cancel
(a) $5^{\log_5 7} = 7$, by part (a).

(b) $\log_3 3^{\sqrt{2}} = \sqrt{2}$, by part (b).

(c) $\log_2 \sqrt[5]{2} = \log_2 2^{1/5} = \frac{1}{5}$.

(d) $\log_{10} 10^{2.5} = 2.5$. Here $10^{2.5} = 316.2\ldots$, so $\log_{10} 316.2 \approx 2.5$.
:::

## Logarithms and equations

With the definition, we can solve every equation $b^x = y$ with $y > 0$ in one line: $x = \log_b y$. The answer of the opening question is $x = \log_2 10 = 3.3219\ldots$

::: example ex:logd-solve
(a) Solve $2^x = 10$. The solution is $x = \log_2 10$.

(b) Solve $\log_3 x = 4$. By the definition, $x = 3^4 = 81$.

(c) Solve $\log_x 49 = 2$, for a base $x > 0$ with $x \ne 1$. By the definition, $x^2 = 49$. The base must be positive, so $x = 7$.

(d) Solve $\log_2 (x - 1) = 3$. By the definition, $x - 1 = 2^3 = 8$, so $x = 9$. Check: $\log_2 8 = 3$.
:::

::: pitfall pit:logd-divide
A student writes: "$\log_2 8 = 4$, because $8 \div 2 = 4$." This reads the logarithm as a division. But the logarithm asks how many factors of 2 make 8, and $2 \cdot 2 \cdot 2 = 8$. So $\log_2 8 = 3$. In the same way, $\log_3 81 = 4$, not 27.
:::

::: pitfall pit:logd-no-log
A student writes: "$\log_2 0 = 0$ and $\log_2 (-8) = -3$." Neither number exists. No power of 2 is 0, and no power of 2 is negative (@thm:logd-exists). The logarithm $\log_b y$ exists only for $y > 0$. But a logarithm can itself be negative, as in $\log_2 \frac{1}{8} = -3$.
:::

::: check chk:logd-definition
1. Compute $\log_7 49$, $\log_2 \frac{1}{16}$, $\log_{10} 1$ and $\log_{27} 3$.
2. Write $6^3 = 216$ in logarithm form, and $\log_4 2 = \frac{1}{2}$ in power form.
3. Simplify $7^{\log_7 12}$ and $\log_6 6^{-4}$.
4. Solve $\log_5 x = -1$ and $\log_x 16 = 4$.
:::
