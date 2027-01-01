---
title: Vaccination and unequal people
---

A vaccine makes some people immune before an infection comes. Which fraction must be immune so that the infection cannot grow? And does it matter which people are immune?

## Vaccination

Let a fraction $p$ of the population be vaccinated before the infection comes. Let the vaccine protect each vaccinated person fully with probability $e$, and not at all otherwise. In the SIR model @eq:sirm-sir the protected people start in the class of the removed people.

::: proposition prop:sirm-vaccination (The coverage that stops the growth) {lean="none: the proof applies part 3 of the final size theorem of this chapter, which has no Lean form here"}
Let $R_0 > 1$, $p \in [0, 1]$ and $e \in (0, 1]$. Let $i_0 > 0$ and $s_0 = 1 - p e - i_0 > 0$.

1. If $p e \ge 1 - 1/R_0$, then $i$ strictly decreases from the start.
2. If $p e < 1 - 1/R_0$ and $i_0 < 1 - p e - 1/R_0$, then $i$ first strictly increases.

So the growth stops for all small starts if and only if $p \ge (1 - 1/R_0)/e$.
:::

::: proof
By part 3 of @thm:sirm-final-size, $i$ strictly decreases if $R_0 s_0 \le 1$, and $i$ first strictly increases if $R_0 s_0 > 1$. In case 1, $R_0 s_0 < R_0 (1 - p e) \le 1$. In case 2, $R_0 s_0 = R_0 (1 - p e - i_0) > 1$.
:::

The number $1 - 1/R_0$ is the **herd immunity threshold** of the SIR model. When this fraction of the population is immune, at random, one infected person infects at most one other person on average. For $R_0 = 2.5$ it is $0.6$. A vaccine of efficacy $0.8$ then needs the coverage $0.75$. A vaccine that lowers the susceptibility of each vaccinated person by the factor $1 - e$ gives the number $R_0 (1 - p e)$ too, and so the same coverage. Britton, Ball and Trapman give both rules [@brittonballtrapman2020].

The proposition assumes that the immune people are chosen at random. An epidemic does not choose at random. An epidemic infects first the people who meet many others, or who catch the infection easily.

## Unequal susceptibility

