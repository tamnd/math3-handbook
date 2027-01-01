---
title: A banana in the plane
---

Take the law $\pi$ on $\mathbb{R}^2$ with the density
$$ \pi(x, y) = \frac{1}{2\pi} \exp\Bigl( -\frac{x^2}{2} - \frac{(y - x^2)^2}{2} \Bigr) . $$ {#eq:mhgs-banana}
In this chapter the letter $\pi$ is the target law, and the number $3.14159\ldots$ appears only in factors such as $2\pi$ and $\sqrt{2\pi}$ of normal densities. Under $\pi$, the first coordinate $x$ is standard normal, and given $x$, the second coordinate $y$ is normal with the mean $x^2$ and the variance $1$. So $\mathbb{E}_\pi y = \mathbb{E} x^2 = 1$ and $\operatorname{Var}_\pi y = 1 + \operatorname{Var}(x^2) = 3$. The mass lies along the parabola $y = x^2$, in the shape of a banana (@fig:mhgs-opening).

We know the answer here, and this is the point: it lets us test a method that does not know it. Suppose that a program can evaluate $\pi(x, y)$ up to a constant factor and can do nothing else. Rejection from a normal envelope is wasteful, since the banana bends away from every ellipse. The method of this chapter builds a Markov chain with $\pi$ as its invariant law and averages along its path.

## Random walk Metropolis

From the point $z = (x, y)$, the chain proposes $z' = z + h \xi$, where $\xi$ is a standard normal vector in $\mathbb{R}^2$ and $h > 0$ is the *step size*. It moves to $z'$ with the probability $\min(1, \pi(z')/\pi(z))$, and else it stays at $z$. The constant $1/(2\pi)$ cancels in the ratio. A move uphill is always accepted, and a move downhill is accepted with the ratio of the densities. This is the algorithm of Metropolis and others [@metropolis1953], which P1 studied on finite sets (@alg:metropolis).

The program in `examples/C13/mcmc` runs $10^5$ steps from $(0, 0)$ for three step sizes, each with the seed $(2026, 71)$. The standard error comes from $50$ batch means of $2000$ steps each.

| Step $h$ | Accepted | Mean of $y$ | Standard error |
| --- | --- | --- | --- |
| $0.1$ | $0.928$ | $1.161$ | $0.184$ |
| $2$ | $0.247$ | $1.043$ | $0.039$ |
| $30$ | $0.0018$ | $0.905$ | $0.113$ |

By the same batch means, the acceptance fractions have the standard errors $0.003$, $0.0015$ and $0.0002$. All three estimates of the mean are within two standard errors of the true mean $1$. The middle step gives a standard error three to five times smaller than the others. The small step accepts almost every proposal, but each move is short, so the chain crawls along the banana. After $1000$ steps its running mean of $y$ is $-1.51$. The large step proposes points far outside the banana, and almost all of them are rejected. In the first $1000$ steps it does not move once, and its running mean is still $0$.

So a high acceptance rate is not the goal, and neither is a low one. The panels of @fig:mhgs-opening show the three paths.

The table raises three questions, and the chapter answers them.

1. Why is $\pi$ invariant for this chain? Section 7.2 proves it for every proposal with a density.
2. Does the chain reach every part of the banana, so that the averages converge? Section 7.3 shows that it does for a random walk proposal.
3. Which step is best? Section 7.7 compares chains by their asymptotic variances, and Section 7.8 finds the best acceptance rate in high dimension: about $0.234$.

Sections 7.4 to 7.6 build a second family of chains, the Gibbs samplers, which update one coordinate at a time from its conditional law and never reject.

::: check chk:mhgs-opening

1. Show that $(x, y - x^2)$ is a standard normal vector under $\pi$, and deduce that $\operatorname{Var}_\pi y = 3$.
2. Let $h = 2$. From $z = (0, 0)$, is the proposal $z' = (0, 1)$ accepted for sure? And $z' = (2, 0)$?
3. The chain with $h = 30$ did not move in $1000$ steps. About how many moves did it make in $10^5$ steps?
:::
