---
title: "Rules for limits"
---

Finding an $N$ for every $\varepsilon$ works, but it is slow. In this section we prove a few rules once and for all. Then the limits of sums, products and quotients follow from the limits of their parts, and most limits need no $\varepsilon$ at all.

## Sums, products and quotients

::: theorem thm:sql-rules (The rules for limits)
Let $a_n \to A$ and $b_n \to B$, and let $c$ be a number. Then

1. $a_n + b_n \to A + B$ and $a_n - b_n \to A - B$;
2. $c\,a_n \to cA$;
3. $a_n b_n \to AB$;
4. if $B \ne 0$, then $b_n \ne 0$ from some index on, and $\frac{a_n}{b_n} \to \frac{A}{B}$.
:::

::: proof
1. Let $\varepsilon > 0$. There is an $N_1$ with $|a_n - A| < \frac{\varepsilon}{2}$ for $n \ge N_1$, and an $N_2$ with $|b_n - B| < \frac{\varepsilon}{2}$ for $n \ge N_2$. Let $N$ be the larger of the two. For $n \ge N$, @thm:ieq-triangle gives
$$ |(a_n + b_n) - (A + B)| \le |a_n - A| + |b_n - B| < \frac{\varepsilon}{2} + \frac{\varepsilon}{2} = \varepsilon. $$
The difference is the same with $-b_n \to -B$, which is part 2 with $c = -1$.

2. This is part 3 with the constant sequence $a_n = c$.

3. Write
$$ a_n b_n - AB = a_n(b_n - B) + B(a_n - A). $$
By @prop:sql-bounded there is a $K > 0$ with $|a_n| \le K$ for every $n$. Let $\varepsilon > 0$. From some index on, $|b_n - B| < \frac{\varepsilon}{2K}$ and $|a_n - A| < \frac{\varepsilon}{2(|B| + 1)}$. Then
$$ |a_n b_n - AB| \le K \cdot \frac{\varepsilon}{2K} + |B| \cdot \frac{\varepsilon}{2(|B| + 1)} < \frac{\varepsilon}{2} + \frac{\varepsilon}{2} = \varepsilon. $$

4. From some index on, $|b_n - B| < \frac{|B|}{2}$, and then $|b_n| \ge |B| - |B - b_n| > \frac{|B|}{2} > 0$. For these $n$,
$$ \left|\frac{1}{b_n} - \frac{1}{B}\right| = \frac{|B - b_n|}{|b_n|\,|B|} < \frac{2}{B^2}\,|b_n - B|. $$
Given $\varepsilon > 0$, from some index on $|b_n - B| < \frac{B^2 \varepsilon}{2}$, and then the left side is less than $\varepsilon$. So $\frac{1}{b_n} \to \frac1B$. Part 3 with $a_n$ and $\frac{1}{b_n}$ gives $\frac{a_n}{b_n} \to \frac{A}{B}$.
:::

With $\frac1n \to 0$ and part 3, we get $\frac{1}{n^2} = \frac1n \cdot \frac1n \to 0$, and by induction $\frac{1}{n^k} \to 0$ for every whole number $k \ge 1$.

::: example ex:sql-divide (Divide by the highest power)
Find the limit of $a_n = \frac{3n^2 + 1}{n^2 - 5n}$ for $n \ge 6$.

The rules do not apply to the numerator and the denominator, because they have no limits. Divide both by $n^2$, the highest power of $n$ in the denominator:
$$ a_n = \frac{3 + \frac{1}{n^2}}{1 - \frac{5}{n}}. $$
Now the numerator tends to $3 + 0 = 3$ and the denominator to $1 - 0 = 1 \ne 0$. By part 4, $a_n \to 3$.
:::

The same step settles every quotient of two polynomials in $n$. If the numerator has the lower degree, the quotient tends to 0. If the degrees are equal, it tends to the quotient of the leading coefficients. If the numerator has the higher degree, the quotient has no limit, and @sec:sql-growth says how it grows.

::: pitfall pit:sql-rules-exist (The rules need the limits to exist)
The rules start from $a_n \to A$ and $b_n \to B$. Without these, they say nothing. The sequences $(-1)^n$ and $-(-1)^n$ have no limits, but their sum is $0$ for every $n$. The sequence $n$ has no limit, but $n \cdot \frac1n = 1$ for every $n$, while $n \cdot \frac{1}{n^2} \to 0$ and $n^2 \cdot \frac1n$ has no limit. A product of a growing sequence and a shrinking one can do anything, so "infinity times zero" is not a rule.
:::

## The squeeze

::: theorem thm:sql-squeeze (The squeeze theorem)
Suppose that $a_n \le c_n \le b_n$ from some index on, and that $a_n \to L$ and $b_n \to L$. Then $c_n \to L$.
:::

::: proof
Let $\varepsilon > 0$. From some index on, $|a_n - L| < \varepsilon$, $|b_n - L| < \varepsilon$ and $a_n \le c_n \le b_n$. Then $L - \varepsilon < a_n \le c_n \le b_n < L + \varepsilon$, so $|c_n - L| < \varepsilon$.
:::

