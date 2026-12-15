---
title: Exercises
---

::: exercise exr:rrt-integer-candidates {level=1}
List the integers that can be roots, and then find all the roots.

(a) $x^3 - 2x^2 - 5x + 6$ (b) $x^3 - x^2 - 4x + 4$
:::

::: exercise exr:rrt-list {level=1}
List the candidate roots of each polynomial. Then find the rational roots, if there are any.

(a) $2x^3 - x + 3$ (b) $3x^2 + 5x - 2$ (c) $4x^3 - 1$
:::

::: exercise exr:rrt-check-root {level=1}
(a) Show that $\frac{2}{3}$ is a root of $3x^3 - 2x^2 + 3x - 2$, and factor this polynomial.

(b) Explain without a computation why $\frac{3}{2}$ is not a root.
:::

::: exercise exr:rrt-factor {level=1}
Factor $2x^3 - 3x^2 - 3x + 2$ into factors of degree 1 with integer coefficients.
:::

::: exercise exr:rrt-no-rational {level=1}
(a) Show that $x^3 + x + 1$ has no rational root.

(b) Show that it has a root between $-1$ and 0.
:::

::: exercise exr:rrt-sqrt-irrational {level=1}
Prove that $\sqrt{5}$ and $\sqrt[3]{3}$ are irrational. Use the candidates of $x^2 - 5$ and of $x^3 - 3$.
:::

::: exercise exr:rrt-solve-cubic {level=2}
Solve $2x^3 - 5x^2 - 4x + 3 = 0$.
:::

::: exercise exr:rrt-quartic {level=2}
Find all the roots of $x^4 + x^3 - 7x^2 - x + 6$, and factor the polynomial.
:::

::: exercise exr:rrt-mixed {level=2}
Find all the real roots of $x^4 - 4x^2 + 3$. Which of them are rational?
:::

::: exercise exr:rrt-fractions-coeff {level=2}
Find the roots of $x^3 + \frac{1}{2}x^2 - \frac{5}{2}x + 1$. Hint: first change it into a polynomial with integer coefficients.
:::

::: exercise exr:rrt-parameter {level=2}
For which integers $k$ has the polynomial $x^3 + kx + 2$ a rational root? For each such $k$, give the root.
:::

::: exercise exr:rrt-depress {level=2}
(a) Put $x = t - 1$ into $x^3 + 3x^2 - 2$, and show that you get $t^3 - 3t$.

(b) Solve $x^3 + 3x^2 - 2 = 0$.
:::

::: exercise exr:rrt-irrational-sum {level=2}
(a) Show that $1 + \sqrt{2}$ is a root of $x^2 - 2x - 1$.

(b) Prove that $1 + \sqrt{2}$ is irrational in two ways: with the candidates of this polynomial, and with @prop:rrt-sum-rational.
:::

::: exercise exr:rrt-cardano-clean {level=2}
Use the formula of Cardano for $t^3 + 9t - 26$. Show that it gives an integer, and that this integer is the only real root.
:::

::: exercise exr:rrt-parity {level=3}
Let $f$ be a polynomial with integer coefficients.

(a) Show that $a - b$ divides $f(a) - f(b)$ for all integers $a$ and $b$. Hint: $a^k - b^k = (a - b)\left(a^{k-1} + a^{k-2}b + \cdots + b^{k-1}\right)$.

(b) Prove: if $f(0)$ and $f(1)$ are both odd, then $f$ has no integer root.

(c) Show that $x^5 + 3x + 7$ has no integer root, without a list of candidates.
:::

::: exercise exr:rrt-cardano-sum {level=3}
Prove that
$$ \sqrt[3]{2 + \sqrt{5}} + \sqrt[3]{2 - \sqrt{5}} = 1. $$
Hint: find a depressed cubic that has this number as a root.
:::

::: exercise exr:rrt-monic-trick {level=3}
Let $f(x) = 2x^3 + x^2 + x - 1$.

(a) Put $y = 2x$, and show that $4f(x) = y^3 + y^2 + 2y - 4$.

(b) Find the rational roots of $y^3 + y^2 + 2y - 4$, and from them the rational roots of $f$.

(c) Explain how this trick changes each polynomial with integer coefficients into a monic one.
:::

::: exercise exr:rrt-negative-d {level=3}
Let $f(x) = x^3 - 15x - 4$, as in @ex:rrt-negative-d.

(a) Find all three roots of $f$.

(b) Suppose that there is a number $i$ with $i^2 = -1$, and that we compute with it by the usual rules. Show that $(2 + i)^3 = 2 + 11i$ and $(2 - i)^3 = 2 - 11i$.

(c) Write $\sqrt{-121} = 11i$ in the formula of Cardano. Which root of $f$ does it give?
:::

::: exercise exr:rrt-sum-sqrt {level=3}
Find a polynomial of degree 4 with integer coefficients that has the root $\sqrt{2} + \sqrt{5}$. Prove that $\sqrt{2} + \sqrt{5}$ is irrational.
:::

::: exercise exr:rrt-theodorus {level=4 source=oconnor1999th}
In the dialogue Theaetetus, Plato reports that Theodorus of Cyrene proved that the square roots of 3, 5 and so on up to 17 are irrational. In the words of that time, these lengths are incommensurable with the unit.

(a) For which whole numbers $n$ from 2 to 17 is $\sqrt{n}$ irrational?

(b) Prove your answer to (a) with @thm:rrt-roots.

(c) Prove that $\sqrt{3}$ is irrational without the rational root theorem. Use a fraction $\frac{p}{q}$ in lowest terms and @prop:prm-euclid, as in the proof for $\sqrt{2}$ in F1.

(d) Why does the proof of (c) fail for $\sqrt{4}$?
:::

## Talk about it

1. Your friend says: "The rational root theorem gives the roots of a polynomial." What does it give, and what does it not give?
2. Which polynomials have a short list of candidates, and which have a long list? Compare $x^3 + 5x - 1$ with $12x^3 + 5x - 30$.
3. Compare the proof that $\sqrt{2}$ is irrational in F1 with the proof in Section 4. Which one is easier to change for $\sqrt[3]{7}$?
4. For a cubic, when is the search for rational roots better than the formula of Cardano, and when is the formula better?
