---
title: Exercises
---

::: exercise exr:epst-nobody {level=1}
Let $R_0 = 2$ and $E I = 1$. Compute the probability $P_0$ that nobody of the $n$ susceptible persons is infected, for $m = 1$ and $m = 2$. Do this for three laws of $I$: the exponential law, the constant time 1, and the gamma law of shape 2 with $\varphi(\theta) = (1 + \theta/2)^{-2}$. Why does $P_0$ not depend on $n$?
:::

::: exercise exr:epst-q-three {level=1}
Let $R_0 = 3$ and $m = 1$. Find the probability $q$ of a small outbreak of @thm:epst-threshold for the exponential law and for a constant infectious time. For the exponential law, solve the quadratic equation by hand. For the constant law, use the iteration $s \mapsto e^{-3(1 - s)}$ from $s = 0$.
:::

::: exercise exr:epst-sellke-rule {level=1}
Let $n = 5$, $m = 1$ and $\lambda = 2$. The ordered thresholds are $0.3$, $0.5$, $0.8$, $1.6$ and $2.5$. The infectious times, in the order of infection and with the first person first, are $1.0$, $0.5$, $0.75$, $2.0$, $0.25$ and $1.0$.

1. Use @cor:epst-final-index to find $T$. Which thresholds belong to the persons who escape?
2. Change the fourth infectious time from $2.0$ to $0.5$, and find $T$ again.
:::

::: exercise exr:epst-seir-rates {level=1}
In the SEIR chain an infected person is first latent and then infectious. The state is $(S, E, I)$. A contact infects at the rate $\lambda S I/n$ and moves a person from $S$ to $E$. A latent person becomes infectious at the rate $\alpha$, and an infectious person is removed at the rate $\gamma$. Write this chain as a density-dependent chain (@def:epst-density-dependent): give $d$, $L$, $E_n$, the rates $\beta_\ell$ and the drift $b$. Does part 2 of @thm:epst-kurtz apply?
:::

::: exercise exr:epst-p0-p1 {level=1}
Let $\varphi_0 = \varphi(\lambda)$ and $\varphi_1 = \varphi(\lambda (n - 1)/n)$.

1. Use the rows $\ell = 0$ and $\ell = 1$ of @eq:epst-final-law to show that $P_0 = \varphi_0^m$ and $P_1 = n \varphi_1 (\varphi_1^m - \varphi_0^m)$.
2. Check the value $P_1 = 1/6$ of @ex:epst-household.
3. Let $m = 1$ and $n \to \infty$. Show that $P_1 \to -\lambda \varphi(\lambda) \varphi'(\lambda)$, and that this is $P(\xi = 0) P(\xi = 1)$ for the offspring law of @sec:epst-threshold. Why do you expect this product?
:::

::: exercise exr:epst-household-list {level=2}
Take the household of @ex:epst-household with the exponential law of mean 1 and $\lambda = 2$. Use the Markov chain of $(S, I)$ at the end of @sec:epst-sellke, with the rates $\lambda s k/n$ of an infection and $k$ of a removal. List all paths from $(2, 1)$ to a state with $I = 0$, with their probabilities. Find $P_0$, $P_1$ and $P_2$ without @thm:epst-final-law.
:::

::: exercise exr:epst-reed-frost {level=2}
Let the infectious time be the constant $c > 0$. In @def:epst-standard, draw an arrow from $j$ to $i$ if $w(j, i) < \infty$, that is if $E_{j,i} < c$.

1. Show that a person $i \le n$ is infected if and only if a path of arrows leads to it from one of the $m$ first persons.
2. Show that the arrows are present independently, each with the probability $p = 1 - e^{-\lambda c/n}$. Conclude that $T$ has the law of the final size of the Reed-Frost model of @def:brp-reed-frost, with $m$ persons in generation 0 and $T$ counted without them.
3. Call the persons at the distance $g$ in the graph of arrows from the first persons the layer $g$. Show that the sizes of the layers have the law of the sizes of the Reed-Frost generations.
4. The person who infects $i$ is the one that reaches $i$ first in time. Give an example in which $i$ is in the layer 1, but the person who infects $i$ is in the layer 1 too. So the chain of infections in time is not the Reed-Frost chain.
:::