::: example ex:sql-sin-n (The sequence sin n over n)
For every $n$, $-1 \le \sin n \le 1$, so $-\frac1n \le \frac{\sin n}{n} \le \frac1n$. Both bounds tend to 0, so $\frac{\sin n}{n} \to 0$ by the squeeze (@fig:sql-squeeze). The numerator $\sin n$ has no limit, so the quotient rule does not help here.
:::

::: figure fig:sql-squeeze {fig=s24-sql-squeeze width=0.9}
The terms $\frac{\sin n}{n}$, with $n$ in radians, lie between $-\frac1n$ and $\frac1n$. Both bounds tend to 0, so the terms between them are squeezed to 0 too.
:::

The squeeze also proves that a sequence tends to 0 when its absolute value does: $-|a_n| \le a_n \le |a_n|$. In this way @thm:gsq-size of S20 says that $r^n \to 0$ whenever $|r| < 1$.

::: proposition prop:sql-root (Roots of a fixed number)
For every number $b > 0$, $b^{1/n} \to 1$.
:::

::: proof
Let $b > 1$. Then $b^{1/n} > 1$, so $b^{1/n} = 1 + d_n$ with $d_n > 0$. By the inequality of Bernoulli, @prop:dbl-bernoulli,
$$ b = (1 + d_n)^n \ge 1 + n d_n, \qquad \text{so} \qquad 0 < d_n \le \frac{b - 1}{n}. $$
The squeeze gives $d_n \to 0$, so $b^{1/n} \to 1$. For $b = 1$ there is nothing to prove. For $0 < b < 1$, $b^{1/n} = \frac{1}{(1/b)^{1/n}}$ tends to $\frac11 = 1$ by part 4 of @thm:sql-rules.
:::

## Limits inside functions

To finish the calculator game we need one more rule of a different sort: if the inputs tend to $L$, the values of $\cos$ tend to $\cos L$.

::: proposition prop:sql-inside (Limits inside cosine, sine and square root)
Let $a_n \to L$. Then $\cos a_n \to \cos L$ and $\sin a_n \to \sin L$. If all $a_n \ge 0$, then $\sqrt{a_n} \to \sqrt{L}$.
:::

::: proof
First, $|\sin u| \le |u|$ for every $u$. For $0 < |u| < \frac{\pi}{2}$ this is @thm:nfo-sinc, and for $|u| \ge \frac{\pi}{2} > 1$ it holds because $|\sin u| \le 1$. The addition formulas give $\cos(p + q) - \cos(p - q) = -2\sin p \sin q$. With $p = \frac{a + b}{2}$ and $q = \frac{a - b}{2}$ this reads
$$ |\cos a - \cos b| = 2\left|\sin\frac{a + b}{2}\right|\left|\sin\frac{a - b}{2}\right| \le 2 \cdot 1 \cdot \frac{|a - b|}{2} = |a - b|. $$
So $|\cos a_n - \cos L| \le |a_n - L|$, and the squeeze gives $\cos a_n \to \cos L$. The sine is the same, with $\sin(p + q) - \sin(p - q) = 2\cos p \sin q$.

For the root, $L \ge 0$, since a limit of numbers $a_n \ge 0$ cannot be negative (@exr:sql-sign). If $L > 0$, then
$$ \left|\sqrt{a_n} - \sqrt{L}\right| = \frac{|a_n - L|}{\sqrt{a_n} + \sqrt{L}} \le \frac{|a_n - L|}{\sqrt{L}}, $$
which tends to 0. If $L = 0$, then $\sqrt{a_n} < \varepsilon$ as soon as $a_n < \varepsilon^2$.
:::

This proposition explains where the terms of a recursive rule can go. Let $x_{n+1} = g(x_n)$, with $g$ one of the functions of the proposition or built from them by the rules, and let $x_n \to L$. Then the sequence $x_{n+1}$ tends to $L$ too, since it is the same sequence one step later. But it also tends to $g(L)$. By @prop:sql-unique, $g(L) = L$.

::: example ex:sql-fixed (The limit of a nested root)
Suppose that $x_0 = 0$ and $x_{n+1} = \sqrt{2 + x_n}$ has a limit $L$. Then $L = \sqrt{2 + L}$, so $L^2 = L + 2$ and $(L - 2)(L + 1) = 0$. Since $L \ge 0$, $L = 2$. In the same way, if Heron's rule has a limit $L > 0$, then $L = \frac12\left(L + \frac2L\right)$, so $L^2 = 2$ and $L = \sqrt2$.
:::

::: pitfall pit:sql-fixed (First show that the limit exists)
The equation $g(L) = L$ finds the limit only if there is one. For $x_0 = 1$ and $x_{n+1} = 2x_n$, the equation $L = 2L$ gives $L = 0$, but the terms $1, 2, 4, 8, \dots$ have no limit. @sec:sql-growth gives a way to prove that a limit exists.
:::

::: check chk:sql-rules
1. Find $\lim_{n \to \infty} \frac{5n^3 - n}{2n^3 + 7}$ and $\lim_{n \to \infty} \frac{4n + 1}{n^2 + 1}$.
2. Show that $\frac{\cos(n^2)}{\sqrt n} \to 0$.
3. Show that $\sqrt{n + 1} - \sqrt{n} \to 0$. Multiply and divide by $\sqrt{n + 1} + \sqrt{n}$.
4. Suppose that $x_{n+1} = \frac{x_n}{2} + 3$ has a limit. Which number must it be?
:::
