---
title: Growth laws
---

Malthus wrote that "Population, when unchecked, increases in a geometrical ratio" [@malthus1798, Chapter 1]. A colony of 50 animals that grows by 10 percent a year has $50 \cdot 1.1^{100} \approx 690{,}000$ animals after a century. No island has room for that. Something must slow the growth, and the simplest place to put the brake is the growth per head.

## The per capita growth rate

::: definition def:popu-growth-rate (Per capita growth rate) {lean="none: a definition of a model, with no statement to check"}
Let $x(t) > 0$ be the size of a population, which changes by births and deaths only. Its **per capita growth rate** is $x'/x$, the rate of growth per individual. The population follows a growth law $g$ if
$$ x' = x \, g(x) , $$ {#eq:popu-growth-law}
so that the per capita growth rate depends only on the size.
:::

Exponential growth is the law $g(x) = r$. The logistic equation @eq:popu-logistic is the law $g(x) = r(1 - x/K)$, which falls in a straight line. Verhulst proposed it in 1838, as the law $p' = mp - np^2$, and fitted it to the counts of France, Belgium, the county of Essex and Russia [@verhulst1838]. A **carrying capacity** of the law $g$ is a size $K > 0$ with $g(K) = 0$, such that $g > 0$ on some interval $(K - \varepsilon, K)$ and $g < 0$ on some interval $(K, K + \varepsilon)$. Below it the population grows, and above it the population shrinks.

::: theorem thm:popu-carrying-capacity (A falling growth rate gives a stable size) {lean="none: Mathlib has the tools (monotoneOn_of_deriv_nonneg and the existence of solutions), but no phase line of an autonomous equation"}
Let $g$ be of class $C^1$ on an open interval that contains $[0, \infty)$, strictly decreasing on $[0, \infty)$, with $g(0) > 0$ and $g(K) = 0$ for some $K > 0$. Then each solution of @eq:popu-growth-law with $x(0) > 0$ exists for all $t \ge 0$, it is monotone, and $x(t) \to K$ as $t \to \infty$.
:::

::: proof
Put $f(x) = x g(x)$. It is of class $C^1$, and its zeros in $[0, \infty)$ are $0$ and $K$, since $g$ has only the zero $K$. Also $f > 0$ on $(0, K)$ and $f < 0$ on $(K, \infty)$. Let $x_0 = x(0)$, and apply @thm:foe-phase-line.

If $x_0 = K$, part 1 gives the constant $K$. If $0 < x_0 < K$, part 3 with the equilibria $0$ and $K$ gives a solution on all of $\mathbb{R}$ that increases to $K$.

Let $x_0 > K$. By part 2, $f(x(t)) < 0$ for all $t$, so $x(t) > K$, and $x$ decreases. For $t \ge 0$ the point $x(t)$ lies in the compact interval $[K, x_0]$, so the solution exists for all $t \ge 0$ by @thm:exu-blowup. It decreases and is bounded below by $K$, so it has a limit $L \ge K$. If $L > K$, then $x(t) \in [L, x_0]$ for $t \ge 0$, so $x'(t) \le -\delta$ with $\delta = \min_{[L, x_0]} (-f) > 0$. Then $x(t) \le x_0 - \delta t$, which is negative for large $t$. This is false, so $L = K$.
:::

For the logistic law the solution @eq:popu-logistic-solution with $0 < x(0) < K/2$ is steepest when it passes $K/2$. Its slope is $f(x(t))$ with $f(x) = rx(1 - x/K)$, and this parabola has its largest value $rK/4$ at $x = K/2$. The time of this passage is $t^* = (\ln c)/r$, since there $c e^{-rt} = 1$. For the census curve of @ex:popu-census, $c = 197.27/3.929 - 1 = 49.21$, so $t^* = 124.3$ years after 1790, which is 1914.3.

## Allee effects

Some animals need company. Few animals find few mates, and a small herd does not defend itself well. Then the per capita growth rate rises with the size at first, and it can be negative for small sizes.

