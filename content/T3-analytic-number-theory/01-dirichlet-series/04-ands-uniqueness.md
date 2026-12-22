---
title: Uniqueness and products
---

We want to compute with functions and read the result as a statement on sequences. For this a function must have only one sequence of coefficients. For a large $\sigma$ the first term of a Dirichlet series is much larger than the others: $\zeta(20) = 1.00000095\ldots$ So the limit for $\sigma \to \infty$ gives $a_1$. Subtract $a_1$, multiply by $2^\sigma$, and the limit gives $a_2$.

::: theorem thm:ands-uniqueness (Uniqueness of the coefficients)
Let $F(s) = \sum a_n n^{-s}$ and $G(s) = \sum b_n n^{-s}$ be two Dirichlet series that converge at some point each. If $F(\sigma) = G(\sigma)$ for all large real $\sigma$, then $a_n = b_n$ for all $n$.
:::

::: proof
Let $c_n = a_n - b_n$. The series $H(s) = \sum c_n n^{-s}$ converges somewhere, so by @prop:ands-abscissas it converges absolutely at some real $\sigma_1$. Suppose that not all $c_n$ are 0, and let $m$ be the smallest index with $c_m \ne 0$. For $\sigma \ge \sigma_1$
$$ \big\lvert m^\sigma H(\sigma) - c_m \big\rvert \le \sum_{n > m} \lvert c_n \rvert \Big( \frac mn \Big)^\sigma \le \Big( \frac{m}{m + 1} \Big)^{\sigma - \sigma_1} \sum_{n > m} \lvert c_n \rvert \Big( \frac mn \Big)^{\sigma_1} . $$
The last sum does not depend on $\sigma$, so the right side tends to 0 for $\sigma \to \infty$. But $H(\sigma) = 0$ for large $\sigma$, so the left side is $\lvert c_m \rvert$. This is a contradiction.
:::

Less is enough. By the identity theorem (@thm:cif-identity) it is enough that $F$ and $G$ agree on a set with a limit point in a half-plane where both converge.

## The product

Two series $\sum f(n) n^{-s}$ and $\sum g(n) n^{-s}$ multiply like @eq:ands-tau-series. The product of $f(a) a^{-s}$ and $g(b) b^{-s}$ belongs to $n = ab$. All the pairs with $ab = n$ together give the Dirichlet convolution $(f * g)(n) = \sum_{ab = n} f(a) g(b)$ of @def:arf-convolution.

::: theorem thm:ands-product (The product of two Dirichlet series)
Let $F(s) = \sum f(n) n^{-s}$ and $G(s) = \sum g(n) n^{-s}$ both converge absolutely at $s$. Then the Dirichlet series of $f * g$ converges absolutely at $s$, and its sum is $F(s)\, G(s)$.
:::

::: proof
Let $f_1(n) = \lvert f(n) \rvert n^{-\sigma}$ and $g_1(n) = \lvert g(n) \rvert n^{-\sigma}$. For every $N$
$$ \sum_{n \le N} \frac{\lvert (f * g)(n) \rvert}{n^\sigma} \le \sum_{ab \le N} f_1(a)\, g_1(b) \le \sum_{a = 1}^\infty f_1(a) \sum_{b = 1}^\infty g_1(b) , $$
so the series of $f * g$ converges absolutely. For its value compare the partial sums:
$$ \sum_{a \le N} \frac{f(a)}{a^s} \sum_{b \le N} \frac{g(b)}{b^s} - \sum_{n \le N} \frac{(f * g)(n)}{n^s} = \sum_{\substack{a, b \le N \\ ab > N}} \frac{f(a) g(b)}{(ab)^s} . $$
In each term on the right $a > \sqrt N$ or $b > \sqrt N$. So the absolute value of the right side is at most
$$ \sum_{a > \sqrt N} f_1(a) \sum_{b} g_1(b) + \sum_{a} f_1(a) \sum_{b > \sqrt N} g_1(b) , $$
and this tends to 0 for $N \to \infty$.
:::

The theorem is about absolute convergence. When $F$ and $G$ converge only conditionally at $s$, the proof fails at its first line. But the equation $F(s) G(s) = \sum (f * g)(n) n^{-s}$ is still true at each $s$ to the right of the abscissas $\sigma_c$ of all three series. The three functions are holomorphic there, and the equation holds for large $\sigma$.

## Three series from one

The constant sequence $\mathbf{1}$ has the series $\zeta(s)$. The identity $\varepsilon$ of the convolution, with $\varepsilon(1) = 1$ and $\varepsilon(n) = 0$ for $n > 1$, has the series 1. With the theorem, each identity of T1 becomes an equation between functions.

::: proposition prop:ands-first-series (The series of μ, Λ and φ)
For $\sigma > 1$ we have $\zeta(s) \ne 0$ and
$$ \sum_{n = 1}^\infty \frac{\mu(n)}{n^s} = \frac{1}{\zeta(s)} , \qquad \sum_{n = 1}^\infty \frac{\Lambda(n)}{n^s} = -\frac{\zeta'(s)}{\zeta(s)} . $$ {#eq:ands-mu-lambda}
For $\sigma > 2$
$$ \sum_{n = 1}^\infty \frac{\varphi(n)}{n^s} = \frac{\zeta(s - 1)}{\zeta(s)} . $$ {#eq:ands-phi-series}
All three series converge absolutely in these half-planes.
:::

::: proof
Since $\lvert \mu(n) \rvert \le 1$, the first series converges absolutely for $\sigma > 1$. By @prop:arf-mobius-sum $\mu * \mathbf{1} = \varepsilon$, so its product with $\zeta(s)$ is 1. In particular $\zeta(s) \ne 0$.

By @ex:arf-mangoldt-inversion $\Lambda * \mathbf{1} = \log$. We have $0 \le \Lambda(n) \le \log n$, and $\log n = O_\varepsilon(n^\varepsilon)$, so the series of $\Lambda$ converges absolutely for $\sigma > 1$. By @thm:ands-convergence the series of $\log n$ is $-\zeta'(s)$. So the series of $\Lambda$ times $\zeta(s)$ is $-\zeta'(s)$.

By @prop:arf-phi-mobius $\varphi = \mu * \mathrm{id}$. The series of $\mathrm{id}(n) = n$ is $\sum n^{1 - s} = \zeta(s - 1)$ for $\sigma > 2$.
:::

At $s = 2$ the first formula says $\sum \frac{\mu(n)}{n^2} = \frac{6}{\pi^2} = 0.6079$. Its first ten terms give $0.6163$. Now look at the second formula from the side of the function. The quotient $-\zeta'/\zeta$ has a pole at each zero and at each pole of $\zeta$. And a sum of $\Lambda(n)$ is a weighted count of primes. This is the bridge between primes and zeros, and Chapters 3, 6 and 7 cross it.

::: check chk:ands-uniqueness
1. Which sequence has the function $\zeta(s)^2 \cdot \frac{1}{\zeta(s)}$, and which T1 identity is this?
2. Find the first four coefficients of the Dirichlet series of $\frac{1}{\zeta(s)^2}$.
3. Can $\sin s$ be the sum of a Dirichlet series for $\sigma > 1$? Look at real $s$.
:::
