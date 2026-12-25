---
title: Pinsker's inequality
---

A divergence of $0.03$ bits sounds small. But what does it say about the events that we can see? How different can the probability of one event be under $p$ and under $q$?

P1 measures this with the [[total-variation-distance|total variation]] $d_{TV}(p, q)$, the largest value of $\lvert p(A) - q(A) \rvert$ over all sets $A \subseteq \mathcal{X}$. By @prop:markov-tv-formula it is half of the sum of all $\lvert p(x) - q(x) \rvert$, and the set $A = \{x : p(x) > q(x)\}$ attains it.

::: theorem thm:mutu-pinsker (Pinsker's inequality) {lean="none: not in Mathlib"}
For all laws $p$ and $q$ on $\mathcal{X}$,
$$ D(p \,\Vert\, q) \ge \frac2{\ln 2} \, d_{TV}(p, q)^2 . $$ {#eq:mutu-pinsker}
If $\mathcal{X}$ has at least two letters, the constant $\frac2{\ln 2} = 2.885$ is the largest one for which this holds for all $p$ and $q$.
:::

::: proof
*Two points are enough.* Let $A = \{x : p(x) > q(x)\}$, $a = p(A)$ and $b = q(A)$. Then $d_{TV}(p, q) = a - b$. By @thm:mutu-divergence-processing, $D(p \,\Vert\, q) \ge d(a \,\Vert\, b)$. So we need
$$ d(a \,\Vert\, b) \ge \frac2{\ln 2} (a - b)^2 \quad \text{for all } a, b \in [0, 1] . $$ {#eq:mutu-pinsker-two}

*The two ends.* If $b = 0$ or $b = 1$, then $d(a \,\Vert\, b) = \infty$ for $a \ne b$, and both sides are $0$ for $a = b$.

*The case $0 < b < 1$.* Fix $a$ and put $g(b) = d(a \,\Vert\, b) - \frac2{\ln 2} (a - b)^2$. The derivative of $d(a \,\Vert\, b)$ in $b$ is $\frac1{\ln 2} \big( {-\frac ab} + \frac{1 - a}{1 - b} \big) = \frac{b - a}{\ln 2 \cdot b(1 - b)}$. So
$$ g'(b) = \frac{b - a}{\ln 2} \Big( \frac1{b(1 - b)} - 4 \Big) . $$ {#eq:mutu-pinsker-derivative}
Since $b(1 - b) \le \frac14$, the bracket is not negative. So $g$ decreases for $b < a$ and increases for $b > a$, by @prop:derivative-sign-monotone. If $0 < a < 1$, the least value is $g(a) = 0$. If $a = 0$, then $g$ increases on $(0, 1)$. There $g(b) = -\log(1 - b) - \frac2{\ln 2} b^2$ tends to $0$ as $b \to 0$, so $g \ge 0$. The case $a = 1$ follows if we exchange the two sides of the coins.

*The constant.* Take two letters of $\mathcal{X}$, and give the others the probability $0$ under both laws. For the coins $a = \frac12 + \varepsilon$ and $b = \frac12$ the total variation is $\varepsilon$. The function $a \mapsto d(a \,\Vert\, \frac12)$ has the value $0$ and the derivative $0$ at $\frac12$, and its second derivative there is $\frac4{\ln 2}$. So $d(\frac12 + \varepsilon \,\Vert\, \frac12)/\varepsilon^2 \to \frac2{\ln 2}$ as $\varepsilon \to 0$, by @thm:taylor-lagrange. No larger constant is possible.
:::

In nats the inequality is $D \ge 2 \, d_{TV}^2$. @fig:mutu-pinsker shows the case $b = \frac12$.

::: figure fig:mutu-pinsker {fig=p5-mutu-pinsker width=1.0 panels=2}
Left: the divergence $d(a \,\Vert\, \frac12)$ and the parabola $\frac2{\ln 2} (a - \frac12)^2$. Right: the quotient of the two. It is $1$ in the limit $a = \frac12$, and it grows to $2 \ln 2 = 1.386$ at both ends.
:::

::: example ex:mutu-pinsker-numbers (Close to equality, and far from it)
For the coins $0.6$ and $0.5$ the divergence is $0.02905$, and the bound is $2.885 \cdot 0.1^2 = 0.02885$. The bound is almost exact. For $0.9$ and $0.5$ the values are $0.531$ and $0.462$. In the other direction, $d(0.5 \,\Vert\, 0.9) = 0.737$ against the same bound $0.462$.
:::

## How many tosses tell two coins apart?

Pinsker's inequality and the chain rule give a lower bound for each possible test. This is a common use of the divergence: it adds up over samples, and total variation does not.

::: example ex:mutu-coins-count (The coins 0.5 and 0.6)
We toss a coin $n$ times. It has the chance $0.5$ (law $p$) or $0.6$ (law $q$). A test is a set $A$ of words, and for a word in $A$ we say "$p$". The two errors are $p^n(A^c)$ and $q^n(A)$. Their sum is
$$ p^n(A^c) + q^n(A) = 1 - \big( p^n(A) - q^n(A) \big) \ge 1 - d_{TV}(p^n, q^n) . $$ {#eq:mutu-error-sum}
We want a sum of at most $0.1$. Then $d_{TV}(p^n, q^n) \ge 0.9$. By @thm:mutu-pinsker and @prop:mutu-divergence-chain,
$$ n \, D(q \,\Vert\, p) = D(q^n \,\Vert\, p^n) \ge \frac2{\ln 2} \cdot 0.9^2 = 2.337 . $$
Here $D(q \,\Vert\, p) = 0.02905$, so $n \ge 81$. No test with $80$ tosses is good enough, however clever it is.

The exact number comes from the program: the best sum of the errors falls to $0.1$ for the first time at $n = 267$. The bound has the right order of size and is too small by a factor of about three.
:::

The same step bounds the dependence of two variables. If $I(X; Y) \le \varepsilon$, then the joint law differs from the law of independent variables by at most $\sqrt{\varepsilon \ln 2/2}$ on each set of pairs. For $\varepsilon = 0.01$ this is $0.059$.

## No inequality in the other direction

Small total variation does not make the divergence small. Let $p$ be the coin with the chance $\varepsilon$, and let $q$ be the coin with the chance $0$. Then $d_{TV}(p, q) = \varepsilon$, but $D(p \,\Vert\, q) = \infty$.

If $q$ has no zeros, the divergence is finite, but it can still be large. For $\varepsilon \in (0, \frac12)$ and $q(1) = 2^{-1/\varepsilon^2}$,
$$ d(\varepsilon \,\Vert\, q(1)) \ge \varepsilon \log \frac1{q(1)} - h(\varepsilon) \ge \frac1\varepsilon - 1 , $$
while the total variation is less than $\varepsilon$. A bound in the other direction needs a lower bound for $q$. @exr:mutu-chi-square proves one: if $q(x) \ge q_0 > 0$ for all $x$, then $D(p \,\Vert\, q) \le \frac2{q_0 \ln 2} d_{TV}(p, q)^2$.

::: check chk:mutu-pinsker
1. Two laws have the divergence $D(p \,\Vert\, q) = 0.001$. An event has the probability $0.3$ under $q$. Which values can its probability under $p$ have, by Pinsker's inequality?
2. For which $a$ does the right side of @eq:mutu-pinsker-two with $b = \frac12$ equal the left side?
3. Why does the lower bound for $n$ in @ex:mutu-coins-count use $D(q \,\Vert\, p)$ and not $D(p \,\Vert\, q)$?
:::
