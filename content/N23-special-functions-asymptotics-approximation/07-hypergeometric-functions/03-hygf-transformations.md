---
title: Transformations
---

## Vandermonde's sum

If $a = -n$ is an integer $\le 0$, then the series is a finite sum, and it makes sense at $z = 1$ for each $b$. Here $c$ must only avoid the numbers that make a denominator 0.

::: corollary cor:hygf-vandermonde (Vandermonde's sum) {lean="none: Mathlib has the identity for natural numbers as Nat.add_choose_eq; the form with parameters is new"}
Let $n \ge 0$ be an integer, $b \in \mathbb{C}$, and $c \in \mathbb{C} \setminus \{0, -1, \dots, -(n - 1)\}$. Then
$$ F(-n, b; c; 1) = \sum_{k=0}^{n} \frac{(-n)_k (b)_k}{(c)_k \, k!} = \frac{(c - b)_n}{(c)_n} . $$ {#eq:hygf-vandermonde}
:::

::: proof
For $\operatorname{Re} c > |\operatorname{Re} b|$, @thm:hygf-gauss gives the value $\frac{\Gamma(c) \, \Gamma(c + n - b)}{\Gamma(c + n) \, \Gamma(c - b)} = \frac{(c - b)_n}{(c)_n}$. For fixed $b$ both sides of @eq:hygf-vandermonde are rational functions of $c$, and their only possible poles are $0, -1, \dots, -(n - 1)$. Two rational functions that agree on a half-plane are equal.
:::

The corollary evaluates many sums of binomial coefficients. The method has three steps. Write the sum as $\sum_k t_k$ and compute $t_0$. Compute $\frac{t_{k+1}}{t_k}$ and factor its numerator and denominator into factors $k + {}$constant. Then read off the parameters. The factor $k + 1$ must be in the denominator; if it is absent, multiply above and below by it.

::: example ex:hygf-squares (The sum of the squares of binomial coefficients)
Let $t_k = \binom nk^2$. Then $t_0 = 1$ and
$$ \frac{t_{k+1}}{t_k} = \bigg( \frac{n - k}{k + 1} \bigg)^2 = \frac{(k - n)(k - n)}{(k + 1)(k + 1)} . $$
So the sum is $F(-n, -n; 1; 1)$, and Vandermonde's sum gives
$$ \sum_{k=0}^{n} \binom nk^2 = \frac{(n + 1)_n}{(1)_n} = \frac{(2n)!}{(n!)^2} = \binom{2n}{n} . $$
For $n = 3$ this is $1 + 9 + 9 + 1 = 20$.
:::

## Two transformations

The substitution $t \to 1 - t$ in Euler's integral does not change its form. It changes the variable $z$.

::: theorem thm:hygf-pfaff-euler (The transformations of Pfaff and Euler) {lean="none: Mathlib has no transformation of the hypergeometric function"}
Let $a, b \in \mathbb{C}$, $c \in \mathbb{C} \setminus \{0, -1, -2, \dots\}$ and $z \in \mathbb{C} \setminus [1, \infty)$. Then $\frac{z}{z - 1}$ is not in $[1, \infty)$, and
$$ F(a, b; c; z) = (1 - z)^{-a} \, F \Big( a, c - b; c; \frac{z}{z - 1} \Big) , $$ {#eq:hygf-pfaff}
$$ F(a, b; c; z) = (1 - z)^{c - a - b} \, F(c - a, c - b; c; z) . $$ {#eq:hygf-euler}
:::

::: proof
*The new variable.* Let $w = \frac{z}{z - 1}$. Then $1 - w = \frac{1}{1 - z}$. The number $1 - z$ lies in the slit plane, so $1 - w$ lies there too, and $w \notin [1, \infty)$. The same formula leads back, since $\frac{w}{w - 1} = z$.

*Pfaff's transformation for $\operatorname{Re} c > \operatorname{Re} b > 0$.* We replace $t$ by $1 - t$ in @eq:hygf-euler-integral:
$$ F(a, b; c; z) = \frac{\Gamma(c)}{\Gamma(b) \, \Gamma(c - b)} \int_0^1 t^{c-b-1} (1 - t)^{b-1} (1 - z + zt)^{-a} \, dt . $$
Now $1 - z + zt = (1 - z)(1 - wt)$. For the logarithms we have $\operatorname{Log}(1 - z + zt) = \operatorname{Log}(1 - z) + \operatorname{Log}(1 - wt)$. Indeed, both sides are continuous in $t \in [0, 1]$, their difference is a multiple of $2 \pi i$, and it is 0 at $t = 0$. So $(1 - z + zt)^{-a} = (1 - z)^{-a} (1 - wt)^{-a}$. The integral that remains is Euler's integral for $F(a, c - b; c; w)$.

*All parameters.* We fix $z$ and $a$. For fixed $c$ with $\operatorname{Re} c > 0$, both sides of @eq:hygf-pfaff are holomorphic in $b \in \mathbb{C}$ by @thm:hygf-continuation. They agree for $0 < \operatorname{Re} b < \operatorname{Re} c$, so they agree for all $b$. For fixed $b$ both sides are holomorphic in $c \in \mathbb{C} \setminus \{0, -1, -2, \dots\}$, and they agree for $\operatorname{Re} c > 0$. So they agree for all $c$.

*Euler's transformation.* We use @eq:hygf-pfaff again for $F(c - b, a; c; w)$. Since $\frac{w}{w - 1} = z$ and $1 - w = (1 - z)^{-1}$,
$$ F(a, c - b; c; w) = (1 - w)^{-(c - b)} F(c - b, c - a; c; z) = (1 - z)^{c - b} F(c - a, c - b; c; z) . $$
Together with the factor $(1 - z)^{-a}$ this is @eq:hygf-euler.
:::

The condition $|\frac{z}{z - 1}| < 1$ says that $z$ is closer to 0 than to 1, so $\operatorname{Re} z < \frac12$. In this half-plane, Pfaff's transformation computes $F$ by a convergent series.

::: example ex:hygf-far-left (A value far to the left)
Let $z = -9$. Then $\frac{z}{z - 1} = 0.9$, and @eq:hygf-pfaff with $a = b = 1$, $c = 2$ gives
$$ F(1, 1; 2; -9) = \frac{1}{10} \, F(1, 1; 2; 0.9) = \frac{1}{10} \sum_{n=0}^{\infty} \frac{0.9^n}{n + 1} . $$
The series converges, but slowly: 150 terms give an error below $10^{-9}$ in the final value. The exact value is $\frac{\ln 10}{9} = 0.2558427881$. With $u = \frac{1}{1 - z} = 0.1$ we can write the same function as
$$ F(1, 1; 2; z) = -\frac{\operatorname{Log}(1 - z)}{z} = \frac{u \ln u}{u - 1} = -u \ln u \, (1 + u + u^2 + \cdots) . $$
Here nine terms are enough. This series contains a logarithm. @sec:hygf-connection explains where it comes from.
:::

::: example ex:hygf-closed-form (A closed form)
If $c - a$ is an integer $\le 0$, the right side of @eq:hygf-euler is a power times a polynomial. For $a = 2$, $b = 3$, $c = 1$ it gives
$$ \sum_{n=0}^{\infty} \frac{(n + 1)^2 (n + 2)}{2} \, z^n = F(2, 3; 1; z) = (1 - z)^{-4} F(-1, -2; 1; z) = \frac{1 + 2z}{(1 - z)^4} . $$
:::

Euler's transformation also describes the growth at 1 if Gauss's theorem does not apply. Let $\operatorname{Re}(c - a - b) < 0$. Then $c - (c - a) - (c - b)$ has a positive real part, and @thm:hygf-gauss applies to the function on the right of @eq:hygf-euler:
$$ \lim_{z \to 1} \, (1 - z)^{a + b - c} F(a, b; c; z) = F(c - a, c - b; c; 1) = \frac{\Gamma(c) \, \Gamma(a + b - c)}{\Gamma(a) \, \Gamma(b)} , $$ {#eq:hygf-growth-one}
where $z$ stays in the disc $|z| < 1$. The case $\operatorname{Re}(c - a - b) = 0$ is on the border. For $c = a + b$ the growth is logarithmic, as @fig:hygf-members shows for $K$.

::: check chk:hygf-transformations
1. Find $\sum_k \binom{10}{k} \binom 5k$ with the three steps.
2. Which power of $1 - x$ describes the growth of $F(1, 1; \frac12; x)$ as $x \to 1^-$, and with which factor?
3. Use Pfaff's transformation at $z = -1$ to get a series for $\ln 2$ with terms $\frac{1}{(n + 1) \, 2^{n+1}}$.
:::
