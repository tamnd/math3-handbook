---
title: "Repeating decimals"
---

In S6 a long division gave [[repeating-decimal|repeating decimals]], such as $\frac13 = 0.\overline{3}$. The digits of an endless decimal are the terms of a series:
$$ 0.d_1d_2d_3\ldots = \frac{d_1}{10} + \frac{d_2}{100} + \frac{d_3}{1000} + \dots $$
The decimal stands for the sum of this series. Its partial sums are the decimals that we get when we stop after $n$ digits. When the digits repeat, the series is geometric, or a short sum plus a geometric series.

Chapter 10 found $0.333\ldots = \frac13$ in @ex:inf-thirds and $0.999\ldots = 1$ in @pit:inf-reach, with the partial sums. @thm:igs-sum gives both in one line. The decimal $0.\overline{3}$ has $a = \frac{3}{10}$ and $r = \frac{1}{10}$, so it is $\frac{3/10}{9/10} = \frac13$. In the same way $0.\overline{9} = \frac{9/10}{9/10} = 1$.

## More about $0.\overline{9}$

Many people do not believe that $0.\overline{9} = 1$ at first. @pit:inf-reach answers the objection "the decimal never reaches 1". Here are two more objections and the answers.

1. "$0.\overline{9}$ is the last number before 1." There is no last number before 1. If $x < 1$, then $\frac{x + 1}{2}$ lies between $x$ and 1.
2. "One number cannot have two decimals." It can. Every decimal that ends, except 0, has a second form that ends in nines: $0.5 = 0.4\overline{9}$ and $2.37 = 2.36\overline{9}$.

Some people also say that $0.\overline{9}$ "gets closer and closer to 1". The partial sums move, but the sum is one fixed number, as fixed as $\frac13$. Say "the partial sums approach 1, and the sum is 1".

## Every repeating decimal is a fraction

The trick of @sec:igs-formula gives a fraction quickly. @fig:igs-shift shows it for $x = 0.\overline{12}$: multiply by 100 to move the block of two digits once, and subtract.

::: figure fig:igs-shift {fig=s20-igs-shift width=0.9}
The digits of $100x = 12.121212\ldots$ in the top row and of $x = 0.121212\ldots$ in the bottom row. After the point the rows have the same digits in the same places, so they cancel when we subtract. Only $99x = 12$ stays.
:::

So $99x = 12$ and $x = \frac{12}{99} = \frac{4}{33}$. With the series, $0.\overline{12} = \frac{12}{100} + \frac{12}{100^2} + \dots = \frac{12/100}{1 - 1/100} = \frac{12}{99}$, the same fraction. The series shows why the trick is safe: the sum exists.

::: example ex:igs-start (A decimal with a start)
In $0.1\overline{6}$ the digit 1 does not repeat. Split the decimal: $0.1\overline{6} = \frac{1}{10} + 0.0\overline{6}$. The second part is $\frac{6}{100} + \frac{6}{1000} + \dots = \frac{6/100}{9/10} = \frac{6}{90} = \frac{1}{15}$. So $0.1\overline{6} = \frac{1}{10} + \frac{1}{15} = \frac{3 + 2}{30} = \frac16$.
:::

::: theorem thm:igs-fraction (Repeating decimals are fractions)
Let $x = 0.A\overline{B}$, where $A$ is a block of $m \ge 0$ digits that comes once and $B$ is a block of $k \ge 1$ digits that repeats. Read $A$ and $B$ as whole numbers. Then
$$ x = \frac{A}{10^m} + \frac{B}{10^m\left(10^k - 1\right)}, $$
so $x$ is a fraction of two whole numbers.
:::

::: proof
The block $A$ gives $\frac{A}{10^m}$. The first copy of $B$ fills the places $m + 1$ to $m + k$, so it gives $\frac{B}{10^{m+k}}$. Each next copy is $k$ places further, so it gives $10^k$ times less. The copies of $B$ form a geometric series with $a = \frac{B}{10^{m+k}}$ and $r = \frac{1}{10^k}$, and $|r| < 1$. By @thm:igs-sum their sum is
$$ \frac{B/10^{m+k}}{1 - 1/10^k} = \frac{B}{10^{m+k} - 10^m} = \frac{B}{10^m\left(10^k - 1\right)}. $$
Add $\frac{A}{10^m}$. Both parts are fractions of whole numbers, so $x$ is too.
:::

For $0.\overline{12}$ we have $m = 0$, $B = 12$ and $k = 2$, so $x = \frac{12}{99}$. A block of $k$ digits that repeats from the point gives the denominator $99\ldots9$ with $k$ nines.

S6 proved the other direction: the long division of a fraction ends or repeats (@prop:rep-repeat). Together the two results say that the fractions are exactly the decimals that end or repeat. So a decimal that neither ends nor repeats is not a fraction. An example is $0.101001000100001\ldots$, with one more zero in each gap.

::: check chk:igs-decimals
1. Write $0.\overline{7}$ and $0.\overline{27}$ as fractions in lowest terms.
2. Write $0.8\overline{3}$ as a fraction.
3. Write $1.2\overline{9}$ as a decimal that ends.
:::
