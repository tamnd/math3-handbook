---
title: Gibbs samplers
---

A Metropolis-Hastings chain needs a proposal that fits the target, and a bad fit wastes steps on rejections. When the target is a law of several coordinates, there is often a better proposal: the conditional law of one coordinate given the others. Such a move is never rejected.

## Coordinates and conditional laws

Let $E = E_1 \times \cdots \times E_d$ with σ-finite measures $\lambda_i$ on $E_i$, and let $\lambda = \lambda_1 \otimes \cdots \otimes \lambda_d$. A coordinate $E_i$ may itself be a block, such as $\mathbb{R}^k$. For $x \in E$ and $i \in \{1, \ldots, d\}$, let $x_{-i}$ be $x$ without its coordinate $i$. It lies in $E_{-i} = \prod_{j \ne i} E_j$, with the product measure $\lambda_{-i}$. For $u \in E_{-i}$ and $z \in E_i$, we write $(u, z)$ for the point of $E$ with the coordinate $i$ equal to $z$ and the others given by $u$.

Let $\pi$ be a probability density on $E$. Its marginal density $\pi_{-i}(u) = \int \pi(u, z) \, \lambda_i(dz)$ takes values in $[0, \infty]$. By Tonelli's theorem it is measurable, and $\int \pi_{-i} \, d\lambda_{-i} = 1$. So the set $N_i = \{u : \pi_{-i}(u) = 0 \text{ or } \pi_{-i}(u) = \infty\}$ carries no mass: on its first part the integrand $\pi_{-i}$ is $0$, and its second part is a null set of $\lambda_{-i}$. Fix a probability density $\nu_i$ on $E_i$. The [[conditional-density|conditional density]] of the coordinate $i$ is
$$ \pi_i(z \mid u) = \frac{\pi(u, z)}{\pi_{-i}(u)} \quad \text{for } u \notin N_i , \qquad \pi_i(z \mid u) = \nu_i(z) \quad \text{for } u \in N_i . $$ {#eq:mhgs-conditional}
It is measurable in $(u, z)$, and $\int \pi_i(z \mid u) \, \lambda_i(dz) = 1$ for every $u$. Since $\pi(\{x : x_{-i} \in N_i\}) = \int_{N_i} \pi_{-i} \, d\lambda_{-i} = 0$, the choice of $\nu_i$ does not matter.

::: definition def:mhgs-gibbs-sampler (Gibbs kernel) {lean="none: Mathlib has no Gibbs sampler"}
The **Gibbs kernel** $K_i$ of $\pi$ for the coordinate $i$ keeps $x_{-i}$ and draws the coordinate $i$ from its conditional law:
$$ K_i(x, B) = \int \mathbf{1}_B(x_{-i}, z) \, \pi_i(z \mid x_{-i}) \, \lambda_i(dz) , \qquad B \in \mathcal{E} . $$ {#eq:mhgs-gibbs-kernel}
A **Gibbs sampler** is a Markov chain whose steps are built from the kernels $K_1, \ldots, K_d$.
:::

By Tonelli's theorem, $x \mapsto K_i(x, B)$ is measurable, so $K_i$ is a Markov kernel. There are two standard ways to combine the $K_i$.

::: definition def:mhgs-systematic-scan (Systematic scan) {lean="none: Mathlib has no Gibbs sampler"}
The **systematic scan** Gibbs sampler has the kernel $K = K_1 K_2 \cdots K_d$. One step, a *sweep*, updates the coordinates $1, 2, \ldots, d$ in this order, each from its conditional law given the current values of the others.
:::

::: definition def:mhgs-random-scan (Random scan) {lean="none: Mathlib has no Gibbs sampler"}
Let $p_1, \ldots, p_d > 0$ with $p_1 + \cdots + p_d = 1$. The **random scan** Gibbs sampler with these weights has the kernel $K = \sum_{i=1}^d p_i K_i$. One step picks a coordinate $i$ with the probability $p_i$ and updates it.
:::

## Invariance

::: proposition prop:mhgs-gibbs-invariant (Gibbs samplers leave π invariant) {lean="none: Mathlib has no Gibbs sampler"}
Let $\pi$ be a probability density on $E$.

1. Each $K_i$ is reversible with respect to $\pi$.
2. The systematic scan leaves $\pi$ invariant, and the random scan is reversible with respect to $\pi$.
3. Fix $u \in E_{-i}$. On the fiber $\{u\} \times E_i$, the kernel $K_i$ is the Metropolis-Hastings kernel of the target $\pi_i(\cdot \mid u)$ with the proposal $q(z, z') = \pi_i(z' \mid u)$. Its acceptance probability is $\alpha = 1$.
:::

::: proof
*Part 1.* Let $A, B \in \mathcal{E}$. We write $x = (u, z)$ and use Tonelli's theorem to integrate over $z$, then $z'$, then $u$:
$$ \begin{aligned} &\int_A K_i(x, B) \, \pi(x) \, \lambda(dx) \\ &\quad = \int_{E_{-i}} \int_{E_i} \int_{E_i} \mathbf{1}_A(u, z) \, \mathbf{1}_B(u, z') \, \pi(u, z) \, \pi_i(z' \mid u) \, \lambda_i(dz') \, \lambda_i(dz) \, \lambda_{-i}(du) . \end{aligned} $$
For $u \notin N_i$, @eq:mhgs-conditional gives $\pi(u, z) = \pi_{-i}(u) \pi_i(z \mid u)$, so the inner double integral is
$$ \pi_{-i}(u) \int \mathbf{1}_A(u, z) \, \pi_i(z \mid u) \, \lambda_i(dz) \int \mathbf{1}_B(u, z') \, \pi_i(z' \mid u) \, \lambda_i(dz') . $$
For $u \in N_i$ with $\pi_{-i}(u) = 0$, $\pi(u, \cdot) = 0$ almost everywhere, and the inner integral is $0$. The rest of $N_i$ is a null set of $\lambda_{-i}$. So the whole expression is the integral over $u \notin N_i$ of the display, which is symmetric in $A$ and $B$. This is reversibility.

*Part 2.* By Part 1 and @prop:gssc-reversible-invariant, $\pi K_i = \pi$ for each $i$. Then $\pi K_1 K_2 = (\pi K_1) K_2 = \pi K_2 = \pi$, and by induction $\pi K_1 \cdots K_d = \pi$. For the random scan, the measure $\pi(dx) \sum_i p_i K_i(x, dy)$ is a sum of symmetric measures, so it is symmetric.

*Part 3.* On the fiber, the target density is $\pi_i(\cdot \mid u)$ and the proposal density $q(z, \cdot) = \pi_i(\cdot \mid u)$ does not depend on $z$. Where $\pi_i(z \mid u) q(z, z') > 0$, @eq:mhgs-alpha gives
$$ \alpha(z, z') = \min\Bigl( 1, \frac{\pi_i(z' \mid u) \, \pi_i(z \mid u)}{\pi_i(z \mid u) \, \pi_i(z' \mid u)} \Bigr) = 1 , $$
and elsewhere $\alpha = 1$ by convention. So $r = 0$, and the Metropolis-Hastings kernel @eq:mhgs-kernel is $q(z, z') \, \lambda_i(dz')$. Moved to the fiber, this is @eq:mhgs-gibbs-kernel.
:::

Part 3 says that a Gibbs update is an independence proposal on the fiber, with the target itself as the proposal (@def:mhgs-independence-sampler). By @prop:mhgs-independence-form, the weight $w = \pi_i / q$ is constant, so every proposal is accepted. Part 3 does not apply @thm:mhgs-detailed-balance on all of $E$, because $K_i$ has no density with respect to $\lambda$: it moves one coordinate only. Part 1 proves reversibility directly.

The same proof shows more. If each $K_i$ is replaced by any kernel that moves the coordinate $i$ only and is reversible with respect to $\pi_i(\cdot \mid u)$ on each fiber, the kernel is still reversible with respect to $\pi$. This is *Metropolis within Gibbs*: a coordinate whose conditional law cannot be sampled gets a Metropolis-Hastings step on its fiber.

The systematic scan is not reversible in general. Its time reversal is the scan $K_d \cdots K_1$ in the opposite order, and the scan $K_1 \cdots K_d K_d \cdots K_1$ is reversible (@exr:mhgs-palindrome).

## The bivariate normal

Let $\pi$ be the standard bivariate normal density with the correlation $\rho \in (-1, 1)$:
$$ \pi(x, y) = \frac{1}{2\pi \sqrt{1 - \rho^2}} \exp\Bigl( -\frac{x^2 - 2\rho x y + y^2}{2(1 - \rho^2)} \Bigr) . $$ {#eq:mhgs-bivariate}
Since $x^2 - 2\rho x y + y^2 = (x - \rho y)^2 + (1 - \rho^2) y^2$, we have $\pi(x, y) \propto \exp(-(x - \rho y)^2/(2(1 - \rho^2))) \exp(-y^2/2)$. So given $Y = y$, $X$ is normal with the mean $\rho y$ and the variance $1 - \rho^2$, and by symmetry the same holds with $x$ and $y$ exchanged. A sweep of the systematic scan from $(x, y)$ is
$$ x' = \rho y + \sqrt{1 - \rho^2} \, \xi_1 , \qquad y' = \rho x' + \sqrt{1 - \rho^2} \, \xi_2 , $$ {#eq:mhgs-gibbs-normal}
with independent standard normal $\xi_1, \xi_2$. Each step changes one coordinate by an amount of the order $\sqrt{1 - \rho^2}$, while the law stretches along the diagonal with the standard deviation $\sqrt{1 + \rho}$. For $\rho = 0.99$ the steps have the size $0.141$, and the law has the standard deviation $1.411$ along the diagonal. So the chain needs many sweeps to cross the law (@fig:mhgs-gibbs-path). Section 7.5 measures this cost exactly.

::: figure fig:mhgs-gibbs-path {fig=c13-mhgs-gibbs-path width=0.9 panels=2}
The systematic scan Gibbs sampler @eq:mhgs-gibbs-normal for the bivariate normal law, from $(-2.5, -2.5)$, over $50$ sweeps, for $\rho = 0.9$ (a) and $\rho = 0.99$ (b). Each sweep makes one horizontal and one vertical move. The ellipses hold $50$, $90$ and $99$ percent of the mass. For $\rho = 0.99$ the moves are short, and the path creeps along the diagonal.
:::

Geman and Geman named the sampler after the Gibbs distributions of statistical physics, and they used it to restore images [@geman1984]. Gelfand and Smith brought it into Bayesian statistics [@gelfand1990c].

::: check chk:mhgs-gibbs

1. For the density $\pi(x, y) = 2$ on the triangle $\{0 < y < x < 1\}$, what is the conditional law of $x$ given $y$?
2. Is the random scan with $p_1 = 1$ and $p_2 = 0$ a Gibbs sampler for this $\pi$ in the sense of @def:mhgs-random-scan? Does it converge to $\pi$?
3. In @eq:mhgs-gibbs-normal with $\rho = 0$, how many sweeps does the chain need to reach $\pi$ exactly?
:::
