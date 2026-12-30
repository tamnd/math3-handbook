---
title: Pitfalls, and how to avoid them
---

The laws of logarithms are short, and they look like the laws of other operations. This makes it easy to invent laws that are false. Each false law below has a counterexample, and most of the counterexamples use the common logarithm, because its values for 1, 10 and 100 are 0, 1 and 2.

## The logarithm of a sum

::: pitfall pit:logl-sum
"$\log(a + b) = \log a + \log b$." This is false. For $a = b = 10$, the left side is $\log 20 \approx 1.301$, and the right side is $1 + 1 = 2$. The law of the product is about $\log(ab)$, not about $\log(a + b)$.
:::

The logarithm changes products into sums. It has no law for sums at all. The number $\log(a + b)$ is not a simple expression in $\log a$ and $\log b$. But a sum can sometimes become a product: $\log(a + b) = \log a + \log\left(1 + \frac{b}{a}\right)$, because $a + b = a\left(1 + \frac{b}{a}\right)$.

The false law and the true law give the same number only when $a + b = ab$. @fig:logl-sum compares $\log(x + 2)$ with $\log x + \log 2 = \log(2x)$. The two graphs meet at one point, $x = 2$, where $2 + 2 = 2 \cdot 2$.

::: figure fig:logl-sum {fig=s18-logl-sum width=0.75}
The graphs of $y = \log(x + 2)$ and $y = \log x + \log 2$. They meet only at $x = 2$. To the left of this point the false law gives a value that is too small, and to the right a value that is too large.
:::

A related error writes $\log(ab) = \log a \cdot \log b$. For $a = b = 10$ the left side is 2 and the right side is 1. The logarithm of a product is the sum of the logarithms. It equals their product only by chance, as for $a = b = 100$.

## The square of a logarithm

The expressions $(\log x)^2$ and $\log(x^2)$ are different. The first squares the logarithm. The second takes the logarithm of a square, and the law of the power gives $\log(x^2) = 2 \log x$ for $x > 0$. Many books write $\log^2 x$ for $(\log x)^2$. We do not use this notation, because it is easy to read wrongly.

::: pitfall pit:logl-square
"$(\log x)^2 = 2 \log x$." This is false in general. For $x = 1000$, $(\log x)^2 = 9$ and $2 \log x = 6$.
:::

The two expressions agree when $t = \log x$ satisfies $t^2 = 2t$, so when $t = 0$ or $t = 2$. This means $x = 1$ or $x = 100$. Between these two numbers, $(\log x)^2 < 2\log x$. Outside them, $(\log x)^2 > 2\log x$. @fig:logl-square shows the two graphs.

::: figure fig:logl-square {fig=s18-logl-square width=0.85}
The graphs of $y = (\log x)^2$ and $y = \log(x^2) = 2 \log x$, near $x = 1$ (left) and up to $x = 400$ (right). They meet at $x = 1$ and at $x = 100$. The square of a logarithm is never negative, but $2\log x < 0$ for $x < 1$.
:::

## The quotient of two logarithms

::: pitfall pit:logl-quotient
"$\frac{\log a}{\log b} = \log \frac{a}{b}$" and "$\frac{\log a}{\log b} = \log a - \log b$." Both are false. For $a = 100$ and $b = 10$, $\frac{\log a}{\log b} = \frac21 = 2$, but $\log \frac{a}{b} = \log 10 = 1$.
:::

The quotient $\frac{\log a}{\log b}$ has a meaning, but a different one: by the change of base, it is $\log_b a$. So $\frac{\log 100}{\log 10} = \log_{10} 100 = 2$, and $\frac{\log 8}{\log 2} = \log_2 8 = 3$. In the same way, the law of the power cannot cancel a logarithm in a quotient: $\frac{\log 8}{\log 2}$ is 3, not 4.

| Expression | Equal to | Reason |
|:--|:--|:--|
| $\log(ab)$ | $\log a + \log b$ | law of the product |
| $\log \frac{a}{b}$ | $\log a - \log b$ | law of the quotient |
| $\log a^r$ | $r \log a$ | law of the power |
| $\frac{\log a}{\log b}$ | $\log_b a$ | change of base |
| $\log(a + b)$, $(\log a)^2$ | no simple form | none |

## Signs and domains

The laws hold for positive numbers. If we forget this condition, we can make wrong statements. The expression $\log(x^2)$ is defined for every $x \ne 0$, but $2 \log x$ is defined only for $x > 0$.

::: proposition prop:logl-abs (The logarithm of a square)
For every real number $x \ne 0$ and every base $b$, $\log_b(x^2) = 2 \log_b |x|$.
:::

::: proof
Since $x^2 = |x|^2$ and $|x| > 0$, the law of the power gives $\log_b(x^2) = \log_b |x|^2 = 2 \log_b |x|$.
:::

@fig:logl-abs shows the difference. The graph of $y = \log(x^2)$ has two branches, one on each side of the $y$-axis, and the mirror image in the $y$-axis changes it into itself. The graph of $y = 2 \log x$ is only the right branch.

::: figure fig:logl-abs {fig=s18-logl-abs width=0.75}
The graph of $y = \log(x^2)$ has two branches, for $x < 0$ and for $x > 0$. The graph of $y = 2\log x$ (thick) is only the right branch. The two functions agree for $x > 0$ and nowhere else.
:::

The same care applies when we combine logarithms. For $x > 3$, $\log x + \log(x - 3) = \log\left(x(x - 3)\right)$. The right side is also defined for $x < 0$, where the left side is not. So the equation $\log x + \log(x - 3) = 1$ and the equation $\log\left(x(x-3)\right) = 1$ do not have the same solutions. The second equation gives $x^2 - 3x - 10 = 0$, so $x = 5$ or $x = -2$. Only $x = 5$ solves the first equation. Chapter 9 solves equations like this, and it always checks the domain at the end.

::: check chk:logl-pitfalls
1. Is $\log 2 + \log 3 = \log 5$? Give the correct right side.
2. Compute $(\log 0.01)^2$ and $\log(0.01^2)$.
3. Compute $\frac{\log 81}{\log 3}$ and $\log \frac{81}{3}$ to three decimals. Which one is a whole number, and why?
4. For which $x$ is $\log(x^2) = 2 \log x$ true?
:::
