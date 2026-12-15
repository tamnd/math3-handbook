---
title: Growth and decay
---

The equation $y' = ky$, for a real constant $k$, says that a quantity changes at a rate proportional to its size. Chapter 16 showed that $\exp$ solves it for $k = 1$. Here we find all its solutions.

::: theorem thm:exp-ode-unique (The solutions of y' = ky)
Let $k$ be real and let $I$ be an interval. The solutions of $y' = ky$ on $I$ are exactly the functions $y(x) = Ce^{kx}$ with a real constant $C$. For $x_0 \in I$ and real $y_0$, the initial value problem $y' = ky$, $y(x_0) = y_0$ has exactly one solution on $I$,
$$ y(x) = y_0\, e^{k(x - x_0)} . $$ {#eq:ode-exp-solution}
:::

::: proof
By the chain rule and @thm:exp-derivative, $(Ce^{kx})' = kCe^{kx}$, so each $Ce^{kx}$ is a solution. Now let $y$ be any solution on $I$, and let $g(x) = y(x) e^{-kx}$. By the product rule,
$$ g'(x) = y'(x) e^{-kx} - k y(x) e^{-kx} = \big(y'(x) - k y(x)\big) e^{-kx} = 0 . $$
By @prop:zero-derivative-constant, $g$ has a constant value $C$ on $I$, so $y(x) = Ce^{kx}$. The initial condition $Ce^{kx_0} = y_0$ fixes $C = y_0 e^{-kx_0}$, and this gives @eq:ode-exp-solution.
:::

::: lean thm:exp-ode-unique
:::

For $k = 1$ and $y(0) = 1$ the theorem says that $\exp$ is the only function with $\exp' = \exp$ and $\exp 0 = 1$. This was @exr:elem-exp-unique. The trick of the proof, to multiply by $e^{-kx}$ and to show that the product is constant, will return as the integrating factor of @sec:ode-linear. @fig:ode-exponential-family shows the solutions for $k = \tfrac12$.

::: figure fig:ode-exponential-family {fig=n1-exponential-family width=0.8}
The solutions $y = Ce^{x/2}$ of $y' = \tfrac12 y$ for $C = -2, -1, -\tfrac12, 0, \tfrac12, 1, 2$. No two of them meet, and $y = 0$ is the only one that does not go to $\pm\infty$. On the solution with $C = 1$ the marked points are $(0, 1)$, $(T, 2)$ and $(2T, 4)$, with the doubling time $T = 2 \ln 2 = 1.386$.
:::

Through each point of the plane passes exactly one of these solutions, so they fill the plane without crossing.

## Growth and decay

In models the variable is often the time $t$. Let $y(t)$ be a population with a constant birth rate and a constant death rate per individual. Or let it be a sum of money with interest added at each moment, or the number of atoms of a radioactive substance that have not yet decayed. In each case $y'(t) = ky(t)$, and by @thm:exp-ode-unique $y(t) = y(0) e^{kt}$.

For $k > 0$ the quantity grows. In each time $T = (\ln 2)/k$ it doubles, since $y(t + T) = y(t) e^{kT} = 2y(t)$. For $k < 0$ it decays, and in each time $T_{1/2} = (\ln 2)/|k|$ it falls to one half. This time is the half-life. The half-life does not depend on how much of the substance there is at the start: a gram of a substance and a kilogram of it lose half of their atoms in the same time.

::: example ex:ode-carbon (Carbon dating)
The half-life of carbon-14 is about 5730 years, so $k = -(\ln 2)/5730 = -1.2097 \times 10^{-4}$ per year. A living tree takes in carbon-14 from the air, and after it dies, its carbon-14 decays. A piece of old wood has 30% of the carbon-14 of new wood. Then $e^{kt} = 0.3$, so
$$ t = \frac{\ln 0.3}{k} = 5730\, \frac{\ln(1/0.3)}{\ln 2} = 9953 \text{ years} . $$
The model has hidden assumptions, for example that the air always had the same amount of carbon-14. They limit the accuracy, and not the mathematics.
:::

::: example ex:ode-interest (Interest)
A bank pays 5% interest per year. If it adds the interest once a year, 1 euro grows in 10 years to $1.05^{10} = 1.62889$. If it adds $0.05/12$ every month, the result is $(1 + 0.05/12)^{120} = 1.64701$. If it adds the interest at each moment, the sum satisfies $y' = 0.05\,y$, and it grows to $e^{0.5} = 1.64872$. The three numbers approach each other because $(1 + x/n)^n \to e^x$ (@prop:elem-exp-limit). In @sec:ode-euler we will see that the monthly sum is exactly what Euler's method gives for $y' = 0.05\,y$ with the step of one month.
:::

::: check chk:ode-exponential
1. A substance decays with $k = -0.1$ per day. Find its half-life.
2. Solve $y' = -3y$, $y(1) = 2$.
3. A population doubles every 20 years. How long does it take to grow by a factor of 10?
:::
