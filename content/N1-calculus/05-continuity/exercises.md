---
title: Exercises
---

::: exercise exr:cont-linear-limits {level=1}
Prove from @def:function-limit that $\lim_{x \to 2} (3x - 1) = 5$ and $\lim_{x \to -1} (4 - 2x) = 6$. For each, give a $\delta$ that works for $\varepsilon = 0.01$.
:::

::: exercise exr:cont-quadratic-limit {level=1}
Prove from @def:function-limit that $\lim_{x \to 3} x^2 = 9$. First restrict to $|x - 3| < 1$ and bound $|x + 3|$. Give a $\delta$ that works for $\varepsilon = 0.1$, and check it at the two points $x = 3 \pm \delta$.
:::

::: exercise exr:cont-rational-limit {level=1}
Prove from @def:function-limit that $\lim_{x \to 1} \dfrac{1}{x + 1} = \dfrac12$ and that $\lim_{x \to 2} \dfrac{x^2 - 4}{x - 2} = 4$.
:::

::: exercise exr:cont-one-sided-compute {level=1}
Find both one-sided limits at the given point, and decide whether the limit exists.

1. $f(x) = \dfrac{|x|}{x}$ at $0$.
2. $f(x) = \lfloor x \rfloor$ at $2$, and at $2.5$.
3. $f(x) = \dfrac{x^2 + x}{|x|}$ at $0$.
4. $f(x) = \sqrt{x - 1}$ at $1$, where the domain is $[1, \infty)$.
:::

::: exercise exr:cont-infinity-compute {level=1}
Prove from @def:limit-at-infinity that $\lim_{x \to \infty} \dfrac{3x + 2}{x - 1} = 3$, and give an $M$ that works for $\varepsilon = 0.01$. Then find $\lim_{x \to \infty} \dfrac{x^2}{x^2 + 1}$ and $\lim_{x \to -\infty} \dfrac{x^3 + 1}{2x^3 - x}$ with the rules of @sec:cont-limit-algebra.
:::

::: exercise exr:cont-classify-ex {level=1}
For each function, find the points where it is discontinuous and classify each discontinuity as a jump, removable or essential.

1. $f(x) = x - \lfloor x \rfloor$.
2. $f(x) = \dfrac{x^2 - 9}{x - 3}$ for $x \ne 3$, and $f(3) = 0$.
3. $f(x) = \dfrac{1}{x - 1}$ for $x \ne 1$, and $f(1) = 0$.
4. $f(x) = x^2$ for $x \le 1$ and $f(x) = 2x - 1$ for $x > 1$.
:::

::: exercise exr:cont-one-point {level=2}
Let $f(x) = x$ for rational $x$ and $f(x) = 0$ for irrational $x$. Prove that $f$ is continuous at 0 and discontinuous at each $a \ne 0$. Then give a function that is continuous at exactly the two points 1 and 2.
:::

::: exercise exr:cont-sequential-infinity {level=2}
State a sequential criterion for limits at infinity: $\lim_{x \to \infty} f(x) = L$ if and only if $f(x_n) \to L$ for every sequence $(x_n)$ in the domain with $x_n \to \infty$. Prove both directions, following the proof of @thm:sequential-criterion. Where does the second direction choose the points $x_n$?
:::

::: exercise exr:cont-max-min {level=2}
Let $f$ and $g$ be continuous at $a$. Prove that $\max(f, g)$ and $\min(f, g)$ are continuous at $a$. Use the identity $\max(u, v) = \tfrac12\big(u + v + |u - v|\big)$ and find the similar identity for $\min$.
:::

::: exercise exr:cont-cancellation {level=2 compute=true}
Write a short program that prints $(\sqrt{1 + x} - 1)/x$ and $1/(\sqrt{1 + x} + 1)$ in `float64` for $x = 10^{-k}$, $k = 1, \dots, 17$.

1. For which $k$ does the first formula agree with $\tfrac12$ to 6 digits? For which $k$ does it give 0?
2. Explain the failure of the first formula with the size of the spacing of `float64` numbers near 1, which is about $2.2 \times 10^{-16}$.
3. Prove that both formulas have the limit $\tfrac12$ as $x \to 0$, and explain why the second one is the better program.
:::

::: exercise exr:cont-lipschitz {level=2}
A function $f$ on $D$ is Lipschitz with constant $K$ when $|f(x) - f(y)| \le K|x - y|$ for all $x, y \in D$. Prove that such a function is continuous at each point of $D$, with a $\delta$ that depends only on $\varepsilon$. Show that $|x|$, $\sqrt{x^2 + 1}$ and $1/x$ on $[1, \infty)$ are Lipschitz, and find a constant for each.
:::

