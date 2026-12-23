---
title: Exercises
---

::: exercise exr:orn-two-three {level=1}
Name an invariant that separates the shifts of $(\frac12, \frac12)$ and $(\frac13, \frac13, \frac13)$. Name one that does not.
:::

::: exercise exr:orn-six {level=1}
Find a law with six symbols and the entropy of $2$ bits.
:::

::: exercise exr:orn-spectral {level=1}
Show that isomorphic systems are spectrally isomorphic (@def:kpm-spectral-isomorphism).
:::

::: exercise exr:orn-six-brackets {level=1}
Apply Meshalkin's code to the text $(1 \; (0 \; )1 \; (0 \; )0 \; )1$. Then go back.
:::

::: exercise exr:orn-product {level=2}
Show that the product of the shifts of $p$ and $q$ is isomorphic to the shift of $p \times q$. Which law belongs to two independent fair coins?
:::

::: exercise exr:orn-square {level=2}
Show that the system $(A^{\mathbb{Z}}, p^{\mathbb{Z}}, \sigma^n)$ is isomorphic to a Bernoulli shift for each $n \ge 1$. What is its entropy?
:::

::: exercise exr:orn-triangle {level=2}
Prove $\bar d(\mu, \rho) \le \bar d(\mu, \nu) + \bar d(\nu, \rho)$. Hint: put the two best joinings together over the middle process with conditional laws, and average over the shifts.
:::

::: exercise exr:orn-inverse {level=2}
Give a rule that computes $x$ from $y$ for Meshalkin's code, in one pass over a finite piece. Which bits stay unknown?
:::

::: exercise exr:orn-graph {level=2}
Let $\lambda$ be a joining of $(X, \mu, T)$ and $(Y, \nu, S)$ on standard spaces, and let $\varphi : X \to Y$ be measurable with $y = \varphi(x)$ for $\lambda$-almost all $(x, y)$. Prove that $\varphi$ is a factor map and that $\lambda = \lambda_\varphi$. Prove that $\varphi$ is an isomorphism if also $x = \psi(y)$ almost surely for a measurable $\psi$.
:::

::: exercise exr:orn-one-sided {level=2}
Prove that the one-sided shifts of $(\frac14, \frac14, \frac14, \frac14)$ and $(\frac12, \frac18, \frac18, \frac18, \frac18)$ are not isomorphic.
:::

::: exercise exr:orn-algebra {level=3}
Prove part 2 of @prop:orn-measure-algebra, in both directions.
:::

::: exercise exr:orn-rotations {level=3}
Let $\gamma$ be irrational. Find a joining of the rotations by $2\gamma$ and by $3\gamma$ that is ergodic, is not the product, and is not on the graph of a map in either direction.
:::

::: exercise exr:orn-positive {level=3}
Let $h_\mu(T, \xi) > 0$ for each finite partition $\xi$ with $H(\xi) > 0$. Prove that $T$ is weakly mixing, without @thm:orn-rokhlin-sinai. Prove that each factor has the same property.
:::

::: exercise exr:orn-two-coins {level=3}
Show that the shift of $(\frac12, \frac12)$ is a factor of the shift of $(\frac14, \frac14, \frac14, \frac14)$, and not the other way. Find infinitely many factor maps of this kind such that no two of them give the same σ-algebra $\varphi^{-1}\mathcal{C}$ up to null sets.
:::

::: exercise exr:orn-k-order {level=3}
Prove that a K-automorphism is mixing of each order $k \ge 2$ (@def:wmx-order-k).
:::

::: exercise exr:orn-roots {level=4 source=ornstein1970}
Let $p$ be a law on a finite set and $n \ge 1$. Prove with @thm:orn-ornstein that the shift of $p$ has an $n$-th root: there is an invertible map $R$ on a set of measure $1$ that preserves $p^{\mathbb{Z}}$, with $R^n = \sigma$.
:::

::: exercise exr:orn-finitary {level=4 source=keanesmorodinsky1979}
A factor map $\varphi$ from $(A^{\mathbb{Z}}, \mu)$ to $(B^{\mathbb{Z}}, \nu)$ is *finitary* if for almost every $x$ there is an $n$ such that $\varphi(x')_0 = \varphi(x)_0$ for almost all $x'$ with $x'_i = x_i$ for $\lvert i \rvert \le n$. Let $W(x)$ be the least such $n$.

1. Show that Meshalkin's code and its inverse are finitary, with $\mathbb{P}(W > n) = \frac12 u_n$ for $n \ge 1$. What is the mean of $W$?
2. Show that compositions and products of finitary factor maps are finitary.
3. Find a law with $25$ symbols whose shift is isomorphic to the shift of the uniform law on $16$ symbols, by a finitary map with a finitary inverse.
:::

::: exercise exr:orn-million {level=2 compute=true}
Code $10^6$ random symbols with the program of @sec:orn-computing. Compare the frequencies of the $125$ words of length $3$ in the image with the product law.
:::

::: exercise exr:orn-trans {level=2 lean=true}
Define in Lean that two systems are isomorphic by two maps that are inverse to each other almost everywhere. Prove that this relation is transitive.
:::

## Talk about it

Two friends share the dictionary of Meshalkin. One sends the image of an endless text. How long must the reader wait for the first bit?