::: exercise exr:epst-latent {level=2}
Change @def:epst-standard as follows. Each person $j$ has a latent time $\Lambda^{(j)} \ge 0$ and then the infectious time $I^{(j)}$. The pairs $(\Lambda^{(j)}, I^{(j)})$ are independent, with any joint law for which $I^{(j)}$ has the law $L$, and independent of the Poisson processes. Let $w(j, i)$ be the first point of $\Pi_{j,i}$ in $[\Lambda^{(j)}, \Lambda^{(j)} + I^{(j)})$, or $\infty$ if there is none. Show that the final size has the same law as without latent times. Hint: draw arrows as in @exr:epst-reed-frost, and find their law given all the pairs.
:::

::: exercise exr:epst-monotone {level=2}
Let $T(\lambda)$ be the final size for the rate $\lambda$, with $n$, $m$ and $L$ fixed. Use the thresholds and infectious times of @cor:epst-final-index for all $\lambda$ at once to show that $P(T(\lambda) \ge k) \le P(T(\lambda') \ge k)$ for $\lambda < \lambda'$ and all $k$.
:::

::: exercise exr:epst-float {level=2 compute=true}
Solve @eq:epst-final-law in floating point numbers of double precision for $m = 1$, $R_0 = 2$ and the exponential law of mean 1, for $n = 5, 6, 7, \dots$. For each $n$ test that the numbers add up to 1 within $10^{-6}$ and that none is below $-10^{-9}$. Find the first $n$ for which a test fails, and the smallest number for this $n$. Compare with the exact fractions of the function `ExactLaw`.
:::

::: exercise exr:epst-travellers {level=2}
Five infected travellers arrive in a large town where nobody is immune, with $R_0 = 1.5$. Use @thm:epst-threshold with $m = 5$ to find the probability that no major outbreak follows, for the exponential law and for a constant infectious time. How many travellers make this probability smaller than 1 percent, for each law?
:::

::: exercise exr:epst-variance-limit {level=2}
Let $r^2 = \operatorname{Var} I/(E I)^2$, and let $\sigma^2(\mu)$ be the variance of @eq:epst-clt-variance for a fixed $R_0 > 1$.

1. Show that as $\mu \to 0$, $\sigma^2(\mu) \to z \rho (1 + R_0^2 \rho r^2)/(1 - R_0 \rho)^2$, where now $z$ is the root of $1 - z = e^{-R_0 z}$ and $\rho = 1 - z$.
2. Show that the limit of part 1, multiplied by $R_0 - 1$, tends to $2(1 + r^2)$ as $R_0 \downarrow 1$. This is 4 for the exponential law and 2 for the constant law. Use @exr:sirm-near-one.
3. For a fixed $\mu > 0$, show that $\sigma^2$ stays bounded as $R_0 \downarrow 1$. Why must the limit $\mu \to 0$ come first in part 2?
:::

::: exercise exr:epst-critical-mean {level=3}
Let $R_0 = 1$, $m = 1$, and the exponential law of mean 1, so $\lambda = 1$.

1. Show that the offspring law is geometric, $P(\xi = j) = 2^{-j-1}$, and use @prop:brp-dwass to show that the total progeny has $P(N = j) = \binom{2j - 2}{j - 1}/(j \, 2^{2j-1})$.
2. Show that $E N = \infty$.
3. Show that $T_n$ converges in law to $N - 1$ and that $E T_n \to \infty$.
4. The exact fractions give $E T_n = 2.9043$, $3.9485$ and $5.2878$ for $n = 25$, $50$ and $100$, and $P(T_n \le 10) = 0.8992$, $0.8628$ and $0.8467$. Compute the limit of $P(T_n \le 10)$. Explain how the probabilities can settle while the means grow.
5. Which law replaces the law of part 1 for a constant infectious time?
:::

::: exercise exr:epst-kurtz-competitors {level=3}
Two species compete as in @eq:lvco-competition. The chain $(X, Y)$ on $\mathbb{Z}^2_{\ge 0}$ has births of $X$ at the rate $X$, deaths of $X$ at the rate $X (X + a Y)/n$, births of $Y$ at the rate $\rho Y$, and deaths of $Y$ at the rate $\rho Y (Y + b X)/n$. Here $\rho$ is the number of @sec:lvco-two-competitors, not $1 - z$.

1. Write it as a density-dependent chain, and show that its drift is the right side of @eq:lvco-competition.
2. Let $X(0)/n \to x_0 > 0$ and $Y(0)/n \to y_0 > 0$. Show that part 1 of @thm:epst-kurtz applies on each interval $[0, t_1]$. Why does part 2 not apply?
3. Show that $(0, 0)$ is absorbing and that the chain reaches it from every state with a positive probability. Why does this not contradict part 2 of the exercise?
:::

::: exercise exr:epst-sis-from-n {level=3}
Let $0 < \lambda < 1$ in the SIS chain, and let $H_n = 1 + 1/2 + \dots + 1/n$. Use @prop:epst-sis-exact to show that $H_n \le E_n \tau_n \le H_n/(1 - \lambda)$. Hint: show that $D_i \ge 1/i$, and bound the term number $j$ of $D_i$ by $\lambda^{j - i}/j$.
:::

::: exercise exr:epst-sis-quasi {level=3}
Let $Q_T$ be the matrix of the rates of the SIS chain between the states $1, \dots, n$, with its diagonal from the full chain. Suppose that a probability vector $\pi$ on $\{1, \dots, n\}$ and a number $\theta$ satisfy $\pi Q_T = -\theta \pi$.

1. Show that the start with the law $\pi$ gives $P_\pi(I(t) = j, \ \tau_n > t) = e^{-\theta t} \pi_j$.
2. Conclude that $P_\pi(\tau_n > t) = e^{-\theta t}$ and $P_\pi(I(t) = j \mid \tau_n > t) = \pi_j$.
3. Sum the equations $\pi Q_T = -\theta \pi$ over the states, and show that $\theta = \pi_1$. So $E_\pi \tau_n = 1/\pi_1$.
:::

::: exercise exr:epst-max-peak {level=3}
Take the SIR chain of @ex:epst-sir-kurtz with $S(0)/n \to s_0$ and $I(0)/n \to i_0$, where $s_0, i_0 > 0$, $s_0 + i_0 \le 1$ and $\lambda s_0 > 1$. Let $M_n = \max_{t \ge 0} I(t)/n$. Show that $M_n \to i_{\max}$ in probability, where $i_{\max}$ is the peak @eq:sirm-peak with $R_0 = \lambda$. Hint: for the upper bound choose $t_1$ after the peak with $i(t_1)$ small. After $t_1$ the fraction $S/n$ stays below $1/\lambda$, and in the jump chain $I$ goes up with a probability below $1/2$.
:::

::: exercise exr:epst-lean-choose {level=2 lean=true}
Count the pairs of sets $\mathcal I \subset \mathcal S \subset \{1, \dots, n\}$ with $k$ and $\ell$ elements in two ways, to show that $\binom{n}{k} \binom{n - k}{\ell - k} = \binom{n}{\ell} \binom{\ell}{k}$ for $k \le \ell$. This is the count of part 4 of the proof of @thm:epst-final-law, summed over the sets $\mathcal I$. Prove the identity in Lean, with Mathlib. Use `Nat.choose_mul`.
:::

## Talk about it

- The chance of a major outbreak depends on the whole law of the infectious time, but the size of a major outbreak depends only on $R_0$. What does this mean for a health office that knows $R_0$ well but the law of $I$ badly?
- A model predicts one number for a new epidemic. Which two numbers would you ask for instead, and why?
- The SIS chain always dies out, but the time can be longer than the age of the universe. In which sense is such an infection endemic?
- The proofs of this chapter use uniform mixing. Which of them would survive in a town of households, and which would not?
