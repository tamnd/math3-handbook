---
title: Exercises
---

::: exercise exr:int-roots-intervals {level=1}
Show that each equation has a solution in the given interval.

1. $x^3 + x - 1 = 0$ in $[0, 1]$. Locate the solution in an interval of length $\tfrac14$.
2. $x^4 = x + 1$ in $[1, 2]$.
3. $x^2 = \sqrt{x + 1}$ in $[1, 2]$.
:::

::: exercise exr:int-bisection-steps {level=1}
1. How many bisection steps on $[0, 1]$ does @eq:int-bisection-steps ask for with $\tau = 10^{-6}$? With $\tau = 10^{-12}$?
2. Run four steps of @alg:bisection by hand for $x^2 - 3$ on $[1, 2]$. Which number do the intervals approach?
:::

::: exercise exr:int-fixed-check {level=1}
For each map, decide whether @prop:fixed-point-interval applies, and find all fixed points.

1. $f(x) = x^2/2 + \tfrac14$ on $[0, 1]$.
2. $f(x) = 1 - x$ on $[0, 1]$.
3. $f(x) = x^2 + \tfrac12$ on $[0, 1]$.
4. $f(x) = \sqrt x$ on $[0, 1]$.
:::

::: exercise exr:int-evt-which {level=1}
Decide whether each function has a maximum and a minimum on the given set, and find them when they exist. Where one does not exist, name the hypothesis of @thm:extreme-value that fails.

1. $1 - |x|$ on $[-2, 1]$.
2. $x/(1 + x^2)$ on $[0, \infty)$. Use $1 + x^2 \ge 2x$.
3. $x - \lfloor x \rfloor$ on $[0, 2]$.
4. $1/x$ on $[1, \infty)$.
:::

::: exercise exr:int-odd-degree-bound {level=1}
Let $p(x) = 2x^3 - 7x + 30$. Compute the $M$ of the proof of @prop:odd-degree-root, and check the signs of $p(M)$ and $p(-M)$. Then find an interval between two consecutive integers that contains a root. Explain where the proof fails for $x^2 + 1$.
:::

::: exercise exr:int-onto-coincidence {level=2}
Let $f, g : [0, 1] \to [0, 1]$ be continuous, and let $g$ be onto: each $y \in [0, 1]$ is a value of $g$. Prove that $f(c) = g(c)$ for some $c \in [0, 1]$. Give an example which shows that the conclusion can fail when $g$ is not onto.
:::

::: exercise exr:int-sqrt-uniform {level=2}
1. Prove that $|\sqrt x - \sqrt y| \le \sqrt{|x - y|}$ for all $x, y \ge 0$.
2. Deduce that $\sqrt x$ is uniformly continuous on $[0, \infty)$, with $\delta = \varepsilon^2$.
3. Prove that there is no $K$ with $|\sqrt x - \sqrt y| \le K|x - y|$ for all $x, y \in [0, 1]$.
:::

::: exercise exr:int-bisection-cubic {level=2 compute=true}
Run bisection for $f(x) = x^3 - x - 1$ on $[1, 2]$ with $\tau = 10^{-10}$, with the function `FindRoot` of @sec:int-ivt or with your own program.

1. Predict the number of steps with @eq:int-bisection-steps, and compare it with the program.
2. Give the final interval and its midpoint, and state the proved bound for the error of the midpoint.
3. Prove that $f(x) < 0$ for $x < 1$ and that $f$ is strictly increasing on $[1, \infty)$. Deduce that the program has found the only real root.
4. Explain why the program cannot meet $\tau = 10^{-17}$. The spacing of `float64` numbers between 1 and 2 is $2^{-52} \approx 2.2 \times 10^{-16}$.
:::

::: exercise exr:int-uniform-sequences {level=2}
Decide whether each function is uniformly continuous on the given set. Give a $\delta$ for each $\varepsilon$, or two sequences as in @prop:int-not-uniform.

1. $x^3$ on $[-2, 2]$.
2. $1/x^2$ on $(0, 1]$.
3. $x/(1 + x)$ on $[0, \infty)$.
4. $1/(1 + x^2)$ on $\mathbb{R}$.
:::

::: exercise exr:int-images {level=2}
1. Find a continuous function on $(0, 1)$ with image $[0, 1]$, and one with image $(0, 1]$.
2. Find a continuous function on $(0, 1)$ with image $\mathbb{R}$.
3. Explain why no continuous function on $[0, 1]$ has the image $(0, 1)$ or the image $\mathbb{R}$.
:::