::: definition def:popu-allee (Allee effect) {lean="none: a definition of a model, with no statement to check"}
A growth law $g$ has an **Allee effect** if $g$ is strictly increasing on some interval $[0, a]$ with $a > 0$. It has a strong Allee effect if there is a threshold $0 < A < K$ such that
$$ g < 0 \text{ on } [0, A) , \qquad g > 0 \text{ on } (A, K) , \qquad g < 0 \text{ on } (K, \infty) . $$ {#eq:popu-allee-signs}
:::

::: proposition prop:popu-allee (A threshold for survival) {lean="none: as for the carrying capacity theorem, Mathlib has no phase line of an autonomous equation"}
Let $g$ be of class $C^1$ on an open interval that contains $[0, \infty)$, and let it have the signs @eq:popu-allee-signs. Let $x$ solve @eq:popu-growth-law with $x(0) = x_0 > 0$. Then $x$ exists for all $t \ge 0$, and

1. if $x_0 < A$, then $x$ decreases to $0$;
2. if $x_0 = A$, then $x$ is the constant $A$;
3. if $x_0 > A$, then $x(t) \to K$, and $x$ is monotone.
:::

::: proof
Put $f(x) = x g(x)$. Its zeros in $[0, \infty)$ are $0$, $A$ and $K$, with $f < 0$ on $(0, A)$, $f > 0$ on $(A, K)$ and $f < 0$ on $(K, \infty)$. For $0 < x_0 < A$, part 3 of @thm:foe-phase-line with $f < 0$ on $(0, A)$ gives a solution on $\mathbb{R}$ that decreases to $0$. For $x_0 = A$ or $x_0 = K$, part 1 gives a constant. For $A < x_0 < K$, part 3 gives a solution that increases to $K$. For $x_0 > K$, the last paragraph of the proof of @thm:popu-carrying-capacity applies word for word, since it uses only $f < 0$ on $(K, \infty)$.
:::

::: example ex:popu-allee (A threshold of 100)
Take $g(x) = (1 - x/1000)(x/100 - 1)$ per year, so that $A = 100$ and $K = 1000$. The per capita rate is $-1$ at $x = 0$, rises to its largest value $2.025$ at $x = 550$, and falls to $0$ at $1000$. A colony of 80 animals has 61.2 after one year, 37.9 after two and 3.1 after five. A colony of 120 has 165.3 after one year, 537.3 after two, and 1000.0 to one decimal after five. Twenty animals more or less decide the fate of the colony.
:::

::: pitfall pit:popu-not-decreasing (Below the capacity is not enough)
In @thm:popu-carrying-capacity the hypothesis that $g$ decreases cannot be dropped. The law of @ex:popu-allee has $g(1000) = 0$ and $g < 0$ above $1000$, and $1000$ is a carrying capacity. Yet the colony of 80 starts below it and dies out. The theorem fails because $g(0) < 0$ and $g$ increases on $[0, 550]$.
:::

## A law without a value at zero

::: example ex:popu-gompertz (The Gompertz law)
The Gompertz law is $g(x) = r \ln(K/x)$. It is strictly decreasing with $g(K) = 0$, but it is not defined at $0$, and $g(x) \to \infty$ as $x \to 0$. So @thm:popu-carrying-capacity does not apply as stated, and we solve the equation directly. Put $u = \ln(x/K)$. Then
$$ u' = \frac{x'}{x} = r \ln \frac{K}{x} = -r u , \qquad \text{so} \qquad x(t) = K \exp \big( \ln(x_0/K) \, e^{-rt} \big) . $$
Every solution with $x_0 > 0$ tends to $K$. With $K = 100$, $r = 0.5$ and $x_0 = 1$, the Gompertz population is 18.38 at $t = 2$, 68.52 at $t = 5$ and 96.94 at $t = 10$. The logistic population with the same $K$, $r$ and $x_0$ is 2.67, 10.96 and 59.99. The Gompertz law grows much faster at first, because its per capita rate is unbounded near $0$.
:::

::: check chk:popu-growth-laws
1. Find the carrying capacities of the law $g(x) = 2 - x$ and of the law $g(x) = (x - 1)(3 - x)$.
2. For the law of @ex:popu-allee, what happens to a colony of exactly 100 animals, and to a colony of 2000?
3. Show that the hypothesis $g(0) > 0$ of @thm:popu-carrying-capacity follows from the other hypotheses.
:::