Let each person have a susceptibility $x \ge 0$. A susceptible person with susceptibility $x$ is infected at the rate $x \lambda(t)$, where the force of infection $\lambda(t) = \beta i(t)$ is the same for all. Let $X$ be the susceptibility of a person chosen at random, with $\mathbb{E} X = 1$, and let all infected people be equally infectious. Put $\Lambda(t) = \int_0^t \lambda$. So in this section $\Lambda$ is the force added up over the time, and not the force itself as in Section 4.3. A person with susceptibility $x$ is still uninfected at time $t$ with probability $e^{-x \Lambda(t)}$. So in a large population, at the start of an epidemic and for $\Lambda \ge 0$,
$$ S(\Lambda) = \mathbb{E} e^{-X \Lambda} , \qquad R(\Lambda) = R_0 \, \mathbb{E}\big[ X e^{-X \Lambda} \big] . $$ {#eq:sirm-heterogeneity}
Here $S$ is the uninfected fraction. An infected person infects at the rate $\beta \, \mathbb{E}[X e^{-X\Lambda}]$ for the mean time $1/\gamma$. So $R(\Lambda)$, with $R_0 = \beta/\gamma$, is the reproduction number once the force $\Lambda$ has acted. For a constant $X = 1$ we get $S = e^{-\Lambda}$ and $R = R_0 S$, as in Section 4.2.

The model is $\Lambda' = \beta i$ and $i' = \beta i \, \mathbb{E}[X e^{-X\Lambda}] - \gamma i$. Then $(S + i)' = -\gamma i = -\Lambda'/R_0$. For $S(0) = 1$ and $i(0) \to 0$, a solution with $i \to 0$ ends at a $\Lambda_\infty$ with $\Lambda_\infty = R_0 (1 - S(\Lambda_\infty))$. If $\mathbb{E} X^2 = \infty$, the right side of the model need not be Lipschitz at $\Lambda = 0$. So we take this equation as the definition of the final size.

::: theorem thm:sirm-heterogeneity (Unequal susceptibility lowers the infected fractions) {lean="none: the proof uses expectations and Jensen's inequality; Mathlib has ConvexOn.map_integral_le, but the theorem is not formalized here"}
Let $X \ge 0$ be a random variable with $\mathbb{E} X = 1$, let $R_0 > 1$, and let $S$ and $R$ be as in @eq:sirm-heterogeneity.

1. For all $\Lambda \ge 0$, $R(\Lambda) \le R_0 S(\Lambda)$. Equality holds only if $\Lambda = 0$ or $X$ is constant.
2. The function $R$ strictly decreases from $R_0$ to $0$, so $R(\Lambda_h) = 1$ for exactly one $\Lambda_h > 0$. The uninfected fraction there is $S_h = S(\Lambda_h) \ge 1/R_0$, with equality if and only if $X$ is constant.
3. The equation $\Lambda = R_0 (1 - S(\Lambda))$ has exactly one root $\Lambda_\infty > 0$. The final size $z_X = 1 - S(\Lambda_\infty)$ satisfies $z_X \le z$, where $z$ is the root of $1 - z = e^{-R_0 z}$ in $(0, 1)$. Equality holds if and only if $X$ is constant.
:::

::: proof
1\. Let $Y$ be a random variable independent of $X$ with the same law, and let $\Lambda > 0$. As $x \mapsto e^{-x\Lambda}$ decreases, the product $(X - Y)(e^{-X\Lambda} - e^{-Y\Lambda})$ is $\le 0$, and it is $< 0$ where $X \ne Y$. Its terms are integrable, since $X e^{-Y\Lambda} \le X$. So
$$ 0 \ge \mathbb{E}\big[ (X - Y)(e^{-X\Lambda} - e^{-Y\Lambda}) \big] = 2 \, \mathbb{E}\big[ X e^{-X\Lambda} \big] - 2 \, \mathbb{E} X \; \mathbb{E} e^{-X\Lambda} , $$
and $\mathbb{E} X = 1$ gives $R(\Lambda) \le R_0 S(\Lambda)$. Equality forces $X = Y$ almost surely. If $X$ is not constant, there is a $c$ with $\mathbb{P}(X < c) > 0$ and $\mathbb{P}(X \ge c) > 0$. Then $\mathbb{P}(X < c \le Y) = \mathbb{P}(X < c) \, \mathbb{P}(Y \ge c) > 0$, so $X = Y$ fails. At $\Lambda = 0$ both sides are $R_0$.

2\. For $\Lambda_1 < \Lambda_2$ we have $X e^{-X\Lambda_1} \ge X e^{-X\Lambda_2}$, strictly where $X > 0$, and $\mathbb{P}(X > 0) > 0$ since $\mathbb{E} X = 1$. So $R$ strictly decreases. The bound $X e^{-X\Lambda} \le X$ and dominated convergence show that $R$ is continuous, with $R(0) = R_0 > 1$ and $R(\Lambda) \to 0$ as $\Lambda \to \infty$. So $\Lambda_h$ exists and is unique. Part 1 gives $1 = R(\Lambda_h) \le R_0 S_h$, with equality only if $X$ is constant. For $X = 1$ we get $S_h = e^{-\Lambda_h} = 1/R_0$.

3\. Put $H(\Lambda) = R_0 (1 - \mathbb{E} e^{-X\Lambda})$. Each function $\Lambda \mapsto 1 - e^{-x\Lambda}$ is concave and increasing, so $H$ is concave, increasing and continuous, with $H(0) = 0$ and $H \le R_0$. As $\Lambda \downarrow 0$, the quotients $(1 - e^{-X\Lambda})/\Lambda$ increase to $X$. By monotone convergence $H(\Lambda)/\Lambda \to R_0 > 1$, so $H(\Lambda) > \Lambda$ for small $\Lambda > 0$. Also $H(\Lambda) < \Lambda$ for $\Lambda > R_0$, so $H$ has a fixed point in $(0, R_0]$. Suppose that $0 < \Lambda_1 < \Lambda_2$ are fixed points. The concave function $g = H - \mathrm{id}$ has $g(0) = g(\Lambda_1) = g(\Lambda_2) = 0$. For $0 < \Lambda < \Lambda_1$, concavity on $[\Lambda, \Lambda_2]$ gives $g(\Lambda) \le 0$, against $g > 0$ near $0$. So $\Lambda_\infty$ is unique, and $g > 0$ on $(0, \Lambda_\infty)$ and $g < 0$ after it.

The same holds for $H_1(\Lambda) = R_0 (1 - e^{-\Lambda})$, the case $X = 1$. Its root is $\Lambda_1 = R_0 z$, since $1 - e^{-R_0 z} = z$. Jensen's inequality for the convex function $x \mapsto e^{-x\Lambda}$ gives $\mathbb{E} e^{-X\Lambda} \ge e^{-\Lambda}$, so $H \le H_1$. The inequality is strict for $\Lambda > 0$ if $X$ is not constant, since the function is strictly convex. Then $\Lambda_\infty = H(\Lambda_\infty) \le H_1(\Lambda_\infty)$, so $\Lambda_\infty \le \Lambda_1$, strictly if $X$ is not constant. Finally $z_X = 1 - S(\Lambda_\infty) = \Lambda_\infty / R_0$ and $z = \Lambda_1 / R_0$.
:::

So unequal susceptibility lowers both the point where the epidemic stops growing and its final size. The reason is part 1: the epidemic removes first the people with a large $X$, and the mean susceptibility of the rest falls faster than $S$.

::: corollary cor:sirm-gamma (A gamma law of susceptibility) {lean="none: depends on the theorem above, which is not formalized here"}
Let $X$ have the gamma law with mean $1$ and variance $v > 0$, and let $R_0 > 1$. Then $R = R_0 S^{1 + v}$. The epidemic stops growing when the fraction $1 - R_0^{-1/(1 + v)}$ is infected. The final size $z$ is the root in $(0, 1)$ of $(1 - z)^v (1 + v R_0 z) = 1$.
:::

::: proof
The law has the shape $k = 1/v$, the scale $v$ and the density $x^{k - 1} e^{-x/v} / (\Gamma(k) v^k)$. So
$$ S(\Lambda) = \int_0^\infty e^{-x\Lambda} \frac{x^{k - 1} e^{-x/v}}{\Gamma(k) v^k} \, dx = (1 + v\Lambda)^{-1/v} , $$
by the substitution $y = x (1 + v\Lambda)/v$. In the same way, with $x^k$ in the place of $x^{k - 1}$, $\mathbb{E}[X e^{-X\Lambda}] = (1 + v\Lambda)^{-1/v - 1} = S^{1 + v}$. So $R = R_0 S^{1 + v}$, and $R = 1$ when $S = R_0^{-1/(1 + v)}$. For the final size, $\Lambda_\infty = R_0 z$ and $1 - z = (1 + v R_0 z)^{-1/v}$, which is the equation of the corollary. By part 3 of @thm:sirm-heterogeneity it has one root in $(0, 1)$.
:::

The corollary is the formula of Gomes and others for the herd immunity threshold, with $v$ the square of their coefficient of variation [@gomes2022, equations (13) and (14)]. Their equation (28) is the final size. For $R_0 = 2.5$:

| $v$ | $0$ | $0.5$ | $1$ | $2$ |
| --- | --- | --- | --- | --- |
| growth stops at | $0.6$ | $0.4571$ | $0.3675$ | $0.2632$ |
| final size | $0.8926$ | $0.7247$ | $0.6$ | $0.4417$ |

For $v = 1$ the final size is $1 - 1/R_0$ for every $R_0 > 1$, since $(1 - z)(1 + R_0 z) = 1$ gives $z = 1 - 1/R_0$. @fig:sirm-gamma shows the point where the growth stops against $R_0$.

::: figure fig:sirm-gamma {fig=c23-sirm-gamma width=0.7}
The infected fraction $1 - R_0^{-1/(1 + v)}$ at which an epidemic stops growing, for a gamma law of susceptibility with mean $1$ and variance $v$. The dashed curve $v = 0$ is the threshold $1 - 1/R_0$ for equal people.
:::

## Two studies of COVID-19

On 23 June 2020, Britton, Ball and Trapman published online a model with age groups and three levels of social activity [@brittonballtrapman2020]. In each age group, half of the people have normal activity, a quarter have half of it and a quarter have twice as much. People mix in proportion to their activity, as in @ex:sirm-two-groups. Preventive measures multiply all contact rates by a factor $\alpha < 1$ from the start, and they end when the first epidemic is over. Take the smallest $\alpha$ after which no second epidemic can start. The fraction that the first epidemic infects is then the disease-induced herd immunity level $h_D$. The authors note that $h_D$ depends only on the next-generation matrix, and not on the laws of the latent and infectious times. For the SIR model in groups this is @cor:sirm-final-groups. Their Table 1 gives these percentages:

| population | $R_0 = 2$ | $R_0 = 2.5$ | $R_0 = 3$ |
| --- | --- | --- | --- |
| equal people, $1 - 1/R_0$ | $50$ | $60$ | $66.7$ |
| age groups | $46.0$ | $55.8$ | $62.5$ |
| activity levels | $37.7$ | $46.3$ | $52.5$ |
| age and activity | $34.6$ | $43.0$ | $49.1$ |

The row of activity levels is a computation with one equation, as in @ex:sirm-two-groups, and @exr:sirm-bbt asks for it with two groups. The function `ActivityHerd` of the examples gives $37.67$, $46.33$ and $52.48$. The authors write that their numbers are "an illustration of how population heterogeneity affects herd immunity rather than an exact value or even a best estimate" [@brittonballtrapman2020].

In 2022, Gomes and others fitted models with gamma laws of susceptibility or of exposure to the epidemics of COVID-19 in England and Scotland [@gomes2022]. They assumed an infection fatality ratio of $0.9$ percent. For the virus of early 2020 they estimated the herd immunity threshold at $25$ to $27$ percent in England, with $R_0$ around $2.7$. For Scotland they estimated $26$ to $29$ percent, with $R_0$ around $2.9$. These numbers depend on the model, on the fatality ratio and on the data. For later variants, which spread more easily, the authors expect higher thresholds [@gomes2022].

::: pitfall pit:sirm-herd-goal (The threshold is not the end)
The point where the growth stops is not the final size. After it, the infected people still infect others, and the epidemic overshoots, as in Section 4.2. Without measures, the gamma law with $v = 1$ and $R_0 = 2.5$ stops the growth at $0.3675$, but it ends at $0.6$. A threshold of this kind also assumes that immunity lasts and that the people do not change their behaviour.
:::

::: check chk:sirm-heterogeneity
1. Find the coverage that stops the growth for $R_0 = 3$ and a vaccine of efficacy $0.9$.
2. Let $X$ take the values $0$ and $2$ with probability $1/2$ each, and let $R_0 = 2.5$. Find $S(\Lambda)$, $R(\Lambda)$ and the fraction infected when the growth stops.
3. Why does part 1 of the proof need an independent copy $Y$ of $X$, and not $X$ itself?
:::