::: exercise exr:int-uniform-pieces {level=2}
1. Let $f$ be uniformly continuous on $[a, b]$ and on $[b, c]$. Prove that $f$ is uniformly continuous on $[a, c]$.
2. Let $f$ be continuous on $[0, \infty)$ and uniformly continuous on $[1, \infty)$. Prove that $f$ is uniformly continuous on $[0, \infty)$.
3. Use part 2 to give a second proof that $\sqrt x$ is uniformly continuous on $[0, \infty)$.
:::

::: exercise exr:int-injective-path {level=3}
This exercise gives a second proof of @prop:int-injective-monotone. Let $f$ be continuous and injective on an interval $I$, and let $x < x'$ and $y < y'$ be points of $I$. For $t \in [0, 1]$ put
$$ g(t) = f\big((1 - t)x' + t y'\big) - f\big((1 - t)x + t y\big) . $$

1. Prove that $g$ is continuous on $[0, 1]$ and never 0.
2. Deduce that $f(x') - f(x)$ and $f(y') - f(y)$ have the same sign.
3. Conclude that $f$ is strictly monotone.
:::

::: exercise exr:int-exactly-twice {level=3}
Prove that no continuous function $f : \mathbb{R} \to \mathbb{R}$ takes each real value exactly twice. Is there a continuous function that takes each value exactly three times?
:::

::: exercise exr:int-periodic {level=3}
Let $f : \mathbb{R} \to \mathbb{R}$ be continuous with $f(x + 1) = f(x)$ for all $x$. Prove that $f$ is bounded, that it has a maximum and a minimum on $\mathbb{R}$, and that it is uniformly continuous on $\mathbb{R}$.
:::

::: exercise exr:int-monotone-ivp {level=3}
Let $f$ be increasing on an interval $I$, and let its image $f(I)$ be an interval. Prove that $f$ is continuous on $I$. Then use this to give a second proof that the inverse in @thm:continuous-inverse is continuous.
:::

::: exercise exr:int-uc-extension {level=3}
Let $f$ be uniformly continuous on a bounded open interval $(a, b)$.

1. Let $x_n \to a$ with $x_n \in (a, b)$. Prove that $(f(x_n))$ is a Cauchy sequence, so that it converges by @thm:cauchy-criterion.
2. Prove that the limit is the same for all such sequences, so that $\lim_{x \to a^+} f(x)$ exists. Deduce that $f$ extends to a continuous function on $[a, b]$.
3. Deduce that a continuous function on $(a, b)$ is uniformly continuous if and only if it extends to a continuous function on $[a, b]$. Use this to show again that $1/x$ is not uniformly continuous on $(0, 1)$.
:::

::: exercise exr:int-universal-chord {level=4 source=levy1934}
Let $f$ be continuous on $[0, 1]$ with $f(0) = f(1)$.

1. Prove that for each $n \ge 1$ there is an $x \in [0, 1 - \tfrac1n]$ with $f(x + \tfrac1n) = f(x)$.
2. Let $0 < h < 1$, where $h$ is not of the form $1/n$. With $\sin$ from Chapter 16, put $f(x) = \sin^2(\pi x/h) - x \sin^2(\pi/h)$. Prove that $f(0) = f(1) = 0$, but that $f(x + h) \ne f(x)$ for all $x \in [0, 1 - h]$.
:::

## Talk about it

- A hiker walks up a mountain path from 6 in the morning to 6 in the evening. The next day she walks down the same path in the same hours, at another speed. Discuss with a partner whether there is a point of the path that she passes at the same time on both days, and find the function for @thm:intermediate-value.
- Continuity on $D$ and uniform continuity on $D$ use the same words in another order. Write both definitions with quantifiers, and discuss which choice may depend on which variable in each.
- Explain to a friend, with @fig:int-bisection, why bisection always finds a root when it starts from a change of sign, and how many steps it needs for six correct decimal digits.
- A small project: write a program that runs bisection for $x^3 - 2x - 5$ on $[2, 3]$, the equation of Newton's own example for his method of Chapter 13. Print the number of steps for $\tau = 10^{-3}, 10^{-6}, 10^{-9}, 10^{-12}$, and compare the results with @eq:int-bisection-steps. Then try a function such as $(x - 1)^2$ that touches the axis without a change of sign, and describe what goes wrong.
