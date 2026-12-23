---
title: A population with ages
---

Let $u(a, t)$ be the density of a population by age: $\int_{a_1}^{a_2} u(a, t) \, da$ is the number of individuals with ages between $a_1$ and $a_2$ at the time $t$. After one year everyone who lives is one year older. So the density is carried along the age axis with the speed $1$. If individuals of age $a$ die at the rate $\mu(a)$, then
$$ u_t + u_a = -\mu(a) u , \qquad a > 0 , \; t > 0 . $$ {#eq:pfo-age}
At the time $0$ the density $u(a, 0) = g(a)$ is known. There is a second boundary, at the age $a = 0$. Individuals enter there by birth, and the number of births depends on the population itself:
$$ u(0, t) = \int_0^\infty \beta(a) u(a, t) \, da , $$ {#eq:pfo-births}
where $\beta(a)$ is the rate at which an individual of age $a$ gives birth.

The characteristics are the lines $a - t = \text{const}$, the life lines of individuals. @fig:pfo-ages shows that they start on two different axes. A line above the diagonal belongs to someone born after the time $0$, and one below it to someone who lived at the time $0$. Along each line $z' = -\mu(a)z$. Let
$$ S(a) = \exp \Big( -\int_0^a \mu(s) \, ds \Big) , $$
the part of the newborn that reaches the age $a$.

::: figure fig:pfo-ages {fig=n9-pfo-ages width=0.7}
Life lines in the $(a, t)$ plane. Below the diagonal $a = t$ they start from the initial population at $t = 0$. Above it they start from births at $a = 0$. Each line is the set of individuals with one time of birth $t - a$.
:::

::: proposition prop:pfo-population (Age and growth) {lean="none: Mathlib has no solution of the age-structured population model with the renewal equation"}
Let $\mu, \beta \colon [0, \infty) \to [0, \infty)$, with $\mu$ continuous. Let $\beta$ be bounded and piecewise continuous, zero outside some $[0, A]$, with $\int \beta > 0$.

1. Let $u$ be a $C^1$ solution of @eq:pfo-age on $[0, \infty) \times [0, \infty)$ with $u(a, 0) = g(a)$, and let $B(t) = u(0, t)$. Then
$$ u(a, t) = \begin{cases} g(a - t) \, \dfrac{S(a)}{S(a - t)} & \text{if } a \ge t , \\ B(t - a) \, S(a) & \text{if } a < t . \end{cases} $$ {#eq:pfo-age-solution}
2. Let $r \in \mathbb{R}$, and let $w \in C^1([0, \infty))$ with $w(0) = 1$. The function $e^{rt}w(a)$ satisfies @eq:pfo-age and @eq:pfo-births if and only if $w(a) = e^{-ra}S(a)$ and
$$ \int_0^\infty e^{-ra} \beta(a) S(a) \, da = 1 . $$ {#eq:pfo-lotka}
3. The equation @eq:pfo-lotka has exactly one real root $r_0$. It is positive, zero or negative together with $R_0 - 1$, where $R_0 = \int_0^\infty \beta(a) S(a) \, da$.
4. Let $w_0(a) = e^{-r_0 a} S(a)$. If $u$ is as in part 1 and satisfies @eq:pfo-births, and if $c_1 w_0 \le g \le c_2 w_0$ with constants $0 \le c_1 \le c_2$, then $c_1 e^{r_0 t}w_0(a) \le u(a, t) \le c_2 e^{r_0 t}w_0(a)$ for all $a, t \ge 0$.
:::

::: proof
Part 1. Along a life line the function $z(s) = u(a_0 + s, t_0 + s)$ satisfies $z' = -\mu(a_0 + s)z$, so $z(s) = z(0) \frac{S(a_0 + s)}{S(a_0)}$. For $a \ge t$ take $(a_0, t_0) = (a - t, 0)$ and $s = t$. For $a < t$ take $(a_0, t_0) = (0, t - a)$ and $s = a$, and use $S(0) = 1$.

Part 2. For $u = e^{rt} w(a)$ the equation @eq:pfo-age is $w' = -(r + \mu(a))w$. With $w(0) = 1$ its solution is $w = e^{-ra}S(a)$. Then @eq:pfo-births divided by $e^{rt}$ is @eq:pfo-lotka.

Parts 3 and 4 are @exr:pfo-population.
:::

The number $R_0$ is the mean number of births to one newborn over its life. Part 4 says that the population grows like $e^{r_0 t}$ when it starts between two positive multiples of $w_0$. So the growth rate comes from the one equation @eq:pfo-lotka for one number, and we do not have to solve @eq:pfo-age.

::: example ex:pfo-constant-death (A constant death rate)
Let $\mu > 0$ be constant, so $S(a) = e^{-\mu a}$. First let $\beta = \beta_0$ be constant at all ages. This $\beta$ is not zero for large ages, but the integral in @eq:pfo-lotka converges for $r > -\mu$, and the equation reads $\frac{\beta_0}{r + \mu} = 1$. So $r_0 = \beta_0 - \mu$, births minus deaths.

Now let births occur only between the ages $15$ and $45$, with $\beta = 0.1$ per year there, and let $\mu = 0.01$ per year. Then
$$ R_0 = 0.1 \, \frac{e^{-0.15} - e^{-0.45}}{0.01} = 2.2308 . $$
More than two births follow one birth, but only after about $30$ years. With $\sigma = r + 0.01$ the equation @eq:pfo-lotka is $0.1 (e^{-15\sigma} - e^{-45\sigma}) = \sigma$. Its positive root is $\sigma = 0.03845$, so $r_0 = 0.0284$. The population grows by the factor $e^{r_0} = 1.0289$ in a year, and it doubles in $\frac{\log 2}{r_0} = 24.4$ years.
:::

The two formulas in @eq:pfo-age-solution must fit together on the diagonal $a = t$. A $C^1$ solution has $g(0) = B(0)$, so $g(0) = \int \beta g$. It also needs $g'(0) + \mu(0)g(0) = \int \beta(a) \big( g'(a) + \mu(a)g(a) \big) \, da$, which comes from @eq:pfo-age at $(0, 0)$ and the derivative of @eq:pfo-births at $t = 0$. If the initial population does not satisfy the first condition, then $u$ jumps across the diagonal, and the jump travels up the life line of the first newborn. The next section says in what sense such a function is still a solution, for the equation $u_t + b \cdot \nabla u = 0$ on the whole space.

::: check chk:pfo-population
1. Let $\mu = 0$ and let no one be born after $t = 0$. What is $u(a, t)$?
2. Let $\mu$ be constant and $\beta = \beta_0$ at all ages, and let the total $P(t) = \int_0^\infty u \, da$ be finite. Integrate @eq:pfo-age over $a$, for a solution with $u \to 0$ as $a \to \infty$ and with integrals that may be differentiated, and find $P(t)$.
3. The birth rate $\beta$ is doubled at all ages. Does $r_0$ double?
:::
