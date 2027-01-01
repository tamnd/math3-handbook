---
title: Two targets, two speeds
---

Run random walk Metropolis (@def:mhgs-random-walk-metropolis) on $\mathbb{R}$ with the uniform step density on $[-1, 1]$, for two targets: the standard normal density and the Cauchy density
$$ \pi(x) = \frac{1}{\pi (1 + x^2)} . $$
In this chapter the letter $\pi$ is the target law, and the number $3.14159\ldots$ appears only in normal and Cauchy densities and in their tails. Both chains have their target as an invariant law (@thm:mhgs-detailed-balance), and by @sec:mhgs-proposals both converge in total variation from every start. The question of this chapter is how fast.

The program in `examples/C13/drift` starts $10^4$ independent chains at $x_0 = 3$ and moves all of them step by step. After $n$ steps it sorts the $10^4$ points into $20$ bins of mass $1/20$ each under $\pi$, and it computes
$$ \hat d_n = \frac12 \sum_{j=1}^{20} \Bigl| \hat p_j - \frac{1}{20} \Bigr| , $$
where $\hat p_j$ is the fraction of the chains in bin $j$. If $\hat p_j$ were the exact mass of bin $j$ under $P^n(x_0, \cdot)$, this would be the [[total-variation-distance|total variation distance]] between the two binned laws, which is at most $d_{TV}(P^n(x_0, \cdot), \pi)$. The seeds are $(2026, 81)$ for the normal target and $(2026, 82)$ for the Cauchy target.

| Steps $n$ | $0$ | $10$ | $20$ | $30$ | $40$ | $50$ | $100$ | $200$ | $400$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Normal | $0.950$ | $0.447$ | $0.145$ | $0.046$ | $0.021$ | $0.015$ | $0.018$ | $0.017$ | $0.018$ |
| Cauchy | $0.950$ | $0.531$ | $0.312$ | $0.207$ | $0.150$ | $0.119$ | $0.065$ | $0.046$ | $0.032$ |

The estimate cannot go below the noise of $10^4$ draws. For $10^4$ exact draws from $\pi$ the same statistic has the mean $0.0173$, computed from $1000$ samples with the seed $(2026, 83)$. The normal chains reach this floor after about $50$ steps. From $n = 10$ to $n = 30$ the estimate falls by a factor between $1.7$ and $1.8$ every $5$ steps, a geometric decay. The Cauchy chains are still far above the floor after $400$ steps, and from $n = 100$ to $n = 400$ the estimate falls only by a factor $2$.

::: figure fig:drmc-opening {fig=c13-drmc-opening width=0.9}
The binned distance $\hat d_n$ to the target after $n$ steps of random walk Metropolis from $x_0 = 3$, for the normal target (circles) and the Cauchy target (squares), on a logarithmic scale. The dashed line is the floor $0.0173$ of the estimate. The normal curve falls along a straight line until it meets the floor.
:::

The tails explain the difference. A step of the chain has length at most $1$, so after $n$ steps from $x_0 = 3$ no chain is outside $[-3 - n, 3 + n]$. Under the Cauchy law, $\pi(|x| > t) = (2/\pi) \arctan(1/t)$, which is $0.0318$ for $t = 20$ and decays only like $2/(\pi t)$. So the chain needs about $t$ steps to put the right mass beyond $t$, and the distance after $n$ steps is at least of the order $1/n$ (@exr:drmc-cauchy). The normal tail is so thin that this bound says nothing.

A geometric rate needs more than irreducibility. The chain must come back from far away fast, and it must forget where it started once it is back. The first property is a drift condition: a function $V$ that is large far away and decreases on average under the chain (@sec:drmc-drift). The second is a minorization on a level set of $V$, as in Chapter 6. Harris's theorem (@sec:drmc-harris) combines the two into a contraction and gives an explicit rate. Sections 8.4 and 8.5 check the two conditions for countable chains and for Metropolis chains. Sections 8.6 to 8.8 turn the rate into a central limit theorem for the averages $\frac1n \sum_{k<n} f(X_k)$, and Section 8.9 estimates its variance from one path.

::: check chk:drmc-opening

1. Why is $\hat d_n$ not an unbiased estimate of $d_{TV}(P^n(x_0, \cdot), \pi)$? Give two reasons.
2. For the Cauchy target, compute the mass $\pi(|x| > 403)$, and compare it with $\hat d_{400}$.
3. At $n = 0$ all chains sit in one bin. Check that $\hat d_0 = 0.95$.
:::