::: exercise exr:cont-limit-composition {level=2}
Let $\lim_{x \to a} g(x) = b$, and let $f$ be continuous at $b$. Prove that $\lim_{x \to a} f(g(x)) = f(b)$. Use this to find $\lim_{x \to 0} \sqrt{4 + x^2}$ and $\lim_{x \to \infty} \sqrt{\dfrac{9x + 1}{x + 2}}$. Explain why @pit:cont-limit-of-composition does not contradict the result.
:::

::: exercise exr:cont-monotone-jumps {level=3}
Let $f$ be increasing on $[a, b]$.

1. Let $a < c_1 < c_2 < \dots < c_k < b$ be points where $f$ has jumps $j_1, \dots, j_k$. Prove that $j_1 + \dots + j_k \le f(b) - f(a)$.
2. Deduce that for each $n \ge 1$ at most $n\big(f(b) - f(a)\big)$ jumps in $(a, b)$ are larger than $1/n$.
3. Use part 2 to give a second proof of @prop:monotone-discontinuities-countable, which lists the discontinuities instead of mapping them into $\mathbb{Q}$.
:::

::: exercise exr:cont-additive {level=3}
Let $f : \mathbb{R} \to \mathbb{R}$ be continuous with $f(x + y) = f(x) + f(y)$ for all $x$ and $y$, and let $c = f(1)$.

1. Prove that $f(0) = 0$, $f(-x) = -f(x)$, and $f(nx) = n f(x)$ for each integer $n$.
2. Prove that $f(p/q) = c\,p/q$ for each rational $p/q$.
3. Use continuity and @thm:reals-rationals-dense to prove that $f(x) = cx$ for all $x$.
:::

::: exercise exr:cont-jumps-at-rationals {level=3}
List the rational numbers as $r_1, r_2, r_3, \dots$ (they are countable by F1, Chapter 10), and let
$$ f(x) = \sum_{n \,:\, r_n < x} \frac{1}{2^n} , $$
the sum of $2^{-n}$ over the $n$ with $r_n < x$. Use Chapter 4 to show that the series converges for each $x$. Prove that $f$ is increasing, that it has a jump of $2^{-n}$ at $r_n$, and that it is continuous at each irrational number.
:::

::: exercise exr:cont-doubling {level=3}
Let $f : \mathbb{R} \to \mathbb{R}$ be continuous with $f(2x) = f(x)$ for all $x$. Prove that $f$ is constant. Is the result true without continuity?
:::

::: exercise exr:cont-thomae-volterra {level=4 source=abbott2015}
Prove that no function $f : \mathbb{R} \to \mathbb{R}$ is continuous at each rational number and discontinuous at each irrational number. Thomae's function (@prop:cont-thomae) shows that the opposite case is possible. Follow these steps.

1. For $n \ge 1$, call a point $x$ good for $n$ when there is an open interval around $x$ on which any two values of $f$ differ by less than $1/n$. Prove that $f$ is continuous at $x$ if and only if $x$ is good for every $n$.
2. Prove that the points that are good for $n$ form a set $G_n$ with this property: each point of $G_n$ lies in an open interval inside $G_n$.
3. Suppose $f$ is continuous exactly at the rationals. List the rationals as $r_1, r_2, \dots$ and build closed intervals $I_1 \supseteq I_2 \supseteq \dots$ with $I_n \subseteq G_n$ and $r_n \notin I_n$. Use @prop:reals-nested-intervals to find a point in all of them, and reach a contradiction.
:::

## Talk about it

- At school a limit was found by putting in $x = a$. Discuss with a partner when this gives the right answer, and give one example where it gives a wrong answer and one where it gives no answer.
- The definition of the limit has the form "for each $\varepsilon$ there is a $\delta$". Discuss what changes if the order is reversed to "there is a $\delta$ such that for each $\varepsilon$". Which functions satisfy the reversed statement?
- Is the graph of a continuous function always drawn without lifting the pen? Discuss with @fig:cont-thomae and with $1/x$.
- Explain to a friend, with @fig:cont-epsilon-delta, what the numbers $\varepsilon$ and $\delta$ mean, and why a smaller $\varepsilon$ needs a smaller $\delta$.
- A small project: for $f(x) = x^2$ at $a = 1$, the largest $\delta$ that works for $\varepsilon < 1$ is the distance from 1 to the nearer of the two solutions of $x^2 = 1 \pm \varepsilon$. Write a program that prints this $\delta$ and the $\delta = \min(1, \varepsilon/3)$ of @ex:cont-limit-proofs for $\varepsilon = 0.5, 0.1, 0.01, 0.001$. Find the limit of their ratio as $\varepsilon \to 0$, and explain it with the slope of the graph at 1.
